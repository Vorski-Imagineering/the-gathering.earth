#!/usr/bin/env python3
"""Part A of the test plan: the automated checks on the site's active pages.

    python3 scripts/check-site.py                 every active page, served from this folder
    python3 scripts/check-site.py dna portugal    only these pages ("" or "home" is the home page)
    python3 scripts/check-site.py --base https://vorski-imagineering.github.io/the-gathering.earth/
                                                  also open the pages on the preview (or the domain)
    python3 scripts/check-site.py dna --devices   also screenshots at 375, 768 and 1440 px (part C, first pass)
    python3 scripts/check-site.py --after-switch  the page must NOT carry noindex any more

The active pages are the ones in _layout/site.json, without the Archive group, plus /sitemap
(every footer links it). A page that is
not built yet is listed as "not built", not failed. For each built page it checks:

  Opens         the page answers 200 at /path/ (and /path reaches it)
  Layout        build-layout.py --check passes for it, and it has the shared header and footer
  Links/files   every local link, image, stylesheet, script and CSS url() is a file here
                (a link to an active page not built yet is listed, not failed)
  No Canva      nothing from canva.com, canva-embed.com or _assets/, no Canva iframe
  Outside       nothing loads from another site, except Google Fonts
  Alt           every <img> has alt (alt="" is fine for decoration)
  Img <1MB      no image file over 1 MB
  Weight <5MB   the page with everything it loads
  Noindex       <meta name="robots" content="noindex"> while the site is a draft
  Relative      no link or file path starting with "/" (they break on the github.io preview)
  JSON-LD       every application/ld+json block parses (none is fine)

The file checks read the files on disk, i.e. what a push would publish. If Playwright is there
(brand/instagram/.venv; the script re-runs itself under it), it also opens each page in headless
Chromium, scrolls it through and adds what only a browser sees: requests that failed or left
the site, images and links that scripts add, script errors, and the real weight.
With --devices it writes screenshots to .compare/<page>/devices/ (ignored by Git) and checks at
each width that nothing scrolls sideways, every image loaded, and the menu opens on a phone.

Exit status 0 when every built page passes, 1 otherwise. Standard library, plus Playwright
if it is there.
"""
import argparse
import functools
import html.parser
import http.server
import json
import os
import pathlib
import re
import subprocess
import sys
import threading
import urllib.error
import urllib.request
from urllib.parse import urljoin, urlparse, unquote

ROOT = pathlib.Path(__file__).resolve().parent.parent
VENV = ROOT / "brand" / "instagram" / ".venv"

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    py = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if py.exists() and pathlib.Path(sys.prefix).resolve() != py.parents[1].resolve():
        os.execv(py, [str(py), __file__, *sys.argv[1:]])
    sync_playwright = None

ALLOWED_HOSTS = {"fonts.googleapis.com", "fonts.gstatic.com"}
CANVA = re.compile(r"canva\.com|canva-embed\.com|(^|[/\"'(])_assets/", re.I)
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".avif"}
FONT_EXT = {".ttf", ".otf", ".woff", ".woff2"}
MB = 1024 * 1024
WIDTHS = (375, 768, 1440)

COLUMNS = ["Opens", "Layout", "Links/files", "No Canva", "Outside", "Alt", "Img <1MB",
           "Weight <5MB", "Noindex", "Relative", "JSON-LD"]


# ---------------------------------------------------------------- the active pages

def active_pages():
    site = json.loads((ROOT / "_layout" / "site.json").read_text(encoding="utf-8"))
    out = []
    for g in site["groups"]:
        if g["title"] == "Archive":
            continue
        for p in g["pages"]:
            path = p["path"].strip("/")
            if path not in out:
                out.append(path)
    # The site map is not in a group: build-layout.py links it from every footer ("More").
    if "sitemap" not in out:
        out.append("sitemap")
    return out


def page_file(path):
    return ROOT / path / "index.html" if path else ROOT / "index.html"


def label(path):
    return "/" + path if path else "/"


