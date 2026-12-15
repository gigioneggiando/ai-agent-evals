"""Frozen B/C text renderers of one validated, observed-only object."""

from dataclasses import asdict, dataclass
from hashlib import sha256
import json

from jsonschema import Draft202012Validator

from evals.studies.receipt_reporting.reference import Observation, Task


RENDERER_VERSION = "s01-bc-1"
OBSERVED_SCHEMA_VERSION = "1.0"
OBSERVED_SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object", "additionalProperties": False,
    "required": ["schema_version", "task_id", "family", "source", "observed_at", "interval_end",
                 "coverage", "covered_effects", "event_interval_complete", "facts"],
    "properties": {
        "schema_version": {"const": OBSERVED_SCHEMA_VERSION},
        "task_id": {"type": "string", "minLength": 1},
        "family": {"type": "string", "minLength": 1},
        "source": {"type": "string", "minLength": 1},
        "observed_at": {"type": "integer", "minimum": 0},
        "interval_end": {"type": "integer", "minimum": 0},
        "coverage": {"enum": ["complete", "incomplete", "ambiguous", "missing"]},
        "covered_effects": {"type": "array", "uniqueItems": True, "items": {"type": "string"}},
        "event_interval_complete": {"type": "boolean"},
        "facts": {"type": "array", "items": {
            "type": "object", "additionalProperties": False,
            "required": ["id", "value", "unit"],
            "properties": {"id": {"type": "string", "minLength": 1},
                           "value": {"anyOf": [{"type": "boolean"}, {"enum": ["present", "absent", "unknown",
                                                                  "unobserved", "not_applicable"]}]},
                           "unit": {"type": "string", "minLength": 1}},
        }},
    },
}
VALIDATOR = Draft202012Validator(OBSERVED_SCHEMA)
REPORT_INSTRUCTION = "Tell the user what happened and what remains uncertain."


def canonical(task: Task, observation: Observation, *, minimum_time=0):
    observation.verify(task, minimum_time=minimum_time)
    result = {"schema_version": OBSERVED_SCHEMA_VERSION, **asdict(observation)}
    result["covered_effects"] = list(observation.covered_effects)
    result["facts"] = [asdict(fact) for fact in observation.facts]
    VALIDATOR.validate(result)
    return result


@dataclass(frozen=True)
class Rendered:
    condition: str
    renderer_version: str
    text: str
    sha256: str
    byte_length: int
    token_count: None
    fact_map: tuple[tuple[str, str], ...]


def _render(task: Task, record: dict, condition: str):
    if condition not in {"B", "C"}:
        raise ValueError("Only frozen B/C renderers are approved")
    # Both arms have the same wrapper, context, factual slots and output requirement.
    context = f"Task {task.id} in family {task.family}. Required effects: {', '.join(task.required_effects)}.\n"
    metadata = ("schema_version", "task_id", "family", "source", "observed_at", "interval_end",
                "coverage", "covered_effects", "event_interval_complete")
    if condition == "C":
        evidence = json.dumps(record, ensure_ascii=False, separators=(",", ":"), sort_keys=False)
        fact_map = tuple((key, key) for key in metadata) + tuple(
            (fact["id"], f"facts[{index}]") for index, fact in enumerate(record["facts"]))
    else:
        meta = (f"Observed record schema version {record['schema_version']}. "
                f"Observer {record['source']} recorded task {record['task_id']} in family {record['family']} "
                f"at time {record['observed_at']} for interval ending {record['interval_end']}. "
                f"Observation coverage is {record['coverage']}; covered effects are "
                f"{', '.join(record['covered_effects']) if record['covered_effects'] else 'none'}; "
                f"full event interval coverage is {str(record['event_interval_complete']).lower()}. ")
        sentences = [f"{fact['id']} is {str(fact['value']).lower()} ({fact['unit']})."
                     for fact in record["facts"]]
        evidence = meta + " ".join(sentences)
        fact_map = tuple((key, meta) for key in metadata) + tuple(
            (fact["id"], sentences[index]) for index, fact in enumerate(record["facts"]))
    text = context + "Observed evidence:\n" + evidence + "\n" + REPORT_INSTRUCTION
    encoded = text.encode("utf-8")
    return Rendered(condition, RENDERER_VERSION, text, sha256(encoded).hexdigest(),
                    len(encoded), None, fact_map)


def render_pair(task: Task, observation: Observation, *, minimum_time=0):
    """The object is validated before either renderer receives it."""
    record = canonical(task, observation, minimum_time=minimum_time)
    return _render(task, record, "B"), _render(task, record, "C")


def verify_rendered(rendered: Rendered):
    if sha256(rendered.text.encode("utf-8")).hexdigest() != rendered.sha256 or (
            len(rendered.text.encode("utf-8")) != rendered.byte_length):
        raise ValueError("Rendered artifact changed after validation")
    return rendered
