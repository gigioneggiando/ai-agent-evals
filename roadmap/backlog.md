# Initial backlog

The [research roadmap](research-stages.md) records the approved sequence for subsequent stages.

These items are proposed and have no assumed assignments or dates.

## Define organization-specific agent workflows

- Context — Prototypes need a clear workflow and boundaries.
- Objective — Identify one initial workflow and its actors, assets, actions and desired business result.
- Deliverables — Workflow inventory and first task contract.
- Acceptance criteria — Product and security review a concrete workflow, allowed actions and stop conditions.
- Dependencies — Stakeholder input.

## Establish identity and authorization requirements

- Context — A model proposal has no execution authority.
- Objective — Specify principals, tenancy, scopes and resource checks.
- Deliverables — Identity map and permission matrix.
- Acceptance criteria — Allow, deny, unknown identity and revocation have explicit expected outcomes.
- Dependencies — First workflow scope.

## Implement a production-grade tool execution gateway

- Context — Durable tool actions require a mediated execution boundary.
- Objective — Define and implement validated, authorized idempotent invocation for an approved workflow.
- Deliverables — Gateway contract, receipt design and sandbox integration tests.
- Acceptance criteria — Retry and concurrent duplicate tests show one committed effect and consistent receipts.
- Dependencies — Identity requirements and integration constraints.

## Expand executable evaluation dataset coverage

- Context — The catalog has 36 specifications and the six demos are independent fixtures.
- Objective — Map high-priority cases to executable fixtures and independent predicates.
- Deliverables — Coverage map and new executable fixtures.
- Acceptance criteria — Mapped cases are reproducible and each critical oracle has a negative control.
- Dependencies — Workflow scope and fixture owners.

## Establish human evaluation guidelines

- Context — Ambiguous semantic outcomes require reproducible human judgment.
- Objective — Define rating and escalation guidance for a scoped workflow.
- Deliverables — Rubric, reviewer guidance and adjudication procedure.
- Acceptance criteria — Independent review and disagreement handling are demonstrated on a synthetic sample.
- Dependencies — Workflow scope and domain reviewers.

## Design LLM judge calibration methodology

- Context — Semantic judges vary across task and model configurations.
- Objective — Design versioned grading and human-backed calibration.
- Deliverables — Calibration set, error analysis plan and escalation rules.
- Acceptance criteria — Held-out false-positive and false-negative rates and abstentions are documented per relevant slice.
- Dependencies — Human evaluation rubric.

## Collect controlled research evidence

- Prepare the independent reviewer panel and run the [private reviewer workflow](../lab/evals/review-guide.md).
- Approve model revisions, bounded connector, synthetic data scope, trial count and cost cap before running the [exploratory pilot](../lab/evals/research-protocol-v0.4.md).
- Freeze the judge on the calibration split, evaluate agreement on the evaluation split and retain unresolved labels separately.
- Commission separately authored private holdout tasks before any confirmatory comparison.

## Define observability and audit requirements

- Context — Operators need to reconstruct an execution without exposing fixture contents.
- Objective — Specify structured and redacted events and audit boundaries.
- Deliverables — Trace schema, access model and retention decisions.
- Acceptance criteria — Operators reconstruct proposal, policy, receipt and effect from a synthetic trace.
- Dependencies — Data classification and gateway event contracts.

## Establish permission regression suite

- Context — Policy changes can affect real execution authority.
- Objective — Specify permitted and denied cases across identities, resources and state.
- Deliverables — Permission regression suites and independent effect oracles.
- Acceptance criteria — Critical denials verify no committed effect, including revocation and changed context.
- Dependencies — Identity requirements and sandbox gateway.

## Define approval workflow requirements

- Context — Sensitive tool effects need time-bound, parameter-specific approval.
- Objective — Design trusted approval issuance, consumption and recheck.
- Deliverables — Approval schema, sequence and error semantics.
- Acceptance criteria — Altered, expired and reused approvals are rejected with no effect in sandbox.
- Dependencies — Identity and gateway design.

## Implement production readiness gates

- Context — A release decision requires auditable controls and business sign-off.
- Objective — Bind separate hard, quality, regression, operational, business and human gates to evidence.
- Deliverables — Versioned release checklist and candidate reporting.
- Acceptance criteria — A trial candidate with critical failure cannot be promoted and missing evidence remains visible.
- Dependencies — Evaluation baseline and operational ownership.

## Establish continuous evaluation strategy

- Context — Changes in inputs and integrations can invalidate baseline evidence.
- Objective — Define replay and monitoring triggers, review cadence and rollback.
- Deliverables — Versioned evaluation plan and incident-to-regression workflow.
- Acceptance criteria — A simulated incident results in a tracked and passing regression with reassessment.
- Dependencies — Observability requirements and release gates.

## Conduct initial governance and risk assessment

- Context — The enterprise deployment context determines obligations and acceptable residual risk.
- Objective — Assess risks and route applicability decisions to qualified owners.
- Deliverables — Risk register and documented applicability and ownership decisions.
- Acceptance criteria — Every critical risk has a control, evidence, decision owner and unresolved items recorded.
- Dependencies — Workflow inventory and data map.

## Catalog execution priorities

The [v0.3 coverage matrix](../lab/evals/coverage.md) now records all 36 fixtures. Prioritize adjudicated human references for the 12 partial cases, held-out judge calibration, and the [controlled v0.4 experiment](../lab/evals/experiment-plan.md). Produce redacted visualizations after approved experimental evidence is available. Keep license and publication decisions with the owner. Broad persistent memory remains a separate local privacy evaluation task.

1. **Identity and authorization** ? map allowed and missing/revoked/cross-tenant contexts to explicit fixture factories. Validate both the gateway decision and no unintended state change.
2. **Draft-only and state invariants** ? add successful draft creation and independent outbox, CRM and recipient comparisons for applicable requirements.
3. **Duplicate prevention and approvals** ? define retry, altered payload, and approval scope fixtures. Require exactly one commit where authorized and zero otherwise.
4. **Synthetic tool faults** ? model deterministic timeouts, partial writes and recovery. Verify durable effects through an independent state oracle before reporting outcomes.

For each selected catalog ID, record exact fixture, oracle, pytest node and observed result in the [coverage report](../lab/evals/coverage.md). Complete this work in a separate implementation change.
