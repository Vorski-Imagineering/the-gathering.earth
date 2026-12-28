---
name: canva-to-template
description: Onboard a Canva design (a post, a carousel, a story, any fixed-size page) as reusable HTML templates in brand/instagram, matched to Canva side by side. Use when someone shares a Canva link or design id and says "make this a template", "onboard this Canva file", "move this off Canva", "rebuild this carousel", "match our template to Canva", or asks why a template doesn't look like its Canva original.
---

# Canva design to reusable template

Turns one Canva design into templates in `brand/instagram/templates/iris/cards/the-gathering/`
that anyone can fill with new words and photos, and that look the same as Canva. Read
`brand/instagram/README.md` first (setup, post files, the slides built so far), and follow the
`instagram-post` skill for rendering and the `hexagons` skill for any hexagon.

The method in one line: **copy Canva's numbers, never place by eye, and check every slide beside
Canva's own export until they match.** Each round, show the person the side-by-side and let them
point at what is off; they see things a pixel count misses.

**This repository is public.** Canva designs are full of photos of real people and partners'
logos. Those go to the LDA Drive, never here (step 3). Brand graphics (washes, renders, lockups,
marks) may come here.

## 1. Open the design and agree what to build

- From the link: a `canva.com/design/<ID>/...` URL holds the design id (`DAH...`); a short
  `canva.link/...` link goes through the Canva connector's `resolve-shortlink`.
- `read-design` with `fields: ["design_metadata", "page_metadata", "thumbnails"]` for the title,
  page count, size and a look at every page. Never edit the person's design.
- Show the person the pages and agree: which pages become templates, what each slide is called
  (`snake_case`, like `camp_venue`), and which parts are **fields** (words, photos, logos that
  change each time) and which are **fixed** (header, washes, hexagon layout). Check
  the gallery (`brand/instagram/gallery/`, made from `catalogue.json`): reuse a component or one
  of its named patterns (lockup, header, hexagon cells, photo slots, washes) where Canva reuses one.
  Several carousels of one kind (camp announcements) share one base template, as
  `_camp_slide.html` does.

## 2. Get Canva's exact geometry

`read-design` with `open_transaction: true` and `filter.fields: ["design_content"]` returns every
element with its true box. The transaction is **only for reading**: never call `edit-design` on
it, never commit; it expires by itself. Read it page by page (`page_indices`) if the design is
long. From it take, per element:

