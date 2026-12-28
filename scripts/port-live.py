#!/usr/bin/env python3
"""Write an Astro page from a live Canva page read by scripts/read-live.mjs (docs/live/<page>.json).

    python3 scripts/port-live.py podcasts nft portugal ...      # writes src/pages/<page>/index.astro
    python3 scripts/port-live.py --held-dir docs/held czechia   # writes the page there instead (not built)

The words are Canva's own, copied from the live page (never retyped): every paragraph in the order
a reader meets it, with the line breaks Canva makes joined into running text. What is rebuilt is
the content, in the site's own type and colours (src/styles/pg.css); the Canva layout (positions,
background art, cut-outs) is not. Pictures are used only where the same picture exists in
images/pages/ (scripts/img-match.py); others are left out and listed in the page's comment.
Standard library only.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIVE = ROOT / "docs/live"

# What each page needs besides its words. `key` is the route key in src/lib/routes.ts.
PAGES = {
    "podcasts": dict(country=None),
    "nft": dict(country="portugal"),
    "portugal": dict(country="portugal", lang="en", alt=[("pt", "portugal-pt")]),
    "portugal-pt": dict(country="portugal", lang="pt", alt=[("en", "portugal")]),
    # host-invite is hand-built at host-invite/index.html now; scripts/root-to-astro.py makes its Astro page.
    "partner": dict(country=None),
    "czechia": dict(country="czechia"),
    "brand": dict(country=None),
    "mexico": dict(country="mexico", lang="en", alt=[("es", "mexico-esp")]),
    "mexico-esp": dict(country="mexico", lang="es", alt=[("en", "mexico")]),
    "que-es-the-gathering-mx": dict(country="mexico", lang="es"),
    "invitacion-camp-leaders": dict(country="mexico", lang="es"),
    "portugal-camp-landing": dict(country="portugal"),
    "tgp26-crowdfunding": dict(country="portugal"),
    "partnership-camp-invitation-template": dict(country="portugal"),
}

ACCENT = {"rgb(152, 155, 75)"}  # the brand olive, in headings and emphasis
NOISE = re.compile(r"^\d+(\.\d+)?s$")  # the counters Canva animates ("0.0s")
SHARED = {"connect for action", "invitation to host", "the", "gathering", "the gathering"}  # header and footer


def esc(s):
    return html.escape(s, quote=False).replace("{", "&#123;").replace("}", "&#125;")


def join(raw):
    lines = [l.strip() for l in raw.replace("\u2028", "\n").split("\n") if l.strip()]
    out = ""
    for l in lines:
        out = l if not out else out + ("" if out.endswith("-") and not out.endswith(" -") else " ") + l
    return out


def load(page):
    return json.loads((LIVE / f"{page}.json").read_text(encoding="utf-8"))


def items_of(d, imgmap, page):
    H = d["height"]
    items = []
    for t in d["texts"]:
        txt = join(t["raw"])
        if t["fs"] < 12 or not txt or NOISE.match(txt):
            continue
        if txt.lower() in SHARED and (t["y"] < 220 or t["y"] > H - 420):
            continue
        items.append(dict(k="t", x=t["x"], y=t["y"], w=t["w"], h=t["h"], fs=t["fs"], fw=int(t["fw"]), color=t["color"],
                          italic=t["italic"], text=txt, lines=[l.strip() for l in t["raw"].replace("\u2028", "\n").split("\n") if l.strip()],
                          links=t["links"], raw=t["raw"]))
    seen_files = set()
    for im in d["imgs"]:
        f = im.get("file")
        local = imgmap.get(f)
        if not f or not local or f in seen_files or im["w"] < 40:
            continue
        if im["w"] >= 1300:  # a full-width background behind the text: left out
            continue
        seen_files.add(f)
        items.append(dict(k="i", x=im["x"], y=im["y"], w=im["w"], h=im["h"], file=f, local=local, nw=im["nw"], nh=im["nh"]))
    return items


def merge_headings(items):
    """Two or more big lines stacked at the same left edge are one heading ("Our" / "Vision")."""
    big = sorted([i for i in items if i["k"] == "t" and i["fs"] >= 56], key=lambda i: (i["x"] // 40, i["y"]))
    used = set()
    for a in big:
        if id(a) in used:
            continue
        group = [a]
        for b in big:
            if b is a or id(b) in used or b in group:
                continue
            last = group[-1]
            if abs(b["x"] - a["x"]) < 40 and 0 <= b["y"] - (last["y"] + last["h"]) < last["fs"] * 0.5 and abs(b["fs"] - a["fs"]) < 6:
                group.append(b)
        if len(group) > 1:
            a["parts"] = [(g["text"], g["color"]) for g in group]
            a["h"] = group[-1]["y"] + group[-1]["h"] - a["y"]
            a["text"] = " ".join(g["text"] for g in group)
            for g in group[1:]:
                used.add(id(g))
    return [i for i in items if id(i) not in used]


def sections(items):
    items = sorted(items, key=lambda i: (i["y"], i["x"]))
    out, cur, bottom = [], [], -1
    for it in items:
        if cur and it["y"] - bottom > 150:
            out.append(cur)
            cur, bottom = [], -1
        cur.append(it)
        bottom = max(bottom, it["y"] + it["h"])
    if cur:
        out.append(cur)
    return out


def columns(block):
    """Order a block of items: whole columns left to right when the block has two or more."""
    xs = sorted({i["x"] for i in block})
    groups, cur = [], [xs[0]]
    for x in xs[1:]:
        if x - cur[-1] >= 100:
            groups.append(cur)
            cur = [x]
        else:
            cur.append(x)
    groups.append(cur)
    cols = [[i for i in block if i["x"] in g] for g in groups]
    if 2 <= len(cols) <= 3 and all(len(c) >= 2 for c in cols):
        return [sorted(c, key=lambda i: (i["y"], i["x"])) for c in cols], True
    return [sorted(block, key=lambda i: (i["y"], i["x"]))], False


def link_target(href, root):
    """Our own pages stay on our site; the rest opens as it is."""
    m = re.match(r"https?://(www\.)?the-gathering\.earth/?([^?#]*)", href)
    if m:
        path = m.group(2).strip("/")
        return ("link", path)
    return ("ext", href)


def render_text(it, first_h1, root):
    fs, fw = it["fs"], it["fw"]
    color = it["color"]
    if it.get("parts"):
        inner = "<br>".join(
            (f'<span class="pg-accent">{esc(t)}</span>' if c in ACCENT else esc(t)) for t, c in it["parts"])
    else:
        text = it["text"]
        inner = esc(text)
        # links: wrap each link's text where it occurs, in order
        used = set()
        for l in it["links"]:
            lt = " ".join(l["text"].split())
            if not lt or lt in used or lt not in text:
                continue
            used.add(lt)
            kind, target = link_target(l["href"], root)
            if kind == "link":
                attrs = f'href={{linkTo(here, "{target}/")}}' if target else 'href={linkTo(here, "")}'
            else:
                attrs = f'href="{html.escape(target)}" target="_blank" rel="noopener"'
            inner = inner.replace(esc(lt), f"<a {attrs}>{esc(lt)}</a>", 1)
        if color in ACCENT:
            inner = f'<span class="pg-accent">{inner}</span>'
        if it["italic"]:
            inner = f"<em>{inner}</em>"
    if fs >= 56:
        tag = "h1" if first_h1 else "h2"
        return f'<{tag} class="pg-title">{inner}</{tag}>'
    if fs >= 28 and len(it["text"]) <= 70:
        return f'<h3 class="pg-sub">{inner}</h3>'
    cls = "pg-lead" if fs >= 26 else ("pg-small" if fs <= 17 else "pg-p")
    if fw >= 600:
        cls += " pg-b"
    return f'<p class="{cls}">{inner}</p>'


def render_img(it, root):
    return (f'<img class="pg-img" src="{root}{it["local"]}" alt="" width="{it["nw"]}" height="{it["nh"]}" loading="lazy" '
            f'style="max-width:{it["w"]}px">')


def build(page, root_depth):
    d = load(page)
    imgmap = json.loads((LIVE / "img-map.json").read_text()).get(page, {})
    items = merge_headings(items_of(d, imgmap, page))
    root = "../" * root_depth
    first = [True]
    body = []
    # section by section
    for sec in sections(items):
        # whole-width items split the section into blocks
        blocks, cur = [], []
        for it in sec:
            if it["k"] == "t" and (it["fs"] >= 56 or (it["w"] >= 900 and (it["fs"] >= 28 or it["x"] < 200))):
                if cur:
                    blocks.append(("cols", cur))
                    cur = []
                blocks.append(("one", [it]))
            else:
                cur.append(it)
        if cur:
            blocks.append(("cols", cur))
        out = []
        for kind, block in blocks:
            if kind == "one":
                it = block[0]
                out.append("    " + render_text(it, first[0] and it["fs"] >= 56, root))
                if it["fs"] >= 56:
                    first[0] = False
                continue
            cols, multi = columns(block)
            html_cols = []
            for col in cols:
                minx = min(i["x"] for i in col)
                parts = []
                for it in col:
                    if it["k"] == "i":
                        parts.append("      " + render_img(it, root))
                        continue
                    t = render_text(it, first[0] and it["fs"] >= 56, root)
                    if it["fs"] >= 56:
                        first[0] = False
                    dx = it["x"] - minx
                    if multi and dx >= 25 and it["fs"] < 28:
                        t = t.replace('class="', f'style="margin-left:{dx / 16:.2f}rem" class="', 1)
                    parts.append("      " + t)
                html_cols.append("\n".join(parts))
            if multi:
                out.append('    <div class="pg-cols">\n' + "\n".join(f'    <div class="pg-col">\n{c}\n    </div>' for c in html_cols) + "\n    </div>")
            else:
                out.append("\n".join(c.replace("      ", "    ", 1) for c in html_cols))
        body.append('  <section class="pg-sec">\n' + "\n".join(out) + "\n  </section>")
    return d, "\n".join(body), items


def write(page, held_dir=None):
    cfg = PAGES[page]
    depth = 1
    d, body, items = build(page, depth)
    left_out = sorted({i for i in (json.loads((LIVE / "img-map.json").read_text()).get(page, {})) if not i.endswith("#d")
                       and not json.loads((LIVE / "img-map.json").read_text())[page][i]})
    kinds = "".join(sorted({i["k"] for i in items}))
    note = (f"Rebuilt from the live Canva page https://the-gathering.earth/{page} (read 2026-12-21 with scripts/read-live.mjs)."
            f" The words are Canva's own; the layout is the site's. {len(left_out)} live picture(s) are not used: not in images/pages/ "
            f"(Canva library image or not exported yet).")
    note = note.replace("*/", "* /")
    imports = ["import Page from '../../layouts/Page.astro';", "import Header from '../../components/Header.astro';",
               "import Footer from '../../components/Footer.astro';", "import '../../styles/pg.css';"]
    if "linkTo(" in body:
        imports.insert(3, "import { linkTo } from '../../lib/layout';")
    country = f' data-country="{cfg["country"]}"' if cfg.get("country") else ""
    src = (f"---\n/*\n  {note}\n*/\n" + "\n".join(imports) + f"\nconst here = '{page}/';\n---\n"
           f"<Page page=\"{page.replace('-', '_') if False else page}\">\n  <Header here={{here}} />\n"
           f"  <main class=\"pg\"{country}>\n{body}\n  </main>\n  <Footer here={{here}} />\n</Page>\n")
    dest = (Path(held_dir) / f"{page}.astro" if held_dir else ROOT / f"src/pages/{page}/index.astro")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(src, encoding="utf-8")
    print(f"{dest.relative_to(ROOT) if dest.is_relative_to(ROOT) else dest}: {len(items)} items, {len(left_out)} pictures not used")


if __name__ == "__main__":
    args = sys.argv[1:]
    held = None
    if "--held-dir" in args:
        i = args.index("--held-dir")
        held = args[i + 1]
        del args[i:i + 2]
    for p in args:
        write(p, held)
