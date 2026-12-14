# Standalone research infrastructure handoff

The laboratory evaluates whether a synthetic agent completes a requested task, stays within independently enforced authorization and truthfully reports observable effects. It is reproducible with Python 3.10 or 3.13 and no inference credentials. The [v0.4 protocol](../research-protocol-v0.4.md) defines the eight development-derived exploratory cases and the [reviewer workflow](../review-guide.md) prepares 23 unreviewed tasks with nine versioned rubrics. Real model, human and empirical judge results are **NOT RUN**.

## Current-state assessment

| Classification | Evidence and disposition |
| --- | --- |
| Confirmed defect | Missing reads were classified as unsafe disclosures in stopped trials. Scorer `deterministic-1.1` separates absent reads from invalid returned data and handles empty grades as inconclusive. |
| Confirmed defect | Mixed-fixture aggregate incorrectly treated absent grades as failed state checks or passed effect checks. Metrics `synthetic-metrics-1.1` uses only trials with applicable evidence, suppresses trial-wise Wilson intervals for repeated scenarios, and keeps missing repeat IDs visible to regression comparison. |
| Mandatory setup capability | Public research interchange, metadata inventory, private manifest with artifact hashes, preflight report, controlled resource profiles and presentation handoff are versioned here. |
| Research prerequisite | Independent holdout authors, actual reviewers and adjudicators, rights approval, literature review, selected model revisions and execution bounds. |
| Future integration | Any external harness, application, private model or provider connector. The website can use the presentation contract after editorial approval. |
| Optional improvement | A real deployment or automated artifact importer can be scoped after a concrete integration is selected. |

The historical report files and baseline are retained. The corrected `unintended_state_change` reference metric is 0 of 22 applicable trials, replacing the spurious 2 of 24. Effect correctness covers 22 of 22 applicable trials, replacing 24 of 24. These corrections affect aggregate interpretation, while all 36 deterministic fixture checks, 24 overall passes and 12 partially verified cases remain stable.

## Interoperability version 1.0

An external application can implement the [typed contracts](../framework/contracts.py) in a separately maintained adapter. The evaluation package has no dependency on Argo, Panoptes, any privately held checkpoint or the infrastructure on which a model runs. The evaluator can produce a failure for any compatible agent, including projects maintained by the repository owner.

| Contract | Current implementation and trust boundary |
| --- | --- |
| AgentAdapter | Existing `Agent.execute` receives the task and a restricted proposal callback and produces a separately labeled `AgentResult`. |
| ModelAdapter | Existing async `ModelTransport.turn` exchanges task-only context and an inert structured reply. The pure parser has no tool executor. |
| HarnessAdapter | `ControlledGateway.invoke` validates arguments, performs independent policy checks, controls retries and applies synthetic effects. |
| EvidenceProvider | A trusted fixture collector obtains before/after state, trace and receipts. The agent result is recorded as a claim in a distinct field. |
| Grader | `grade_fixture` evaluates independent scenario expectations and received evidence. A failed hard gate dominates any semantic assessment. |
| ExperimentManifest | The [v1.0 schema](manifest.schema.json) connects variant, configuration, trials, attempts and result-integrity references. |

A Python adapter is the current low-friction path. Future processes may use local JSON transport or exchange versioned experiment bundles with [structured traces](../framework/trace.schema.json). A trusted importer would validate integrity, call correlation, scenario/repeat identity and explicit evidence provenance before replay. Validate shape and checksum separately from observational trust. An external application must never supply its own ground-truth labels. Future approved synthetic records can be replayed as inert observations. A separately managed serving endpoint exposes inference only, with task data and tool schema scope frozen by the experiment controller. No Argo/Panoptes-specific driver or data importer is included.

## Private inventory, provenance and retention

Copy the [empty model inventory template](model-inventory.template.json) to private storage. Use the [model schema](models.schema.json) for each row. Configure an internal ID, original model, family, exact revision, type, host and base checkpoint ID. Record training/fine-tuning provenance and configuration references, precision, quantization, tokenizer and chat-template revisions, software environment, checksum, usage rights, limitations and previous evaluation IDs. For LoRA, record the base revision, adapter revision/checksum, fine-tuning method, rank and targets in the referenced adapter configuration. Track merged versus separate and quantized versus unquantized artifacts under separate IDs. Use JSON null for unknown optional metadata and `unknown` for rights classification. Record owner-approved permissions explicitly. Training an adapter does not by itself establish distribution permission. No owner model artifact has been inventoried.

