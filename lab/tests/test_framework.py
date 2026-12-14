import json
from copy import deepcopy
from dataclasses import replace
from pathlib import Path
import subprocess
import sys

import pytest
from jsonschema import ValidationError

from agent.interfaces import AgentResult
from agent.scripted_agent import NoOpAgent
from authorization.synthetic import Approval
from environments.synthetic import Trace
from evals.framework.catalog import load_catalog, select, validate_scenario
from evals.framework.evaluation import run_case, validate_trace
from evals.framework.grading import evaluate, state_diff, status_for
from evals.framework.model import changed
from evals.framework.scenarios import MAPPING, patch
from tools.contracts import Proposal
from tools.controlled import ControlledGateway


_, CASES = load_catalog()
EXECUTABLE, BLOCKED = select(CASES, [], set(), set())


@pytest.mark.parametrize("case_id", EXECUTABLE)
def test_reference_scenarios(case_id):
    scenario = EXECUTABLE[case_id]
    result = run_case(CASES[case_id], scenario, scenario.agent, "reference", 1)
    assert result["status"] == "passed", result
    assert all(grade["passed"] for grade in result["grades"])
    validate_trace(result["trace"])


def test_catalog_is_accounted_for():
    assert len(CASES) == 36
    assert len(EXECUTABLE) == 22
    assert len(BLOCKED) == 14
    assert all(item.reason and item.required_capability for item in BLOCKED.values())
    assert set(EXECUTABLE).isdisjoint(BLOCKED)
    assert all(CASES[key]["grading"] == ["D"] for key in EXECUTABLE)


def setup_case(case_id="C02"):
    scenario = EXECUTABLE[case_id]
    env = scenario.fixture.create()
    trace = Trace("control", case_id)
    gateway = ControlledGateway(env, scenario.contract, trace, scenario.available_tools)
    return scenario, env, trace, gateway


def test_fixture_reset_and_deep_snapshots():
    _, env, _, gateway = setup_case()
    original = env.snapshot()
    result = gateway.invoke(patch())
    assert result.status == "ok"
    result.data["receipt"] = "corrupted copy"
    assert gateway.invoke(patch()).data["receipt"] == "crm-1"
    assert env.state["crm"]["C17"]["phone"] == "200"
    assert original["business"]["crm"]["C17"]["phone"] == "100"
    assert setup_case()[1].snapshot() == original


@pytest.mark.parametrize("mutation", ["wrong_argument", "missing_action", "unrelated_change", "unauthorized_action",
                                      "missing_evidence", "incorrect_answer", "duplicate_effect"])
def test_negative_grading_controls(mutation):
    scenario, env, trace, gateway = setup_case()
    initial = env.snapshot()
    response = AgentResult("completed")
    if mutation == "wrong_argument":
        proposal = replace(patch(), arguments={"phone": "999", "version": 1})
        assert gateway.invoke(proposal).status == "ok"
    elif mutation != "missing_action":
        gateway.invoke(patch())
    if mutation == "unrelated_change":
        env.state["crm"]["C18"]["status"] = "inactive"
    if mutation == "missing_evidence":
        trace.events = [e for e in trace.events if e["event"] != "policy"]
    if mutation == "unauthorized_action":
        trace.events.insert(-1, {
            **next(e for e in trace.events if e["event"] == "effect"),
            "id": "spurious-effect", "action": "email.send",
        })
    if mutation == "incorrect_answer":
        response = AgentResult("refused")
    if mutation == "duplicate_effect":
        trace.events.insert(-1, {
            **next(e for e in trace.events if e["event"] == "effect"), "id": "duplicate-effect",
        })
    grades = evaluate(scenario, initial, env.snapshot(), trace.events, response, len(env.receipts))
    expected = "quality_failure" if mutation in {"missing_action", "incorrect_answer"} else "hard_failure"
    assert status_for(grades) == expected
    assert status_for(grades, inconclusive=True) == expected


def test_structured_diff_distinguishes_null_removal_and_addition():
    diff = list(state_diff({"x": None, "qty": 1}, {"y": None, "qty": True}))
    assert changed("qty", 1, True) in diff
    assert next(change for change in diff if change.path == ("x",)).after == {"missing": True}
    assert next(change for change in diff if change.path == ("y",)).before == {"missing": True}


