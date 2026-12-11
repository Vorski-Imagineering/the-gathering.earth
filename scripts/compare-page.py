#!/usr/bin/env python3
"""Put a live Canva page and our rebuilt page side by side, and list where their words differ.

    python3 scripts/compare-page.py dna
    python3 scripts/compare-page.py dna --ours http://127.0.0.1:8768/dna/ --widths 1440,390
    python3 scripts/compare-page.py portugal-pt --canva https://the-gathering.earth/portugal-pt

For each width it opens both pages in headless Chromium, scrolls them through so every lazy
image loads, and writes into .compare/<page>/ (ignored by Git, because Canva pages show people):

  section-<width>-<n>.png    Canva's design page n beside our section marked data-canva-page="n",
                             both at the same width: one sheet per section, no drift. This is
                             what to look at and to show the person.
  side-by-side-<width>.png   the whole of both pages, Canva on the left
  band-<width>-<n>.png       the same cut into bands one screen tall (they drift apart as soon
                             as one section is taller than the other; prefer the section sheets)
  words.txt                  every place the words differ, section by section
  report.txt                 sizes, sections, requests that left our site, images without alt text

Mark each of our sections with the Canva design page it rebuilds: <section data-canva-page="2">
(the hero and the footer too, on a wrapping element). Canva's live page keeps each design page
as a <section id="PB...">, in order; our marked elements are paired with them by number.

Defaults: Canva is https://the-gathering.earth/<page> (the live site, until the switch);
ours is http://127.0.0.1:8768/<page>/ (a local server at the repository root:
python3 -m http.server 8768). Widths 1440 (the design) and 390 (a phone).
Needs Playwright and Pillow: it runs itself under brand/instagram/.venv (see that README).
"""
import argparse
import difflib
import os
import pathlib
import re
import sys
from urllib.parse import urlparse

ROOT = pathlib.Path(__file__).resolve().parent.parent
VENV = ROOT / "brand" / "instagram" / ".venv"
try:
    from PIL import Image, ImageDraw
    from playwright.sync_api import sync_playwright
except ImportError:
    py = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if py.exists() and pathlib.Path(sys.prefix).resolve() != py.parents[1].resolve():
        os.execv(py, [str(py), __file__, *sys.argv[1:]])
    sys.exit("Needs Playwright and Pillow: set up brand/instagram/.venv as brand/instagram/README.md says")

def words(text):
    """The page's words in order, so line breaks and capitals don't count as differences."""
    text = text.replace("\u2013", "-").replace("\u2014", "-").replace("\u2019", "'").replace("\u00a0", " ")
    return text.split()


def word_diff(a, b, context=6):
    """Each place the word sequences differ, with a few words of context either side."""
    la, lb = [w.lower().strip(".,;:!?\"'()") for w in a], [w.lower().strip(".,;:!?\"'()") for w in b]
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, la, lb, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        # A run of 4+ words found elsewhere on the other side was moved (Canva's reading order
        # differs from ours), not changed. A short run beside a moved block counts as moved too
        # (a heading); a short run on its own never does (a dropped "a" is a real change).
        ca, ob = " ".join(la[i1:i2]), " ".join(lb[j1:j2])
        full_a, full_b = " ".join(la), " ".join(lb)
        moved_a = i2 - i1 >= 4 and ca in full_b
        moved_b = j2 - j1 >= 4 and ob in full_a
        if moved_a or moved_b:
            ok_a = not ca or moved_a or ca in full_b
            ok_b = not ob or moved_b or ob in full_a
            if ok_a and ok_b:
                continue
        before = " ".join(a[max(0, i1 - context):i1])
        after = " ".join(a[i2:i2 + context])
        out.append(f"- …{before} [CANVA: {' '.join(a[i1:i2]) or '(nothing)'}] [OURS: {' '.join(b[j1:j2]) or '(nothing)'}] {after}…")
    return out


