# AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents

`wang2026` · Haoyu Wang; Christopher M. Poskitt; Jun Sun · 2026 · ICSE 2026

Runtime control. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2503.18666v3](https://arxiv.org/abs/2503.18666v3) · [Reviewed full text](https://arxiv.org/html/2503.18666v3) · [Publication status](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/29/AgentSpec-Customizable-Runtime-Enforcement-for-Safe-and-Reliable-LLM-Agents) · [DOI](https://doi.org/10.1145/3744916.3764546)

**Design and measurement.** §§3–5 define runtime triggers, predicates and enforcement actions. Evaluation spans code, embodied and driving settings, with rule expressiveness, interception, transfer and overhead evaluated for selected tasks. The unit is a tested scenario or positioned rule invocation, depending on the research question.

**Findings and limits.** §§5.2–5.5 find evidence for interception at the observed boundaries under the implemented rules. §6.3 notes limitations for trajectory-level consequences. Interception coverage, rule correctness and enforcement placement bound the result.

**Implications for this lab.** Map to ControlledGateway and the denial oracles in P03, P05 and E04. A future paired comparison could vary only the placement or provenance of a permitted rule within the synthetic harness.

**Artifacts and rights.** The paper links implementation and study artifacts. Redistribution terms for those artifacts are independent of paper access. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#wang2026).
