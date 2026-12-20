# AGENTS.md

Handoff guide for any agent working on **pinn.xu**, the new personal site of Pinn (Aiqi) Xu.
It replaces the Quarto site at https://pinn32.github.io (repo `Pinn32/pinn32.github.io`).
Read this file first, then `README.md` (how to preview and write a post).

Last updated: 2026-12-03.

---

## 1. Working rules (read before doing anything)

- **Git:** repo `Pinn32/personal-web`, branch `main` (cloned at `/Users/pinn32/projects/personal-web`; Pinn also commits locally, so `git pull --rebase` before pushing). Commit or push only when Pinn asks; otherwise leave changes uncommitted and say what changed. Never write into `.github/` through device tools (protected). `demos/` is git-ignored (standalone design demos, e.g. `demos/chinese-serif-fonts.html`). Pinn's commit prefixes, for describing changes: `dev:` `feat:` `fix:` `style:` `proj:` `ttl:` `blg:` `tool:` `contnt:` `media:`.
- **Browser:** when a browser is needed on Pinn's computer, use **Ego Lite**, not Chrome (no Claude in Chrome / Control Chrome). In a cloud container, use headless Playwright instead.
- **No decoration:** every element must either carry information or do something. No fake terminal cursors or prompts, no placeholder boxes, no ornamental icons. The one allowed decoration is the green `>_` mark before `pinn.xu`.
- **Content parity:** the migration must carry over *all* Quarto content: text, images, tags, descriptions, reading time, figure/table numbering and cross-refs, footnotes, outline, code blocks, callouts. Never drop content to make a template simpler.
- **Bilingual:** every page exists in `content/en/` and `content/zh/` at the same path. Change one, change the other or tell Pinn. Chinese copy is natural Chinese, not a literal translation.
- **Ask before changing the design.** The look below was settled over ~40 review rounds. Small fixes are fine; anything Pinn would notice (layout, type, colour, wording of UI) needs Pinn's OK, ideally shown on a screenshot.
- **Replies to Pinn: always in Simplified Chinese (简体中文)**, whatever language Pinn writes in. Be concise and direct: only the essential information, no preamble, repetition or unnecessary explanation; longer only when accuracy needs it (Pinn, 2026-12-03). Site content and code comments still follow their own language rules.

## 2. Stack

| Part | Choice |
| --- | --- |
| Generator | **Hugo** (built and tested with 0.170.0, the new template layout: `layouts/home.html`, `section.html`, `page.html`, `_partials/`, `_markup/`) |
| Deploy | **GitHub Actions** (`.github/workflows/deploy.yml`, Hugo 0.170 extended, `--baseURL` from `configure-pages`) → GitHub Pages at custom domain `https://blog.mcp32.com/` (CNAME `blog` → `pinn32.github.io`, DNS only; `baseURL` in `hugo.toml`). Pages source must be "GitHub Actions". HTTPS enforced (http → https 301); the workflow copies `public/en/404.html` to the site root. |
| Writing | Markdown, written in Obsidian; one folder per post: `content/<lang>/<section>/YYYY-MM-DD-slug/index.md` |
| Styles / JS | One hand-written `assets/css/site.css` and `assets/js/site.js`, no framework, no build step besides Hugo (minify + fingerprint) |
| Fonts | Source Serif 4 self-hosted in `static/fonts/` (latin, latin-ext, greek; roman variable 300–700 + italic 400; OFL.txt beside them), `font-display: optional`, latin roman + italic preloaded in `baseof.html`: no swap flash between pages. Noto Serif SC still from Google Fonts with `display=block` (its ~100 unicode-range subsets are too many to self-host by hand). Mono is the system stack. |
| Media | Images are remote: `raw.githubusercontent.com/Pinn32/img/...` and the Cloudflare R2 CDN `https://cdn.mcp32.com/...`. Don't put large media in the repo. |

Commands:

