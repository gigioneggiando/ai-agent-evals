# Representation-based Broad Hallucination Detectors Fail to Generalize Out of Distribution

`dubanowska2025` · Zuzanna Dubanowska; Maciej Żelaszczyk; Michał Brzozowski; Paolo Mandica; Michał P. Karpowicz · 2025 · Findings of EMNLP 2025

Negative transfer study. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[Primary record](https://aclanthology.org/2025.findings-emnlp.952/) · [Reviewed full text](https://aclanthology.org/2025.findings-emnlp.952.pdf) · [Publication status](https://aclanthology.org/2025.findings-emnlp.952/) · [DOI](https://doi.org/10.18653/v1/2025.findings-emnlp.952)

**Design and measurement.** §§2–4 compare internal-representation detectors including simple probes and sparse features. The authors control for spurious structure in RAGTruth and examine transfer to other datasets. Response-level hallucination labels here are a broad classification target.

**Findings and limits.** The paper's results and Limitations section report that tested methods were near chance in their out-of-distribution settings and that simple probes were competitive after controls. The claim is about these methods and splits, with no universal impossibility result.

**Implications for this lab.** Treat calibration from one dataset as provisional. Validate on a workflow-disjoint reference set and retain direct citation or state checking wherever available.

**Artifacts and rights.** Configurations and analyses are in the proceedings and appendices. Exact released detector revisions were not verified. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#dubanowska2025).
