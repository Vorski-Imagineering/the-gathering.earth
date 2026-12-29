# Test results: the active pages

Problems found while testing, one line each, under the page. How to test and how to write a line:
[test-plan.md](test-plan.md). Screenshots go in the LDA Drive (`Website/test screenshots/`).

`- [ ] must fix | later — what is wrong — where (section, device) — found by, date`

## `/`

- [x] parts A and B — 29 Dec 2026, Claude: passes at 390, 768, 1024 and 1440 px; every sentence of the Canva design is on the page, except the USA and Mexico gatherings, which are over

## `/dna`

- [x] later — The "Invitation to host" buttons went to a page that was not built — found by Claude, 11 Dec 2026.
      `/host-invite` is built
- [ ] must fix — On a phone the DNA section's top edge was a tall dark peak, in Firefox (Vivo V27e, upright) — found
      by Claude, 11 Dec 2026; confirmed by Zainab, 2026-12-17. Fixed 29 Dec 2026: the mask's height is now written out
      in site.css, where `auto` let the browser stretch it to the whole section. Firefox 151 on a computer at 390 px
      now draws the same edge as Edge. Still to confirm on the phone
- [x] by design — The hexagons in the DNA section show only the icon and name (e.g. "Belonging"); the text
      of each sits outside the hexagon, in the gap between it and the next one — DNA section (phone
      upright, Vivo V27e, Firefox; fine sideways) — found by Zainab, 2026-12-17.
      The shared hexagon kit stacks them this way on narrow screens on purpose (text below the
      hexagon); Zainab chose to leave it, 2026-12-17

## `/host-invite`

- [x] parts A and B — 29 Dec 2026, Claude: passes at 390, 768, 1024 and 1440 px; every sentence of the Canva design is on the page, except the hidden "Theory of Change" page
- [ ] later — "In 2026, The Gathering is coming to Portugal, the USA, Mexico and Czechia" is out of date; and Canva's typos are kept: "organisaing", "create spark collaborations" — found by Claude, 29 Dec 2026

## `/partner`

- [x] parts A and B — 29 Dec 2026, Claude: passes at 390, 768, 1024 and 1440 px; every sentence of the Canva design is on the page
- [ ] later — "Partner up with us!" had no link in Canva; it goes to invite.the-gathering.earth. Canva's typos are kept: "The Gathering takes brings us together", "while find this is their place" — found by Claude, 29 Dec 2026

## `/podcasts`

- [x] parts A and B — 29 Dec 2026, Claude: passes at 390, 768, 1024 and 1440 px; every sentence of the Canva design is on the page
- [ ] later — World of Wisdom, Political Hope and Vine Permaculture link to the same Spotify episode, as in Canva — found by Claude, 29 Dec 2026

## `/czechia`

## `/portugal`

## `/portugal-pt`

## `/brand`

## `/sitemap`
