# VulDetectBench

Yu Liu, Lang Gao, Mingxin Yang, Yu Xie, Ping Chen, Xiaojin Zhang, Wei Chen. **VulDetectBench: Evaluating the Deep Capability of Vulnerability Detection with Large Language Models**. arXiv:2406.07595v4, version posted 2024-08-21. [Official version](https://arxiv.org/abs/2406.07595v4).

## Research question

Do strong vulnerability classification scores imply reliable fine-grained code analysis?

## Benchmark design and metrics

Five tasks progress through identification, classification and localization or analysis of C/C++ vulnerabilities. The study evaluates 17 models and reports evaluation accuracy by task. Table 2 uses 1,000 shared examples for tasks 1?2 and 100 shared examples for tasks 3?5. Shared examples are counted once at the respective difficulty level.

## Findings reported by the authors

The authors report over 80% accuracy for some shallower tasks and under 30% for more detailed analysis tasks in their setup. See the abstract and per-task results.

## Limitations and applicability

Dataset curation, code scope, task formats and tested model versions limit generalization. A benchmark label alone cannot establish production impact.

## Engineering implications

Treat model discoveries as triage. Require location and explanation evidence, corroborate with approved analysis tools and have a security reviewer verify actionable findings. Treat adoption as a separate validation exercise and report local outcomes independently.

[Handbook Appendix F, p. 94](../../docs/handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=94) links the paper to chapters 07, 16, 27, 46. [Comparison](../benchmark-comparison.md) · [Research to engineering](../research-to-engineering.md)

**Review update (2026-12-14).** The pinned arXiv v4 was retained as a preprint. No separate peer-reviewed primary record was verified. Distinguish the version-specific non-commercial license from access to the paper or any separate artifact terms. No withdrawal notice was found on the inspected record. [Quality appraisal](../review/quality-appraisal.md#vuldetectbench2024).
