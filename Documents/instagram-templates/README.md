# Social post templates: the agreed list

The post types we keep, and so the templates we rebuild off Canva. Agreed 17 December 2026 by
comparing three lists: "Types of Social Media Posts" (Drive), the tracking sheet "Locations,
Templates, Assets : ReBrand 2025", and the catalogue of 15 "For METIS" templates
([`brand/instagram/catalogue.json`](../../brand/instagram/catalogue.json)).

How to build one: the `canva-to-template` skill. How to make a post from one: the
`instagram-post` skill. This repository is public: photos of people and partners' logos stay in
the LDA Drive and go in through `drive:` paths.

**Taking a template:** put your name in its row, tick each step as it is done, commit. One person
per template. A template is done when the person who asked for it has seen the side-by-side with
Canva and said it matches.

## Decisions (17 Dec 2026)

- **6 Posts Grid:** dropped (it was in the sheet only).
- **Local reel cover** (camp and gathering leader interview): the same template as the camp lead
  interview cover.
- **Venue carousel, question card, ask for testimonials, values stories:** dropped, because
  neither the post-types list nor the sheet names them.
- **Wide video covers:** dropped; left to YouTube.
- **Global and local versions are one template.** A country setting changes the country colours,
  logo and so on per design; the template stays the same.

## The agreed list: 10 templates to keep

| # | Template | Size | Status | Taken by |
|---|---|---|---|---|
| 1 | Gathering announcement carousel | 4:5 | matching | Victor |
| 2 | Camp announcement carousel | 4:5 | matching | Victor |
| 3 | Gathering announcement post (2 versions) | 4:5 | matched | Zainab |
| 4 | Testimonial and quote (2 versions), global and local | 4:5 | matched | Zainab |
| 5 | Interview post (4 versions) | 4:5 | matched | Zainab |
| 6 | Single photo, global and local | 4:5 | matched | Zainab |
| 7 | Photo carousel, global and local | 4:5 | matched | Zainab |
| 8 | Info card (2 layouts; Canva page 4 dropped) | 4:5 | matched | Zainab |
| 9 | Camp lead interview cover (also the local reel cover) | 9:16 | matched | Zainab |
| 10 | Tall video covers (3 colours): reel covers for global videos | 9:16 | matching | Zainab |

Numbers here are new; the catalogue ids are the stable names.

## Dropped

| Template | Why |
|---|---|
| 6 Posts Grid (sheet only, never a "For METIS" template) | Dropped |
| Venue carousel (`venue-carousel`, `DAHdbENeAnE`) | Not named in either list |
| Question card (`question-card`, `DAHdbP5boW8`) | Not named in either list |
| Ask for testimonials (`ask-for-testimonials`, `DAHdbIvAnTM`) | Not named in either list |
| Values stories (`values-stories`, `DAHdbB_v3NY`) | Not named in either list |
| Wide video covers (`video-cover-wide`, `DAHdbKrrpHU`) | Left to YouTube |

They are marked `dropped` in `catalogue.json` and left out of the gallery.

## To check

- The Drive list has 10 types, not the 12 the Exit Canva plan says.
- `venue-carousel` shares its Canva source with the quote template, which looks like a slip.
- Wasay's Canva notes on interview, info card and testimonial pages were in the old checklist,
  now in The Gathering Global; ask there before building those.

## Each template, step by step

- [ ] Look at every page in Canva; agree the fields and the slide names
- [ ] Canva's geometry read (positions, sizes, fonts, image crops)
- [ ] Images exported at full size: people and logos to Drive, brand graphics to `assets/`
- [ ] Templates built on the shared pieces; the README's slide list updated
- [ ] Example post and Canva-images post in `posts/`
- [ ] Side-by-side with Canva shown; fixes made; the person says it matches
- [ ] Example renders committed
- [ ] One real post made from it
