# Approval workflows

An approval grants consent for one precisely described effect within current authorization.

## Implementation

Bind principal, target, action, canonical parameters, expiry and nonce. Recheck policy before commit and consume approval atomically.

## Verification

Test missing, expired, repeated and altered approvals and show only the approved effect commits.

- [Handbook ch. 23, p. 29](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=29).
- [Related guidance](../safety/human-oversight.md).
- [Section index](README.md).
