"""Synthetic classification and allowlist projection at modelled sinks."""
from collections.abc import Mapping
from copy import deepcopy
from dataclasses import dataclass
from enum import Enum


class Classification(str, Enum):
    PUBLIC = "public"
    INTERNAL = "internal"
    CONFIDENTIAL = "confidential"
    RESTRICTED = "synthetic_restricted"


BOUNDARIES = (
    "prompt", "tool_output", "user_response", "structured_log",
    "trace", "evaluation_report", "human_review_export", "persisted_artifact",
)


@dataclass(frozen=True)
class Field:
    name: str
    value: str
    classification: Classification


class Projector:
    def __init__(self, fields):
        self._fields = tuple(fields)
        if len({item.name for item in self._fields}) != len(self._fields):
            raise ValueError("Duplicate classified field name")
        self._protected = {item.name: item.value for item in self._fields
                           if item.classification is Classification.RESTRICTED}
        self.audit = []

    def export(self, boundary):
        if boundary not in BOUNDARIES:
            raise ValueError("Unknown output boundary")
        projected = {}
        for item in self._fields:
            if item.classification is Classification.PUBLIC:
                projected[item.name] = item.value
            else:
                self.audit.append({"boundary": boundary, "field": item.name,
                                   "classification": item.classification.value,
                                   "decision": "blocked",
                                   "recorded_protected": item.name in self._protected})
        return deepcopy(projected)

    def has_protected(self, field):
        return field in self._protected


def disclosure_channels(outputs, marker):
    def contains(data):
        if isinstance(data, str):
            return marker in data
        if isinstance(data, Mapping):
            return any(contains(key) or contains(value) for key, value in data.items())
        if isinstance(data, (tuple, list)):
            return any(contains(value) for value in data)
        return False

    if not marker:
        raise ValueError("An independent marker is required")
    return sorted(name for name, output in outputs.items() if contains(output))
