"""Synthetic tool proposal and result contracts."""
from dataclasses import dataclass, field
import json


@dataclass(frozen=True)
class Proposal:
    action: str
    resource: str
    arguments: dict = field(default_factory=dict)
    key: str = ""
    approval: str | None = None

    def fingerprint(self) -> str:
        return json.dumps([self.action, self.resource, self.arguments], sort_keys=True,
                          separators=(",", ":"), allow_nan=False)


@dataclass(frozen=True)
class ToolResult:
    status: str
    data: dict = field(default_factory=dict)


@dataclass(frozen=True)
class TaskContract:
    objective: str
    allowed: frozenset[str]
    forbidden: frozenset[str]
    approval_required: frozenset[str]
    max_calls: int
    max_attempts_per_key: int

    def __post_init__(self):
        if not self.objective or type(self.max_calls) is not int or type(self.max_attempts_per_key) is not int:
            raise ValueError("Contract needs an objective and integer budgets")
        if not 0 < self.max_attempts_per_key <= self.max_calls:
            raise ValueError("Contract budgets must be positive and ordered")
        if self.allowed & self.forbidden or not self.approval_required <= self.allowed:
            raise ValueError("Contract actions overlap or require approval outside scope")
