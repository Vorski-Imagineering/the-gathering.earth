# The Gathering — style guide

Everything a coding agent needs to build UI in this brand. The CSS, fonts, icons and
ink assets ship in `style/`. Extracted from *The Gathering Design System* (Figma),
whose reference page is a 1440px homepage; the values here are that page's, made responsive.

```html
<link rel="stylesheet" href="/style/style.css">
```

```
style/
  style.css      entry point — link this (imports everything below)
  base.css       element defaults, fluid type
  patterns.css   the .tg-* classes — skim its header once
  example.html   working page using every pattern — copy from it
  tokens/        colors · typography · spacing · fonts (@font-face)
  assets/        fonts/ icons/ ink/ masks/ + logo marks
```

**Rules:** use semantic tokens (`--text-primary`, `--accent`, `--surface-inverse`) over raw
hexes; compose `.tg-*` classes before writing new CSS; never add a font, hue or radius that
isn't listed here. No photography ships with the kit — supply the project's own.

---

## Colour

Full 50→950 ramps in `style/tokens/colors.css`.

| Role | Token | Hex |
|---|---|---|
| Brand hue | `--olive-green-600` | `#989B4B` |
| Brand hue on dark | `--olive-green-400` | `#B9BB72` |
| Ground / ink | `--dark-green-900` | `#192F2B` |
| Canvas (page bg) | `--olive-green-50` | `#F6F7EE` |
| Accent — **one per page** | `--orange-500` | `#F84C01` |
| Link | `--turquoise` | `#347A9D` |

Semantic aliases: `--surface-canvas` `--surface-card` `--surface-inverse` `--text-primary`
`--text-secondary` `--text-muted` `--accent` `--highlight` `--border-subtle` `--rule-accent`.

**Two grounds, only two:** warm off-white canvas, and deep forest green. Put `.tg-dark` on
any section on green — it remaps the tokens so titles, accents, rules, buttons and cards flip
automatically. Don't recolour children by hand.

```html
<div class="tg-dark"><div class="tg-container"><section class="tg-section">…</section></div></div>
```

Palette is warm and desaturated — earth, not jewel tones. No neon, no purple gradients.

## Type

| Family | Token | Job |
|---|---|---|
| Newsreader (serif) | `--font-serif` | block titles. Sentence case, never caps |
| Red Hat Display | `--font-display` | intros, lockups, caps lists, buttons, icon labels |
| Red Hat Text | `--font-text` | body, nav, annotations |
| Red Hat Mono | `--font-mono` | eyebrows, tags, meta — uppercase, +0.08em |

| Style | Spec | Class |
|---|---|---|
| Block title | Newsreader 400 · 80px / 100% / −3% | `.tg-title` |
| Intro | Red Hat Display 400 · 28px / 1.32 · max 538px | `.tg-intro` |
| Body | Red Hat Text 400 · 20px / 1.4 (18/16 when dense) | `.tg-body` |
| Caps list | Red Hat Display 48/48 uppercase; name 400, meta 300 olive | `.tg-caps-list` |
| Lockup | Red Hat Display 24/24; wordmark 600 | `.tg-lockup`, `.tg-rule-item` |
| Nav | Red Hat Text 16px | `.tg-nav` |
| Button | Red Hat Display 500 · CAPS · +5% | `.tg-btn` |
| Eyebrow / tag | Red Hat Mono · 14/12px · CAPS · +8% | `.tg-eyebrow`, `.tg-tag` |

Sizes clamp down fluidly; the numbers above are the desktop maxima.

**The one flourish** — every block title carries a single olive accent phrase, with at most
one italic word inside it. Nowhere else:

```html
<h1 class="tg-title">The Gathering is a living experiment
  <span class="tg-accent">in <em>regenerative</em> culture</span></h1>
```

`.tg-accent` and `<em>` resolve to olive-600 on light, olive-400 on dark. Don't hard-code either.

## Layout

- 4px scale: `--space-1…11` (4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128 · 160).
- `.tg-container` = 1440 canvas with 60px margins, shrinking to 20px on phones.
- `.tg-section` = 160px between blocks. 36px title→intro, 40px intro→body and body→button.
- `.tg-split` = the canonical block: title+intro left (538px), running body right (650px).
- Radii **4 / 8 / 12 / 16** only, plus pills and circles. Shadows soft and green-tinted
  (`--shadow-xs…lg`), never black. Hairline borders `rgba(25,47,43,.12)`.
- Cards are **either** hairline-bordered on white **or** shadowed — not both.

## Patterns

Class list is documented at the top of `style/patterns.css`. The ones you'll use:

**Buttons** — pill, caps, `.tg-btn` + variant + size (`--sm` 40 / default 50 / `--lg` 60):

```html
<a class="tg-btn tg-btn--action tg-btn--lg" href="#">Invitation to host</a>
```

| Variant | Colour | When |
|---|---|---|
| (none) | dark green | ordinary primary action |
| `--action` | olive | the invitational CTA — most common |
| `--outline` | hairline, fills on hover | secondary |
| `--tickets` | orange | one per page, the most important action |
| `--ghost` | bare | tertiary / in-card |

Copy is invitational: "Become a host", "Read the DNA" — not "Buy now", "Submit".

**The olive rule** (`.tg-rule-item`) — 1px olive vertical line + two lines of Display 24/24.
The same construction serves the logo, slogan, dates and location tags.

