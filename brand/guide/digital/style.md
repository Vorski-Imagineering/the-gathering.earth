# The Gathering — brand brief

Generated from the live product: every value below is read from the stylesheets
the product itself runs on, at the moment this file was requested.

- Page: https://view.the-gathering.earth/brand/gathering/
- Stylesheet (every token tier, in cascade order): https://view.the-gathering.earth/brand/gathering/style.css
  — its The Gathering values apply inside `data-app="gathering"`: put it on
  `<html>` or `<body>`, or you get the shared platform palette and fonts instead.

Exported from The Gathering Design System (Figma). The values below are the ones this site runs on: the palette and scales live in the platform token tier, the brand-only additions under a --tg- prefix, and every asset is served from the URL shown beside it.

The Gathering's design system: colour, type, shape, icons and ink — everything needed to build UI in this brand.

## Rules

- Two grounds, only two: warm canvas (--cream) or deep forest green (--green-900). No pure-white page background.
- Every block title carries exactly one olive accent phrase, with at most one italic word inside it. Nowhere else.
- At most one orange element per page — that is the tickets action.
- Media is hexagonal or a cut-edge band. Rectangles are for text cards.
- Cards are either hairline-bordered on white or shadowed — never both.
- Radii from 4 / 8 / 12 / 16 or a pill; shadows green-tinted, never black.
- Buttons are pills, caps, +5% tracking, with invitational copy.
- Ink sits behind content, never over paragraphs.
- Icons are tinted by masking a coloured box so `color` drives the hue — never a filter. Use a plain <img> when the icon should keep its native dark colour.
- Motion is 0.16–0.25s ease. Hover darkens, press is scale(0.97), focus is the olive ring. No bounces, no infinite loops, no parallax; prefers-reduced-motion is honoured.
- Only the four brand families load; no fallback font should be visible.
- No emoji.

## Colour

Warm and desaturated — earth, not jewel tones. No neon, no purple gradients. Two grounds, only two: the warm canvas and the deep forest green. A section on green remaps its own tokens; children are never recoloured by hand.

| Token | Value | Role | Note |
|---|---|---|---|
| `--olive-600` | `#989B4B` | Brand hue | Olive. The one brand colour; accents, rules, ticks, the invitational CTA. |
| `--olive-400` | `#b8bb78` | Brand hue on dark | The same hue lifted for the green ground. |
| `--green-900` | `#192F2B` | Ground / ink | Deep forest green. Body text on canvas, and the second ground. |
| `--cream` | `#F6F7EE` | Canvas (page background) | Warm off-white. No pure-white page backgrounds. |
| `--orange-500` | `#F84C01` | Accent — one per page | The single loudest element: tickets, and nothing else. |
| `--tg-turquoise` | `#347a9d` | Link | The kit's link / “connect” hue. |

### Supporting hues

Verbatim from the kit's colors.css. The platform tier has no
equivalent, so they are introduced here as Gathering primitives and
referenced only from Gathering's own theme and components.

--tg-turquoise is the kit's link/"connect" hue. It is the same value as
the platform's --cat-steel-600, which Outreach uses as an accent; it is
restated under its brand name rather than borrowed, because a
categorical holon colour and a brand link colour are different things
that happen to agree today.

| Token | Value | Note |
|---|---|---|
| `--tg-turquoise` | `#347a9d` |  |
| `--tg-turquoise-soft` | `#a8daca` |  |
| `--tg-clay` | `#d4a36b` |  |
| `--tg-earth-red` | `#853b1d` |  |
| `--tg-beige` | `#eae1ca` |  |

### The primaries this file borrows

