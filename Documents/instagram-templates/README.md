# Social post templates: off Canva, into our own templates

Our standard social posts made from templates we keep, so they fill in from data we already have,
instead of being copied and edited by hand in Canva. Canva stays for now, because other work still
uses it.

- Started: 2026-12-11. Prep in Canva by Wasay ("Canva to METIS templates" email to Victor, 11 Dec),
  templates in HTML by Victor with Claude.
- The templates: [`brand/instagram/`](../../brand/instagram/) (how to set up and render: its
  README).
- How to build one: the `canva-to-template` skill (`.claude/skills/canva-to-template/`). How to make
  a post from one: the `instagram-post` skill.
- This repository is **public**. Photos of people and partners' logos stay in the LDA Drive
  (`Canva migration/images/`) and go into posts through `drive:` paths, never into Git.

**How we work on this list.** Take a template by putting your name in its row and on the line
"Taken by", tick each step as it is done (`- [x]`), and commit. One person per template at a time.
A template is done when the person who asked for it has seen the side-by-side with Canva and said it
matches. Questions go under "Open decisions", with who has to decide.

## Where we are

| # | Template (Canva "For METIS" file) | Size | Pages | Built | Matched to Canva | Taken by |
|---|---|---|---|---|---|---|
| 1 | Gathering announcement carousel (`DAHdbETzLak`) | 4:5 | 5 | yes | almost (see below) | Victor |
| 2 | Camp announcement carousel (`DAHdbPD5pm0`) | 4:5 | 6 | yes | almost (see below) | Victor |
| 3 | Gathering announcement post (`DAHdbFIFfX8`) | 4:5 | 2 versions | | | |
| 4 | Venue carousel (`DAHdbENeAnE`) | 4:5 | 3 | | | |
| 5 | Testimonial and quote (`DAHdbEiNeG8`) | 4:5 | 2 versions | | | |
| 6 | Interview post (`DAHdbEiyCaY`) | 4:5 | 4 versions | | | |
| 7 | Single photo (`DAHda075ZC8`) | 4:5 | 1 | | | |
| 8 | Photo carousel (`DAHdbOdNGlo`) | 4:5 | 4 | | | |
| 9 | Info card (`DAHdbASjgcQ`) | 4:5 | 4 layouts | | | |
| 10 | Question card (`DAHdbP5boW8`) | 3:4 | 1 | | | |
| 11 | Ask for testimonials (`DAHdbIvAnTM`) | 4:5 | 1 | | | |
| 12 | Camp lead interview cover (`DAHdbC2HLmU`) | 9:16 | 1 | | | |
| 13 | Wide video covers (`DAHdbKrrpHU`) | 16:9 | 8 layouts | | | |
| 14 | Tall video covers (`DAHdbKUP2Zo`) | 9:16 | 3 colours | | | |
| 15 | Values stories (`DAHdbB_v3NY`) | 9:16 | 7 cards | | | |

Files 1–8 have placeholders in Canva (names, dates, countries); 9–15 still carry their original
text, so their fields are still to be chosen. Each "For METIS" file was copied from an older Canva
original, which is left unchanged; the Canva link is `https://www.canva.com/design/<id>/edit`.

Sizes: 4:5 renders at 1080 × 1350 (Instagram feed), 3:4 at 1080 × 1440, 9:16 at 1080 × 1920
(stories, reels covers), 16:9 at 1920 × 1080 (video). `render.py` only does 1080 × 1350 today: see
"Groundwork".

## Groundwork (before the next templates)

- [x] HTML template pack in the METIS card-pack layout, rendered to PNG by `render.py`
- [x] Rendering runs for anyone (its own `.venv`, Playwright's Chromium; Mac, Windows, Linux)
- [x] Brand files in one place: logos, lockups, colours, fonts, icons, washes in [`brand/`](../../brand/)
- [x] Country colours and lockups (`countries.json`, 7 countries)
- [x] Photos from the LDA Drive through `drive:` paths; renders with people kept out of Git
- [x] Background removal for cut-out photos (`cutout.py`, the `remove-background` skill)
- [x] Side-by-side comparison with Canva (`compare.py`) and the `canva-to-template` skill
- [ ] `render.py` takes the size from the template (3:4, 9:16, 16:9), not only 1080 × 1350
- [x] Lockup and header as shared elements (`_lockup.html`, `_header.html`) in the official logo's
      proportions, in a few named patterns: the standard header and the camp header so far
- [ ] Name the patterns as they emerge across the 15 templates (headers, title blocks, photo
      frames, hexagon layouts): one list in `brand/instagram/README.md`, each pattern a parameter
      of its shared piece rather than per-slide overrides
- [ ] Bring the README's "Where ours differs from Canva" up to date (washes, cover render and
      partner logo are now as in Canva; the cover lockup keeps the official proportions)
