#!/usr/bin/env python3
"""
Build script: converts Obsidian MD files to MkDocs-compatible docs, then builds the site.
- Copies all .md files (except CLAUDE.md) to docs/
- Renames 0.0-course-index.md -> index.md
- Converts Obsidian wiki links [[file#anchor|label]] to [label](file.md)
- Runs mkdocs build
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

COURSE_DIR = Path(__file__).parent
SRC_DIR = COURSE_DIR / "src"
DOCS_DIR = COURSE_DIR / "docs"
VENV_MKDOCS = COURSE_DIR / ".venv" / "bin" / "mkdocs"
MKDOCS = str(VENV_MKDOCS) if VENV_MKDOCS.exists() else "mkdocs"


def convert_wiki_links(content: str, src_name: str) -> str:
    """Convert [[file#anchor|label]] and [[file|label]] to [label](file.md)."""
    # Derive the current doc's own stem for detecting self-links
    current_stem = src_name.replace("0.0-course-index", "index").removesuffix(".md")

    def replace_link(m):
        inner = m.group(1)
        # Strip backslash escapes used inside Markdown tables (e.g. \|)
        inner = inner.replace("\\|", "|")

        # Split on | for optional label
        if "|" in inner:
            target, label = inner.split("|", 1)
        else:
            target = inner
            label = inner

        target = target.strip()
        label = label.strip()

        # Separate file and anchor
        if "#" in target:
            file_part, anchor = target.split("#", 1)
            anchor_part = "#" + anchor.strip()
        else:
            file_part = target
            anchor_part = ""

        file_part = file_part.strip()

        # Remap the renamed index file
        if file_part == "0.0-course-index":
            file_part = "index"

        # Self-referencing link (same file) → anchor-only
        if not file_part or file_part == current_stem:
            return f"[{label}]({anchor_part})"

        # Use .md extension so MkDocs resolves links correctly
        href = file_part + ".md" + anchor_part
        return f"[{label}]({href})"

    return re.sub(r'\[\[([^\]]+)\]\]', replace_link, content)


def remap_standard_links(content: str) -> str:
    """Remap standard markdown links pointing to the renamed index file."""
    return content.replace("0.0-course-index.md", "index.md")


def copy_and_convert(src: Path, dest: Path):
    content = src.read_text(encoding="utf-8")
    content = convert_wiki_links(content, src.name)
    content = remap_standard_links(content)
    dest.write_text(content, encoding="utf-8")


def main():
    # Clean docs of any previously copied .md files (preserve stylesheets)
    for f in DOCS_DIR.glob("*.md"):
        f.unlink()

    # Copy and convert each markdown file
    for src in sorted(SRC_DIR.glob("*.md")):

        dest_name = "index.md" if src.name == "0.0-course-index.md" else src.name
        dest = DOCS_DIR / dest_name
        copy_and_convert(src, dest)
        print(f"  {src.name} -> docs/{dest_name}")

    # Run mkdocs build
    print("\nRunning mkdocs build...")
    result = subprocess.run(
        [MKDOCS, "build", "--clean"],
        cwd=str(COURSE_DIR),
        capture_output=False,
    )
    if result.returncode != 0:
        print("mkdocs build failed.", file=sys.stderr)
        sys.exit(1)

    print("\nDone! Push to github to make the changes live! Or inspect them first by launching site/index.html")


if __name__ == "__main__":
    main()
