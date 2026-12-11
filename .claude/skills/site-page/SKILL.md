---
name: site-page
description: Everyday changes to the-gathering.earth after the move off Canva - change the words or a picture on a page, add a new page, add or remove a link in the menu or footer, add an upcoming gathering, or retire a page into the archive - then check it, commit it and put it live on the person's yes. Use when someone says "change the text on the home page", "update the website", "add a page", "add a gathering", "add a link to the menu", "take X out of the footer", "swap the photo on the DNA page", "the date on the Portugal page is wrong", "retire the Czechia page", or anything else that changes what the site shows. To rebuild a Canva page as our own, use `rebuild-page` instead.
---

# Change the website, with the person

The person says what they want; you find where it goes, make the change, show it, and put it
live when they say so. Most of them are not coders: say what you changed and what to look at,
not how the code works. One change at a time, shown before the next.

**This repository is public**, and GitHub Pages serves `main` about a minute after a push.
Everything you write here can be read by anyone, history included.

Read once per session, before the first change: `index.html` (the worked example; its comment
at the top says where everything lives), `_layout/site.json`, `style/README.md`, and the short
version at the top of `brand/README.md`.

## Where each kind of change goes

| The person wants to… | Change this | Then |
|---|---|---|
| Change words on a page | That page's `<page>/index.html` (the home page is `index.html` at the root) | Check it locally |
| Change a picture | Put the new WebP in `images/` (below), point the `<img>` at it, write its `alt` | Check it locally |
| Change the look of one page | That page's own stylesheet (`site.css` for the home page, `<page>/page.css` for others) | Check at desktop and phone |
| Add, rename or remove a menu link, the "Invitation to host" button, a footer link, a site-map entry or a social link | `_layout/site.json` only (never the header or footer inside a page) | `python3 scripts/build-layout.py` |
| Add an upcoming gathering, change its dates, or take it off | `gatherings.js` | Check the home page's list |
| Add a new page | A new folder `<page>/index.html` and `<page>/page.css`, plus its entry in `_layout/site.json` | `python3 scripts/build-layout.py` |
| Retire a page | `_layout/site.json` (move it to the Archive group) and `gatherings.js` | See "Retire a page" |

The header, menu, footer and site map are written into every page between marker comments:
`<!-- site-header -->…<!-- /site-header -->` (or `<!-- site-header over-hero -->` over a hero
picture, as on the home page), `<!-- site-footer -->…<!-- /site-footer -->` and, on the site map
page only, `<!-- site-map -->…<!-- /site-map -->`. **Never edit between the markers by hand:**
`build-layout.py` writes over it. Change `_layout/site.json` and run the script.

## Rules for every change

- **Links are relative to the page.** From `dna/index.html`, the Portugal page is `../portugal/`,
  the home page `../`, a picture `../images/…`. Never `/portugal`: a leading slash breaks on the
  preview address (it sits under `/the-gathering.earth/`). Paths in `site.json` are from the
  site's root without a leading slash (`"portugal/"`, `""` for home); the script makes them
  relative.
- **Link only to pages that exist.** Before adding a link, check the folder is there. The menu
  already points at some pages that are still being rebuilt (`rebuild-page`); don't add more.
- **Words are the person's.** Use exactly what they give you. If you see a typo or an old date
  nearby, point it out and ask; don't fix it silently.
- **Facts are text.** Dates, places, prices, how to take part and how to get in touch are real
  text on the page, never only inside a picture. Agents, search engines and screen readers read
  text, not images.
- **The brand:** colours from the tokens (`var(--accent)`, `var(--olive-green-600)`, a country's
  own colour), never raw hexes; titles Newsreader, subheads Red Hat Display, body Red Hat Text;
  one orange accent per page; the `.tg-*` classes from `style/patterns.css` before new CSS.
- **Draft line:** every page keeps `<meta name="robots" content="noindex">` in its head until
  the domain moves here from Canva. Don't remove it; that happens once, for every page, at the
  switch.
- **What may be public:** announced dates, places and prices; photos of people we have the right
  to show. Never contact details, unannounced plans, buyers' names, Canva stock pictures, or
  logos of partners who haven't agreed. `public-review` checks this before the push.

## Change words or a picture on a page

1. Find the page: the address `/dna` is the folder `dna/`, the home page is `index.html` at the
   root. Find the sentence with a search, not by reading the whole file.
