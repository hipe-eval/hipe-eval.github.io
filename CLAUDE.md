# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A Jekyll static site (hipe-eval.github.io) for HIPE, a series of evaluation campaigns on named entity / relation
processing and OCR post-correction for historical documents. Content-only repo: no app code, no test suite, no CI.

## Commands

```bash
bundle install                # install Jekyll + deps (first time / after Gemfile change)
bundle exec jekyll serve       # local dev server with live reload, http://localhost:4000
bundle exec jekyll build       # build to _site/
```

Publications are generated, not hand-edited:

```bash
pip install bibtexparser
python scripts/build_publications.py   # rebuilds publications.md from assets/data/HIPE-eval-editions.bib
```

Run this after adding/editing entries in `assets/data/HIPE-eval-editions.bib`. Never edit `publications.md`
directly — changes will be lost on the next regeneration.

## Architecture

- **Standalone layout, no theme gem.** `_config.yml` is intentionally near-empty (just a comment) — there is no
  `theme:` or `remote_theme:` set, and `jekyll-seo-tag` (listed in the Gemfile) is not wired into `_config.yml`'s
  plugin list. All HTML structure lives in the single layout `_layouts/hipe.html`.
- **One layout for every page.** Top-level pages (`index.md`, `data.md`, `publications.md`, `about.md`) all use
  `layout: hipe` and set `nav_id` in front matter to one of `editions | data | publications | about`, which the
  layout uses to highlight the active nav link. `index.md` additionally sets `show_hero: true` to render the hero
  banner instead of the standard page-header bar.
- **One stylesheet.** All CSS is in `assets/css/hipe.css`, organized into clearly delimited sections (nav, hero,
  page header, cards, content, paper/reference entries, footer, responsive). There's no CSS build step — it's
  linked directly.
- **`publications.md` is a build artifact.** `scripts/build_publications.py` parses
  `assets/data/HIPE-eval-editions.bib`, classifies each entry into an edition (`HIPE-OCRepair-2026`, `HIPE-2026`,
  `HIPE-2022`, `HIPE-2020`) and category (`overview` vs. `participant` paper) via `classify_edition` /
  `classify_category`, then renders per-edition HTML sections with a citation string, an "Official page" link
  (DOI preferred over URL), and a collapsible raw-BibTeX block. Edition classification for 2026 entries relies on
  keyword matching in the title/booktitle (person-place / relation extraction + CLEF) — new 2026 entries that don't
  match those keywords are silently classified as `unclassified` and reported as a warning on stdout, not written
  to the page.
- **`data.md` still has placeholders.** Several dataset fields (`PLACEHOLDER_SIZE_*`, `PLACEHOLDER_FORMAT_*`,
  `PLACEHOLDER_LICENCE_*`, etc.) are unfilled pending final release details for HIPE-OCRepair 2026 / HIPE-2026.
  Don't remove the placeholder markers without replacing them with real values.
- **Static assets** (logos, hero images) live under `assets/images/`; only reference assets that already exist
  there rather than inventing new filenames.