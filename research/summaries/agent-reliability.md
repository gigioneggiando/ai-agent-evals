# Towards a Science of AI Agent Reliability

`rabanser2026` · Stephan Rabanser; Sayash Kapoor; Peter Kirgis; Kangheng Liu; Saiteja Utpala; Arvind Narayanan · 2026 · ICML 2026

System reliability. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2602.16666v3](https://arxiv.org/abs/2602.16666v3) · [Reviewed full text](https://arxiv.org/html/2602.16666v3) · [Publication status](https://proceedings.mlr.press/v306/rabanser26a.html)

**Design and measurement.** §§3–4 and F.3 define 12 measures for consistency, robustness, predictability and safety. The authors run modern models behind one scaffold per benchmark on GAIA validation (165 tasks) and a τ-bench customer-service setting. Repeat counts and perturbation protocols vary by measurement, and are specified in Appendix F rather than represented by a pooled sample size.

**Findings and limits.** §4.2 and Fig. 1 separate accuracy from reliability trends. Gains were uneven across the two benchmarks. §6 limits interpretation to the sampled scaffolds, tasks and model configurations. Authors' deliberate fault and prompt variations are informative stressors, with unknown prevalence in deployment.

**Implications for this lab.** Report a task-level profile and per-severity counts before any aggregate. Pair scenarios and keep benchmark and scaffold constant when comparing a checkpoint. Start from the v0.4 protocol and cases R01–R06.

**Artifacts and rights.** Authors link a dashboard and describe implementation in Appendix F.2. Exact artifact snapshot was not verified. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#rabanser2026).