2. Change it. Keep the surrounding tags and classes as they are.
3. A **picture**:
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
   - Put it under `images/pages/<page>/` with a short name that says what it shows (lower case,
     hyphens). The files already there came from Canva and are listed in `images/pages/index.csv`;
     a new picture of ours doesn't need a line there.
   - Every `<img>` gets an `alt` that says what it shows ("People in a circle under the oaks at
     dusk"). Use `alt=""` only for a picture that is pure decoration.
   - Remove the old picture file only if no page uses it any more (search for its name).

## Add or remove a menu, footer or site-map link

All of these are in `_layout/site.json`:

- `menu`: the links across the top (keep it short: five at most, or it crowds on a laptop).
- `cta`: the one button at the end of the menu ("Invitation to host").
- `groups`: the footer columns and the site map. Each page has a `label`, a `path` and an
  `about` (one line, shown on the site map). The `Archive` group shows only on the site map, not
  in the footer.
- `social`: the icons in the footer (`icon` is a file name in `style/assets/icons/social/`).

Then:

```bash
python3 scripts/build-layout.py          # writes the new menu and footer into every page
python3 scripts/build-layout.py --check  # says "up to date" when every page has it
```

It changes many files at once; that's expected. Commit `site.json` with all of them.

## Add an upcoming gathering

`gatherings.js` holds the one list of upcoming gatherings (today only the home page shows it).
Copy a line and change it:

```js
  { place: "Brazil", dates: "Mar 3–9, 2027", ends: "2027-03-09", link: "https://example.org" },
```

- `place` shows in capitals; `dates` as people should read them (`"2027"` alone is fine); `ends`
  the last day as `YYYY-MM-DD` (a year alone: its 31 December). A gathering drops off the list by
  itself the day after `ends`, so nobody needs to remember to remove it.
- `link`: a full `https://` address for another site. For a page of ours, write its path with no
  leading slash (`"brazil/"`): the list sits on the home page, so that resolves from the root.
  The entries already there use `"/czechia"` and `"/mexico"`, which break on the preview address;
  point this out to the person rather than copying it.
- If the gathering has its own page with us, give that page its `Event` data (below) and, if the
  person wants it, a line in `site.json`'s "Gatherings" group.

## Add a new page

1. Agree with the person: its address (`/brazil` → folder `brazil/`, lower case, hyphens), its
   title and one-line description, and where it shows (menu, a footer group, or only the site
   map). The words come from them.
2. Make `<page>/index.html` by copying the head of `sitemap/index.html`: `lang`, the draft
   `noindex` line, `<title>… · The Gathering</title>`, the description, the `og:` tags with the
   page's own `og:url`, the favicon, `../style/style.css`, `../layout.css`, and its own
   `page.css`. A page in another language gets its own `lang` (`pt`, `es`) and its own folder
   (`portugal-pt/` beside `portugal/`).
3. Put `<!-- site-header --><!-- /site-header -->` at the top of `<body>` and
   `<!-- site-footer --><!-- /site-footer -->` at the end, a `<main>` between them, and a comment
   at the top saying what the page is and where its parts live, as `index.html` does.
4. Add it to `_layout/site.json` and run `python3 scripts/build-layout.py`.
5. Build the desktop layout, then check the phone (390 px wide). Copy patterns from `index.html`
   and `site.css`; don't invent new colours or fonts.
6. A page about a gathering gets its `Event` data in the head (below).

## Retire a page into the archive

Every address keeps working: a retired page stays where it is, it just leaves the menu.

1. Ask the person: keep the page as it is (archived), or send its address to another page?
2. **Keep it:** in `_layout/site.json`, take it out of `menu` and its group, and add it to the
   `Archive` group with a label that says the year ("Czechia 2027"). Run `build-layout.py`
   **before** moving it: the script skips archived pages, so the page keeps the menu it has at
   that moment. Then add a short line at the top of the page, under the header, saying it is from
   a past gathering, with a link to `../` (the Canva archive pages carry a bar like this, made by
   `Documents/website-migration/scripts/add-archive-banner.py`; that script is written for the
   Canva copies, so for one of ours a plain line in the page's own style is enough).
3. **Send it elsewhere:** replace the page with a small redirect page, as `choose-camp/index.html`
   does (`noindex`, `canonical`, `meta http-equiv="refresh"` to a relative address, and a
   visible link). Don't delete the folder: old links and search results still point at it.
4. Take its gathering out of `gatherings.js` if it is there.

## Event and Organization data (JSON-LD)

A page about a gathering carries what it is in a form agents and search engines read, in its
`<head>`. Fill in only what is announced and also written on the page:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Event",
  "name": "Gathering of Tribes Portugal 2027",
  "startDate": "2027-05-10",
  "endDate": "2027-05-16",
  "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
  "eventStatus": "https://schema.org/EventScheduled",
  "location": { "@type": "Place", "name": "<venue>", "address": "<town, country>" },
  "description": "<the page's description>",
  "url": "https://the-gathering.earth/portugal/",
  "organizer": { "@type": "Organization", "name": "The Gathering", "url": "https://the-gathering.earth/" },
  "offers": { "@type": "Offer", "url": "<the ticket page>", "availability": "https://schema.org/InStock" }
}
</script>
```

Leave out `offers` until tickets are on sale; never guess a venue or a price. Check it parses:
paste it into https://validator.schema.org (it reads only what you paste). The home page should
carry an `Organization` block (name, url, logo, the social links from `site.json` as `sameAs`);
it doesn't yet (see below).

## Making the site agent-readable

The plan (`Documents/website-migration/README.md`, step 3) is that an agent can find every page
and every fact without running code. Where that stands today (check again: `ls llms.txt
pages.json sitemap.xml robots.txt` at the root, `grep -rl ld+json --include=*.html .`):

| File | What it is | Exists yet? |
|---|---|---|
| Menu, footer, site map in plain HTML | Written by `build-layout.py` from `site.json` | **Yes**; keeping `site.json` right keeps it right |
| Facts as text | Dates, places, prices, contacts in the page text | Yes on the home page; a rule for every page |
| `llms.txt` (root) | What The Gathering is, every page with one line, where the facts are | **Not yet** |
| `pages.json` (root) | Every page as data, made from `site.json` | **Not yet** |
| `sitemap.xml` (root) | Every address, for search engines | **Not yet** (planned from the inventory at the switch, step 6) |
| JSON-LD `Organization` / `Event` | In each page's head | **Not yet** on any page |

So for now: keep `site.json`'s `label` and `about` lines accurate (they are what the site map,
and later `llms.txt` and `pages.json`, are made from), keep facts in text, and add `Event` data
to a gathering's page when you build or change it. Don't tell people to edit `llms.txt`,
`pages.json` or `sitemap.xml` until they exist; once they do, whatever makes them (most likely
`build-layout.py`) is run after every `site.json` change, and a new page is not done until it
appears in them.

## Check it

1. A local server at the repository root, if one isn't running:
   `python3 -m http.server 8768` (or the "site" preview the app offers), then open
   http://localhost:8768/<page>/. Look at it at desktop width and at phone width (390 px):
   the change, the menu (open it on the phone), the footer, every picture loads.
2. `python3 scripts/build-layout.py --check`: every page's header and footer is up to date.
3. If `scripts/check-site.py` exists, run it (it checks the site's links, pictures and pages);
   fix what it reports, or tell the person what is left and why.
4. Pictures: each under 1 MB (`ls -lh images/pages/<page>/`), each with an `alt`.
5. `scripts/compare-page.py <page>` only when the person wants to compare the page with the live
   Canva page (while the domain still serves Canva). For everyday changes it is not needed.

**Checkpoint:** tell the person what changed and where to look ("The Portugal dates now read
10–16 May 2027, in the hero and in the facts box"), with the local link or a screenshot. Wait
for their word.

## Put it live

1. **Commit by path**, never everything: other people and agents work in this folder.
   `git add <page>/index.html images/pages/<page>/new.webp` (and `_layout/site.json` with every
   page the script changed, or `gatherings.js`), then a commit message that says what changed on
   the site, in words the person would use.
2. Run the **`public-review`** skill. Push only after a clean review and the person's yes.
3. About a minute after the push, give them the preview link:
   https://vorski-imagineering.github.io/the-gathering.earth/<page>/ (the home page is the
   address without `<page>/`). If it still shows the old version, a hard reload clears the cache.
   Until the switch, the-gathering.earth itself still shows Canva: say so if they look there.

## Pitfalls

- **Editing the header or footer inside a page.** The next `build-layout.py` writes over it.
  Change `site.json`.
- **Absolute links** (`/dna`, `/images/…`) break on the preview. Always relative.
- **Forgetting `build-layout.py`** after a `site.json` change: the menu differs from page to
  page. `--check` catches it.
- **A big picture** straight from a phone or Canva (5 MB PNG). Always WebP, 2400 px, under 1 MB.
- **A fact only in a picture** (dates on a poster). Write it in the page too.
- **Removing the `noindex` line** on one page. It goes for every page together, at the switch.
- **`git add -A`.** Commit by path.
