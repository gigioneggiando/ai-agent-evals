"""Prepare packages, replay offline turns, or compare private reference labels."""
import argparse
import asyncio
from collections import deque
import json
from pathlib import Path
import subprocess

from jsonschema import ValidationError

from agent.model_adapter import Reply
from evals.experiment.calibration import calibrate
from evals.experiment.config import load_config
from evals.experiment.report import make_report, render_markdown
from evals.experiment.review import build_package, read_exports, reference_labels
from evals.experiment.run import Session, run_trial
from evals.experiment.scenarios import CASES
from evals.research.manifest import offline_manifest


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def dump(path, doc):
    with path.open("x", encoding="utf-8") as file:
        json.dump(doc, file, ensure_ascii=False, indent=2, allow_nan=False)
        file.write("\n")


class Replay:
    def __init__(self, replies):
        self.replies = deque(Reply(**record) for record in replies)

    async def turn(self, model, task):
        return self.replies.popleft()


async def replay(pilot, source):
    if (not isinstance(source, dict) or set(source) != set(pilot.scenarios)
            or any(not isinstance(turns, list) or not turns for turns in source.values())):
        raise ValueError("Provide a nonempty offline reply sequence for each selected scenario")
    session = Session(pilot.limits.max_pilot_cost_nanos)
    rows = []
    for case in pilot.scenarios:
        for trial in range(1, pilot.trials + 1):
            rows.append(await run_trial(pilot, case, Replay(source[case]), trial, session))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    package = commands.add_parser("package", help="Generate the unreviewed private package")
    package.add_argument("directory", type=Path)
    report = commands.add_parser("report", help="Write an unrun plan or offline replay report")
    report.add_argument("directory", type=Path)
    report.add_argument("--config", type=Path, default=Path(__file__).with_name("pilot.json"))
    report.add_argument("--replay", type=Path)
    inspect = commands.add_parser("validate-reviews")
    inspect.add_argument("reviews", nargs="+", type=Path)
    calibration = commands.add_parser("calibrate")
    calibration.add_argument("output", type=Path)
    calibration.add_argument("--split", required=True, choices=["calibration", "evaluation"])
    calibration.add_argument("--reviews", nargs="+", type=Path, default=[])
    calibration.add_argument("--predictions", type=Path)
    args = parser.parse_args()
    try:
        if args.action == "package":
            build_package(args.directory)
        elif args.action == "report":
            commit = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
            if subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"], text=True).strip():
                raise ValueError("Commit tracked changes before recording a reproducible report")
            pilot = load_config(args.config, commit, CASES)
            rows = asyncio.run(replay(pilot, read(args.replay))) if args.replay else []
            doc = make_report(pilot, rows)
            args.directory.mkdir(parents=True, exist_ok=False)
            dump(args.directory / "report.json", doc)
            (args.directory / "report.md").write_text(render_markdown(doc), encoding="utf-8")
            if rows:
                dump(args.directory / "private-traces.json", rows)
            dump(args.directory / "manifest.json", offline_manifest(pilot, rows, args.directory))
        elif args.action == "validate-reviews":
            reviews, anchors = read_exports(args.reviews)
            labels, _, unresolved, agreement = reference_labels(reviews, anchors)
            print(json.dumps({"reference_labels": len(labels), "unresolved": unresolved,
                              "reviewer_disagreement": agreement}, indent=2))
        else:
            reviews, anchors = read_exports(args.reviews)
            predictions = read(args.predictions) if args.predictions else None
            dump(args.output, calibrate(reviews, anchors, predictions, args.split))
    except (OSError, ValueError, TypeError, ValidationError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
