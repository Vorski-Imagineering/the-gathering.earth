# Test plan: the active pages

How we know each rewritten page is ready to replace its Canva page, who checks what, and what has
to be true before the domain switches. Part of the [website migration](README.md).

- Written: 2026-12-11 (Victor Vorski, with Claude)
- The pages: the active pages in [inventory.csv](inventory.csv): `/`, `/dna`, `/host-invite`,
  `/partner`, `/podcasts`, `/czechia`, `/brand`, `/sitemap`. Portugal has its own website.
- Where to test: https://the-gathering.earth/<path>/, against the Canva design (the domain switched in
  December 2026; the design IDs are in the inventory).

## Who checks what

Wasay builds the pages, with Claude, and checks each one against Canva (part B). Zainab tests it on
devices (part C), and Victor signs it off, so a page is never ready on one person's word.

| Check | Who | How |
|---|---|---|
| A. Automated checks | Claude, for whoever builds the page | Runs before every push; must pass to push |
| B. Side by side with Canva: words, images, links | Wasay | Both pages open next to each other |
| C. Devices and browsers | Zainab | A real phone and a laptop |
| D. Sign-off | Victor | Reads A–C results, says "ready" |

A page is **ready** when A passes, B and C have no open problems marked *must fix*, and Victor has
signed it off. Tick it in the table at the end.

## A. Automated checks (each page)

`python3 scripts/check-site.py` after `npm run build`; add `--base https://the-gathering.earth/` for the live
site and `--devices` for four screen widths. For each page:

1. **It answers** at `/path` and `/path/`.
2. **No broken links or files:** every link to our own site, picture, stylesheet, script and font answers.
3. **Nothing loads from Canva.** (A link to a Canva template is fine.)
4. **Nothing loads from another site.**
5. **Every image has `alt` text** (empty only for decoration), and none is over 1 MB.
6. **Weight:** the page with everything it loads is under 5 MB.
7. **Findable:** no `noindex`, and its own canonical address.
8. **The shared header and footer.**
9. **Every URL kept** (whole site): every path in the inventory answers or forwards to a page that answers, and
   every archive page has its banner and files that match Canva's checksums.
10. **Readable by agents:** its JSON-LD (Organization on the home page, Event on a gathering's page), and it is
    listed in `llms.txt`, `sitemap.xml` and `pages.json`.

## B. Side by side with Canva (each page)

Open the Canva page and ours next to each other at desktop width. For each section, top to bottom:

- **Words:** the same, word for word, except typos we agreed to fix. Note any sentence that is
  missing, added or changed.
- **Images:** the same pictures, in the same place, not stretched, cropped the same way. No Canva
  stock image (they are not ours to use outside Canva).
- **Links and buttons:** each goes where Canva's goes (or to our new page for it).
- **Look:** colours, fonts and spacing follow the brand; it reads as the same page.
- **Out of date:** anything Canva shows that is no longer true (past dates, old prices, old
  contacts). Note it; Victor decides whether to fix it now.

Mark each problem *must fix* (wrong, missing, broken) or *later* (a nicety).

## C. Devices and browsers (each page)

| Device | Browser | Width |
|---|---|---|
| Phone (iPhone or Android) | Safari or Chrome | as it is (about 375–430 px) |
| Tablet, or a narrowed browser | any | about 768 px |
| Laptop | Chrome, and Safari or Firefox | about 1440 px |

On each: the page loads quickly; nothing spills off the side; text is readable without zooming;
photos and hexagons sit right; the menu and every button work by tap or click; the Portuguese page
shows Portuguese throughout. Note the device and browser with each problem, with a screenshot.

## Recording problems

Each problem goes in [test-results.md](test-results.md) as one line under its page:
`- [ ] must fix | later — what is wrong — where (section, device) — found by, date`.
Whoever fixes it ticks it and says how. Screenshots go in the LDA Drive
(`Website/test screenshots/`), not in this public repository.

Working with Claude Code, paste (as Wasay or Zainab):

```
Open the test plan in Documents/website-migration/test-plan.md. I'm testing <page> (part B / part C).
Show me the preview and the Canva page, walk me through the checks one section at a time, and record
each problem I tell you in test-results.md. Commit when we're done.
```

## Before the switch (go / no-go)

All of these, checked by Victor on the day before:

- [ ] Every active page is *ready* (table below); every `decide` page is rewritten, archived,
      redirected or dropped as the team decided
- [ ] A passes for the whole site, including every old path (check 9)
- [ ] Every design in the inventory is backed up from Canva; the archive mirror is backed up
- [ ] Access to the Vorski.com Cloudflare account; the current DNS records written down
      (so we can switch back); TTL lowered the day before
- [ ] How to switch back is written down: restore the A records to Canva (`103.169.142.0`)

## After the switch

The same day:
- [ ] `https://the-gathering.earth/` and `https://www.the-gathering.earth/` both reach our site,
      with a valid certificate; `www` goes to the bare address
- [ ] A runs against the real domain and passes
- [ ] `invite.`, `view.`, `app.` and `cfa.the-gathering.earth` still work as before
- [ ] No `noindex` left on any page

For two weeks:
- [ ] Google Search Console: `sitemap.xml` submitted; 404s checked twice a week, each one fixed or
      redirected

## Where each page stands

| Page | Built (Wasay) | A automated | B side by side (Wasay) | C devices (Zainab) | Ready (Victor) |
|---|---|---|---|---|---|
| `/` | built | pass 29 Dec | words compared: match | | |
| `/dna` | built 11 Dec, brought closer to Canva 29 Dec | pass 29 Dec | words compared: match | | |
| `/host-invite` | rebuilt 29 Dec | pass 29 Dec | words compared: match | | |
| `/partner` | rebuilt 29 Dec | pass 29 Dec | words compared: match | | |
| `/podcasts` | rebuilt 29 Dec | pass 29 Dec | words compared: match | | |
| `/czechia` | built 28 Dec | pass 29 Dec | words compared: match | | |
| `/brand` | built 28 Dec | pass 29 Dec |  | | |
| `/sitemap` | built 11 Dec | pass 29 Dec | new page | | |
