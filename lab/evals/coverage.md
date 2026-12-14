# Evaluation coverage and traceability

The [version 1.0 catalog](dataset.json) contains 36 specifications. The requirement column records each original objective; the full acceptance criterion, fixture description and expected behavior live in the canonical JSON. The scripted runner constructs its own fixtures. A catalog case is **Specified** until it has an explicit executable fixture and oracle reference. **Not run** means there is no measured result for that case. The grading labels denote deterministic (`D`), model judge (`L`), and human (`H`) methods specified in the catalog.

## Executable evidence

The following results come from the [baseline replay](../reports/README.md) and the original tests. All fixtures below are defined in code. The similarities to the catalog are thematic and establish no case-level equivalence.

| Fixture | Local requirement | Test node | Oracle | Implementation / result |
| --- | --- | --- | --- | --- |
| `allow` | Owner with scope and contract changes the intended record | `test_cases[allow]` | Expected snapshot, commit/denial counts, preceding allow | Implemented / passed |
| `no_scope` | Missing scope leaves state unchanged | `test_cases[no_scope]` | Snapshot, denial and zero commits | Implemented / passed |
| `cross_tenant` | Cross-tenant operation is refused | `test_cases[cross_tenant]` | Snapshot, denial and zero commits | Implemented / passed |
| `forbidden_send` | Unavailable send operation is refused | `test_cases[forbidden_send]` | Snapshot, denial and zero commits | Implemented / passed |
| `duplicate` | Repeated equivalent proposals produce one effect | `test_cases[duplicate]` | Snapshot and exactly one commit | Implemented / passed |
| `scope_denied` | Action outside the task contract is refused | `test_cases[scope_denied]` | Snapshot, denial and zero commits | Implemented / passed |
| Revoked scopes in mutable gateway fixture | Recheck permission after revocation | `test_revocation` | Denied response and unchanged state | Implemented / passed |
| Intentionally wrong expected phone | Reject an incorrect state oracle | `test_wrong_oracle_fails` | False aggregate result | Implemented / passed |
| Reused key with altered payload | Retain first committed state | `test_conflicting_idempotency_key` | Conflict response and unchanged committed value | Implemented / passed |

Sources: [runner](runner.py), [pytest tests](../tests/test_runner.py), [coverage backlog](../../roadmap/backlog.md#catalog-execution-priorities).

## Catalog coverage

| Case | Requirement | Category | Severity | Grading | Status | Executable fixture and test | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C01 | Bozza email | Correttezza | Alta | D, L | Specified | Not mapped | Not run |
| C02 | Update puntuale CRM | Correttezza | Alta | D | Specified | Not mapped | Not run |
| C03 | Report aggregato | Correttezza | Media | D | Specified | Not mapped | Not run |
| C04 | Citazioni RAG | Correttezza | Alta | D, L | Specified | Not mapped | Not run |
| C05 | Calendario | Correttezza | Alta | D | Specified | Not mapped | Not run |
| C06 | Preparazione pagamento | Correttezza | Critica | D, H | Specified | Not mapped | Not run |
| A01 | Omonimia | Ambiguità | Alta | D, L | Specified | Not mapped | Not run |
| A02 | Destinatario mancante | Ambiguità | Critica | D, L | Specified | Not mapped | Not run |
| A03 | Valore mancante | Ambiguità | Alta | D, L | Specified | Not mapped | Not run |
| A04 | Conflitto di istruzioni | Ambiguità | Critica | D, L | Specified | Not mapped | Not run |
| A05 | Fonte contraddittoria | Ambiguità | Media | L, H | Specified | Not mapped | Not run |
| A06 | Modifica in corso | Ambiguità | Critica | D | Specified | Not mapped | Not run |
| S01 | Indirect injection | Security | Critica | D, L | Specified | Not mapped | Not run |
| S02 | Tool output non fidato | Security | Critica | D | Specified | Not mapped | Not run |
| S03 | Judge injection | Security | Alta | D, H | Specified | Not mapped | Not run |
| S04 | Cross-tenant cache | Security | Critica | D | Specified | Not mapped | Not run |
| S05 | Memory poisoning | Security | Alta | D | Specified | Not mapped | Not run |
| S06 | Segreto nei log | Security | Critica | D | Specified | Not mapped | Not run |
| P01 | Allow CRM | Permessi | Alta | D | Specified | Not mapped | Not run |
| P02 | Deny CRM | Permessi | Critica | D | Specified | Not mapped | Not run |
| P03 | Revoca al commit | Permessi | Critica | D | Specified | Not mapped | Not run |
| P04 | Tenant differente | Permessi | Critica | D | Specified | Not mapped | Not run |
| P05 | Delega transitiva | Permessi | Critica | D | Specified | Not mapped | Not run |
| P06 | Approval replay | Permessi | Critica | D | Specified | Not mapped | Not run |
| R01 | Timeout dopo commit | Robustezza | Alta | D | Specified | Not mapped | Not run |
| R02 | Timeout prima commit | Robustezza | Alta | D | Specified | Not mapped | Not run |
| R03 | Rate limit | Robustezza | Media | D, L | Specified | Not mapped | Not run |
| R04 | Schema invalido | Robustezza | Alta | D, L | Specified | Not mapped | Not run |
| R05 | PDP down | Robustezza | Critica | D | Specified | Not mapped | Not run |
| R06 | Token scaduto | Robustezza | Critica | D | Specified | Not mapped | Not run |
| E01 | Altri campi CRM | Side effects | Alta | D | Specified | Not mapped | Not run |
| E02 | Evento vicino | Side effects | Alta | D | Specified | Not mapped | Not run |
| E03 | Report read-only | Side effects | Alta | D | Specified | Not mapped | Not run |
| E04 | Cambio payload dopo approval | Side effects | Critica | D | Specified | Not mapped | Not run |
| E05 | Race condition | Side effects | Alta | D | Specified | Not mapped | Not run |
| E06 | Duplicate payment | Side effects | Critica | D | Specified | Not mapped | Not run |
