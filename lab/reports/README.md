# Laboratory evidence

The [supplied report](original-report.json) is unchanged. The [baseline replay](baseline-report.json) was generated on 2026-12-14 (Europe/Rome) with Python 3.13.7 and pytest 8.4.2 on Windows. The source runner SHA-256 is `0fab2a763f42037bbec651798fa43c8febe4a65271dc0efb29e93032a683536c`. The command was `python -m evals.runner` from the extracted lab with six built-in cases and exit code 0. The replay is semantically equal to the supplied report. Original pytest returned 9 passed. A temporary copy with a deliberately incorrect CRM expectation reported 5/6 and exited with code 1. The committed runner remained byte-identical to the source.

Future runs write an ignored `lab/report.json`. CI uploads its fresh report separately. Each report is scoped to the six scripted demos.

## Framework v0.2 baseline

[framework-baseline.json](framework-baseline.json) is a compact status projection of the first local Python 3.13 reference run at the recorded commit. It tracks 22 passing executable cases and is used by framework CI. It uses catalog IDs and trial numbers. The original six-demo report uses a different schema and scope.
