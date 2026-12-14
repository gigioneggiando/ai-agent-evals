# Local documentation site

Install the optional MkDocs Material and Mermaid dependencies from the repository root with an activated Python virtual environment and Node.js available.

```bash
python -m pip install -r requirements-site.txt
npm install --no-save --no-package-lock mermaid@11.17.2
python -m mkdocs build --strict
python -m mkdocs serve
```

Open the loopback address printed by MkDocs. The site uses the same Markdown and tracked assets as the repository, with sidebar navigation, search and locally served Mermaid code. The built files are in the ignored `site/` directory. They include the handbook and research PDFs selected for this private project. There is no publishing workflow.

[Documentation index](index.md) · [Mermaid diagram catalog](../architecture/diagrams/README.md)
