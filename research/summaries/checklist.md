# Beyond Accuracy: Behavioral Testing of NLP Models with CheckList

`ribeiro2020` · Marco Tulio Ribeiro; Tongshuang Wu; Carlos Guestrin; Sameer Singh · 2020 · ACL 2020

Behavioral test design. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[Primary record](https://aclanthology.org/2020.acl-main.442/) · [Reviewed full text](https://aclanthology.org/2020.acl-main.442.pdf) · [Publication status](https://aclanthology.org/2020.acl-main.442/) · [DOI](https://doi.org/10.18653/v1/2020.acl-main.442)

**Design and measurement.** §2 presents minimum-functionality, invariance and directional expectation tests organized by capability. §§3–4 apply the method to sentiment, duplicate detection and reading comprehension, and study how the tool helps people generate tests. The test case is a behavioral probe, not a population survey.

**Findings and limits.** The case studies expose repeatable problems missed by aggregate accuracy. Human-authored transformations and expected directions can themselves be invalid. A failure-rate estimate from adversarially sampled probes is conditional on that test suite.

**Implications for this lab.** Define equivalence and expected direction with domain owners. Build task families around A01–A06 and verify equivalent world states before interpreting different actions as a failure.

**Artifacts and rights.** The authors link a test-generation tool and test suites. See §2 and the paper's artifact link for test construction. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#ribeiro2020).
