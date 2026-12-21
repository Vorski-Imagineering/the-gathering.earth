#!/usr/bin/env python3
"""The catalogue of our post templates and components (catalogue.json).

    python3 catalogue.py check      # is every template and shared piece listed?
    python3 catalogue.py gallery    # build gallery/index.html (and the previews)
    python3 catalogue.py uses       # which templates use which component

`check` fails (exit 1) when a slide template in the pack isn't in a template's
slides, a shared piece (a file starting with _) isn't a component, a listed file
is missing, or an example post's slides don't match its template. render.py
runs it before every render.

Which templates use a component is worked out from the files: a slide uses a
component when one of the component's `detect` patterns is found in the slide's
own file or in any file it extends or includes, unless one of its `unless`
patterns is in the slide's own file (a slide that empties the header's block).

The gallery is a plain HTML page (gallery/index.html) with every template's
example slides and a preview of each component, cropped from the example
renders. GitHub Pages serves it with the rest of the site. Rebuild it after
rendering the examples, and commit it with them.
"""
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
CATALOGUE = HERE / "catalogue.json"
CARDS = HERE / "templates" / "iris" / "cards"
PACK = CARDS / "the-gathering"
GALLERY = HERE / "gallery"
REPO = "https://github.com/Vorski-Imagineering/the-gathering.earth/blob/main/brand/instagram/"
STATUSES = ["planned", "building", "matching", "matched", "in use", "dropped"]
REF = re.compile(r'{%\s*(?:extends|include)\s+"([^"]+)"')


def load():
    return json.loads(CATALOGUE.read_text())


def chain(path: pathlib.Path, seen=None) -> list[pathlib.Path]:
    """The file and everything it extends or includes, recursively."""
    seen = seen if seen is not None else []
    if path in seen or not path.exists():
        return seen
    seen.append(path)
    for ref in REF.findall(path.read_text()):
        chain(HERE / "templates" / ref, seen)
    return seen


def uses(cat) -> dict[str, list[tuple[str, str]]]:
    """component id -> [(template id, card)] that use it."""
    out = {c["id"]: [] for c in cat["components"]}
    for t in cat["templates"]:
        for s in t.get("slides", []):
            own = (PACK / f"{s['card']}.html").read_text() if (PACK / f"{s['card']}.html").exists() else ""
            text = "\n".join(p.read_text() for p in chain(PACK / f"{s['card']}.html"))
            for c in cat["components"]:
                if any(re.search(u, own) for u in c.get("unless", [])):
                    continue
                if any(re.search(d, text) for d in c.get("detect", [])):
                    out[c["id"]].append((t["id"], s["card"]))
    return out


def check(cat=None, quiet=False) -> list[str]:
    cat = cat or load()
    errors, warnings = [], []
    cards = {}
    for t in cat["templates"]:
        if t.get("status") not in STATUSES:
            errors.append(f"template {t['id']}: status must be one of {', '.join(STATUSES)}")
        if not re.fullmatch(r"\d+x\d+", t.get("size", "")):
            errors.append(f"template {t['id']}: size must look like 1080x1350")
        for s in t.get("slides", []):
            cards[s["card"]] = t["id"]
            if not (PACK / f"{s['card']}.html").exists():
                errors.append(f"template {t['id']}: slide {s['card']} has no file {s['card']}.html")
        if t.get("example"):
            post = HERE / t["example"]
            if not post.exists():
                errors.append(f"template {t['id']}: example {t['example']} is missing")
            else:
                got = [s["card"] for s in json.loads(post.read_text())["slides"]]
                want = [s["card"] for s in t.get("slides", [])]
                if got != want:
                    errors.append(f"template {t['id']}: example post has {got}, the catalogue {want}")
        elif t.get("slides"):
            warnings.append(f"template {t['id']}: no example post")
    for f in sorted(PACK.glob("*.html")):
        if not f.name.startswith("_") and f.stem not in cards:
            errors.append(f"{f.name} is a slide template but no template in catalogue.json lists it")
    files = {c["file"].rstrip("/") for c in cat["components"]}
    for c in cat["components"]:
        if not (HERE / c["file"]).exists():
            errors.append(f"component {c['id']}: file {c['file']} is missing")
    for f in sorted(list(PACK.glob("_*.html")) + list(CARDS.glob("_*.html"))):
        if f.relative_to(HERE).as_posix() not in files:
            errors.append(f"{f.relative_to(HERE)} is a shared piece but no component in catalogue.json is that file")
    for cid, users in uses(cat).items():
        if not users:
            warnings.append(f"component {cid}: no template uses it (check its detect patterns)")
    if not quiet:
        for w in warnings:
            print("note:", w)
    return errors


