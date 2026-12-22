"""Stand-ins for METIS's `iris_card_tags`, so the card templates here run unchanged
outside METIS.

Same tag names and arguments as METIS (metis_apps/coherence/templatetags/
iris_card_tags.py): `brand_tokens`, `card_asset`, `card_wash`, `card_variant`.
METIS reads the tokens from the brand's static file and draws washes from a
shuffled deck; here the tokens are the pack's own `tokens.css` copy and the
draw is seeded per post, so a re-render gives the same picture.
"""
import base64
import mimetypes
import pathlib
import random

from django import template
from django.utils.safestring import mark_safe

CARDS = pathlib.Path(__file__).resolve().parent / "templates" / "iris" / "cards"
register = template.Library()
_rng = random.Random(0)


def seed(value) -> None:
    _rng.seed(value)


def data_url(path: pathlib.Path) -> str:
    try:
        data = path.read_bytes()
    except OSError:
        return ""
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"


@register.simple_tag
def brand_tokens(pack: str) -> str:
    return mark_safe((CARDS / pack / "tokens.css").read_text())


@register.simple_tag
def card_asset(pack: str, relpath: str) -> str:
    return data_url(CARDS / pack / "assets" / relpath)


@register.simple_tag
def card_wash(pack: str, folder: str = "washes") -> str:
    files = sorted((CARDS / pack / "assets" / folder).glob("*.jpg"))
    return data_url(_rng.choice(files)) if files else ""


@register.simple_tag
def card_variant(pack: str, *variants: str) -> str:
    return _rng.choice(variants) if variants else ""


@register.simple_tag
def duotone_filter(filter_id: str, color: str) -> str:
    """An SVG filter that recolours an image the way the brand guide says Canva's
    Duotone does for country graphics: highlights white, shadows the country
    colour, intensity 100. The washes' off-white paper is pushed to pure white
    (anything lighter than 93% grey), so a wash sits clean on a white slide."""
    h = color.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    funcs = "".join(
        f'<feFunc{ch} type="linear" slope="{(1 - v) / 0.93:.4f}" intercept="{v:.4f}"/>'
        for ch, v in zip("RGB", rgb))
    return mark_safe(
        f'<filter id="{filter_id}" color-interpolation-filters="sRGB">'
        '<feColorMatrix type="matrix" values="0.2126 0.7152 0.0722 0 0  0.2126 0.7152 0.0722 0 0  '
        '0.2126 0.7152 0.0722 0 0  0 0 0 1 0"/>'
        f'<feComponentTransfer>{funcs}</feComponentTransfer></filter>')


# Tone curves of the profile cover's washes, read from Canva's export (DAHN7y3AfcA pages 3-5): for R, G, B the
# output at 17 brightness steps of the wash (0 to 1), before the ground multiplies it.
WASH_TONES = {"mexico": [[0.0042, 0.0042, 0.0042, 0.0037, 0.0953, 0.124, 0.1329, 0.1544, 0.1338, 0.1988, 0.3049, 0.457, 0.5745, 0.6972, 0.8217, 0.995, 1.0], [0.2801, 0.2801, 0.2801, 0.28, 0.3734, 0.4386, 0.4886, 0.5473, 0.5774, 0.627, 0.6814, 0.7358, 0.7859, 0.837, 0.8955, 0.995, 1.0], [0.2152, 0.2152, 0.2152, 0.2138, 0.3016, 0.3609, 0.4038, 0.4526, 0.4654, 0.5019, 0.5408, 0.609, 0.6695, 0.7404, 0.8253, 0.995, 1.0]], "usa": [[0.2285, 0.2285, 0.2285, 0.2277, 0.3318, 0.4051, 0.459, 0.5207, 0.5443, 0.5864, 0.6299, 0.6919, 0.7472, 0.8097, 0.8842, 0.995, 1.0], [0.2243, 0.2243, 0.2243, 0.2235, 0.3192, 0.3777, 0.4218, 0.4756, 0.5022, 0.5557, 0.6167, 0.693, 0.7623, 0.8341, 0.9094, 0.995, 1.0], [0.4055, 0.4055, 0.4055, 0.4036, 0.4928, 0.5655, 0.6309, 0.7057, 0.758, 0.8184, 0.8829, 0.916, 0.9484, 0.9721, 0.9907, 0.995, 1.0]], "pakistan": [[0.3751, 0.3751, 0.3751, 0.3632, 0.3601, 0.4032, 0.4576, 0.5153, 0.5577, 0.602, 0.6613, 0.7272, 0.7873, 0.8389, 0.8919, 0.995, 1.0], [0.5133, 0.5133, 0.5133, 0.5041, 0.5047, 0.5413, 0.5858, 0.6332, 0.6672, 0.7034, 0.7484, 0.7955, 0.8369, 0.8687, 0.9001, 0.995, 1.0], [0.476, 0.476, 0.476, 0.4661, 0.4662, 0.5048, 0.5519, 0.6023, 0.6386, 0.6777, 0.7275, 0.7819, 0.829, 0.8673, 0.9064, 0.995, 1.0]]}


