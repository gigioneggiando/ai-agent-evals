"""Criterion-level comparisons of private adjudicated labels and judge outputs."""
from itertools import product

from evals.advanced.review_queue import DATASET_VERSION, calibration_summary, descriptors
from evals.advanced.semantic import Evidence, ReviewInput, RUBRICS, validate_judgment
from evals.experiment.review import queue, reference_labels, split_for
from evals.framework.metrics import rate


def kappa(pairs, classes, *, ordinal=False):
    if not pairs:
        return None

    def disagreement(left, right):
        return (classes.index(left) - classes.index(right)) ** 2 if ordinal else int(left != right)

    observed = sum(disagreement(a, b) for a, b in pairs) / len(pairs)
    expected = sum(disagreement(x[0], y[1]) for x, y in product(pairs, repeat=2)) / len(pairs)**2
    return 1 - observed / expected if expected else None


def calibrate(reviews, anchors, prediction_file, split):
    if split not in {"calibration", "evaluation"}:
        raise ValueError("Select exactly one versioned split")
    items = [item for item in queue() if split_for(item.case_id) == split]
    index = descriptors(items)
    actual, scores, unresolved, _ = reference_labels(reviews, anchors)
    reference = {key: value for key, value in actual.items() if key in index}
    metadata, predictions, ordinal = None, {}, {}
    if prediction_file is not None:
        required = {"dataset_version", "split", "judge", "provenance", "judgments"}
        if (not isinstance(prediction_file, dict) or set(prediction_file) != required
                or prediction_file["dataset_version"] != DATASET_VERSION or prediction_file["split"] != split
                or prediction_file["provenance"] not in ("model_generated", "offline_mock")
                or not isinstance(prediction_file["judgments"], dict)):
            raise ValueError("Invalid prediction format, provenance or split")
        metadata = prediction_file["judge"]
        if (not isinstance(metadata, dict) or set(metadata) != {"provider", "model", "version", "configuration"}
                or any(not isinstance(value, str) or not value.strip() for value in metadata.values())):
            raise ValueError("Judge identity, revision and configuration are required")
        for key, judgment in prediction_file["judgments"].items():
            if key not in index:
                raise ValueError("Judgment outside the selected split")
            candidate, _ = index[key]
            request = ReviewInput(
                RUBRICS[candidate.criterion], "Score only the approved evidence.",
                candidate.task, tuple(Evidence(i, "approved", t) for i, t in zip(candidate.evidence, candidate.evidence_text)),
                candidate.response,
            )
            result = validate_judgment(request, judgment)
            if result["status"] == "inconclusive":
                predictions[key] = None
            else:
                predictions[key] = result["status"] == "passed"
                ordinal[key] = result["score"]

    def compare(subset):
        keys = {item.item_id for item in subset}
        refs = {key: reference[key] for key in keys & reference.keys()}
        preds = {key: predictions[key] for key in keys & predictions.keys()}
        result = calibration_summary(subset, refs, preds)
        paired_cases = [index[key][0].case_id for key in refs if preds.get(key) is not None]
        if len(set(paired_cases)) != len(paired_cases):
            result["agreement_wilson_95"] = None
        pairs = [(scores[key], ordinal[key]) for key in refs.keys() & ordinal.keys() if scores[key] is not None]
        independent = [[r.decision for r in reviews if r.item_id == key and r.kind == "independent"] for key in keys]
        reviewed = [pair for pair in independent if len(pair) == 2]
        return {
            **result, "eligible": len(keys), "predictions_missing": len(keys) - len(preds),
            "judge_inconclusive": rate(sum(value is None for value in preds.values()), len(preds)),
            "ordinal_pairs": len(pairs), "quadratic_weighted_kappa": kappa(pairs, (0, 1, 2), ordinal=True),
            "reviewer_pair_coverage": rate(len(reviewed), len(keys)),
            "reviewer_agreement": rate(sum(a == b for a, b in reviewed), len(reviewed)),
            "reviewer_cohen_kappa": kappa(reviewed, ("pass", "fail", "inconclusive")),
            "unresolved": {key: unresolved[key] for key in sorted(keys & unresolved.keys())},
        }

    aggregate = compare(items)
    provenance = prediction_file["provenance"] if prediction_file else None
    empirical_status = "CALCULATED" if aggregate["status"] == "calculated" and provenance == "model_generated" else "NOT RUN"
    return {
        "dataset_version": DATASET_VERSION, "split": split, "judge": metadata, "provenance": provenance,
        "rubric_versions": {item.criterion: index[item.item_id][1] for item in items},
        "empirical_calibration": empirical_status, "aggregate": aggregate,
        "criteria": {criterion: compare([item for item in items if item.criterion == criterion])
                     for criterion in sorted({item.criterion for item in items})},
    }
