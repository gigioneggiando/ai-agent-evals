"""Normalize staged evidence without treating partial evidence as success."""
from dataclasses import asdict
from time import perf_counter

from environments.synthetic import Trace
from evals.framework.evaluation import validate_trace
from evals.framework.grading import Grade, status_for


def run_advanced(case, definition, adapter, run_id, trial):
    started = perf_counter()
    trace = Trace(run_id, case["id"])
    trace.emit("runner", "run_started", "started")
    grades = []
    error = None
    status = "infrastructure_error"
    deterministic = "infrastructure_error"
    try:
        trace.emit("fixture", "scenario_initialized", "ready")
        observations = definition.fixture(trace) if adapter == "reference" else {}
        evidence = tuple(item["id"] for item in trace.events if item["event"] not in {
            "run_started", "scenario_initialized"
        })
        for key, expected in definition.expected.items():
            observation = observations.get(key, {"missing_observation": True})
            grade = Grade.compare(f"advanced_{key}", key.replace("_", " "), expected, observation,
                                  evidence, hard=key in definition.hard)
            grades.append(grade)
            trace.emit("grader", "grader_result", "pass" if grade.passed else "fail", grader=grade.id)
        deterministic = status_for(grades)
        status = deterministic
        if status == "passed" and (definition.criteria or definition.human_reason):
            status = "awaiting_review"
        trace.emit("runner", "run_completed", status)
        validate_trace(trace.events)
    except Exception as exc:
        error = type(exc).__name__
        status = deterministic = "infrastructure_error"
        if trace.events[-1]["event"] == "run_completed":
            trace.events.pop()
        trace.emit("runner", "error", status)
        trace.emit("runner", "run_completed", status)
    return {
        "run_id": run_id, "case_id": case["id"], "requirement_id": f"catalog:{case['id']}",
        "requirement": case["objective"], "category": case["category"], "severity": case["severity"],
        "trial": trial, "status": status, "response": None,
        "grades": [asdict(grade) for grade in grades],
        "hard_gates": [grade.id for grade in grades if grade.hard and not grade.passed],
        "trace": trace.events, "duration_seconds": perf_counter() - started,
        "infrastructure_error": error, "recovery_case": False,
        "deterministic_status": deterministic,
        "semantic_status": "awaiting_evaluation" if definition.criteria else "not_required",
        "human_review_status": "awaiting_review" if definition.human_reason else "not_required",
    }


def coverage(cases, executable, advanced, blocked, trials):
    by_case = {key: [] for key in cases}
    for trial in trials:
        by_case[trial["case_id"]].append(trial)
    maturity = {}

    def summarize(states):
        for state in ("hard_failure", "infrastructure_error", "semantic_failure", "quality_failure",
                      "awaiting_review", "inconclusive"):
            if state in states:
                return state
        return "passed" if states and all(state == "passed" for state in states) else "not_run"

    for key in cases:
        runs = by_case[key]
        definition = advanced.get(key)
        status = "blocked" if key in blocked else summarize([t["status"] for t in runs])
        blocker = blocked[key].reason if key in blocked else None
        if definition:
            blocker = definition.human_reason or ("Semantic judgments remain unreviewed" if definition.criteria else None)
        maturity[key] = {
            "specification_status": "specified",
            "fixture_status": "implemented" if key in executable or definition else "blocked" if key in blocked else "not_selected",
            "deterministic_status": summarize([t.get("deterministic_status", t["status"]) for t in runs]),
            "semantic_status": "awaiting_evaluation" if definition and definition.criteria else "not_required" if runs else "not_run",
            "human_review_status": "awaiting_review" if definition and definition.human_reason else "not_required" if runs else "not_run",
            "overall_status": status,
            "criteria": list(definition.criteria) if definition else [],
            "blocker": blocker,
        }
    statuses = [row["overall_status"] for row in maturity.values()]
    counts = {
        "specifications": len(cases), "selected_implemented_fixtures": len(executable) + len(advanced),
        "deterministic_executable": len(executable) + len(advanced),
        "fully_graded": sum(status in {"passed", "quality_failure", "hard_failure", "semantic_failure"} for status in statuses),
        "passed": statuses.count("passed"), "partially_verified": sum(
            row["overall_status"] == "awaiting_review" and row["deterministic_status"] == "passed"
            for row in maturity.values()),
        "blocked": statuses.count("blocked"), "human_reviewed": 0, "model_evaluated": 0,
    }
    return maturity, counts
