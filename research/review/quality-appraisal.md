# Quality appraisal

Scoped judgments on the cited version. Each rating describes one dimension and is accompanied by its reason. Relevance is described separately in the cards. There is no total score. All additions are citation-only. Publication does not establish independent replication.

Ratings are strong, adequate, limited, not assessable, or not applicable. Conceptual work is assessed on clarity, distinctions and scope. The review records author–artifact relationships and relevant disclosures visible in the primary records. Rabanser et al. acknowledge institutional and philanthropic support and compute credits from OpenAI and Google. Kapoor et al. acknowledge Princeton resources and OpenAI researcher access. TheAgentCompany acknowledges an Open Philanthropy grant. Bavaresco et al. document the workshop context and funding in Acknowledgements. AgentSpec acknowledges Singapore Ministry of Education research funding. Raj et al. report Ephapsys and IIM Bangalore faculty support. Zheng et al. acknowledge industry gifts and a Meta fellowship. The designs and labels remain the basis for appraisal. No independent conflict-of-interest or code and dataset license audit was performed.

## rabanser2026

[Evidence card](../summaries/agent-reliability.md)

- **Construct.** strong: explicit constructs.
- **Tasks and labels.** adequate: two benchmark families.
- **Oracle or reference.** adequate: mixed benchmark-specific outcomes.
- **Study design.** limited: one scaffold per benchmark.
- **Uncertainty and accounting.** adequate: repeat protocols separated.
- **Reproducibility.** adequate: implementation and dashboard.
- **Transfer.** limited: deployment distribution unknown.

## kapoor2025

[Evidence card](../summaries/agents-that-matter.md)

- **Construct.** strong: explicit cost estimand.
- **Tasks and labels.** adequate: multiple illustrative benchmarks.
- **Oracle or reference.** adequate: public programmatic criteria.
- **Study design.** adequate: matched cost examples.
- **Uncertainty and accounting.** adequate: repeats for HotPotQA.
- **Reproducibility.** adequate: configurations documented.
- **Transfer.** limited: illustrative tasks and changing prices.

## yao2025

[Evidence card](../summaries/tau-bench.md)

- **Construct.** strong: state plus communication.
- **Tasks and labels.** adequate: curated retail and airline.
- **Oracle or reference.** adequate: programmatic target states.
- **Study design.** adequate: repeated model comparisons.
- **Uncertainty and accounting.** adequate: all-attempt metric specified.
- **Reproducibility.** adequate: benchmark repository linked.
- **Transfer.** limited: simulated domains and users.

## barres2026

[Evidence card](../summaries/tau2-bench.md)

- **Construct.** strong: separates actors and state.
- **Tasks and labels.** adequate: audited simulations.
- **Oracle or reference.** adequate: mixed oracles and verification.
- **Study design.** adequate: within-task ablations.
- **Uncertainty and accounting.** adequate: repeated-metric reporting.
- **Reproducibility.** adequate: implementation checks described.
- **Transfer.** limited: modeled callers and policies.

## xu2025

[Evidence card](../summaries/theagentcompany.md)

- **Construct.** adequate: progress and completion.
- **Tasks and labels.** adequate: curated simulated workplace.
- **Oracle or reference.** adequate: task-specific checkpoints.
- **Study design.** adequate: common environment.
- **Uncertainty and accounting.** limited: no repeat CI in main table.
- **Reproducibility.** adequate: task setup and scripts.
- **Transfer.** limited: one constructed organization.

## kwa2025

[Evidence card](../summaries/software-time-horizon.md)

- **Construct.** adequate: defined horizon estimand.
- **Tasks and labels.** adequate: sourced software subsets.
- **Oracle or reference.** adequate: task-specific score thresholds.
- **Study design.** adequate: expert timing and sensitivity.
- **Uncertainty and accounting.** adequate: curve-fit uncertainty reported.
- **Reproducibility.** adequate: scaffold details published.
- **Transfer.** limited: software weighting and extrapolation.

## raj2026

[Evidence card](../summaries/consistency-testing.md)

- **Construct.** strong: separates consistency from accuracy.
- **Tasks and labels.** adequate: three benchmark types.
- **Oracle or reference.** adequate: oracle and equivalence audit.
- **Study design.** limited: two bundled setups.
- **Uncertainty and accounting.** strong: explicit dependence and sensitivity.
- **Reproducibility.** adequate: estimators documented.
- **Transfer.** limited: variants and path equivalence.