- [ ] Check Canva's Brand Kit for anything not yet in `brand/` (Wasay's email: not checked)
- [ ] Country location renders: only Guatemala's is here (`assets/renders/`); find the others
- [ ] Location symbols (Incas, Aztecs, Ndebele): find them in the brand kit or Canva

## Each template, step by step

Copy this list under the template's heading below when you take it.

- [ ] Look at every page in Canva; agree the fields (what changes each time) and the slide names
- [ ] Canva's geometry read (positions, sizes, fonts, image crops)
- [ ] Images exported at full size: people and logos to Drive, brand graphics to `assets/`
- [ ] Templates built on the shared pieces; README "The slides built so far" updated
- [ ] `posts/<name>-example.json` (placeholders) and `posts/<name>-canva-images.json` (Canva's images)
- [ ] Side-by-side with Canva shown; fixes made; the person says it matches (lockup and
      header: an existing pattern, or a new named one if several templates share it)
- [ ] Example renders committed; comparison sheet saved in Drive (`Canva migration/`)
- [ ] One real post made from it and posted

## The templates

### 1. Gathering announcement carousel

Taken by: Victor. Slides: cover, venue, why this venue, event, camps.

- [x] Fields agreed, geometry read, images exported (in Drive), templates built
- [x] Example and Canva-images posts; side-by-side with Canva
- [x] Cover: the country's location render behind it
- [x] Titles in Newsreader's display cut, as in Canva
- [x] Cover lockup: the official logo's proportions (decided 11 Dec)
- [ ] Camps slide: partner logos in the honeycomb (Canva uses one ready-made image)
- [ ] Matched: the person says it matches
- [ ] One real Gathering announcement posted from it

### 2. Camp announcement carousel

Taken by: Victor. Slides: cover, camp leader, venue, activities, how to join, camp announcement.

- [x] Fields agreed, geometry read, images exported (in Drive), templates built
- [x] Header wash, join wash and announcement wash are Canva's own images at Canva's crop
- [x] Partner logo in two pieces (figure and wordmark), as Canva has it
- [x] Camp leader cut out of the photo (`"cutout": true`)
- [x] Header: the camp pattern (lockup further left, dates in the country colour, no rule), as Canva has it
- [ ] Matched: the person says it matches
- [ ] One real camp announcement posted from it

### 3–15

Not taken yet. Take one by copying "Each template, step by step" under its own heading here.

Things Wasay noticed in Canva that the builder should know:

- **Interview post (6):** on the question slide the year was dropped so the text fits.
- **Ask for testimonials (11):** the original had a wide third page that was lost in the copy; only
  the tall one is in the file.
- **Info card (9):** the example text is Mexico's; replace it with placeholders.

## Open decisions

| Question | Who decides | Notes |
|---|---|---|
| Camps slide ground: Canva's pale turquoise, or a brand ground (canvas, forest)? | Victor | The guide's grounds are canvas and forest |
| Do these templates move into METIS, so posts fill from METIS's data? What does that need from the developers? | Victor, with the developers | METIS renders single cards today; carousels and posts made from data rather than a conversation are new (`brand/instagram/README.md`, "Merging with METIS"). Draft the developer request for Victor to approve before it is filed |
| Which post types do we keep? Our lists don't match; the Drive list of 12 is the newest | Wasay, Victor | Not in the tracking sheet: 6 posts grid, the local reel cover for camp and leader interviews |

## Not part of this

- Reels, camp commitment videos and camp leader conversations: they are videos, with no design
  template.
- Gathering of Tribes and The Gathering US: they make their own designs.

## Cleaning up Canva (when the templates are done)

- [ ] Trash the scratch design used to export images: "TEMP – image export for HTML templates"
      (`DAHdbXGjEHE`)
- [ ] Trash four leftovers from the prep: "Copy of Photos Carousel (Global)" (`DAHdbCeSIfc`),
      "Copy of Testimonial Post (Global)" (`DAHdbNRJbLk`), "Copy of Announcemet Post (Local)"
      (`DAHdbGP4BaM`) and the blank "For METIS – Gathering Announcement Post" (`DAHdbDfOSWA`).
      Keep the older "Copy of Testimonial Post (Global)" (`DAHA59Rs0sA`)
- [ ] Archive the old Canva versions of each template we have rebuilt
- [ ] See who still uses Canva and decide whether we still need it

## Where things are

- The tracking sheet and the post types document: in Google Drive (links in Wasay's email of
  11 Dec). The post types are also in METIS-pub, `corpus/Documents/Types of Social Media Posts -
  The Gathering Global.md`.
- Canva's master template file: `DAHARW9sm64`.
- Brand: [`brand/README.md`](../../brand/README.md); the logos' master is the designer's Figma file
  (The Gathering ReBrand).
- Images exported from Canva and the comparison sheets: LDA Drive, `Canva migration/`.
