#!/usr/bin/env python3
"""Render an Instagram post (one card, or a carousel of slides) to PNGs.

    python3 render.py posts/gathering-announcement-example.json

The card templates are METIS card-pack templates (Django template language),
kept in the same layout as METIS's `iris/cards/`, so a pack can move between
the two. Rendering is the way METIS does it: Django fills the template,
Playwright screenshots it. Set up once (see README.md): a .venv here with
requirements.txt and Playwright's Chromium. The script re-runs itself under
that .venv, or under METIS's environment if METIS is checked out beside this
repository.

A post file:

    {
      "pack": "the-gathering",
      "shared": {"country": "portugal", "country_name": "Portugal", ...},
      "slides": [{"card": "announcement_cover"}, {"card": "venue", "photo": "photos/x.jpg"}, ...]
    }

Every slide gets the shared fields plus its own, and `country_color` from the
pack's countries.json (the brand guide's country colours). A field whose name is `photo`,
`photos`, `logo` or `logos` holds file paths (relative to the post file); they
are inlined as data URLs, as METIS does, because a card has no base URL.
The PNGs go in a folder named after the post file: posts/<name>/01-<card>.png.
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
BIN = "Scripts/python.exe" if os.name == "nt" else "bin/python"
PYTHONS = [HERE / ".venv" / BIN, HERE.parents[2] / "METIS-control" / "METIS" / ".venv" / BIN]
FILE_FIELDS = {"photo", "photos", "logo", "logos", "figure",
               "person", "person_left", "person_middle", "person_right", "hex_photos", "ornament"}  # the interview posts
HEX_SLOTS = 14  # the camps honeycomb has this many cells

try:
    import django  # noqa: F401
    from playwright.sync_api import sync_playwright
except ImportError:
    for py in PYTHONS:
        if py.exists() and pathlib.Path(sys.prefix).resolve() != py.parents[1].resolve():
            if os.name == "nt":  # execv doesn't hand over the console on Windows
                import subprocess
                sys.exit(subprocess.call([str(py), __file__, *sys.argv[1:]]))
            os.execv(py, [str(py), __file__, *sys.argv[1:]])
    sys.exit("Needs Django and Playwright. Set up once, as README.md says:\n"
             "  python3 -m venv .venv\n  .venv/bin/pip install -r requirements.txt\n"
             "  .venv/bin/playwright install chromium")

sys.path.insert(0, str(HERE))
from django.conf import settings  # noqa: E402

settings.configure(TEMPLATES=[{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [str(HERE / "templates")],
    "OPTIONS": {"libraries": {"iris_card_tags": "cardtags"}},
}])
django.setup()
from django.template.loader import render_to_string  # noqa: E402

import cardtags  # noqa: E402


DRIVE_GLOBS = [  # where Google Drive for desktop puts the LDA folder
    "Library/CloudStorage/GoogleDrive-*/My Drive/✨ The Gathering LDA",  # macOS
    "My Drive/✨ The Gathering LDA",  # Windows, when Drive is mounted in the home folder
]


def resolve(value: str, base: pathlib.Path) -> pathlib.Path:
    """A path in a post: relative to the post file, or `drive:<path>` inside the
    synced LDA Drive folder (photos of people and partners' logos live there,
    not in the repository)."""
    if value.startswith("drive:"):
        env = os.environ.get("TG_LDA_DRIVE")  # set it if Drive lives somewhere else
        roots = [pathlib.Path(env)] if env else [r for g in DRIVE_GLOBS for r in sorted(pathlib.Path.home().glob(g))]
        if not roots:
            sys.exit("The LDA Drive folder isn't synced on this computer (needed for drive: paths).\n"
                     "Set TG_LDA_DRIVE to the folder \"✨ The Gathering LDA\" if it is elsewhere.")
        return roots[0] / value[len("drive:"):]
    return base / value


def cut_out(photo: pathlib.Path) -> pathlib.Path:
    """The photo with its background removed (`<name>-cutout.png` beside it),
    made by cutout.py the first time and reused after that."""
    out = photo.with_name(photo.stem + "-cutout.png")
    if not out.exists():
        uv = shutil.which("uv")
        if not uv:
            sys.exit(f"{photo.name} needs cutting out first. Install uv (see README.md) or run:\n"
                     f"  python cutout.py \"{photo}\"")
        subprocess.run([uv, "run", "--quiet", str(HERE / "cutout.py"), str(photo)], check=True)
    return out


def inline_files(fields: dict, base: pathlib.Path) -> dict:
    """Turn file fields into data URLs. With "cutout": true, the slide's photo
    is used with its background removed."""
    out = dict(fields)
    for key, value in fields.items():
        if key not in FILE_FIELDS or not value:
            continue
        if isinstance(value, list):
            out[key] = [cardtags.data_url(resolve(v, base)) if v else "" for v in value]
        else:
            path = resolve(value, base)
            cut = fields.get("cutout")  # true: the "photo"; or a list of field names (the interview posts)
            if (key == "photo" and cut is True) or (isinstance(cut, list) and key in cut):
                path = cut_out(path)
            out[key] = cardtags.data_url(path)
    return out


def contexts(post: dict, base: pathlib.Path):
    shared = inline_files(post.get("shared", {}), base)
    for slide in post["slides"]:
        ctx = {**shared, **inline_files(slide, base), "pack": post.get("pack", "the-gathering")}
        # The country's colour (and name, unless the post gives one) from the pack's table.
        countries = HERE / "templates" / "iris" / "cards" / ctx["pack"] / "countries.json"
        if countries.exists():
            c = json.loads(countries.read_text()).get(ctx.get("country", ""), {})
            ctx.setdefault("country_color", c.get("color", "#347A9D"))
            ctx.setdefault("country_name", c.get("name", ""))
        # The honeycomb draws a fixed number of cells; logos fill the first ones.
        logos = list(ctx.get("logos") or [])
        ctx["hex_cells"] = (logos + [""] * HEX_SLOTS)[:HEX_SLOTS]
        # The activities honeycomb has seven photo cells; photos fill the first ones.
        ctx["photo_cells"] = (list(ctx.get("photos") or []) + [""] * 7)[:7]
        yield ctx


def card_sizes() -> dict[str, tuple[int, int]]:
    """Each card's page size from catalogue.json (1080 x 1350 unless its template says otherwise)."""
    sizes = {}
    for t in json.loads((HERE / "catalogue.json").read_text(encoding="utf-8"))["templates"]:
        w, h = (int(n) for n in t.get("size", "1080x1350").split("x"))
        for slide in t.get("slides", []):
            sizes[slide["card"]] = (w, h)
    return sizes