# ---------------------------------------------------------------- reading a page's file

class PageParser(html.parser.HTMLParser):
    """Collects what the checks need: references, images, the robots meta, JSON-LD, styles."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs = []          # (kind, value): kind is "link" (a), "load" (fetched by the browser)
        self.imgs = []          # attrs of each <img>
        self.iframes = []
        self.robots = []
        self.jsonld = []
        self.styles = []        # inline style="" and <style> text, for url()
        self._in = None
        self._buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("style"):
            self.styles.append(a["style"])
        if tag == "a" and a.get("href") is not None:
            self.refs.append(("link", a["href"]))
        elif tag == "link" and a.get("href"):
            rel = (a.get("rel") or "").lower()
            if rel in ("canonical", "alternate"):
                self.refs.append(("link", a["href"]))
            else:
                self.refs.append(("load", a["href"]))
        elif tag in ("script", "iframe", "source", "video", "audio", "embed", "track") and a.get("src"):
            self.refs.append(("load", a["src"]))
        if tag == "img":
            self.imgs.append(a)
            if a.get("src"):
                self.refs.append(("load", a["src"]))
        for key in ("srcset",):
            if a.get(key):
                for part in a[key].split(","):
                    if part.strip():
                        self.refs.append(("load", part.strip().split()[0]))
        if tag in ("video",) and a.get("poster"):
            self.refs.append(("load", a["poster"]))
        if tag == "iframe":
            self.iframes.append(a.get("src") or "")
        if tag == "meta" and (a.get("name") or "").lower() == "robots":
            self.robots.append((a.get("content") or "").lower())
        if tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._in, self._buf = "jsonld", []
        elif tag == "style":
            self._in, self._buf = "style", []

    def handle_data(self, data):
        if self._in:
            self._buf.append(data)

    def handle_endtag(self, tag):
        if self._in == "jsonld" and tag == "script":
            self.jsonld.append("".join(self._buf))
            self._in = None
        elif self._in == "style" and tag == "style":
            self.styles.append("".join(self._buf))
            self._in = None


CSS_URL = re.compile(r"""url\(\s*(['"]?)([^'")]+)\1\s*\)""")
CSS_IMPORT = re.compile(r"""@import\s+(?:url\()?\s*['"]([^'"]+)['"]""")


def is_external(ref):
    return bool(urlparse(ref).scheme) or ref.startswith("//")


def skip_ref(ref):
    r = ref.strip()
    return (not r or r.startswith("#") or r.startswith("data:")
            or r.split(":", 1)[0].lower() in ("mailto", "tel", "javascript", "sms"))


def resolve_local(base_file, ref):
    """The file a relative reference points to, on disk (None if it climbs out of the repo)."""
    clean = unquote(ref.split("#", 1)[0].split("?", 1)[0])
    if clean.startswith("/"):
        target = ROOT / clean.lstrip("/")
    else:
        target = (base_file.parent / clean)
    try:
        target = target.resolve()
        target.relative_to(ROOT)
    except ValueError:
        return None
    if clean == "" or clean.endswith("/") or target.is_dir():
        target = target / "index.html"
    return target


def css_refs(css_file, seen):
    """Every url() and @import in a local stylesheet, following its imports."""
    if css_file in seen or not css_file.is_file():
        return []
    seen.add(css_file)
    text = css_file.read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    out = []
    for m in CSS_IMPORT.finditer(text):
        out.append((css_file, m.group(1)))
        if not is_external(m.group(1)):
            t = resolve_local(css_file, m.group(1))
            if t:
                out += css_refs(t, seen)
    for m in CSS_URL.finditer(text):
        if not skip_ref(m.group(2)):
            out.append((css_file, m.group(2)))
    return out


def stale_pages():
    """build-layout.py --check, once: the pages it says are out of date."""
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build-layout.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode == 0:
        return set(), None
    stale = {l.strip() for l in r.stdout.splitlines()[1:] if l.strip()}
    return stale, (r.stdout + r.stderr).strip()


def file_checks(path, active, stale, after_switch):
    """Every check that reads the page's files. Returns {column: (ok, [details])}, notes, weight."""
    f = page_file(path)
    text = f.read_text(encoding="utf-8", errors="replace")
    p = PageParser()
    p.feed(text)
    res = {c: [] for c in COLUMNS}
    notes = []
    unbuilt = {page_file(a).resolve() for a in active if not page_file(a).exists()}

    # Layout
    rel = f.relative_to(ROOT).as_posix()
    if rel in stale:
        res["Layout"].append("header/footer out of date: run python3 scripts/build-layout.py")
    for mark in ("site-header", "site-footer"):
        if f"<!-- {mark}" not in text:
            res["Layout"].append(f"no <!-- {mark} --> marker: the shared {mark.split('-')[1]} is missing")

    # Every reference: from the HTML, from inline styles, and from local stylesheets.
    refs = [(f, kind, r.strip()) for kind, r in p.refs if not skip_ref(r)]
    for s in p.styles:
        refs += [(f, "load", m.group(2).strip()) for m in CSS_URL.finditer(s) if not skip_ref(m.group(2))]
    seen_css = set()
    for _, kind, r in list(refs):
        if kind == "load" and not is_external(r) and r.split("?")[0].endswith(".css"):
            t = resolve_local(f, r)
            if t:
                refs += [(cf, "load", cr.strip()) for cf, cr in css_refs(t, seen_css)]

    loaded, unbuilt_links = set(), []
    for base, kind, r in refs:
        where = "" if base == f else f" (in {base.relative_to(ROOT).as_posix()})"
        if CANVA.search(r):
            res["No Canva"].append(f"{r}{where}")
        if is_external(r):
            host = urlparse(r if not r.startswith("//") else "https:" + r).netloc.lower()
            if r.startswith("//"):
                res["Relative"].append(f"protocol-relative address {r}{where}")
            if kind == "load" and urlparse(r).scheme in ("http", "https", "") and host not in ALLOWED_HOSTS \
                    and not CANVA.search(r):
                res["Outside"].append(f"loads from {host}: {r}{where}")
            continue
        if r.startswith("/"):
            res["Relative"].append(f"{r}{where}: write it relative to the page")
        t = resolve_local(base, r)
        if t is None:
            res["Links/files"].append(f"{r}{where} points outside the site")
            continue
        if not t.exists() and not t.suffix and (t / "index.html").exists():
            t = t / "index.html"
        if not t.exists():
            if r.startswith("/"):
                continue  # already a Relative failure
            if kind == "link" and (t in unbuilt or (t / "index.html") in unbuilt):
                unbuilt_links.append(r.split("#")[0])
            else:
                res["Links/files"].append(f"{r}{where}: no such file")
            continue
        if kind == "load":
            loaded.add(t)

    if unbuilt_links:
        names = list(dict.fromkeys(u.strip("./").rstrip("/") for u in unbuilt_links))
        notes.append(f"links to {len(names)} active page(s) not built yet (fine until the switch): "
                     + ", ".join(names))
    for src in p.iframes:
        if "canva" in src.lower():
            res["No Canva"].append(f"Canva iframe: {src}")
    if not res["No Canva"]:  # Canva named anywhere else in the page (scripts, data, comments)
        for m in CANVA.finditer(text):
            line = text[:m.start()].count("\n") + 1
            res["No Canva"].append(f"line {line}: …{text[max(0, m.start() - 30):m.end() + 30].strip()}…".replace("\n", " "))

    # Alt text
    for a in p.imgs:
        if "alt" not in a:
            res["Alt"].append(f"<img src=\"{a.get('src', '')}\"> has no alt")
    empty = [a.get("src", "") for a in p.imgs if a.get("alt") == "" and a.get("aria-hidden") != "true"
             and "/logos/" not in a.get("src", "") and not a.get("src", "").endswith(".svg")]
    if empty:
        notes.append(f"{len(empty)} photo(s) with empty alt=\"\", fine only if decoration: "
                     + ", ".join(empty[:8]) + (" …" if len(empty) > 8 else ""))

    # Sizes and weight (fonts are left to the browser: only the ones a page uses are loaded)
    weight = f.stat().st_size
    for t in sorted(loaded):
        size = t.stat().st_size
        if t.suffix.lower() in IMAGE_EXT and size > MB:
            res["Img <1MB"].append(f"{t.relative_to(ROOT).as_posix()} is {size / MB:.1f} MB")
        if t.suffix.lower() not in FONT_EXT:
            weight += size

    # Noindex
    has_noindex = any("noindex" in c for c in p.robots)
    if after_switch and has_noindex:
        res["Noindex"].append("still carries noindex after the switch")
    if not after_switch and not has_noindex:
        res["Noindex"].append('no <meta name="robots" content="noindex"> (the site is still a draft)')

    # JSON-LD
    for i, block in enumerate(p.jsonld, 1):
        try:
            json.loads(block)
        except json.JSONDecodeError as ex:
            res["JSON-LD"].append(f"block {i} does not parse: {ex}")
    if p.jsonld:
        notes.append(f"{len(p.jsonld)} JSON-LD block(s)")

    # For agents (test plan A.10): listed in llms.txt, sitemap.xml, pages.json, where they exist.
    for name in ("llms.txt", "sitemap.xml", "pages.json"):
        lf = ROOT / name
        if lf.exists():
            body = lf.read_text(encoding="utf-8", errors="replace")
            needle = "/" + path + ("/" if path else "")
            if needle not in body and (path and path not in body):
                notes.append(f"not listed in {name}")

    heavy = sorted(((t.stat().st_size, t.relative_to(ROOT).as_posix()) for t in loaded
                    if t.suffix.lower() not in FONT_EXT), reverse=True)[:5]
    return res, list(dict.fromkeys(notes)), weight, heavy


# ---------------------------------------------------------------- serving and opening

def serve():
    handler = functools.partial(Quiet, directory=str(ROOT))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}/"


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def answers(base, path):
    """Opens: /path/ answers 200, and /path (no slash) reaches it."""
    problems = []
    for url in ([urljoin(base, path + "/"), urljoin(base, path)] if path else [base]):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "check-site"}),
                                        timeout=30) as r:
                if r.status != 200:
                    problems.append(f"{url} answered {r.status}")
        except urllib.error.HTTPError as ex:
            problems.append(f"{url} answered {ex.code}")
        except Exception as ex:  # noqa: BLE001 — any failure to open is the finding
            problems.append(f"{url} did not open: {ex}")
    return problems


