# pinn.xu (Hugo demo)

A quick demo of the new site, built from the mock-up design with [Hugo](https://gohugo.io/).
Agents (and people picking up the work): start with `AGENTS.md`.
Blog posts, projects and tutorials were imported from the Quarto site in English and Chinese.

## Preview

```bash
brew install hugo      # once
hugo server            # then open http://localhost:1313/
```

The page reloads when a file is saved. `hugo` on its own writes the finished site to `public/`.

## Write a post

Create `content/en/blogs/YYYY-MM-DD-slug/index.md` (and the same path under `content/zh/` for the Chinese version):

```markdown
---
title: My Post
date: 2026-11-16
description: One line shown under the title and in search.
tags: [Tips, Web]
cover: https://example.com/cover.png   # optional, shown in lists and on the post
---

## First section

Text, images, tables, footnotes and code blocks are plain Markdown.
```

- Headings `##` and `###` are numbered and listed in the outline. Add `{.unnumbered}` after a heading to skip its number, or `numbered: false` in the front matter to turn numbers off for the page.
- A code block title is written as ```` ```ini {title="desktop.ini"} ````.
- Reading time is counted at 200 English words or 300 Chinese characters per minute.

## Where things are

| Path | What it holds |
| --- | --- |
| `hugo.toml` | Site settings, languages, footer links |
| `content/en`, `content/zh` | Pages, one folder per post |
| `layouts/` | Page templates (`home`, `section`, `page`, `404`) and Markdown render hooks in `_markup/` |
| `assets/css/site.css` | All styles, colours are the variables at the top |
| `assets/js/site.js` | Theme switch, search, list sort and tag filter, outline, lightbox, copy buttons |
| `i18n/` | Interface text in English and Chinese |
| `tools/import_quarto.py` | The one-time importer from the Quarto repo |

## State of the import

`python3 tools/import_quarto.py /path/to/pinn32.github.io` regenerates `content/` from the Quarto sources (it overwrites the imported pages).

- 32 of 54 pages are converted in full.
- The 22 Python/R pages are imported from the frozen Quarto results (`_freeze`); charts and outputs are static, nothing is re-run on deploy. Plotly is self-hosted in `static/libs`.
- Tools, Media, the change log and comments are not in this demo.
- Project covers still load from `https://pinn32.github.io/src/img/`, so they need to move into this project before the old site is replaced.
- For GitHub Pages, copy `public/en/404.html` to `public/404.html` in the deploy step.