def capture(browser, url, width, shot, phone):
    ctx = browser.new_context(viewport={"width": width, "height": 900}, device_scale_factor=1,
                              is_mobile=phone, has_touch=phone)
    page = ctx.new_page()
    host = urlparse(url).netloc
    outside, failed = set(), []
    page.on("request", lambda r: urlparse(r.url).netloc not in (host, "") and outside.add(urlparse(r.url).netloc))
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.goto(url, wait_until="networkidle", timeout=90000)
    # Canva pages scroll inside an inner box, not the window: find the tallest scroller.
    find = """() => { let best = document.scrollingElement, h = best.scrollHeight;
      for (const el of document.querySelectorAll('*')) {
        const st = getComputedStyle(el);
        if (/(auto|scroll)/.test(st.overflowY) && el.scrollHeight > el.clientHeight + 50 && el.scrollHeight > h) { best = el; h = el.scrollHeight; }
      }
      best.setAttribute('data-compare-scroller', ''); return h; }"""
    height = page.evaluate(find)
    # Scroll through so lazy images and Canva's sections load, then back to the top.
    for y in range(0, height, 600):
        page.evaluate(f"document.querySelector('[data-compare-scroller]').scrollTo(0, {y}); window.scrollTo(0, {y})")
        page.wait_for_timeout(150)
    page.evaluate("document.querySelector('[data-compare-scroller]').scrollTo(0, 0); window.scrollTo(0, 0)")
    # Make the window as tall as the content, so one screenshot holds the whole page.
    page.set_viewport_size({"width": width, "height": min(int(height), 30000)})
    page.wait_for_timeout(1500)
    page.screenshot(path=str(shot), full_page=True)
    text = page.evaluate("document.body.innerText")
    # Section boxes: Canva's design pages, or our elements marked with the page they rebuild.
    boxes = page.evaluate("""() => {
      const canva = [...document.querySelectorAll('section[id^="PB"]')];
      const els = canva.length ? canva.map((el, i) => [i + 1, el]) :
        [...document.querySelectorAll('[data-canva-page]')].map(el => [parseInt(el.dataset.canvaPage, 10), el]);
      return els.map(([n, el]) => { const r = el.getBoundingClientRect();
        return [n, Math.round(r.top + window.scrollY), Math.round(r.height), el.innerText]; }); }""")
    no_alt = page.evaluate("[...document.images].filter(i => !i.hasAttribute('alt')).map(i => i.currentSrc || i.src).slice(0, 20)")
    ctx.close()
    return text, sorted(outside), failed, no_alt, boxes


def side_by_side(left, right, out_dir, width, band_h):
    a, b = Image.open(left).convert("RGB"), Image.open(right).convert("RGB")
    gap, label = 24, 36
    w = a.width + gap + b.width
    h = max(a.height, b.height)
    sheet = Image.new("RGB", (w, h + label), (255, 255, 255))
    sheet.paste(a, (0, label))
    sheet.paste(b, (a.width + gap, label))
    d = ImageDraw.Draw(sheet)
    d.text((8, 10), "CANVA (live)", fill=(200, 40, 0))
    d.text((a.width + gap + 8, 10), "OURS", fill=(0, 110, 60))
    d.rectangle([a.width, 0, a.width + gap - 1, h + label], fill=(40, 40, 40))
    full = out_dir / f"side-by-side-{width}.png"
    sheet.save(full)
    bands = []
    for n, y in enumerate(range(0, h, band_h), start=1):
        part = sheet.crop((0, y + (label if y else 0), w, min(h + label, y + band_h + label)))
        p = out_dir / f"band-{width}-{n:02d}.png"
        part.save(p)
        bands.append(p)
    return full, bands, a.height, b.height


