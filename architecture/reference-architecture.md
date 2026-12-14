# Reference architecture

| Plane | Responsibility | Primary interface |
| --- | --- | --- |
| Model | Produce bounded proposals and answers | Typed proposed action and observed result |
| Control | Authenticate, bind task intent and budget, validate, evaluate policy and collect approvals | Trusted principal, contract, versioned policy decision |
| Data | Maintain tenant-scoped canonical state and retrieved data provenance | Authorized reads and state snapshots |
| Execution | Enforce exact permissions through a gateway and commit side effects transactionally | Idempotent request and verifiable receipt |
| Evaluation | Replay versioned fixtures and grade independent effects and semantic quality | Immutable configuration and independent evidence |

The gateway owns downstream credentials. The model consumes scoped results and can request another step only within the contract. Execution emits receipts and correlated audit events. The evaluator reads real or mock state through independent read authority.

[Diagram catalog](diagrams/README.md) · [Trust boundaries](trust-boundaries.md) · [Handbook ch. 44](../docs/handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=54)
