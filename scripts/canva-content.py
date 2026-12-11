#!/usr/bin/env python3
"""Turn a Canva read-design dump into a short, readable list per design page: every text with its
font size, weight, colour and box, every image with its Canva media ID, and every link.

    python3 scripts/canva-content.py <dump.json> [--page dna] [-o words.md]

<dump.json> is what the Canva connector's read-design returns with open_transaction: true and
filter.fields ["design_content"] (when the answer is too long, the app saves it to a file: pass
that file). The transaction is only for reading: never edit or commit it.

With --page it also says, for each image, where its web copy is in images/pages/ (from
images/pages/index.csv), or that it is missing. Canva's words are printed exactly as Canva holds
them: copy them from here, never retype them.
"""
import argparse
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(path):
    d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    return d.get("design_content", d)


def walk(elements, out, depth=0):
    for e in elements:
        box = f"{e.get('left', 0):.0f},{e.get('top', 0):.0f} {e.get('width', 0):.0f}×{e.get('height', 0):.0f}"
        rot = f" rot {e['rotation']:.0f}°" if e.get("rotation") else ""
        t = e.get("type")
        if t == "text":
            for r in e.get("textRegions", []):
                f = r.get("formatting", {})
                style = (f"{f.get('fontSize', '?')}px {f.get('fontWeight', '')} {f.get('fontStyle', '')} "
                         f"{f.get('color', '')} lh {f.get('lineHeight', '')} ls {f.get('letterSpacing', 0)} "
                         f"{f.get('textAlign', '')} font {f.get('fontRef', '').split(',')[0]}").replace("  ", " ")
                link = f" LINK {f['link']}" if f.get("link") else ""
                out.append(("text", box + rot, style + link, r.get("characters", "")))
        media = (e.get("fill") or {}).get("media") if isinstance(e.get("fill"), dict) else None
        if media and media.get("mediaId"):
            ib = media.get("imageBox", {})
            crop = f"imageBox {ib.get('left', 0):.0f},{ib.get('top', 0):.0f} {ib.get('width', 0):.0f}×{ib.get('height', 0):.0f}"
            extra = " recoloured" if media.get("recoloring") else ""
            extra += " flipX" if (e.get("fill") or {}).get("flipX") else ""
            out.append(("image", box + rot, crop + extra, media["mediaId"]))
        for path in e.get("paths") or []:  # an image inside a shape: a torn-edge frame, a hexagon
            pm = (path.get("fill") or {}).get("media")
            if pm and pm.get("mediaId"):
                ib = pm.get("imageBox", {})
                vb = e.get("viewBox", {})
                out.append(("image", box + rot, f"in a shape (viewBox {vb.get('width', 0):.0f}×{vb.get('height', 0):.0f}), "
                            f"imageBox {ib.get('left', 0):.0f},{ib.get('top', 0):.0f} {ib.get('width', 0):.0f}×{ib.get('height', 0):.0f}",
                            pm["mediaId"]))
        if e.get("children"):
            walk(e["children"], out, depth + 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dump")
    ap.add_argument("--page", help="the site page (dna, portugal...) to find its images in images/pages/")
    ap.add_argument("-o", "--out")
    a = ap.parse_args()
    d = load(a.dump)
    files = {}
    idx = ROOT / "images" / "pages" / "index.csv"
    if a.page and idx.exists():
        for row in csv.DictReader(idx.open(encoding="utf-8")):
            files.setdefault(row["canva id"], row["file"])
    lines = [f"# {d.get('title', '')}", ""]
    for n, p in enumerate(d.get("pages", []), start=1):
        dim = p.get("dimensions", {})
        bg = (p.get("background") or {}).get("color", {}).get("color", "")
        lines += [f"## Page {n} ({dim.get('width')}×{dim.get('height')}, background {bg})", ""]
        out = []
        walk(p.get("elements", []), out)
        for kind, box, style, value in out:
            if kind == "text":
                lines += [f"- TEXT at {box}, {style}", "", "  " + value.replace("\n", "\n  "), ""]
            elif kind == "image":
                where = ""
                if a.page:
                    where = f" → images/pages/{files[value]}" if value in files else " → NOT in images/pages (canva-images skill)"
                lines.append(f"- IMAGE {value} at {box}, {style}{where}")
        lines.append("")
    text = "\n".join(lines)
    if a.out:
        pathlib.Path(a.out).write_text(text, encoding="utf-8")
        print(f"Written to {a.out}")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
