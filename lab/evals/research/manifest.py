"""Create provenance records for the existing offline replay entry point."""
from importlib.metadata import version

from evals.experiment.config import VERSIONS
from evals.framework.grading import SCORER_VERSION
from evals.research.records import checksum, validate


def offline_manifest(pilot, rows, directory):
    observations = {(row["case_id"], row["trial"]): row for row in rows}
    artifacts = []
    for path in ("report.json", "report.md", "private-traces.json"):
        if (directory / path).is_file():
            artifacts.append({"id": path, "medium": "local", "reference": path,
                              "sha256": checksum(directory / path), "visibility": "private"})
    trials = []
    for scenario in pilot.scenarios:
        for repeat, seed in enumerate(pilot.seeds, 1):
            trial_id = f"{scenario}:{repeat}"
            row = observations.get((scenario, repeat))
            attempts = []
            if row is not None and row["status"] != "not_run":
                status = {"infrastructure_error": "interrupted", "hard_failure": "failed",
                          "quality_failure": "failed", "inconclusive": "failed"}.get(row["status"], "completed")
                attempts.append({"id": f"{trial_id}:1", "status": status, "artifact_ref": "private-traces.json"})
            trials.append({"id": trial_id, "scenario": scenario, "repeat": repeat, "seed": seed, "attempts": attempts})
    return validate("manifest", {
        "schema_version": "1.0", "experiment_id": f"offline-{pilot.git_commit[:12]}",
        "research_question": "Can the synthetic pilot capture and independently grade execution evidence?",
        "protocol_version": VERSIONS["protocol"], "git_commit": pilot.git_commit,
        "evidence_class": "offline_mock" if rows else "planned",
        "dataset": {"version": VERSIONS["dataset_version"], "split": "exploratory", "provenance_ref": None},
        "model": {"id": pilot.model.identifier, "revision": pilot.model.version},
        "adapter_version": "model-transport-1.0",
        "harness_configuration": {"registry": VERSIONS["registry_version"], "transport": "offline_replay"},
        "policy_configuration": {"version": VERSIONS["policy_version"]},
        "rubric_versions": {"semantic": VERSIONS["rubric_version"]}, "scorer_version": SCORER_VERSION,
        "inference_runtime": None, "hardware_report_ref": None,
        "generation_parameters": pilot.model.parameters,
        "resource_budget": {"trial_cost_nanos": pilot.limits.max_trial_cost_nanos,
                            "experiment_cost_nanos": pilot.limits.max_pilot_cost_nanos},
        "execution_limits": {"turns": pilot.limits.max_steps, "trial_timeout_seconds": pilot.limits.timeout_seconds,
                             "total_tokens": pilot.limits.total_tokens, "retry_slots": pilot.limits.max_retries + 1},
        "dependencies": {name: version(name) for name in
                         ("jsonschema", "attrs", "jsonschema-specifications", "referencing", "rpds-py")},
        "trials": trials, "artifacts": artifacts,
    })
