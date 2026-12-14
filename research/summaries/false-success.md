# From Confident Closing to Silent Failure: Characterizing False Success in LLM Agents

`advani2026` · Laksh Advani · 2026 · ICML 2026 FAGEN workshop, arXiv version

Retrospective false-success measurement. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2606.09863v1](https://arxiv.org/abs/2606.09863v1) · [Reviewed full text](https://arxiv.org/html/2606.09863v1) · [Publication status](https://arxiv.org/abs/2606.09863v1)

**Design and measurement.** §3 retrospectively analyzes public τ²-bench submissions and AppWorld runs. It separates success claims from programmatic reward and distinguishes honest failure from false success. Natural-language claim labels in τ²-bench need separate validation. Structured status is available only for selected AppWorld architectures.

**Findings and limits.** §§4.1–4.3 and Table 2 report 1,425 false successes among 1,879 failed AppWorld runs with explicit status from FullCodeRefl and IPFuncall across four model families. The selected denominator is crucial. Tested trace-only judges struggled. Domain differences and corpus selection do not isolate the causal effect of user verification.

**Implications for this lab.** Treat false success as direct prior work. Extend the question only if the comparison targets a distinct cause or intervention, for example which independent evidence is available when an action is denied.

**Artifacts and rights.** The methods describe source corpora, task-disjoint evaluation and a data/code statement. Vendor configurations and artifact revisions were not independently reproduced. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#advani2026).
