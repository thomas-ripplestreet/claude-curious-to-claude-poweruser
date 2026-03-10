# From Curious to Claude Power User — Site Builder

Builds the course markdown files into a static website for SharePoint hosting.

## Requirements

Python 3 (any recent version). Everything else is installed in a local virtual environment.

## First-time setup

```bash
python3 -m venv .venv
.venv/bin/pip install mkdocs mkdocs-material
```

## Updating the site

Whenever you edit a course `.md` file in Obsidian, run:

```bash
./update-site.sh
```

This will:
1. Copy all course files into `docs/`, converting Obsidian wiki links to standard links
2. Rebuild the static site into `site/`

Then upload the contents of `site/` to SharePoint.

## Previewing locally

```bash
.venv/bin/mkdocs serve
```

Open `http://localhost:8000` in your browser.

## Project structure

```
├── *.md                   Course source files (edit these in Obsidian)
├── mkdocs.yml             Site configuration and navigation
├── build.py               Conversion and build script
├── update-site.sh         One-command rebuild (runs build.py)
├── overrides/
│   └── partials/
│       └── tabs-item.html  Custom template for tab bar dropdowns
├── docs/                  Generated — do not edit directly
└── site/                  Generated — upload this to SharePoint
```

## Editing styles

Edit `docs/stylesheets/extra.css` — **not** `site/stylesheets/extra.css`. The `site/` folder is wiped on every build, so any changes made there will be lost.

## Adding or renaming pages

1. Add/rename the `.md` file in the course root
2. Update the `nav:` section in `mkdocs.yml`
3. Run `./update-site.sh`
