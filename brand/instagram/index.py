#!/usr/bin/env python3
"""Write INDEX.md: every template, which header pattern and shared pieces it uses,
which carousels it is in, its fields and its brand graphics; and the reverse.

    python3 index.py

Read straight from the templates (their {% extends %}, {% include %},
{% block band %} and card_asset tags, and the "Context:" line of their comment)
and from posts/*-example.json, so it is right as long as it is re-run after a
template changes. Run it, and commit INDEX.md, whenever you add or change a
template. Standard library only.
"""
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
PACK = HERE / "templates" / "iris" / "cards" / "the-gathering"
PREFIX = "iris/cards/the-gathering/"

# The header patterns. A new one gets a line here and its own base template or
# include, so that slides can share it.
PATTERNS = {
    "standard": ("Standard header",
                 "`_slide.html` → `_header.html` with its defaults: the lockup at 75,59 (mark 150 tall), "
                 "DATES / YEAR at x 709 with a rule, on the lines of THE / GATHERING. From the Gathering "
                 "announcement carousel."),
    "camp": ("Camp header",
             "`_camp_slide.html` → `_header.html` at x 36.4, y 65.2, h 150.4, dates at 734,69 in the country "
             "colour (DATES semibold, YEAR regular, 54.3px), no rule; white ground and Canva's header wash, "
             "duotoned to the country colour. From the camp announcement carousel, slides 1–5."),
    "post": ("Announcement post band",
             "`_post_slide.html`: a dark band 278px tall (the accent at 14% lightness) with the white lockup "
             "(mark 150 tall at 36.4,57) and DATES / YEAR in the accent colour at the right, white below. "
             "From the Gathering announcement post."),
    "cover": ("Cover lockup, no header",
              "No header band; the lockup large in the page (`_lockup.html` with `with_dates=True`): the "
              "dates as a fourth line. From the Gathering announcement cover."),
    "none": ("No header", "No header band and no lockup; the slide carries the brand some other way."),
}
BASE_PATTERN = {"_slide.html": "standard", "_camp_slide.html": "camp", "_post_slide.html": "post"}


def read(name):
    return (PACK / name).read_text()


def extends(text):
    m = re.search(r'{%\s*extends\s+"' + re.escape(PREFIX) + r'([^"]+)"', text)
    return m.group(1) if m else None


def chain(name):
    out = [name]
    while (parent := extends(read(out[-1]))) and (PACK / parent).exists():
        out.append(parent)
    return out


def includes(text):
    return re.findall(r'{%\s*include\s+"' + re.escape(PREFIX) + r'([^"]+)"([^%]*)%}', text)


def band_block(text):
    """The {% block band %} content, or None if the template doesn't define it."""
    m = re.search(r"{%\s*block band\s*%}(.*?){%\s*endblock", text, re.S)
    return m.group(1) if m else None


def pattern(name):
    """The header pattern: decided by the nearest template in the chain that defines the band."""
    for t in chain(name):
        band = band_block(read(t))
        if band is None:
            continue
        if t != name:
            return BASE_PATTERN.get(t, "custom")
        if band.strip():
            return "custom"
        return "cover" if any(i == "_lockup.html" for i, _ in includes(read(name))) else "none"
    return "custom"


def effective_texts(name):
    """Each template in the chain, with its band block cut out where a template
    nearer the slide replaces the band (so a switched-off header doesn't count)."""
    out, overridden = [], False
    for t in chain(name):
        txt = read(t)
        if overridden:
            txt = re.sub(r"{%\s*block band\s*%}.*?{%\s*endblock\s*%}", "", txt, flags=re.S)
        if band_block(read(t)) is not None:
            overridden = True
        out.append((t, txt))
    return out


def pieces(name):
    """Shared pieces (files starting with _) the slide uses, through its chain and includes."""
    texts = effective_texts(name)
    seen, todo = [], [t for t, _ in texts[1:]] + [i for _, txt in texts for i, _ in includes(txt)]
    while todo:
        p = todo.pop(0)
        if p in seen or not (PACK / p).exists() or not p.startswith("_") or p in [t for t, _ in texts[1:]] and p in seen:
            continue
        seen.append(p)
        if p not in [t for t, _ in texts]:  # an included piece: follow what it includes
            todo += [i for i, _ in includes(read(p))]
    return seen


def assets(name):
    texts = effective_texts(name)
    names = [x for x, _ in texts]
    texts += [(p, read(p)) for p in pieces(name) if p not in names]
    found = []
    for _, txt in texts:
        found += re.findall(r'card_asset\s+"the-gathering"\s+"([^"]+)"', txt)
        if "add:country" in txt and "renders/" in txt:
            found.append("renders/<country>.png")
        if "card_wash" in txt:
            found.append("washes/*.jpg (an ink wash, when there is no render)")
    out = []
    for a in found:
        if a not in out:
            out.append(a)
    return out


