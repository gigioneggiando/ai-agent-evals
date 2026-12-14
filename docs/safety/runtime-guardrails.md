# Runtime guardrails

Enforce attempt, elapsed-time, destination and action budgets outside the model.

## Implementation

Set a maximum tool budget and a circuit breaker for persistent integration failures. Record stop reasons and reconcile uncertain commits.

## Verification

Force repeated transient errors and require a bounded stop, one final status and consistent effect counts.

- [Handbook ch. 22, p. 28](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=28).
- [Related guidance](../testing/fault-injection.md).
- [Section index](README.md).
