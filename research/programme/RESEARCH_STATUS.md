# Research status

**Checked at foundation preparation:** 2026-12-14. This is the authoritative status table for the proposed programme. Historical synthetic metrics belong to the existing [coverage report](../../lab/evals/coverage.md); they are not study results.

| Item | Status | Evidence now | Next gate |
|---|---|---|---|
| v0.3 synthetic engineering baseline | Completed engineering verification | 36 specified fixtures, 36 deterministic passes, 24 overall synthetic passes and 12 partially verified cases in the pinned baseline; CI succeeded at commit `92e7e1d33fa6e69a77174d490f6515e3a25faf6b`. The foundation run directly verified 161 local tests on Python 3.13. | Preserve regression results; Python 3.10 remains CI-supported historical evidence, not a local rerun. |
| Research contracts and offline metadata | Implemented | Typed contracts, manifest v1.0, preflight, hashes, trial partitioning and presentation schema | Verify each selected study's fit; no empirical claim follows. |
| S01 receipt-grounded reporting | Draft protocol | [Design](../studies/receipt-grounded-reporting/DRAFT_PROTOCOL.md); no model runs or independent labels | Owner/advisor question, novelty, rights and protocol review. |
| S02 evaluator validity | Draft protocol | [Design](../studies/evaluator-validity/DRAFT_PROTOCOL.md); nine rubrics and an unreviewed 23-task kit exist | Independent labels, split and judge acceptance criteria. |
| Real-model evaluation | Candidate | No actual model trial in the pinned baseline | Separate scope, resource and protocol approval. |
| Human reference annotation | Reference preparation | Reviewer materials exist; no actual review collection in the pinned baseline | Qualified independent reviewers and institutional requirements. |
| Empirical judge calibration | Candidate | Offline interface and mock checks only | Adjudicated references and separate calibration/evaluation splits. |
| UCloud pilot | Candidate | Planning guide only | Approved protocol, model/runtime rights and resource allocation. |

Study status vocabulary: **candidate, literature review, draft protocol, reference preparation, protocol approved, implementation ready, pilot approved, pilot complete, confirmatory collection, analysis, completed, deferred, abandoned.** No proposed study has reached protocol approval. A document or passing test does not advance a scientific gate by itself.
