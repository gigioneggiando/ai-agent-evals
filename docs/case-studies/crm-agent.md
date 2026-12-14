# CRM update agent

Synthetic scenario. A user requests a phone change to contact C17.

## Implementation

Resolve the contact with ownership and tenant metadata, authorize the specified field change and bind a retry key.

## Verification

Accept exactly one phone change with preserved status. Require no writes for wrong tenant, missing scope or revoked account.

- [Handbook ch. 48, p. 59](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=59).
- [Related guidance](../identity-and-access/permission-testing.md).
- [Section index](README.md).
