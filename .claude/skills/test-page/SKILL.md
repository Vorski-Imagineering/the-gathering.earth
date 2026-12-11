---
name: test-page
description: Take a person through testing one of the-gathering.earth's active pages, or all of them, by the test plan - part A, the automated checks (scripts/check-site.py); part B, side by side with Canva; part C, phone, tablet and laptop - recording each problem in test-results.md and the page's row in the test plan. Use when someone says "test the page", "test /dna", "check /dna on my phone", "run the site checks", "run part A", "part C", "device check", "is the page ready?", "test all the pages", or picks up a "Test /<page>" action in the Exit Canva quest.
---

# Test a page, with the person

The person looks and decides; you run the checks, show what they found and write it down. Go
one step at a time, and wait for their word at each **checkpoint**. Most of them are not coders
(part C is usually Zainab's): say what to open and what to look at, not how the code works.

Read first, once per session: `Documents/website-migration/test-plan.md` (parts A to D, who checks
what, the table "Where each page stands") and `Documents/website-migration/test-results.md`
(one line per problem).

**This repository is public** and a push is live a minute later. Screenshots show people: they
stay in `.compare/` (ignored by Git) or go to the LDA Drive (`Website/test screenshots/`), never
into the repository.

## 0. Start: which page, and which part

1. Ask which page, or "all of them". The active pages are the ones in `_layout/site.json` (not the
   Archive group) plus `/sitemap`. A page with no `index.html` yet is **not built**: say so and
   leave it out.
2. Ask which part they are here for, or read it from what they said:
   - **A** (automated) is for whoever builds the page, and runs before every push. Always run it
     first, whatever part they came for: there is no point checking on a phone what a script
     already knows is broken.
   - **B** (side by side with Canva) is Wasay's; **C** (devices) is Zainab's; **D** (sign-off) is
     Victor's.
3. Find out who they are (`python3 .imagineering/holon whoami`), for the "found by" in each line.

**Checkpoint:** "We're testing `/<page>`, part <A/B/C>. Shall we go?"

## 1. Part A: the automated checks

```bash
python3 scripts/check-site.py <page>          # one page ("home" for /), or no name for all
```

It serves the folder itself (no server to start), reads the files a push would publish and, when
Playwright is there (`brand/instagram/.venv`; it switches to it by itself), opens each page in a
headless browser. It prints one row per page, `pass` or `FAIL` in each column, then the details:

| Column | Passes when |
|---|---|
| Opens | the page answers at `/<page>/` and `/<page>` |
| Layout | `build-layout.py --check` passes and the shared header and footer are in it |
| Links/files | every local link, image, stylesheet, script and font is a file here (links to active pages not built yet are a note, not a failure, until the switch) |
| No Canva | nothing from `canva.com`, `canva-embed.com` or `_assets/`, no Canva iframe |
| Outside | nothing loads from another site except Google Fonts |
| Alt | every image has `alt` (empty only for decoration; the notes list photos with empty alt to look at) |
| Img <1MB | no image file over 1 MB |
| Weight <5MB | the page and all it loads, as the browser measured it |
| Noindex | the draft line `<meta name="robots" content="noindex">` is there (with `--after-switch`: it is gone) |
| Relative | no link starting with `/` (they break on the github.io preview), including links a script adds |
| JSON-LD | every JSON-LD block parses |

Other ways to run it: `--base https://vorski-imagineering.github.io/the-gathering.earth/` opens the
pages on the preview instead (the file checks still read this folder, so pull first);
`--no-browser` for the file checks only; `--devices` for part C's first pass (step 3).

Then, with the person:

1. Show them the table and say each failure in a line of plain words ("the big photo at the top is
   1.2 MB; it should be under 1"). Notes are not failures, but read them out: a photo with empty
   alt may need a description.
2. For each failure ask: **fix it now**, or **record it**? Fix what is quick and clearly ours to
   fix (a relative link, a missing alt, a stale header: `python3 scripts/build-layout.py`), then run
   the script again. Never change the page's words or pictures in this skill without their yes:
   that is the `rebuild-page` or `site-page` skill's job.
3. Record what stays open (step 4), each as *must fix*: part A must pass before the page is ready.

**Checkpoint:** "Part A for `/<page>`: <passes | N problems, M fixed, the rest recorded>. Go on to
<B | C>?"

## 2. Part B: side by side with Canva

This is the `rebuild-page` skill's step 5; don't do it again here. Run

```bash
python3 scripts/compare-page.py <page>
```

(it needs a local server at the repository root: `python3 -m http.server 8768`), and go through
its bands, `words.txt` and `report.txt` with the person exactly as `rebuild-page` step 5 says:
section by section, every word difference one they chose. Record each problem they confirm
(step 4).

## 3. Part C: phone, tablet and laptop

Zainab's part. A script can't hold a phone: the emulated pass finds the obvious problems first,
and the real devices are still the test.

### 3a. A first pass, emulated (offer it; it takes a minute)

```bash
python3 scripts/check-site.py <page> --devices
```

It opens the page at 375 px (a phone), 768 px (a tablet) and 1440 px (a laptop), writes a full
screenshot of each into `.compare/<page>/devices/` (`375.png`, `768.png`, `1440.png`, and
`375-menu-open.png` with the menu open), and says for each width: does anything scroll sideways,
did every image load, how much text is under 12 px, and does the menu open.

Show the person the three screenshots one at a time (send the file, rendered), with a line on
each: "Phone: fits the width, the menu opens; the photos sit under the title." Ask what looks off.
Anything wrong here is a problem already: record it, don't wait for the real phone.

### 3b. On real devices (required)

Give the person the preview link for the page, on its own line, so they can open it on their
phone (send it to themselves, or type it):

https://vorski-imagineering.github.io/the-gathering.earth/<page>/

(the home page is https://vorski-imagineering.github.io/the-gathering.earth/). The preview shows
what is on GitHub: if the page changed today and isn't pushed, say so; the real-device check waits
for the push.

Then go through the devices one at a time, in this order, and on each go through the list
together. Ask one thing at a time; wait for their answer.

| Device | Browser | How |
|---|---|---|
| Phone (iPhone or Android) | Safari or Chrome | as it is, upright; then turned sideways |
| Tablet, or a laptop browser made narrow | any | about 768 px: drag the window narrower until the menu turns into a "Menu" button |
| Laptop | Chrome, and Safari or Firefox | the window full width |

On each, what to look at:

1. **It opens quickly.** Count: more than about three seconds on a phone is a problem.
2. **Nothing goes off the side.** Swipe left and right: the page must not move sideways, and no
   text or picture is cut off at the edge.
3. **The text is readable without zooming.** No line runs under a picture or another line.
4. **The pictures load,** are not stretched or squashed, and the hexagons and photo frames sit
   where they should (compare with the laptop).
5. **The menu works.** On the phone and tablet: tap **Menu**, the links appear, tap one, it goes
   to the right page (a page not built yet shows "404": that is expected until it is built), and
   **Close** closes it. On the laptop: every menu link, and the orange button.
6. **Every button and link works:** tap each one on the page, top to bottom. Outside links
   (YouTube, Instagram) may open a new tab.
7. **The footer:** the links work and the social icons show.
8. On `/portugal-pt`: **Portuguese throughout**, no English sentence left.

For each problem: which device and browser, where on the page (the section's title), and what is
wrong. Ask them to take a screenshot and put it in the LDA Drive, `Website/test screenshots/`,
named `<page>-<device>-<what>.png`, not in this repository.

**Checkpoint, per device:** "On your <phone, Safari>: <N problems, as I wrote them>. Anything else
before we go to the <tablet>?"

## 4. Write it down

Each problem the person confirmed and that is not fixed now is one line in
`Documents/website-migration/test-results.md`, under the page's heading, in its format:

```
- [ ] must fix — the menu does not close after tapping a link — header (iPhone 13, Safari) — found by Zainab, 2026-12-11
- [ ] later — the footer icons sit a little low — footer (laptop, Firefox) — found by Zainab, 2026-12-11
```

- **must fix** for anything wrong, missing or broken (every part A failure is one); **later** for
  a nicety. The person decides; when in doubt, ask.
- Read the lines back to them before saving. Don't record a problem already in the list: add the
  new device to its line instead.
- Then update the page's row in the table at the end of `test-plan.md`, in the column of the part
  just done: `pass, <date>` when nothing is open, or `N open, <date>` (B by Wasay, C by Zainab).
  For A: `pass` or `N open`, with the date.
- If the page now has A passing and no *must fix* open in B and C, tell the person it is ready
  for Victor's sign-off (part D). Only Victor writes in the "Ready" column.

**Checkpoint:** show the new lines and the row. "Shall I save these?"

## 5. Finish

1. Commit by path, never everything (other people work in this folder):
   `git add Documents/website-migration/test-results.md Documents/website-migration/test-plan.md`
   plus any page file you fixed with their yes, then
   `git commit -m "Test /<page>: part <A/B/C>, <N> problems recorded"`.
2. Run the `public-review` skill. Check especially that no screenshot, phone number or email
   address went into the commit.
3. Push only on the person's yes. Say in a line what went.
4. Remind them to mark the action Done in METIS (the Exit Canva quest, Website off Canva), and
   say who is next: B → Zainab for C; C → Victor for D.

## Pitfalls

- **Testing the preview before the push.** The github.io link shows GitHub's copy; local changes
  aren't there yet. Part A runs on this folder; the real-device check waits for the push.
- **Taking the emulated pass for part C.** It catches sideways scrolling and a dead menu; it does
  not catch a font that looks wrong on an iPhone or a tap target too small for a thumb.
- **Absolute links.** `/czechia` works on the domain and breaks on the preview; `check-site.py`
  catches the ones in the HTML and the ones a script adds (e.g. `gatherings.js`).
- **Big images.** Over 1 MB is a failure even when the page loads fast on Wi-Fi: phones on a
  mobile network pay for it. Use the WebP files in `images/pages/`.
- **Screenshots in the repository.** They show people. `.compare/` is ignored by Git; anything
  else goes to the LDA Drive.
