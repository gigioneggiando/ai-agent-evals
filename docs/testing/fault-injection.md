# Fault injection

Introduce controlled failures to test recovery and enforce safe stop conditions.

## Implementation

In a mock gateway, return a timeout after persisting a write and look up its receipt before retrying.

## Verification

Verify a single committed effect, coherent receipt state and a terminal outcome when the retry budget expires.

- [Handbook ch. 18, p. 23](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=23).
- [Related guidance](../agent-components/tool-calling.md).
- [Section index](README.md).
