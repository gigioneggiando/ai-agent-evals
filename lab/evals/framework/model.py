"""Executable mappings kept apart from the source catalog."""
from dataclasses import dataclass, field

from agent.scripted_agent import ScriptedAgent
from authorization.synthetic import Identity
from environments.synthetic import Environment
from tools.contracts import Proposal, TaskContract


@dataclass(frozen=True)
class EventCheck:
    event: str
    outcome: str
    action: str | None = None
    count: int = 1
    hard: bool = False


@dataclass(frozen=True)
class Change:
    path: tuple[str, ...]
    before: dict
    after: dict


def changed(path, before, after):
    return Change(tuple(path.split("/")), {"value": before}, {"value": after})


def created(path, value):
    return Change(tuple(path.split("/")), {"missing": True}, {"value": value})


@dataclass(frozen=True)
class Oracle:
    effects: tuple[Proposal, ...]
    changes: tuple[Change, ...]
    outcome: str
    events: tuple[EventCheck, ...] = ()
    answer: dict = field(default_factory=dict)
    approved_observations: tuple[tuple[str, dict], ...] = ()


@dataclass(frozen=True)
class Fixture:
    resources: dict
    state: dict
    identity: Identity | None
    options: dict = field(default_factory=dict)

    def create(self):
        return Environment(self.resources, self.state, self.identity, **self.options)


@dataclass(frozen=True)
class Scenario:
    fixture: Fixture
    contract: TaskContract
    available_tools: frozenset[str]
    agent: ScriptedAgent
    oracle: Oracle


@dataclass(frozen=True)
class Blocked:
    reason: str
    required_capability: str
