# The Gathering card pack — "Ink Field"

Selected per journey step via
`JourneyStep.config["template_pack"] = "the-gathering"`. Branded to
[the-gathering.earth](https://the-gathering.earth) from the design system in
`specs/the-gathering-style.zip` (`style.md`).

## The direction

The brand's six hand-painted flourishes carry the card. A different plate is
drawn per render from a shuffled deck, so a conversation publishing a thumbnail,
a header and three quote cards gets five different grounds without anyone
choosing them — the same mechanism `audax-os` uses.

## Files

| File | Size | Notes |
|---|---|---|
| `thumbnail.html` | 1280×720 | plate from the right, masked off the type |
| `linkedin_header.html` | 1200×627 | mirrored — plate from the left |
| `quote_square.html` | 1080×1080 | ground alternates light/dark through a deck |
| `podcast_cover.html` | 3000×3000 | the one card allowed the full plate, unmasked |
| `_base_card.html` | — | tokens, both grounds, the plate, cells, shrink-to-fit |
| `assets/washes/ink-*.jpg` | — | the six plates, from `gathering/img/ink/` |
| `assets/logotype-*.png` | — | the designed lockup, ink and white colourways |

## The legibility contract

**Read this before adding a plate or editing a layout.** The plate is chosen at
render time, so no layout may depend on which one lands. A card that looks right
against a sparse plate and unreadable against a dense one is broken, not unlucky.

1. **Mask the plate, never veil it.** These are green strokes on cream at full
   strength. Dropping them to a low opacity greys the brushwork and reads as a
   mistake; the site's own `--tg-ink-opacity` of 4.5–7% is for a page read at
   arm's length, not a card met two inches wide in a feed. Every card that sets
   type over a plate defines its own mask so the ink dies out before the words.
2. **The blend mode follows the ground.** Multiplied into canvas the plates keep
   full strength. On deep green, multiplying loses them entirely and screening
   blows the ground out to white — so on green they are *overlaid*, which keeps
   the ground and lifts the brushwork through it.
3. **Cells and attributions sit on the ground**, never on raw artwork.

## Known cost

Six plates is a small deck: a prolific show will repeat visibly within a month.
Worth deciding early whether more get commissioned or repetition is accepted.
Every render also decodes a full-bleed JPEG — measurably slower than a type-only
pack, still well inside the render budget.

## Checking a change

`TheGatheringPackTest` in `metis_apps/coherence/tests/test_iris_cards.py` covers
the draws, the ground balance and the contract's opacity. For how it looks:

```
/app/coherence/iris/cards/thumbnail/preview/?pack=the-gathering&conversation=<id>
```
