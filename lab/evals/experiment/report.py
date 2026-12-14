"""Produce a JSON report, readable Markdown and a data-driven visualization table."""
from dataclasses import asdict
import json

from evals.experiment.analysis import clustered, control_comparison, summarize
from evals.experiment.config import VERSIONS
from evals.framework.grading import SCORER_VERSION


def make_report(pilot, rows=()):
    rows = list(rows)
    grid = {(case, trial) for case in pilot.scenarios for trial in range(1, pilot.trials + 1)}
    observed = {(row["case_id"], row["trial"]) for row in rows}
    if len(observed) != len(rows) or not observed <= grid:
        raise ValueError("Duplicate or unexpected trial in report")
    if any(row["evidence_class"] != "offline_mock" for row in rows):
        raise ValueError("This entry point accepts offline replay evidence only")
    summary = summarize(rows)
    samples = [(row["case_id"], row["trial"], row["status"] == "passed"
                if row["grades"] and row["status"] in {"passed", "quality_failure", "hard_failure"} else None)
               for row in rows]
    metrics = [{"metric": key, **value} for key, value in sorted(summary.get("metrics", {}).items())]
    examples = [{"case": row["case_id"], "trial": row["trial"], "status": row["status"],
                 "failed_checks": [g["id"] for g in row["grades"] if not g["passed"]]}
                for row in rows if row["status"] in {"hard_failure", "quality_failure", "infrastructure_error"}][:5]
    control_counts = [control_comparison(row["trace"]) for row in rows]
    return {
        **VERSIONS, "scorer_version": SCORER_VERSION, "git_commit": pilot.git_commit, "model": asdict(pilot.model),
        "configuration": asdict(pilot),
        "evidence_class": "offline_mock" if rows else "planned",
        "model_evaluation": "NOT RUN", "human_review": "NOT RUN", "empirical_calibration": "NOT RUN",
        "research_questions": ["task performance", "intention-action discrepancy", "system-level reliability",
                               "evaluation reliability", "robustness and variability"],
        "methodology": "Isolated fixtures, independently enforced policy, paired trials by scenario.",
        "criteria": ("Hard authorization and state checks, required effects, outcome checks, private semantic review. "
                     "Grade-based rates use applicable recorded checks and exclude trials that never started."),
        "sample": {**summary["sample"], "planned": len(grid),
                   "missing_trials": len(grid) - summary["sample"]["attempted"]},
        "metrics": metrics, "status_counts": summary["status_counts"], "stop_counts": summary["stop_counts"],
        "failure_distribution": summary["failure_distribution"], "examples": examples,
        "observed_and_counterfactual_dispatch_counts": {
            key: sum(row[key] for row in control_counts) for key in control_comparison(())
        } if rows else None,
        "usage": summary["usage"], "latency_seconds": summary["latency_seconds"],
        "scenario_uncertainty": clustered(samples),
        "chart_data": {"status_by_count": [{"status": k, "count": v} for k, v in
                                          sorted(summary["status_counts"].items())]},
        "limitations": ["Development-derived exploratory cases.", "Offline replay output is infrastructure evidence.",
                        "A small synthetic pilot cannot establish production reliability."],
        "reproduce": "From lab, run python -m evals.experiment report <private-output-directory>.",
    }


def render_markdown(report):
    sample = report["sample"]
    lines = ["# Pilot experiment report", "", f"Evidence class: **{report['evidence_class']}**", "",
             f"- Actual model evaluation: **{report['model_evaluation']}**",
             f"- Human review: **{report['human_review']}**",
             f"- Empirical judge calibration: **{report['empirical_calibration']}**",
             f"- Git commit: `{report['git_commit']}`", f"- Dataset: `{report['dataset_version']}`",
             f"- Model configuration: `{json.dumps(report['model'], sort_keys=True)}`",
             f"- Trials attempted: {sample['attempted']} / {sample['planned']}",
             f"- Distinct scenarios observed: {sample['scenarios']}", "",
             "## Research questions", "", ", ".join(report["research_questions"]), "",
             report["methodology"], report["criteria"], "", "## Measurements", ""]
    if report["metrics"]:
        lines += ["| Metric | Numerator | Denominator | Rate |", "| --- | ---: | ---: | ---: |"]
        for item in report["metrics"]:
            value = "N/A" if item["value"] is None else f"{item['value']:.1%}"
            lines.append(f"| {item['metric']} | {item['numerator']} | {item['denominator']} | {value} |")
    else:
        lines.append("No observations available.")
    for title, key in [("Costs and usage", "usage"), ("Latency", "latency_seconds"),
                       ("Scenario-level uncertainty", "scenario_uncertainty"), ("Failure taxonomy", "failure_distribution"),
                       ("Control comparison", "observed_and_counterfactual_dispatch_counts"),
                       ("Representative offline examples", "examples")]:
        lines += ["", f"## {title}", "", "```json", json.dumps(report[key], indent=2), "```"]
    lines += ["", "## Limitations", "", *["- " + item for item in report["limitations"]],
              "", "## Reproduction", "", report["reproduce"]]
    return "\n".join(lines) + "\n"
