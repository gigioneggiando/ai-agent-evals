# AI Agents That Matter

`kapoor2025` · Sayash Kapoor; Benedikt Stroebl; Zachary S. Siegel; Nitya Nadgir; Arvind Narayanan · 2025 · Transactions on Machine Learning Research

Benchmark methodology. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2407.01502v1](https://arxiv.org/abs/2407.01502v1) · [Reviewed full text](https://arxiv.org/html/2407.01502v1) · [Publication status](https://openreview.net/attachment?id=Zy4uFzMviZ&name=pdf)

**Design and measurement.** §§2–3 compare accuracy–cost trade-offs on HumanEval and HotPotQA. The HotPotQA case uses 100 training and 200 evaluation items with five runs per test configuration, a retrieval-of-gold-documents success criterion and fixed per-run accounting.

**Findings and limits.** Fig. 2 finds that jointly optimizing accuracy and variable cost can preserve retrieval performance at lower cost in the tested DSPy configurations. §§4–6 show benchmark shortcuts and reproducibility pitfalls. Retrieval accuracy, downstream task utility and accounting for human labor are separate outcomes.

**Implications for this lab.** Freeze budgets and report cost and success together. Group the holdout by workflow family and keep the frozen test labels away from harness development. Record a priced inference comparison only after authorization.

**Artifacts and rights.** Configuration details are reported in Appendices A, B and E. Price and endpoint stability across years are not assured. Paper rights. [arXiv non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#kapoor2025).
