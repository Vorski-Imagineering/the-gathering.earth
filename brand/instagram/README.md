# Instagram templates

Our Instagram posts, made here instead of in Canva. The templates are **METIS card-pack templates**: the same language (Django templates), the same folder layout (`templates/iris/cards/<pack>/`) and the same pieces as METIS's own "The Gathering" pack. A finished template can therefore move into METIS by copying files, once METIS can render carousels (see "Merging with METIS" below).

**[INDEX.md](INDEX.md)** lists every template, the header pattern each uses (standard, camp, cover lockup), the shared pieces and brand graphics behind it, and which carousels it is in, then the same the other way round. `index.py` writes it from the templates: run `python3 index.py` after adding or changing a template.

## Set up once

You need Python 3.10 or later. In this folder:

```bash
python3 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements.txt
```

```bash
.venv/bin/playwright install chromium
```

On Windows the two programs are `.venv\Scripts\pip` and `.venv\Scripts\playwright`. The `.venv` folder stays on your computer (Git ignores it). The fonts load from Google Fonts, so rendering needs a network connection.

## Make a post

```bash
python3 render.py posts/gathering-announcement-example.json
```

This writes one PNG per slide, 1080 × 1350, into `posts/gathering-announcement-example/`. `render.py` runs itself under `.venv` (or under METIS's environment, if METIS is checked out beside this repository).

To make a new post: copy one of the `*-example.json` files in `posts/`, change the words and point it at the photos, render, and look at the PNGs. The two carousels so far:

- **The Gathering announcement** (5 slides): `gathering-announcement-example.json`
- **A camp announcement** (6 slides): `camp-announcement-example.json`

## Photos: keep them in Drive

**This repository is public.** Photos of people and partners' logos never go in it. Keep them in The Gathering LDA Drive and name them in the post with `drive:` and their path inside the folder "✨ The Gathering LDA":

```json
{"card": "camp_leader", "photo": "drive:Canva migration/images/camp-leader.png"}
```

`render.py` finds the folder where Google Drive for desktop syncs it (on a Mac, `~/Library/CloudStorage/GoogleDrive-…/My Drive/`). If yours is elsewhere, set `TG_LDA_DRIVE` to the folder "✨ The Gathering LDA". Name a post that uses Drive photos `<something>-canva-images.json`, or any name, and add its output folder to `.gitignore`: renders with people in them must not be committed. The `posts/*-canva-images.json` posts rebuild the Canva originals with their own images, from `Canva migration/images`; the side-by-side comparisons with Canva are in `Canva migration/` on Drive.

## Cutting a person out of a photo

Some slides want the subject without its background (the camp leader, as in Canva). Add `"cutout": true` to the slide:

```json
{"card": "camp_leader", "photo": "drive:Canva migration/images/camp-leader.png", "cutout": true}
```

The first render cuts the photo out and saves `camp-leader-cutout.png` next to it in the Drive; later renders reuse it. Open the cut-out once to check it. To cut photos out by hand, or again with `--force`:

```bash
uv run cutout.py "drive:Canva migration/images/camp-leader.png"
```

`cutout.py` runs on Windows, macOS and Linux, on your own computer (nothing is uploaded). It uses [rembg](https://github.com/danielgatis/rembg) (MIT) with the BiRefNet model, then cleans the edge so no trace of the old background shows on our light pages. It needs [uv](https://docs.astral.sh/uv/getting-started/installation/) (one line to install), which brings its own Python and packages; the first run downloads the model, about 900 MB, into `~/.u2net`. Without uv: `pip install "rembg[cpu]" pillow numpy` in a Python 3.10–3.13 and `python cutout.py <photo>`. If a cut-out comes out badly (a busy background, hair against a similar colour), remove the background by hand in Canva or Preview on a Mac and save it as `<name>-cutout.png` in the same Drive folder; the render picks it up.

Brand graphics (washes, lockups, the country location renders) are not private and live in `templates/iris/cards/the-gathering/assets/`.

## The catalogue

[`catalogue.json`](catalogue.json) lists every **template** (its slides and their fields, size, Canva file, status, who has taken it, its example post) and every **component**, the shared pieces the templates are built from (lockup, header and their patterns, hexagon cells, photo slots, torn edges, washes, type). Which templates use a component is worked out from the files, not written by hand.

- **The gallery:** [`gallery/index.html`](gallery/index.html) shows all of it, with each template's example slides and a preview of each component. On GitHub Pages: `/brand/instagram/gallery/`.
- **Keep it current:** a new slide template or shared piece (a file starting with `_`) must be added to `catalogue.json`. `render.py` refuses to render until it is. `python3 catalogue.py check` says what is missing.
- **After a change:** render the example posts, then `python3 catalogue.py gallery`, and commit the gallery with them. Change a template's `status` (planned, building, matching, matched, in use) and `taken_by` as work moves.
- `python3 catalogue.py uses` lists, for each component, the slides that use it.

## What's where

| Path | What it is |
|---|---|
| `catalogue.json`, `catalogue.py`, `gallery/` | The catalogue of templates and components, its check, and the gallery page made from it |
| `compare.py` | Sets Canva's export beside our render, a row per slide (or one band at full size with `--zoom`); see the `canva-to-template` skill |
| `index.py`, `INDEX.md` | What uses what: templates, header patterns, shared pieces, brand graphics, carousels (generated) |
| `render.py` | Fills each slide's template and screenshots it, as METIS does |
| `cardtags.py` | Stand-ins for METIS's card tags (`brand_tokens`, `card_asset`, `card_wash`, `card_variant`) |
| `templates/iris/cards/_fit_script.html`, `_hex_defs.html` | **From METIS, unchanged**: shrink-to-fit for long text, and the brand's softened hexagon |
| `the-gathering/_base_card.html`, `pack.json`, `README.metis.md` | **From METIS, unchanged**: the pack's base card (grounds, ink plate, type, hex cells) and its notes |
| `the-gathering/tokens.css` | **From METIS**: `gathering/css/tokens/brand.css`, the brand tokens |
| `the-gathering/assets/` | **From METIS**: logotypes, the six ink washes, the torn-edge masks, the marks. **Ours**: `lockups/`, the official country lockups (Global, Portugal, Mexico, Czechia), trimmed |
| `the-gathering/_slide.html` | **Ours**: what every carousel slide shares (header band, accent colour, photo slots, torn edges, hexagons) |
| `the-gathering/announcement_cover.html` … `camps.html` | **Ours**: the five slides of the Gathering announcement carousel |
| `posts/` | Post files (`.json`) and their rendered slides |

## A post file

```json
{
  "pack": "the-gathering",
  "shared": {"country": "portugal", "country_name": "Portugal", "dates": "15–21 June", "year": "2027"},
  "slides": [
    {"card": "announcement_cover"},
    {"card": "venue", "title": "Quinta", "title_accent": "do Vale", "photo": "photos/venue.jpg"}
  ]
}
```

Every slide gets the `shared` fields plus its own. Fields named `photo`, `photos`, `logo` or `logos` are file paths relative to the post file. A missing photo shows as a labelled placeholder.

## The slides built so far

Gathering announcement carousel, from Canva "For METIS – Gathering Announcement Carousel" (`DAHdbETzLak`). The comparison with Canva, with the real photos, is `gathering-announcement-compare-with-canva.png` in `Canva migration/` on Drive (it shows people, so it is not kept here).

| # | Template | Fields |
|---|---|---|
| 1 | `announcement_cover` | (shared only) |
| 2 | `venue` | `title`, `title_accent`, `photo` |
| 3 | `venue_reasons` | `venue_name`, `town`, `reasons` (list), `photos` (3) |
| 4 | `event` | `city`, `event_name`, `date_line`, `photo`; `"accent": "olive"` |
| 5 | `camps` | `camp_count`, `theme_count`, `logos` (up to 14) |

Gathering announcement post (2 versions), from Canva "For METIS – Gathering Announcement Post" (`DAHdbFIFfX8`). Both slides share `_post_slide.html` (a dark band, the accent at 14% lightness, with the white lockup and DATES / YEAR). Only brand graphics are used, so its Canva wording needs no photos and the example post is also the Canva-matching post. Matched by Zainab on 21 Dec 2026.

| # | Template | Fields |
|---|---|---|
| 1 | `announcement_news` | `dates` (month), `year`, `title`, `body` (`**bold**`, blank line = paragraph); `"accent": "olive"` |
| 2 | `announcement_details` | `dates`, `year`, `title` (shown in capitals), `details` |

Camp announcement carousel, from Canva "For METIS – Camp Announcement Carousel" (`DAHdbPD5pm0`); `camp-announcement-compare-with-canva.png` in `Canva migration/` on Drive sets Canva beside ours. Slides 1–5 share `_camp_slide.html` (its own header: lockup further left, dates in the country colour, a country-tinted wash).

| # | Template | Fields |
|---|---|---|
| 1 | `camp_cover` | `camp_name`, `photo`, `logo` |
| 2 | `camp_leader` | `text`, `photo` (cut out: add `"cutout": true`), `title` |
| 3 | `camp_venue` | `text`, `photo`, `title` |
| 4 | `camp_activities` | `text`, `photos` (up to 7), `title` |
| 5 | `camp_join` | `text`, `logo`, `title` |
| 6 | `camp_announcement` | `camp_name` or `line`, `logo`; `"accent": "olive"` |

Testimonial and quote (2 versions), from Canva "For METIS – Testimonial and Quote" (`DAHdbEiNeG8`). Both slides share `_quote_slide.html` (a full-bleed photo, a dark fade, white type, and the quote lockup: `_lockup.html` with `quote=True`, a larger wordmark and a thin rule). The country shows in the lockup only: for a country other than global its word sits under GATHERING. A long quote shrinks to fit. Photos stay in the Drive: `testimonial-quote-canva-images.json` uses them, its renders stay out of Git.

| # | Template | Fields |
|---|---|---|
| 1 | `quote_short` | `photo`, `quote` (with its quotation marks), `name` |
| 2 | `quote_long` | `photo`, `quote`, `source`, `author` |

To match Canva's crop of one particular photo, give `photo_left`, `photo_top`, `photo_w`, `photo_h` (px); without them the photo is centred and cropped to fill.

Interview post (4 versions), from Canva "For METIS – Interview Post" (`DAHdbEiyCaY`). All four share `_interview_slide.html` (the quote-style lockup in ink, the name and organisation block, the hexagon logo plate, a title that shrinks to fit). Pages 2 and 4 take the country colour (page 2's ground is the accent at 14% lightness, page 4's the accent at 95%); pages 1 and 3 keep the olive rule. People who are cut out of a photo take `"cutout": ["person"]` (a list of field names), which makes `<name>-cutout.png` beside the photo in the Drive. Photos stay in the Drive: `interview-canva-images.json` uses them, its renders stay out of Git.

| # | Template | Fields |
|---|---|---|
| 1 | `interview_cover` | `kicker`, `title`, `name`, `person` (cut-out), `hex_photos` (4: top left, top right, bottom left, bottom right) |
| 2 | `interview_testimonials` | `country`, `title_accent` (a line break is kept), `title_white`, `names`, `person_left`, `person_middle`, `person_right` (cut-outs) |
| 3 | `interview_topic` | `topic`, `topic_accent`, `name`, `organisation`, `person` (cut-out), `logo` |
| 4 | `interview_question` | `country`, `dates`, `year`, `question`, `name`, `organisation`, `person` (cut-out), `logo` |

To match Canva's crop of particular photos: `hex_crops` (four `[left, top, width, height, flip]`), `person_crop`, `person_left_crop`, `person_middle_crop`, `logo_crop` (px, the image's box inside its frame).

Every position is Canva's own, read from the design's geometry (Canva's read-design), not judged by eye. The hexagons use Canva's own hexagon outline (`#cv-hex-clip` in `_slide.html`), sized 306.4 × 346.2 and set evenly, so the gaps match on every side.

Single photo, from Canva "For METIS – Single Photo" (`DAHda075ZC8`). One slide on `_quote_slide.html` (a full-bleed photo and the same dark fade as the quote slides). The lockup is white at Canva's own place (mark 133.39 tall at 58.14, 75) with the country word, the lockup rule and YEAR in the country's light colour, so global and local are the one template. DATES / YEAR sit at the right beside their own rule; leave both out and the block is not drawn. Photos stay in the Drive: `single-photo-canva-images.json` uses one, its renders stay out of Git.

| # | Template | Fields |
|---|---|---|
| 1 | `photo_single` | `photo`, `dates` (optional), `year` (optional) |

To match Canva's crop of its own photo: `photo_left` -541.99, `photo_top` 0, `photo_w` 2048.28, `photo_h` 1350.

Photo carousel, from Canva "For METIS – Photo Carousel" (`DAHdbOdNGlo`), four slides on `_carousel_slide.html`: a white page, Canva's own watercolour wash ("green 4-inst", the camp carousel's file) at one or two edges, and the ink lockup. Every position, wash crop and photo crop is Canva's own, read from its geometry. Global and local are one template: with `"accent": "olive"` (global) the wash and the rule are olive and the lockup's third line is Canva's small "CONNECT FOR ACTION"; with a country, the wash, rule and closing title take its colour.

| # | Template | Fields |
|---|---|---|
| 1 | `carousel_cover` | `title`, `photo`, `photo_crop` |
| 2 | `carousel_photo_top` | `photo`, `photo_crop` (header on top) |
| 3 | `carousel_photo_bottom` | `photo`, `photo_crop` (header at the bottom) |
| 4 | `carousel_closing` | `title` (default "come gather with us."), `hex_photos` (3: large right, lower right, middle), `hex_crops`, `ornament` (the calligraphy image, multiplied onto the page) |

Crops to match Canva's photos are in `posts/photo-carousel-canva-images.json`. The calligraphy ornament is a field, not a fixed brand file: Canva names it "coherence.png", so it may belong to The Coherence Company; it stays in the Drive until the team says it is ours to publish.

Info card, from Canva "For METIS – Info Card" (`DAHdbASjgcQ`), two templates on `_info_slide.html`: a white page, a dark band (#192f2b, 269.3px) across the top with the white lockup, Canva's own watercolour wash ("green 6.png") along the bottom, and Red Hat type. Canva's pages 1 and 2 differ only in their words, so they are one template (`info_plain`). Every position is Canva's own, read from its geometry. The wash is tinted with the mint and dark teal Canva shows (the same on every country), a filter built from Canva's own export, so the wash matches it. Canva's page 4 (a photo layout) is dropped, so the info card has no photos and its Canva-matching post needs nothing from the Drive.

| # | Template | Fields |
|---|---|---|
| 1 | `info_plain` | `title`, `lines` (optional list; `""` is a blank line), `closing` (optional bold last line). Canva's plain header: no country, no dates |
| 2 | `info_list` | `country`, `dates`, `year`, `title`, `lines`, `closing`. The camp header |

Camp lead interview cover, also the local reel cover for camp and gathering leader interviews, from Canva "For METIS – Camp Lead Interview Cover" (`DAHdbC2HLmU`), one 9:16 page (1080 × 1920) on `_slide.html` (the page height is set by the template; `render.py` reads each card's size from `catalogue.json`). A white page with the standard lockup (the country word in the country colour), a rule beside the two-line label, the partner's logo, the name in ink and the camp in the country colour, the person cut out at the right edge, and Canva's own blue watercolour wash along the bottom. **Canva's connector reports this page as "unsupported", so its geometry could not be read:** every position was measured from Canva's own 1080 × 1920 PNG export (text and logo to within 1 px, the wash fitted to Canva's export with a mean error of 1 level), and the speaker's photo and the wash were downloaded from the design with Canva's "Download selection". The person is cut out with `"cutout": ["person"]`; photos stay in the Drive: `camp-lead-cover-canva-images.json` uses them, its renders stay out of Git.

| # | Template | Fields |
|---|---|---|
| 1 | `camp_lead_cover` | `country`, `kicker` ("Camp Lead"), `kicker_accent` ("Interview"), `name`, `organisation`, `person` (cut-out), `logo` |

To match Canva's crop of its own images: `person_crop` and `logo_crop` ([left, top, width, height] in px). The logo's own file is a padded square, so its default crop is the box 307.3 px square at 703.2, 428.2.

Tall video covers, the reel covers for global videos, from Canva "For METIS – Video Cover Tall" (`DAHdbKUP2Zo`): three 9:16 pages (1080 × 1920), one layout in cream, olive and dark green, on a shared base `_tall_cover.html`. Geometry is Canva's own (read from the design; checked against its export to within 1–3 px). The lockup is the quote pattern (global, no country word); the title has its last words in the accent colour; the speaker is cut out with `"cutout": ["person"]` and clipped at y 1640 where Canva hides the rest behind a band; the partner's logo sits in a softly rounded hexagon (Canva's 55 × 64 hexagon, rounding fitted by eye). Photos stay in the Drive: `tall-cover-canva-images.json` uses them, its renders stay out of Git.

| # | Template | Fields |
|---|---|---|
| 1 | `tall_cover_cream` | `title`, `title_accent`, `name`, `organisation`, `person` (cut-out), `logo` |
| 2 | `tall_cover_olive` | same |
| 3 | `tall_cover_dark` | same |


LinkedIn banner (matched by Zainab on 22 Dec 2026), from Canva "LinkedIn Company Banner - ReBrand 2025" (`DAG4ks-2xfE`), 1584 x 396 (LinkedIn's company cover size), three layouts on `_banner_slide.html` and the lockup `_banner_lockup.html`: compact (the wash low on the left; Canva pages 1 and 3), large (the wash the full height; page 2) and dark (a forest ground, white lockup; page 6). **The canon designs have no dates**, so none of the templates has a dates line (Canva's pages 4 and 5, which add one, are not built as such). **The country's colour is a field:** with `"country": "global"` and `"accent": "olive"` the lockup is THE GATHERING in two big lines with an olive rule (the company banner); with a country (`"country": "mexico", "country_name": "Mexico"`) it is three smaller lines, and the rule and the country word take the country's colour (the event cover). All six variations (3 layouts x global / country) are in `posts/linkedin-banner-example.json`. The wash is Canva's own, the same on every country. Every position is Canva's own, read from its geometry; text is within 1 px of Canva's export. Only brand graphics are used, so the example post is also the Canva-matching post. Page 7 (a partner banner with The Coherence Company's logo) is not ours and is not built.

LinkedIn profile cover (built by Zainab on 22 Dec 2026, waiting for the washes to be accepted), from Canva "Linkedin Profile Cover Designs" (`DAHN7y3AfcA`), 1584 x 396, two layouts on `_banner_slide.html` and the lockup `_banner_lockup.html` (new parameter `word`: the third line shows for global too): **honeycomb** (`linkedin_profile_cover_honeycomb`, page 1, Global: a forest ground, 24 hexagon photo cells at Canva's own positions in `_cover_honeycomb.html`, the white mark in the 25th, the white lockup with GLOBAL in the olive) and **wash** (`linkedin_profile_cover`, pages 2-5, Portugal, Mexico, USA, Pakistan). **The country's colour is a field:** with `"country": "mexico", "country_name": "Mexico"` the wash (tinted by `duotone_wash` in `cardtags.py`: Mexico, USA and Pakistan use the tone curves read from Canva's own pages, any other country a generic curve fitted to them), the rule and the country word take the country's colour from `countries.json`, and the ground is a pale tint of it (Canva's own for Portugal, Mexico, USA and Pakistan; a tint for any other country; `bg` overrides). With `"country": "global", "accent": "olive"` the wash is left as it is, green, as Canva's Portugal. The honeycomb's photos are the field `photos` (24, reading order; the example post shows labelled placeholders). Canva's photos are cut from its export into the Drive (`Canva migration/images/linkedin-cover-hex-NN.png`), used by `posts/linkedin-profile-cover-canva-images.json` (its renders stay out of Git). `posts/linkedin-profile-cover-countries.json` shows the field with Guatemala, Czechia and a Mexico honeycomb.

| Slide | Card | Fields |
|---|---|---|
| 1 | `linkedin_profile_cover_honeycomb` | `photos`, `country`, `country_name`, `accent` |
| 2-6 | `linkedin_profile_cover` | `country`, `country_name`, `accent`, `bg` |

| # | Template | Fields |
|---|---|---|
| 1 | `linkedin_banner` | `country`, `country_name`, `accent` |
| 2 | `linkedin_banner_large` | same |
| 3 | `linkedin_banner_dark` | same |

`posts/linkedin-banner-countries.json` shows the country field with Portugal, Guatemala and Czechia.

**Next:** nothing planned yet.

## Countries

`templates/iris/cards/the-gathering/countries.json` holds each country's colour from the brand guide (Portugal #989B4B, Mexico #109367, USA #4240BF, Guatemala #347A9D, Czechia #1566BC, Pakistan #3F925B); the renderer passes it to every slide as `country_color`, and it is the slides' accent. Set `"country"` in a post and the lockup, the accent and the tinted washes follow. Lockups (ink and white) are in `assets/lockups/` for global, portugal, mexico, usa, guatemala, czechia and pakistan, trimmed from the official "Logo Types - ReBrand2025" files.

Washes are tinted the way the brand guide says Canva's Duotone does it (highlights white, shadows the country colour, intensity 100): the `duotone_filter` tag in `cardtags.py`, used with `class="duo"`.

## Where ours differs from Canva, on purpose or for now

- **Announcement post:** the dates text is about 3 px narrower than Canva's, and the symbol's ink is 75% of the country colour, close to but not exactly Canva's teal. Olive has no Canva original for the symbol.

- **Quote slides:** the lockup's rule is the light tint of the country colour on both slides (Canva's first slide has a near-invisible dark rule, its second an olive one). The wordmark is larger than the official lockup's, as Canva draws it on these two slides.
- **The country word in the logo is the country's own colour**, from the official lockup files, unchanged (the guide says not to recolour the logo). Canva's templates show a "COUNTRY" placeholder in turquoise; the examples use Guatemala, whose colour that is.
- **The washes are ours, not Canva's exact images.** The camp carousel uses "green 4-inst.png" and "green 8-li.png" from Canva, and its last slide a Midjourney ink render; Canva's connector only gives 200px previews, so ours use the same family of ink washes (`assets/washes/`), tinted the same way.
- **The camp announcement's partner logo goes in one box.** Canva crops the Fractal logo twice by hand (figure and wordmark).
- **The cover's background is the brand's ink wash.** The Canva cover uses a misty mountain illustration that isn't in our files yet.
- **The camps slide uses a pale turquoise tint**, as Canva does. The guide's grounds are canvas and forest; this needs a decision.
- **Interview post, hexagons:** the four photo hexagons on the cover use Canva's own outline (`#cv-hex-clip`); the logo plates on pages 3 and 4 use Canva's 55 × 64 hexagon with its corners rounded by us (`#iv-plate-clip`), so the corner radius is judged against Canva's export, not read from it.
- **Interview post, big faint hexagons:** pages 2 and 4 use Canva's hexagon image as a mask in the country's light colour (page 4: 20%; page 2: white at 13%), so they follow the country; Canva hard-codes the blue and the olive.
- **Photo carousel:** the title is Red Hat Text, as on the camp carousel, 3px lower than Canva's box; Canva's font for it (and for "come gather with us.", set in Red Hat Display) is not named in its data, so the cut of the letters is judged against its export.
- **Info card:** pages 1 and 2 are one template; Canva sets its page 2 text 60px right of centre, and we centre it. The ✅ and ❌ are the computer's own emoji, so they look slightly different from Canva's. The camp header's wordmark (51.6px) and country (53px light) are Canva's sizes, a little off the official lockup's proportions.
- **Camp lead cover (matched by Zainab on 21 Dec 2026):** the wash is Canva's own blue crop, the same on every country (like the info card's), not tinted to the country. The legs of the cut-out are clipped at y 1445, where Canva's wash covers them. The label and name type are Red Hat Display (label, 65px) and Red Hat Text (name, 77.13px / 1.4), sized to Canva's export; Canva's font for them is not named in its data.
- **LinkedIn banner:** Canva has no country version of the large and dark layouts without dates. The large event cover is Canva's page 5 lockup (sizes and spacing) moved down to the page's vertical centre, as the dark page has it; the dark event cover uses the same lockup. Both are ours, not matched to a Canva original. The country lockup's name lines are 3% narrower than the global one's proportions, as Canva has them.
- **LinkedIn profile cover:** the five Canva pages differ from each other by up to 1.3% in the lockup's size and by up to 4 px in its spacing (Portugal's rule and words sit 4 px closer to the mark); ours uses the Global page's numbers on every layout. Pakistan's wash is Canva's own (5% smaller, greyed); another country's wash is the full size and tinted by the generic curve, so it is close to Canva's pages but not hand-set as they are. The wash for Portugal and global is the original green, as Canva has it. The honeycomb's cells at the right edge of rows A, B and D are placed from Canva's export (within 1 px), and the cells cut by the top and bottom edges (a few pixels) reuse the first 12 photos instead of Canva's own.
- **No photos or partner logos yet.** They are placeholders until we have the files.

## Merging with METIS

METIS renders single cards (thumbnail, LinkedIn header, quote card, answer card) from template packs; see `README.metis.md` and METIS-pub's docs (`docs-pub/metis_apps/coherence/iris/`). Three things don't exist there yet:

1. **Carousels:** one post made of several slides sharing fields.
2. **Posts made from data rather than from a conversation**, such as a Gathering's dates, venue and camps.
3. **Country lockups and `_slide.html`.** These would join the pack.

`cardtags.py` is the only part that would not move: in METIS the real tags take its place.

## Background

- The 15 Canva designs named "For METIS" are the ones to rebuild here, starting with the announcement carousels.
- The raw list of Canva designs edited since 2025-11-01 is in the LDA Drive folder, under `Canva migration/`.

## Rendering with real photos

Photos of people and partners' logos stay in the LDA Drive folder, not here. A post
can name them as `drive:<path inside ✨ The Gathering LDA>`, and `render.py` finds the
synced folder on this computer. The Canva originals' images are in
`Canva migration/images`; `posts/*-canva-images.json` use them, and their renders
(with `compare-with-canva.png`) stay out of Git (`.gitignore`).
