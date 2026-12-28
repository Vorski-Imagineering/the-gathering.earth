#!/usr/bin/env python3
"""Set Canva's slides beside ours, one row per slide, to check a template by eye.

    python3 compare.py CANVA_DIR posts/<post>/ [-o OUT.png] [--names "Cover,Venue,..."]
    python3 compare.py CANVA_DIR posts/<post>/ --zoom 0,0,1080,300   # a strip, full size

CANVA_DIR holds Canva's export of the design, one PNG per page (export-design,
PNG, 1080 x 1350), in page order by file name. posts/<post>/ holds our render
(01-<card>.png, 02-...). Slides are paired in order.

Without --zoom it writes a sheet at 480 x 600 per 4:5 slide (540 x 960 per 9:16 page), Canva on the left.
With --zoom x0,y0,x1,y1 it crops that box from every slide at full size and
stacks Canva above ours, for checking a header, a title or a line closely.

The output goes in posts/<post>/compare-with-canva.png (or -o). It is ignored by
Git: Canva's pages often show people. Keep a copy in the LDA Drive,
"Canva migration/", if the team should see it.
"""
import argparse
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # Pillow comes with the .venv (requirements.txt)
    import os
    py = HERE / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if py.exists() and pathlib.Path(sys.prefix).resolve() != py.parents[1].resolve():
        os.execv(py, [str(py), __file__, *sys.argv[1:]])
    sys.exit("Needs Pillow: set up the .venv as README.md says")


def font(size):
    for f in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "C:/Windows/Fonts/arialbd.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if pathlib.Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("canva_dir", type=pathlib.Path)
    ap.add_argument("ours_dir", type=pathlib.Path)
    ap.add_argument("-o", "--out", type=pathlib.Path)
    ap.add_argument("--names", help="comma-separated slide names for the labels")
    ap.add_argument("--zoom", help="x0,y0,x1,y1: crop this box at full size instead")
    a = ap.parse_args()

    canva = sorted(a.canva_dir.glob("*.png"))
    ours = sorted(p for p in a.ours_dir.glob("[0-9][0-9]-*.png"))
    if not canva or not ours:
        sys.exit(f"Found {len(canva)} Canva pages and {len(ours)} slides of ours")
    if len(canva) != len(ours):
        print(f"Note: {len(canva)} Canva pages, {len(ours)} of ours; pairing the first {min(len(canva), len(ours))}")
    names = a.names.split(",") if a.names else [p.stem.split("-", 1)[-1] for p in ours]
    out = a.out or a.ours_dir / ("compare-zoom.png" if a.zoom else "compare-with-canva.png")
    f, pad, head = font(24), 16, 44
    pairs = list(zip(canva, ours))

    if a.zoom:
        box = tuple(int(v) for v in a.zoom.split(","))
        w, h = box[2] - box[0], box[3] - box[1]
        sheet = Image.new("RGB", (w + 2 * pad, len(pairs) * (2 * h + head + 2 * pad) + pad), "#e6e6e0")
        d = ImageDraw.Draw(sheet)
        y = pad
        for i, (c, o) in enumerate(pairs):
            d.text((pad, y + 8), f"{i + 1}  {names[i]}: Canva above, ours below", fill="#192F2B", font=f)
            y += head
            sheet.paste(Image.open(c).convert("RGB").crop(box), (pad, y)); y += h + 4
            sheet.paste(Image.open(o).convert("RGB").crop(box), (pad, y)); y += h + 2 * pad - 4
    else:
        # Each page keeps its own proportions: 480 x 600 for a 4:5 post, 540 x 960 for a tall 9:16 cover.
        sizes = []
        for c, o in pairs:
            cw, ch = Image.open(c).size
            H = 600 if cw / ch > 0.7 else 960
            sizes.append((round(H * cw / ch), H))
        Wmax = max(w for w, _ in sizes)
        sheet = Image.new("RGB", (pad * 3 + Wmax * 2, sum(head + h + pad for _, h in sizes) + pad), "#e6e6e0")
        d = ImageDraw.Draw(sheet)
        y = pad
        for i, ((c, o), (W, H)) in enumerate(zip(pairs, sizes)):
            d.text((pad, y + 8), f"{i + 1}  {names[i]}: Canva", fill="#192F2B", font=f)
            d.text((pad * 2 + Wmax, y + 8), "Ours (HTML template)", fill="#347A9D", font=f)
            sheet.paste(Image.open(c).convert("RGB").resize((W, H), Image.LANCZOS), (pad, y + head))
            sheet.paste(Image.open(o).convert("RGB").resize((W, H), Image.LANCZOS), (pad * 2 + Wmax, y + head))
            y += head + H + pad
    sheet.save(out)
    print(out)


if __name__ == "__main__":
    main()
