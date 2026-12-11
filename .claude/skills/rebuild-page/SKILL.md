---
name: rebuild-page
description: Take a person through rebuilding one of the-gathering.earth's Canva pages as our own page, step by step, with them looking and deciding at each checkpoint - from choosing the page to a side-by-side with Canva, the test plan and a commit. Use when someone says "rebuild /dna", "let's do the partner page", "move the Portugal page off Canva", "rebuild the next page", "take me through a page rebuild", or picks up a "Rebuild /<page>" action in the Exit Canva quest.
---

# Rebuild a Canva page, with the person

The person decides and checks; you read Canva, build and compare. Go one step at a time, show
what you made at each **checkpoint**, and wait for their word before going on. Most of them are
not coders: say what you did and what they should look at, not how the code works.

Read first, once per session: `Documents/website-migration/README.md` (the plan, step 3),
`Documents/website-migration/test-plan.md`, `style/README.md`, and `brand/README.md`. The home
page (`index.html`, `site.css`) is the worked example: copy its patterns.

**This repository is public** and a push is live a minute later. People's photos already on the
live page may be used on ours; Canva stock images may not (they are Canva's).

## 0. Start: which page, and is it free

Before anything: `git pull`, so you start from what the others pushed (several people push to
`main`). If `python3 scripts/setup.py --check` reports anything missing, fix that first.

1. Ask which page, or offer the next one: the `Rebuild` actions in the plan's step 3 that are
   not ticked, in the order `/dna`, `/host-invite`, `/partner`, `/podcasts`, `/czechia`,
   `/portugal` with `/portugal-pt`. `/brand` only once the team has decided it stays public.
2. From `Documents/website-migration/inventory.csv`, find the page's Canva design ID.
3. Check nobody else is on it: the page's row in the test plan's "Where each page stands" table.
   Put the person's name in its "Built" column and commit that alone, so two people never rebuild
   the same page.
4. Make sure a local server is running at the repository root (`python3 -m http.server 8768`, or
   the preview the app offers) so the page can be seen as it's built.

**Checkpoint:** "We're rebuilding `/<page>` from the Canva design `<id>`. Here's the live page:
https://the-gathering.earth/<page>. Shall we go?"

## 1. Look at the Canva page together, and agree its sections

- With the Canva connector: `read-design` with `fields: ["design_metadata", "page_metadata",
  "thumbnails"]` and `thumbnail_pages` listing every page, for the title, pages and a look at each
  one. Canva website pages are one design page per section; read the width from `page_metadata`
  (`/dna` is 1366 wide, not 1440). Never edit the person's design.
- **Check what's already built.** Many pages share sections (the hero, Why, Vision, DNA,
  Invitation to Host, the footer are on several pages). Look for each section in the pages already
  built (`index.html`, `*/index.html`) and reuse its markup and classes from `site.css`; only what
  differs goes in `<page>/page.css`. The page still looks like **its own** Canva design: its own
  words, backgrounds and colours where they differ from the other page.
- Open the live page too (it is what visitors see; sometimes newer than the design).
- List the sections top to bottom, one line each ("1. Hero: mountains, title, one button").
- Ask, and write down the answers in the page's comment block:
  - **What is out of date?** Past dates, closed tickets, old prices, people who left. Never
    decide silently: ask "keep, update to …, or drop?"
  - **What changes often?** (a list of dates, a programme) → keep it in one data file, as the
    home page keeps its gatherings in `gatherings.js`.
  - **Typos in Canva's text:** list them; the person chooses to keep or fix each.

