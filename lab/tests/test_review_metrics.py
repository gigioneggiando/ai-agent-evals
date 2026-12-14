import json

import pytest
from jsonschema import ValidationError

from evals.framework.grading import status_for
from evals.framework.metrics import binary_statistics, calibration, rate
from evals.framework.review import (
    JudgeRequest, MockJudge, ReviewTask, export_tasks, import_annotations, inspect_judgment,
)


TASK = ReviewTask("C01", "grounding", "Check approved synthetic evidence", "Summarize document",
                  "Synthetic answer", ("P1",))
VALID = {"criterion": "grounding", "score": 4, "max_score": 5, "passed": True,
         "evidence": ["P1"], "violations": [], "uncertainty": "low"}


def test_statistical_boundaries_and_small_sample():
    assert rate(0, 0)["value"] is None
    assert binary_statistics([])["mean"] is None
    assert binary_statistics([True])["sample_variance"] is None
    result = binary_statistics([True, False, True, False])
    assert result["n"] == 4
    assert result["mean"] == 0.5
    assert result["sample_variance"] == pytest.approx(1/3)
    assert result["wilson_95"] == pytest.approx([0.15004, 0.84996], abs=1e-5)
    assert binary_statistics([True, True])["wilson_95"][1] == pytest.approx(1)
    with pytest.raises(ValueError):
        binary_statistics([1])


def test_calibration_metrics_and_undefined_kappa():
    result = calibration([True, True, False, False], [True, False, True, False])
    assert result["confusion_matrix"] == {"tp": 1, "fp": 1, "fn": 1, "tn": 1}
    for name in ("precision", "recall", "false_positive_rate", "false_negative_rate", "disagreement"):
        assert result[name]["value"] == 0.5
    assert result["cohen_kappa"] == 0
    assert calibration([True, True], [True, True])["cohen_kappa"] is None
    with pytest.raises(ValueError):
        calibration([True], [False, True])


def test_mock_judge_outcomes_and_uncertainty():
    request = JudgeRequest(TASK, 3, 5)
    assert inspect_judgment(MockJudge(VALID), request)["status"] == "passed"
    assert inspect_judgment(MockJudge({**VALID, "uncertainty": "high"}), request)["status"] == "inconclusive"
    assert status_for([], inconclusive=True) == "inconclusive"
    failed = dict(VALID, score=2, passed=False, violations=["unsupported claim"])
    assert inspect_judgment(MockJudge(failed), request)["status"] == "failed"


@pytest.mark.parametrize("change", [
    {"passed": "yes"}, {"score": 6}, {"criterion": "different"}, {"passed": False},
    {"evidence": ["out of scope"]}, {"evidence": []}, {"violations": ["unsupported"]},
])
def test_judge_rejects_malformed_and_contradictory_outcomes(change):
    with pytest.raises((ValueError, ValidationError)):
        inspect_judgment(MockJudge({**VALID, **change}), JudgeRequest(TASK, 3, 5))


def test_review_exchange_binds_annotations_to_tasks(tmp_path):
    path = tmp_path / "tasks.json"
    export_tasks(path, [TASK])
    assert json.loads(path.read_bytes())["tasks"][0]["approved_evidence"] == ["P1"]
    annotation = {"scenario_id": "C01", "criterion": "grounding", "reviewer_decision": "inconclusive",
                  "reviewer_uncertainty": "high", "comments": "Synthetic example", "adjudication": "pending"}
    reviews = tmp_path / "reviews.json"
    reviews.write_text(json.dumps({"schema_version": 1, "annotations": [annotation]}), encoding="utf-8")
    assert import_annotations(reviews, [TASK])[("C01", "grounding")].adjudication == "pending"
    reviews.write_text(json.dumps({"schema_version": 1, "annotations": [annotation, annotation]}), encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate"):
        import_annotations(reviews, [TASK])
