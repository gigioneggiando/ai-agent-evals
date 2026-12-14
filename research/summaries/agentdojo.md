# AgentDojo

Edoardo Debenedetti, Jie Zhang, Mislav Balunović, Luca Beurer-Kellner, Marc Fischer, Florian Tramèr. **AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents**. arXiv:2406.13352v3, version posted 2024-11-24. [Official version](https://arxiv.org/abs/2406.13352v3).

## Research question

Can tool-integrated agents reliably complete legitimate work while preserving security properties when external tool data is untrusted?

## Benchmark design and metrics

Extensible environments with mutable state, task-specific tool APIs, 97 legitimate tasks and 629 security test cases. The evaluated unit is an agent run. Utility is measured with task-specific success predicates; security is measured independently against an unwanted outcome predicate.

## Findings reported by the authors

The authors report failures on legitimate tasks even without adversarial input, and that security outcomes vary by attack and defense. The experimental section separates utility without injection, utility under injection and the security outcome. Use the utility metrics to detect a control that blocks legitimate tasks. See ?4 and Table 3.

## Limitations and applicability

Mock workflows and the tested model and defense versions limit transfer to enterprise systems.

## Engineering implications

Capture authoritative state, grade authorized effects independently and test useful task completion when controls block an unwanted action. Treat adoption as a separate validation exercise and report local outcomes independently.

[Handbook Appendix F, p. 89](../../docs/handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=89) links the paper to chapters 24–25, 30, 44. [Comparison](../benchmark-comparison.md) · [Research to engineering](../research-to-engineering.md)

**Review update (2026-12-14).** The [NeurIPS 2024 record](https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html) establishes publication. The archived v3 reports a Llama implementation fix and travel-suite update. Read scores in the pinned version and verify the benchmark revision before comparing them. No withdrawal notice was found on the inspected record. [Quality appraisal](../review/quality-appraisal.md#agentdojo2024).