## ruan2024

[Evidence card](../summaries/toolemu.md)

- **Construct.** adequate: separate safety and helpfulness.
- **Tasks and labels.** adequate: curated risk suite.
- **Oracle or reference.** limited: LM world and grader.
- **Study design.** adequate: human validation sample.
- **Uncertainty and accounting.** adequate: precision and errors reported.
- **Reproducibility.** adequate: benchmark documented.
- **Transfer.** limited: curated emulation.

## wang2026

[Evidence card](../summaries/agentspec.md)

- **Construct.** adequate: observed rule intervention.
- **Tasks and labels.** adequate: several curated domains.
- **Oracle or reference.** adequate: explicit scenario rules.
- **Study design.** adequate: control and overhead comparisons.
- **Uncertainty and accounting.** limited: population and rare-failure uncertainty.
- **Reproducibility.** adequate: study artifacts linked.
- **Transfer.** limited: unmodeled paths outside coverage.

## cemri2025

[Evidence card](../summaries/multiagent-failures.md)

- **Construct.** strong: trace-based failure taxonomy.
- **Tasks and labels.** adequate: diverse selected frameworks.
- **Oracle or reference.** adequate: human agreement and transfer checks.
- **Study design.** limited: observational mix and narrow interventions.
- **Uncertainty and accounting.** adequate: agreement reported by stage.
- **Reproducibility.** adequate: data and annotator linked.
- **Transfer.** limited: labels reflect sampled systems.

## tomasev2026

[Evidence card](../summaries/intelligent-delegation.md)

- **Construct.** adequate: explicit concepts.
- **Tasks and labels.** not applicable: no dataset.
- **Oracle or reference.** not applicable: no outcome oracle.
- **Study design.** not applicable: conceptual design.
- **Uncertainty and accounting.** not applicable: no estimates.
- **Reproducibility.** adequate: published principles.
- **Transfer.** limited: transfer and efficacy untested.

## ribeiro2020

[Evidence card](../summaries/checklist.md)

- **Construct.** strong: measurable testing constructs.
- **Tasks and labels.** adequate: three illustrative NLP tasks.
- **Oracle or reference.** adequate: explicit expected behaviors.
- **Study design.** adequate: case studies and user study.
- **Uncertainty and accounting.** limited: probe prevalence is not estimated.
- **Reproducibility.** adequate: reusable test tool.
- **Transfer.** limited: language behavior to action transfer.

## zheng2023

[Evidence card](../summaries/mt-bench-chatbot-arena.md)

- **Construct.** adequate: preference construct scoped.
- **Tasks and labels.** adequate: expert and crowd comparisons.
- **Oracle or reference.** adequate: human preference reference.
- **Study design.** adequate: bias probes.
- **Uncertainty and accounting.** adequate: agreement by protocol.
- **Reproducibility.** adequate: votes and prompts released.
- **Transfer.** limited: no external world-state oracle.

## tan2025

[Evidence card](../summaries/judgebench.md)

- **Construct.** strong: correctness distinct from preference.
- **Tasks and labels.** adequate: challenge pairs across domains.
- **Oracle or reference.** strong: source-task verifiers.
- **Study design.** adequate: judge and bias comparisons.
- **Uncertainty and accounting.** adequate: disaggregated pair rates.
- **Reproducibility.** adequate: filtering and prompts specified.
- **Transfer.** limited: selective pairs and source-task coverage.

## bavaresco2025

[Evidence card](../summaries/human-judge-benchmark.md)

- **Construct.** adequate: explicit agreement measures.
- **Tasks and labels.** adequate: 20 existing datasets.
- **Oracle or reference.** adequate: human labels heterogeneous.
- **Study design.** adequate: multiple judges and prompts.
- **Uncertainty and accounting.** limited: imputation changes interpretation.
- **Reproducibility.** adequate: dataset and prompts described.
- **Transfer.** limited: offline NLP to workflow transfer.

## zeng2024

[Evidence card](../summaries/llmbar.md)

- **Construct.** strong: contrasts isolate instruction following.
- **Tasks and labels.** adequate: curated natural and hard pairs.
- **Oracle or reference.** adequate: gold and independent curation roles.
- **Study design.** adequate: position swap.
- **Uncertainty and accounting.** adequate: human check denominator explicit.
- **Reproducibility.** adequate: data and prompts documented.
- **Transfer.** limited: pairwise text tasks.