def context(name):
    m = re.search(r"Context:(.*?)(?:\n\s*\n|{%\s*endcomment)", read(name), re.S)
    return " ".join(m.group(1).split()).rstrip(".") if m else ""


def carousels():
    """card name -> [(post title, slide number)] from the example posts."""
    out = {}
    for post in sorted((HERE / "posts").glob("*-example.json")):
        data = json.loads(post.read_text())
        title = post.stem.removesuffix("-example").replace("-", " ")
        for n, slide in enumerate(data.get("slides", []), 1):
            out.setdefault(slide["card"], []).append((title, n, post.name))
    return out


def main():
    slides = sorted(p.name for p in PACK.glob("*.html") if not p.name.startswith("_"))
    shared = sorted(p.name for p in PACK.glob("_*.html"))
    used_in = carousels()
    every = set.intersection(*(set(assets(s)) for s in slides)) if slides else set()
    rows = {s: {"pattern": pattern(s), "pieces": pieces(s), "assets": [a for a in assets(s) if a not in every],
                "context": context(s), "in": used_in.get(s[:-5], [])} for s in slides}

    md = ["<!-- Generated by index.py from the templates. Don't edit: change the templates and run "
          "`python3 index.py`. -->", "", "# Index of the Instagram templates", "",
          "What every template is, which header it uses, which shared pieces and brand graphics, and "
          "which carousels it is in; then the same the other way round. The templates are in "
          "`templates/iris/cards/the-gathering/`.", "", "## Header patterns", ""]
    for key, (title, desc) in PATTERNS.items():
        users = [s[:-5] for s in slides if rows[s]["pattern"] == key]
        md += [f"### {title}", "", desc, "",
               "Used by: " + (", ".join(f"`{u}`" for u in users) if users else "nothing yet"), ""]
    custom = [s[:-5] for s in slides if rows[s]["pattern"] == "custom"]
    if custom:
        md += ["### Its own header (not a named pattern yet)", "",
               "Used by: " + ", ".join(f"`{u}`" for u in custom), ""]

    md += ["## Carousels", ""]
    posts = {}
    for s in slides:
        for title, n, post in rows[s]["in"]:
            posts.setdefault((title, post), []).append((n, s[:-5]))
    for (title, post), items in sorted(posts.items()):
        md.append(f"- **{title.capitalize()}** (`posts/{post}`): " +
                  ", ".join(f"{n}. `{c}`" for n, c in sorted(items)))
    unused = [s[:-5] for s in slides if not rows[s]["in"]]
    if unused:
        md.append("- **In no example post:** " + ", ".join(f"`{u}`" for u in unused))
    md.append("")

    md += ["## Templates", "",
           "| Template | In | Header | Shared pieces | Brand graphics | Fields |",
           "|---|---|---|---|---|---|"]
    for s in slides:
        r = rows[s]
        where = "<br>".join(f"{t}, slide {n}" for t, n, _ in r["in"]) or "—"
        head = PATTERNS.get(r["pattern"], ("Its own",))[0]
        md.append(f"| `{s[:-5]}` | {where} | {head} | " + ", ".join(f"`{p}`" for p in r["pieces"]) +
                  " | " + (", ".join(f"`{a}`" for a in r["assets"]) or "—") +
                  f" | {r['context'] or '—'} |")
    md.append("")

    md += ["## Shared pieces, and what uses them", "",
           "A change to one of these changes every template listed beside it: render all of those "
           "example posts and compare them (`compare.py`).", "",
           "| Piece | Used by |", "|---|---|"]
    for p in shared:
        users = [s[:-5] for s in slides if p in rows[s]["pieces"]]
        md.append(f"| `{p}` | " + (", ".join(f"`{u}`" for u in users) or "—") + " |")
    md.append("")

    graphics = {}
    for s in slides:
        for a in rows[s]["assets"]:
            graphics.setdefault(a, []).append(s[:-5])
    md += ["## Brand graphics, and what uses them", "",
           "Every template loads " + ", ".join(f"`{a}`" for a in sorted(every)) + " (from the shared pieces)."
           if every else "", "", "| Graphic (in `assets/`) | Used by |", "|---|---|"]
    for a, users in sorted(graphics.items()):
        md.append(f"| `{a}` | " + ", ".join(f"`{u}`" for u in users) + " |")
    md.append("")

    (HERE / "INDEX.md").write_text("\n".join(md))
    print(HERE / "INDEX.md")


if __name__ == "__main__":
    main()