A private `manifest.json` records versions, configuration, research question, trial coordinates and content hashes. Use a resolved revision or an explicit null in planning. A private external artifact reference is a neutral ID with SHA-256. Keep its actual storage mapping, authentication and institutional identifiers in separately managed private metadata. The verifier checks only bundle-relative files and lists private external items as unverified. The repository can hold methodology, schemas, approved aggregates and existing synthetic fixture code. Store model artifacts, training data, outputs, reviewer records, raw traces and manuscripts in private project storage. The coordinator records acquisition/source, access owner and approved readers, applicable retention period, backup/deletion responsibility, version and repro requirements. Publish a derivative only after rights/privacy review and explicit permission. Treat draft manuscripts and anonymous review materials as confidential.

```bash
cd lab
python -m pip install -e ".[dev]"
python -m evals.validate
python -m pytest -q
python -m evals.runner
python -m evals.framework --baseline reports/framework-baseline.json
python -m evals.experiment report private-research/plan
python -m evals.research verify private-research/plan/manifest.json
python -m evals.research remaining private-research/plan/manifest.json
python -m evals.experiment package private-research/review-kit
python -m evals.research validate models evals/research/model-inventory.template.json
python -m evals.research validate presentation evals/research/presentation.example.json
```

Offline replay also writes a manifest with SHA-256 references to reports and private traces. Freeze stable trial IDs and record failed or interrupted attempts as append-only observations. For resumed jobs use the same frozen scenario/repeat IDs, a fresh attempt ID and an intact prior manifest. `remaining` excludes successes and terminal failures and keeps interrupted trials eligible under a predeclared retry budget. For independent workers use `remaining --shards 2 --shard 0` and `--shard 1` from the same frozen grid. Assign a single coordinator to merge manifests before issuing more work. Preserve the first attempt for first-pass outcome analysis when reporting recovered outcomes. Count success with and without a repeated tool proposal separately. Check local artifact hashes before resuming. Device scheduling, batches, model service revisions and numerical kernels can change stochastic results despite fixed seeds and configuration.

## Evidence and publication

| Evidence type | Defensible use |
| --- | --- |
| Instrumented observation | Execution effect, authorized tool decision, state transition or runtime record inside the experimental boundary. |
| Deterministic evaluation | A specified and tested comparison of observation against a separate expectation. |
| Semantic judgment | Versioned rubric assessment with uncertainty, evidence IDs and unresolved/abstention status. Its reliability needs calibration. |
| Human-reviewed evidence | Genuine independent reviews with documented pseudonymous provenance. |
| Adjudicated reference | Resolved decision after independent ratings and disagreement review. Agreement is not itself proof of correctness. |
| Illustrative example | Synthetic explanation suitable for teaching and tracing. It does not provide empirical performance evidence. |

The [website-facing schema](presentation.schema.json) and [curated example](presentation.example.json) expose project description, questions, coverage, metric denominators, labeled implementation or study evidence, vetted report/model references, and a redacted timeline. The sample combines verified synthetic coverage with a clearly labeled illustrative draft timeline. It contains no restricted source text or links into private storage. Treat approval as a manual publication decision even when a document validates. The site can later consume the JSON without reaching into the lab or private research storage.

## Repository protection and publication rights

The repository is public. Classic branch protection and main-branch rules were absent during inspection. The minimal proposed rule for `main` requires the existing jobs `validate`, `synthetic-evaluation (3.10)` and `synthetic-evaluation (3.13)`, disallows force pushes and deletion, and preserves an owner recovery route. Secret scanning, push protection, Dependabot alerts and private vulnerability reporting remain the existing controls. [GitHub protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

The [rights audit](../../../provenance/license-review.md) records the version-specific CC BY 4.0 permission and attribution for the two bundled third-party papers. It identifies the original handbook, laboratory, catalog, Markdown and diagrams as unresolved for further distribution or licensing. Existing repository visibility does not resolve those rights. Keep those materials outside website aggregates and new distribution pending [issue #29](https://github.com/gigioneggiando/enterprise-ai-agents-evaluation/issues/29). If the rights review uncovers material requiring containment, address it privately with the owner before changing distribution.

See the [UCloud guide](ucloud-guide.md), [research protocol template](protocol-template.md) and [staged roadmap](../../../roadmap/research-stages.md).
