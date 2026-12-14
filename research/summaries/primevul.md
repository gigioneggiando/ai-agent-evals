# PrimeVul

Yangruibo Ding, Yanjun Fu, Omniyyah Ibrahim, Chawin Sitawarin, Xinyun Chen, Basel Alomair, David Wagner, Baishakhi Ray, Yizheng Chen. **Vulnerability Detection with Code Language Models: How Far Are We?**. arXiv:2403.18624v2, version posted 2024-07-10. [Official version](https://arxiv.org/abs/2403.18624v2) · [Supplied PDF](../papers/primevul-2403.18624v2.pdf).

## Research question

How much do label noise, duplication, leakage and class balance distort vulnerability detection evaluation?

## Benchmark design and metrics

PrimeVul uses C/C++ function-level examples, refined labels, deduplication and a time-ordered split, with paired and imbalanced evaluation settings. The corpus contains 6,968 vulnerable and 228,800 benign functions across 755 projects. The authors report F1 and a detection score based on false negatives at a 0.5% false-positive tolerance. See ??III?IV.

## Findings reported by the authors

Reported detection drops in the more realistic settings, and separating near-identical vulnerable and fixed examples remains challenging. See the benchmark results.

## Limitations and applicability

Function labels can lose repository context. Deduplication and temporal splitting reduce some leakage, while closed-model pretraining exposure may remain unknown.

## Engineering implications

Group related examples, hold out future versions, audit labels and report alert burden alongside missed findings. Require human verification before treating a model finding as authoritative. Treat adoption as a separate validation exercise and report local outcomes independently.

[Handbook Appendix F, p. 93](../../docs/handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=93) links the paper to chapters 16, 19, 27. [Comparison](../benchmark-comparison.md) · [Research to engineering](../research-to-engineering.md)

**Review update (2026-12-14).** The [ICSE 2025 record](https://conf.researchr.org/details/icse-2025/icse-2025-research-track/17/Vulnerability-Detection-with-Code-Language-Models-How-Far-Are-We-) establishes publication. Temporal splits and paired code snapshots inform holdout design. They are not independent ground truth for agent behavior. No withdrawal notice was found on the inspected record. [Quality appraisal](../review/quality-appraisal.md#primevul2024).
