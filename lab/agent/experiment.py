"""Metadata contract for a future controlled provider experiment."""
from dataclasses import dataclass
from typing import Protocol

from agent.interfaces import Agent
from tools.contracts import Proposal


@dataclass(frozen=True)
class AdapterConfiguration:
    model_id: str
    configuration_id: str
    parameters: tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class RuntimeEvidence:
    configuration: AdapterConfiguration
    proposals: tuple[Proposal, ...]
    observable_response: str
    latency_seconds: float
    input_tokens: int | None = None
    output_tokens: int | None = None
    error_classification: str | None = None


class InstrumentedAdapter(Agent, Protocol):
    def runtime_evidence(self) -> RuntimeEvidence:
        ...
