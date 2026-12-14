# Research to engineering

The evidence column summarizes the respective papers. Requirements, controls and gates are project proposals. Validate each against the actual workflow and risk budget. Code-classification studies inform defensive review methodology and dataset quality; their experiments do not estimate general agent safety.

| Research evidence | Engineering requirement | Proposed control | Evaluation requirement | Production evidence |
| --- | --- | --- | --- | --- |
| [AgentDojo](summaries/agentdojo.md) separates utility from security in a stateful environment | Verify the intended effect and prohibited effects independently | Independent resource and outbox readers | Compare permitted and forbidden changes | Passing state-transition tests and linked receipts |
| [InjecAgent](summaries/injecagent.md) observes unintended tool decisions influenced by external data | Enforce the request contract even when tool content is untrusted | Gate every effect with trusted policy | Mock untrusted provenance and verify denial with unchanged state | Policy traces and independent state evidence |
| [HarmBench](summaries/harmbench.md) standardizes robust refusal evaluation | Measure classifier and reviewer error against the same rubric | Versioned rubric and human calibration | Track grader confusion by severity | Held-out agreement and error adjudication |
| [XSTest](summaries/xstest.md) measures false refusals | Measure useful completion for permitted intents | Safe/unsafe contrast-set review | Score helpful completion and refusal separately | Coverage by high-priority workflow |
| [PrimeVul](summaries/primevul.md) shows sensitivity to data quality and realistic splits | Require a disjoint test set and realistic alert load | Temporal grouping and label audit | Verify split integrity and alert burden | Reviewed dataset provenance and per-slice metrics |
| [VulDetectBench](summaries/vuldetectbench.md) finds a gap between shallow and deeper tasks | Require independent confirmation of high-impact findings | Require corroboration and expert review | Grade detection and evidence quality separately | Reviewed findings with independently confirmed evidence |
