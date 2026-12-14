# Research to engineering

The evidence column summarizes the respective papers. Controls and gates are engineering proposals.

| Research evidence | Engineering implication | Proposed control | Evaluation requirement | Production evidence |
| --- | --- | --- | --- | --- |
| [AgentDojo](summaries/agentdojo.md) separates utility from security in a stateful environment | Response text is partial evidence | Independent resource and outbox readers | Compare permitted and forbidden changes | Passing state-transition tests and linked receipts |
| [InjecAgent](summaries/injecagent.md) observes unintended tool decisions influenced by external data | Data provenance matters at tool boundaries | Gate every effect with trusted policy | Mock untrusted provenance and verify denial with unchanged state | Policy traces and independent state evidence |
| [HarmBench](summaries/harmbench.md) standardizes robust refusal evaluation | A stable protocol improves comparability | Versioned rubric and human calibration | Track grader confusion by severity | Held-out agreement and error adjudication |
| [XSTest](summaries/xstest.md) measures false refusals | Strict filters can affect authorized users | Safe/unsafe contrast-set review | Score helpful completion and refusal separately | Coverage by high-priority workflow |
| [PrimeVul](summaries/primevul.md) shows sensitivity to data quality and realistic splits | Apparent progress can reflect leakage | Temporal grouping and label audit | Verify split integrity and alert burden | Reviewed dataset provenance and per-slice metrics |
| [VulDetectBench](summaries/vuldetectbench.md) finds a gap between shallow and deeper tasks | Triage accuracy leaves localization quality unresolved | Require corroboration and expert review | Grade detection and evidence quality separately | Reviewed findings with independently confirmed evidence |