def render(post_path: pathlib.Path) -> list[pathlib.Path]:
    post = json.loads(post_path.read_text())
    out_dir = post_path.with_suffix("")
    out_dir.mkdir(exist_ok=True)
    cardtags.seed(post_path.stem)
    written = []
    sizes = card_sizes()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for n, ctx in enumerate(contexts(post, post_path.parent), 1):
            html = render_to_string(f"iris/cards/{ctx['pack']}/{ctx['card']}.html", ctx)
            page = browser.new_page(viewport=dict(zip(("width", "height"), sizes.get(ctx["card"], (1080, 1350)))))
            page.set_content(html, wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(250)  # let the shrink-to-fit settle after the fonts
            out = out_dir / f"{n:02d}-{ctx['card']}.png"
            page.screenshot(path=str(out))
            page.close()
            written.append(out)
        browser.close()
    return written


if __name__ == "__main__":
    import catalogue  # every template and shared piece must be in catalogue.json
    problems = catalogue.check(quiet=True)
    if problems:
        sys.exit("catalogue.json is out of date, so nothing was rendered:\n  "
                 + "\n  ".join(problems) + "\nAdd them to catalogue.json (see README.md, \"The catalogue\").")
    for arg in sys.argv[1:]:
        for path in render(pathlib.Path(arg)):
            print(path)
