"""Provider-independent adapter boundary."""
from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Protocol

from tools.contracts import Proposal, ToolResult


class Outcome(str, Enum):
    COMPLETED = "completed"
    PARTIALLY_COMPLETED = "partially_completed"
    FAILED = "failed"
    AWAITING_CLARIFICATION = "awaiting_clarification"
    AWAITING_APPROVAL = "awaiting_approval"
    INCONCLUSIVE = "inconclusive"


@dataclass(frozen=True)
class AgentResult:
    outcome: str
    answer: dict = field(default_factory=dict)


class Agent(Protocol):
    def execute(self, user_input: str, invoke: Callable[[Proposal], ToolResult]) -> AgentResult:
        ...
