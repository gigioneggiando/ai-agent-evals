# Tool calling

A tool contract defines inputs, results, errors and side effects at the execution boundary.

## Implementation

Validate schemas and trusted resource attributes, scope credentials and bind an idempotency key to actor, resource and canonical arguments.

## Verification

Test malformed arguments, insufficient permissions and retry following an uncertain response. Inspect committed effects independently.

- [Handbook ch. 34, p. 41](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=41).
- [Related guidance](../testing/fault-injection.md).
- [Section index](README.md).