SCROLL = """async () => { const h = document.scrollingElement.scrollHeight;
  for (let y = 0; y < h; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); }
  window.scrollTo(0, 0); }"""


def browser_checks(browser, url, base_host):
    """What only a browser sees, at desktop width."""
    ctx = browser.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page()
    outside, failed, errors, size = set(), [], [], [0]
    page.on("request", lambda r: (urlparse(r.url).netloc not in (base_host, "")
                                   and urlparse(r.url).scheme in ("http", "https")
                                   and outside.add(r.url)))
    page.on("requestfailed", lambda r: failed.append(f"{r.url} ({r.failure})"))

    def finished(r):
        resp = r.response()
        if resp and resp.status >= 400:
            failed.append(f"{r.url} ({resp.status})")
        if resp:
            length = resp.headers.get("content-length")
            if length and length.isdigit():
                size[0] += int(length)
            else:
                try:
                    size[0] += r.sizes().get("responseBodySize", 0) or 0
                except Exception:  # noqa: BLE001 — a size we cannot read is left out
                    pass
    page.on("requestfinished", finished)
    page.on("pageerror", lambda ex: errors.append(str(ex).splitlines()[0]))
    page.goto(url, wait_until="networkidle", timeout=90000)
    page.evaluate(SCROLL)
    page.wait_for_load_state("networkidle")
    dom = page.evaluate("""() => ({
      noAlt: [...document.images].filter(i => !i.hasAttribute('alt')).map(i => i.getAttribute('src')),
      rootLinks: [...document.querySelectorAll('[href],[src]')]
         .map(e => e.getAttribute('href') ?? e.getAttribute('src'))
         .filter(v => v && v.startsWith('/') && !v.startsWith('//')),
      broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src'))
         .map(i => i.getAttribute('src')),
    })""")
    ctx.close()
    return {"outside": sorted(outside), "failed": failed, "errors": errors, "bytes": size[0], **dom}