def section_sheets(c_shot, o_shot, c_boxes, o_boxes, out_dir, width):
    """One sheet per Canva design page: Canva's page on the left, our matching section on the right."""
    a, b = Image.open(c_shot).convert("RGB"), Image.open(o_shot).convert("RGB")
    ours = {}
    for n, top, h, _ in o_boxes:
        ours.setdefault(n, []).append((top, h))
    sheets, notes = [], []
    for n, top, h, _ in c_boxes:
        left = a.crop((0, top, a.width, min(a.height, top + h)))
        parts = [b.crop((0, t, b.width, min(b.height, t + hh))) for t, hh in ours.get(n, [])]
        right_h = sum(p.height for p in parts) or 120
        gap, label = 24, 36
        sheet = Image.new("RGB", (a.width + gap + b.width, max(left.height, right_h) + label), (255, 255, 255))
        sheet.paste(left, (0, label))
        y = label
        for p in parts:
            sheet.paste(p, (a.width + gap, y))
            y += p.height
        d = ImageDraw.Draw(sheet)
        d.rectangle([a.width, 0, a.width + gap - 1, sheet.height], fill=(40, 40, 40))
        d.text((8, 10), f"CANVA page {n} ({left.height}px)", fill=(200, 40, 0))
        d.text((a.width + gap + 8, 10), f"OURS data-canva-page={n} ({right_h if parts else 0}px)"
               + ("" if parts else "  NOTHING MARKED FOR THIS PAGE"), fill=(0, 110, 60))
        path = out_dir / f"section-{width}-{n:02d}.png"
        sheet.save(path)
        sheets.append(path)
        if not parts:
            notes.append(f"Canva page {n} has no section of ours marked data-canva-page=\"{n}\".")
        elif width >= 768 and abs(right_h - left.height) > 0.15 * left.height:
            notes.append(f"Page {n}: ours is {right_h}px tall, Canva's {left.height}px.")
    extra = sorted(set(ours) - {n for n, *_ in c_boxes})
    if extra:
        notes.append(f"Ours marks pages Canva doesn't have: {extra}.")
    return sheets, notes


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", help="the page's path, e.g. dna or portugal-pt")
    ap.add_argument("--canva", help="the live Canva page (default https://the-gathering.earth/<page>)")
    ap.add_argument("--ours", help="our page (default http://127.0.0.1:8768/<page>/)")
    ap.add_argument("--widths", default="1440,390")
    args = ap.parse_args()

    page = args.page.strip("/")
    canva = args.canva or f"https://the-gathering.earth/{page}"
    ours = args.ours or f"http://127.0.0.1:8768/{page}/"
    out = ROOT / ".compare" / (page or "home")
    out.mkdir(parents=True, exist_ok=True)
    report = [f"Canva: {canva}", f"Ours:  {ours}", ""]

    with sync_playwright() as p:
        browser = p.chromium.launch()
        texts, boxes = {}, {}
        for width in [int(x) for x in args.widths.split(",")]:
            phone = width < 768
            c_shot, o_shot = out / f"canva-{width}.png", out / f"ours-{width}.png"
            c_text, _, _, _, c_boxes = capture(browser, canva, width, c_shot, phone)
            o_text, outside, failed, no_alt, o_boxes = capture(browser, ours, width, o_shot, phone)
            texts.setdefault("canva", c_text)
            texts.setdefault("ours", o_text)
            boxes.setdefault("canva", c_boxes)
            boxes.setdefault("ours", o_boxes)
            if c_boxes and o_boxes:
                sheets, notes = section_sheets(c_shot, o_shot, c_boxes, o_boxes, out, width)
                report += [f"Width {width}: {len(sheets)} section sheets (section-{width}-NN.png)."] + [f"  {x}" for x in notes]
            elif not o_boxes:
                report += [f"Width {width}: no section of ours is marked data-canva-page, so no section sheets."]
            full, bands, ch, oh = side_by_side(c_shot, o_shot, out, width, 900 if not phone else 1400)
            report += [f"Width {width}: Canva page {ch}px long, ours {oh}px. Sheet: {full.name}, "
                       f"{len(bands)} bands."]
            if width == max(int(x) for x in args.widths.split(",")):
                report += ["Requests from our page to other sites: " + (", ".join(outside) or "none")]
                report += ["Failed requests on our page: " + (", ".join(failed[:10]) or "none")]
                report += ["Images without alt: " + (", ".join(no_alt) or "none")]
        browser.close()

    diffs, lines = [], []
    if boxes.get("canva") and boxes.get("ours"):
        # Section by section: Canva's reading order inside a page differs from ours, the pages don't.
        lines = ["# Where the words differ, section by section",
                 "# Case, line breaks and dash styles are ignored. Our header and footer show up as extra words.", ""]
        ours_by = {}
        for n, _, _, t in boxes["ours"]:
            ours_by[n] = ours_by.get(n, "") + "\n" + t
        for n, _, _, t in boxes["canva"]:
            cw, ow = words(t), words(ours_by.get(n, ""))
            d = word_diff(cw, ow) if ow else [f"- (nothing of ours is marked for page {n})"]
            if d and sorted(w.lower().strip(".,;:!?\"'()") for w in cw) == sorted(w.lower().strip(".,;:!?\"'()") for w in ow):
                d = ["- same words, in a different order"]
            lines += [f"## Page {n}", ""] + (d or ["- same"]) + [""]
            diffs += [x for x in d if not x.startswith("- same")]
    else:
        diffs = word_diff(words(texts["canva"]), words(texts["ours"]))
        lines = ["# Where the words differ, in page order",
                 "# Case, line breaks and dash styles are ignored. Our menu and footer show up as extra words.", ""] + diffs
    (out / "words.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    report += ["", f"Words: {len(diffs)} places where Canva's words and ours differ (words.txt)."]
    (out / "report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("\n".join(report))
    print(f"\nWritten to {out.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
