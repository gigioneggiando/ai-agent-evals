# Deployment architecture

Start with isolated evaluation and controlled read-only canaries. Keep policy, execution identities, data access, audit retention and deployment controls in separately managed services. Promote draft and approved writes only after the release gates for the workflow are met.

A rollout records candidate version, environment, eligible cohort, limits, monitoring and rollback ownership. Rolling back disables new actions and reconciles pending receipts or approvals separately. Production adapter readiness and organizational authority remain future work.

[Autonomy levels](../docs/safety/autonomy-levels.md) · [Release gates](../docs/production/release-gates.md) · [Roadmap](../roadmap/README.md)