**Checkpoint:** the section list, with what's out of date and the typos. Wait for their answers.
Ask about what the person **sees** and the words, never about the code: not "reuse the home page's
components?" (Victor, in the /dna pilot: "I don't understand the question"), but "the DNA
hexagons here look different from the home page's: match this page's Canva?". Show the two
pictures when you ask. Choices with options work well (the app's question card).

## 2. Read Canva's words and positions exactly

`read-design` with `open_transaction: true` and `filter.fields: ["design_content"]`. The
transaction is **only for reading**: never `edit-design`, never commit. The answer is usually too
long to show and the app saves it to a file; turn it into a readable list with

```bash
python3 scripts/canva-content.py <the saved file> --page <page> -o .compare/<page>/canva.md
```

which gives, page by page, every text exactly as Canva holds it (with size, weight, colour, box
and any link), and every image with its Canva ID, its crop and **where its web copy is** in
`images/pages/` (or "NOT in images/pages"). Copy the words from there.

- **Words: copy them exactly**, from the design content, never retyped and never summarised.
  The person's accepted typo fixes are the only changes.
- **Positions and sizes:** use Canva's numbers, never place by eye (the learned note on this
  repository: every mismatch the person found came from a guess). Sizes are design pixels:
  in `site.css`, `--s` is one pixel of a 1440 design (`max(16px, calc(var(--s) * 20))`); for a
  page of another width scale by its own width, e.g. `calc(100vw * 449 / 1366)` (as `dna/page.css`).
- A word split over several text boxes at the same position (Canva's way of colouring one word,
  "Our / Vision", or bolding a tagline) is one heading or line: join them.
- Fonts by role, as the brand says: titles **Newsreader**, subheads **Red Hat Display**, body
  **Red Hat Text**. Colours from the tokens (`style/tokens/colors.css`), never raw hexes; a
  country page uses its country's colour and lockup.
- Shapes: hexagons follow the `hexagons` skill; photo frames and masks are in `style/assets/masks/`
  (`Documents/website-migration/frames/README.md`).

## 3. The images

- They are already in the repository, web size, under `images/pages/`. An image used on several
  pages is kept once, in the first page's folder (most of `/dna`'s are in `images/pages/home/`):
  `canva-content.py --page` finds each one by its Canva ID, or look it up in `images/pages/index.csv`.
- Some come in two copies: the image on white, and a cut-out with transparency (`RGBA`). Use the
  cut-out over a coloured ground; the white one needs `mix-blend-mode: multiply`.
- "NOT in images/pages" for the logo, the wordmark, the orange button and the social icons is
  expected: the shared header and footer and `brand/logos/` have them.
- One missing or too small (`original larger` in `index.csv`)? Use the `canva-images` skill.
- A Canva library image (they were left out, prefixed `STOCK-` in the Drive): tell the person,
  and ask for a replacement of our own. Never use it.
- Every `<img>` gets an `alt` that says what it shows (empty `alt=""` only for decoration).

## 4. Build the page

- Create `<page>/index.html`, copying the head of `sitemap/index.html`: the `noindex` draft line,
  title, description, `og:` tags, the favicon, `style/style.css`, `layout.css`, and the page's
  own stylesheet `<page>/page.css`. All links are **relative to the page** (`../dna/`, never
  `/dna`), so they work on the github.io preview and on the domain.
- Add `<!-- site-header --><!-- /site-header -->` at the top of `<body>` (or `site-header
  over-hero` inside a hero image, as the home page does) and `<!-- site-footer --><!-- /site-footer -->`
  at the end. If the page is new to `_layout/site.json`, add it there. Run
  `python3 scripts/build-layout.py`.
- One section per Canva page, each with a comment naming its Canva page number, as `index.html`
  does, **and the attribute `data-canva-page="<n>"`** on it (on the hero's wrapper, and on a
  `<div>` around the footer markers, too): the comparison pairs Canva's page n with it. A comment block at the top says: the Canva design ID, what is in a data file, and the
  person's decisions (typos, out-of-date items).
- **Facts in text:** dates, places, prices, how to take part and contacts are real text in the
  page, never only inside an image. A gathering page carries its schema.org `Event` JSON-LD
  (name, dates, place, ticket link) in the head.
- **No Canva code, no Canva links:** nothing from `canva.com`, `canva-embed.com` or `_assets/`.
  A Canva iframe becomes our own content or a link.

Build the desktop layout first (1440), then the phone (390). Canva's phone view is its own
automatic layout and often poor: make ours readable, and say so where it differs.

