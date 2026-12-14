"""Validate research records and verify explicitly selected local artifacts."""
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath

from jsonschema import Draft202012Validator


KINDS = ("models", "manifest", "hardware", "presentation")


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def unique(values, label):
    values = list(values)
    if len(set(values)) != len(values):
        raise ValueError(f"Duplicate {label}")


def validate(kind, document):
    if kind not in KINDS:
        raise ValueError("Unknown schema")
    schema = load(Path(__file__).with_name(f"{kind}.schema.json"))
    Draft202012Validator(schema).validate(document)
    if kind == "models":
        unique((item["id"] for item in document["artifacts"]), "model identifier")
        for model in document["artifacts"]:
            reject_alias(model["revision"])
            if model["artifact_type"] == "lora" and model["base_checkpoint"] == model["id"]:
                raise ValueError("A LoRA adapter cannot reference itself as its base checkpoint")
    elif kind == "manifest":
        validate_manifest(document)
    elif kind == "presentation":
        validate_presentation(document)
    return document


def reject_alias(revision):
    if revision is not None and revision.strip().lower() in {"latest", "main", "master", "head", "stable"}:
        raise ValueError("Use a resolved model revision or an explicit null")


def validate_manifest(document):
    trials, artifacts = document["trials"], document["artifacts"]
    unique((trial["id"] for trial in trials), "trial identifier")
    unique(((trial["scenario"], trial["repeat"]) for trial in trials), "scenario and repeat")
    unique((attempt["id"] for trial in trials for attempt in trial["attempts"]), "attempt identifier")
    unique((item["id"] for item in artifacts), "artifact identifier")
    reject_alias(document["model"]["revision"])
    if document["evidence_class"] == "empirical" and (
            document["model"]["revision"] is None or document["inference_runtime"] is None):
        raise ValueError("Empirical provenance needs a resolved model revision and runtime")
    refs = {item["id"] for item in artifacts}
    for item in artifacts:
        reference = item["reference"]
        if item["medium"] == "private_storage":
            if "/" in reference or ":" in reference or item["visibility"] != "private":
                raise ValueError("Private storage must use an opaque identifier and private visibility")
        elif any(part in {"", ".", ".."} for part in reference.split("/")):
            raise ValueError("Artifact references must stay relative to the bundle")
    if document["hardware_report_ref"] is not None and document["hardware_report_ref"] not in refs:
        raise ValueError("Unknown hardware report artifact")
    if document["evidence_class"] == "planned" and any(trial["attempts"] for trial in trials):
        raise ValueError("A plan cannot claim observed attempts")
    for trial in trials:
        attempts = trial["attempts"]
        if any(attempt["status"] != "interrupted" for attempt in attempts[:-1]):
            raise ValueError("A terminal trial cannot be repeated under the same identifier")
        for attempt in attempts:
            if attempt["artifact_ref"] not in refs:
                raise ValueError("Every recorded attempt needs a retained artifact")


def validate_presentation(document):
    coverage = document["coverage"]
    if not (coverage["overall_synthetic_pass"] + coverage["partially_verified"]
            <= coverage["deterministic_pass"] <= coverage["specified"]):
        raise ValueError("Coverage counts are inconsistent")
    unique((item["id"] for item in document["entries"]), "presentation entry")
    metrics = {item["id"] for item in document["metrics"]}
    unique((item["id"] for item in document["metrics"]), "metric definition")
    for entry in document["entries"]:
        timeline = entry["timeline"]
        if [step["sequence"] for step in timeline] != list(range(1, len(timeline) + 1)):
            raise ValueError("Timeline steps must be sequential")
        measurements = entry["measurements"]
        unique((metric["metric"] for metric in measurements), "presentation metric")
        if any(metric["metric"] not in metrics or metric["numerator"] > metric["denominator"]
               for metric in measurements):
            raise ValueError("Measurements must use defined metrics and valid denominators")
        evidence = entry["evidence_type"]
        if measurements and evidence not in {"synthetic_demonstration", "empirical_measurement"}:
            raise ValueError("Illustrative and planned entries cannot contain measurements")
        if evidence == "empirical_measurement" and (not entry["report"] or not entry["model"] or
                                                    entry["model"]["revision"] is None or not measurements):
            raise ValueError("Empirical entries require a model revision, report and measurements")
        if entry["model"]:
            reject_alias(entry["model"]["revision"])


def remaining_trials(document, *, shards=1, shard=0):
    validate("manifest", document)
    if not 0 <= shard < shards:
        raise ValueError("Shard index must be within the frozen partition count")
    return [trial["id"] for index, trial in enumerate(document["trials"])
            if index % shards == shard and (not trial["attempts"] or trial["attempts"][-1]["status"] == "interrupted")]


def checksum(path):
    digest = sha256()
    with Path(path).open("rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_artifacts(document, root):
    validate("manifest", document)
    root = Path(root).resolve()
    verified, unresolved = [], []
    for item in document["artifacts"]:
        if item["medium"] == "private_storage":
            unresolved.append(item["id"])
            continue
        path = (root / PurePosixPath(item["reference"])).resolve()
        if not path.is_relative_to(root) or checksum(path) != item["sha256"]:
            raise ValueError(f"Artifact failed integrity validation: {item['id']}")
        verified.append(item["id"])
    return {"verified": verified, "external_not_verified": unresolved}
