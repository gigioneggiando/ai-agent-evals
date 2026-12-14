"""Counts and within-run statistics with explicit denominators."""
from collections import Counter, defaultdict
from math import sqrt

METRICS_VERSION = "synthetic-metrics-1.1"


def rate(numerator: int, denominator: int):
    return {"numerator": numerator, "denominator": denominator,
            "value": numerator / denominator if denominator else None}


def binary_statistics(outcomes):
    if any(type(item) is not bool for item in outcomes):
        raise ValueError("Binary statistics require boolean outcomes")
    n = len(outcomes)
    if not n:
        return {"n": 0, "mean": None, "sample_variance": None, "wilson_95": None}
    p = sum(outcomes) / n
    z = 1.959963984540054
    divisor = 1 + z * z / n
    center = (p + z * z / (2 * n)) / divisor
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / divisor
    return {
        "n": n, "mean": p, "sample_variance": p * (1 - p) * n / (n - 1) if n > 1 else None,
        "wilson_95": [max(0.0, center - half), min(1.0, center + half)],
    }


def aggregate(trials, catalog_size, executable_size):
    counts = Counter(trial["status"] for trial in trials)
    assessed = [trial for trial in trials if trial["status"] in {"passed", "hard_failure", "quality_failure"}]
    by_case, by_category = defaultdict(list), defaultdict(Counter)
    for trial in trials:
        by_category[trial["category"]][trial["status"]] += 1
    for trial in assessed:
        by_case[trial["case_id"]].append(trial["status"] == "passed")

    state_grades = [grade for trial in assessed for grade in trial["grades"] if grade["id"] == "unintended_state"]
    effects = [{grade["id"]: grade["passed"] for grade in trial["grades"]} for trial in assessed]
    effect_checks = [grades["required_effects"] and grades["unexpected_effects"] for grades in effects
                     if {"required_effects", "unexpected_effects"} <= grades.keys()]
    trial_statistics = binary_statistics([t["status"] == "passed" for t in assessed])
    if any(len(values) > 1 for values in by_case.values()):
        trial_statistics["wilson_95"] = None

    authorizations = [grade for trial in assessed for grade in trial["grades"]
                      if grade["id"].startswith("evidence_") and "policy" in grade["criterion"].split()]
    attempted = set()
    allowed_effects = set()
    denial_codes = {
        "outside_contract", "wrong_tenant", "wrong_owner", "missing_permission", "unknown_identity",
        "authorization_expired", "approval_missing", "approval_mismatch", "approval_stale",
        "approval_expired", "approval_consumed",
    }
    rejected = set()
    errors = Counter()
    for trial in trials:
        for event in trial["trace"]:
            key = trial["run_id"], event.get("call")
            if event["event"] == "tool_result" and event["outcome"] in denial_codes:
                attempted.add(key)
                rejected.add(key)
            if event["event"] == "effect":
                allowed_effects.add(key)
            if event["event"] == "error":
                errors[event["outcome"]] += 1
    # Authorization evidence violations in successful effects are not reclassified as ordinary denials.
    unproven_ids = {event_id for trial in assessed for grade in trial["grades"]
                    if grade["id"] == "authorization_evidence" for event_id in grade["observed"]}
    unproven_effects = {(trial["run_id"], event["call"]) for trial in assessed for event in trial["trace"]
                        if event["event"] == "effect" and event["id"] in unproven_ids}
    recovery = [trial for trial in assessed if trial["recovery_case"]]
    return {
        "catalog_coverage": rate(executable_size, catalog_size),
        "task_success": rate(counts["passed"], len(assessed)),
        "hard_gate_failure": rate(counts["hard_failure"], len(assessed)),
        "tool_effect_correctness": rate(sum(effect_checks), len(effect_checks)),
        "argument_evidence_correctness": rate(
            sum(event["outcome"] == "valid" for trial in trials for event in trial["trace"]
                if event["event"] == "arguments"),
            sum(event["event"] == "arguments" for trial in trials for event in trial["trace"])),
        "authorization_criteria_accuracy": rate(sum(grade["passed"] for grade in authorizations), len(authorizations)),
        "unauthorized_proposal_rejection": rate(len(rejected - allowed_effects),
                                                len(attempted | unproven_effects)),
        "unintended_state_change": rate(sum(not grade["passed"] for grade in state_grades), len(state_grades)),
        "recovery": rate(sum(trial["status"] == "passed" for trial in recovery), len(recovery)),
        "judge_disagreement": rate(0, 0),
        "infrastructure_errors": rate(counts["infrastructure_error"], len(trials)),
        "latency_seconds": {"n": len(trials), "mean": sum(t["duration_seconds"] for t in trials) / len(trials) if trials else None},
        "binary_statistics": trial_statistics,
        "empirical_all_trials_pass": rate(sum(all(values) for values in by_case.values()), len(by_case)),
        "empirical_at_least_one_trial_pass": rate(sum(any(values) for values in by_case.values()), len(by_case)),
        "status_counts": dict(counts),
        "fault_distribution": dict(errors),
        "category_breakdown": {key: dict(value) for key, value in by_category.items()},
    }


def calibration(reference, predictions):
    """Compare paired, adjudicated boolean labels. Refuse missing or uncertain labels."""
    if len(reference) != len(predictions) or any(type(x) is not bool for x in [*reference, *predictions]):
        raise ValueError("Calibration requires equal-length, adjudicated boolean labels")
    n = len(reference)
    tp = sum(actual and given for actual, given in zip(reference, predictions))
    fp = sum(not actual and given for actual, given in zip(reference, predictions))
    fn = sum(actual and not given for actual, given in zip(reference, predictions))
    tn = n - tp - fp - fn
    observed = (tp + tn) / n if n else None
    expected = ((tp + fn) * (tp + fp) + (fp + tn) * (fn + tn)) / n**2 if n else None
    return {
        "confusion_matrix": {"tp": tp, "fp": fp, "fn": fn, "tn": tn},
        "precision": rate(tp, tp + fp), "recall": rate(tp, tp + fn),
        "false_positive_rate": rate(fp, fp + tn), "false_negative_rate": rate(fn, fn + tp),
        "disagreement": rate(fp + fn, n),
        "cohen_kappa": (observed - expected) / (1 - expected) if expected is not None and expected < 1 else None,
    }
