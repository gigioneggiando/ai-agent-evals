from pathlib import Path
import subprocess

from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File, Files, InclusionLevel

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = {"docs", "architecture", "lab", "research", "roadmap", "templates", "provenance"}
PAGES = {"README.md", "CONTRIBUTING.md", "SECURITY.md", "DISCLAIMER.md", "CHANGELOG.md",
         ".github/README.md"}
MERMAID = ROOT / "node_modules/mermaid/dist/mermaid.min.js"


def on_files(files, config):
    # Keep GitHub navigation paths when building the local site from the same sources.
    # Restrict the input to tracked or non-ignored project files in known sections.
    listed = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, text=True, encoding="utf-8"
    )
    docs_dir = Path(config.docs_dir).resolve()
    site_files = Files(f for f in files if Path(f.src_dir).resolve() != docs_dir)
    names = sorted(set(listed.split(chr(0))) - {""})
    for name in names:
        if name in PAGES or name.split("/", 1)[0] in SECTIONS and not Path(name).name.startswith("."):
            site_files.append(File.generated(
                config, name, abs_src_path=str(ROOT / name), inclusion=InclusionLevel.INCLUDED
            ))

    if not MERMAID.is_file():
        raise PluginError("Install Mermaid with: npm install --no-save --no-package-lock mermaid@11.17.2")
    site_files.append(File.generated(config, "assets/mermaid.min.js", abs_src_path=str(MERMAID)))
    return site_files
