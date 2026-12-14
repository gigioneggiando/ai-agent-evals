# Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena

`zheng2023` · Lianmin Zheng; Wei-Lin Chiang; Ying Sheng; Siyuan Zhuang; Zhanghao Wu; Yonghao Zhuang; Zi Lin; Zhuohan Li; Dacheng Li; Eric P. Xing; Hao Zhang; Joseph E. Gonzalez; Ion Stoica · 2023 · NeurIPS 2023

Preference judgment. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2306.05685v4](https://arxiv.org/abs/2306.05685v4) · [Reviewed full text](https://arxiv.org/html/2306.05685v4) · [Publication status](https://proceedings.neurips.cc/paper_files/paper/2023/hash/91f18a1287b398d378ef22505bf41832-Abstract-Datasets_and_Benchmarks.html) · [DOI](https://doi.org/10.52202/075280-2020)

**Design and measurement.** §§2–4 contrast 80 multi-turn MT-Bench questions with crowd comparisons in Chatbot Arena. Pairwise agreement with humans is computed under the study's presentation, tie and category rules. §3.3 probes position, verbosity and reasoning limitations.

**Findings and limits.** §4.2 reports high agreement for GPT-4 under these preference protocols. Agreement depends on comparison definitions and which examples are scored. It does not show that the judge can verify external actions or be calibrated on a new rubric.

**Implications for this lab.** Randomize or swap answer order and vary verbosity in judge validation for S03. Keep evidence, authorization and task state outside text preference judging.

**Artifacts and rights.** Prompts, votes and code are linked in the paper and data release appendix. Exact provider revisions may not be reproducible. Paper rights. [arXiv non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#zheng2023).
