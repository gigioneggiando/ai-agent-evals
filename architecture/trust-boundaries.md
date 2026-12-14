# Trust boundaries and data flow

| Boundary | Authoritative source | Control and verification |
| --- | --- | --- |
| Caller to orchestration | Authenticated issuer and user directory | Verify token audience and expiry, then resolve current identity and tenant. |
| External data to model | Provenance metadata from retrieval and tools | Filter data by permission before model exposure. Test that content cannot change contract or authority. |
| Model to gateway | Validated proposal plus server-owned context | Validate types and resource reference, then authorize the exact action. |
| Gateway to integration | Scoped service identity and signed decision or approval | Limit downstream credentials, recheck current policy, enforce idempotency and capture receipts. |
| State to evaluation | Independent read channel scoped to fixtures | Compare state changes without trusting response text. Restrict access and retention of evidence. |

[Threat modeling](../docs/security/threat-modeling.md) · [Reference architecture](reference-architecture.md)
