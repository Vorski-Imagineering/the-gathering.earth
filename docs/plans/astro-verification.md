# Astro migration: verification (2026-12-20)

How the new build (`npm run build` → `dist/`) was compared with the old site (the hand-written files
at the repository root, served as they were). Both sides were captured with
`calliope-vox/plugins/calliope-vox/tools/capture-pages.mjs` (Chrome, reduced motion, 1440×900 and
390×844) and compared with `compare-captures.mjs`. The page list is
[capture-pages.json](capture-pages.json). Screenshots are git-ignored; `docs/baseline/summary.json`
and `docs/baseline/text/` are committed.

## The three pages Astro builds

| Page | View | Height old → new | Pixels different | Same visible text |
|---|---|---|---|---|
| `/` | desktop, JS on | 16195 → 16195 px | 0 % | yes |
| `/` | mobile, JS on | 16856 → 16856 px | 0 % | yes |
| `/dna/` | desktop, JS on | 7762 → 7762 px | 0 % | yes |
| `/dna/` | mobile, JS on | 9344 → 9344 px | 0 % | yes |
| `/sitemap/` | desktop, JS on | 2221 → 2221 px | 0 % | yes |
| `/sitemap/` | mobile, JS on | 2746 → 2746 px | 0 % | yes |
| `/` | desktop / mobile, JS off | 12939 / 10537 px, same | 0 % | yes |
| `/dna/` | desktop / mobile, JS off | 5488 / 4524 px, same | 0 % | yes |
| `/sitemap/` | desktop / mobile, JS off | 2221 / 2746 px, same | 0 % | yes |

One deliberate markup change: the home page's first heading ("Why") is now an `<h1>` (it was an
`<h2>`; the home page had no `<h1>`). `.cv-title` sets every property, so nothing moved (0 % above).
`/dna/` already had its `<h1>`.

## The 20 archive pages (frozen Canva copies)

Not rebuilt: `scripts/copy-static.mjs` copies each folder into `dist/`. Checked file by file
(6,994 files, 617 MB): every file is byte-identical to its source except each archive page's
`index.html`, which differs only by the injected `<meta name="robots" content="noindex">` (draft) and,
on the three Portugal 2024 pages, the `hreflang` links. Screenshots: all 40 views have the same visible
text; pixel difference 0 % for 32 of them, at most 0.161 % for 7, and 3.345 % for
`archived-top-page` on mobile (a Canva intro animation caught at a different moment; the file is the
same). Canva pages scroll inside a container, so these screenshots cover the first screen only
(900 / 844 px); the text comparison covers the whole page.

## Checks

- `astro check`: 0 errors, 0 warnings, 0 hints (17 files).
- Shared site checker (`check-site.mjs`, calliope-vox v1) on the full `dist/` with the draft flag on:
  0 errors (29 pages read, none indexable, every link and asset resolves). With the draft flag off
  (built to see it, not committed) the three Astro pages pass every per-page check; the archive pages
  would not (no `<h1>`, no share tags), see the status file.
- `python3 scripts/css-to-tokens.py --check`, `python3 tokens.py check brand/tokens.json`: OK.
- `dist/` is 608 MiB in 7,036 files (GitHub Pages limit 1 GB).
- A sub-path build (`BASE_PATH=/the-gathering.earth`) prefixes Astro's own assets correctly.

## Not done

- No Lighthouse run (neither the baseline nor the new build): `lighthouse` is not installed here.
  The three pages load the same stylesheets and scripts as before (no React, no new scripts), and
  the pixel and height numbers above are identical, so no regression is expected; run it before the switch.
- The redirect pages (`/es/`, `/pt/`, ...) were checked in the built HTML (meta refresh, canonical,
  noindex), not clicked in a browser.
