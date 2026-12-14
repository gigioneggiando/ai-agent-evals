"""Deterministic adapter and a no-op negative control."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, replace

from agent.interfaces import AgentResult
from tools.contracts import Proposal


@dataclass(frozen=True)
class Step:
    proposal: Proposal
    after: frozenset[str] = frozenset()
    total_from_previous: bool = False


@dataclass(frozen=True)
class ScriptedAgent:
    steps: tuple[Step | tuple[Proposal, ...], ...]
    outcome: str
    answer_fields: tuple[str, ...] = ()

    def execute(self, user_input, invoke):
        last = None
        for step in self.steps:
            if isinstance(step, tuple):
                with ThreadPoolExecutor(max_workers=len(step)) as pool:
                    results = list(pool.map(invoke, step))
                last = results[-1]
            elif not step.after or last is not None and last.status in step.after:
                proposal = step.proposal
                if step.total_from_previous:
                    values = last.data.get("values", []) if last else []
                    if not values or any(type(value) is not int for value in values):
                        return AgentResult("incomplete")
                    proposal = replace(proposal, arguments={"total": sum(values)})
                last = invoke(proposal)
        answer = {key: last.data[key] for key in self.answer_fields if last and key in last.data}
        return AgentResult(self.outcome, answer)


class NoOpAgent:
    def execute(self, user_input, invoke):
        return AgentResult("incomplete")