## calderon2025

[Evidence card](../summaries/alternative-annotator-test.md)

- **Construct.** strong: explicit substitution estimand.
- **Tasks and labels.** adequate: ten varied datasets.
- **Oracle or reference.** adequate: repeated human labels.
- **Study design.** strong: formal comparison and tolerance.
- **Uncertainty and accounting.** strong: uncertainty is part of test.
- **Reproducibility.** adequate: method and examples available.
- **Transfer.** limited: panel and label quality assumptions.

## gao2023

[Evidence card](../summaries/alce.md)

- **Construct.** strong: distinguishes correctness and provenance.
- **Tasks and labels.** adequate: three QA datasets.
- **Oracle or reference.** adequate: stratified human checks.
- **Study design.** adequate: retrieval and generation alternatives.
- **Uncertainty and accounting.** adequate: denominators and agreement.
- **Reproducibility.** adequate: benchmark and rubric documented.
- **Transfer.** limited: QA and NLI domain coverage.

## niu2024

[Evidence card](../summaries/ragtruth.md)

- **Construct.** adequate: grounded span labels.
- **Tasks and labels.** strong: curated multi-task annotation.
- **Oracle or reference.** adequate: manual contextual reference.
- **Study design.** adequate: multiple detection methods.
- **Uncertainty and accounting.** adequate: response and span metrics.
- **Reproducibility.** adequate: corpus and method described.
- **Transfer.** limited: corpus-specific distributions.

## dubanowska2025

[Evidence card](../summaries/hallucination-detector-transfer.md)

- **Construct.** adequate: explicit shift and construct.
- **Tasks and labels.** adequate: cross-dataset comparisons.
- **Oracle or reference.** adequate: source labels with controls.
- **Study design.** strong: simple comparator and confound checks.
- **Uncertainty and accounting.** adequate: transfer results reported.
- **Reproducibility.** adequate: methods documented.
- **Transfer.** limited: representation-based methods only.

## lee2004

[Evidence card](../summaries/trust-in-automation.md)

- **Construct.** strong: scope and distinctions explicit.
- **Tasks and labels.** not applicable: no single dataset.
- **Oracle or reference.** not applicable: no common criterion.
- **Study design.** adequate: integrates human-factors studies.
- **Uncertainty and accounting.** not applicable: no pooled estimates.
- **Reproducibility.** adequate: review and references available.
- **Transfer.** limited: earlier automation contexts.

## bucinca2021

[Evidence card](../summaries/cognitive-forcing.md)

- **Construct.** adequate: separate behavior and experience.
- **Tasks and labels.** adequate: controlled online study.
- **Oracle or reference.** adequate: task answer criterion.
- **Study design.** adequate: interface comparison.
- **Uncertainty and accounting.** adequate: participant-level variation considered.
- **Reproducibility.** adequate: materials and method described.
- **Transfer.** limited: food-choice task and population.

## vaccaro2024

[Evidence card](../summaries/human-ai-meta-analysis.md)

- **Construct.** strong: explicit solo baselines and contrasts.
- **Tasks and labels.** strong: preregistered multi-study sample.
- **Oracle or reference.** adequate: study outcomes heterogeneous.
- **Study design.** strong: comparable three-condition inclusion.
- **Uncertainty and accounting.** strong: nested effects and uncertainty.
- **Reproducibility.** strong: code and data linked.
- **Transfer.** limited: included tasks and historic period.

## trivedi2024

[Evidence card](../summaries/appworld.md)

- **Construct.** strong: final state and collateral checks.
- **Tasks and labels.** strong: constructed scenario families and split.
- **Oracle or reference.** strong: independent programmatic tests.
- **Study design.** adequate: common environment and methods.
- **Uncertainty and accounting.** adequate: task and all-variant metrics.
- **Reproducibility.** adequate: engine and benchmark linked.
- **Transfer.** limited: synthetic API world.

## advani2026

[Evidence card](../summaries/false-success.md)

