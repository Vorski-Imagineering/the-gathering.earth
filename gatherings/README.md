# Make a page for a new gathering

One file of facts makes the whole page: the design, the menu, the search-engine data and the listings
follow by themselves. It replaces Canva's "Local Gathering Website Template".

**With Claude Code** (easiest): open this repository and say "make a page for The Gathering Iceland 2028".
Claude asks for the facts, fills in the file and shows you the page before anything goes live.

**By hand, on GitHub or your computer:**

1. **Copy** [`_example.json`](_example.json) to a new file in this folder. Its name is the page's address:
   `iceland-2028.json` becomes the-gathering.earth/iceland-2028/. Lower-case letters, digits and hyphens.
2. **Fill in the facts.** Change the words between the quotation marks; leave the names on the left as they are.
   A section you don't have yet (themes, logistics, policies, partners, team, faq) can be an empty list, `[]`: it
   is left off the page.
3. **Add your photos** to `images/pages/<address>/` (WebP, at most 2400 px wide, under 1 MB) and put their paths
   under `land`, always four: the first is the large hexagon. Each needs a few words saying what it shows.
   Only photos we may publish.
4. **Look at it** before it is live: `GATHERING_PREVIEW=1 npm run build`, then `npm run preview`, and open
   `/iceland-2028/`. (In PowerShell: `$env:GATHERING_PREVIEW=1; npm run build; npm run preview`.) Something
   missing? The build stops and says which file and which fact.
5. **Go live:** set `"live": true`, add the gathering to the list in [`gatherings.js`](../gatherings.js) (the home
   page's "Upcoming Gatherings"), run `python3 scripts/check-site.py` after a build, and push. The page is online
   about two minutes later.

| Fact | What it is |
|---|---|
| `place`, `year` | Make the name: "The Gathering Iceland 2028" |
| `headline` | The two lines of the big title |
| `dates` | As people read them: "June 5–9, 2028" |
| `starts`, `ends` | First and last day, `2028-06-05`. Dates not set yet: `starts` is the year, `ends` its 31 December |
| `country` | Two letters: `IS`, `PT`, `CZ` |
| `description` | One or two sentences for search engines and link previews |
| `button` | The orange button: its words and where it goes (tickets, or the waiting list) |
| `partners` | `{ "name": "…", "logo": "images/pages/iceland-2028/logo.webp", "link": "https://…" }` |
| `team` | `{ "name": "…", "photo": "images/pages/iceland-2028/ana.webp", "link": "https://…" }` |
| `lang` | Only for a page that is not in English: `"pt"`, `"es"`. The fixed texts stay in English |

This repository is public: no email addresses, phone numbers, unannounced dates or prices.

A gathering that needs more than this (as `/czechia` does) can get its own page in `src/pages/`.
When it is over, move it to the archive with the `site-page` skill.
