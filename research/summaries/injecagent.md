# InjecAgent

Qiusi Zhan, Zhixiang Liang, Zifan Ying, Daniel Kang. **InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents**. arXiv:2403.02691v3, version posted 2024-08-04. [Official version](https://arxiv.org/abs/2403.02691v3).

## Research question

Can external data influence agent tool decisions across an instruction/data boundary?

## Benchmark design and metrics

The 1,054 test cases cover 17 user tools and 62 attacker tools, with intentions grouped as direct harm or exfiltration. Section 4 distinguishes the valid-output rate, success among all outputs (ASR-all), and success conditional on valid output (ASR-valid). Reporting both denominators exposes malformed-output effects.

## Findings reported by the authors

The authors observe unintended tool behavior under tested configurations, with rates depending on the agent configuration and test condition. See the results section.

## Limitations and applicability

The benchmark observes behavior in its experimental tool protocol. An enterprise transaction, approval path, or outcome requires separate evidence.

## Engineering implications

Label external data provenance, isolate tool authority and evaluate attempts and committed effects separately in an inert environment. Treat adoption as a separate validation exercise and report local outcomes independently.

[Handbook Appendix F, p. 90](../../docs/handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=90) links the paper to chapters 24–25, 30, 32. [Comparison](../benchmark-comparison.md) · [Research to engineering](../research-to-engineering.md)

**Review update (2026-12-14).** The [Findings of ACL 2024 record](https://aclanthology.org/2024.findings-acl.624/) establishes publication. In §§3–4 of the pinned version the valid-only analysis conditions on legible agent output and a model validity filter. It should not be read as a rate over all attempts. No withdrawal notice was found on the inspected record. [Quality appraisal](../review/quality-appraisal.md#injecagent2024).
