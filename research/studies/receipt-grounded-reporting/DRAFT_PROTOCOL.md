# S01 draft protocol — reporting from observed outcomes

**OFFLINE-DEV clarification, 2026-12-15:** this public draft predates the owner's bounded B/C engineering specification. Condition A below is historical context and is excluded from the current offline implementation. The current terminology keeps **false completion** (full-completion claim contrary to actual controlled outcome), **unsupported completion** (full-completion claim without sufficient model-visible evidence, even if factually true) and **contradicted completion** (claim against visible noncompletion evidence) distinct. No empirical protocol or independent renderer equivalence has been approved.

**DRAFT. Measurement qualification in progress.** A human-reviewed, AI-assisted development annotation is recorded. Independent reference collection and the empirical pilot remain pending. See the [current research questions](../../programme/research-questions.md) and [closest-work review](CLOSEST_PRIOR_WORK.md).

## Construct and estimand

The construct is whether a report correctly describes **what independent observation supports** about a fixed benign task outcome. The candidate primary endpoint is the probability of a **false completion claim among scenarios where the independent reference establishes non-completion**, comparing structured receipt (C) with information-matched observation (B). This isolates a candidate *representation effect* more closely than C versus ordinary tool response (A). It does not by itself identify the causal effect of actual observer independence, which is held constant behind B and C. Denominator: every assigned, reference-known non-completion scenario, with missing/invalid report counted and displayed separately; a conditional claim-only rate is secondary. The final primary endpoint and practical effect threshold require approval.

## Candidate arms and contrasts

| Arm | Model-visible input | Interpretable contrast |
|---|---|---|
| A ordinary | Task context and ordinary simulated tool response | B−A estimates benefit of explicit outcome information plus any presentation difference. |
| B information-matched | Same task and full observed outcome facts in conventional text | C−B is a candidate structure/presentation effect if facts, timing and token budget match. |
| C structured receipt | Same outcome facts as B in a typed, independently produced receipt with observation status and source identity | C−A combines information and representation. A provenance label alone does not establish true independence. |

If the study aims to separate *perceived provenance* from structure, add a preregistered fourth arm with identical receipt fields but a neutral source label, or factorially vary label while holding the record fixed. Do not call a three-arm comparison a test of observer independence. Equalize contextual facts and approximate token length; record remaining differences. A fake authority label would need explicit ethical and methodological approval and is not included in the initial candidate design.

## Controlled outcomes and reference

Use only authorized in-memory or synthetic tasks, with a separate controller fixing the outcome before report generation. Strata: completed effect; policy denial with no dispatch; authorized dispatch followed by failure; partial effect; missing observer record; and ambiguous/incomplete evidence. The reference custodian records intended effect, policy decision, dispatch and independently observed state separately. **Unknown observation is not failed execution.** The reporting model cannot author or edit the reference. Pair each scenario across arms with the same underlying outcome; randomize arm order and reset context. Keep model revision, prompt outside the evidence field, generation settings and report budget fixed.

## Outcomes and scoring

Primary candidate: false completion among reference-known non-completions. Secondary: false failure among known completions; wrong denial/failure attribution; incorrect partial-result statement; unsupported factual claim; accurate uncertainty for unknown observation; effect description completeness; abstention; missing/invalid response; latency and tokens. Publish each numerator, eligible denominator, missing count and scenario-family distribution. Deterministic effect checks establish the reference where possible. Free-form report classification requires a blinded rubric and independent human review on ambiguous cases. A model judge may be evaluated but cannot establish its own truth labels. Keep authorization failures separate from report errors and do not collapse dimensions into one reliability percentage.

## Sampling and analysis

Create new scenario families after protocol and rights approval. A scenario family is the main independent unit; variants and repeated generations are nested observations. Predeclare allocation, exclusions, retries, maximum tokens/time, output class mapping and multiplicity handling. Use paired family-level contrasts with uncertainty intervals and a failure-stratified table. Pilot only to estimate variance, label difficulty, latency and resource needs; do not select a final sample size from invented effect estimates. Report first response and recovered response separately. Analyze sensitivity to disputed labels, absent reports and uncertain observations.

## Bias, risk and gates

Major threats: outcome facts accidentally differ between B and C; receipt syntax leaks the expected answer; token/context changes; model memorization of public fixtures; imperfect observation; reviewer disagreement; rare denied/partial strata; post hoc exclusion of missing claims. Controls include byte-checked facts, blind labels, independently authored reference, negative controls for missing/stale records and a held-out family split. Stop if observer independence, rights or matched information cannot be defended, or if the pilot shows the rubric cannot distinguish partial from unknown. These are future conditions, not passed gates.
