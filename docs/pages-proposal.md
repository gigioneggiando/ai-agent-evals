# GitHub Pages proposal

Status: draft for owner review. The proposed address would be `https://gigioneggiando.github.io/enterprise-ai-agents-evaluation/`, subject to GitHub configuration and deployment verification. No Pages workflow or deployment is configured by this change.

## Review the staged content

```bash
python -m pip install -r requirements-site.txt
npm ci --ignore-scripts
python -m mkdocs build --strict --config-file mkdocs.pages.yml
python scripts/validate_pages.py
```

The preview includes tracked Markdown selected by the site hook and the two attributed CC BY 4.0 paper PDFs. It excludes the original handbook PDF, raw provenance, original pack notes, ZIPs, lab reports and the dataset file. Some links to repository code or templates point to GitHub. Review the rendered content, generated search index, downloads, the bundled Mermaid notice and all Markdown reuse rights before any publication decision. The baseline local site remains available through the [local build instructions](local-site.md).

## Proposed deployment after approval

1. Confirm publication and any additional distribution permissions with the relevant rights holders. Confirm Pages activation with the owner and review the exact preview artifact and exclusions.
2. Select GitHub Actions as the Pages source. Add an isolated workflow for a reviewed default-branch revision. Build and validate the approved profile with read-only repository access. Use [official Pages actions](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages), pinned to verified release commit SHAs.
3. Deploy the validated artifact only from a separate protected `github-pages` environment job with `pages: write` and `id-token: write`. Keep pull request validation read-only and exclude it from deployment.
4. Verify the actual URL and status through GitHub Pages. Smoke-test search, diagrams, intended PDFs, mobile navigation, and the absence of excluded paths under the deployed base URL.

[Publication-rights review](../provenance/license-review.md) ? [Local documentation site](local-site.md)
