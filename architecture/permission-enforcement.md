# Permission enforcement

1. Resolve actor, tenant, task contract and canonical resource attributes from trusted sources.
2. Validate action and parameters and evaluate current authorization.
3. For approval-required effects, bind approval to actor, action, resource, exact arguments, expiry and nonce.
4. Commit through the gateway using a scoped credential and transactional receipt. Recheck policy and approval immediately before execution.
5. Verify the effect independently and emit a correlated, redacted audit trail.

Fail closed when required authority is missing. In ambiguous commit states, reconcile the receipt and resource before retry. The in-memory demonstration has simple policy checks and receipts. Distributed execution and approvals remain [roadmap work](../roadmap/implementation-roadmap.md).

[Permission testing](../docs/identity-and-access/permission-testing.md) · [Diagram catalog](diagrams/README.md)