```bash
hugo server          # preview at http://localhost:1313/ (redirects to /en/)
hugo --gc            # build into public/ ; must finish with no WARN lines
python3 tools/import_quarto.py /path/to/pinn32.github.io   # re-import (see §5, overwrites content/)
```

## 3. Layout of the project

```
hugo.toml                 languages (en, zh in /en/ /zh/ subdirs), goldmark unsafe + attributes,
                          Chroma classes, home outputs HTML+RSS+JSON, taxonomy pages disabled
content/en|zh/
  _index.md               home title + one-line lede
  about.md
  blogs|projects|tutorials/_index.md     section title + description (shown as list lede)
  <section>/YYYY-MM-DD-slug/index.md     one page; front matter below
i18n/en.toml zh.toml      every UI string (nav, sort, search, 404, counts...)
layouts/
  baseof.html             shell: header, footer, search + lightbox dialogs, early theme script
  home.html               name, lede, "Latest posts" (5), "Recent projects" (3)
  section.html            list page: count, sort/tag control row, cards grouped by year
  page.html               post page: back link, posthead, outline, article, prev/next (no cover, Pinn 2026-12-03)
  404.html                code, title, one line, two actions
  home.json               search index (blogs, projects, tutorials) fetched on first search
  _partials/header.html   >_ pinn.xu, 4-item nav, search / language / theme buttons
  _partials/card.html     list card;  tags.html  tag links;  stats.html  reading time + words
  _partials/outline.html  nested <ol> for the folded "contents" (<1160px)
  _partials/outline-rail.html  flat bar list for the right-hand outline rail (>=1160px)
  _markup/render-heading.html    section numbers (h2 "1", h3 "1.1") + collects the outline
  _markup/render-codeblock.html  .codeblk with title bar + copy button; mermaid → diagram
  _markup/render-table.html      wraps tables in .tablewrap (horizontal scroll on phones)
  _markup/render-image.html      standalone image → <figure> + caption from the title
assets/css/site.css       all styles; tokens at the top
assets/js/site.js         theme, copy, lightbox, details animation, outline scrollspy,
                          list sort + tag filter (?tag= in the URL), search
tools/import_quarto.py    one-time Quarto → Hugo importer (reads _freeze for Python/R pages)
static/libs/              self-hosted Plotly 2.35.2 + htmlwidgets (R plotly); no CDN needed
static/pages/<lang>/<section>/<slug>/  HTML demos and files beside a page (Hugo blocks .html in content/)
```

Front matter used by the templates:

```yaml
title: ...
date: 2026-11-16
description: one line; shown on the post page and searched, never in lists
tags: [Tips, Web]
cover: https://...        # optional; list thumbnail only (not shown on the post page)
aliases: [/blogs/old-slug/]   # language-relative; Hugo adds /en/ or /zh/
numbered: false           # optional; turns off section numbers (about page)
libs: [plotly-py]         # set by the importer; loads self-hosted chart libs (plotly-py, plotly-r)
toc_depth: 2             # outline levels: 1 = sections only, 2 = + subsections (site default `tocDepth` in hugo.toml)
toc_expand: 1            # 1 = subsections open only for the section being read, 2 = all open (site default `tocExpand`; only affects the folded "contents" on narrow screens, the right rail always lists every shown level); imported from Quarto toc-depth / toc-expand
```

