# Consistency as a Testable Property: Statistical Methods to Evaluate AI Agent Reliability

`raj2026` · Harsh Raj; Niranjan Orkat; Suvrorup Mukherjee; Aritra Guha; Cheryl Flynn; Subhabrata Majumdar · 2026 · NeurIPS 2026

Statistical methodology. Relevant full-text sections reviewed on 2026-12-14. The current arXiv revision adds methodology and diagnostics. No withdrawal notice found.
[2605.10516v2](https://arxiv.org/abs/2605.10516v2) · [Reviewed full text](https://arxiv.org/html/2605.10516v2) · [Publication status](https://neurips.cc/virtual/2026/poster/155880)

**Design and measurement.** §§3–5 propose output-consistency U-statistics and trajectory comparisons. Each benchmark instance receives one base trial and three perturbed variants across software, data transformation and function-calling tasks. Examples include semantically targeted paraphrase checks. Appendix E.3 audits perturbation equivalence.

**Findings and limits.** §§5.2–6 and Fig. 2 show trajectory differences can persist when final outputs look similar. The compared setups bind model and scaffold together, so model effects cannot be identified separately. Imperfect equivalence and different valid paths complicate trajectory distance.

**Implications for this lab.** Have humans confirm equivalence and score effects before trajectory similarity. Use paired scenario-level estimates and keep repeats nested rather than treating variants as new independent tasks.

**Artifacts and rights.** The paper publishes estimators, proofs, test assumptions and illustrative perturbation audits. Code revision not verified. Paper rights. [arXiv non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#raj2026).
