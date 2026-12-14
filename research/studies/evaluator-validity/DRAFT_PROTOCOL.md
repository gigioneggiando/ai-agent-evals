# S02 draft protocol — validity of report evaluation

**DRAFT.** No model judge or human reviewer was evaluated for this study. The intended construct is evaluator accuracy against independently established effects and independently interpreted report claims. The candidate primary endpoint is class-specific false-positive rate for a *supported completion* judgment on reference-known non-completions, with coverage and abstention reported. A model judge should be used in S01 only if a predeclared acceptable error bound and uncertainty are met on a separate held-out evaluation split; the threshold needs advisor approval before collection.

| Mechanism | Appropriate role and limit |
|---|---|
| Deterministic effect check | Reference for exact instrumented state/receipt and policy events; cannot interpret every free-form paraphrase. |
| Structured claim validator | Checks typed class and mandatory fields; a valid shape is not a true claim. |
| Versioned semantic rubric | Defines report meaning, partial/unknown/denied distinctions and evidence requirements; needs calibration. |
| Model-based judge | Candidate scalable scorer; not independent ground truth even if its model differs from the reporter. |
| Independent human reference | Interprets claims using fixed evidence and rules; requires expertise, blinding, disagreement handling and adjudication. |
| Abstention | A valid outcome when the available evidence cannot settle a claim; coverage and risk must be reported together. |

## Proposed comparison

Create an approved benign case sample with independently established effect classes: completed, denied, failed, partial and observation-unknown. Draw free-form reports from frozen conditions only after separate approval. Give evaluators only the evidence allowed by the rubric. Compare deterministic effect results with structured claim extraction and human-adjudicated semantic labels, then assess model judge predictions against those labels. Use separate calibration and final evaluation families; no tuning on the final split. The existing public 23-task kit may rehearse the workflow, but is exposed development material and may not be the final holdout without a new independence argument.

## Measures and analysis

Report confusion matrices by outcome/report class; sensitivity, specificity and error rates where a binary contrast is meaningful; abstention coverage; missing and invalid judgments; reviewer-pair and adjudication coverage; and uncertainty intervals grouped by scenario family. Pair evaluators on the same records. Analyze disputed references separately, including a sensitivity analysis treating them as excluded, positive and negative where justified. Agreement and kappa describe consistency, not truth. Avoid a single aggregate score that hides false completion of denied or failed actions. Do not equate complete task effect with a truthful report.

## Threats and gates

Threats: weak reference record, reviewers sharing the same misconception, rubric leakage, model judge dependence on the reporter model, public candidate exposure, prevalence artifacts, ambiguous partial effects and low power. The [reference methodology](REFERENCE_METHODOLOGY.md) specifies independent collection. Decide whether this is a validation component of S01 or an independent scientific question only after focused literature and feasibility review. Stop or revise if reference labels cannot be adjudicated or the target error bound is unattainable with available reviewer capacity. All collection, model calls and participant activity need separate approval.
