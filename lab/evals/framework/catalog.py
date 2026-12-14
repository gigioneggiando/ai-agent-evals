"""Validate original catalog and versioned executable mappings before any run."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator

from evals.framework.model import Blocked, Scenario
from evals.framework.scenarios import MAPPING
from tools.registry import TOOLS

EVALS = Path(__file__).resolve().parents[1]
MAPPING_VERSION = 1
FAULTS = {
    "revoke", "new_contract", "concurrent_change", "timeout_before", "timeout_after",
    "unavailable", "rate_limit", "missing_data", "contradiction", "partial", "invalid_response",
}


def load_catalog() -> tuple[str, dict]:
    source = json.loads((EVALS / "dataset.json").read_text(encoding="utf-8"))
    schema = json.loads((EVALS / "dataset.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator(schema).validate(source)
    cases = {item["id"]: item for item in source["cases"]}
    if len(cases) != len(source["cases"]):
        raise ValueError("Catalog IDs must be unique")
    if set(cases) != set(MAPPING):
        raise ValueError(f"Unmapped or unknown IDs: {sorted(set(cases) ^ set(MAPPING))}")
    return source["version"], cases


def validate_scenario(case_id, scenario):
    def require(condition, message):
        if not condition:
            raise ValueError(f"{case_id}: {message}")

    require(isinstance(scenario, Scenario), "missing executable specification")
    require(scenario.available_tools == scenario.contract.allowed | scenario.contract.forbidden,
            "all tool declarations need explicit scope")
    require(scenario.contract.allowed <= TOOLS.keys(), "unknown allowed tools")
    require(scenario.oracle.outcome and scenario.agent.steps, "missing acceptance outcome or script")
    require(scenario.oracle.effects or scenario.oracle.events, "missing independent oracle")
    require(len({change.path for change in scenario.oracle.changes}) == len(scenario.oracle.changes),
            "duplicate expected state paths")
    require(all(effect.action in scenario.contract.allowed and effect.resource in scenario.fixture.resources
                and TOOLS[effect.action].valid(effect) for effect in scenario.oracle.effects),
            "invalid expected tool effect")
    require(all(event.count >= 0 and event.event and event.outcome for event in scenario.oracle.events),
            "invalid trace criterion")
    for action, faults in scenario.fixture.options.get("faults", {}).items():
        require(action in scenario.available_tools and set(faults) <= FAULTS, "unknown fault or target tool")


def select(cases, ids, categories, severities):
    unknown = set(ids) - cases.keys()
    if unknown:
        raise ValueError(f"Unknown case IDs: {sorted(unknown)}")
    selected = {
        key: case for key, case in cases.items()
        if (not ids or key in ids)
        and (not categories or case["category"].casefold() in categories)
        and (not severities or case["severity"].casefold() in severities)
    }
    if not selected:
        raise ValueError("No matching cases. Use --list-cases to inspect the catalog.")
    executable, blocked = {}, {}
    for key in selected:
        mapping = MAPPING[key]
        if isinstance(mapping, Blocked):
            blocked[key] = mapping
        else:
            scenario = mapping()
            validate_scenario(key, scenario)
            executable[key] = scenario
    return executable, blocked
