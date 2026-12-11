---
name: instagram-post
description: Make an Instagram post or carousel for The Gathering from the HTML templates in brand/instagram, rendered to 1080 x 1350 PNGs. Use when someone asks for an Instagram post, a carousel, a camp announcement, a Gathering announcement, "make the slides for <camp/country>", or to change, fix or add a template, or to compare a template with its Canva original.
---

# Instagram posts

The templates live in `brand/instagram/`. Read its `README.md` first: setup, the post file, the
slides each carousel has, and how ours differ from Canva. Everything with a look follows the brand
(`brand/README.md`); hexagons follow the `hexagons` skill.

## Making a post

1. **Set up once** if `brand/instagram/.venv` is missing (README, "Set up once").
2. **Start from an example.** Copy `posts/gathering-announcement-example.json` (5 slides) or
   `posts/camp-announcement-example.json` (6 slides) to a new name in `posts/`, and fill in the
   words: country, dates, year, names, texts. `country` picks the colour and the lockup
   (`templates/iris/cards/the-gathering/countries.json`).
3. **Photos and partner logos come from Drive, never from this repository.** It is public. Ask the
   person where the photos are in The Gathering LDA Drive and use `drive:<path inside ✨ The
   Gathering LDA>`. Add the post's output folder to `brand/instagram/.gitignore` before rendering,
   so renders with people in them are never committed. A slide that wants the person without the
   background (the camp leader) gets `"cutout": true`; see the `remove-background` skill.
4. **Render** with `python3 render.py posts/<name>.json` (from `brand/instagram/`), then look at
   every PNG yourself before showing it: text running out of its box, a photo cropped through a
   face, a word alone on a line. Fix and render again.
5. **Show the person the PNGs** and say where they are. They post them on Instagram themselves.

## Changing a template

`brand/instagram/INDEX.md` says which templates use which header and shared piece: check it before
changing one, and run `python3 index.py` after.

To build templates from a new Canva design, or to match one to Canva again, use the
`canva-to-template` skill.


- Place things from the Canva original's numbers, not by eye: read the Canva design's element
  boxes (the Canva connector's read-design, with an editing transaction opened only to read, never
  committed) and copy their `left`, `top`, `width`, `height`, font sizes and image crops.
- A change to `_slide.html`, `_camp_slide.html`, `_header.html` or `_lockup.html` touches every
  slide: render both example posts and look at all of them.
- A new slide template or shared piece goes into `catalogue.json` first (`render.py` refuses
  otherwise); after rendering the examples, rebuild the gallery with `python3 catalogue.py gallery`.
- After a change, render both `*-example.json` posts and commit their PNGs with the templates, so
  the examples always show the current templates. Those examples use placeholders only.
- Compare with Canva side by side (Canva's export on the left, ours on the right) when matching a
  Canva original; keep such comparisons in Drive (`Canva migration/`) if they show people.

## Before pushing

This repository is public and GitHub Pages serves it. Check what would go for photos of people,
contact details or anything from Drive (see `CLAUDE.md`, "Before every push"), and push only on
the person's yes.
