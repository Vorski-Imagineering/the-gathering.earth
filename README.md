# the-gathering.earth

The Gathering's website, its brand and its templates. This repository is **public**, and
GitHub Pages serves it from `main` about a minute after a push:
https://vorski-imagineering.github.io/the-gathering.earth/ (a draft, not indexed). The domain
the-gathering.earth still shows the Canva site until we switch it.

## Start here

You don't need to read this file. Open Claude Code in this folder and paste:

> I'm <your name>. Run `python3 scripts/setup.py`, tell me what's missing, then show me what's
> waiting on me in METIS and the Exit Canva plan, and give me the prompt for my next action.

**The work lives in METIS**, not here: the quest **Exit Canva**, with its missions and actions,
who does each and by when:
https://app.the-gathering.earth/the-gathering-global/quests/. Each action has a prompt to paste
into Claude Code. The same plan, with every prompt, is in
[Documents/exit-canva/README.md](Documents/exit-canva/README.md). **Deadline: Friday 18 December
2026.**

Every session ends the same way: Claude ticks the box, commits, runs the `public-review` skill and
asks you before it pushes. Then you mark the action Done in METIS. Stuck, or need a
decision? Claude writes it as a `Question:` line under the page in
`Documents/website-migration/test-results.md`; tell Victor, and go on with a step that doesn't
wait on it.

## The skills Claude uses here

| Skill | For |
|---|---|
| `rebuild-page` | Rebuilding one Canva page as ours, step by step, with a side-by-side against Canva |
| `test-page` | Testing a page: automatic checks, side by side, phone, tablet and laptop |
| `site-page` | Everyday changes: words, images, links, a new page, a new gathering |
| `canva-images` | Getting an image out of Canva at full size |
| `canva-to-template`, `instagram-post`, `hexagons`, `remove-background` | The Instagram templates and their graphics |
| `public-review` | Before every push: checks nothing private goes public |

## What's in the folder

| Where | What |
|---|---|
| `index.html`, `site.css`, `gatherings.js` | The home page; `gatherings.js` is the upcoming gatherings list |
| `<page>/index.html` | Each rebuilt page (`sitemap/`, `dna/` …) |
| `_layout/site.json`, `layout.css` | The shared header, menu and footer: change the menu in `site.json`, then run `python3 scripts/build-layout.py` |
| `images/` | The site's photos and graphics, as WebP (`images/pages/<page>/` from Canva) |
| `brand/`, `style/` | The brand guide, logos and icons; the style kit (fonts, colours, hexagons). Start with `brand/README.md` |
| `brand/instagram/` | The Instagram templates (`INDEX.md` lists them) |
| `scripts/` | `setup.py`, `build-layout.py`, `compare-page.py`, `check-site.py` |
| `Documents/` | The Exit Canva plan, the website plan, the test plan and its results |
| `_shared/` and the dated folders (`2024-…`, `guatemala/`, `connect-for-action/` …) | **The archive**: the old Canva pages, kept exactly as they were. Don't edit them; the list is in `Documents/website-migration/README.md` |
| `.imagineering/` | The project's records (Imagineering); change them only through `python3 .imagineering/holon` |

## Never here

Anything private: contact details, emails, finance, keys, people's photos we have no right to
publish, unannounced plans. They go in The Gathering LDA Drive or The Gathering Global. The
`public-review` skill checks for them before every push.

To view the site locally: the "site" preview in the Claude app, or `python3 -m http.server 8768`
and http://127.0.0.1:8768/.
