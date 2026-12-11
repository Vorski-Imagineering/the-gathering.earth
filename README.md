# the-gathering.earth

The Gathering's website, and the work around it. This repository is public: GitHub Pages serves it
straight from `main` (the repository root).

- **Now:** https://vorski-imagineering.github.io/the-gathering.earth/ (a draft, not indexed).
- **Later:** once the move from Canva is done, add a `CNAME` file with `the-gathering.earth` and point
  the domain's DNS in Cloudflare at GitHub Pages, as audax.earth and coherence.tv do.

Everything here is public, including the project's records in `.imagineering/`. Contact details,
finance files and anything private stay out (see `AGENTS.md`).

## The site

| File | What it is |
|---|---|
| `index.html` | The home page. Change a sentence here. |
| `home-figma.html`, `home-figma.css` | The home page as the designer drew it in Figma (The Gathering ReBrand, page UPDATE, frame Home), built next to `index.html` to compare. Its photos are in `images/figma/`. |
| `gatherings.js` | The upcoming gatherings list, shown on every page. Each one disappears by itself after its last day. |
| `site.css` | The few styles the pages need beyond the style kit. |
| `brand/` | The brand guidelines (full guide, digital guide, brand kit, logos, icons). Start with `brand/README.md`. |
| `style/` | The brand's style kit (fonts, colours, icons, hexagons). Read `style/README.md` before adding anything new; don't change it here. |
| `images/` | Photos from past Gatherings (real people only, no stock or AI-made photos), plus the backgrounds and shapes exported from the Figma master file "The Gathering ReBrand": `dna-background.jpg`, `programme-ink.jpg`, `host-ink.jpg`, the two logo hexagons and the yin-yang. |

The home page is a first draft (11 Dec 2026) from the Canva design "The Gathering": Canva's wording,
with typos fixed and repeated blocks merged. Links to other pages (`/dna`, `/host-invite`) work only
once the domain points here.

The plan for the move from Canva, the list of all pages and the archive script are in
[Documents/website-migration](Documents/website-migration/README.md).

To view it locally: `python3 -m http.server 8080`, then open http://localhost:8080.
