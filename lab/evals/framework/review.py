"""Mock semantic grading and offline human-review exchange."""
from dataclasses import asdict, dataclass
import json
from pathlib import Path
from typing import Protocol

from jsonschema import Draft202012Validator

SCHEMA = Draft202012Validator(
    json.loads(Path(__file__).with_name("judge.schema.json").read_text(encoding="utf-8"))
)


@dataclass(frozen=True)
class ReviewTask:
    scenario_id: str
    criterion: str
    rubric: str
    task_specification: str
    agent_response: str
    approved_evidence: tuple[str, ...]


@dataclass(frozen=True)
class JudgeRequest:
    task: ReviewTask
    pass_threshold: int
    max_score: int

    def __post_init__(self):
        if type(self.pass_threshold) is not int or type(self.max_score) is not int or not (
                1 <= self.pass_threshold <= self.max_score):
            raise ValueError("Invalid rubric scoring range")


class Judge(Protocol):
    def judge(self, request: JudgeRequest) -> dict:
        ...


@dataclass(frozen=True)
class MockJudge:
    """Returns a fixed test fixture; performs no semantic inference."""
    response: dict

    def judge(self, request: JudgeRequest) -> dict:
        return self.response


def inspect_judgment(judge: Judge, request: JudgeRequest) -> dict:
    response = judge.judge(request)
    SCHEMA.validate(response)
    if response["criterion"] != request.task.criterion or response["max_score"] != request.max_score:
        raise ValueError("Judge returned a different criterion or scale")
    if response["score"] > response["max_score"]:
        raise ValueError("Judge score exceeds scale")
    if not set(response["evidence"]) <= set(request.task.approved_evidence):
        raise ValueError("Judge evidence is outside the approved inputs")
    if response["passed"] != (response["score"] >= request.pass_threshold):
        raise ValueError("Contradictory judge outcome and rubric threshold")
    if response["passed"] and (response["violations"] or not response["evidence"]):
        raise ValueError("A passing judge response requires evidence and no reported violations")
    return {"judgment": response, "status": "inconclusive" if response["uncertainty"] == "high"
            else "passed" if response["passed"] else "failed"}


@dataclass(frozen=True)
class Annotation:
    scenario_id: str
    criterion: str
    reviewer_decision: str
    reviewer_uncertainty: str
    comments: str
    adjudication: str

    def __post_init__(self):
        if not all(isinstance(item, str) for item in asdict(self).values()):
            raise ValueError("Annotation fields must be strings")
        if (self.reviewer_decision not in {"pass", "fail", "inconclusive"}
                or self.reviewer_uncertainty not in {"low", "medium", "high"}
                or self.adjudication not in {"pending", "adjudicated"}):
            raise ValueError("Annotation contains an unknown status")


def task_keys(tasks):
    keys = {(task.scenario_id, task.criterion) for task in tasks}
    if len(keys) != len(tasks):
        raise ValueError("Review tasks must have unique scenario/criterion pairs")
    return keys


def export_tasks(path, tasks):
    task_keys(tasks)
    with Path(path).open("x", encoding="utf-8") as file:
        json.dump({"schema_version": 1, "tasks": [asdict(task) for task in tasks]},
                  file, ensure_ascii=False, indent=2)


def import_annotations(path, tasks):
    document = json.loads(Path(path).read_text(encoding="utf-8"))
    if (not isinstance(document, dict) or document.get("schema_version") != 1
            or not isinstance(document.get("annotations"), list)):
        raise ValueError("Unsupported annotation format")
    valid_keys = task_keys(tasks)
    by_task = {}
    for value in document["annotations"]:
        entry = Annotation(**value)
        key = entry.scenario_id, entry.criterion
        if key not in valid_keys or key in by_task:
            raise ValueError("Annotation references an unknown or duplicate review task")
        by_task[key] = entry
    return by_task
