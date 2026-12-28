# Astro migration: status (2026-12-28)

**Switched over on 2026-12-28**, because Canva was no longer paid for and the domain showed
Cloudflare error 1000. The Astro build is what GitHub Pages publishes at the-gathering.earth.
Still to do: the nine held pages, and the live Canva pages outside the sitemap that have no page
yet (see [plans/url-map.md](plans/url-map.md)). The notes below describe the state before the switch.

## What is done

- **Astro stack from the calliope-vox starter**, beside the old files (`astro.config.mjs`,
  `package.json`, `src/`, `scripts/`, `public/`). Static output, one folder per page, trailing
  slashes. `.nojekyll` is at the root and in `public/`.
- **Three pages ported, identical to the old ones**: `/` (home), `/dna/`, `/sitemap/`, plus a branded
  `404`. Same markup, same classes, same stylesheets (`style/`, `layout.css`, `site.css`,
  `dna/page.css`, imported as they are). The header, menu, footer and site map are now components
  reading `_layout/site.json` (so `scripts/build-layout.py` is no longer needed for them).
- **The 20 archive pages are not rebuilt.** They are frozen Canva copies with their own `_assets/`
  (5,468 files). `scripts/copy-static.mjs` copies an explicit list into `dist/` after the Astro build:
  the archive folders, `_shared/`, `images/`, `style/`, `brand/logos/`, `gatherings.js`.
- **Brand tokens**: `brand/tokens.json` in the calliope-vox contract, generated from the live
  stylesheets `style/tokens/*.css` by `scripts/css-to-tokens.py` (the stylesheets stay the source of
  truth; `tokens.py check` passes). The build turns it into `src/styles/tokens.css` for new code; the
  old pages still use the old CSS.
- **Head and structured data** from the starter's `Head.astro`: title, description, self canonical,
  Open Graph and Twitter tags with real 1200×630 share cards (`public/og/home.jpg`, `dna.jpg`),
  Organization and WebSite JSON-LD on the home page, `robots.txt`, `sitemap.xml`, `llms.txt`.
- **Draft kept**: `site.draft = true` in `src/site.config.ts` puts `noindex` on every Astro page
  and (in `dist/` only) on every archive page; `sitemap.xml` is a valid empty list.
- **Forwards**: `/es/`, `/pt/`, `/choose-camp/`, `/eternalforest/`, `/regenaissancecamp/`,
  `/gatherers-guide/` are Astro redirect pages (meta refresh, noindex, canonical to the archive page),
  the same targets the old stub files had.
- **es / pt / hreflang**: the three Portugal 2024 pages (English, Portuguese, Spanish) get
  `hreflang` `en`, `pt`, `es` and `x-default` links in `dist/` (the source files stay frozen).
- **URL map**: [plans/url-map.md](plans/url-map.md) (and `.json`), made by `python3 scripts/url-map.py`
  from the 33 addresses of the live Canva sitemap (read 2026-12-20, kept in
  [plans/canva-sitemap-2026-12-20.txt](plans/canva-sitemap-2026-12-20.txt)) and the inventory.
- **CI**: `.github/workflows/quality.yml` calls calliope-vox `astro-quality.yml@v1` on pull requests
  (`astro check`, the full build, the shared site checker, then `copy-static --verify`, `url-map --check`,
  `css-to-tokens --check`). `.github/workflows/deploy.yml` calls `astro-deploy.yml@v1` but is **held**:
  no `push` trigger, and the job only runs when the repository variable `PAGES_FROM_ACTIONS` is `true`.
- `AGENTS.md` (which `CLAUDE.md` links to) has a new section on the Astro workflow.

## Parity numbers

Full table in [plans/astro-verification.md](plans/astro-verification.md).

- `/`, `/dna/`, `/sitemap/`: same visible text, same page height, **0 % of pixels different**, on
  desktop (1440) and mobile (390), with JavaScript on and off.
- 20 archive pages: every file byte-identical to its source except `index.html` (only the injected
  `noindex` and, on three pages, `hreflang`). Screenshots: same text on all 40 views; 0 % different on
  32, at most 0.161 % on 7, 3.345 % on `archived-top-page` mobile (Canva intro animation).
- `astro check`: 0 errors, 0 warnings, 0 hints. Shared checker on the full `dist/`: 0 errors.
- `dist/` is 608 MiB in 7,036 files (Pages limit 1 GB).

## Open problems