def previews(cat):
    try:
        from PIL import Image
    except ImportError:
        print("note: Pillow is missing, so no component previews (set up the .venv)")
        return
    (GALLERY / "previews").mkdir(parents=True, exist_ok=True)
    for c in cat["components"]:
        p = c.get("preview")
        if not p:
            continue
        found = sorted((HERE / "posts" / p["post"]).glob(f"{p['slide']:02d}-*.png"))
        if not found:
            print(f"note: no render for {c['id']}'s preview ({p['post']} slide {p['slide']})")
            continue
        im = Image.open(found[0]).convert("RGB").crop(tuple(p["box"]))
        im.thumbnail((720, 720))
        im.save(GALLERY / "previews" / f"{c['id']}.png", optimize=True)


def gallery():
    cat = load()
    errors = check(cat, quiet=True)
    previews(cat)
    used = uses(cat)
    names = {t["id"]: t["name"] for t in cat["templates"]}
    e = html.escape
    built = [t for t in cat["templates"] if t.get("slides")]
    planned = [t for t in cat["templates"] if not t.get("slides") and t["status"] != "dropped"]

    def canva(t):
        return f'<a href="https://www.canva.com/design/{e(t["canva"])}/view">Canva {e(t["canva"])}</a>' if t.get("canva") else ""

    parts = []
    for t in built:
        post = pathlib.Path(t["example"]).with_suffix("").name if t.get("example") else None
        slides = []
        for n, s in enumerate(t["slides"], 1):
            img = f"../posts/{post}/{n:02d}-{s['card']}.png" if post else ""
            slides.append(
                f'<figure><a href="{img}"><img src="{img}" alt="{e(s["name"])}" loading="lazy"></a>'
                f'<figcaption><b>{n}. {e(s["name"])}</b> <code>{e(s["card"])}</code>'
                f'<span>{e(", ".join(s.get("fields", [])))}</span></figcaption></figure>')
        parts.append(
            f'<section class="tpl" id="{e(t["id"])}"><header><h3>{e(t["name"])}</h3>'
            f'<p><span class="st st-{e(t["status"].replace(" ", "-"))}">{e(t["status"])}</span> {e(t["size"].replace("x", " × "))}'
            f' · {canva(t)}{" · taken by " + e(t["taken_by"]) if t.get("taken_by") else ""}'
            f'{" · example <code>" + e(t["example"]) + "</code>" if t.get("example") else ""}</p></header>'
            f'<div class="slides">{"".join(slides)}</div></section>')
    rows = "".join(
        f'<tr><td>{e(t["name"])}</td><td>{e(t["size"].replace("x", " × "))}</td><td>{canva(t)}</td>'
        f'<td><span class="st st-{e(t["status"])}">{e(t["status"])}</span></td><td>{e(t.get("taken_by", ""))}</td></tr>'
        for t in planned)
    kinds = {"base": "Bases", "brand": "Brand elements", "shape": "Shapes", "image": "Images and grounds",
             "type": "Type", "behaviour": "Behaviour"}
    comps = []
    for kind, label in kinds.items():
        cards = []
        for c in [c for c in cat["components"] if c.get("kind") == kind]:
            img = f'<img src="previews/{e(c["id"])}.png" alt="" loading="lazy">' if (GALLERY / "previews" / f"{c['id']}.png").exists() else '<div class="noprev">no preview</div>'
            pats = "".join(f'<li><b>{e(p["name"])}</b>: {e(p["how"])}</li>' for p in c.get("patterns", []))
            by = {}
            for tid, card in used[c["id"]]:
                by.setdefault(tid, []).append(card)
            chips = "".join(f'<a class="chip" href="#{e(tid)}">{e(names[tid])} <small>{e(", ".join(cs))}</small></a>' for tid, cs in by.items()) or '<span class="none">not used yet</span>'
            cards.append(
                f'<article class="comp" id="c-{e(c["id"])}">{img}<div><h4>{e(c["name"])}</h4>'
                f'<p>{e(c["what"])}</p>{"<p class=pl>Patterns</p><ul>" + pats + "</ul>" if pats else ""}'
                f'<p class="pl">Used by</p><p>{chips}</p>'
                f'<p class="file"><a href="{REPO}{e(c["file"])}">{e(c["file"])}</a></p></div></article>')
        if cards:
            comps.append(f'<h3 class="kind">{e(label)}</h3><div class="comps">{"".join(cards)}</div>')
    warn = f'<p class="warn">The catalogue check has {len(errors)} problem(s): run <code>python3 catalogue.py check</code>.</p>' if errors else ""
    n_built = len(built)
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Post templates and components · The Gathering</title>
<!-- Generated by brand/instagram/catalogue.py from catalogue.json. Don't edit; change the catalogue and run `python3 catalogue.py gallery`. -->
<link rel="stylesheet" href="../../../style/style.css">
<style>
body {{ background: var(--canvas, #F6F7EE); color: var(--dark-green-900, #192F2B); margin: 0; font-family: var(--font-text, "Red Hat Text", sans-serif); }}
main {{ max-width: 1240px; margin: 0 auto; padding: 48px 24px 96px; }}
h1, h2 {{ font-family: var(--font-serif, Newsreader, serif); font-weight: 400; }}
h1 {{ font-size: 56px; margin: 0 0 8px; }} h2 {{ font-size: 38px; margin: 56px 0 8px; }}
h3, h4 {{ font-family: var(--font-display, "Red Hat Display", sans-serif); font-weight: 600; margin: 0; }}
h3 {{ font-size: 22px; }} h4 {{ font-size: 18px; margin-bottom: 4px; }}
.intro {{ max-width: 760px; font-size: 18px; line-height: 1.5; }}
a {{ color: inherit; }} code {{ font-size: .85em; background: rgba(25,47,43,.06); padding: 1px 5px; border-radius: 4px; }}
.tpl {{ background: #fff; border-radius: 16px; padding: 20px; margin: 20px 0; }}
.tpl header p {{ margin: 6px 0 14px; font-size: 14px; }}
.slides {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(170px, 1fr)); gap: 14px; }}
figure {{ margin: 0; }} figure img {{ width: 100%; aspect-ratio: 4/5; object-fit: cover; border-radius: 6px; display: block; box-shadow: 0 1px 3px rgba(0,0,0,.12); }}
figcaption {{ font-size: 13px; margin-top: 6px; line-height: 1.35; }} figcaption span {{ display: block; color: #5b6b67; }}
.st {{ display: inline-block; font-size: 12px; font-weight: 600; text-transform: uppercase; letter-spacing: .04em; padding: 2px 9px; border-radius: 99px; background: #e4e6d6; }}
.st-matching {{ background: #f3e2b8; }} .st-matched, .st-in-use {{ background: #cfe3cf; }} .st-building {{ background: #d6e4ee; }}
table {{ width: 100%; border-collapse: collapse; background: #fff; border-radius: 12px; overflow: hidden; font-size: 15px; }}
td, th {{ text-align: left; padding: 9px 14px; border-bottom: 1px solid #eceee3; }}
.kind {{ margin: 32px 0 12px; }}
.comps {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(360px, 1fr)); gap: 16px; }}
.comp {{ background: #fff; border-radius: 14px; padding: 14px; display: grid; grid-template-columns: 150px 1fr; gap: 14px; font-size: 14px; line-height: 1.45; }}
.comp img, .noprev {{ width: 150px; border-radius: 6px; background: #eceee3; }}
.noprev {{ height: 100px; display: grid; place-items: center; color: #8a958f; font-size: 12px; }}
.comp p {{ margin: 0 0 8px; }} .comp ul {{ margin: 0 0 8px; padding-left: 18px; }}
.pl {{ font-size: 11px; text-transform: uppercase; letter-spacing: .06em; color: #6f7d78; margin-bottom: 2px !important; }}
.chip {{ display: inline-block; text-decoration: none; background: #eef0e4; border-radius: 99px; padding: 2px 10px; margin: 0 4px 4px 0; font-size: 13px; }}
.chip small {{ color: #6f7d78; }} .none {{ color: #8a958f; }} .file {{ font-size: 12px; color: #6f7d78; }}
.warn {{ background: #fbe3d6; padding: 10px 14px; border-radius: 10px; }}
</style></head>
<body><main>
<h1>Post templates and components</h1>
<p class="intro">Our social post templates, rebuilt from Canva as HTML, and the pieces they are made of.
{n_built} of {len(cat["templates"])} templates are built. Each slide shows its example with placeholders;
fields are what a post fills in. Made from <code>brand/instagram/catalogue.json</code>; how to make a post:
<a href="{REPO}README.md">brand/instagram/README.md</a>.</p>
{warn}
<h2>Templates</h2>
{"".join(parts)}
<h3 class="kind">Still to build</h3>
<table><tr><th>Template</th><th>Size</th><th>Canva</th><th>Status</th><th>Taken by</th></tr>{rows}</table>
<h2>Components</h2>
<p class="intro">The shared pieces. A new template uses these, or adds a named pattern when several templates share a new arrangement.</p>
{"".join(comps)}
</main></body></html>
"""
    GALLERY.mkdir(exist_ok=True)
    (GALLERY / "index.html").write_text(page)
    print(GALLERY / "index.html")
    return errors


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "check":
        errors = check()
        for err in errors:
            print("error:", err)
        print("Catalogue: all good." if not errors else f"Catalogue: {len(errors)} problem(s).")
        sys.exit(1 if errors else 0)
    if cmd == "gallery":
        if gallery():
            print("note: the catalogue check has problems; run `python3 catalogue.py check`")
        return
    if cmd == "uses":
        cat = load()
        for cid, users in uses(cat).items():
            print(f"{cid}: " + (", ".join(f"{t}/{c}" for t, c in users) or "-"))
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