Headings: `##` and `###` are numbered and listed in the outline; `{.unnumbered}` skips one.
`####` is an unnumbered heading: upright bold, 1.15em of the body (Pinn 2026-12-03, was italic 600 and smaller than English body). Inline code is .8em mono (its x-height then sits just under the serif body).
Code block title: ```` ```ini {title="desktop.ini"} ````.
Reading time = ceil(English words / 200 + Chinese characters / 300), minimum 1. Counted on `.Content` minus `<details class="fold">` (folded code is not counted; unfolded code is) minus script/style blocks (Pinn, 2026-12-17).

## 4. Design decisions (settled with Pinn, Nov 2026)

Reference mock-up (the source of truth for the look): https://claude.ai/artifact/Q5VNncPXhXUw2J8YHCN2DS (version 41).
Plan doc: https://claude.ai/artifact/UeaDn7zyuMfKty9JWuNFbH

**Type.** Serif for titles and body in both languages (reading taste). Mono for navigation, labels, dates, tags and meta. Body 18px / 1.72 (17px on phones); English article text 20px / 1.6, weight 360 (18px on phones; Google Fonts loads the Source Serif 4 roman as a 300..700 variable range so 360 renders; chosen so English stems are closer to the thin strokes of Noto Serif SC), about 71 characters per line (Pinn chose this 2026-12-03 so both languages share one width). One centred column on every page, the same width in both languages: `calc(36 * 1.02em)`, about 661px (36 Chinese characters per line). Chinese articles: line-height 1.9, slight letter-spacing, justified; ledes not italic. Body font is Source Serif 4 for now; Literata, EB Garamond and Newsreader were offered and are still open.

**Colour.** Ink-paper neutrals and one bright sage accent, text clearly distinct from accent.
Light: text `#101113` on `#f8f8f6`, muted `#4b4e55`, rule `#d6d6d1`, accent `#0b7f5a`.
Dark: text `#ededea` on `#131415`, muted `#adafb5`, rule `#33353a`, accent `#4fd6a0`.
Accent marks links, tags, section numbers, list markers and the current nav/outline item. Theme follows the system until the toggle is used (`localStorage["pinn-theme"]`).

**Header.** `>_ pinn.xu` (green mark, tiny gap), mono. Nav has exactly four items: projects, tutorials, blogs, about (14px desktop, 13px phone, one line at 390px). Hover = dark text + grey underline; current = accent + accent underline; keyboard focus = accent ring. Right side: three compact icon buttons (search magnifier, language showing the *other* language "中"/"EN", sun/moon), each with a tooltip and a tinted square on hover. Text buttons ("search ⌘K", "dark") were rejected as long and odd.

**Rejected, don't bring back:** terminal idiom (`~ / blogs` breadcrumbs, `~$ ls` prompts, `pinn@xu:~$`), serif navbar, accent-coloured or serif home subheadings, right sidebar for tags or sort, 2-column project grid, descriptions in lists, "shortest read" sort, "edit this page · view source · back to top" footer line, outline on the right.

**Home.** Name + one-line lede, then "Latest posts" and "Recent projects": mono, bold, default text colour, strong rule underneath; compact rows (title left, date right) and an "all N posts →" link.

**List pages** (blogs, projects, tutorials share one component). Title, lede with a live count ("14 posts", "10 posts tagged #Tips"). One quiet control row: `sort: newest · oldest · title A–Z` on the left, `filter by tag +` on the right which unfolds a muted tag cloud with counts. Tags must not draw attention. Cards: title, date (· N min, not on projects), tags on the left; small 3:2 cover on the right; hairline between cards; grouped by year with a strong-rule year heading. Clicking a tag on a card filters the list.

**Post page.** "← Blogs" back link with breathing room (22px) before the title. Posthead: title, date · N min read · N words, link to the other language, tags, italic lede, strong rule. Outline sits in the **left margin** outside the text column from 1120px wide (13px serif, muted, 2px rule, sticky, scrollspy). States must be distinct: hover (dark text + tint + grey bar), current (accent bold + accent bar, parent section darkened), focus ring. Below 1120px it becomes a folded "contents" block. Numbered headings, accent list markers, callouts, code blocks with an accent title and a copy button, figures with captions and a click-to-enlarge lightbox, sticky table captions, footnotes with a text-style ↩︎ (never the emoji). End: prev/next links only. No comments for now.

**404.** "404" label, "Page not found", one line, two actions (home link, open search). No link lists.

**Search.** Header icon, ⌘K / Ctrl K and "/". Arrow keys, Enter, Esc; click outside closes. Matches title, description and tags; rows show kind, title, date.

