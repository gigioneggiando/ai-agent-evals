# LLMs instead of Human Judges? A Large Scale Empirical Study across 20 NLP Evaluation Tasks

`bavaresco2025` · Anna Bavaresco; Raffaella Bernardi; Leonardo Bertolazzi; Desmond Elliott; Raquel Fernández; Albert Gatt; Esam Ghaleb; Mario Giulianelli; Michael Hanna; Alexander Koller; André F. T. Martins; Philipp Mondorf; Vera Neplenbroek; Sandro Pezzelle; Barbara Plank; David Schlangen; Alessandro Suglia; Aditya K Surikuchi; Ece Takmaz; Alberto Testoni · 2025 · ACL 2025

Human-reference validation. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2406.18403v3](https://arxiv.org/abs/2406.18403v3) · [Reviewed full text](https://arxiv.org/html/2406.18403v3) · [Publication status](https://aclanthology.org/2025.acl-short.20/) · [DOI](https://doi.org/10.18653/v1/2025.acl-short.20)

**Design and measurement.** §§2–3 compare 11 model judges across 20 human-annotated NLP datasets. Categorical and graded labels use different agreement statistics. To keep comparability in the reported analysis, invalid outputs are replaced with a random allowed judgment and validity rates are reported separately.

**Findings and limits.** §4 and Table 1 show model rankings and agreement differ by dataset. The authors note shared human and model biases can inflate apparent validity. Replacing invalid outputs changes how the results should be compared with workflows that preserve abstention.

**Implications for this lab.** For S03, freeze a held-out human reference split and report invalid, missing and abstaining judgments explicitly. A judge that agrees on response preference requires independent validation for action claims.

**Artifacts and rights.** The paper publishes the JUDGE-BENCH collection and prompt details. This is a different work from Tan et al.'s JudgeBench. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#bavaresco2025).
