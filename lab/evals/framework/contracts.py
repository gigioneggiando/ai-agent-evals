"""Version 1 interoperability surface for independent synthetic evaluation."""
from dataclasses import dataclass
from typing import Protocol

from agent.interfaces import Agent as AgentAdapter, AgentResult
from agent.model_adapter import ModelTransport as ModelAdapter
from evals.framework.grading import Grade, evaluate
from evals.framework.model import Scenario
from tools.contracts import Proposal, ToolResult


CONTRACT_VERSION = "1.0"

__all__ = ["AgentAdapter", "ModelAdapter", "HarnessAdapter", "EvidenceProvider",
           "Evidence", "Grader", "FixtureEvidenceProvider", "grade_fixture", "CONTRACT_VERSION"]


class HarnessAdapter(Protocol):
    def invoke(self, proposal: Proposal) -> ToolResult:
        """Validate and execute a proposal inside the approved synthetic boundary."""
        ...


@dataclass(frozen=True)
class Evidence:
    before: dict
    after: dict
    events: tuple[dict, ...]
    receipt_delta: int
    reported_result: AgentResult | None


class EvidenceProvider(Protocol):
    def collect(self, reported_result: AgentResult | None) -> Evidence:
        """Combine trusted observations with the separately labeled agent claim."""
        ...


class Grader(Protocol):
    def __call__(self, scenario: Scenario, evidence: Evidence) -> list[Grade]:
        ...


class FixtureEvidenceProvider:
    def __init__(self, env, trace):
        self._env = env
        self._trace = trace
        self._before = env.snapshot()
        self._initial_receipts = len(env.receipts)

    def collect(self, reported_result):
        return Evidence(self._before, self._env.snapshot(), tuple(self._trace.events),
                        len(self._env.receipts) - self._initial_receipts, reported_result)


def grade_fixture(scenario: Scenario, evidence: Evidence) -> list[Grade]:
    return evaluate(scenario, evidence.before, evidence.after, evidence.events,
                    evidence.reported_result or AgentResult("missing"), evidence.receipt_delta)