**Motion.** About 0.2s fades and transitions on hovers, collapsibles, theme and filter changes; all off under `prefers-reduced-motion`.

**Phone.** No sideways scroll at 320 and 390px. Every control has a ~40px hit area (invisible `::after` overlays inside the touch media query). Tags get extra gaps.

**Tags.** A hair of space between "#" and the name (`.hs{margin-right:.14em}`), everywhere.

## 5. State of the work (2026-12-03)

Done:
- Hugo site with the design above, en + zh, all page types, search, sort/filter, outline, themes. `hugo --gc` builds with no warnings. Checked with Playwright at 1280 and 390px (no horizontal scroll, no JS errors), both themes, both languages, alias redirects, 404.
- Delivered to Pinn's Mac at `/Users/pinn32/projects/personal-web` on 2026-11-16. Pinn may have edited it since; check before overwriting anything.

Import (`tools/import_quarto.py`): 54 pages from Quarto (en + zh × blogs 14, projects 6, tutorials 7). 32 are converted in full. It rewrites Quarto syntax into plain Markdown/HTML: callouts, collapses, figure divs and two-up layouts, `@fig-`/`@tbl-`/`@sec-` refs as numbered links, table captions, code titles, light/dark images. **Rerunning it overwrites `content/`**, so don't run it after hand edits to imported pages.

**Executable pages (Python/R, 22 = 11 × en/zh) use Quarto's frozen results; nothing is executed in this repo or on deploy.** The importer reads `_freeze/<lang>/<section>/<page>/index/execute-results/html.json` from the Quarto repo, so run `git lfs pull --include="_freeze/**"` there first (the PNGs are LFS pointers otherwise). Code becomes folded `<details class="fold">` (default from `code-fold`), stdout becomes `out` fences (`pre.out`), HTML outputs (DataFrames, Plotly, pyvis iframes) are wrapped in `div.outhtml`, figures go to `<page>/index_files/figure-html/`, citations and the reference list come from pandoc citeproc (`src/apa.csl`), math is rendered to MathML at build time. Python Plotly outputs call `require(["plotly"])`, which `_partials/libs/plotly-py.html` shims. Checked in Chromium (1280/390): all Plotly charts (Python and R), tables, images, stdout, references render; no JS errors.

Cross references: frozen pages are converted so `@fig-`, `@tbl-`, `@lst-`, `@sec-` resolve to numbered links (cell figures and tables from Python/R, listings with `lst-cap`, kable captions, linked images, multi-line captions); checked: 0 unresolved, numbers match captions, en and zh. Heading ids follow pandoc (Chinese titles keep their characters). Plotly figures are post-processed in the browser by `static/libs/plotly-fit.js` (wraps over-wide titles, grows margins so nothing is clipped). Printed output is `pre.out`, a separate bordered box below the code (same for Python and R); Chinese body text is left-aligned, not justified (justify made gaps around inline code).

Caveats: pyvis iframes (`sankey-and-network`) load vis-network from a CDN and the demo `blogs/fix-network-diagram` iframe expects `lib/bindings/utils.js` that the Quarto site does not have either (same as the live site; unverifiable in the container). The zh sankey tutorial carries a 9 MB GIF; compress it. `multivariate-plots` hot-links 10 images from clauswilke.com. `static/libs/plotly/plotly.min.js` is 4.5 MB (only loaded on pages with `libs`).

Known loose ends:
- 6 imported posts start with an inline `<style>` block copied from Quarto (e.g. `figcaption{text-align:center}`); they can be removed once checked.
- Root 404: copied from `public/en/404.html` in the deploy workflow.
- Giscus: the Quarto config has only `repo: Pinn32/pinn32.github.io` (no repo-id / category-id), so comments are left out rather than shown as a dead button.

## 6. What's left (rough order)

