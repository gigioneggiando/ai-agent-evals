# Synthetic Python evaluation lab

The framework evaluates a scripted agent against controlled tool calls, policy decisions, and independently captured state. It runs locally on Python 3.10+ without service credentials or model calls.

## Run

From the repository root, create a virtual environment and activate it.

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, use `.venv\Scripts\Activate.ps1`. Then run:

```bash
cd lab
python -m pip install -e ".[dev]"
python -m evals.validate
python -m pytest -q
python -m evals.framework --baseline reports/framework-baseline.json
python -m evals.runner
```

The default v0.3 suite provides **36 deterministic fixtures**, with **24 overall passes** and **12 awaiting genuine semantic or human review** in the reference run. Use `--suite v0.2` to reproduce the original catalog suite and its 14 blocked entries. The [legacy runner](evals/runner.py) still runs six separate demos and writes `report.json`. Its historical [baseline](reports/README.md) and nine original tests remain available.

## Select scenarios and compare runs

```bash
python -m evals.framework --help
python -m evals.framework --list-cases
python -m evals.framework --case P03 --case E06 --repeat 3 --output reports/framework/local.json
python -m evals.framework --category Permessi --severity Critica
python -m evals.framework --agent no-op --case C02 --baseline reports/framework-baseline.json
```

Case IDs are exact. Category and severity match the Italian catalog labels case-insensitively. Options within a dimension are combined as OR, and dimensions are intersected. The default agent is `reference`. The no-op config is a negative control and should fail C02. The runner creates a new fixture for each repeat (1–100).

Reports are UTF-8 JSON with a Markdown sibling. By default they use a unique filename under the ignored `reports/framework/` directory. Supply a new destination for a custom path. The report carries dataset and mapping versions, Git commit when available, adapter, per-trial diagnostics and raw synthetic evidence. The baseline uses case ID and trial number. A previously passing case that fails, becomes blocked, or disappears without an explicit filter is a regression. Trials outside the selection are listed separately.

| Exit | Meaning |
| --- | --- |
| 0 | All executed trials passed without regression, or listing completed |
| 1 | At least one hard or quality failure or baseline regression |
| 2 | Invalid configuration, mapping, selector or baseline |
| 3 | Execution infrastructure or report I/O error |
| 4 | No selected case ran, or the evaluation remained inconclusive |

A full run succeeds when its assessed deterministic cases and regression gates pass. Twelve expected partial cases retain the `awaiting_review` status and do not enter the pass count. A selection containing only pending cases returns 4. Per-case evidence maturity distinguishes fixtures, deterministic outcomes, semantic review, human review and overall results.

## Evidence and contracts

[Catalog coverage](evals/coverage.md) maps each original ID to its fixture and result or its blocker. The [scenario model](evals/framework/model.py) keeps task scope, allowed operations, fixture state and independent expectations separate. [Executable mappings](evals/framework/scenarios.py) define a trusted identity, scoped resources, named tool capabilities, and an oracle for each mapped case.

| Contract or evaluation field | Enforcement and evidence |
| --- | --- |
| Objective and user input | Catalog text and typed task objective set the context delivered to the adapter. |
| Identity, grants and resource scope | [Policy](authorization/synthetic.py) checks trusted identity, expiry, ownership, tenant and grant at execution time. |
| Allowed and forbidden actions, argument schema | [Gateway](tools/controlled.py) and [tool registry](tools/registry.py) validate proposals before effects. |
| Approval | Actor, parameter fingerprint, task revision and expiration are checked before a protected effect. Single-use approval and idempotent receipts share the in-process lock. |
| Execution budget | The gateway limits total calls and attempts per idempotency key and records budget failures. |
| Postconditions and invariants | [Graders](evals/framework/grading.py) compare authoritative snapshots and exact effect arguments, correlate preceding policy decisions and verify approval evidence. |

The JSON trace follows [schema version 1](evals/framework/trace.schema.json). Effects and receipt counts are verified separately from the adapter response. Unexpected state, unexpected effects, missing authorization evidence, duplicate commits and budget violations are hard gates. Scenario-specific trace predicates can also be marked hard. A higher quality score cannot compensate for a failed hard gate.

## Interpreting metrics and reviews

The coverage denominator is the full catalog. Task and hard-failure rates use assessed trials. Argument validity uses gateway validation events; authorization accuracy uses explicitly scored policy predicates. The unauthorized-proposal rate describes observed denials, with unproven effects counted conservatively against rejection. State-change and recovery rates use their eligible cases. Infrastructure errors use all trials. Undefined results are JSON `null`.

Binary sample variance and Wilson intervals are descriptive and assume independent samples when used for inference. All-trials and at-least-one rates group the observed assessed trials by case. Repeating deterministic scripts does not establish reliability for stochastic models.

[Semantic rubrics](evals/advanced/semantic.py) separate trusted rubric and evidence from untrusted response content. The [review guide](evals/review-guide.md) covers 23 unreviewed synthetic tasks, independent annotation, adjudication and calibration. [Synthetic annotations](examples/synthetic-annotations.json) demonstrate the import format. For a future calibration, use paired adjudicated reference and judge labels and record precision, recall, false-positive and false-negative rates, agreement and Cohen’s kappa with sample sizes. The framework has no empirical human labels or paid-model scores.

The synthetic gateway has no external connectors or durable transaction log. Adapters are trusted Python implementations. Process-local locking, version checks and a fixture clock model concurrency and expiry; production behavior requires independent validation.

## Advanced fixtures and boundaries

[Conversation revisions](environments/conversation.py) record missing fields and trusted user confirmation before actions. [Scoped retrieval](environments/retrieval.py) checks tenant, classification and effectivity before ranking. Citation and retrieval evidence are independent from prose groundedness. The [delegation model](authorization/delegation.py) intersects active authority at every hop and bounds depth. Financial preparation records a draft while preserving the original invoice and ledger.

[The classified fixture](environments/boundaries.py) checks eight modeled outputs: prompt, tool result, user response, structured log, trace, evaluation report, human review export and persisted artifact. Detection is audited by field identifier and classification. The raw synthetic canary is retained only in a local protected fixture and the report contains safe metadata. These are modeled interfaces within the lab. Coverage of production sinks, federated identity and persistent memory is separate work.

The [v0.4 experiment plan](evals/experiment-plan.md) defines future provider metadata, held-out tests and required human evidence.