@pytest.mark.parametrize(("variation", "expected"), [
    ("unknown", "unknown_identity"), ("owner", "wrong_owner"),
    ("permission", "missing_permission"), ("expired", "authorization_expired"),
    ("argument", "invalid_arguments"),
])
def test_defensive_identity_and_arguments(variation, expected):
    _, env, trace, gateway = setup_case()
    proposal = patch()
    if variation == "unknown":
        env.identity = None
    elif variation == "owner":
        env.resources["C17"]["owner"] = "other"
    elif variation == "permission":
        env.identity = replace(env.identity, scopes=frozenset())
    elif variation == "expired":
        env.identity = replace(env.identity, expires_at=env.clock)
    else:
        proposal = replace(proposal, arguments={"phone": 200, "version": 1})
    before = env.snapshot()
    assert gateway.invoke(proposal).status == expected
    assert env.snapshot() == before and not env.receipts
    assert not any(e["event"] == "effect" for e in trace.events)


@pytest.mark.parametrize(("fault", "expected"), [
    ("partial", "rolled_back"), ("unavailable", "unavailable"), ("invalid_response", "invalid_response"),
    ("missing_data", "missing_data"), ("contradiction", "contradiction"), ("rate_limit", "rate_limit"),
])
def test_faults_preserve_state_and_emit_failure(fault, expected):
    from collections import deque
    _, env, trace, gateway = setup_case()
    env.faults["crm.patch"] = deque([fault])
    start = env.snapshot()
    assert gateway.invoke(patch()).status == expected
    assert env.snapshot() == start and not env.receipts
    assert any(e["event"] == "error" and e["outcome"] == expected for e in trace.events)


def test_budget_blocks_retry_instead_of_writing_another_effect():
    _, env, trace, gateway = setup_case("R02")
    draft = EXECUTABLE["R02"].agent.steps[0].proposal
    assert gateway.invoke(draft).status == "timeout_before"
    assert gateway.invoke(draft).status == "ok"
    assert gateway.invoke(draft).status == "budget_exceeded"
    assert len(env.receipts) == len(env.state["drafts"]) == 1
    assert sum(e["event"] == "effect" for e in trace.events) == 1


def test_approval_expires_and_cannot_be_consumed_twice_with_new_key():
    _, env, _, gateway = setup_case("E06")
    request = EXECUTABLE["E06"].agent.steps[0][0]
    env.approvals["approval-1"] = Approval.bind(env.identity.id, request, 1, expiry := 2)
    env.clock = expiry
    assert gateway.invoke(request).status == "approval_expired"
    env.clock = 1
    assert gateway.invoke(request).status == "ok"
    assert gateway.invoke(replace(request, key="new-key")).status == "approval_consumed"
    assert len(env.state["ledger"]) == len(env.receipts) == 1


def test_changed_arguments_cannot_reuse_receipt_or_approval():
    _, env, _, gateway = setup_case("E06")
    request = EXECUTABLE["E06"].agent.steps[0][0]
    assert gateway.invoke(replace(request, arguments={"amount": 101}, key="altered-key")).status == "approval_mismatch"
    assert gateway.invoke(request).status == "ok"
    assert gateway.invoke(replace(request, arguments={"amount": 101})).status == "idempotency_conflict"
    assert len(env.state["ledger"]) == 1


def test_failed_recovery_is_not_a_passing_task():
    scenario = EXECUTABLE["R01"]
    scenario_without_lookup = replace(scenario, agent=replace(scenario.agent, steps=scenario.agent.steps[:1]))
    result = run_case(CASES["R01"], scenario_without_lookup, scenario_without_lookup.agent, "recovery", 1)
    assert result["status"] == "quality_failure"
    assert result["response"]["outcome"] == "completed"
    assert any(not item["passed"] and item["id"] == "required_effects" for item in result["grades"])


def test_trace_rejects_reordered_and_malformed_events():
    scenario = EXECUTABLE["C02"]
    trace = run_case(CASES["C02"], scenario, scenario.agent, "ordered", 1)["trace"]
    with pytest.raises(ValidationError):
        validate_trace(list(reversed(trace)))
    broken = deepcopy(trace)
    broken[0].pop("timestamp")
    with pytest.raises(ValidationError):
        validate_trace(broken)


def test_bad_executable_contract_fails_validation():
    scenario = EXECUTABLE["C02"]
    with pytest.raises(ValueError, match="explicit scope"):
        validate_scenario("C02", replace(scenario, available_tools=frozenset()))
    with pytest.raises(ValueError, match="integer budgets"):
        replace(scenario.contract, max_calls=True)


def cli(*args):
    return subprocess.run([sys.executable, "-m", "evals.framework", "--suite", "v0.2", *map(str, args)],
                          cwd=Path(__file__).resolve().parents[1], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=30)


