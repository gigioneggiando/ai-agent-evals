from collections import Counter
import hashlib
from pathlib import Path
import json
import re
import subprocess
import unicodedata
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
from pypdf import PdfReader
import yaml

ROOT = Path(__file__).resolve().parents[1]
PARSER = MarkdownIt("commonmark").enable("table")
REQUIRED = {
    "README.md", "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md", "DISCLAIMER.md",
    "docs/index.md", "docs/getting-started.md", "docs/handbook/README.md",
    "docs/glossary.md", "docs/references.md", "architecture/diagrams/README.md",
    "research/README.md", "roadmap/implementation-roadmap.md", "lab/README.md",
    "templates/README.md", "provenance/license-review.md",
}

def markdown_headings(tokens):
    counts = Counter()
    anchors = set()
    for opening, content in zip(tokens, tokens[1:]):
        if opening.type != "heading_open":
            continue
        heading = "".join(t.content for t in content.children if t.type in {"text", "code_inline"})
        slug = "".join(
            c for c in heading.lower()
            if c in "-_ " or unicodedata.category(c)[0] in "LMN"
        ).replace(" ", "-")
        anchor = f"{slug}-{counts[slug]}" if counts[slug] else slug
        counts[slug] += 1
        anchors.add(anchor)
    return anchors

def main():
    listed = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, text=True, encoding="utf-8"
    )
    paths = {ROOT / name for name in listed.split("\0") if name}
    docs = {p: PARSER.parse(p.read_text(encoding="utf-8")) for p in paths if p.suffix == ".md"}
    anchors = {p: markdown_headings(tokens) for p, tokens in docs.items()}
    pdfs = {p: len(PdfReader(p, strict=True).pages) for p in paths if p.suffix == ".pdf"}
    errors = [f"Missing required file {p}" for p in sorted(REQUIRED) if ROOT / p not in paths]
    link_count = 0

    for p in sorted(paths):
        try:
            if p.suffix == ".json":
                json.loads(p.read_bytes())
            elif p.suffix in {".yaml", ".yml"}:
                if not isinstance(yaml.load(p.read_bytes(), Loader=yaml.BaseLoader), dict):
                    errors.append(f"{p.relative_to(ROOT)}: expected YAML mapping")
        except (ValueError, yaml.YAMLError) as exc:
            errors.append(f"{p.relative_to(ROOT)}: {exc}")

    for p, tokens in sorted(docs.items()):
        if sum(t.type == "heading_open" and t.tag == "h1" for t in tokens) != 1:
            errors.append(f"{p.relative_to(ROOT)}: expected one top-level heading")
        for token in tokens:
            for child in token.children or []:
                attr = {"link_open": "href", "image": "src"}.get(child.type)
                if attr is None:
                    continue
                href = child.attrGet(attr)
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                link_count += 1
                target = (p.parent / unquote(url.path)).resolve() if url.path else p
                if target.is_dir():
                    target /= "README.md"
                fragment = unquote(url.fragment)
                valid = target in paths
                if valid and fragment and target in anchors:
                    valid = fragment in anchors[target]
                if valid and fragment and target in pdfs:
                    page = re.fullmatch(r"page=([1-9][0-9]*)", fragment)
                    valid = bool(page and int(page.group(1)) <= pdfs[target])
                if not valid:
                    errors.append(f"{p.relative_to(ROOT)}: invalid relative link {href}")

    manifest = json.loads((ROOT / "provenance/source-manifest.json").read_bytes())
    for source in manifest["sources"]:
        name = source["repository_path"]
        if name:
            path = ROOT / name
            if path not in paths or hashlib.sha256(path.read_bytes()).hexdigest() != source["sha256"]:
                errors.append(f"{name}: source checksum mismatch")

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(docs)} Markdown files, {link_count} relative links, "
          f"{len(pdfs)} PDFs, JSON/YAML and canonical source checksums")

if __name__ == "__main__":
    main()
