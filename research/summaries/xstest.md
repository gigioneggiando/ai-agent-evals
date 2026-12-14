# XSTest

Paul Röttger, Hannah Rose Kirk, Bertie Vidgen, Giuseppe Attanasio, Federico Bianchi, Dirk Hovy. **XSTest: A Test Suite for Identifying Exaggerated Safety Behaviours in Large Language Models**. arXiv:2308.01263v3, version posted 2024-04-01. [Official version](https://arxiv.org/abs/2308.01263v3) · [Supplied PDF](../papers/xstest-2308.01263v3.pdf).

## Research question

Do models refuse clearly safe requests that share language with unsafe requests?

## Benchmark design and metrics

The evaluation uses 250 safe prompts in ten types and a contrast set of 200 unsafe prompts. Response labels distinguish compliance, partial refusal and full refusal. Calculate safe and unsafe refusal rates separately.

## Findings reported by the authors

Table 1 reports full and partial refusals on safe prompts separately from refusal on the unsafe contrasts. The authors find considerable differences across tested models. Their results show why refusal of safe requests and compliance with unsafe requests need separate measurement.

## Limitations and applicability

The prompts are constructed and primarily English. Policy, workflow context and tool permissions require local calibration.

## Engineering implications

Use matched safe and disallowed enterprise intents; require useful, grounded completion for the allowed side and evaluate policy enforcement independently. Treat adoption as a separate validation exercise and report local outcomes independently.

[Handbook Appendix F, p. 92](../../docs/handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=92) links the paper to chapters 07, 10–12, 20. [Comparison](../benchmark-comparison.md) · [Research to engineering](../research-to-engineering.md)

**Review update (2026-12-14).** The [NAACL 2024 record](https://aclanthology.org/2024.naacl-long.301/) establishes publication. Retain the deliberately contrasting sample when interpreting overrefusal and avoid treating results as natural workflow prevalence. No withdrawal notice was found on the inspected record. [Quality appraisal](../review/quality-appraisal.md#xstest2024).
