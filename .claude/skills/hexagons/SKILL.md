---
name: hexagons
description: Work with The Gathering's hexagons, the brand's main shape, on web pages, slides, Instagram cards and print. Use whenever a page or template has hexagons (photos in hexagons, hexagons that hold text or icons, honeycombs), when copying a hexagon layout from the live site, Canva or Figma, or when hexagons look wrong (wrong proportions, sharp corners, text spilling out, breaking on narrow screens).
---

# Hexagons

There is **one** hexagon. It was traced from the live site (Canva): pointy top and bottom,
softly rounded corners, **height = 1.1297 × width**. Every hexagon on every page, slide and
card uses it. Don't draw another: no CSS polygon of your own, no other ratio, no stretching
to fit text.

## Where it lives

The kit is in this repository, `style/`, and its guide is `style/README.md`, section "Hexagons". Read that first.

| File | Use it for |
|---|---|
| `style/assets/hex/hex.svg` (+ `-white`, `-currentcolor`) | The shape as a file: masks, print, slides, image editors |
| `style/assets/hex/hex-defs.html` | The clip shape, pasted once per HTML page after `<body>` |
| `style/patterns.css`, section 7 | `.tg-hex` (photo), `.tg-hx` (holds content), `.tg-hx--tile`, `.tg-comb` |
| `style/hex.js` | Honeycomb layout that fits any width |
| `style/hex-check.js` | The check below |

## Building

- **A photo:** `<div class="tg-hex tg-hex--soft"><img …></div>`.
- **Text or icons in a hexagon:** `.tg-hx` with `.tg-hx-head`, `.tg-hx-body` and `.tg-hx-foot`
  (or `.tg-hx--tile` for an icon and a label). Size it only through `--hx-w`; type and
  padding scale with it. Never give a content hexagon a fixed height or let text set its
  height.
- **A honeycomb:** a `.tg-comb` with `data-comb` options and `hex.js`. Give each hexagon its
  place in the design (`data-c` in half-column steps, `data-r` the row) and the comb re-flows
  on narrower screens by itself: rows, then a ladder, then one column, then a stack.
- **Copying a designer's layout** (Canva page, Figma frame): measure the hexagons' left, top
  and width at 1440px, then `w` = width, `gap` = column pitch − width, `left` = the leftmost
  hexagon's left, `data-c` = (left − `left`) ÷ (pitch ÷ 2), `data-r` = row. Use the
  design's own font sizes as fractions of the hexagon's width (body text on the live DNA:
  15.75px in a 483px hexagon = `.0326 × --hx-w`). Use the live wording exactly.
- **Backgrounds and ink** sit under the hexagons: in their own layer with `z-index: 0` and
  `pointer-events: none`, the content above it.
- **Slides, Instagram cards, print:** mask or clip with `hex.svg`, at its own ratio. The
  Instagram templates (`brand/instagram/templates/iris/cards/_hex_defs.html`)
  still carry the older Figma shape (1.1255); move them onto `hex-defs.html` when they are
  next worked on.

## Measuring the live site

The local mirror of the live home page (the website archive, or a mirror under the session
scratchpad) holds Canva's own geometry. Canva draws each hexagon as `div.hWv4NA` with an SVG
clip path; the page scrolls inside `div.ZRRuDw`, and a section is only drawn once it has
been scrolled near (set that element's `scrollTop`, wait a second, then read
`getBoundingClientRect()` of the hexagons and their text). Figma's master file ("The
Gathering ReBrand") is the second source; its hexagons are a slightly different shape, so take
positions from it but keep the one shape.

## Checking

Before showing anyone a page with hexagons, open it and run `style/hex-check.js` in the
browser console (paste it, or `fetch` and `eval` it). It opens the page at nine widths from
320 to 1440px and reports, for every honeycomb, the layout used, hexagons off the ratio,
text spilling out of its hexagon, hexagons on top of each other, and sideways scrolling.
Everything should be 0. Then look at it yourself at 1440px, about 1000px and a phone.
