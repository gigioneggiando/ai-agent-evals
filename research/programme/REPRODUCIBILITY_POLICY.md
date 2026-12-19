# Reproducibility and frozen conditions

## Identity

For a future trial, freeze study/protocol ID; task/reference revision and split; source commit **or explicit hash of the uncommitted source snapshot**; model, adapter, tokenizer, template and runtime revisions; harness and policy configuration; evaluator/rubric version; seed and generation settings; resource limits; trial ID and attempt ID; observer identity; report and result artifact hashes. A branch name alone is not an experimental revision. Record actual served configuration as well as requested configuration when available. The [manifest v1.0](../../lab/evals/research/manifest.schema.json) already represents experiment ID, protocol version, commit, dataset, model, adapter version, harness/policy configuration, rubric/scorer versions, inference runtime, generation/resource/limit settings, dependencies, trial/repeat/seed, attempts and artifact references.

The current schema does **not** make every possible tokenizer, observer, report or external source-snapshot identifier a distinct top-level field. Use the existing configuration/dependency objects and opaque private artifact references where the chosen protocol requires these details. Propose a compatible schema change only after a specific study demonstrates that this representation is insufficient; preserve old manifest v1.0 validation if a later version is introduced. A checksum verifies identity and transfer integrity, not observational truth.

## Data roles

| Partition | Allowed use |
|---|---|
| Development | Authoring, debugging and prompt/adapter changes; exposure recorded. |
| Calibration | Choosing rubric/judge thresholds and adjudicating ambiguity, before final evaluation. |
| Pilot | Feasibility, variance, memory, latency and failure estimates; exploratory by default. |
| Confirmatory holdout | Independently authored or sampled after protocol approval; no development optimization; custodian controls labels and access. |

Derived cases from one scenario are grouped unless independence is justified. Repeated generations nest within scenario or source family. Historical public fixtures and previously used packets are development material even if renamed.

For S01, bind each arm to identical model-visible facts and independently review semantic equivalence, including authority, scope, time and unknowns. Log exact delivered bytes, hashes, token counts, renderer revision, randomization and paired assignment. Record the independent world outcome separately from visible observation and the free-form report. Seal support-first annotations before factual Pass 2. Record rubric, exposure and assistance provenance, each original judgment, and versioned adjudication or unresolved bounds.

## Attempt ledger

The current manifest records planned trials and attempts with `interrupted`, `completed` or `failed`, and the [validator](../../lab/evals/research/records.py) rejects repeated terminal attempts and missing artifact references. The study record must further distinguish planned, started, completed, timeout, missing response, invalid response, denied action, failed execution, partial effect and uncertain observation in its versioned observation artifact. Retain the first failed attempt and any later recovery as separate attempts; do not overwrite or drop either. Use the existing `remaining` partitioning and a single coordinator to reconcile shards. Report first-attempt and final-after-retry outcomes separately.

## Corrections and publication

An implementation correction creates a new condition revision. Keep old results and describe whether they remain comparable. Raw records, human annotations, model artifacts and private manifests stay in access-controlled storage. Only reviewed, rights-cleared aggregates may enter public research reports. See [artifact boundaries](ARTIFACT_BOUNDARIES.md).
