# From Curious to Claude Power User — Site Builder

Builds the course markdown files into a static website for hosting.

## Requirements

Python 3 (any recent version). Everything else is installed in a local virtual environment.

## First-time setup

```bash
python3 -m venv .venv
.venv/bin/pip install mkdocs mkdocs-material
```

## Updating the site

Copy the new .md file into `src/` then:

```bash
./update-site.sh
```

This will:
1. Copy all course files from `src/` into `docs/`, converting Obsidian wiki links to standard links
2. Rebuild the static site into `site/`

The site is deployed automatically via GitHub Pages on push to `main`.

## Previewing locally

```bash
.venv/bin/mkdocs serve
```

Open `http://localhost:8000` in your browser.

## Project structure

```
├── src/                   Course source files (edit these in Obsidian)
├── mkdocs.yml             Site configuration and navigation
├── build.py               Conversion and build script
├── update-site.sh         One-command rebuild (runs build.py)
├── overrides/             Custom templates and meta tags
├── docs/                  Generated — do not edit directly
│   ├── stylesheets/       Site styles (edit these)
│   └── robots.txt         Search engine blocking
└── site/                  Generated — deployed to GitHub Pages
```

## Editing styles

Edit `docs/stylesheets/extra.css` — **not** `site/stylesheets/extra.css`. The `site/` folder is wiped on every build, so any changes made there will be lost.

## Adding or renaming pages

1. Add/rename the `.md` file in `src/`
2. Update the `nav:` section in `mkdocs.yml`
3. Run `./update-site.sh`
