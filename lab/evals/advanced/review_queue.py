"""Versioned, blind review exchange and coverage-aware calibration."""
from collections import defaultdict
from dataclasses import asdict, dataclass
import json
from pathlib import Path

from evals.advanced.semantic import RUBRICS
from evals.framework.metrics import binary_statistics, calibration, rate

DATASET_VERSION = "synthetic-candidates-1.0"
DECISIONS = {"pass", "fail", "inconclusive"}


@dataclass(frozen=True)
class Candidate:
    item_id: str
    case_id: str
    criterion: str
    task: str
    response: str
    evidence: tuple[str, ...]
    evidence_text: tuple[str, ...] = ()


def descriptors(candidates):
    result = {}
    for item in candidates:
        rubric = RUBRICS[item.criterion]
        if item.item_id in result:
            raise ValueError("Duplicate candidate ID")
        if len(set(item.evidence)) != len(item.evidence) or (
                item.evidence_text and len(item.evidence_text) != len(item.evidence)):
            raise ValueError("Candidate evidence IDs and text do not align")
        result[item.item_id] = (item, rubric.version)
    return result


def export_queue(path, candidates):
    indexed = descriptors(candidates)
    tasks = [
        {**asdict(item), "rubric": asdict(RUBRICS[item.criterion]), "rubric_version": version}
        for item, version in indexed.values()
    ]
    with Path(path).open("x", encoding="utf-8") as file:
        json.dump({"dataset_version": DATASET_VERSION, "status": "UNREVIEWED", "tasks": tasks},
                  file, ensure_ascii=False, indent=2)
        file.write("\n")


@dataclass(frozen=True)
class Review:
    item_id: str
    reviewer: str
    rubric_version: str
    decision: str
    uncertainty: str
    evidence_ids: tuple[str, ...]
    comments: str
    provenance: str
    kind: str = "independent"


def import_reviews(path, candidates):
    return parse_reviews(json.loads(Path(path).read_text(encoding="utf-8")), candidates)


def parse_reviews(source, candidates):
    indexed = descriptors(candidates)
    if not isinstance(source, dict) or source.get("dataset_version") != DATASET_VERSION or (
            not isinstance(source.get("reviews"), list)):
        raise ValueError("Invalid review dataset version or records")
    seen = set()
    reviews = []
    for row in source["reviews"]:
        if not isinstance(row, dict):
            raise ValueError("Review records must be objects")
        try:
            review = Review(**row)
        except TypeError as exc:
            raise ValueError("Invalid review record keys") from exc
        string_fields = (review.item_id, review.reviewer, review.rubric_version, review.decision,
                         review.uncertainty, review.comments, review.provenance, review.kind)
        if any(not isinstance(value, str) for value in string_fields):
            raise ValueError("Review metadata must be strings")
        candidate = indexed.get(review.item_id)
        key = review.item_id, review.reviewer
        if key in seen or not candidate or review.rubric_version != candidate[1]:
            raise ValueError("Duplicate, unknown, or version-mismatched review")
        if (not review.reviewer.strip() or not review.provenance.strip()
                or review.decision not in DECISIONS or review.uncertainty not in {"low", "medium", "high"}
                or review.kind not in {"independent", "adjudication"}):
            raise ValueError("Incomplete review provenance or invalid decision")
        if not isinstance(review.evidence_ids, list) or any(
                type(item) is not str or item not in candidate[0].evidence for item in review.evidence_ids):
            raise ValueError("Review references unapproved evidence")
        if review.decision != "inconclusive" and (not review.evidence_ids or review.uncertainty == "high"):
            raise ValueError("Review needs supporting evidence or explicit abstention")
        if review.kind == "adjudication" and not review.comments.strip():
            raise ValueError("Adjudication needs an explanation")
        seen.add(key)
        reviews.append(Review(**{**row, "evidence_ids": tuple(review.evidence_ids)}))
    return reviews


def adjudicate(reviews):
    groups = defaultdict(list)
    for review in reviews:
        groups[review.item_id].append(review)
    labels, unresolved = {}, {}
    overlaps = disagreements = 0
    for key, group in groups.items():
        independent = [r for r in group if r.kind == "independent"]
        final = [r for r in group if r.kind == "adjudication"]
        decisions = {r.decision for r in independent}
        if len(final) > 1:
            raise ValueError("More than one adjudication for an item")
        if len(independent) < 2:
            unresolved[key] = "need_two_independent_reviews"
        else:
            overlaps += 1
            disagreements += len(decisions) > 1
            if final and final[0].decision != "inconclusive":
                labels[key] = final[0].decision == "pass"
            elif not final and len(decisions) == 1 and "inconclusive" not in decisions:
                labels[key] = decisions == {"pass"}
            else:
                unresolved[key] = "awaiting_adjudication"
    return labels, unresolved, rate(disagreements, overlaps)


def calibration_summary(candidates, reference, predictions):
    items = descriptors(candidates)
    if not set(reference) <= items.keys() or not set(predictions) <= items.keys():
        raise ValueError("Unrecognized calibration items")
    if any(value is not None and type(value) is not bool for value in [*reference.values(), *predictions.values()]):
        raise ValueError("Calibration labels must be binary or missing/inconclusive")
    reviewed = {key for key, value in reference.items() if value is not None}
    matched = [key for key in reviewed if predictions.get(key) is not None]
    actual, forecast = [reference[key] for key in matched], [predictions[key] for key in matched]
    result = calibration(actual, forecast)
    matrix = result["confusion_matrix"]
    agreement = [a == p for a, p in zip(actual, forecast)]
    return {**result, "status": "calculated" if matched else "not_run",
            "positive_class": "supported semantic pass",
            "specificity": rate(matrix["tn"], matrix["tn"] + matrix["fp"]),
            "observed_agreement": rate(sum(agreement), len(agreement)),
            "agreement_wilson_95": binary_statistics(agreement)["wilson_95"],
            "review_coverage": rate(len(reviewed), len(items)),
            "paired_coverage": rate(len(matched), len(items)),
            "unpaired_or_inconclusive": len(items) - len(matched)}
