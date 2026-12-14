# Multi-agent safety

Delegation crosses a workload boundary. Subtasks carry scoped authority and a shared execution budget.

## Implementation

Assign each worker its own identity and contract, and route tool effects through a common gateway with correlated traces.

## Verification

Verify delegation cannot broaden access, cycles stop at the budget, and upstream cancellation reaches pending subtasks.

- [Handbook ch. 36, p. 43](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=43).
- [Related guidance](../identity-and-access/permission-propagation.md).
- [Section index](README.md).
