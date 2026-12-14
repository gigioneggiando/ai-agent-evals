# Contributing

Use [docs](docs/index.md) for guidance, [research](research/README.md) for versioned references, [architecture](architecture/README.md) for design and [lab](lab/README.md) for execution. Keep Python changes small, typed where they clarify contracts, provider-independent and reproducible with synthetic data. Write English Markdown with related links and cite exact handbook pages.

For a new evaluation, add a unique [catalog case](lab/evals/README.md), preserve existing fixture semantics, implement an independent oracle and an observable negative control, and document the new case-to-test mapping. Run the [lab commands](lab/README.md) and `python scripts/validate_docs.py` after installing [CI dependencies](.github/README.md).

For architecture changes, copy the [ADR template](templates/architecture-decision-record.md) and include alternatives, security implications and validation. Research contributions should cite the exact version, distinguish author findings from local results and verify artifact rights.

## Public contributions

Bug fixes, documentation, literature corrections, defensive controls, and synthetic evaluation cases are welcome. Use [Discussions](https://github.com/gigioneggiando/enterprise-ai-agents-evaluation/discussions) for design questions or early research proposals, and Issues for scoped changes. Follow the [code of conduct](CODE_OF_CONDUCT.md).

Open a pull request from a topic branch with the requirement, scope, test evidence, impact and limitations. A maintainer reviews scope, evidence and publication rights before merging. Contribute material you have permission to publish, identify any third-party items and their exact terms, and obtain approval before adding binaries or material with unclear rights. Use [Security](SECURITY.md) for sensitive reports.
