#!/usr/bin/env python3
"""Write brand/tokens.json (the calliope-vox brand contract, DTCG 2025.10) from the live
stylesheets in style/tokens/*.css, which are the source of truth for The Gathering's brand.

    python3 scripts/css-to-tokens.py            # rewrite brand/tokens.json
    python3 scripts/css-to-tokens.py --check    # fail if brand/tokens.json is out of date

Do not edit brand/tokens.json by hand: change style/tokens/*.css and run this. The mapping
from the stylesheet's names to the contract's roles is the table in calliope-vox
docs/brand-contract.md, section 5.2. Standard library only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOK = ROOT / "style" / "tokens"
OUT = ROOT / "brand" / "tokens.json"

css = "\n".join((TOK / f).read_text(encoding="utf-8") for f in ("colors.css", "typography.css", "spacing.css"))
css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
V = {}
for m in re.finditer(r"(--[a-z0-9-]+)\s*:\s*([^;]+);", css):
    V.setdefault(m.group(1), m.group(2).strip())


def raw(name):
    v = V[name]
    while v.startswith("var("):
        v = V[v[4:-1].strip()]
    return v


def color(value):
    """A CSS colour (#hex or rgba()) as a contract colour object."""
    value = value.strip()
    alpha = None
    if value.startswith("rgba"):
        r, g, b, alpha = [x.strip() for x in value[value.index("(") + 1:-1].split(",")]
        hexv = "#%02X%02X%02X" % (int(r), int(g), int(b))
        alpha = float(alpha)
    else:
        hexv = value.upper()
        if len(hexv) == 4:
            hexv = "#" + "".join(c * 2 for c in hexv[1:])
    comps = [round(int(hexv[i:i + 2], 16) / 255, 4) for i in (1, 3, 5)]
    out = {"colorSpace": "srgb", "components": comps}
    if alpha is not None and alpha < 1:
        out["alpha"] = alpha
    out["hex"] = hexv
    return out


def tok(type_, value, **extra):
    return {"$type": type_, "$value": value, **extra}


def px(n):
    return {"value": n, "unit": "px"}


def pxval(name):
    return float(re.match(r"([\d.]+)px", raw(name)).group(1))


def num(x):
    return int(x) if float(x).is_integer() else round(x, 4)


palette = {}
for ramp, prefix in (("olive", "olive-green"), ("dark-green", "dark-green"), ("orange", "orange")):
    palette[ramp] = {}
    for step in (50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950):
        palette[ramp][str(step)] = tok("color", color(V[f"--{prefix}-{step}"]))
for k, name in (("turquoise", "--turquoise"), ("turquoise-soft", "--turquoise-soft"), ("clay", "--clay"),
                ("earth-red", "--earth-red"), ("beige", "--beige"), ("white", "--white"), ("black", "--black")):
    palette[k] = tok("color", color(V[name]))
palette["danger"] = tok("color", color(V["--status-danger"]))
palette["ink-muted"] = tok("color", color(V["--text-muted"]))
palette["rule"] = tok("color", color(V["--border-subtle"]))

role = {
    "ground": "{palette.olive.50}",            # --surface-canvas
    "surface": "{palette.white}",              # --surface-card
    "ground-deep": "{palette.dark-green.900}", # --surface-inverse
    "ink": "{palette.dark-green.900}",         # --text-primary
    "ink-body": "{palette.dark-green.900}",    # the stylesheet has no separate body ink
    "ink-muted": "{palette.ink-muted}",        # --text-muted, with alpha
    "ink-on-deep": "{palette.white}",          # --text-on-dark
    "rule": "{palette.rule}",                  # --border-subtle, with alpha
    "brand": "{palette.olive.600}",            # --accent (the olive); the stylesheet's --brand is the dark green
    "brand-on-deep": "{palette.olive.400}",    # --rule-accent
    "cta": "{palette.orange.500}",             # --highlight
    "link": "{palette.turquoise}",             # --text-link
    "success": "{palette.dark-green.600}",     # --status-positive
    "warning": "{palette.orange.500}",         # --status-warning
    "danger": "{palette.danger}",              # --status-danger
    "info": "{palette.turquoise}",             # --status-info
}
# Guard: the aliases above must still equal what the stylesheet's own aliases say.
CHECK = {"ground": "--surface-canvas", "surface": "--surface-card", "ground-deep": "--surface-inverse",
         "ink": "--text-primary", "ink-on-deep": "--text-on-dark", "brand": "--accent", "brand-on-deep": "--rule-accent",
         "cta": "--highlight", "link": "--text-link", "success": "--status-positive", "warning": "--status-warning",
         "danger": "--status-danger", "info": "--status-info"}
for r, name in CHECK.items():
    ref = role[r][1:-1].split(".")
    node = palette
    for part in ref[1:]:
        node = node[part]
    if node["$value"]["hex"] != color(raw(name))["hex"]:
        sys.exit(f"role.{r} no longer matches {name} in style/tokens: update the mapping in this script")

def fam(name):
    return [p.strip().strip('"') for p in V[name].split(",")]


def style(family, size, weight, spacing_em, leading):
    return tok("typography", {
        "fontFamily": family,
        "fontSize": px(size),
        "fontWeight": weight,
        "letterSpacing": px(num(round(spacing_em * size, 3))),
        "lineHeight": leading,
    })


def leading(name):
    return num(float(raw(name)))


serif = "{font.family.display}"
body = "{font.family.body}"
mono = "{font.family.mono}"
block = pxval("--fs-block-title")
style_ = {
    # h1 and h2 both cap at the block-title size (base.css: clamp(40px, 5.6vw, var(--fs-block-title)));
    # h3 caps at 48 px and h4 at 32 px (base.css). The stylesheet has no named heading tokens.
    "display": style(serif, block, "{font.weight.regular}", float(raw("--ls-block-title").rstrip("em")), leading("--lh-block-title")),
    "h1": style(serif, block, "{font.weight.regular}", float(raw("--ls-block-title").rstrip("em")), leading("--lh-block-title")),
    "h2": style(serif, block, "{font.weight.regular}", float(raw("--ls-block-title").rstrip("em")), leading("--lh-block-title")),
    "h3": style(serif, 48, "{font.weight.regular}", float(raw("--ls-block-title").rstrip("em")), leading("--lh-block-title")),
    "intro": style("{font.family.ui}", pxval("--fs-intro"), "{font.weight.regular}", 0, leading("--lh-intro")),
    "body-lg": style(body, pxval("--fs-body-lg"), "{font.weight.regular}", 0, leading("--lh-body")),
    "body": style(body, pxval("--fs-body"), "{font.weight.regular}", 0, leading("--lh-body")),
    "small": style(body, pxval("--fs-body-sm"), "{font.weight.regular}", 0, leading("--lh-body")),
    "overline": style(mono, pxval("--fs-body-sm"), "{font.weight.regular}", float(raw("--ls-eyebrow").rstrip("em")), leading("--lh-body")),
}

space = {}
for i in range(12):
    n = raw(f"--space-{i}")
    space[str(int(float(n.rstrip("px"))) if n != "0" else 0)] = tok("dimension", px(float(n.rstrip("px")) if n != "0" else 0))
radius = {
    "4": tok("dimension", px(pxval("--radius-sm"))),
    "8": tok("dimension", px(pxval("--radius-md"))),
    "12": tok("dimension", px(pxval("--radius-lg"))),
    "pill": tok("dimension", px(pxval("--radius-pill"))),
}
edition = {}
for c in ("portugal", "mexico", "usa", "guatemala", "czechia", "pakistan"):
    edition[c] = {s: tok("color", color(V[f"--{c}-{s}"])) for s in ("dark", "accent", "on-dark", "light")}

tokens = {
    "$description": "The Gathering's brand in the calliope-vox brand contract (DTCG 2025.10). Generated from style/tokens/*.css by scripts/css-to-tokens.py; do not edit by hand.",
    "palette": palette,
    "role": {k: tok("color", v) for k, v in role.items()},
    "font": {
        "family": {
            "display": tok("fontFamily", fam("--font-serif")),
            "body": tok("fontFamily", fam("--font-text")),
            "mono": tok("fontFamily", fam("--font-mono")),
            "ui": tok("fontFamily", fam("--font-display")),
        },
        "weight": {
            "light": tok("fontWeight", int(raw("--fw-light"))),
            "regular": tok("fontWeight", int(raw("--fw-regular"))),
            "medium": tok("fontWeight", int(raw("--fw-medium"))),
            "semibold": tok("fontWeight", int(raw("--fw-semibold"))),
            "bold": tok("fontWeight", int(raw("--fw-bold"))),
        },
    },
    "type": {"style": style_},
    "space": space,
    "radius": radius,
    "layout": {
        "container": {"max": tok("dimension", px(pxval("--container-max")))},
        "gutter": tok("dimension", px(pxval("--container-pad"))),
    },
    "edition": edition,
    "brand": {
        "$description": "Identity and asset manifest. Holds no tokens.",
        "$extensions": {"calliope-vox": {
            "contract": "1",
            "name": "The Gathering",
            "wordmark": "THE GATHERING",
            "domain": "the-gathering.earth",
            "lang": "en",
            "generatedBy": "scripts/css-to-tokens.py",
            "logos": {
                "primary": {
                    "onLight": "logos/the-gathering--on-light.svg",
                    "onDark": "logos/the-gathering--on-dark.svg",
                },
                "minSize": {"screen": "180px", "print": "50mm"},
            },
            "fonts": {"stylesheet": "../style/tokens/fonts.css", "licence": "SIL Open Font License"},
        }},
    },
}

text = json.dumps(tokens, indent=2, ensure_ascii=False) + "\n"
if "--check" in sys.argv:
    if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
        sys.exit("brand/tokens.json is out of date: run python3 scripts/css-to-tokens.py")
    print("brand/tokens.json is current")
else:
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}")
