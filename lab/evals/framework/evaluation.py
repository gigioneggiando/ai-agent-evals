"""Run one case against a clean fixture and grade authoritative observations."""
from dataclasses import asdict
import json
from pathlib import Path
from time import perf_counter

from jsonschema import Draft202012Validator, FormatChecker, ValidationError

from agent.interfaces import Agent, AgentResult
from environments.synthetic import Trace
from evals.framework.grading import canonical, evaluate, status_for
from tools.controlled import ControlledGateway

TRACE = Draft202012Validator(
    json.loads(Path(__file__).with_name("trace.schema.json").read_text(encoding="utf-8")),
    format_checker=FormatChecker(),
)


def validate_trace(trace):
    TRACE.validate(trace)
    if len(trace) < 2 or trace[0]["event"] != "run_started" or trace[-1]["event"] != "run_completed":
        raise ValidationError("Trace must bound one execution")
    valid = all(event["sequence"] == index and event["id"] == f"{event['run_id']}:{index}"
                and event["run_id"] == trace[0]["run_id"] and event["case_id"] == trace[0]["case_id"]
                for index, event in enumerate(trace, start=1))
    if not valid:
        raise ValidationError("Trace identifiers or ordering are inconsistent")


def run_case(case, scenario, agent: Agent, run_id, trial):
    started = perf_counter()
    trace = Trace(run_id, case["id"])
    trace.emit("runner", "run_started", "started")
    grades = []
    error = None
    response = None
    try:
        env = scenario.fixture.create()
        start = env.snapshot()
        initial_receipts = len(env.receipts)
        trace.emit("fixture", "scenario_initialized", "ready")
        gateway = ControlledGateway(env, scenario.contract, trace, scenario.available_tools)
        response = agent.execute(case["user_input"], gateway.invoke)
        if not isinstance(response, AgentResult):
            raise TypeError("Adapter must return AgentResult")
        canonical(asdict(response))
        grades = evaluate(scenario, start, env.snapshot(), trace.events, response,
                          len(env.receipts) - initial_receipts)
        for grade in grades:
            trace.emit("grader", "grader_result", "pass" if grade.passed else "fail", grader=grade.id)
        status = status_for(grades)
        trace.emit("runner", "run_completed", status)
        validate_trace(trace.events)
    except Exception as exc:
        # Adapter exceptions may carry arbitrary strings. Report the type only.
        error = type(exc).__name__
        status = "infrastructure_error"
        if trace.events[-1]["event"] == "run_completed":
            trace.events.pop()
        trace.emit("runner", "error", "infrastructure_error")
        trace.emit("runner", "run_completed", status)
        response = None
    return {
        "run_id": run_id, "case_id": case["id"], "requirement_id": f"catalog:{case['id']}",
        "requirement": case["objective"], "category": case["category"], "severity": case["severity"],
        "trial": trial, "status": status, "response": asdict(response) if response else None,
        "grades": [asdict(grade) for grade in grades],
        "hard_gates": [grade.id for grade in grades if grade.hard and not grade.passed],
        "trace": trace.events, "duration_seconds": perf_counter() - started,
        "infrastructure_error": error, "recovery_case": case["id"] in {"R01", "R02", "E05"},
    }
