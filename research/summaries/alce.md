# Enabling Large Language Models to Generate Text with Citations

`gao2023` · Tianyu Gao; Howard Yen; Jiatong Yu; Danqi Chen · 2023 · EMNLP 2023

Grounded-answer benchmark. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[Primary record](https://aclanthology.org/2023.emnlp-main.398/) · [Reviewed full text](https://aclanthology.org/2023.emnlp-main.398.pdf) · [Publication status](https://aclanthology.org/2023.emnlp-main.398/) · [DOI](https://doi.org/10.18653/v1/2023.emnlp-main.398)

**Design and measurement.** §§3.2–3.3 separate answer correctness, citation recall (supported statements over statements) and citation precision (supporting citations over citations). The benchmark covers ASQA, QAMPARI and ELI5 and uses an NLI model for support, with human checks on selected configurations.

**Findings and limits.** §§5–6 and Tables 8–9 show useful but imperfect agreement, especially when comparing different notions of citation support. True statements can lack citation support, and a supporting source can be stale or ineligible for a particular workflow.

**Implications for this lab.** For C04 and A05, distinguish eligible access, accurate citation, support for individual claims, coverage of requested claims and conflict adjudication. Keep source authority and time validity explicit.

**Artifacts and rights.** The paper links materials and includes human rubric details in Appendix F. Data and repository terms are separate. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#gao2023).
