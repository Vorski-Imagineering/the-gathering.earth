# Website migration: the-gathering.earth off Canva

Taking Canva out from behind the-gathering.earth and putting our own site in its place, at the same address. Old pages are kept exactly as
they are (a frozen copy); the pages we still use are rewritten so we can keep them up to date.
Every URL stays the same.

- Audit date: 2026-12-11 (Victor Vorski, with Claude)
- Page list: [inventory.csv](inventory.csv), one row per path with the proposed treatment

## What is there now (audit, 11 Dec 2026)

**Hosting.** The apex `the-gathering.earth` points at Canva (A record `103.169.142.0`). DNS is on
Cloudflare, in the Vorski.com Cloudflare account (not the one Claude's Cloudflare connector
could see at the audit).
`www` redirects to the apex. The subdomains are **not** Canva and are unaffected by the move:
`invite.`, `view.` and `app.` (our own apps, behind Cloudflare) and `cfa.` (Firebase,
`connect-for-action.web.app`).

**Pages.** 54 live Canva pages, each its own Canva design published at a path. Canva's
**Settings → Web domains → the-gathering.earth** lists them all; every one returns 200. Only 33
are in `sitemap.xml`, so the sitemap is not a complete list.

**Decided 28 December 2026.** Portugal 2026 and 2027 have their own website. Those pages are kept, unpublished, in
[`archive/`](../../archive/README.md), and their addresses forward to https://gatheringoftribes.world/. `/czechia`, `/brand` and
`/glamping-guide` are built. The table below is the state before that.

| Group | Count | Pages |
|---|---|---|
| Active: rewrite and maintain | 10 | `/`, `/portugal`, `/portugal-pt`, `/czechia`, `/dna`, `/host-invite`, `/partner`, `/brand`, `/podcasts`, `/sitemap` |
| To decide | 24 | Portugal 2027 helpers (`/glamping-guide`, `/portugal-camp-landing` and its PT twin, `/collaborator-webpage-portugal`, `/tgp27-collaborator-roles`, four `/tgp26-role-*` pages); Portugal 2026 (`/nft`, `/tgp26-crowdfunding`); Mexico 2026 (8 pages); `/czechia-pop-up`; `/summit` (a Coherence page); a template; two pages that look published by mistake (`/mexico-website-v3-esp-draft` and an unedited Canva template) |
| Historical: archive as-is | 20 | all `/2024-*` (8), `/archived-top-page`, `/live-the-gathering-website-rebrand-2025`, the three Coherence 2025 pages, `/connect-for-action`, `/guatemala`, `/guatemala-esp`, `/czechia-2025-choose-camp`, `/czechia2025-coherence-studio`, `/fifth-fire-pilgrimage-2025`, `/grandmother-circle-san-marcos` |

**Gone.** Six paths that the Wayback Machine saw in 2024 now return 404: `/choose-camp`,
`/gatherers-guide` (was password-protected), `/es`, `/pt`, `/eternalforest`,
`/regenaissancecamp`. Five live 2024 pages still link to `/choose-camp`.

**Broken links on live pages.** `/choose-camp`, `/partner-invitation`, `/portugal-tickets`,
`/tgp26-collaborator-roles`, and `mexico-invite.the-gathering.earth` (no DNS).

**A lapsed domain.** `gatheringoftribes.earth` now redirects to an unrelated meme site, and
`2024.gatheringoftribes.earth` / `invite.gatheringoftribes.earth` no longer resolve. The 2024 pages
link there about 30 times. The archived copies should point those links at our own archive (or
drop them) rather than at a domain someone else now holds.

**How Canva pages are built.** The HTML Canva serves has almost no text in it: the words, layout
and images live in a JSON blob that Canva's JavaScript renders in the browser. Each page also pulls
150–400 files from its own `_assets/` folder (fonts, images, media, video); about 5,500 files across
the site. So "scrape the HTML" means one of:

1. **Mirror** each page with its `_assets/` and Canva's scripts, served from our host. Pixel-identical,
   but it keeps Canva's code running and must be tested offline.
2. **Render and freeze**: open each page in a headless browser, save the rendered DOM with its
   assets as static HTML. Plain HTML that will last; animations and some interactions may be lost.

No page uses a Canva form. `/sitemap` and `/tgp26-crowdfunding` embed other pages through
`canva-embed.com` iframes, which will need replacing.

