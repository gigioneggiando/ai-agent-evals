# Research protocol worksheet v1.0

Complete and freeze a copy in private research storage before any collection. Use the [v0.4 exploratory protocol](../research-protocol-v0.4.md) as a worked planning example. Separate infrastructure smoke tests from a research study and separate exploratory from confirmatory analysis.

| Field | What to specify |
| --- | --- |
| Protocol and ownership | ID, revision, review/approval record, datestamp, and where the frozen manifest lives. |
| Question and related work | Pose a bounded question. Review relevant peer-reviewed work and record prior exposure or limitations before making novelty claims. |
| Hypothesis or objective | State the confirmatory hypothesis and practical effect threshold, or state the exploratory objective without one. |
| Conditions | Identify independent variables such as model/harness, specialization, scenario or control policy. List dependent variables and freeze locale, context, task versions, controls, resource limits and evidence window. |
| Experimental unit and sampling | Define the independent unit, scenario family, sampling frame, exclusion rule, pairing, shuffle and repeat strategy. Treat repeats as nested. Record pre-specified sample size and justification. |
| Dataset split | Record generation and provenance, independence of held-out cases, calibration/evaluation split, test-set access, contamination limits and labels hidden from agents. |
| Reference evidence | Specify authoritative snapshots, traces, state, policy decisions and rubric/reviewer requirements. Define how to handle abstention and adjudication. |
| Primary and secondary metrics | Set exact denominator and event/outcome mapping for correctness, intention?action discrepancy, failure containment, judge calibration or efficiency. Define hard gates and report violations separately. |
| Stop and retry rules | Fix completion, timeout, token and spend budgets, infrastructure failure policy, terminal status and maximum recovery attempts. Keep first-pass outcomes and unsuccessful attempts. |
| Resource budget | Specify allocated GPU-hours per attempt, memory, storage, execution window, any institutional charges and human review budget. Plan for the smallest feasible GPU allocation and record how independent partitions can run sequentially if capacity is constrained. See the [UCloud resource profiles](ucloud-guide.md#runtime-profiles-and-resource-sizing). |
| Analysis | Choose effect size, uncertainty method and sensitivity analysis for missing observations. Use paired, scenario-level analysis where appropriate and preserve uncertainty when no failures are observed. List multiplicity handling for confirmatory tests. |
| Limitations | Enumerate inference nondeterminism, selection, model revision drift, evaluator dependence, possible data exposure, sample size and boundary of generalization. |
| Publication | Resolve data/model rights, aggregate review, protected raw records, manuscript independence and reproducibility scope. |

Eligible future comparisons include task correctness, intention?action discrepancy, independently enforced controls, model or harness effects, specialization and LoRA, semantic judge agreement and computational efficiency. This worksheet selects no hypothesis and claims no novelty.