1. Pinn reviews the demo on the Mac and gives feedback.
2. Check parity page by page for the 22 frozen pages (§5): images, captions and numbering, tables, footnotes, outline, reading time, tags, descriptions. An automated parity check (counts of figures/tables/footnotes/headings per page, old vs new) was planned.
3. Decide where Tools and Media go (§7), then migrate them.
4. Change log page (the Quarto site syncs it from Notion with `scripts/sync-changelog.py`; see that repo's CLAUDE.md §8).
5. Deploy: done (root 404 and HTTPS enforced, 2026-12-03).
6. RSS per language, Open Graph tags, favicon, sitemap check.
7. Mirror the 10 hot-linked clauswilke.com images in `multivariate-plots`; remove leftover inline styles.

## 7. Open decisions (ask Pinn; don't decide alone)

- **Tools (5 pages) and Media:** the nav only has four items. Options offered: fold Tools into Projects (recommended), link both from the footer, or don't migrate.
- **Body font:** A Source Serif 4 (current), B Literata, C EB Garamond, D Newsreader. Chinese stays Noto Serif SC.
- **Comments:** keep Giscus (needs repo-id and category-id) or drop.
- **Repo (decided 2026-12-03):** new repo `Pinn32/personal-web`, served at `blog.mcp32.com`. Open: whether it later replaces `pinn32.github.io`.
- Whether tutorials stay a separate section.

## 8. Checking your work

- `hugo --gc` must build with zero WARN/ERROR lines.
- Look at home, a list page, a full post, a frozen Python/R page, about and 404, in **en and zh**, **light and dark**, at **1280px and 390px** (no sideways scroll; outline visible at ≥1120px only).
- After changing the heading hook, confirm the body numbers match the outline numbers (Hugo can render a page's content more than once; the hook stores each heading's number by id so repeats don't count twice).
- Keep JS working under both `/en/` and `/zh/`.

## 9. Gotchas

- Use `hugo.Sites` and `.Language.Label`; `.Site.Sites` and `languageName` are deprecated and print warnings.
- Aliases in front matter are language-relative (`/blogs/slug/`), Hugo prefixes the language.
- The outline is built after `.Content` from headings the render hook stored in `.Store`; call `.Content` before reading `.Store.Get "heads"`.
- The search index URL is derived from the site link in the header (`<lang>/index.json`); keep that link pointing at the language home.
- In a cloud container, the proxy blocks some hosts (blog.qiaomu.ai, emrah.ca, blog.scaglio.id, tw93.fun, cdn.mcp32.com), so R2 images look broken in screenshots there; they load on Pinn's machine.

**Outline rail (2026-12-03, from the demo).** From 1160px the post outline is a fixed Notion-style rail on the right: short bars at rest, full titles on hover (panel 224px, opens leftwards, never over the column), accent bar for the current section. Below 1160px it is the folded "contents" block. Do not put a transform on `main` (it would become the containing block of the fixed rail; the page fade is opacity only). Header: one row from 700px (site name, nav, tools), top padding 34px (22px on phones), bottom padding 12px so that, once stuck, the text sits optically centred between the top edge and the rule (the active underline sits about 13px above the rule). It is a sticky navbar (Pinn 2026-12-03): `.stuck` once scrolled (top padding 14px, 12px on phones; a matching margin-bottom keeps the flow height so content never jumps), `.hide` slides it up while scrolling down, any scroll up brings it back; once stuck the strong rule turns transparent and a 28px eased fade (`header::after`: solid --bg under an eased mask-image, so it cross-fades with body on theme change; header and fade use the same .25s as body, otherwise the bar flickers) blends the bar into the text below; it stays hidden for 0.8s after an in-page link jump so it never covers the target heading (site.js). Headings (2026-12-03, larger again): h1 2.6rem, h2 2.05rem, h3 1.6rem, h4 1.15em of the body; phones h1 2.1rem, h2 1.7rem, h3 1.4rem. Folded code (`details.fold`): language and copy sit on the right of the summary row (bar positioned absolutely), so there is one header row; plain code blocks keep their own bar. Output label (`pre.out::before`) is accent, bold.
