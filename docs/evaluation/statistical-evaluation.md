# Statistical evaluation

Repeat trials with reset fixtures. For independent trials with per-trial success probability p, pass@k is 1 − (1 − p)^k and pass^k is p^k.

## Implementation

Use paired scenario comparisons and Wilson intervals for independent rates. Account for clustering when runs share users or fixtures.

## Verification

Report sampling protocol and denominators. With zero failures in n independent trials, the one-sided 95% upper failure bound is 1 − 0.05^(1/n). Reassess coverage after distribution shift.

- [Handbook ch. 19, p. 24](../handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=24).
- [Related guidance](../production/continuous-evaluation.md).
- [Section index](README.md).