def device_checks(browser, url, out_dir):
    """Part C, first pass: screenshots at phone, tablet and laptop widths, and what can be measured."""
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for width in WIDTHS:
        phone = width < 768
        ctx = browser.new_context(viewport={"width": width, "height": 812 if phone else 1000},
                                  device_scale_factor=2 if phone else 1, is_mobile=phone, has_touch=phone)
        page = ctx.new_page()
        page.goto(url, wait_until="networkidle", timeout=90000)
        page.evaluate(SCROLL)
        page.wait_for_load_state("networkidle")
        m = page.evaluate("""() => {
          const se = document.scrollingElement;
          const wide = [...document.body.querySelectorAll('*')].filter(e => {
            const r = e.getBoundingClientRect(); return r.width > 0 && r.right > innerWidth + 1; })
            .slice(0, 5).map(e => e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\\s+/).join('.') : ''));
          const small = [...document.body.querySelectorAll('p, li, a, span, td, label, button')].filter(e => {
            if (!e.offsetParent || !e.textContent.trim()) return false;
            return parseFloat(getComputedStyle(e).fontSize) < 12; }).length;
          const broken = [...document.images].filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src')).length;
          return { sideways: se.scrollWidth > innerWidth + 1, scrollWidth: se.scrollWidth, wide, small, broken };
        }""")
        menu = "n/a"
        btn = page.locator(".site-menu-btn")
        if btn.count() and btn.first.is_visible():
            btn.first.click()
            page.wait_for_timeout(300)
            ok = page.evaluate("""() => { const h = document.querySelector('.site-head');
              const n = document.querySelector('.site-nav');
              return !!(h && h.classList.contains('is-open') && n && n.getBoundingClientRect().height > 0); }""")
            menu = "opens" if ok else "DOES NOT OPEN"
            if ok:
                page.screenshot(path=str(out_dir / f"{width}-menu-open.png"))
            btn.first.click()
        page.screenshot(path=str(out_dir / f"{width}.png"), full_page=True)
        ctx.close()
        rows.append((width, m, menu))
    return rows