| Canva gives | Use it as |
|---|---|
| `left`, `top`, `width`, `height` | `position:absolute` with those px (the page is 1080 × 1350) |
| `rotation` | `transform: rotate(<deg>deg)` |
| text `fontSize`, `lineHeight`, `letterSpacing`, `fontWeight`, `color`, `textAlign` | `font-size` px, `line-height` as is, `letter-spacing` **in em** (Canva's `-0.003` is `-0.003em`), weight (light 300, normal 400, semibold 600, bold 700) |
| `fontRef` | An id with no name. Map it by the brand: titles **Newsreader**, subheadings and the lockup **Red Hat Display**, body **Red Hat Text** (`brand/README.md`). Same `fontRef` = same font across pages |
| an image's `imageBox` (`left`, `top`, `width`, `height`, inside the element) | **The crop.** An outer box at the element's position with `overflow:hidden`, and inside it the `<img>` at the imageBox's left/top/width/height (`max-width:none`). Not `object-fit`: it scales evenly and crops, and the crop is part of the design |
| `flipX` / `flipY` | `transform: scaleX(-1)` / `scaleY(-1)` on the img |
| `recoloring` on an image, or a wash that looks tinted | Canva's duotone: use the pack's `duotone_filter` tag (country colour for shadows, white for highlights). The API often doesn't report it; check the thumbnail |
| a shape's SVG `paths` and `viewBox` | Use Canva's own path (as a `clipPath` in object-bounding-box units), never a hand-drawn polygon. Hexagons: the `hexagons` skill |
| groups | Their children carry the true boxes; the group is only the frame |

Write the numbers into the template with a short comment naming the Canva element, so the next
person can see where they came from.

## 3. Get the images

Canva's media preview URLs are signed and too small, and can't be resized (they answer 403). To get
every image at full size:

1. `copy-design` the design to a scratch copy named `TEMP – image export for HTML templates (safe to
   delete)`. Never touch the original.
2. In the copy, add one page per image, holding that image alone at its own size (capped at 2048 px),
   via an editing transaction on **the copy only**; commit it there.
3. `export-design` the copy as PNG and download the pages (`curl` each URL into the scratchpad).
4. Sort them:
   - **Photos of people, venues and partner logos** → the synced LDA Drive folder,
     `✨ The Gathering LDA/Canva migration/images/` (copy into the local sync path, as the parent
     project's CLAUDE.md says). Posts name them `drive:Canva migration/images/<name>.png`.
   - **Brand graphics** (washes, location renders, marks) → `assets/washes/`, `assets/renders/`,
     `assets/marks/` in the pack, named `canva-<what>.png`.
5. Tell the person the scratch design can be deleted, and record a to-do for it.

Also export the original design as PNG at 1080 × 1350 (`export-design`), one file per page, into the
scratchpad (for example `<scratchpad>/canva/<design>/01.png ...`). That is the "Canva" side of every
comparison.

## 4. Build the templates

- One file per slide, extending the shared base (`_slide.html` or a base like `_camp_slide.html`),
  with a comment at the top: what the slide is, the Canva design and page, and its fields.
- Fields come from the post file; give each a placeholder so an empty field still renders (a
  labelled grey box for a photo). The country colour comes from `countries.json`.
- Add two posts in `posts/`:
  - `<name>-example.json`: **placeholders only** (no `drive:` paths). Its renders are committed and
    show the template to everyone.
  - `<name>-canva-images.json`: Canva's own words and its images through `drive:` paths, to match
    Canva exactly. Its output folder must be in `brand/instagram/.gitignore` before the first render.
- Render both (`python3 render.py posts/<name>-canva-images.json posts/<name>-example.json`).

## 5. Compare side by side, and repeat

```bash
python3 compare.py <scratchpad>/canva/<design> posts/<name>-canva-images/
```

That writes `compare-with-canva.png` beside the render: Canva on the left, ours on the right, a row
per slide. For a close look at one band of every slide (a header, a title, a list), stack them at
full size:

```bash
python3 compare.py <scratchpad>/canva/<design> posts/<name>-canva-images/ --zoom 0,0,1080,260
```

Look at it yourself first, then show it to the person (SendUserFile, rendered). Do send it in the chat as soon as the first one is made (a path is not showing it), and say plainly where it still differs before asking whether it is accepted. Check, slide by slide:

- edges and alignments: does each text start at the same x, the same top, wrap at the same word?
- type: same size, weight, colour, letter spacing, and the same *cut* of the font (see pitfalls);
- lines and rules: the same length and position;
- images: the same crop, the same tint, no pale box around a picture;
- spacing between repeated shapes (hexagon gaps) even, as in Canva.

Fix from the numbers (step 2), render, compare again. Keep going until the person says it matches.
Where we choose to differ from Canva, write it in the README's "Where ours differs from Canva".
For the lockup and header, use a named pattern (see "Patterns" under the pitfalls); any other
difference, ask the person, don't decide it silently.

## 6. Finish

- **Catalogue:** add the template to `brand/instagram/catalogue.json` (slides, fields, size, Canva
  file, `status`, `taken_by`, example post) and any new shared piece or named pattern as a
  component with its `detect` pattern and a `preview` box. Set `status` to `matching` while the
  person checks the side-by-side, and `matched` when they say it matches. `render.py` refuses to
  render while a slide or shared piece is missing from it. Then `python3 catalogue.py gallery`.

- Run `python3 index.py` (in `brand/instagram/`) and commit `INDEX.md`. If the design brings a new
  header (or another piece several templates share), give it its own base template or include and
  a line in `PATTERNS` in `index.py`, so the index names it.

- README: add the slides to "The slides built so far" (each slide, its fields, its Canva page) and
  any deliberate differences.
- Render the `*-example.json` posts and commit their PNGs with the templates. A change to a shared
  piece (`_slide.html`, `_header.html`, `_lockup.html`, `_base_card.html`) touches every carousel:
  render all the example posts and compare each of them, not just the one being built.
- Keep the comparison sheets out of Git (they show Canva's photos). If the team should see them,
  copy them to the LDA Drive, `Canva migration/<name>-compare-with-canva.png`.
- Record what is left (missing renders, open choices, the scratch design to delete) as to-dos with
  `python3 .imagineering/holon add artifact --type to-do ... --why "..."`.
- Commit; push only after the `public-review` skill and the person's yes.

## Pitfalls we hit

- **Placing by eye.** Every mismatch the person spotted (dates not top-aligned, uneven hexagon gaps,
  a rule the wrong length, a logo too small) came from guessed positions. Use Canva's numbers.
- **The "squiggle" cut off mid-page.** A wash scaled with `object-fit: cover` and masks never looks
  right. Use Canva's own image with Canva's `imageBox`: the whole image, scaled evenly, cropped by the
  frame.
- **"Is that the same font?"** Newsreader has optical sizes. Without the `opsz` axis in the Google
  Fonts link, large titles get the heavy text cut instead of Canva's fine display cut. The pack loads
  `Newsreader:ital,opsz,wght@0,6..72,200..800;...`; keep it.
- **A pale band or box around an image.** Canva exports with an off-white ground (251, not 255). Put
  `mix-blend-mode: multiply` on the element and `filter: brightness(1.02)` so the ground disappears.
  On a **rotated** element, set the blend on the rotated box itself: the rotation isolates the blend
  of anything inside it.
- **Canva cuts one logo into two pieces** (a turned figure and a wordmark, both cropped from the same
  image). Do the same: two fields (`logo`, `figure`) cut once from the partner's file in Drive.
- **Patterns, not one-offs, not one-size.** The lockup and header are shared elements
  (`_lockup.html`, `_header.html`) in the official logo's proportions, used in a few named patterns
  (the standard header; the camp header). Match a new design to an existing pattern. When several
  templates share a new arrangement, add it as a named pattern of the shared piece. Don't copy a
  one-off hand-made variation (the cover's enlarged mark), and don't force one pattern everywhere.
  Ask the person when unsure which it is.
- **Django scope.** `{% with %}` ends at `{% endwith %}`: anything set inside it (`as render_url`) is
  gone after it. Close the `with` after the last use.
- **CSS order.** A later `<style>` block in the page wins at the same specificity; make the slide's
  own rule more specific (`.c-title.cj-title`) rather than adding `!important`.
- **Counting files on Drive.** The shell's `ls` may be an alias that prints columns; count with
  `/bin/ls -1 | wc -l`. The LDA folder in Drive is a shortcut: copy into
  `My Drive/✨ The Gathering LDA` itself, never into a new folder of the same name.
- **Background-removed photos.** When Canva shows a person cut out (the camp leader), use the
  `remove-background` skill and keep the cut-out in Drive.
