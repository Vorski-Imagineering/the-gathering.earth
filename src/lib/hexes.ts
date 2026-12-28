/* One spacing rule for every hexagon group on the pages rebuilt from Canva: the gap between two
   neighbouring edges is the same all round, whatever the sizes. Lengths are pixels on Canva's
   1366px page. The brand hexagon is a regular one with rounded points, so its edges face 0, 30 and
   90 degrees and the distance between two edges is measured along those directions. */
export const RATIO = 640.532 / 567.013;          // height / width of the brand hexagon
export type Place = [x: number, y: number, w: number];   // left, top, width of an upright hexagon
const S = Math.sqrt(3) / 2;
/** An upright hexagon from its centre. */
export const at = (cx: number, cy: number, w: number): Place => [cx - w / 2, cy - (w * RATIO) / 2, w];
/** How far down the centre of a neighbour sits, `dx` to the side, so that the slanted edges are `gap` apart. */
export const down = (w1: number, w2: number, dx: number, gap: number) => ((w1 + w2) / 2 + gap - Math.abs(dx) / 2) / S;

/** The eight photos of an edition: one on top, two, three, and a big one on each side.
    `cx` is the middle, `w` the small and `big` the large width. In the order of the photos. */
export function edition(cx: number, w: number, big: number, gap: number): { at: Place[]; h: number } {
  const p = w + gap, q = p * S, y = (w * RATIO) / 2;
  const dx = p + (w + big) / 2 + gap - p / 2;            // big photo beside the middle row
  const by = y + 2 * q - down(big, w, dx - p, gap);      // and resting on the bottom row
  const top = Math.max(0, (big * RATIO) / 2 - by);
  const a = (x: number, cy: number, s: number) => at(x, cy + top, s);
  return { h: 2 * (y + q) + top, at: [a(cx - dx, by, big), a(cx, y, w), a(cx - p / 2, y + q, w), a(cx + p / 2, y + q, w), a(cx + dx, by, big),
    a(cx - p, y + 2 * q, w), a(cx, y + 2 * q, w), a(cx + p, y + 2 * q, w)] };
}

/** Three photos down each side of a page, the middle one `dx` further in. */
export function sides(w: number, edge: number, dx: number, gap: number, page = 1366): { at: Place[]; h: number } {
  const d = down(w, w, dx, gap), y = (w * RATIO) / 2;
  const col = (cx: number, s: number) => [0, 1, 2].map((i) => at(cx + (i === 1 ? s * dx : 0), y + i * d, w));
  return { h: 2 * (y + d), at: [...col(edge, 1), ...col(page - edge, -1)] };
}
