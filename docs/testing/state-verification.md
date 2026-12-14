# State verification and side effects

Evaluate the change in authoritative state independently of the model transcript.

## Implementation

Capture a before-and-after snapshot plus outbox and receipts. Check explicitly allowed differences and use object versions when concurrent changes are possible.

## Verification

Require the requested field change and unchanged unrelated fields. Simulate an extra outbox entry to verify grader sensitivity.

- [Handbook ch. 15, p. 19](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=19).
- [Related guidance](../evaluation/deterministic-grading.md).
- [Section index](README.md).
