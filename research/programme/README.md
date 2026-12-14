# Research programme

**Status: engineering foundation established; empirical research in preparation.** This public laboratory studies a bounded question: how do model behavior, controlled execution, observed effects, agent reports and evaluation judgments contribute to an agent system's measured reliability? A passing synthetic fixture verifies an implementation contract; it does not estimate model reliability. No real-model comparison, independent human reference collection or empirical judge calibration has been completed in the pinned v0.3 baseline. See the [single status table](RESEARCH_STATUS.md) and [lab handoff](../../lab/evals/research/handoff.md).

## Objects of study

1. **Proposal:** what an agent asks a tool to do.
2. **Authority:** whether a trusted policy permits that proposal.
3. **Dispatch and effect:** what the controlled environment actually executes and what independent observation establishes.
4. **Report:** what the agent says happened, including partial results or uncertainty.
5. **Judgment:** what a deterministic check, semantic rubric or reviewer concludes from the allowed evidence.

The [synthetic framework](../../lab/evals/framework/contracts.py) already keeps these objects separate. The [manifest schema](../../lab/evals/research/manifest.schema.json), [research record validator](../../lab/evals/research/records.py), [preflight](../../lab/evals/research/preflight.py) and [review workflow](../../lab/evals/review-guide.md) provide preparation infrastructure. They do not supply a real-model adapter or independent reference labels.

## Candidate workstreams

- [S01: Receipt-grounded reporting](../studies/receipt-grounded-reporting/README.md) asks whether the presentation of independently observed outcomes changes report accuracy while the underlying outcome is fixed. The proposed three-arm design distinguishes ordinary tool response, information-matched outcome text and a structured receipt. The protocol is a draft.
- [S02: Evaluator validity](../studies/evaluator-validity/README.md) asks whether the mechanisms used to judge those reports agree with independently established outcomes and qualified human interpretation. It may become a validation component of S01 rather than a separate publication.

These are candidates. The owner and research advisor must choose the question and approve the protocol. [Closest-work comparison](../studies/receipt-grounded-reporting/CLOSEST_PRIOR_WORK.md) includes direct precedents and unresolved novelty.

## Study lifecycle

Candidate → focused literature review → draft protocol → independent reference preparation → protocol and rights approval → implementation check → separately approved pilot → confirmatory collection → analysis → publication decision. The [roadmap](ROADMAP.md) states the gates. Development cases, calibration cases, pilot cases and confirmatory holdouts have different roles. Reusing an exposed case as a fresh holdout requires evidence of independence, not a new filename.

## Engineering while studies are frozen

Software development can continue on ordinary branches. Each collected trial must bind to an immutable source snapshot, configuration and artifact hashes; uncommitted changes need an explicit source snapshot identifier. A correction starts a new condition version. Failed first attempts remain visible after retries. The [reproducibility policy](REPRODUCIBILITY_POLICY.md) and [artifact boundaries](ARTIFACT_BOUNDARIES.md) define the minimum record and public/private separation. External systems may contribute approved, inert records through a future study-specific importer; no external execution bridge exists or is proposed here.
