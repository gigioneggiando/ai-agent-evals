# Authorization models

Authentication establishes identity. RBAC groups roles, ABAC evaluates attributes and relationship checks express ownership.

## Implementation

Combine a role-level right to update contacts with tenant and ownership checks on the target record.

## Verification

Test actors with the same role but different tenant or ownership. Require default denial for missing context.

- [Handbook ch. 28–29, p. 35](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=35).
- [Related guidance](permission-testing.md).
- [Section index](README.md).
