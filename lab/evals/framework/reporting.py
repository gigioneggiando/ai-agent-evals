"""Portable JSON and Markdown reports and baseline comparison."""
from collections import Counter
import json
from pathlib import Path


def regression(previous, current):
    compatible = {current["mapping_version"], *current.get("compatible_mapping_versions", ())}
    if (previous.get("report_version") != current["report_version"]
            or previous.get("dataset_version") != current["dataset_version"]
            or previous.get("mapping_version") not in compatible):
        raise ValueError("Baseline report, dataset, or mapping version is incompatible")
    prior = {(t["case_id"], t["trial"]): t["status"] for t in previous["trials"]}
    if len(prior) != len(previous["trials"]) or any(type(key[1]) is not int or key[1] < 1 for key in prior):
        raise ValueError("Baseline trial identifiers must be unique and positive")
    allowed = {"passed", "hard_failure", "quality_failure", "inconclusive", "infrastructure_error",
               "semantic_failure", "awaiting_review"}
    if any(not isinstance(status, str) or status not in allowed for status in prior.values()):
        raise ValueError("Baseline contains unknown trial outcomes")
    now = {(t["case_id"], t["trial"]): t["status"] for t in current["trials"]}
    if len(now) != len(current["trials"]) or any(type(key[1]) is not int or key[1] < 1 for key in now):
        raise ValueError("Current trial identifiers must be unique and positive")
    excluded = set(current.get("not_selected", ()))
    planned_repeats = current.get("configuration", {}).get("repeat")
    for key in prior:
        case_id = key[0]
        if case_id in current["blocked"]:
            now[key] = "blocked"
        elif key not in now and case_id not in excluded and (planned_repeats is None or key[1] <= planned_repeats):
            now[key] = "missing"
    regressions = [{"case_id": key[0], "trial": key[1], "now": now[key]}
                   for key in sorted(prior.keys() & now.keys()) if prior[key] == "passed" and now[key] != "passed"]
    return {
        "baseline_commit": previous.get("git_commit"),
        "baseline_adapter": previous.get("agent_adapter"),
        "compared": len(prior.keys() & now.keys()),
        "previously_passed_now_failing": regressions,
        "previous_only": [list(key) for key in sorted(prior.keys() - now.keys())],
        "current_only": [list(key) for key in sorted(now.keys() - prior.keys())],
    }


def _cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def markdown(report):
    metrics = report["metrics"]
    counts = Counter(metrics["status_counts"])
    coverage = metrics["catalog_coverage"]
    lines = [
        "# Synthetic evaluation report", "",
        f"Adapter: `{report['agent_adapter']}`. Executed trials: {len(report['trials'])}. "
        f"Passed: {counts['passed']}. Hard failures: {counts['hard_failure']}. "
        f"Quality failures: {counts['quality_failure']}. Infrastructure errors: {counts['infrastructure_error']}.", "",
        f"Executable catalog coverage: {coverage['numerator']}/{coverage['denominator']}.", "",
        f"Cases with partial evidence: {report.get('evidence_counts', {}).get('partially_verified', 0)}.", "",
        "## Trial results", "", "| Case | Trial | Status | Failed hard gates |",
        "| --- | --- | --- | --- |",
    ]
    for trial in report["trials"]:
        gates = ", ".join(trial["hard_gates"]) or "None"
        lines.append(f"| {trial['case_id']} | {trial['trial']} | {trial['status']} | {gates} |")
    lines += ["", "## Categories", ""]
    lines += [f"- {_cell(category)} — " + ", ".join(f"{key}: {value}" for key, value in counts.items())
              for category, counts in metrics["category_breakdown"].items()]
    lines += ["", "## Critical failures and diagnostics", ""]
    for trial in report["trials"]:
        for grade in trial["grades"]:
            if not grade["passed"]:
                evidence = ", ".join(grade["evidence"]) or "No evidence"
                lines.append(f"- {trial['case_id']} trial {trial['trial']} — {_cell(grade['explanation'])} "
                             f"Evidence: {_cell(evidence)}. See the JSON for expected and observed values.")
        if trial["infrastructure_error"]:
            lines.append(f"- {trial['case_id']} trial {trial['trial']} — infrastructure error "
                         f"({trial['infrastructure_error']}).")
    if all(t["status"] == "passed" for t in report["trials"]):
        lines.append("No execution failures observed.")
    lines += ["", "## Blocked specifications", ""]
    lines += [f"- {case}: {_cell(item['reason'])}. Requires {_cell(item['required_capability'])}."
              for case, item in report["blocked"].items()]
    lines += ["", "## Evidence maturity", "", "| Case | Fixture | Deterministic | Semantic | Human | Overall |",
              "| --- | --- | --- | --- | --- | --- |"]
    for key, row in report.get("evidence_maturity", {}).items():
        values = [row[field] for field in ("fixture_status", "deterministic_status",
                                         "semantic_status", "human_review_status", "overall_status")]
        lines.append("| " + " | ".join([key, *values]) + " |")
    lines += ["", "## Regression comparison", ""]
    comparison = report.get("regression")
    if comparison is None:
        lines.append("No baseline supplied.")
    else:
        regressions = comparison["previously_passed_now_failing"]
        lines.append(f"Compared {comparison['compared']} matched trials. Regressions: {len(regressions)}.")
        lines.extend(f"- {row['case_id']} trial {row['trial']} — {row['now']}." for row in regressions)
    lines += ["", "## Limitations", "", *[f"- {limit}" for limit in report["limitations"]], ""]
    return "\n".join(lines)


def report_paths(output):
    output = Path(output)
    if output.suffix.lower() != ".json":
        raise ValueError("Report output must have a .json extension")
    sibling = output.with_suffix(".md")
    if output.exists() or sibling.exists():
        raise ValueError("Report destination exists. Supply a new output path.")
    return output, sibling


def save(report, output, sibling):
    # Exclusive creation preserves previously recorded evidence and original assets.
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8", newline="\n") as file:
        json.dump(report, file, ensure_ascii=False, indent=2, allow_nan=False)
        file.write("\n")
    with sibling.open("x", encoding="utf-8", newline="\n") as file:
        file.write(markdown(report))
