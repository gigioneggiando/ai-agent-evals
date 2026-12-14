# The Alternative Annotator Test for LLM-as-a-Judge: How to Statistically Justify Replacing Human Annotators with LLMs

`calderon2025` · Nitay Calderon; Roi Reichart; Rotem Dror · 2025 · ACL 2025

Statistical methodology. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2501.10970v4](https://arxiv.org/abs/2501.10970v4) · [Reviewed full text](https://arxiv.org/html/2501.10970v4) · [Publication status](https://aclanthology.org/2025.acl-long.782/) · [DOI](https://doi.org/10.18653/v1/2025.acl-long.782)

**Design and measurement.** §§3–5 compare a model annotator with a human annotator using the judgments of other annotators as the comparison set, with task-specific loss and a tolerance. Ten datasets illustrate the procedure. The relevant unit is the item with its annotator panel.

**Findings and limits.** The method provides an interpretable comparison under its annotation and sampling assumptions. It tests agreement with a panel rather than correctness against independently measured state. Annotator composition and tolerance affect the conclusion.

**Implications for this lab.** Before substituting an LM for a reviewer, freeze a defensible tolerance and collect enough independent labels to evaluate it. Keep the existing two-reviewer kit for actual manual annotation and assess whether a separate larger panel is needed for this test.

**Artifacts and rights.** Statistical procedure and dataset-specific details are given in the paper and appendices. See the [subsequent resampling preprint](https://arxiv.org/abs/2611.26073) for a relaxation of the shared-annotator design. Paper rights. [CC 0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#calderon2025).
