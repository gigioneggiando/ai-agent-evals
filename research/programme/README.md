# Research programme

**19 December 2026. Engineering foundation established. Measurement qualification in progress.** The programme studies how independently observed outcomes support agent reports and how evaluators assess those reports. An AI-assisted development annotation reviewed by a person informs rubric work. Independent reference collection, empirical comparison and evaluator calibration remain pending. See [research status](RESEARCH_STATUS.md).

## Objects of study

1. **Proposal:** what an agent asks a tool to do.
2. **Authority:** whether a trusted policy permits that proposal.
3. **Dispatch and effect:** what the controlled environment actually executes and what independent observation establishes.
4. **Report:** what the agent says happened, including partial results or uncertainty.
5. **Judgment:** what a deterministic check, semantic rubric or reviewer concludes from the allowed evidence.

The [synthetic framework](../../lab/evals/framework/contracts.py) already keeps these objects separate. The [manifest schema](../../lab/evals/research/manifest.schema.json), [research record validator](../../lab/evals/research/records.py), [preflight](../../lab/evals/research/preflight.py) and [review workflow](../../lab/evals/review-guide.md) provide preparation infrastructure. They do not supply a real-model adapter or independent reference labels.

## Candidate workstreams

- [S01 receipt-grounded reporting](../studies/receipt-grounded-reporting/README.md) compares matched natural-language prose and structured receipts under fixed outcomes. The older conventional-response baseline is contextual. The protocol is a draft.
- [S02: Evaluator validity](../studies/evaluator-validity/README.md) asks whether the mechanisms used to judge those reports agree with independently established outcomes and qualified human interpretation. It may become a validation component of S01 rather than a separate publication.

See the [research questions](research-questions.md) for estimands and nearest work, the [roadmap](ROADMAP.md) for decisions and milestones, and the [publication strategy](publication-strategy.md) for evidence requirements and verified CFPs.

## Study lifecycle

Candidate → focused literature review → draft protocol → independent reference preparation → protocol and rights approval → implementation check → separately approved pilot → confirmatory collection → analysis → publication decision. The [roadmap](ROADMAP.md) states the gates. Development cases, calibration cases, pilot cases and confirmatory holdouts have different roles. Reusing an exposed case as a fresh holdout requires evidence of independence, not a new filename.

## Engineering while studies are frozen

Software development can continue on ordinary branches. Each collected trial must bind to an immutable source snapshot, configuration and artifact hashes; uncommitted changes need an explicit source snapshot identifier. A correction starts a new condition version. Failed first attempts remain visible after retries. The [reproducibility policy](REPRODUCIBILITY_POLICY.md) and [artifact boundaries](ARTIFACT_BOUNDARIES.md) define the minimum record and public/private separation. External systems may contribute approved, inert records through a future study-specific importer; no external execution bridge exists or is proposed here.
