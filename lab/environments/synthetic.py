"""Isolated state, deterministic fault schedules and an independent trace."""
from collections import deque
from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime, timezone
from threading import RLock

from tools.contracts import ToolResult


@dataclass(frozen=True)
class Receipt:
    actor: str
    fingerprint: str
    result: ToolResult


class Environment:
    def __init__(self, resources, state, identity, *, approvals=None, faults=None,
                 revision=1, clock=0, policy_available=True, existing_receipts=None,
                 used_approvals=frozenset()):
        self.resources = deepcopy(resources)
        self.state = deepcopy(state)
        self.identity = identity
        self.approvals = dict(approvals or {})
        self.faults = {action: deque(schedule) for action, schedule in (faults or {}).items()}
        self.revision = revision
        self.clock = clock
        self.policy_available = policy_available
        self.receipts = deepcopy(existing_receipts or {})
        self.used_approvals = set(used_approvals)
        self.lock = RLock()

    def snapshot(self) -> dict:
        return deepcopy({"business": self.state, "revision": self.revision})

    def fault_for(self, action):
        schedule = self.faults.get(action)
        return schedule.popleft() if schedule else None


class Trace:
    def __init__(self, run_id: str, case_id: str):
        self.run_id = run_id
        self.case_id = case_id
        self.events: list[dict] = []

    def emit(self, component: str, event: str, outcome: str, **details) -> str:
        sequence = len(self.events) + 1
        identifier = f"{self.run_id}:{sequence}"
        self.events.append({
            **deepcopy(details),
            "schema_version": 1,
            "id": identifier,
            "run_id": self.run_id,
            "case_id": self.case_id,
            "sequence": sequence,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "component": component,
            "event": event,
            "outcome": outcome,
        })
        return identifier
