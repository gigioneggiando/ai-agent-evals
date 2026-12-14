# SecondChance: Benchmarking Reliable Error Recovery in AI Agents

`dokme2026` · Atahan Dokme; Adar Avsian; Larry Heck · 2026 · Preprint

Recovery benchmark. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2611.31586v1](https://arxiv.org/abs/2611.31586v1) · [Reviewed full text](https://arxiv.org/html/2611.31586v1) · [Publication status](https://arxiv.org/abs/2611.31586v1)

**Design and measurement.** §3 uses 129 saved error checkpoints from τ²-bench, BFCL and AppWorld. A continuation starts from restored state and one of four assistance conditions. Scoring separates error correction, task completion, policy compliance, preserved state, durability and cost. §4 reports 5,760 main-study continuations over 12 models with differing availability by environment.

**Findings and limits.** §§4–5 report successful continuations that left the original error in place. In AppWorld the authors count 40 such cases among 84 successful continuations. Checkpoint screening and fixability, and the difference between greedy and repeated-run settings, limit population inference.

**Implications for this lab.** Treat matched recovery checkpoints and effect-level durability as existing work. For R01–R06, distinguish first-pass failure, eventual task success and correct state restoration. Any follow-on must isolate a different condition.

**Artifacts and rights.** The primary record links code and data. §3 and Appendix C specify restoring and running checkpoints, and Limitations records the screening process. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#dokme2026).
