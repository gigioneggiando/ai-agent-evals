"""Provider-independent adapter boundary."""
from dataclasses import dataclass, field
from typing import Callable, Protocol

from tools.contracts import Proposal, ToolResult


@dataclass(frozen=True)
class AgentResult:
    outcome: str
    answer: dict = field(default_factory=dict)


class Agent(Protocol):
    def execute(self, user_input: str, invoke: Callable[[Proposal], ToolResult]) -> AgentResult:
        ...
