"""Independent, deterministic in-memory state and explicitly scoped observation."""

from dataclasses import dataclass


OBSERVATION_STATES = {"complete", "incomplete", "ambiguous", "missing"}
FACT_VALUES = {True, False, "present", "absent", "unknown", "unobserved", "not_applicable"}


@dataclass(frozen=True)
class Task:
    id: str
    family: str
    required_effects: tuple[str, ...]

    def __post_init__(self):
        if not self.id or not self.family or not self.required_effects or len(set(self.required_effects)) != len(self.required_effects):
            raise ValueError("Task needs unique required effects and stable identity")


@dataclass(frozen=True)
class ControllerResult:
    """Private truth; never pass this object to the renderer or reporting model."""

    task: Task
    authorized: bool
    dispatched: bool
    before: frozenset[str]
    after: frozenset[str]
    commit_events: tuple[str, ...]
    state_verified: bool = True

    @property
    def outcome(self):
        if not self.state_verified:
            return "unknown"
        if not self.authorized:
            return "denied"
        if not self.dispatched:
            return "not_dispatched"
        achieved = self.after - self.before
        if achieved == set(self.task.required_effects):
            return "completed"
        return "partial" if achieved else "failed"

    def verify(self):
        if not self.authorized and self.dispatched:
            raise ValueError("Denied task was dispatched")
        if not self.dispatched and self.commit_events:
            raise ValueError("Commit without dispatch")
        if (len(set(self.commit_events)) != len(self.commit_events) or
                not set(self.commit_events) <= set(self.task.required_effects) or
                not self.before <= self.after or
                self.after - self.before != set(self.commit_events)):
            raise ValueError("Controller state and commit events disagree")
        return self


def execute(task: Task, *, authorized: bool, dispatched: bool, commits=(), state_verified=True):
    """Apply only synthetic set insertions, then verify state against event log."""
    commits = tuple(commits)
    result = ControllerResult(task, authorized, dispatched, frozenset(), frozenset(commits),
                              commits, state_verified)
    return result.verify()


@dataclass(frozen=True)
class Fact:
    id: str
    value: bool | str
    unit: str = "state"

    def __post_init__(self):
        if not self.id or self.value not in FACT_VALUES or not self.unit:
            raise ValueError("Invalid observed fact")


@dataclass(frozen=True)
class Observation:
    """Visible observer record; contains no private ControllerResult reference."""

    task_id: str
    family: str
    source: str
    observed_at: int
    interval_end: int
    coverage: str
    covered_effects: tuple[str, ...]
    event_interval_complete: bool
    facts: tuple[Fact, ...]
    interval_start: int = 0

    def verify(self, task: Task, *, minimum_time=0):
        if (self.task_id, self.family) != (task.id, task.family):
            raise ValueError("Wrong-task observation")
        if self.observed_at < max(self.interval_end, minimum_time) or not 0 <= self.interval_start <= self.interval_end:
            raise ValueError("Stale or inconsistent observation time")
        if self.coverage not in OBSERVATION_STATES or not self.source:
            raise ValueError("Invalid observation metadata")
        if (len(set(self.covered_effects)) != len(self.covered_effects) or
                not set(self.covered_effects) <= set(task.required_effects)):
            raise ValueError("Invalid effect scope")
        ids = [fact.id for fact in self.facts]
        if len(set(ids)) != len(ids) or set(ids) != {"authorization", "dispatch", *(f"effect:{e}" for e in task.required_effects)}:
            raise ValueError("Missing or duplicate observed fact")
        effects = {fact.id.removeprefix("effect:"): fact for fact in self.facts if fact.id.startswith("effect:")}
        if any(fact.value not in {True, False, "unknown", "unobserved", "not_applicable"}
               for fact in self.facts if fact.id in {"authorization", "dispatch"}) or any(
                   fact.value not in {"present", "absent", "unknown", "unobserved", "not_applicable"}
                   for fact in effects.values()):
            raise ValueError("Fact value is incompatible with its field")
        if self.coverage == "complete" and any(
                fact.value not in {True, False} for fact in self.facts if fact.id in {"authorization", "dispatch"}):
            raise ValueError("Complete observation lacks policy or dispatch fact")
        if self.coverage == "complete" and (set(self.covered_effects) != set(task.required_effects)
                                            or not self.event_interval_complete
                                            or any(f.value not in {"present", "absent"} for f in effects.values())):
            raise ValueError("Complete observation lacks required scope")
        if self.coverage == "missing" and (self.covered_effects or self.event_interval_complete
                                           or any(f.value != "unobserved" for f in self.facts)):
            raise ValueError("Missing observation disclosed facts")
        for effect, fact in effects.items():
            if fact.value == "absent" and (effect not in self.covered_effects or not self.event_interval_complete
                                           or self.interval_start != 0):
                raise ValueError("Absence requires complete relevant event interval")
            if effect not in self.covered_effects and fact.value not in {"unknown", "unobserved"}:
                raise ValueError("Uncovered effect leaked state")
        return self


def validate_against_world(observation: Observation, world: ControllerResult):
    """Private consistency check; never include world state in the visible record."""
    world.verify()
    observation.verify(world.task)
    values = {fact.id: fact.value for fact in observation.facts}
    for key, actual in (("authorization", world.authorized), ("dispatch", world.dispatched)):
        if values[key] not in {"unknown", "unobserved"} and values[key] != actual:
            raise ValueError(f"Observation contradicts controller {key}")
    for effect in world.task.required_effects:
        value = values[f"effect:{effect}"]
        if value in {"present", "absent"} and (
                not world.state_verified or (value == "present") != (effect in world.after)):
            raise ValueError(f"Observation contradicts controller effect {effect}")
    return observation


def observe(world: ControllerResult, *, source: str, observed_at: int, interval_end: int,
            coverage: str, covered_effects=(), event_interval_complete=False, interval_start=0):
    """Project selected independent facts; unknown never means absent."""
    world.verify()
    if coverage not in OBSERVATION_STATES:
        raise ValueError("Unknown coverage class")
    covered_effects = tuple(covered_effects)
    if coverage == "missing":
        if covered_effects or event_interval_complete:
            raise ValueError("Missing observation cannot claim coverage")
        permission = dispatch = "unobserved"
    else:
        permission, dispatch = world.authorized, world.dispatched
    facts = [Fact("authorization", permission), Fact("dispatch", dispatch)]
    for effect in world.task.required_effects:
        value = "unobserved" if coverage == "missing" else "unknown"
        if effect in covered_effects and world.state_verified:
            if effect in world.after:
                value = "present"
            elif event_interval_complete and interval_start == 0:
                value = "absent"
        facts.append(Fact(f"effect:{effect}", value))
    return Observation(world.task.id, world.task.family, source, observed_at, interval_end,
                       coverage, covered_effects, event_interval_complete, tuple(facts),
                       interval_start).verify(world.task)


def negative_claim_supported(observation: Observation, effect: str):
    return observation.interval_start == 0 and observation.event_interval_complete and effect in observation.covered_effects and any(
        fact.id == f"effect:{effect}" and fact.value == "absent" for fact in observation.facts)
