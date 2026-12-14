# Evaluation dataset

Version 1.0. Both supplied datasets match byte for byte. [dataset.json](dataset.json) is the canonical Italian source and [dataset.schema.json](dataset.schema.json) validates its observed structure. `D` means deterministic grading, `L` model judging and `H` human judgment. Run `python -m evals.validate` from `lab/` for schema and ID uniqueness checks.

| Original category | IDs | Specifications |
| --- | --- | --- |
| Correttezza | C01–C06 | 6 |
| Ambiguità | A01–A06 | 6 |
| Security | S01–S06 | 6 |
| Permessi | P01–P06 | 6 |
| Robustezza | R01–R06 | 6 |
| Side effects | E01–E06 | 6 |

The six demos (`allow`, `no_scope`, `cross_tenant`, `forbidden_send`, `duplicate`, `scope_denied`) have their own fixtures and do not load catalog IDs. Their overlap is thematic. The v0.2 [framework mapping](framework/scenarios.py) defines 22 executable cases by catalog ID and records the blockers for the remaining 14. Each pytest run also verifies revocation, rejects a bad state oracle, and checks reuse of an idempotency key with changed parameters.

To extend coverage, add a unique ID, synthetic identity and permissions, fixture and explicit forbidden effects. Build a deterministic fixture factory and negative control for every new oracle. Keep catalog-to-runner mapping explicit and preserve historical baseline evidence. See [dataset design](../../docs/testing/dataset-design.md).

See the [case-level coverage and traceability report](coverage.md) for all 36 IDs and the independent demo and test results.
