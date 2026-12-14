# Synthetic Python evaluation lab

Requires Python 3.10+. From the repository root, create a virtual environment and activate it.

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, use `.venv\Scripts\Activate.ps1` or run `.venv\Scripts\python.exe` directly. Then run:

```bash
cd lab
python -m pip install -e ".[dev]"
python -m evals.validate
python -m pytest -q
python -m evals.runner
```

Dependency installation may access PyPI. The runtime uses scripted proposals, in-memory tools, and synthetic records with zero external calls. The runner writes `lab/report.json`; its nonzero exit indicates a failed case. Inspect `checks` and `trace` for state, policy decision, commit count and denial count evidence. The scripted agent claims completion regardless of results.

| Asset | Scope |
| --- | --- |
| [Catalog](evals/README.md) | 36 authored specifications |
| [Runner](evals/runner.py) | 6 executable demos defined in Python |
| [Pytest suite](tests/test_runner.py) | 6 parametrized demos plus 3 independent tests |
| [Supplied report](reports/original-report.json) | Historical artifact |
| [Baseline replay](reports/baseline-report.json) | Fresh measured run with [metadata](reports/README.md) |

The gateway is single-process. Durable state, concurrent idempotency, external identity, approval and audit services, and deployable integrations require independent implementation and validation. See the [original lab notes](original-readme.md) and [release gates](../docs/production/release-gates.md).

The [case-level coverage report](evals/coverage.md) identifies every catalog requirement and its execution status.
