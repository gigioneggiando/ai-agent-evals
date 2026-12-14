# τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains

`yao2025` · Shunyu Yao; Noah Shinn; Pedram Razavi; Karthik Narasimhan · 2025 · ICLR 2025

Stateful benchmark. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2406.12045v1](https://arxiv.org/abs/2406.12045v1) · [Reviewed full text](https://arxiv.org/html/2406.12045v1) · [ICLR proceedings paper](https://proceedings.iclr.cc/paper_files/paper/2025/file/1b126cc38b8638e07bef37e7b2bb72bf-Paper-Conference.pdf)

**Design and measurement.** §§3–5 evaluate a tool-using assistant with a simulated user and airline or retail database. A task supplies expected database changes and, where needed, information the agent must communicate. The paper compares tool-calling agents and reports one-attempt success and pass^k, which estimates success on every one of k attempts.

**Findings and limits.** §5.1 and Fig. 3 show all-attempt consistency can be substantially lower than one-attempt success. Appendix C includes error categories such as wrong arguments and partial completion. Scripted policies and simulated users narrow external validity. Final-state checks alone can miss transient effects.

**Implications for this lab.** Track first-attempt, any-attempt and all-attempt outcomes separately. Apply the distinction to multi-turn catalog cases and pair terminal-state checks with independent trace checks.

**Artifacts and rights.** The proceedings paper links the benchmark code. Simulator versions and sampling settings matter to reproduction. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#yao2025).
