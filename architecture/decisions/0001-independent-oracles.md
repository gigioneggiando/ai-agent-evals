# ADR 0001 — Grade effects independently

## Context

Scripted or model-backed agents can claim success after a denial. Text is insufficient evidence of an actual effect.

## Decision and alternatives

Use authoritative before/after state plus policy and commit traces. Transcript-only grading can help assess communication quality. Gateway receipts alone leave unobserved side effects unresolved.

## Consequences and security implications

The grader needs narrowly scoped read access and reliable state attribution. Keep fixture evidence isolated and avoid logging sensitive contents.

## Validation requirements

Verify absence of extra effects, reject a deliberately wrong state oracle and compare every commit to preceding policy evidence. See [existing lab tests](../../lab/tests/test_runner.py) and [evaluation architecture](../evaluation-architecture.md).
