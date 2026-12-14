# Continuous integration

The evaluation workflow installs the editable lab and runs dataset validation, pytest and the runner on Python 3.10 and 3.13. The runner exits nonzero on any failed demo and emits a synthetic JSON artifact. The documentation workflow checks relative links and anchors, JSON and YAML parsing, required Markdown files, canonical source SHA-256, PDF structure, the local MkDocs build and Mermaid rendering.

Run the documentation validator locally with `python -m pip install -r requirements-docs.txt` and `python scripts/validate_docs.py`. For Mermaid, install `@mermaid-js/mermaid-cli@12.2.0` with npm in a temporary directory and run `mmdc -i README.md -o <temp>/home.md` and `mmdc -i architecture/diagrams/README.md -o <temp>/architecture.md`. The output directory must exist.

Action commit hashes were verified against the corresponding release tags on 2026-12-14. Dependabot proposes action and Python updates. The Mermaid CLI and site renderer pins are maintained in the documentation workflow and local site instructions. Review upstream release notes, update references and run local and hosted validation before merging. Direct dependencies are pinned and transitive dependencies resolve through their published constraints.

Workflows use a read-only token, disable checkout credential persistence and run on pushes to main and ordinary pull requests. Artifacts have a seven-day retention window. They contain synthetic data only.

Hosted Mermaid rendering runs in the ephemeral Ubuntu runner with Chromium's sandbox disabled because user namespaces are restricted on that image. Checkout credentials are cleared and no secrets are passed to the renderer.