## What Canva says (11 Dec 2026)

The list of 54 comes from Canva's Web domains page for the-gathering.earth; each row in the
inventory carries the Canva design ID where the connector found it. Canva also shows the domain
with three records connected: a TXT verification record and two A records (`@` and `www`) to
`103.169.142.0`. These are what change at the switch.

Two broken links have designs behind them: `/tgp26-collaborator-roles` should go to
`/tgp27-collaborator-roles`, where the page now lives; `/portugal-tickets` belongs to "(ARCHIVED)
The Gathering Portugal 2027 Ticketing Page", which is no longer published.

Two Canva designs are templates other gatherings use for their own sites ("Local Gathering
Website Template" and "CAMP ONBOARDING - The Gathering Website Template"). The new site may need a
template of its own to replace them.

## Pilot: keeping old pages (11 Dec 2026)

Tried both methods on `/2024-portugal` and `/guatemala`, served from this computer.

**Mirror (chosen).** Download the page and every file Canva serves for it, at the same paths,
and serve them as plain files. Both pages look and behave like the live site, on desktop and on a
phone (Canva's phone layout still switches in). After three rounds of fixes to the script, every
request returned 200 and nothing went to Canva or any other outside address. What the script has
to collect, beyond the files the page names:
- code and style files that Canva's runtime loads on demand, named inside the runtime;
- fonts named inside stylesheets, and one WebAssembly file;
- an empty `/_online` file at the site root, which Canva's code checks to see if it is online.

The page also tries to send error reports to `/_api/errors`; on our host that fails quietly.

**Render and freeze (rejected).** Rendering each page in headless Chrome and saving it without
scripts lost the fonts (Canva loads them from code), broke the layout, and left 25–35 images per
page empty (Canva draws them in the browser as temporary `blob:` images). Fixable only with much
more work, and it would still lose the phone layout.

**Size.** The two pages came to 660 and 836 files, 83 MB and 185 MB, and share only about 20 MB.
The 54 pages will likely come to several GB and tens of thousands of files. That is too big for a
Git repository and above GitHub Pages' 1 GB site limit (the 20 historical pages alone came to
1.7 GB and about 11,900 files), so the archive's files need a home outside this repository, served
at the same paths: for example Cloudflare R2 behind a Worker that sends archive paths there and
everything else to GitHub Pages. To decide.

**One question.** Mirroring keeps Canva's own JavaScript running on our host. Check that Canva's
terms allow that for our own published designs before going live; if not, the archive needs the
harder freeze route. Decided 11 Dec 2026 (Victor): keep mirroring the archive.

**Which Canva code we carry (11 Dec 2026).** Only the 20 archived pages carry it: 3,871 `.js`
files (132 MB), each page's own copy of Canva's site runtime (its loader, a `vendor.js`, a
`strings.js` and 150–200 code chunks) and two WebAssembly files, in each page's `_assets/`. It
draws the page from the design data saved beside it and calls nothing outside our host. The new
pages use none of it: the home page loads only our own `gatherings.js` and `style/hex.js`, and the
test plan checks that every active page stays that way.

## Size (inventory, 11 Dec 2026)

The repository's published files come to 995 MB in 7,013 files, against GitHub Pages' 1 GB limit
(and 837 MB more of Git history, which Pages does not count).

| What | MB | Files |
|---|---|---|
| PNG images | 725 | 1,220 |
| Canva's JavaScript (archive only) | 132 | 3,871 |
| JPEG images | 90 | 321 |
| Fonts, CSS, audio, video, WebAssembly, HTML | ~45 | ~1,600 |

**Why so big:** Canva saves photos as full-size PNG files, a format meant for graphics. A 2048 ×
2048 photo is 7.3 MB as PNG and 0.7 MB as WebP at the same size, with no visible loss. The biggest
pages are `/guatemala` (154 MB) and `/website-coherence-2025-mvp-website` (108 MB), plus 317 MB
shared between pages in `/_shared/`.

**What we do:** re-encode the archive's photos (PNG without transparency) as WebP under their
own file names, so Canva's runtime still finds them, then check each page renders as before.
Expected: the site drops to about 300 MB, inside GitHub Pages with room for the Mexico pages, so
no second host is needed. The untouched full mirror (`website-archive/`, 1.7 GB) needs a backup
place (MEGA is over quota); the photos' originals already live in MEGA, so the Canva originals are
not downloaded. MEGA cannot serve a website, so it is not the host. If WebP
under a `.png` name fails in a browser, fall back to Cloudflare R2 for the archive.

## Checklist

Tick a box when it is done (`- [x]`). The steps are explained under "The plan" below; the pages
are listed in [inventory.csv](inventory.csv).

**0. Back up from Canva**
- [x] Confirm the list of pages (54 published, in the inventory)
- [x] Images out of Canva, first round (LDA Drive, `Website/Canva images/`)
- [x] The active pages' images in this repository, web size: [`images/pages/`](../../images/pages/)
      (177 images, 27 MB, WebP at most 2400 px wide; `index.csv` gives each one's page and Canva ID;
      the 10 Canva library images are left out and need replacing)
- [ ] Back up the full archive mirror (where: Victor decides, MEGA is over quota; the Canva
      originals are not needed, the photos' originals are in MEGA)
- [x] Download each design in the inventory as a backup

**1. Decide**
- [x] Answer the questions for the team (below) and settle the 24 `decide` rows in the inventory

**2. Historical pages (archive)**
- [x] Mirror the 20 live historical pages and check each renders complete
- [x] Put them in this repository at their own paths, de-duplicated (`/_shared/`)
- [x] Check them on GitHub Pages (Victor: "the historical pages are good now", 11 Dec 2026)
- [x] Fix the links to lapsed domains
- [x] Restore the six Wayback-only pages where the captures are complete (none was complete:
      all six are now small `noindex` redirect pages to the closest archived page)
- [x] Add the small "archive" banner linking to the home page
- [x] Re-encode the archive's photos as WebP (see "Size") and check every page again

**3. Active pages (rewrite in the brand)**
- [x] The hexagon kit and the photo frames, for every page (`style/`, `hexagons` skill)
- [ ] `/` home page (Victor): copied from the Canva design, wording word for word; still to check side by
      side: programme and host, the typos copied from Canva, the phone layout
- [x] `/dna`: built 11 Dec 2026 (pilot of the `rebuild-page` skill, Claude with Victor); Wasay
      does the final side-by-side check
- [x] `/host-invite`
- [x] `/partner`
- [x] `/podcasts`
- [x] `/czechia`
- [x] `/portugal` and `/portugal-pt`: not rebuilt, Portugal has its own website
- [x] `/brand`: public, with its links (was: decide first whether it is public; the repository's `brand/` folder holds the
      brand kit at that path today)
- [x] `/sitemap`: real navigation instead of iframes (`sitemap/index.html`, built from `_layout/site.json`)
- [x] One shared header, menu and footer for every page: `_layout/site.json` holds the menu, the
      footer links and the site map; `python3 scripts/build-layout.py` writes them into every page
      between `<!-- site-header -->`, `<!-- site-footer -->` and `<!-- site-map -->` markers, as plain
      HTML with links relative to the page (they work on github.io and on the domain); styles in
      `layout.css`. A new page gets the markers and is added to `site.json`. On phones and tablets
      the menu opens from a Menu button, and "Invitation to host" is inside it
- [x] Make the site easy for agents to read and to find everything in: `llms.txt` at the root
      (what The Gathering is, every page with one line, where the facts are), schema.org JSON-LD
      on each page (Organization on the home page, Event for each gathering with dates, place and
      tickets), `sitemap.xml` and a `pages.json` made from `site.json`, and every fact (dates,
      places, prices, how to take part, contacts) in the page's text, never only in an image
- [x] A country-page template that replaces Canva's two website templates for local gatherings
- [ ] Every active page passes the [test plan](test-plan.md)

**4. Keep every URL**
- [x] `/path` and `/path/` both work
- [x] Redirects for the three broken links (`/partner-invitation`, `/portugal-tickets`,
      `/tgp26-collaborator-roles` → `/tgp27-collaborator-roles`) and anything retired
- [x] A script checks every path in the inventory, and every link on the old site, against the
      new site

**5. Switch**
- [ ] Check the preview (GitHub Pages) page by page against Canva
- [ ] Lower the DNS TTL a day ahead
- [ ] `CNAME` file, Cloudflare DNS for the apex and `www`, custom domain and HTTPS in Pages
- [ ] Remove the `noindex` lines
- [ ] Keep the Canva sites published (unlisted) for a month, then unpublish

**6. After**
- [ ] `sitemap.xml` (it makes itself) submitted to Google Search Console
- [ ] Watch for 404s for a few weeks

## The plan

**0. Back up from Canva.** Download each design in the inventory as a backup before anything is
unpublished. (The page list is confirmed: done 11 Dec 2026.)

**1. Decide the open rows** in the inventory (see Questions below). The site stays exactly where
it is: same domain, same paths. Only what answers behind `the-gathering.earth` changes, from
Canva to our own files. The site lives in this repository (Vorski-Imagineering/the-gathering.earth),
served by GitHub Pages; at the switch, a `CNAME` file and a Cloudflare DNS change point the domain here.

**2. Archive the historical pages** by mirroring them (the pilot's choice, below): run
[`scripts/mirror.py`](scripts/mirror.py) on each, keep each page at its own path with its
`_assets/` folder, and add an empty `/_online` file at the site root. Then fix the lapsed-domain
links, restore the six Wayback-only pages where the captures are complete, and add a small,
consistent "archive" banner linking to the home page.

*Done 11 Dec 2026 for the 20 historical pages that are still live:* all 20 mirrored (1.7 GB,
about 11,900 files) to `~/Holons/The Gathering/website-archive/site/`, outside the repository,
with `mirror-log.txt` and `verify-log.txt` beside it. Each page was then opened in a headless
browser from a local server: all 20 render with no missing files and no calls to Canva. Checked
by eye: `/connect-for-action`, `/fifth-fire-pilgrimage-2025`, `/coherence-mvp`,
`/archived-top-page`. Files Canva itself no longer serves (a few old scripts and right-to-left
stylesheets) are the only gaps, and the pages don't need them. `/connect-for-action` is an older
Canva page with its files beside `index.html` instead of in `_assets/`; the script handles both.
No single file is over 20 MB. Still to do in this step: the lapsed-domain links, the Wayback
pages and the banner.

**3. Rewrite the active pages** as plain, maintainable HTML (or a small static-site generator) in
The Gathering's brand ([`brand/README.md`](../../brand/README.md) and the style kit in
[`style/`](../../style/README.md), both in this repository): one shared layout, header and footer, real
navigation in place of `/sitemap`'s iframes, English and Portuguese versions side by side. Content
is taken from the live pages; images are downloaded once and kept in the repository.

**4. Keep every URL.** Serve `/path` and `/path/` the same, with a redirects file for the four
broken links (for example `/choose-camp` to the 2024 camp page) and for anything we retire. A
script checks every path in the inventory, plus every link found on the old site, against the new
site before the switch.

**5. Switch.** Deploy to a preview address and check it page by page against Canva. Lower the DNS
TTL a day ahead, then point the apex and `www` at the new host. The subdomains stay as they are.
Keep the Canva sites published (unlisted) for a month as a fallback, then unpublish.

**6. After.** Generate `sitemap.xml` from the inventory, submit it to Google Search Console, and
watch 404s for a few weeks.

## Questions for the team

1. **Mexico 2026**: is it over? If so, the eight Mexico pages become archive.
   *Answered 28 Dec 2026:* over; the addresses forward to the home page.
2. **Portugal 2026 pages** (`/nft`, `/tgp26-crowdfunding`, `/portugal-camp-landing`): still in
   use by pre-sale buyers or partners now that Portugal is 10–16 May 2027?
   *Answered 28 Dec 2026:* Portugal has its own website; the addresses forward there.
3. **`/glamping-guide`**: still current for 2027?
   *Answered 28 Dec 2026:* it was for 2024; in the archive.
4. **`/partnership-camp-invitation-template`** and **`/brand`**: should they be public at all?
   And the two that look published by mistake (`/mexico-website-v3-esp-draft` and
   `/brand-agency-portfolio-website-in-white-black-sleek-monochrome-style`): drop them?
   *Answered 28 Dec 2026:* `/brand` is public; the other three forward to the home page.
5. **Portugal 2027 helpers**: the collaborator pages and the four `/tgp26-role-*` pages, kept
   and rewritten, or archived?
   *Answered 28 Dec 2026:* archived, unpublished; the addresses forward to Portugal's website.
6. **`/summit`**: a Coherence Company page; does it belong on coherence.tv instead?
   *Answered 28 Dec 2026:* yes, it forwards there.
7. **Cloudflare**: which account holds the `the-gathering.earth` zone, and who can change it?
   *Answered 11 Dec 2026 (Victor):* the Vorski.com Cloudflare account.
8. **Editing**: who updates the new site day to day, and do they need something easier than
   editing HTML in GitHub?
   *Answered 29 Dec 2026:* Wasay and Zainab, with Victor when needed; with Claude and the `site-page` skill.
9. **Templates for local gatherings**: Canva has two designs other gatherings copy to make their
   own page ("Local Gathering Website Template" and "CAMP ONBOARDING - The Gathering Website
   Template"); that is how `/czechia` and `/mexico` were made. Once we leave Canva, what does a new
   gathering or camp start from? Proposed: a country-page template in this site, made from the
   rewritten `/czechia` and `/portugal`. Who makes a new gathering's page, and do they need to do
   it without help?
   *Built 29 Dec 2026:* one facts file makes the page, see [the how-to](../../gatherings/README.md).

## Log

- 2026-12-11: Moved here from The Gathering Global repository, with the first draft of the home
  page (`index.html`, built on the brand's style kit). All 20 historical pages mirrored on Victor's
  computer, outside the repository (1.7 GB).
- 2026-12-11: Audit of the live site (sitemap, every page, links, subdomains, DNS, Wayback
  Machine). Raw crawl kept outside the repository.
- 2026-12-11: Canva connected; live pages matched to their designs (design IDs in the inventory).
- 2026-12-11: Pilot of the two archive methods on /2024-portugal and /guatemala: mirroring
  works; script in scripts/mirror.py; copies kept outside the repository.
- 2026-12-11: Read Canva's Web domains page: 54 published pages, 21 of them missing from the
  sitemap. Inventory updated.
- 2026-12-11: Images out of Canva, first round, saved in the LDA Drive under
  `Website/Canva images/` (photos of people stay out of this repository):
  - `active pages/`: the 401 images the 10 active pages use, one folder per page, taken from
    the live site's `_assets/` (most are full size there), with `index.csv` (Canva ID, ours or
    Canva library, web and original size). 52 are noticeably larger in Canva. Canva library
    images are prefixed `STOCK-`: they can't be used outside Canva and need replacing.
  - `squiggles/` (17) and `rebranded assets/` (squiggles 23, icons 11, DNA icons 6, the
    background, 4 loose images): originals downloaded from Canva's Uploads folders.
  - The Canva connector lists images but only gives 200 px previews; originals come from
    Canva's own Download in the browser.
- 2026-12-11: Mirrored all 20 live historical pages (1.7 GB) to a folder outside the
  repository and checked each renders complete; mirror.py now handles Canva's older page layout
  and retries timeouts.
- 2026-12-11: The image frames (the wavy masks round photos) rebuilt in plain CSS from Canva's
  "Mask 1" and "Mask 2" designs: shapes and usage in [frames/](frames/README.md); the demo and
  the Canva originals in the LDA Drive under `Website/Canva images/frames/`.
- 2026-12-11: The 20 historical pages put into this repository at their own paths, viewable at
  https://vorski-imagineering.github.io/the-gathering.earth/<path>/. `scripts/prepare-archive.py`
  makes their paths relative (so they work under github.io and on the domain);
  `scripts/dedupe-archive.py` keeps each picture, font or video used by several pages once, in
  `/_shared/`, found by SHA-256 of the content as Rao's librarian does, and updates Canva's
  integrity checksums. 1.7 GB became 950 MB; all 20 pages render as before.
- 2026-12-11: Image catalogue of every Canva image (2,212 uploads plus every image the live
  pages use; 2,638 rows): source (our upload, our team, Canva library, no access), original and
  website size, the pages that use it, and a blank `keep` column. It names private uploads, so it
  lives in the LDA Drive, not here: `Website/Canva images/catalogue/` (`images.csv` and
  `contact-sheet.html`: tick images, copy their IDs, hand the list over for download). How to
  export more: the `canva-images` skill.
- 2026-12-11: Review of the plan. The Cloudflare zone is in the Vorski.com account. Size
  inventory (995 MB, mostly photos Canva saves as PNG) and the plan to re-encode them as WebP;
  MEGA for the backup, not the host. Which Canva code the archive carries, and that the new pages
  use none. The active pages' images brought into the repository (`images/pages/`, 27 MB from
  273 MB). A [test plan](test-plan.md) for the active pages, with who checks what.
- 2026-12-11: The shared header, menu and footer, and `/sitemap/` as plain links, all built from
  `_layout/site.json` by `scripts/build-layout.py`; the home page uses them. Checked at 1440,
  768 and 375 px. Wasay leads the website work; Victor finishes the home page. New action: make
  the site easy for agents to read.
- 2026-12-11: What Canva serves compared with the uploads: the upload's own format, capped at
  about 2400 px on the long edge (288 of our images in the archive checked). The heavy PNGs are
  PNG uploads (screenshots, AI renders, pasted images), not JPEGs turned into PNG; only 5
  WebP/AVIF uploads were re-encoded. The mirror lost resolution only on images over 2400 px. The
  bulk download of the Canva originals is dropped: the photos' originals live in MEGA. The archive
  mirror's copy to MEGA failed (over quota, nothing uploaded); where it goes is Victor's to-do.
  New to-do: plan an image-finding skill, an index of our photos in MEGA built the way Rao's
  librarian does it (local quality score, Claude descriptions, search, contact sheet).
- 2026-12-11: Archive finished, with Claude. Photos re-encoded: 262 opaque PNGs over 300 KB
  became WebP under their own names (410 MB to 32 MB; PNGs with transparency left alone), so the
  site's published files went from 975 MB to 597 MB. 67 links to `gatheringoftribes.earth` in the
  2024 pages' design data now point at our own pages on the-gathering.earth (full addresses:
  Canva's runtime drops relative links); the words on the pages are unchanged. The six gone paths
  have no complete Wayback capture (`/regenaissancecamp` came closest, two pictures short), so each
  is a `noindex` redirect page: `/choose-camp`, `/eternalforest`, `/regenaissancecamp` to
  `/2024-portugal-choose-camp/`, `/gatherers-guide` to `/2024-participants-guide/`, `/es` and
  `/pt` to the 2024 ES and PT pages. A 36 px archive bar on every archived page links to today's
  site. All 20 pages checked in headless Chromium (desktop and phone) and WebKit: every file loads,
  nothing leaves our host. Scripts: `scripts/shrink-archive.py`, `fix-lapsed-links.py`,
  `add-archive-banner.py`, `check-archive.py`.
- 2026-12-11: The `rebuild-page` skill (`.claude/skills/rebuild-page/`) takes a person through
  rebuilding one Canva page, step by step, with checkpoints; every "Rebuild" action uses it.
  `scripts/compare-page.py <page>` puts the live Canva page and ours side by side at 1440 and
  390 px and lists every place the words differ (output in `.compare/`, ignored by Git). Tried on
  the home page: 19 differences, each a known choice.
- 2026-12-11: `/dna` rebuilt as the pilot of the `rebuild-page` skill (Claude, with Victor
  deciding): the home page's components with /dna's own words and look (black DNA ground, olive
  title, its own green paint behind Invitation to Host), Canva's "Our Vision" line, four typos
  fixed (incl. bi-annual -> biennial). Part A passes; Wasay does the final check (part B). The
  pilot added `scripts/canva-content.py` and section-by-section sheets to `compare-page.py`.
- 2026-12-29: `/partner`, `/podcasts` and `/host-invite` rebuilt from their Canva designs (the host video plays on
  our own page); `/dna` brought closer to Canva, and its torn edge fixed for Firefox on phones. The last three old
  addresses forward to the home page: no `decide` rows are left. All 21 archive pages opened at two sizes: they
  render; the contact addresses at the lapsed `gatheringoftribes.earth` now read "(address no longer in use)";
  `.gitattributes` keeps Git on Windows from changing their files, which left them blank there. Event data,
  `pages.json`, a fuller `llms.txt`, and the archive in `sitemap.xml`. `scripts/check-site.py` rewritten: it checks a
  built copy or the live site. A page for a new gathering from one facts file (`gatherings/`). The Canva designs
  exported (PDF and a picture of each page, 49 folders), kept outside this repository.
