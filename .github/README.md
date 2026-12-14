# Continuous integration

Evaluation CI installs the editable lab and validates its dataset, pytest suite and both runners on Python 3.10 and 3.13. The v0.3 framework gates regressions against its preserved v0.2 baseline. CI also checks evidence maturity, redaction controls, semantic schemas and calibration arithmetic. Annotation files remain local. CI retains synthetic JSON and Markdown reports for seven days on a successful push to `main`. Public pull requests run the same checks and do not upload reports. The runner exits nonzero when a case fails.

Documentation CI checks relative links and anchors, JSON/YAML, required Markdown files, canonical source SHA-256, PDF structure and both strict MkDocs profiles. It parses every Mermaid block in Node using the locked renderer and a jsdom environment that does not execute page scripts. The MkDocs browser view is separately smoke-tested for actual diagram layout when changing its renderer or navigation.

```bash
python -m pip install -r requirements-docs.txt -r requirements-site.txt
npm ci --ignore-scripts
python scripts/validate_docs.py
npm run validate:diagrams
python -m mkdocs build --strict
python -m mkdocs build --strict --config-file mkdocs.pages.yml
python scripts/validate_pages.py
```

Hosted jobs use ordinary pull-request events, read-only repository tokens, no persisted checkout credentials, no secrets, and ten-minute timeouts. New runs cancel obsolete runs of the same workflow and pull request or branch. Hosted validation uses Mermaid's parser in Node and requires no Chromium sandbox exception. GitHub-hosted job isolation bounds untrusted execution. A successful build validates output and syntax within its scope.

Direct Python dependencies are pinned and transitive Python dependencies resolve through their published constraints. Node tooling uses `package-lock.json` and `npm ci --ignore-scripts`. Dependabot groups non-major updates by ecosystem, leaving major releases separate. Review the [dependency assessment](dependency-review.md), upstream notes and all affected workflow checks before any merge.
