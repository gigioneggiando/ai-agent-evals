from pathlib import Path

OUTPUT = Path("site/pages-preview")
EXPECTED_PDFS = {
    "research/papers/primevul-2403.18624v2.pdf",
    "research/papers/xstest-2308.01263v3.pdf",
}
REQUIRED = {
    "index.html",
    "search/search_index.json",
    "assets/mermaid.min.js",
    "assets/mermaid-license.txt",
}
ALLOWED_SUFFIXES = {".html", ".js", ".css", ".svg", ".png", ".json", ".txt", ".xml", ".gz", ".pdf"}


def main():
    files = {path.relative_to(OUTPUT).as_posix() for path in OUTPUT.rglob("*") if path.is_file()}
    if not REQUIRED <= files:
        raise SystemExit(f"Preview missing required files: {sorted(REQUIRED - files)}")
    if {name for name in files if name.endswith(".pdf")} != EXPECTED_PDFS:
        raise SystemExit("Preview PDFs differ from the attributed CC BY 4.0 copies")
    for name in sorted(files):
        if name.startswith(("lab/reports/", "lab/original-readme/", "provenance/original-")):
            raise SystemExit(f"Restricted content in preview: {name}")
        suffix = Path(name).suffix
        if suffix not in ALLOWED_SUFFIXES or (suffix == ".json" and name != "search/search_index.json"):
            raise SystemExit(f"Unexpected preview file: {name}")
    print(f"Validated {len(files)} Pages-preview files and the restricted output boundary")


if __name__ == "__main__":
    main()
