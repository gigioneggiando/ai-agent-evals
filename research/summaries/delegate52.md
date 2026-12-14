# LLMs Corrupt Your Documents When You Delegate

`laban2026` · Philippe Laban; Tobias Schnabel; Jennifer Neville · 2026 · Preprint

Long-horizon document integrity. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2604.15597v1](https://arxiv.org/abs/2604.15597v1) · [Reviewed full text](https://arxiv.org/html/2604.15597v1) · [Publication status](https://arxiv.org/abs/2604.15597v1)

**Design and measurement.** §§2–3 construct paired editing and reversal tasks on 52 professional document settings. The main relay uses ten round trips, with intermediate and reconstructed artifacts. Reconstruction quality measures preservation over repeated edits and may include LLM-based rubric components depending on task.

**Findings and limits.** §4 and Fig. 6 show reconstruction can deteriorate over repeated transformations in the tested configurations. Reversal quality may conflate forward correctness and reverse recoverability. Exact formatting and substantive content loss can have different consequences.

**Implications for this lab.** Use independent intermediate snapshots as well as end-state checks; distinguish unintended mutations from edits actually requested. Relevant to E01 and R01–R06.

**Artifacts and rights.** The authors link DELEGATE-52 materials from the paper; dataset and code terms require separate review before reuse. Paper rights. [arXiv non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#laban2026).
