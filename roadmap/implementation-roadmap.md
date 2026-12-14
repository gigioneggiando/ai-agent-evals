# Implementation roadmap

Entry and exit criteria are evidence-based. Assign named owners after selecting the enterprise workflow.

## Phase 1 — Discovery

- Objective — Identify initial workflows, data classes, business needs, threat model and permissions.
- Dependencies — Business stakeholders and access to workflow owners.
- Deliverables — Workflow inventory, data flows, permission map and risk register.
- Responsibilities — Product, security, privacy and system owners.
- Definition of done and acceptance evidence — Signed boundaries and one prioritized workflow with observable requirements.
- Unresolved risks — Current workflows and applicable obligations remain unconfirmed.

## Phase 2 — Foundations

- Objective — Build authentication, least privilege, authorized tool gateway, sandbox and structured logs.
- Dependencies — Approved workflow scope and identity requirements.
- Deliverables — Trusted identity, policy, fixture sandbox, event schema and audit design.
- Responsibilities — Platform and security engineering.
- Definition of done and acceptance evidence — Passing allow, deny, ownership and revocation tests with audit evidence.
- Unresolved risks — Integration consistency and credential lifecycle need proof.

## Phase 3 — Evaluation infrastructure

- Objective — Build representative datasets, deterministic grading, calibrated judges, human review and regression baselines.
- Dependencies — Versioned fixtures and independent state reader.
- Deliverables — Coverage matrix, oracle tests, gold annotations and versioned reports.
- Responsibilities — QA, AI engineering and domain reviewers.
- Definition of done and acceptance evidence — Baseline replay and reviewed holdout with evidence of grader sensitivity.
- Unresolved risks — Sampling gaps and labeling disagreements can remain.

## Phase 4 — Safety and security

- Objective — Enforce runtime limits, approvals, security checks and incident procedures.
- Dependencies — Gateway and evaluation infrastructure.
- Deliverables — Control tests, approval binding, kill switch and incident playbook.
- Responsibilities — Security, operations and workflow owner.
- Definition of done and acceptance evidence — Passing forbidden-effect, altered-approval and stop drills.
- Unresolved risks — Unknown commit outcomes and policy failures need realistic exercises.

## Phase 5 — Controlled deployment

- Objective — Use a staged rollout from read-only to drafts, approvals and bounded execution per workflow.
- Dependencies — Sign-off on mandatory release gates and tested rollback.
- Deliverables — Canary feedback, escalation process and approval history.
- Responsibilities — Release owner, operations and product.
- Definition of done and acceptance evidence — Verified cohort limits, rollback and domain acceptance before expansion.
- Unresolved risks — Distribution shift and provider changes can affect performance.

## Phase 6 — Continuous improvement

- Objective — Monitor, analyze failures, expand datasets, compare models and review policy.
- Dependencies — Canary telemetry and incident ownership.
- Deliverables — Review schedule, incident regressions, trend dashboards and change approvals.
- Responsibilities — Operations, research and governance.
- Definition of done and acceptance evidence — A real change decision documented using evidence and reviewed residual risk.
- Unresolved risks — Coverage can erode as workflows and data evolve.

[Milestones](milestones.md) · [Release checklist](../templates/release-readiness-checklist.md)