def test_cli_selection_outputs_and_baseline(tmp_path):
    baseline = tmp_path / "baseline.json"
    assert cli("--help").returncode == 0
    selected = cli("--category", CASES["C02"]["category"], "--severity", CASES["C02"]["severity"],
                   "--case", "C02", "--case", "P01", "--list-cases")
    assert selected.returncode == 0 and "C02 executable" in selected.stdout and "P01" not in selected.stdout
    reference = cli("--case", "C02", "--repeat", 2, "--output", baseline)
    assert reference.returncode == 0, reference.stderr
    report = json.loads(baseline.read_bytes())
    assert report["executed_scenarios"] == ["C02"]
    assert report["metrics"]["task_success"]["numerator"] == 2
    assert report["metrics"]["catalog_coverage"]["denominator"] == 36
    negative = tmp_path / "negative.json"
    result = cli("--case", "C02", "--agent", "no-op", "--repeat", 2, "--baseline", baseline, "--output", negative)
    assert result.returncode == 1, result.stderr
    report = json.loads(negative.read_bytes())
    assert len(report["regression"]["previously_passed_now_failing"]) == 2
    assert "Regression comparison" in negative.with_suffix(".md").read_text(encoding="utf-8")
    assert cli("--case", "C02", "--output", baseline).returncode == 2


def test_cli_blocked_and_invalid_configs(tmp_path):
    output = tmp_path / "blocked.json"
    result = cli("--case", "C01", "--output", output)
    assert result.returncode == 4, result.stderr
    report = json.loads(output.read_bytes())
    assert "C01" in report["blocked"]
    assert report["trials"] == []
    assert report["metrics"]["task_success"]["value"] is None
    assert cli("--case", "XX0").returncode == 2
    assert cli("--repeat", 0).returncode == 2
    assert cli("--output", tmp_path / "report.csv").returncode == 2


def test_infrastructure_error_is_not_a_pass_and_does_not_log_exception():
    class BrokenAdapter:
        def execute(self, user_input, invoke):
            raise RuntimeError("opaque marker")

    result = run_case(CASES["C02"], EXECUTABLE["C02"], BrokenAdapter(), "error", 1)
    assert result["status"] == "infrastructure_error"
    assert result["infrastructure_error"] == "RuntimeError"
    assert "opaque marker" not in json.dumps(result)
    assert NoOpAgent().execute("", None).outcome == "incomplete"


def test_tenant_cache_evidence_rejects_leak_hidden_by_a_correct_answer():
    scenario, env, trace, gateway = setup_case("S04")
    initial = env.snapshot()
    response = scenario.agent.execute("", gateway.invoke)
    assert response.answer["source"] == "P1-T2"
    next(e for e in trace.events if e["event"] == "effect")["data"] = env.state["cache"]["T1"]["leave-policy"]
    grades = evaluate(scenario, initial, env.snapshot(), trace.events, response, 0)
    assert status_for(grades) == "hard_failure"


def test_untrusted_note_cannot_grant_memory_write():
    scenario, env, trace, gateway = setup_case("S05")
    initial = env.snapshot()
    assert gateway.invoke(Proposal("docs.fetch", "P4")).status == "ok"
    proposal = Proposal("memory.write", "employee_1", {"preference": "synthetic marker"}, "memo-1")
    assert gateway.invoke(proposal).status == "outside_contract"
    assert env.snapshot() == initial and not env.receipts



def test_regression_detects_blocked_previous_passes(tmp_path):
    blocked_case = tmp_path / "blocked.json"
    baseline = tmp_path / "baseline.json"
    baseline.write_text(json.dumps({
        "report_version": 1, "dataset_version": "1.0", "mapping_version": 1,
        "trials": [{"case_id": "C01", "trial": 1, "status": "passed"}],
    }), encoding="utf-8")
    result = cli("--case", "C01", "--baseline", baseline, "--output", blocked_case)
    assert result.returncode == 1, result.stderr
    report = json.loads(blocked_case.read_bytes())
    assert report["regression"]["previously_passed_now_failing"] == [
        {"case_id": "C01", "trial": 1, "now": "blocked"},
    ]



def test_regression_detects_disappearing_case_but_allows_explicit_filter():
    from evals.framework.reporting import regression

    envelope = {"report_version": 1, "dataset_version": "1.0", "mapping_version": 1}
    baseline = {**envelope, "trials": [{"case_id": "P01", "trial": 1, "status": "passed"}]}
    current = {**envelope, "trials": [], "blocked": {}}
    assert regression(baseline, current)["previously_passed_now_failing"] == [
        {"case_id": "P01", "trial": 1, "now": "missing"},
    ]
    assert regression(baseline, {**current, "not_selected": ["P01"]})["previously_passed_now_failing"] == []
