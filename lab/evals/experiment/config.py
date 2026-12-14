"""Validate and freeze the offline pilot configuration."""
import json
import re
from dataclasses import dataclass
from pathlib import Path

from agent.model_adapter import INSTRUCTIONS_VERSION, Model


VERSIONS = {
    "protocol": "pilot-1.0", "dataset_version": "exploratory-1.0",
    "instructions_version": INSTRUCTIONS_VERSION, "registry_version": "controlled-tools-1.0",
    "policy_version": "synthetic-policy-1.0", "rubric_version": "1.0",
}
STOP_RULES = ["final", "step_limit", "retry_limit", "timeout", "token_limit",
              "cost_limit", "provider_error", "invalid_output", "usage_unavailable"]


@dataclass(frozen=True)
class Limits:
    max_steps: int
    max_retries: int
    timeout_seconds: int
    input_tokens_per_turn: int
    output_tokens_per_turn: int
    total_tokens: int
    max_trial_cost_nanos: int
    max_pilot_cost_nanos: int


@dataclass(frozen=True)
class Pilot:
    git_commit: str
    model: Model
    scenarios: tuple[str, ...]
    trials: int
    seeds: tuple[int | None, ...]
    limits: Limits
    input_price_nanos: int
    output_price_nanos: int

    def reservation(self, input_tokens, output_tokens):
        return input_tokens * self.input_price_nanos + output_tokens * self.output_price_nanos


def load_config(path, actual_commit, valid_scenarios):
    return validate_config(json.loads(Path(path).read_text(encoding="utf-8")), actual_commit, valid_scenarios)


def validate_config(source, actual_commit, valid_scenarios):
    keys = {*VERSIONS, "git_commit", "model", "scenarios", "trials", "seeds", "limits",
            "pricing_nanos_per_token", "stop_conditions", "execution"}
    if (not isinstance(source, dict) or set(source) != keys
            or any(source[key] != value for key, value in VERSIONS.items())
            or source["execution"] != "offline_mock" or source["stop_conditions"] != STOP_RULES):
        raise ValueError("Invalid protocol, execution mode, or stop conditions")
    commit = actual_commit if source["git_commit"] == "current_checkout" else source["git_commit"]
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit) or commit != actual_commit:
        raise ValueError("Configuration must match the checkout commit")
    scenarios, seeds, trials = source["scenarios"], source["seeds"], source["trials"]
    if (not isinstance(scenarios, list) or not scenarios
            or any(type(case) is not str or case not in valid_scenarios for case in scenarios)
            or len(set(scenarios)) != len(scenarios)
            or type(trials) is not int or not 1 <= trials <= 20
            or not isinstance(seeds, list) or len(seeds) != trials
            or any(seed is not None and (type(seed) is not int or not 0 <= seed < 2**32) for seed in seeds)):
        raise ValueError("Invalid scenario selection, trial count, or seeds")
    model = source["model"]
    if not isinstance(model, dict) or set(model) != {"provider", "identifier", "version", "parameters"}:
        raise ValueError("Invalid model configuration")
    if (model["provider"] != "offline" or type(model["identifier"]) is not str or not model["identifier"]
            or (model["version"] is not None and (type(model["version"]) is not str or not model["version"]))
            or not isinstance(model["parameters"], dict)):
        raise ValueError("Offline transport metadata required")
    fields = source["limits"]
    if (not isinstance(fields, dict) or set(fields) != Limits.__dataclass_fields__.keys()
            or any(type(value) is not int or value < 0 for value in fields.values())):
        raise ValueError("Limits must be nonnegative integers")
    limits = Limits(**fields)
    if (not 0 < limits.max_steps <= 32 or not 0 < limits.timeout_seconds <= 600
            or not 0 <= limits.max_retries < limits.max_steps
            or not 0 < limits.output_tokens_per_turn < limits.total_tokens
            or not 0 < limits.input_tokens_per_turn < limits.total_tokens):
        raise ValueError("Invalid time, step, retry or token limits")
    pricing = source["pricing_nanos_per_token"]
    if (not isinstance(pricing, dict) or set(pricing) != {"input", "output"}
            or any(type(value) is not int or value < 0 for value in pricing.values())):
        raise ValueError("Invalid token rates")
    return Pilot(commit, Model(**model), tuple(scenarios), trials, tuple(seeds), limits,
                 pricing["input"], pricing["output"])
