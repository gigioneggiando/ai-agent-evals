# RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models

`niu2024` · Cheng Niu; Yuanhao Wu; Juno Zhu; Siliang Xu; KaShun Shum; Randy Zhong; Juntong Song; Tong Zhang · 2024 · ACL 2024

Reference data and detection. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[Primary record](https://aclanthology.org/2024.acl-long.585/) · [Reviewed full text](https://aclanthology.org/2024.acl-long.585.pdf) · [Publication status](https://aclanthology.org/2024.acl-long.585/) · [DOI](https://doi.org/10.18653/v1/2024.acl-long.585)

**Design and measurement.** §§2–3 curate nearly 18,000 responses generated with retrieval for question answering, summaries and structured-data descriptions. Manual response and span labels mark unsupported or contradictory content relative to supplied context. The detection target can be a response or a span.

**Findings and limits.** §4 compares prompt-based and fine-tuned detectors. A tuned detector can be useful within this corpus. Its labels depend on the supplied reference text, and strong in-domain detection does not establish transfer to different model, source or workflow distributions.

**Implications for this lab.** Use span-level judgments when scoring groundedness in C04. Hold out source and model families and retain a human audit. Compare with Dubanowska et al.'s negative transfer results.

**Artifacts and rights.** Dataset and benchmark links are in the paper. Article and data terms must be checked separately before any reuse. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#niu2024).