## 5. Side by side with Canva, until the person says it matches

```bash
python3 scripts/compare-page.py <page>
```

It writes into `.compare/<page>/` (ignored by Git):
- `section-1440-NN.png` and `section-390-NN.png`: Canva's design page NN beside our section marked
  `data-canva-page="NN"`, one sheet per section. **These are what you look at and show.**
- `words.txt`: section by section, every place the words differ ("same", or "same words, in a
  different order": Canva's reading order inside a page often differs).
- `report.txt`: sections whose height is far off, outside requests, failed files, images
  without alt text. Also whole-page sheets and bands (they drift; prefer the section sheets).
`--ours` and `--canva` take other addresses; `--widths 1440` is faster while iterating.

1. Look at it yourself first, sheet by sheet, and fix what you can see is off (from Canva's numbers,
   step 2). Read `words.txt`: every difference must be one the person chose (a typo fix, an
   out-of-date item, our menu and footer). Fix the rest.
2. Then show the person the section sheets (send the files, rendered: shrink them first, e.g.
   `sips -Z 1600`), and a phone view, with one line on each: "Hero: same; the menu is the shared
   one." Ask what looks off; they see things a pixel count misses.
3. Fix, run it again, show again. Repeat until they say it matches. Where ours differs on
   purpose (the shared header, the phone layout, a fixed typo), write it in the page's comment.

**Checkpoint:** "Does `/<page>` match Canva now, at desktop and on the phone?"

## 6. The test plan

This is part B of the test plan done with the person: record it.

- Part A, automated: `python3 scripts/check-site.py <page>` (layout, links, no Canva, outside
  requests, alt text, image and page weight, noindex, relative links, JSON-LD). Every column passes.
- Part B: each problem the person confirmed and did not fix now goes in
  `Documents/website-migration/test-results.md` under the page:
  `- [ ] must fix | later — what is wrong — where — found by <name>, <date>`.
- Update the page's row in the test plan's table: Built, A and B. If the person who built it is
  not Wasay, the final part B check is his: put "Wasay: final check" in B and record a to-do for
  him (`python3 .imagineering/holon add artifact --type to-do --set owner=abdul-wasay-farooqui ...`).
- Part C (devices) is Zainab's: tell the person the page is ready for her.

## 7. Finish

1. Tick the page in `Documents/website-migration/README.md` (step 3) and add a Log line: the page,
   who rebuilt it, what was decided.
2. Commit the page, its stylesheet, `_layout/site.json` if it changed, and the documents. Stage by
   path, never everything: other people work in this folder.
3. Run the `public-review` skill, then push only on the person's yes. Give them the preview link,
   https://vorski-imagineering.github.io/the-gathering.earth/<page>/, about a minute later.
4. Remind them to mark the action Done in METIS (the Exit Canva quest, Website off Canva).

## When the person isn't there to answer

The checkpoints need a person. If they've gone, or a decision is Victor's (what's out of date,
whether a page stays): write it as a line under the page in
`Documents/website-migration/test-results.md`, `- [ ] Question: … — asked by <name>, <date>`,
tell the person to raise it with Victor, and carry on with the parts that don't depend on it.
Never guess an answer to keep going.

## Pitfalls

- **Placing by eye.** Use Canva's numbers.
- **Retyping the words.** Copy them; `words.txt` will catch a changed word, but only if you look.
- **Absolute links** (`/dna`) break on the github.io preview. Always relative.
- **Old dates.** Canva pages keep past events. Ask; don't copy or drop silently.
- **Big images.** Use the WebP files in `images/pages/`; never the PNG from the Canva mirror.
- **Newsreader's display cut.** Large titles need the `opsz` axis the style kit loads; don't
  swap the font link.
- **Bands drift.** Use the section sheets (`data-canva-page`), not the bands.
- **Canva is not 1440 wide everywhere.** Read each design's width; `/dna` is 1366.
- **The phone hides the person's question.** Canva's phone page is its own automatic layout; ours
  stacks. Show a phone view at the checkpoint even if nobody asks.
