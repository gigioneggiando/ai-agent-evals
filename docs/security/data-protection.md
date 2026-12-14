# Data protection

Data controls apply to retrieval, prompts, tools, logs, caches and persisted memory.

## Implementation

Apply scoped access before retrieval. Record policy, tenant and expiry in cache keys and redact sensitive trace values.

## Verification

Verify tenant isolation in retrieval and caches, deletion propagation and log output against synthetic labels.

- [Handbook ch. 32, p. 39](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=39).
- [Related guidance](../agent-components/memory-evaluation.md).
- [Section index](README.md).