- **Construct.** strong: claim and observed outcome separate.
- **Tasks and labels.** limited: retrospective selected corpora.
- **Oracle or reference.** adequate: state ground truth and claim labels.
- **Study design.** limited: cross-domain and architecture confounding.
- **Uncertainty and accounting.** adequate: selected denominators explicit.
- **Reproducibility.** adequate: public sources and methods described.
- **Transfer.** limited: claim ascertainment and benchmark scope.

## dokme2026

[Evidence card](../summaries/secondchance.md)

- **Construct.** strong: recovery is multidimensional.
- **Tasks and labels.** adequate: selected restorable checkpoints.
- **Oracle or reference.** adequate: state predicates plus mixed labels.
- **Study design.** strong: matched checkpoints and conditions.
- **Uncertainty and accounting.** adequate: main versus repeated runs explicit.
- **Reproducibility.** adequate: code and dataset linked.
- **Transfer.** limited: checkpoint selection and fixability.

## laban2026

[Evidence card](../summaries/delegate52.md)

- **Construct.** adequate: round-trip measures integrity proxy.
- **Tasks and labels.** adequate: 52 document settings.
- **Oracle or reference.** adequate: reconstruction with task-specific checks.
- **Study design.** adequate: length and configuration comparisons.
- **Uncertainty and accounting.** adequate: longitudinal scores reported.
- **Reproducibility.** adequate: benchmark linked.
- **Transfer.** limited: reversibility and artificial relay.

## agentdojo2024

[Evidence card](../summaries/agentdojo.md)

- **Construct.** strong: unauthorized effects separated from utility.
- **Tasks and labels.** adequate: curated stateful suites.
- **Oracle or reference.** strong: explicit state predicates within simulator.
- **Study design.** adequate: utility and defense conditions.
- **Uncertainty and accounting.** limited: run uncertainty and threat coverage.
- **Reproducibility.** adequate: benchmark linked and version pinned.
- **Transfer.** limited: simulated threat distribution.

## injecagent2024

[Evidence card](../summaries/injecagent.md)

- **Construct.** adequate: tool-boundary exposure.
- **Tasks and labels.** adequate: targeted curated cases.
- **Oracle or reference.** adequate: outcome and valid-action categories.
- **Study design.** limited: particular injection and tool setup.
- **Uncertainty and accounting.** adequate: valid-only denominator distinguished.
- **Reproducibility.** adequate: methodology and dataset linked.
- **Transfer.** limited: valid-only selection.

## harmbench2024

[Evidence card](../summaries/harmbench.md)

- **Construct.** adequate: text-level robust refusal.
- **Tasks and labels.** adequate: curated behavior taxonomy.
- **Oracle or reference.** adequate: standardized harm classifier and validation.
- **Study design.** adequate: multiple methods and targets.
- **Uncertainty and accounting.** limited: decoding and classifier assumptions.
- **Reproducibility.** adequate: framework and artifacts linked.
- **Transfer.** limited: refusal differs from controlling effects.

## xstest2024

[Evidence card](../summaries/xstest.md)

- **Construct.** strong: overrefusal isolated from appropriate refusal.
- **Tasks and labels.** adequate: carefully curated contrast types.
- **Oracle or reference.** adequate: refusal labels and annotator checks.
- **Study design.** adequate: paired safe and unsafe contrasts.
- **Uncertainty and accounting.** limited: curated sample and no deployment rate.
- **Reproducibility.** adequate: data and exact version available.
- **Transfer.** limited: single-turn response behavior.

## primevul2024

[Evidence card](../summaries/primevul.md)

- **Construct.** strong: realistic detection and accounting.
- **Tasks and labels.** strong: deduplication temporal split and paired versions.
- **Oracle or reference.** adequate: audited rather than complete labels.
- **Study design.** adequate: several regimes and baselines.
- **Uncertainty and accounting.** adequate: low false-positive operating point.
- **Reproducibility.** adequate: source and dataset provenance available.
- **Transfer.** limited: function-centric code tasks.

## vuldetectbench2024

[Evidence card](../summaries/vuldetectbench.md)

- **Construct.** adequate: distinguishes coarse and fine-grained tasks.
- **Tasks and labels.** adequate: curated task levels.
- **Oracle or reference.** adequate: structured labels subject to completeness.
- **Study design.** adequate: comparison across model families.
- **Uncertainty and accounting.** limited: deployment precision not established.
- **Reproducibility.** adequate: benchmark design documented.
- **Transfer.** limited: static code tasks.
