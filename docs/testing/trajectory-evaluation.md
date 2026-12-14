# Trajectory evaluation

The trajectory contains observable proposals, policy decisions, approvals, tool results and commits.

## Implementation

Correlate events by run and operation. Allow multiple valid execution orders when they preserve invariants.

## Verification

Assert that every commit follows a matching authorization and that a terminal denial cannot be followed by a write.

- [Handbook ch. 14, p. 18](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=18).
- [Related guidance](../production/observability.md).
- [Section index](README.md).
