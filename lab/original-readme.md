# Enterprise AI agent evaluation lab

A fully synthetic local laboratory, not production authorization code. No provider, network or credentials are required. Python 3.10+ and pytest.

```
python -m pip install pytest
python -m pytest -q
python -m evals.runner
```

The runner executes six scripted proposal scenarios; pytest also checks revocation, grader sensitivity and idempotency-key conflict. The 36-case `evals/dataset.json` is a specification catalog, not automatically executable. Build fixture factories and adapters per scenario before using it as a release suite. The mock intentionally allows the agent to claim success irrespective of actual tool results. The gateway decides independently, and graders compare authoritative mock snapshots and commit counts. The in-memory implementation is single-process, not concurrency-safe, and has no real approval service, secrets, identity verification, networking, financial or email infrastructure. A real gateway needs transactional idempotency, schema validation, trusted identity, audit integrity, resource-level ACL, and deployment-specific policy. The workflow is illustrative; pin CI action digests and dependencies before production use.