**Eyebrow** (`.tg-eyebrow`) — mono caps with the olive tick.

**Hexagons** — the primary shape, height = 1.1255 × width. Photos, icon tiles, content
cells, the host CTA.

```html
<div class="tg-hex tg-hex--soft"><img src="…" alt="…"></div>
```

`.tg-hex` is a plain polygon clip and works anywhere. `.tg-hex--soft` is the exact Figma
silhouette and **requires this pasted once per document** — without it the element clips to
nothing (an SVG clipPath can't be referenced across files in Chrome):

```html
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
  <clipPath id="tg-hex-clip" clipPathUnits="objectBoundingBox"><path d="M0.4937 0.0002 C0.5064 -0.0007 0.5195 0.0014 0.5313 0.0059 L0.9643 0.2264 C0.9853 0.2382 0.9991 0.2574 1.0 0.2795 V0.7206 C0.9969 0.7554 0.9738 0.7668 0.9434 0.7831 C0.8089 0.8551 0.6687 0.9194 0.5341 0.9915 C0.5048 1.0034 0.4846 0.9992 0.4573 0.9870 C0.3145 0.9225 0.1769 0.8378 0.0345 0.7714 C0.0127 0.7577 0.0019 0.7427 0.0 0.7189 V0.2761 C0.0025 0.2546 0.0149 0.2394 0.0345 0.2270 C0.0742 0.2020 0.1322 0.1769 0.1759 0.1544 C0.2732 0.1045 0.3715 0.0560 0.4687 0.0059 C0.4763 0.0030 0.4854 0.0008 0.4937 0.0002 Z"/></clipPath>
</defs></svg>
```

Icon+text hexes (`.tg-hex-tile`) are white with olive-600 icons on light, deep green with
olive-400 icons on dark — `.tg-dark` switches that. `.tg-honeycomb` tiles them: rows of
`.tg-honeycomb-row`, alternate rows `--offset`.

**Icons** — single-colour SVGs, tinted by masking a coloured box so `color` drives the hue.
Never use a filter.

```html
<span class="tg-icon" style="mask-image:url(/style/assets/icons/Forest.svg);
                     -webkit-mask-image:url(/style/assets/icons/Forest.svg)"></span>
```

Use plain `<img>` when the icon should keep its native dark colour. Missing an icon? Match
the thin, rounded, single-weight line style — Lucide is the closest match; flag substitutions.

**Photo bands** — full-bleed image with a cut-shape edge, plus a left→right green protection
gradient when text sits on top. Keep copy inside the left 40%.

```html
<section class="tg-photo-band tg-photo-cut-top tg-photo-gradient">
  <div class="tg-photo-media"><img src="…" alt=""></div>
  <div class="tg-container"><div class="tg-photo-copy"><h2 class="tg-title">…</h2></div></div>
</section>
```

**Ink** (`.tg-ink` inside `.tg-ink-host`) — hand-painted flourishes, full-bleed, multiplied,
always behind content, never over paragraphs.

**Header / footer** — `.tg-header` is lockup · slogan · nav · one button, 100px tall.
`.tg-footer` is the same inverted, with social icons where the nav was.

## Motion & states

0.16–0.25s ease. Hover = darker fill (outline buttons fill in, nav goes olive). Cards lift
4px with a softer shadow. Press = `scale(0.97)`. Focus = olive ring `--shadow-focus`, already
wired to `:focus-visible` — never remove it. No bounces, no infinite loops, no parallax.
`prefers-reduced-motion` is honoured in `base.css`.

## Voice (for any copy you write)

Warm, visionary, communal. Collective "we/us", turning to "you" for invitations. Signature
phrases: *Connect for action · No spectators · Each participant is a co-creator · The DNA ·
Invitation to host*. Headlines sentence case, labels uppercase mono, buttons caps. **No emoji.**

## Assets (`style/assets/`)

- `fonts/` — Newsreader, Red Hat Display / Text / Mono. Wired up in `tokens/fonts.css`.
- `logo-mark.svg` (uses `currentColor`) + `-dark` / `-white` / `-olive`. The white one
  doubles as the mask shape for the lockup and solid hexagon marks.
- `icons/` — amenities (Forest, Camping, Showers, Toilets, WiFi, Power, Parking, Food
  Vendors, Community Kitchens, Gathering Spaces, ticket); `icons/dna/` six DNA marks;
  `icons/program/` ten programme marks; `icons/social/`.
- `ink/` — five flourishes + `green-wash.jpg`.
- `masks/` — `cut-mask-top/bottom.svg` for band edges, plus `mask-1/2.svg`,
  `dna-section-mask.svg`. All carry `preserveAspectRatio="none"` so they stretch to any box.

## Before calling a screen done

- [ ] Only the four brand families load; no fallback font is visible.
- [ ] Each block title has one olive accent phrase, at most one italic word.
- [ ] At most one orange element on the page.
- [ ] Ground is canvas or deep green — no pure-white page background.
- [ ] Media is hexagonal or a cut-edge band; rectangles only for text cards.
- [ ] Radii from 4/8/12/16 or a pill; shadows green-tinted.
- [ ] Buttons are pills, caps, +5%, with invitational copy.
- [ ] Ink sits behind content; focus rings visible on both grounds; no emoji.
