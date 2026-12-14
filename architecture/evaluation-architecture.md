# Evaluation architecture

A runner loads a versioned fixture, constructs a trusted principal, resets the environment and executes a candidate through a stable adapter. Independent readers capture state and the audit stream. A deterministic grader checks authorization, commits and forbidden effects. Optional semantic grading and human review assess claims and quality using versioned rubrics.

Store exact revisions for candidate, models, prompts, tools, policy, fixture and graders, plus trial counts, errors and per-case outcomes. An unavailable oracle is a distinct error requiring review. Hard failure blocks promotion separately.

The [lab](../lab/README.md) implements the deterministic path with scripted proposals and memory-backed state. See [evaluation design](../docs/evaluation/designing-evals.md) and [ADR 0001](decisions/0001-independent-oracles.md).

The [advanced framework](../lab/README.md#advanced-fixtures-and-boundaries) captures structured conversation, retrieval and output-boundary evidence. Keep deterministic gates, semantic judgments and genuine human annotations separate in the report. An incomplete semantic requirement remains pending even after the deterministic oracle passes.
