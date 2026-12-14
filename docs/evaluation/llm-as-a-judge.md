# LLM as a judge

A model judge scores semantic properties using an explicit rubric and evidence. It can be sensitive to order, verbosity and wording.

## Implementation

Use structured verdicts with score, criterion, cited evidence and abstention. Freeze the judge model and rubric.

## Verification

Measure agreement and critical false positives on a held-out labeled set. Repeat with swapped answer order and route disagreements to a reviewer.

- [Handbook ch. 10, p. 12](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=12).
- [Related guidance](human-as-a-judge.md).
- [Section index](README.md).
