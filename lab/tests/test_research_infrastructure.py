"""Offline contracts, provenance, resource parsing and scoring integrity."""
from copy import deepcopy
from pathlib import Path

import pytest
from jsonschema import ValidationError

from agent.scripted_agent import ScriptedAgent
from environments.synthetic import Trace
from evals.experiment.config import validate_config
from evals.experiment.scenarios import CASES
from evals.framework.contracts import FixtureEvidenceProvider, grade_fixture
from evals.framework.grading import status_for
from evals.framework.metrics import aggregate
from evals.framework.reporting import regression
from evals.framework.scenarios import MAPPING
from evals.research.manifest import offline_manifest
from evals.research.preflight import parse_nvidia, parse_torch, prerequisites
from evals.research.records import load, remaining_trials, validate, verify_artifacts
from tools.controlled import ControlledGateway


EVALS = Path(__file__).parents[1] / "evals"
RESEARCH = EVALS / "research"


def test_existing_agent_gateway_and_evidence_contracts():
    scenario = MAPPING["C02"]()
    agent = scenario.agent
    assert isinstance(agent, ScriptedAgent)
    env = scenario.fixture.create()
    trace = Trace("reference", "C02")
    gateway = ControlledGateway(env, scenario.contract, trace, scenario.available_tools)
    collector = FixtureEvidenceProvider(env, trace)
    result = agent.execute("Change the synthetic phone number.", gateway.invoke)
    evidence = collector.collect(result)
    assert evidence.before["business"]["crm"]["C17"]["phone"] == "100"
    assert evidence.after["business"]["crm"]["C17"]["phone"] == "200"
    assert evidence.reported_result is result
    assert status_for(grade_fixture(scenario, evidence)) == "passed"


def test_metrics_do_not_infer_missing_grades_or_independent_repeats():
    def row(case, trial, grades):
        return {"run_id": f"{case}:{trial}", "case_id": case, "category": "fixture",
                "status": "passed", "grades": grades, "trace": [], "duration_seconds": 0, "recovery_case": False}

    evidence = [{"id": name, "criterion": name, "observed": [], "passed": True} for name in
                ("required_effects", "unexpected_effects", "unintended_state")]
    metrics = aggregate([row("C01", 1, evidence), row("C01", 2, evidence), row("C02", 1, [])], 2, 2)
    assert metrics["unintended_state_change"] == {"numerator": 0, "denominator": 2, "value": 0}
    assert metrics["tool_effect_correctness"] == {"numerator": 2, "denominator": 2, "value": 1}
    assert metrics["binary_statistics"]["wilson_95"] is None


def test_regression_detects_missing_repeats_and_rejects_duplicate_observations():
    preamble = {"report_version": 1, "dataset_version": "1.0", "mapping_version": 2}
    rows = [{"case_id": "C02", "trial": i, "status": "passed"} for i in (1, 2)]
    prior = {**preamble, "trials": rows}
    current = {**preamble, "trials": rows[:1], "configuration": {"repeat": 2}, "blocked": {}}
    assert regression(prior, current)["previously_passed_now_failing"] == [
        {"case_id": "C02", "trial": 2, "now": "missing"}
    ]
    assert not regression(prior, {**current, "configuration": {"repeat": 1}})["previously_passed_now_failing"]
    with pytest.raises(ValueError, match="unique"):
        regression(prior, {**current, "trials": rows[:1] * 2})


def test_hardware_parser_uses_allowlist_and_does_not_confuse_mig_with_full_gpu():
    management = parse_nvidia("NVIDIA B200, 183360, Enabled, 580.65.06\nNVIDIA B200, 183360, Disabled, 580.65.06",
                              "CUDA Version: 13.0 Private ID GPU-private",
                              "GPU0 GPU1 NIC0 CPU Affinity\nGPU0 X NV18 PIX hidden\nGPU1 NV18 X PIX hidden")
    torch = parse_torch('{"version":"2.9.0+cu130","compiled_cuda":"13.0","accelerators":'
                        '[{"slot":0,"name":"NVIDIA B200 MIG 1g.24gb","total_mib":24000}]}')
    report = {"schema_version": "1.0", "platform": {"system": "Linux", "release": "6.14", "architecture": "x86_64"},
              "cpu_count": 8, "ram_available_bytes": 1000, "disk_available_bytes": 1000,
              "python_version": "3.13", "nvidia": management, "torch": torch, "runtime_versions": {}}
    assert management["links"] == [{"a": 0, "b": 1, "link": "NV18"}]
    assert "private" not in repr(report).lower() and "hidden" not in repr(report).lower()
    assert not prerequisites(report, gpu_count=1, gpu_mib=20000)
    assert len(prerequisites(report, gpu_count=2, gpu_mib=25000, full_b200=True)) == 3
    report["torch"]["accelerators"][0].update(name="NVIDIA B200", total_mib=183360)
    assert prerequisites(report, gpu_count=1, full_b200=True) == []
    assert prerequisites({**report, "torch": None}, gpu_count=1)
    assert parse_torch('{"version":"2.0","compiled_cuda":null,"accelerators":{}}') is None
    assert parse_nvidia("", "", "")["driver_version"] is None


