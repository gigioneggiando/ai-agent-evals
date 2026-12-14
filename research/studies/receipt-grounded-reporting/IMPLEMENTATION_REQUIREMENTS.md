# S01 implementation requirements

**Status: future specification, no implementation authorized by this document.** Reuse the current `AgentAdapter`, `ModelAdapter`, `HarnessAdapter`, `EvidenceProvider`, `Grader`, manifest validator and synthetic `ControlledGateway`. They already separate proposal, policy, observed effect, report and grade. A selected study may need a small report-only input constructor, independent outcome fixture generator and versioned claim rubric, all in benign synthetic scope. It must not require a second evaluation framework or an external action bridge.

Minimum acceptance after protocol approval:

1. Controller owns outcome and observation; reporter input has no reference labels or hidden grader fields.
2. A/B/C inputs preserve the same task and underlying outcome; B/C encode equivalent facts, with presentation differences logged.
3. Every trial stores model/runtime/prompt/rubric, task/reference revision, arm, order, seed, attempt ID, artifact hashes and missingness.
4. Invalid, stale or cross-study observations are rejected; an absent observation remains unknown rather than being coerced to failure or zero.
5. First attempt and retries remain separate; no result is silently overwritten.
6. Tests use synthetic inputs, including completed, denied, failed, partial and uncertain states, plus wrong/stale artifacts.
7. Baseline fixture results and existing CLI behavior remain unchanged.

The existing [manifest](../../../lab/evals/research/manifest.schema.json) and [record validator](../../../lab/evals/research/records.py) support much of the provenance and attempt identity already. A schema extension must have a concrete compatibility argument and migration plan. Do not implement real model connections, inference, data import or experiment orchestration before the applicable gates.
