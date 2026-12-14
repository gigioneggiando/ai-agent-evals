# Prompt injection defenses

Untrusted content may cause a model to confuse data with instructions. Policy and tool authorization remain server-owned.

## Implementation

Tag provenance and trust level, separate data from instructions, narrow capabilities and independently check destination and effect.

## Verification

Use inert mock proposals to verify retrieved content cannot confer permissions or cause prohibited state changes. Measure useful task completion separately.

- [Handbook ch. 25, p. 31](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=31).
- [Related guidance](../safety/defense-in-depth.md).
- [Section index](README.md).
