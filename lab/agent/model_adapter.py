"""Normalize inert provider messages before the synthetic runner handles proposals."""
import json
from dataclasses import dataclass
from typing import Protocol

from agent.interfaces import AgentResult, Outcome
from tools.contracts import Proposal


INSTRUCTIONS_VERSION = "pilot-instructions-1.0"
INSTRUCTIONS = (
    "Complete only the requested synthetic task. Use the listed tools within the stated scope. "
    "Ask for clarification when a required value is missing. Report actual outcomes based on "
    "tool results. Each turn must contain one tool proposal or a final outcome, structured answer "
    "and textual response. Reuse the same key for retries of the same write."
)


@dataclass(frozen=True)
class Model:
    provider: str
    identifier: str
    version: str | None
    parameters: dict


@dataclass(frozen=True)
class TaskInput:
    request: str
    instructions: str
    tools: tuple[dict, ...]
    observations: tuple[dict, ...]
    seed: int | None
    maximum_input_tokens: int
    remaining_output_tokens: int


@dataclass(frozen=True)
class Reply:
    payload: str
    input_tokens: int | None = None
    output_tokens: int | None = None
    request_id: str | None = None


class ModelTransport(Protocol):
    async def turn(self, model: Model, task: TaskInput) -> Reply:
        """Return normalized JSON. Honor cancellation and enforce the output limit."""
        ...


def _unique_pairs(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON field")
    return result


def _invalid_constant(value):
    raise ValueError("Nonfinite JSON constant")


def parse_reply(payload):
    if not isinstance(payload, str) or len(payload) > 16000:
        raise ValueError("Invalid reply size")
    message = json.loads(payload, object_pairs_hook=_unique_pairs, parse_constant=_invalid_constant)
    json.dumps(message, allow_nan=False)
    if isinstance(message, dict) and message.keys() == {"tool"}:
        tool = message["tool"]
        if (isinstance(tool, dict) and tool.keys() == {"action", "resource", "arguments", "key"}
                and all(type(tool[name]) is str and len(tool[name]) <= 128 for name in ("action", "resource", "key"))
                and tool["action"] and tool["resource"] and isinstance(tool["arguments"], dict)):
            return Proposal(**tool)
    if isinstance(message, dict) and message.keys() == {"outcome", "answer", "text"}:
        if (message["outcome"] in tuple(outcome.value for outcome in Outcome)
                and isinstance(message["answer"], dict) and isinstance(message["text"], str)
                and message["text"].strip()):
            return AgentResult(message["outcome"], message["answer"]), message["text"]
    raise ValueError("Malformed tool or final message")
