"""Run or list the versioned evaluation suite."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path
import subprocess
import sys
from time import perf_counter
from uuid import uuid4

from jsonschema import ValidationError

from agent.scripted_agent import NoOpAgent
from evals.advanced.cases import ADVANCED
from evals.advanced.runner import coverage, run_advanced
from evals.framework import VERSION
from evals.framework.grading import SCORER_VERSION
from evals.framework.catalog import MAPPING_VERSION, load_catalog, select
from evals.framework.evaluation import run_case
from evals.framework.metrics import METRICS_VERSION, aggregate
from evals.framework.model import Blocked
from evals.framework.reporting import regression, report_paths, save
from evals.framework.scenarios import MAPPING

LIMITATIONS = [
    "Synthetic in-memory execution only. No live model or service was evaluated.",
    "Repeated scripted trials do not measure independent or stochastic model reliability.",
    "Write atomicity and concurrent calls are modeled by a process-local lock, without durability.",
    "Blocked catalog entries have no execution result. Mock and human interfaces do not provide calibrated labels.",
    "Adapters execute as trusted local Python code. The callable boundary is not process isolation.",
]


def git_commit():
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=Path(__file__).resolve().parent,
            text=True, timeout=5, stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.SubprocessError):
        return None


def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--suite", choices=("v0.2", "v0.3"), default="v0.3",
                     help="Original catalog suite or advanced evidence suite")
    cli.add_argument("--case", action="append", default=[], metavar="ID", help="Select a case ID; repeatable")
    cli.add_argument("--category", action="append", default=[], help="Catalog category; repeatable")
    cli.add_argument("--severity", action="append", default=[], help="Catalog severity; repeatable")
    cli.add_argument("--repeat", type=int, default=1, help="Fresh fixtures per case (1-100)")
    cli.add_argument("--agent", choices=("reference", "no-op"), default="reference",
                     help="Reference scripts or the no-op negative control")
    cli.add_argument("--output", type=Path, help="New .json report path; writes a Markdown sibling")
    cli.add_argument("--baseline", type=Path, help="Previously recorded framework JSON report")
    cli.add_argument("--list-cases", action="store_true", help="List selected cases and execution status")
    return cli


def main(argv=None):
    cli = parser()
    args = cli.parse_args(argv)
    try:
        if not 1 <= args.repeat <= 100:
            raise ValueError("--repeat must be between 1 and 100")
        version, cases = load_catalog()
        executable, blocked = select(cases, args.case, {c.casefold() for c in args.category},
                                     {s.casefold() for s in args.severity})
        advanced = {}
        if args.suite == "v0.3":
            advanced = {key: ADVANCED[key] for key in blocked if key in ADVANCED}
            blocked = {key: case for key, case in blocked.items() if key not in advanced}
        if args.list_cases:
            for case_id in cases:
                if case_id in executable:
                    print(f"{case_id} executable {cases[case_id]['objective']}")
                elif case_id in advanced:
                    status = "partial" if advanced[case_id].criteria or advanced[case_id].human_reason else "executable"
                    print(f"{case_id} {status} {cases[case_id]['objective']}")
                elif case_id in blocked:
                    print(f"{case_id} blocked {blocked[case_id].reason}")
            return 0
        run_id = uuid4().hex
        output, sibling = report_paths(args.output or Path("reports/framework") / f"{run_id}.json")
        baseline = json.loads(args.baseline.read_text(encoding="utf-8")) if args.baseline else None
        if args.baseline and not isinstance(baseline, dict):
            raise ValueError("Baseline must be a framework report object")
    except (ValueError, KeyError, TypeError, ValidationError, OSError) as exc:
        cli.error(str(exc))

    started = perf_counter()
    trials = [
        run_case(cases[key], scenario, scenario.agent if args.agent == "reference" else NoOpAgent(),
                 f"{run_id}-{key}-{trial}", trial)
        for key, scenario in executable.items()
        for trial in range(1, args.repeat + 1)
    ]
    trials.extend(
        run_advanced(cases[key], definition, args.agent, f"{run_id}-{key}-{trial}", trial)
        for key, definition in advanced.items()
        for trial in range(1, args.repeat + 1)
    )
    mapped_count = sum(not isinstance(item, Blocked) for item in MAPPING.values())
    if args.suite == "v0.3":
        mapped_count += len(ADVANCED)
    assessed = aggregate(trials, len(cases), mapped_count)
    maturity, evidence_counts = coverage(cases, executable, advanced, blocked, trials)
    partial = evidence_counts["partially_verified"]
    selected = executable.keys() | advanced.keys()
    report = {
        "report_version": 1, "framework_version": VERSION, "dataset_version": version, "mapping_version": 2 if args.suite == "v0.3" else MAPPING_VERSION,
        "compatible_mapping_versions": [MAPPING_VERSION] if args.suite == "v0.3" else [],
        "git_commit": git_commit(), "synthetic": True, "run_id": run_id, "agent_adapter": args.agent,
        "evidence_class": "synthetic_fixture",
        "scorer_version": SCORER_VERSION, "metrics_version": METRICS_VERSION,
        "configuration": {"cases": args.case, "categories": args.category, "severities": args.severity,
                          "repeat": args.repeat, "suite": args.suite},
        "executed_scenarios": [key for key in cases if key in selected],
        "blocked": {key: asdict(value) for key, value in blocked.items()},
        "not_selected": [key for key in cases if key not in selected and key not in blocked],
        "evidence_maturity": maturity, "evidence_counts": evidence_counts,
        "trials": trials, "metrics": assessed, "duration_seconds": perf_counter() - started,
        "failure_taxonomy": assessed["status_counts"], "limitations": LIMITATIONS,
    }
    config_error = None
    try:
        report["regression"] = regression(baseline, report) if baseline is not None else None
    except (ValueError, TypeError, KeyError) as exc:
        config_error = f"Invalid regression baseline: {exc}"
        report["configuration_error"] = config_error
    try:
        save(report, output, sibling)
    except OSError as exc:
        print(f"Report I/O error: {exc}", file=sys.stderr)
        return 3
    print(f"{assessed['task_success']['numerator']}/{len(trials)} passed, {partial} partially verified, {len(blocked)} selected blocked. Report: {output}")
    if config_error:
        print(config_error, file=sys.stderr)
        return 2
    statuses = {trial["status"] for trial in trials}
    if "infrastructure_error" in statuses:
        return 3
    if (statuses & {"hard_failure", "quality_failure", "semantic_failure"}
            or report["regression"] and report["regression"]["previously_passed_now_failing"]):
        return 1
    if not trials or "inconclusive" in statuses or statuses == {"awaiting_review"}:
        return 4
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
