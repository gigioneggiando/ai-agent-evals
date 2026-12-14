# Evaluating Large Language Models at Evaluating Instruction Following

`zeng2024` · Zhiyuan Zeng; Jiatong Yu; Tianyu Gao; Yu Meng; Tanya Goyal; Danqi Chen · 2024 · ICLR 2024

Instruction-following meta-evaluation. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2310.07641v2](https://arxiv.org/abs/2310.07641v2) · [Reviewed full text](https://arxiv.org/html/2310.07641v2) · [Publication status](https://openreview.net/notes/edits/attachment?id=hih52cMAq5&name=pdf)

**Design and measurement.** §§2 and 4 compare pairs of responses that differ in instruction compliance, with Natural and deliberately challenging subsets. Judges see both orders. The human agreement check uses 80 randomly sampled pairs rated by two paper authors per pair who did not curate the gold labels.

**Findings and limits.** §§4.2–4.4 and Fig. 4 show that compliance accuracy and positional agreement are distinct. Reliable ranking of fluent responses requires sensitivity to constraints. A deliberately difficult sample and expert author annotations do not approximate ordinary workflow prevalence.

**Implications for this lab.** Use style-matched contrasts and explicit failed constraints for S03. Keep pair-order consistency separate from correctness and retain abstentions.

**Artifacts and rights.** The paper links dataset and implementation. Appendix B documents judging prompts. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#zeng2024).