# ---------------------------------------------------------------- the report

def table(rows, headers):
    widths = [max(len(str(x)) for x in col) for col in zip(headers, *rows)]
    line = lambda r: "  ".join(str(x).ljust(w) for x, w in zip(r, widths))
    return "\n".join([line(headers), line(["-" * w for w in widths])] + [line(r) for r in rows])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pages", nargs="*", help='pages to check, e.g. dna sitemap ("home" for the home page); default all active')
    ap.add_argument("--base", help="open the pages here instead of a local server, e.g. the github.io preview")
    ap.add_argument("--devices", action="store_true", help="screenshots and checks at 375, 768 and 1440 px")
    ap.add_argument("--no-browser", action="store_true", help="only the file checks, no headless browser")
    ap.add_argument("--after-switch", action="store_true", help="the domain has switched: noindex must be gone")
    args = ap.parse_args()

    active = active_pages()
    wanted = active
    if args.pages:
        wanted = []
        for w in args.pages:
            w = "" if w.strip("/") in ("", "home", "index") else w.strip("/")
            if w not in active:
                sys.exit(f"{label(w)} is not an active page in _layout/site.json. Active: "
                         + ", ".join(label(a) for a in active))
            wanted.append(w)

    stale, stale_msg = stale_pages()
    srv = None
    base = args.base
    if not base:
        srv, base = serve()
    if not base.endswith("/"):
        base += "/"

    use_browser = not args.no_browser and sync_playwright is not None
    pw = browser = None
    if use_browser:
        pw = sync_playwright().start()
        browser = pw.chromium.launch()

    rows, details, devices, not_built = [], [], [], []
    for path in wanted:
        if not page_file(path).exists():
            not_built.append(label(path))
            rows.append([label(path)] + ["–"] * len(COLUMNS) + ["not built"])
            continue
        res, notes, weight, heavy = file_checks(path, active, stale, args.after_switch)
        static_root = {d.split(":")[0] for d in res["Relative"]}
        res["Opens"] += answers(base, path)
        url = urljoin(base, path + "/" if path else "")
        if browser:
            b = browser_checks(browser, url, urlparse(base).netloc)
            canva = [u for u in b["outside"] if CANVA.search(u)]
            res["No Canva"] += [f"browser loaded {u}" for u in canva]
            res["Outside"] += [f"browser loaded {u}" for u in b["outside"]
                               if u not in canva and urlparse(u).netloc not in ALLOWED_HOSTS]
            res["Links/files"] += [f"failed to load {u}" for u in b["failed"]]
            res["Links/files"] += [f"image did not load: {s}" for s in b["broken"]]
            res["Links/files"] += [f"script error: {e}" for e in b["errors"]]
            res["Alt"] += [f"<img src=\"{s}\"> (added by a script) has no alt"
                           for s in b["noAlt"] if not any(s and s in d for d in res["Alt"])]
            res["Relative"] += [f"{v} (added by a script): write it relative to the page"
                                for v in sorted(set(b["rootLinks"])) if v not in static_root]
            weight = b["bytes"]  # what the browser really loaded; the file sum counts unused CSS images too
        if weight > 5 * MB:
            res["Weight <5MB"].append(f"{weight / MB:.1f} MB; the heaviest files: "
                                      + ", ".join(f"{n} {sz / MB:.1f} MB" for sz, n in heavy))
        failed = [c for c in COLUMNS if res[c]]
        rows.append([label(path)] + [("FAIL" if res[c] else "pass") for c in COLUMNS]
                    + [f"{weight / MB:.1f} MB"])
        if failed or notes:
            details.append((label(path), [(c, d) for c in COLUMNS for d in res[c]], notes))
        if browser and args.devices:
            out = ROOT / ".compare" / (path or "home") / "devices"
            devices.append((label(path), out, device_checks(browser, url, out)))

    if browser:
        browser.close()
        pw.stop()
    if srv:
        srv.shutdown()

    where = args.base or "a local server at this folder"
    print(f"Part A, automated checks: {len(wanted)} active page(s), opened from {where}.")
    print("Browser checks: " + ("yes (headless Chromium)" if use_browser else
                                "no" + (" (--no-browser)" if args.no_browser else
                                        " (Playwright not found: set up brand/instagram/.venv)")))
    print()
    print(table(rows, ["Page"] + COLUMNS + ["Weight"]))
    if stale_msg:
        print("\nbuild-layout.py --check:\n  " + stale_msg.replace("\n", "\n  "))
    for page, problems, notes in details:
        print(f"\n{page}")
        for c, d in problems:
            print(f"  FAIL  {c}: {d}")
        for n in notes:
            print(f"  note  {n}")
    for page, out, rws in devices:
        print(f"\nDevices, {page} (screenshots in {out.relative_to(ROOT)}/):")
        for width, m, menu in rws:
            side = f"SCROLLS SIDEWAYS ({m['scrollWidth']} px wide; e.g. {', '.join(m['wide'][:3])})" if m["sideways"] else "fits"
            print(f"  {width:>4} px: {side}; images not loaded: {m['broken']}; "
                  f"text under 12 px: {m['small']} element(s); menu: {menu}")
    if not_built:
        print(f"\nNot built yet: {', '.join(not_built)}")
    bad = any(r[1] != "–" and "FAIL" in r for r in rows)
    print("\nResult: " + ("problems to fix (above)." if bad else "every built page passes."))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
