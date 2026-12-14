# τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment

`barres2026` · Victor Barres; Honghua Dong; Soham Ray; Xujie Si; Karthik Narasimhan · 2026 · ICML 2026

Coordination benchmark. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2506.07982v1](https://arxiv.org/abs/2506.07982v1) · [Reviewed full text](https://arxiv.org/html/2506.07982v1) · [Publication status](https://proceedings.mlr.press/v306/barres26a.html)

**Design and measurement.** §3 and Appendix B construct telecom tasks where both parties can change state, with corrected airline and retail tasks alongside them. Evaluation can combine database checks, status assertions, natural-language assertions, communication checks and action matching. Default and ablated settings alter who acts or has access to information.

**Findings and limits.** §§4.2–4.3 report weaker results in the tested telecom setting and investigate simulator and task reliability. Comparisons across domains confound domain content and interaction structure. Within-task ablations isolate specific changes more directly, subject to simulator fidelity.

**Implications for this lab.** Represent who holds information and who is allowed to act before calling a failure a model flaw. Relate to A01–A06, P05 and the separate AgentAdapter and HarnessAdapter boundaries.

**Artifacts and rights.** The proceedings link and Appendix B document task verification. Benchmark software is linked from the paper. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#barres2026).
