# The Gathering brand

Everything about the 2025 ReBrand, in one place, for whoever works on the website.
Start with the full guide; the digital guide has the exact colour, type and spacing values.

| Where | What | From |
|---|---|---|
| `guide/brand-guidelines-rebrand-2025.md` | **The Brand Guidelines, ReBrand 2025**: the full text of the designer's guide (logo, colour, type, photos, voice), with its pictures | The Gathering Brand Guidelines document (Google Docs), as kept in METIS |
| `guide/digital/style.md` | The **digital brand guide**: every token value the live site runs on, and the rules | https://view.the-gathering.earth/brand/ (METIS), saved 11 Dec 2026 |
| `guide/digital/style.css` | The same, as one stylesheet with every token tier | https://view.the-gathering.earth/brand/gathering/style.css |
| `guide/digital/brand.json` | The same, as data (logo, colour, type, shape, assets, rules, voice) | https://view.the-gathering.earth/brand.json |
| `kit/` | The short **Brand Kit**: `BRAND_GUIDE.md`, `brand-tokens.json`, the logo mark in four colours, UI icons, two ink washes | The_Gathering_Brand_Kit.zip |
| `logos/*.svg` | The logo lockups as SVG (see below) | Figma, The Gathering ReBrand |
| `logos/png/transparent/`, `logos/png/with-background/` | The designer's logo files as PNG: The Gathering, Global, LDA, Connect For Action and each edition, in the variants as delivered | The Gathering - Logo Types - ReBrand2025 (both zips) |
| `icons/` | The icon set METIS and the site use (`icons.svg` sprite, each icon on its own, the TGG hexagon in dark and white) | view.the-gathering.earth |
| `instagram/` | **Instagram templates**: our posts and carousels as HTML templates, rendered to PNG (see `instagram/README.md`) | Rebuilt from the Canva templates, Dec 2026 |
| `../style/` | The website's style kit: fonts, tokens, icons (DNA, programme, amenities), ink, masks | the-gathering-style.zip |

The digital guide in `guide/digital/` is a snapshot: METIS generates it from the live stylesheets, so the
page at view.the-gathering.earth/brand/ wins if they differ.

## The short version

| Use | Value |
|---|---|
| Deep forest (text, dark ground) | `#192F2B` |
| Olive (the brand colour) | `#989B4B` |
| Warm canvas (page ground) | `#F6F7EE` |
| Orange, for ticket and join-list buttons only | `#F84C01` |
| Titles | Newsreader |
| Subheadings, labels, buttons | Red Hat Display |
| Body text | Red Hat Text |

- Don't recolour or rearrange the logo. Use the white version on dark, and keep it off photos unless there is a gradient behind it.
- Photos: real people at The Gathering. No AI-made or stock people.
- Olive on a light ground is for lines and shapes, not for small text: it is too pale to read.

## Logos (SVG)

The Gathering's logo lockups, exported as SVG from the designer's master in Figma
(The Gathering ReBrand, the logo sheet on the FINAL page), 11 Dec 2026. Text is outlined, so no font is needed.

Each lockup comes in two versions:
- `--on-light.svg`: forest wordmark and mark, for white, canvas and light edition grounds.
- `--on-dark.svg`: white wordmark and mark, for forest, olive and dark edition grounds.

| File | Lockup |
|---|---|
| `the-gathering` | The core logo |
| `the-gathering-connect-for-action` | With the slogan |
| `the-gathering-<edition>` | With the edition's name in its colour: portugal, usa, czechia, guatemala, mexico, pakistan |

Twelve came straight from Figma. Four were rebuilt from their pair because Figma's plan limit stopped the export:
Portugal and Mexico on light, Czechia and Pakistan on dark. Each pair has identical shapes and differs only in its
colours, which follow the file's colour variables. The country colours, four shades each, are in
`style/tokens/colors.css` and described in `style/README.md` (Country colours).

Don't recolour or rearrange the logo. Keep it at least 180 px wide on screen, and use the hexagon on its own where there isn't room.

**Gathering of Tribes.** The Portugal gathering's own name, as two lockups from the same Figma file
(UPDATE page): `gathering-of-tribes` and `gathering-of-tribes-portugal-2027`, each on light and on dark.
On light, the words are forest and the line and "Portugal 2027" olive, like the other lockups.

The country colours appear in four other places, which must agree with `style/tokens/colors.css`:
`guide/digital/brand.json`, `kit/brand-tokens.json`, `kit/BRAND_GUIDE.md` (the accent only) and the
Instagram kit's `countries.json`.