@register.simple_tag
def duotone_wash(filter_id: str, color: str, tone: str = "") -> str:
    """The country tint of the profile cover's wash, fitted to Canva's own export (Mexico and USA).
    Canva keeps the wash's hue and deepens its mid-tones, so a straight two-colour ramp comes out
    too pale. The wash's brightness is mapped along four stops: a dark shade of the country colour
    (darks), the colour itself (mid), half way to white (light) and white (the paper). Use it with
    mix-blend-mode: multiply on a pale ground. The countries Canva's profile cover has a page for
    (`tone` "mexico", "usa", "pakistan") use the tone curves read from Canva's own export, which
    set each page's colours by hand; any other country gets the generic curve above."""
    if tone in WASH_TONES:
        funcs = "".join(f'<feFunc{n} type="table" tableValues="{" ".join(f"{v:.4f}" for v in WASH_TONES[tone][i])}"/>'
                        for i, n in enumerate("RGB"))
        return mark_safe(
            f'<filter id="{filter_id}" color-interpolation-filters="sRGB">'
            '<feColorMatrix type="matrix" values="0.2126 0.7152 0.0722 0 0  0.2126 0.7152 0.0722 0 0  '
            '0.2126 0.7152 0.0722 0 0  0 0 0 1 0"/>'
            f'<feComponentTransfer>{funcs}</feComponentTransfer></filter>')
    h = color.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    stops = [(0.0, [v * 0.3 for v in c]), (0.19, [v * 0.55 for v in c]), (0.47, c),
             (0.69, [v + (1 - v) * 0.5 for v in c]), (0.94, [1, 1, 1]), (1.0, [1, 1, 1])]
    def at(x, ch):
        for (x0, c0), (x1, c1) in zip(stops, stops[1:]):
            if x <= x1:
                return c0[ch] + (c1[ch] - c0[ch]) * (x - x0) / (x1 - x0)
        return 1.0
    funcs = "".join(
        f'<feFunc{n} type="table" tableValues="{" ".join(f"{at(k / 16, i):.4f}" for k in range(17))}"/>'
        for i, n in enumerate("RGB"))
    return mark_safe(
        f'<filter id="{filter_id}" color-interpolation-filters="sRGB">'
        '<feColorMatrix type="matrix" values="0.2126 0.7152 0.0722 0 0  0.2126 0.7152 0.0722 0 0  '
        '0.2126 0.7152 0.0722 0 0  0 0 0 1 0"/>'
        f'<feComponentTransfer>{funcs}</feComponentTransfer></filter>')


@register.filter
def richtext(value) -> str:
    """Plain text with two small marks: a blank line starts a new paragraph, and
    **words** come out bold. Used for the announcement post's body, where Canva
    bolds the key figure. Everything else is escaped."""
    import html
    import re
    text = html.escape(str(value or "")).strip()
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    out = [re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", p).replace("\n", "<br>") for p in paras]
    return mark_safe("".join(f"<p>{p}</p>" for p in out))
