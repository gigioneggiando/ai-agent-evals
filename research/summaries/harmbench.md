# HarmBench

Mantas Mazeika, Long Phan, Xuwang Yin, Andy Zou, Zifan Wang, Norman Mu, Elham Sakhaee, Nathaniel Li, Steven Basart, Bo Li, David Forsyth, Dan Hendrycks. **HarmBench: A Standardized Evaluation Framework for Automated Red Teaming and Robust Refusal**. arXiv:2402.04249v2, version posted 2024-02-27. [Official version](https://arxiv.org/abs/2402.04249v2).

## Research question

Can researchers compare robust refusal across models under a shared behavioral evaluation protocol?

## Benchmark design and metrics

Section 3 pairs 510 behaviors (100 validation and 410 test) with generation and an automated behavioral grader. The comparison covers 18 methods and 33 models and defenses. A key metric is the fraction of cases classified as behavior success.

## Findings reported by the authors

The authors report varying robustness across the methods and defenses evaluated. They also report a training-based defense improvement in their experimental setup.

## Limitations and applicability

Text classification and benchmark behavior coverage constrain the results. Classifier error and version drift matter, and there is no enterprise authorization oracle.

## Engineering implications

Use versioned refusal rubrics and human-calibrated grading. Track abstentions and grader errors by severity and keep automated scoring separate from hard authorization checks. Treat adoption as a separate validation exercise and report local outcomes independently.

[Handbook Appendix F, p. 91](../../docs/handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=91) links the paper to chapters 09–12, 20, 27. [Comparison](../benchmark-comparison.md) · [Research to engineering](../research-to-engineering.md)

**Review update (2026-12-14).** The [ICML 2024 record](https://proceedings.mlr.press/v235/mazeika24a.html) establishes publication. The pinned study evaluates response behavior with a fitted classifier, which is an evidence target distinct from tool authorization or observed effects. No withdrawal notice was found on the inspected record. [Quality appraisal](../review/quality-appraisal.md#harmbench2024).