1. **9 of the 33 Canva sitemap addresses are still without a page** (held back, list and reasons
   below). Six more were built in the second round (below). The menu and footer links to the held
   ones (`czechia/`, `brand/`, `mexico/`) stay full `https://the-gathering.earth/...` addresses, so they
   work while Canva serves the domain and break (404) the moment the domain points here. **Do not
   move the domain before a decision on the nine** (release them, or forward them). Built pages are
   listed in `BUILT_PAGES` in `src/lib/layout.ts`; their links are relative. The 21 Canva pages
   outside the sitemap are listed in the URL map too.
2. **Archive pages and the draft flag.** The archive pages are Canva pages with no `<h1>`, no share
   tags and no canonical. While the site is a draft they are `noindex` and the checker passes. When
   `draft` is turned off they become indexable and the shared checker will fail on them. Decide then:
   keep them indexed (they are 15 of the 33 sitemap addresses, so they carry the old search standing)
   and give the checker an archive exemption in calliope-vox, or keep them `noindex`. The
   `sitemap.xml` does not list them yet either.
3. **Canva's terms**: the archive keeps Canva's runtime JavaScript running on our host. The
   migration README says to check that Canva's terms allow it before going live (decided 2026-12-11 to
   keep mirroring); not checked here.
4. **No Lighthouse run** (see the verification file), and the redirect pages were checked in HTML, not clicked in a
   browser.
5. **Home page `<h1>`**: the first heading was changed from `<h2>` to `<h1>` (no visual change).
   `og:description` is kept as the old pages had it (shorter than the meta description).
6. **Not published any more** (a change in what Pages serves, because `dist/` holds only the list in
   `scripts/copy-static.mjs`): `home-figma.html` (the designer's alternative home page, still in the
   repository for the team to choose; port it with the same converter if it wins),
   `brand/instagram/` (gallery and card templates), `Documents/`, `Research/`, `Transcripts/`,
   `.imagineering/`, `Dashboard.html` and the other repository files. Today Pages publishes the whole
   repository, so this is a narrowing; say if anything in the list should stay public.
7. **Old files to delete after the switch** (not before: they are the rollback): root `index.html`,
   `dna/`, `sitemap/` pages, the six stub folders, `scripts/build-layout.py`, `scripts/check-site.py`
   (check what it still does), `_layout/` stays (the site reads it).
8. The mirrors' photos were not re-encoded as WebP (the plan in `Documents/website-migration/README.md`);
   the build is 608 MiB, inside the 1 GB limit, with room for the Mexico pages only if they stay small.
9. Not done from the calliope-vox handover: Dependabot for tag bumps; `og:image:alt` is set on the
   two pages that have a card. The Imagineering plugin and the project's pre-commit hook are older
   than the installed plugin (a session-start note); not upgraded here.

## Second round: the 15 sitemap addresses without a page (2026-12-21)

Source: the live public Canva pages, read with `scripts/read-live.mjs` (text, order, sizes, links,
pictures), turned into pages by `scripts/port-live.py`, and checked with `scripts/check-live-text.mjs`.
Text is ported word for word; nothing was rewritten. Pictures are used only when they match (by image
hash) one of our own curated copies in `images/pages/`; the other live pictures are left out because
they may be Canva stock we may not use. `alt` is empty on all of them: **alt text still has to be
written**. The layout is faithful in content and order, not pixel for pixel (Canva positions every
line by hand; the new pages use one column or an automatic grid).

**Built (6), in `src/pages/`:** `podcasts/`, `nft/`, `portugal/` (English) + `portugal-pt/`
(Portuguese; the pair carries `hreflang` en / pt / x-default), `host-invite/`, `partner/`.
Parity against live: every live paragraph is in the page and the page has no other paragraph
(`check-live-text.mjs`: 0 missing, 0 extra; 16, 73, 172, 152, 119 and 110 paragraphs).
`astro check` 0 errors / 0 warnings / 0 hints; shared checker 0 errors (draft on); with the draft flag
off the only errors are still the six redirect pages whose targets are not in the Astro-only build.
Menu and footer links to these pages are now relative. The site map page gets one new group,
"Other pages" (the nft page, which is in no menu); it is kept out of the footer. So the site map page
differs from the old one on purpose (text and height).

**Stale facts copied faithfully (decide, then change the text):** `nft` still speaks of September 2026;
`portugal-pt` says "Setembro 2027" where `portugal` says 10 to 16 May 2027; the live meta descriptions
were stale, so descriptions were written from the page text.

**Held back (9), generated into `docs/held/` (git-ignored), not in the build:**

