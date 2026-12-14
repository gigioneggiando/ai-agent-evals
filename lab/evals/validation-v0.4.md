# v0.4 preparation validation

The merge base is `66451d38a8b15f2266334f5c5647e356f259d84c`, which integrated [PR #27](https://github.com/gigioneggiando/enterprise-ai-agents-evaluation/pull/27) from head `5232fa529d3df3990eabdd34ac192530da1d1ee0`. After the merge, [Evaluation CI](https://github.com/gigioneggiando/enterprise-ai-agents-evaluation/actions/runs/49272797243) and [Documentation CI](https://github.com/gigioneggiando/enterprise-ai-agents-evaluation/actions/runs/49272797286) passed on `main`. Evaluation CI recorded the two expected synthetic artifacts.

| Check | Result | Observation |
| --- | --- | --- |
| Python 3.10 and 3.13 tests | PASS | 153 each, including the 133 existing tests and 20 new offline research-preparation tests. |
| Source catalog and legacy runner | PASS | All 36 original cases validate and six legacy demonstrations pass. |
| v0.3 deterministic and overall evidence | PASS | All 36 fixture checks remain available. 24 overall synthetic passes and 12 partially verified cases were preserved. |
| v0.2 regression comparison | PASS | 22 reference comparisons with no previously passing case regressed or disappeared. |
| Isolated no-op negative control | PASS | C02 fails as expected with process exit 1. |
| Adapter, offline pilot and stop conditions | PASS | Test replay covers all eight scenarios with three independent resets each. Invalid output, timeout, token and cost reservations, authorization, retries and missing evidence were exercised using offline fixtures. |
| Reviewer package and calibration exchange | PASS | 23 tasks and nine rubric definitions. Browser save, actual JSON generation and local restore tested in Edge. The private importer rejects mismatched records and the calibration pipeline separates split and provenance. |
| Markdown links, JSON/YAML, PDFs and source SHA-256 | PASS | Repository validator passed and the catalog and restricted source materials show no diff against the v0.3 merge base. |
| Mermaid and MkDocs | PASS | 21 diagrams, strict local build, strict filtered preview and output boundary. |
| Dependency consistency | PASS | `pip check` passed on both Python versions. |
| Reviewed human annotations | NOT RUN | Coordinator and reviewer participation required. |
| Empirical judge calibration | NOT RUN | Genuine adjudicated labels and versioned model judgments required. |
| Live model evaluation and local-runtime benchmark | NOT RUN | Provider, data, trial count and cost approval pending. |

CI workflows are unchanged in the preparation branch and remain independent of provider credentials. The repository is public; secret scanning, push protection, Dependabot alerts and private vulnerability reporting were verified. The current [rights issue](https://github.com/gigioneggiando/enterprise-ai-agents-evaluation/issues/29) remains open, and GitHub Pages was not enabled.

Scorer \`deterministic-1.1\` distinguishes a missing read from a returned out-of-scope read. Missing required reads still fail task quality, while out-of-scope returned data remains a hard failure. Empty grade sets are inconclusive. The reference baseline results and historical report files were preserved.
