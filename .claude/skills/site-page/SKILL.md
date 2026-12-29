---
name: site-page
description: Everyday changes to the-gathering.earth after the move off Canva - change the words or a picture on a page, add a new page, add or remove a link in the menu or footer, add an upcoming gathering, or retire a page into the archive - then check it, commit it and put it live on the person's yes. Use when someone says "change the text on the home page", "update the website", "add a page", "add a gathering", "add a link to the menu", "take X out of the footer", "swap the photo on the DNA page", "the date on the Portugal page is wrong", "retire the Czechia page", or anything else that changes what the site shows. To rebuild a Canva page as our own, use `rebuild-page` instead.
---

# Change the website, with the person

The person says what they want; you find where it goes, make the change, show it, and put it
live when they say so. Most of them are not coders: say what you changed and what to look at,
not how the code works. One change at a time, shown before the next.

**This repository is public**, and a push to `main` is live on https://the-gathering.earth in about two
minutes. Everything you write here can be read by anyone, history included. Day-to-day changes are made
by Wasay and Zainab, with Victor when needed.

First time on a computer: Node 22 or newer, then `npm ci`. On Windows write `py -3` for `python3`.

## Where each kind of change goes

| The person wants to… | Change this |
|---|---|
| Change words or a picture on a page | `src/pages/<page>/index.astro` (the home page is `src/pages/index.astro`) |
| Change the DNA section (on several pages) | `_layout/dna.html`, look in `site.css` |
| Change the look of one page | `src/styles/<page>.css` where there is one, `src/styles/page-blocks.css` (`/czechia`, `/partner`), `site.css` (home), `dna/page.css` |
| Change a page's title or its description in search | `src/lib/routes.ts` |
| Menu, "Invitation to host" button, footer, site map, social links | `_layout/site.json` only |
| Add an upcoming gathering to the home page, change its dates | `gatherings.js` |
| Make a page for a new gathering | A facts file in `gatherings/`: follow [its how-to](../../../gatherings/README.md) |
| Add another new page | `src/pages/<page>/index.astro`, plus entries in `routes.ts`, `BUILT_PAGES` in `src/lib/layout.ts`, and `site.json` |
| Send an old address to another page | `redirects` in `astro.config.mjs` |

The old `index.html`, `dna/index.html`, `host-invite/index.html` and `sitemap/index.html` are leftovers
from before the move to Astro: changing them changes nothing on the site. Never edit `dist/` (the
build writes it).

## Rules for every change

- **Links are relative to the page:** from `/dna/` the home page is `../`, a picture `../images/…`.
- **Portugal 2026 and later has its own website:** every Portugal link goes to
  https://gatheringoftribes.world/. No Portugal 2026 or 2027 pages here.
- **Words are the person's.** Use exactly what they give you. If you see a typo or an old date
  nearby, point it out and ask; don't fix it silently.
- **Facts are text**, never only inside a picture: dates, places, prices, how to take part.
- **The brand:** colours from the tokens, never raw hexes; the `.tg-*` classes before new CSS; one
  orange button style. **Hexagons** keep the same gap everywhere: use the `hexagons` skill and the
  arrangements in `src/lib/hexes.ts`, never places by eye.
- **What may be public:** announced dates, places and prices; photos of people we have the right to
  show. Never contact details, unannounced plans, buyers' names, or Canva stock pictures.

## A picture

- The person gives you the file, or a path to one. If it is a photo of people, ask whether we
  have the right to publish it (if unsure, it stays out).
- Make it a WebP, at most 2400 px on its long edge, under 1 MB:
  ```bash
  sips -g pixelWidth -g pixelHeight photo.jpg          # its size
  cwebp -q 80 -resize 2400 0 photo.jpg -o images/pages/dna/circle-at-dusk.webp   # wider than 2400
  cwebp -q 80 photo.jpg -o images/pages/dna/circle-at-dusk.webp                  # already smaller
  ```
  For a tall picture use `-resize 0 2400`. Never enlarge a small one. Still over 1 MB? Lower
  `-q` to 70. Keep a PNG only for a logo or a picture with transparency.
- Put it under `images/pages/<page>/` with a short name that says what it shows (lower case, hyphens).
- Every `<img>` gets an `alt` that says what it shows ("People in a circle under the oaks at dusk").
  Use `alt=""` only for pure decoration.

## An upcoming gathering

Copy a line in `gatherings.js` and change it; the comment at the top of the file explains each part. It leaves the
list by itself the day after `ends`. `starts`, `name`, `venue` and `country` give search engines and AI agents the
event: fill in only what is announced.

## Retire a page

Every address keeps working. Ask the person: send the address somewhere else, or keep the page as it was?

- **Send it on:** delete its folder in `src/pages/`, take it out of `routes.ts`, `BUILT_PAGES` and `site.json`,
  and add its address to `redirects` in `astro.config.mjs`.
- **Keep it:** leave the page, move its entry in `site.json` to the "Past Gatherings" the person wants it under,
  and put a line at the top of the page saying which year it is from.
- Take its gathering out of `gatherings.js`.

## What makes itself

`llms.txt`, `pages.json`, `sitemap.xml`, `robots.txt`, the site map page, the header and footer, and the
search-engine data in every page are built from `routes.ts`, `site.json`, `gatherings.js` and
`gatherings/`. Nobody edits them.

## Check it

1. `npm run dev` shows the change as you work (http://localhost:4321/<page>/). Look at it wide and at 390 px.
2. `npm run build`, then `python3 scripts/check-site.py` (add `--devices` for four screen sizes). Fix what it reports.
3. **Checkpoint:** tell the person what changed and where to look, with a screenshot or the local link. Wait
   for their word.

## Put it live

1. **Commit by path**, never everything: other people and agents work in this folder.
2. Run the **`public-review`** skill. Push only after a clean review and the person's yes.
3. About two minutes after the push, open the page on https://the-gathering.earth and run
   `python3 scripts/check-site.py <page> --base https://the-gathering.earth/`. Still the old version? A hard
   reload clears the cache.