| Address | Why held |
|---|---|
| `/czechia`, `/mexico`, `/mexico-esp`, `/que-es-the-gathering-mx`, `/portugal-camp-landing` | print an organisation role email address; the repository guard refuses it, and allowing it is Victor's decision (the 2026-12-11 allowance covers only the archive copies) |
| `/invitacion-camp-leaders` | the same, and an invitation that may not be meant to be public |
| `/tgp26-crowdfunding` | the same, plus a Canva embed; a past crowdfunding |
| `/brand` | Canva edit links and MEGA / Drive folder links with sharing keys; stays off until the team decides it is public |
| `/partnership-camp-invitation-template` | a template; the inventory says it probably should not be public |

Release path for the first group: Victor says yes, the four role addresses go into
`.imagineering/guard-allow.txt`, then `python3 scripts/port-live.py <page> ...`, add the paths to
`BUILT_PAGES` and `src/lib/routes.ts`, rebuild, run `check-live-text.mjs`. The URL map
(`docs/plans/url-map.md`) lists all 33 addresses: 9 built, 15 archive, 9 held, none unmapped, none dropped.

## Going live: what Victor must do

Nothing below has been done. In this order:

1. **Rebuild the active pages first** (open problem 1), or decide to move the domain with those
   addresses forwarded elsewhere. This is the one blocker that is not mechanical.
2. **Review and push.** Run the `public-review` skill on the branch diff (it was run on this one; result below), then push the branch and open a pull request. The
   quality workflow runs on it; merge when green. **This repository is public**: a push to `main` is
   live on the old Pages site a minute later, but the old files are untouched, so nothing visible changes.
3. **Choose the archive indexing** (open problem 2) and check Canva's terms (open problem 3).
4. **Preview before the domain (optional).** Build with `BASE_PATH=/the-gathering.earth` and
   `SITE_URL=https://vorski-imagineering.github.io` to see the site at the github.io address.
5. **Switch Pages to Actions** (the Pages source). After the merge:

   ```bash
   gh api -X PUT repos/Vorski-Imagineering/the-gathering.earth/pages -f build_type=workflow
   gh variable set PAGES_FROM_ACTIONS --body true --repo Vorski-Imagineering/the-gathering.earth
   gh workflow run deploy.yml --repo Vorski-Imagineering/the-gathering.earth
   ```

   Then add the `push` trigger back in `deploy.yml`. Until the custom domain is set (step 6) the
   site would sit under `/the-gathering.earth/`, where Astro's own assets need the `BASE_PATH` build
   (step 4); so do steps 5 and 6 together.
6. **Move the domain from Canva** (as in `AGENTS.md`): add `public/CNAME` containing
   `the-gathering.earth`; set `cname: true` in both workflows; in Cloudflare point the apex and `www`
   at GitHub Pages (DNS is in the Vorski.com Cloudflare account; subdomains `invite.`, `view.`, `app.`,
   `cfa.` stay as they are); set the custom domain in the Pages settings and enforce HTTPS; set
   `draft: false` in `src/site.config.ts` (this removes the `noindex` from the pages, the archive pages
   and lists the pages in `sitemap.xml`).
7. **Check live**: every address in the URL map answers 200 with real HTML, one `<h1>`, a self canonical
   and the right share card; `robots.txt`, `sitemap.xml`, `llms.txt` 200; an unknown path gives the
   branded 404 with status 404; the six forwards in a browser; capture and compare against
   `docs/baseline` on the live origin.
8. **Rollback**:

   ```bash
   gh api -X PUT repos/Vorski-Imagineering/the-gathering.earth/pages -f build_type=legacy -f 'source[branch]=main' -f 'source[path]=/'
   ```

   and point DNS back at Canva (A record `103.169.142.0`) if the domain had moved. The old files are
   still on `main`, which is why they stay until the new site has been live for a while.

## public-review result (2026-12-20, `main..HEAD`, one commit, 47 files)

- `holon guard scan-all`: 0 possible sensitive items. `guard scan-text` on the diff: clean.
- Own greps over the added lines (addresses, phone numbers, keys, Drive/Docs/Canva share links):
  only false positives (the words "token" and `id-token` in workflow permissions).
- The photo share cards (`public/og/*.jpg`) are crops of two images already on the home and DNA pages;
  no GPS data. The committed baseline text is that of the three Astro pages only (the archive pages'
  text quotes contact details the old pages show, so it is git-ignored). The Cloudflare and DNS facts in
  these notes are the ones already in `Documents/website-migration/README.md`.
- Verdict: **clean, nothing to remove or reword.** The person's yes is still needed before any push.

## public-review result, second round (2026-12-21, commit 58e23d3)

`guard scan-all`: 0 items. `guard scan-text` on the staged diff: clean. Greps of the new pages for
emails, phone numbers and MEGA / Drive / Docs / Canva links: none (the public OpenSea and Discord links
on the nft page are intended). The held pages are in `docs/held/` and `docs/live/`, both git-ignored.
Nothing was pushed.
