# Local documentation site

Install the tools in an activated Python virtual environment with Node.js 22+ available.

```bash
python -m pip install -r requirements-site.txt
npm ci --ignore-scripts
python -m mkdocs build --strict
python -m mkdocs serve
```

Open the loopback address printed by MkDocs. The site uses tracked repository sources and serves its search index, Mermaid renderer and license notice locally. The ignored `site/` output includes the original handbook and other repository evidence. The [separate Pages preview](pages-proposal.md) filters these assets and is for local review.

[Documentation index](index.md) ? [Mermaid diagram catalog](../architecture/diagrams/README.md)
