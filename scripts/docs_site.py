from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
from urllib.parse import unquote, urlsplit

from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File, Files, InclusionLevel

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = {"docs", "architecture", "lab", "research", "roadmap", "templates", "provenance"}
PAGES = {"README.md", "CONTRIBUTING.md", "SECURITY.md", "DISCLAIMER.md", "CHANGELOG.md",
         "CODE_OF_CONDUCT.md", ".github/README.md", ".github/dependency-review.md"}
MERMAID = ROOT / "node_modules/mermaid"
RESEARCH_PDFS = {
    "research/papers/primevul-2403.18624v2.pdf",
    "research/papers/xstest-2308.01263v3.pdf",
}
PREVIEW_RESTRICTED_DIRECTORIES = ("lab/reports/",)
PREVIEW_RESTRICTED_FILES = {
    "docs/handbook/enterprise-ai-agents-handbook-v1.1.pdf",
    "lab/evals/dataset.json",
    "lab/original-readme.md",
    "provenance/original-pack-readme.md",
    "provenance/source-manifest.json",
    "provenance/source-checksums.sha256",
}
REPOSITORY = "https://github.com/gigioneggiando/enterprise-ai-agents-evaluation"
INLINE_LINK = re.compile(r"\[([^]\n]+)\]\(([^\s()]+)\)")


def restricted(name):
    return name in PREVIEW_RESTRICTED_FILES or name.startswith(PREVIEW_RESTRICTED_DIRECTORIES)


def allowed(name, preview):
    path = PurePosixPath(name)
    if name not in PAGES and (path.parts[0] not in SECTIONS or path.name.startswith(".")):
        return False
    if preview:
        return not restricted(name) and (path.suffix == ".md" or name in RESEARCH_PDFS)
    return True


def on_files(files, config):
    # Only track project files. A stray file in an allowed directory must not
    # become a site asset just because it exists in a developer's working tree.
    listed = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached"],
        cwd=ROOT, text=True, encoding="utf-8"
    )
    docs_dir = Path(config.docs_dir).resolve()
    preview = config.extra.get("publication_preview", False)
    site_files = Files(f for f in files if Path(f.src_dir).resolve() != docs_dir
                       and not (preview and f.src_uri.endswith(".map")))
    names = sorted(set(listed.split(chr(0))) - {""})
    for name in names:
        if allowed(name, preview):
            site_files.append(File.generated(
                config, name, abs_src_path=str(ROOT / name), inclusion=InclusionLevel.INCLUDED
            ))

    browser_assets = {
        "assets/mermaid.min.js": MERMAID / "dist/mermaid.min.js",
        "assets/mermaid-license.txt": MERMAID / "LICENSE",
    }
    for destination, source in browser_assets.items():
        if not source.is_file():
            raise PluginError("Install locked Mermaid dependencies with: npm ci --ignore-scripts")
        site_files.append(File.generated(config, destination, abs_src_path=str(source)))
    return site_files


def on_page_markdown(markdown, page, config, files):
    if not config.extra.get("publication_preview", False):
        return markdown

    def preview_link(match):
        label, href = match.groups()
        url = urlsplit(href)
        if url.scheme or url.netloc or not url.path:
            return match.group(0)
        name = posixpath.normpath(posixpath.join(posixpath.dirname(page.file.src_uri), unquote(url.path)))
        if restricted(name):
            return label
        if allowed(name, True):
            return match.group(0)
        if (ROOT / name).is_file() and PurePosixPath(name).suffix in {".bib", ".py", ".toml", ".yaml", ".json"}:
            return f"[{label}]({REPOSITORY}/blob/main/{name})"
        return match.group(0)

    return INLINE_LINK.sub(preview_link, markdown)