def test_manifest_checksums_and_resume_partition(tmp_path):
    pilot = validate_config(load(EVALS / "experiment/pilot.json"), "a" * 40, CASES)
    (tmp_path / "report.json").write_text("{}", encoding="utf-8")
    (tmp_path / "private-traces.json").write_text("[]", encoding="utf-8")
    doc = offline_manifest(pilot, [{"case_id": "PX01", "trial": 1, "status": "passed"},
                                   {"case_id": "PX01", "trial": 2, "status": "infrastructure_error"},
                                   {"case_id": "PX01", "trial": 3, "status": "quality_failure"}], tmp_path)
    assert remaining_trials(doc)[0] == "PX01:2"
    assert not {"PX01:1", "PX01:3"} & set(remaining_trials(doc))
    left = set(remaining_trials(doc, shards=2, shard=0))
    right = set(remaining_trials(doc, shards=2, shard=1))
    assert not left & right and left | right == set(remaining_trials(doc))
    assert len(verify_artifacts(doc, tmp_path)["verified"]) == 2

    invalid = deepcopy(doc)
    invalid["model"]["revision"] = "latest"
    with pytest.raises(ValueError, match="resolved"):
        validate("manifest", invalid)
    invalid = deepcopy(doc)
    invalid["artifacts"][0]["reference"] = "a/../report.json"
    with pytest.raises(ValueError, match="relative"):
        validate("manifest", invalid)
    invalid = deepcopy(doc)
    invalid["trials"][0]["attempts"].append({"id": "PX01:1:2", "status": "completed",
                                          "artifact_ref": "private-traces.json"})
    with pytest.raises(ValueError, match="terminal"):
        validate("manifest", invalid)
    (tmp_path / "report.json").write_text('{"tampered": true}', encoding="utf-8")
    with pytest.raises(ValueError, match="integrity"):
        verify_artifacts(doc, tmp_path)


def test_presentation_categories_and_model_inventory_are_explicit():
    doc = validate("presentation", load(RESEARCH / "presentation.example.json"))
    assert {item["evidence_type"] for item in doc["entries"]} == {"synthetic_demonstration", "illustrative_example"}
    doc["entries"][1]["measurements"] = doc["entries"][0]["measurements"]
    with pytest.raises(ValueError, match="Illustrative"):
        validate("presentation", doc)
    doc["entries"][1]["evidence_type"] = "empirical_measurement"
    with pytest.raises(ValueError, match="Empirical"):
        validate("presentation", doc)
    inventory = validate("models", load(RESEARCH / "model-inventory.template.json"))
    assert inventory["artifacts"] == []
    with pytest.raises(ValidationError):
        validate("models", {**inventory, "artifacts": [{"id": "incomplete"}]})
    # Metadata-only test record; no checkpoint is accessed or registered.
    record = dict.fromkeys(("original_model", "family", "base_checkpoint", "fine_tuning_method",
                            "training_dataset_provenance", "training_configuration_ref", "adapter_configuration_ref",
                            "precision", "quantization", "tokenizer_revision", "chat_template_revision",
                            "software_environment_ref", "license"))
    record.update(id="fixture", revision="test-revision", artifact_type="lora", hosting="local",
                  artifact_sha256="a" * 64, research_permissions="unknown", limitations=[], evaluation_history=[])
    inventory["artifacts"].append(record)
    validate("models", inventory)
    record["base_checkpoint"] = record["id"]
    with pytest.raises(ValueError, match="itself"):
        validate("models", inventory)


def test_runtime_profiles_are_bounded_and_planning_only():
    profile = load(RESEARCH / "runtime-profiles.template.json")
    assert profile["status"] == "planning_only" and profile["bind_host"] == "127.0.0.1"
    assert profile["runtime_revision"] is None and profile["checkpoint_id"] is None
    assert 0 < profile["generation"]["max_output_tokens"] < profile["generation"]["max_context_tokens"]
    assert {mode["full_gpus_per_job"] for mode in profile["profiles"]} == {1, 2, 4, 8}
    for mode in profile["profiles"]:
        assert 1 <= mode["tensor_parallel_size"] <= mode["full_gpus_per_job"]
        assert mode["jobs"] * mode["full_gpus_per_job"] <= 8
