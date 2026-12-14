# Multi-tool reporting agent

Synthetic scenario. A user requests a customer report combining documents, CRM and a calculation.

## Implementation

Grant scoped reads and local calculation. Verify join keys and source versions, and stop on required source loss.

## Verification

Require correct totals, provenance per material claim, bounded retries and no write effects.

- [Handbook ch. 51, p. 62](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=62).
- [Related guidance](../agent-components/multi-agent-safety.md).
- [Section index](README.md).