Restating the palette is exactly what the header refuses to do, so
these are not copies: each names the platform token and carries the
kit's value only as a *fallback*. Wherever the platform tier is
loaded — every product page — the platform token wins and there is
one source of truth. An IRIS card is the one place it is not loaded:
it is a standalone document Playwright renders with this file inlined
and nothing else, so the fallback is what keeps the card correct
without retyping the palette into iris/cards/the-gathering (#332).

| Token | Value | Note |
|---|---|---|
| `--tg-green-900` | `#192F2B` |  |
| `--tg-canvas` | `#F6F7EE` |  |
| `--tg-olive-600` | `#989B4B` |  |
| `--tg-olive-400` | `#b9bb72` | The kit's card olive, a shade greener than the platform ramp's --olive-400 (#b8bb78). The card pack is its only consumer, so it is declared at the kit's value rather than moving the platform step. |

### Card-pack tints

Retyped inside iris/cards/the-gathering until #332; declared here so
the cover images and the product read one file. Derived rather than
transcribed: each is the ink stepped towards the canvas, so they stay
correct if either ground moves. The card's old literals were
#2c443f / #2c4a42 / #4a5f5a / #b7c4bf / #d6ded9.

| Token | Value | Note |
|---|---|---|
| `--tg-ink-soft` | `color-mix(in oklab, var(--tg-green-900) 90%, var(--tg-canvas))` |  |
| `--tg-ink-muted` | `color-mix(in oklab, var(--tg-green-900) 88%, var(--tg-canvas))` |  |
| `--tg-ink-faint` | `color-mix(in oklab, var(--tg-green-900) 76%, var(--tg-canvas))` |  |
| `--tg-sage-300` | `color-mix(in oklab, var(--tg-green-900) 26%, var(--tg-canvas))` |  |
| `--tg-sage-200` | `color-mix(in oklab, var(--tg-green-900) 13%, var(--tg-canvas))` |  |

### Rules and grounds

The hairline is the kit's, expressed as a mix off the ink so it stays
correct if the ground moves. The olive tick that prefixes eyebrows,
caps-list items and lockups is the same line everywhere.

| Token | Value | Note |
|---|---|---|
| `--tg-hairline` | `color-mix(in oklab, var(--green-900) 12%, transparent)` |  |
| `--tg-hairline-dark` | `color-mix(in oklab, var(--white) 16%, transparent)` |  |
| `--tg-rule` | `#b8bb78` |  |
| `--tg-photo-gradient` | `linear-gradient(90deg, var(--green-900) 0%, color-mix(in oklab, var(--green-900) 82%, transparent) 26%, color-mix(in oklab, var(--green-900) 45%, transparent) 48%, transparent 72%)` | Deep-green protection gradient for text over photography. Copy stays inside the left ~40%, which is where this is still opaque. |

### Country colours

Not platform tokens — each is one Gathering location's own accent, used only in that location's logo lockup (divider and tagline) and nowhere else in shared UI.

| Location | Value | Note |
|---|---|---|
| Portugal | `#989B4B` | Olive green — the primary brand hue, reused. |
| Mexico | `#109367` | Green, based on the flag. |
| USA | `#4240BF` |  |
| Guatemala | `#347A9D` | Blue, based on the flag. |
| Czechia | `#1566BC` |  |
| Pakistan | `#3F925B` |  |

## Type

All four families load from the Google Fonts CDN in one request (web/app/templates/shell/_fonts_css.html); the files are not hosted here.

Put these in your `<head>`:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400&family=Red+Hat+Display:wght@300;400;500;600;700;900&family=Red+Hat+Text:wght@300;400;500;700&family=Red+Hat+Mono:wght@300;400;500;700&display=swap">
```

| Family | Token | Weights | Job |
|---|---|---|---|
| Newsreader | `--font-serif` | 300 · 400 · 500 · 600 · 700, italic 300 · 400 | Block titles. Sentence case, never caps. |
| Red Hat Display | `--font-ui` | 300 · 400 · 500 · 600 · 700 · 900 | Intros, lockups, caps lists, buttons, icon labels — and all platform UI. |
| Red Hat Text | `--font-body` | 300 · 400 · 500 · 700 | Body, nav, annotations. The kit wants it for body text; shared UI keeps Display. |
| Red Hat Mono | `--font-mono` | 300 · 400 · 500 · 700 | Eyebrows, tags, meta. Uppercase, +0.08em. |

Each family's specimen page has a “Get font” / download button — that is where the TTFs come from. All four are SIL OFL 1.1, so self-hosting them is allowed.

### Scale

A flagged step is one where the system's value differs from the token shared Gathering components currently use. This page shows the system's values; the components have not been moved.

| Style | Family | Size | Weight | Tokens | Differs from |
|---|---|---|---|---|---|
| Title | Newsreader | `80px` | regular | `--tg-fs-title-hero, --tg-ls-display` | `--tg-ls-title` (`-0.03em`) |
| Title | Red Hat Display | `80px` | light | `--tg-fs-title-hero, --tg-w-light, --tg-ls-display` | `--tg-ls-title` (`-0.03em`) |
| Heading | Red Hat Display | `32px` | regular | `--tg-t-heading` | |
| Subheading | Red Hat Display | `24px` | regular | `--tg-t-subheading` | |
| Body large | Red Hat Text | `20px` | regular | `--tg-t-body-lg` | |
| Body (default) | Red Hat Text | `16px` | regular | `--tg-t-body-default` | `--tg-t-body` (`18px`) |
| Body small | Red Hat Text | `12px` | regular | `--tg-t-body-sm` | |

### The one flourish

Every block title carries a single olive accent phrase, with at most one italic word inside it — and nowhere else on the page.

```html
<h1 class="tg-title">The Gathering is a living experiment
  <span class="tg-accent">in <em>regenerative</em> culture</span></h1>
```

## Shape

The hexagon is the primary shape — photos, icon tiles, content cells, the host CTA. Media is hexagonal or a cut-edge band; rectangles are for text cards.

| Constant | Tokens | Note |
|---|---|---|
| Spacing scale | `--space-1: 4px`, `--space-2: 8px`, `--space-3: 12px`, `--space-4: 16px`, `--space-6: 24px`, `--space-8: 32px`, `--space-12: 48px`, `--space-16: 64px` | The steps in use. |
| Radii | `--radius-sm: 4px`, `--radius-md: 8px`, `--radius-lg: 14px`, `--radius-full: 999px` | Only these, plus pills and circles. |
| Hexagon | `--tg-hex-ratio: 1.1255`, `--tg-hex-clip: polygon(50% 0%, 100% 27.6%, 100% 72.1%, 50% 100%, 0% 71.9%, 0% 27.6%)` | height = ratio × width. Fixed, everywhere. |
| Honeycomb overlap | `--tg-hex-overlap: 0.189` | Rows overlap vertically by this fraction of a cell. |
| Hairline border | `--tg-hairline: color-mix(in oklab, var(--green-900) 12%, transparent)`, `--tg-hairline-dark: color-mix(in oklab, var(--white) 16%, transparent)` | The ink at 12%, never a grey (-dark on green). |
| Shadows | `--elev-0: none`, `--elev-1: 0 1px 2px rgb(25 47 43 / .06)`, `--elev-2: 0 2px 8px -2px rgb(25 47 43 / .10)`, `--elev-3: 0 8px 24px -8px rgb(25 47 43 / .18)` | Soft and green-tinted, never black. |
| Ink opacity | `--tg-ink-opacity: 0.07`, `--tg-ink-opacity-subtle: 0.045` | The full step, or the subtle one for a band. |
| Photo protection gradient | `--tg-photo-gradient: linear-gradient(90deg, var(--green-900) 0%, color-mix(in oklab, var(--green-900) 82%, transparent) 26%, color-mix(in oklab, var(--green-900) 45%, transparent) 48%, transparent 72%)` | Left→right green; copy stays inside the left 40%. |

## Voice

Warm, visionary, communal. Collective “we/us”, turning to “you” for invitations.

Invitational, not transactional: “Become a host”, “Read the DNA” — not “Buy now”, “Submit”.

Headlines sentence case, labels uppercase mono, buttons caps.

Phrases: “Connect for action”, “No spectators”, “Each participant is a co-creator”, “The DNA”, “Invitation to host”

## Assets

Every URL below is absolute and unhashed, so it keeps working across deploys.

- Mark: https://view.the-gathering.earth/static/gathering/img/marks/logo-mark-olive.svg

### Backdrops

The decorative motifs the product picks from, one per page.

- https://view.the-gathering.earth/static/gathering/img/ink/ink-1.jpg
- https://view.the-gathering.earth/static/gathering/img/ink/ink-2.jpg
- https://view.the-gathering.earth/static/gathering/img/ink/ink-3.jpg
- https://view.the-gathering.earth/static/gathering/img/ink/ink-4.jpg
- https://view.the-gathering.earth/static/gathering/img/ink/ink-5.jpg
- https://view.the-gathering.earth/static/gathering/img/ink/ink-6.jpg

### Logo marks

One mark, five files: the same hexagon path with a different fill. logo-mark.svg and brand-icon-white.svg are painted currentColor, so they take the colour of whatever they sit in (brand-icon-white is the small 35×40 cut, and its name is a misnomer — it is not a white file). The -dark, -olive and -white files have their fill baked in. The white mark doubles as the mask shape for lockups and solid hexagon marks.

- https://view.the-gathering.earth/static/gathering/img/marks/brand-icon-white.svg
- https://view.the-gathering.earth/static/gathering/img/marks/logo-mark-dark.svg
- https://view.the-gathering.earth/static/gathering/img/marks/logo-mark-olive.svg
- https://view.the-gathering.earth/static/gathering/img/marks/logo-mark-white.svg
- https://view.the-gathering.earth/static/gathering/img/marks/logo-mark.svg

### Amenity icons

Site facilities. Thin, rounded, single-weight line work, drawn in olive-600.

- https://view.the-gathering.earth/static/gathering/img/icons/camping.svg
- https://view.the-gathering.earth/static/gathering/img/icons/community-kitchens.svg
- https://view.the-gathering.earth/static/gathering/img/icons/ellipse-ring.svg
- https://view.the-gathering.earth/static/gathering/img/icons/food-vendors.svg
- https://view.the-gathering.earth/static/gathering/img/icons/forest.svg
- https://view.the-gathering.earth/static/gathering/img/icons/gathering-spaces.svg
- https://view.the-gathering.earth/static/gathering/img/icons/parking.svg
- https://view.the-gathering.earth/static/gathering/img/icons/power.svg
- https://view.the-gathering.earth/static/gathering/img/icons/showers.svg
- https://view.the-gathering.earth/static/gathering/img/icons/ticket-16.svg
- https://view.the-gathering.earth/static/gathering/img/icons/ticket.svg
- https://view.the-gathering.earth/static/gathering/img/icons/toilets.svg
- https://view.the-gathering.earth/static/gathering/img/icons/wifi.svg
- https://view.the-gathering.earth/static/gathering/img/icons/yingyang.svg

### DNA marks

The six DNA themes, each in two files — and the pair is a ground, not a weight: the -600 file is filled olive-600 for the canvas, the plain file olive-400 for the green ground. Shown here on the ground each one is for.

- https://view.the-gathering.earth/static/gathering/img/icons/dna/action-600.svg
- https://view.the-gathering.earth/static/gathering/img/icons/dna/action.svg
- https://view.the-gathering.earth/static/gathering/img/icons/dna/belonging-600.svg
- https://view.the-gathering.earth/static/gathering/img/icons/dna/belonging.svg
- https://view.the-gathering.earth/static/gathering/img/icons/dna/celebration-600.svg
- https://view.the-gathering.earth/static/gathering/img/icons/dna/celebration.svg
- https://view.the-gathering.earth/static/gathering/img/icons/dna/co-creation-600.svg
- https://view.the-gathering.earth/static/gathering/img/icons/dna/co-creation.svg
- https://view.the-gathering.earth/static/gathering/img/icons/dna/nature-600.svg
- https://view.the-gathering.earth/static/gathering/img/icons/dna/nature.svg
- https://view.the-gathering.earth/static/gathering/img/icons/dna/weaving-600.svg
- https://view.the-gathering.earth/static/gathering/img/icons/dna/weaving.svg

### Programme marks

Ten programme categories — the illustrative set, heavier than the amenity icons.

- https://view.the-gathering.earth/static/gathering/img/icons/program/art.svg
- https://view.the-gathering.earth/static/gathering/img/icons/program/celebration.svg
- https://view.the-gathering.earth/static/gathering/img/icons/program/circles.svg
- https://view.the-gathering.earth/static/gathering/img/icons/program/dance.svg
- https://view.the-gathering.earth/static/gathering/img/icons/program/dialogue.svg
- https://view.the-gathering.earth/static/gathering/img/icons/program/networking.svg
- https://view.the-gathering.earth/static/gathering/img/icons/program/presentations.svg
- https://view.the-gathering.earth/static/gathering/img/icons/program/thinktank.svg
- https://view.the-gathering.earth/static/gathering/img/icons/program/wellness.svg
- https://view.the-gathering.earth/static/gathering/img/icons/program/workshops.svg

### Masks

Band edges and section shapes, shown here as silhouettes stretched to a band — they are used as mask/clip shapes, not drawn, and all carry preserveAspectRatio="none" so they stretch to any box.

- https://view.the-gathering.earth/static/gathering/img/masks/cut-mask-bottom.svg
- https://view.the-gathering.earth/static/gathering/img/masks/cut-mask-top.svg
- https://view.the-gathering.earth/static/gathering/img/masks/dna-background.svg
- https://view.the-gathering.earth/static/gathering/img/masks/dna-section-mask.svg
- https://view.the-gathering.earth/static/gathering/img/masks/mask-1.svg
- https://view.the-gathering.earth/static/gathering/img/masks/mask-2.svg

### Ink

Hand-painted flourishes, multiplied into the ground, always behind content and never over paragraphs.

- https://view.the-gathering.earth/static/gathering/img/ink/green-wash.jpg
- https://view.the-gathering.earth/static/gathering/img/ink/ink-1.jpg
- https://view.the-gathering.earth/static/gathering/img/ink/ink-2.jpg
- https://view.the-gathering.earth/static/gathering/img/ink/ink-3.jpg
- https://view.the-gathering.earth/static/gathering/img/ink/ink-4.jpg
- https://view.the-gathering.earth/static/gathering/img/ink/ink-5.jpg
- https://view.the-gathering.earth/static/gathering/img/ink/ink-6.jpg

### UI icon sprite

This is the set the site renders, and the set outside sites should use. It is one file — every page here inlines those same bytes — and each icon is also cut to a standalone SVG below it. A cross-origin <use href="…/icons.svg#icon-globe"> renders nothing, in every browser, no matter what CORS headers the file carries — that is the SVG spec, not a server setting. Fetch the sprite once, inject it into your own document, then reference the symbols same-origin. /static/ sends Access-Control-Allow-Origin: * so the fetch is allowed.

- Sprite: https://view.the-gathering.earth/static/common/img/icons.svg

## Using this brief

Link the stylesheet — https://view.the-gathering.earth/brand/gathering/style.css — before any stylesheet of your own:
it declares the cascade layers. It carries the token tiers only (colours, type,
spacing, radii, shadows), not the product's component CSS. The full page,
with every swatch and specimen rendered, is https://view.the-gathering.earth/brand/gathering/.

