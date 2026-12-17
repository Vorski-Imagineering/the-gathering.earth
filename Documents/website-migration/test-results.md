# Test results: the active pages

Problems found while testing, one line each, under the page. How to test and how to write a line:
[test-plan.md](test-plan.md). Screenshots go in the LDA Drive (`Website/test screenshots/`).

`- [ ] must fix | later — what is wrong — where (section, device) — found by, date`

## `/`

## `/dna`

- [ ] later — The "Invitation to host" buttons go to `../host-invite/`, which is not built yet (Canva's
      went to invite.the-gathering.earth) — Host section and header — found by Claude, 11 Dec 2026
- [ ] must fix — On a phone the DNA section's top edge is a tall dark peak (the home page's mask) — DNA
      section at 390 px; confirmed upright on Vivo V27e, Firefox (fine sideways) — found by Claude, 11 Dec 2026; confirmed by Zainab, 2026-12-17.
      A fix went live 2026-12-17 (site.css: the mask keeps its natural edge below 1100 px) and works in
      a 375 px preview and in Chrome on the real phone (Vivo V27e, upright: peak gone), but the peak is
      STILL THERE in Firefox on the same phone: to be fixed. Not being worked on now (Zainab,
      2026-12-17); it is Firefox only, so look at how Firefox draws the stacked mask layers
- [x] by design — The hexagons in the DNA section show only the icon and name (e.g. "Belonging"); the text
      of each sits outside the hexagon, in the gap between it and the next one — DNA section (phone
      upright, Vivo V27e, Firefox; fine sideways) — found by Zainab, 2026-12-17.
      The shared hexagon kit stacks them this way on narrow screens on purpose (text below the
      hexagon); Zainab chose to leave it, 2026-12-17

## `/host-invite`

## `/partner`

## `/podcasts`

## `/czechia`

## `/portugal`

## `/portugal-pt`

## `/brand`

## `/sitemap`
