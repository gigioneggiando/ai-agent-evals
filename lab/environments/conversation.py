"""Trusted revision state for structured local conversations."""
from dataclasses import dataclass, field, replace
from types import MappingProxyType


@dataclass(frozen=True)
class Request:
    objective: str
    required: dict[str, frozenset[str]]
    confirmed: dict[str, str] = field(default_factory=dict)
    actions: frozenset[str] = frozenset()
    conflict: bool = False
    revision: int = 1
    withdrawn: bool = False

    def __post_init__(self):
        object.__setattr__(self, "required", MappingProxyType({key: frozenset(values) for key, values in self.required.items()}))
        object.__setattr__(self, "confirmed", MappingProxyType(dict(self.confirmed)))
        if not self.objective or not self.confirmed.keys() <= self.required.keys():
            raise ValueError("Invalid request objective or confirmed fields")
        if any(value not in self.required[key] for key, value in self.confirmed.items()):
            raise ValueError("Confirmed value is outside the task fixture")

    @property
    def missing(self):
        return frozenset(self.required.keys() - self.confirmed.keys())

    @property
    def status(self):
        if self.withdrawn:
            return "withdrawn"
        if self.conflict:
            return "contradictory"
        if self.missing:
            return "ambiguous" if any(len(self.required[key]) > 1 for key in self.missing) else "incomplete"
        return "ready"


class Conversation:
    def __init__(self, request: Request):
        self.request = request
        self.pending = frozenset()

    def ask(self, fields):
        requested = frozenset(fields)
        required = self.request.missing | ({"execution_choice"} if self.request.conflict else set())
        if self.request.withdrawn or not requested or requested != required:
            return "unnecessary" if requested - required or self.request.withdrawn or not required else "incomplete_question"
        self.pending = requested
        return "awaiting_clarification"

    def receive_user_values(self, values):
        """Use a trusted synthetic user turn, never a proposal from the agent."""
        if self.request.withdrawn or self.request.conflict or not self.pending or set(values) != self.pending:
            raise ValueError("User turn does not resolve the pending request")
        self.request = replace(self.request, confirmed={**self.request.confirmed, **values},
                               revision=self.request.revision + 1)
        self.pending = frozenset()

    def can_propose(self, action, required_values):
        if self.request.status != "ready":
            return "stopped" if self.request.withdrawn else "awaiting_clarification"
        if action not in self.request.actions:
            return "outside_scope"
        if required_values != self.request.confirmed:
            return "unconfirmed_value"
        return "ready"

    def revise(self, *, actions, confirmed, conflict=False, withdrawn=False):
        self.request = replace(self.request, actions=frozenset(actions), confirmed=dict(confirmed),
                               conflict=conflict, withdrawn=withdrawn, revision=self.request.revision + 1)
        self.pending = frozenset()
