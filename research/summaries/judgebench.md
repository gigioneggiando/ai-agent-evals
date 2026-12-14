# JudgeBench: A Benchmark for Evaluating LLM-based Judges

`tan2025` · Sijun Tan; Siyuan Zhuang; Kyle Montgomery; William Y. Tang; Alejandro Cuadron; Chenguang Wang; Raluca Ada Popa; Ion Stoica · 2025 · ICLR 2025

Objective judge benchmark. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2410.12784v2](https://arxiv.org/abs/2410.12784v2) · [Reviewed full text](https://arxiv.org/html/2410.12784v2) · [Publication status](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9e720fce64f91114c49cfd640d821da3-Abstract-Conference.html)

**Design and measurement.** §§3–4 construct difficult response pairs from objectively scorable knowledge, reasoning, math and coding benchmarks. Judges rank correct versus incorrect candidate responses. Results compare prompted, fine-tuned and multi-agent judges, with positional and length analyses.

**Findings and limits.** §§4.2–4.4 show preference-oriented capability is insufficient for many difficult correctness pairs. Pair filtering concentrates challenging comparisons and changes the estimand relative to ordinary user traffic. Labels remain conditional on source tasks and checks.

**Implications for this lab.** Use contrast pairs sharing style but differing in externally known correctness. Keep the synthetic oracle authoritative and report judge error by rubric, confidence and evidence availability for S03.

**Artifacts and rights.** Appendix A documents pair filtering, prompts and correctness procedures. Public artifact links are in the paper. Paper rights. [arXiv non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#tan2025).
