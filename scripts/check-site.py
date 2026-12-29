#!/usr/bin/env python3
"""Part A of the test plan: the automated checks on the whole site.

    npm run build && python3 scripts/check-site.py       every page, from the built copy in dist/
    python3 scripts/check-site.py dna partner            only these pages ("home" is the home page)
    python3 scripts/check-site.py --base https://the-gathering.earth/     the live site
    python3 scripts/check-site.py --devices              also at 390, 768, 1024 and 1440 px, with screenshots

(On Windows: py -3 instead of python3.) It reads everything over the web address it is given, so the
local copy and the live site get the same checks. For each page in _layout/site.json, plus /sitemap:

  Opens      /path and /path/ both answer
  Layout     the shared header and footer are there
  Links      every link to our own site, picture, stylesheet, script and font answers
  No Canva   nothing is loaded from Canva (a link to a Canva template is fine)
  Outside    nothing is loaded from another site
  Alt        every picture has an alt (alt="" only for decoration)
  Pictures   no picture over 1 MB
  Weight     the page with everything it loads is under 5 MB
  Findable   no "noindex", and a canonical address of its own
  Agents     its JSON-LD parses and says WebPage (Organization on the home page, Event on a gathering's
             page), and it is listed in llms.txt, sitemap.xml and pages.json

And for the site: every address in Documents/website-migration/inventory.csv answers, and a forward
lands on a page that answers; every archive page has its banner, no old gatheringoftribes.earth
address, and files that still match the checksums Canva's code checks (if not, the page is blank).

The parts only a browser sees (weight, failed files, script errors, --devices) need `npm ci`; without it they
are skipped and the report says so. Exit status 0 when all passes, 1 otherwise.
"""
import argparse, base64, concurrent.futures as cf, csv, functools, hashlib, html.parser, http.server
import json, os, pathlib, re, subprocess, sys, threading, urllib.error, urllib.request
from urllib.parse import urljoin, urlparse, urldefrag, quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
MB = 1024 * 1024
SITE = "https://the-gathering.earth/"
CANVA = re.compile(r"//[^/]*canva(-embed)?\.(com|site)", re.I)
IMAGE = re.compile(r"\.(png|jpe?g|webp|gif|avif|svg)$", re.I)
COLUMNS = ["Opens", "Layout", "Links", "No Canva", "Outside", "Alt", "Pictures", "Weight", "Findable", "Agents"]
sys.stdout.reconfigure(encoding="utf-8")


class Parser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.loads, self.imgs, self.jsonld, self.css = [], [], [], [], []
        self.robots = self.canonical = self.refresh = ""
        self.classes, self._in, self._buf = set(), None, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.classes |= set((a.get("class") or "").split())
        self.css.append(a.get("style") or "")
        if tag == "a" and a.get("href"): self.links.append(a["href"])
        if tag == "link" and a.get("href"):
            rel = (a.get("rel") or "").lower()
            if rel == "canonical": self.canonical = a["href"]
            elif rel != "alternate": self.loads.append(a["href"])
        if tag in ("script", "img", "iframe", "source", "video", "audio", "embed") and a.get("src"): self.loads.append(a["src"])
        if a.get("poster"): self.loads.append(a["poster"])
        for part in (a.get("srcset") or "").split(","):
            if part.strip(): self.loads.append(part.split()[0])
        if tag == "img": self.imgs.append(a)
        if tag == "meta" and (a.get("name") or "").lower() == "robots": self.robots = a.get("content") or ""
        if tag == "meta" and (a.get("http-equiv") or "").lower() == "refresh":
            m = re.search(r"url=(.+)", a.get("content") or "", re.I); self.refresh = m[1].strip("'\" ") if m else ""
        if tag == "script" and a.get("type") == "application/ld+json": self._in, self._buf = "ld", []
        if tag == "style": self._in, self._buf = "css", []

    def handle_data(self, d):
        if self._in: self._buf.append(d)

    def handle_endtag(self, tag):
        if self._in == "ld" and tag == "script": self.jsonld.append("".join(self._buf)); self._in = None
        if self._in == "css" and tag == "style": self.css.append("".join(self._buf)); self._in = None


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def copyfile(self, src, out):
        try: super().copyfile(src, out)
        except ConnectionError: pass  # the browser closed the page before the file was finished


class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 256  # a page opens many files at once; the default of 5 refuses some


@functools.lru_cache(maxsize=None)
def get(url):
    """(status, final address, size, body): the body of pages and stylesheets only."""
    req = urllib.request.Request(quote(url, safe="%/:=&?~#+!$,;'@()*[]"), headers={"User-Agent": "check-site"})
    for attempt in (1, 2, 3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                kind = r.headers.get("content-type", "")
                size = int(r.headers.get("content-length") or 0)
                text = re.search("html|css|javascript|json|xml|text/plain", kind)
                body = r.read() if text or not size else b""
                return r.status, r.url, size or len(body), body if text else b""
        except urllib.error.HTTPError as e:
            if e.code < 500 or attempt == 3: return e.code, url, 0, b""
        except Exception as e:  # noqa: BLE001: a page that does not open is the finding
            if attempt == 3: return 0, url, 0, str(e).encode()


def text(url): return get(url)[3].decode("utf-8", "replace")
def parse(t): p = Parser(); p.feed(t); return p
def local(ref): return ref and not re.match(r"(#|data:|mailto:|tel:|javascript:|sms:|blob:)", ref.strip())


def ours(url, base):
    """An address on our own site, on whichever copy is being checked; None for another site."""
    u = urldefrag(url)[0]
    if u.startswith(SITE): u = urljoin(base, u[len(SITE):])
    return u if u.startswith(base) else None


def css_files(url, body, seen):
    out = []
    for ref in re.findall(r"""url\(\s*['"]?([^'")]+)""", re.sub(r'/\*.*?\*/|url\("data:[^"]*"\)', "", body, flags=re.S)) + re.findall(r"""@import\s+['"]([^'"]+)""", body):
        if not local(ref): continue
        full = urljoin(url, ref); out.append(full)
        if full.split("?")[0].endswith(".css") and full not in seen:
            seen.add(full); out += css_files(full, text(full), seen)
    return out


def check_page(path, base, lists, gatherings, pool):
    res, notes = {c: [] for c in COLUMNS}, []
    url = urljoin(base, path)
    for u in {url, url.rstrip("/") if path else url}:
        s = get(u)[0]
        if s != 200: res["Opens"].append(f"{u} answered {s or 'nothing'}")
    if res["Opens"]: return res, notes
    p = parse(text(url))
    for c, name in (("site-head", "header"), ("site-foot", "footer")):
        if c not in p.classes: res["Layout"].append(f"the shared {name} is missing")
    loads = [urljoin(url, r.strip()) for r in p.loads if local(r)]
    for block in p.css: loads += css_files(url, block, set())
    for u in list(loads):
        if u.split("?")[0].endswith(".css"): loads += css_files(u, text(u), {u})
    loads = list(dict.fromkeys(loads))
    for u in loads:
        if CANVA.search(u): res["No Canva"].append(f"loads {u}")
        elif not ours(u, base): res["Outside"].append(f"loads {u}")
    links = [urljoin(url, r.strip()) for r in p.links if local(r)]
    mine = list(dict.fromkeys(filter(None, (ours(u, base) for u in links + loads))))
    for u, (s, _, size, _) in zip(mine, pool.map(get, mine)):
        if s != 200: res["Links"].append(f"{u} answered {s or 'nothing'}")
        if IMAGE.search(u) and size > MB: res["Pictures"].append(f"{u} is {size / MB:.1f} MB")
    for a in p.imgs:
        if "alt" not in a: res["Alt"].append(f"{a.get('src')} has no alt")
    empty = [a.get("src", "") for a in p.imgs if a.get("alt") == "" and a.get("aria-hidden") != "true" and not a.get("src", "").endswith(".svg")]
    if empty: notes.append(f"{len(empty)} picture(s) marked as decoration (alt=\"\"): " + ", ".join(e.rsplit("/", 1)[-1] for e in empty[:6]))
    if "noindex" in p.robots: res["Findable"].append("carries noindex")
    if p.canonical != urljoin(SITE, path): res["Findable"].append(f"canonical is {p.canonical or 'missing'}")
    types = []
    for b in p.jsonld:
        try: types.append(json.loads(b).get("@type"))
        except ValueError as e: res["Agents"].append(f"JSON-LD does not parse: {e}")
    want = ["WebPage"] + (["Organization"] if not path else []) + (["Event"] if "/" + path in gatherings else [])
    res["Agents"] += [f"no {t} in its JSON-LD" for t in want if t not in types]
    res["Agents"] += [f"not listed in {n}" for n, body in lists.items() if urljoin(SITE, path) not in body]
    return res, notes


def check_forward(row, base):
    path = row["path"].lstrip("/")
    s, final, _, body = get(urljoin(base, path + "/" if path else ""))
    if s != 200: return f"{row['path']} answered {s or 'nothing'}"
    to = parse(body.decode("utf-8", "replace")).refresh
    if to:
        target = ours(urljoin(final, to), base)
        if target and get(target)[0] != 200: return f"{row['path']} forwards to {to}, which does not answer"


def check_archive(page, base):
    url = urljoin(base, page["path"]); body = text(url); out = []
    if get(url)[0] != 200: return [f"/{page['path']} does not open"]
    if "this page is from" not in body: out.append(f"/{page['path']} has no archive banner")
    if "gatheringoftribes.earth" in body: out.append(f"/{page['path']} still names gatheringoftribes.earth")
    for f, want in set(re.findall(r'(?:href|src)="([^":]+)"[^>]*?integrity="sha512-([^"]+)"', body)):
        if base64.b64encode(hashlib.sha512(get(urljoin(url, f))[3]).digest()).decode() != want:
            out.append(f"/{page['path']} is blank: {f} does not match its checksum (changed line endings? see .gitattributes)"); break
    return out


def browser(paths, base, devices):
    if not (ROOT / "node_modules" / "playwright").exists(): return None
    r = subprocess.run(["node", str(ROOT / "scripts" / "check-browser.mjs"), base, "1" if devices else "", *[p or "home" for p in paths]],
                       capture_output=True, text=True, encoding="utf-8", cwd=ROOT)
    if r.returncode: print("Browser checks did not run: " + r.stderr.strip()[:400]); return None
    return json.loads(r.stdout)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pages", nargs="*"); ap.add_argument("--base"); ap.add_argument("--devices", action="store_true")
    ap.add_argument("--no-browser", action="store_true")
    a = ap.parse_args()
    groups = json.loads((ROOT / "_layout/site.json").read_text(encoding="utf-8"))["groups"]
    active = [p["path"] for g in groups if g["title"] != "Archive" for p in g["pages"] if "//" not in p["path"]] + ["sitemap/"]
    archive = [p for g in groups if g["title"] == "Archive" for p in g["pages"]]
    names = [("" if n.strip("/") in ("", "home") else n.strip("/") + "/") for n in a.pages]
    unknown = [n for n in names if n not in active]
    if unknown: sys.exit("Not a current page: " + ", ".join(unknown) + "\nPages: " + ", ".join("/" + p for p in active))
    wanted, base = names or active, a.base
    if not base:
        if not (DIST / "index.html").exists(): sys.exit("No built copy in dist/: run npm run build first, or give --base")
        srv = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=str(DIST)))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{srv.server_address[1]}/"
    base = base.rstrip("/") + "/"
    lists = {n: text(urljoin(base, n)) for n in ("llms.txt", "sitemap.xml", "pages.json")}
    try:  # a gathering made from a facts file is in pages.json, not in site.json
        extra = [p["path"].lstrip("/") for p in json.loads(lists["pages.json"])["pages"] if p["status"] == "current"]
        if not names: wanted = active = active + [p for p in extra if p not in active]
    except (ValueError, KeyError): pass
    try: gatherings = {urlparse(g["url"]).path for g in json.loads(lists["pages.json"])["gatherings"] if g["url"].startswith(SITE)}
    except (ValueError, KeyError): gatherings = set()

    rows, bad = [], []
    with cf.ThreadPoolExecutor(8) as pool, cf.ThreadPoolExecutor(3) as pages:
        seen = None if a.no_browser else pages.submit(browser, wanted, base, a.devices)
        done = list(pages.map(lambda p: check_page(p, base, lists, gatherings, pool), wanted))
        seen = seen and seen.result()
        for path, (res, notes) in zip(wanted, done):
            b = (seen or {}).get(path or "home")
            if b:
                res["Weight"] += [f"{b['bytes'] / MB:.1f} MB"] if b["bytes"] > 5 * MB else []
                res["Links"] += [f for f in b["failed"] if not (f.endswith(" did not load") and get(f[:-13])[0] == 200)]; res["Layout"] += b["layout"]
                res["No Canva"] += [f"browser loaded {u}" for u in b["outside"] if CANVA.search(u)]
                res["Outside"] += [f"browser loaded {u}" for u in b["outside"] if not CANVA.search(u)]
            rows.append(["/" + path] + ["FAIL" if res[c] else "-" if c == "Weight" and not b else "pass" for c in COLUMNS] + [f"{b['bytes'] / MB:.1f} MB" if b else "-"])
            bad += [f"/{path}  {c}: {d}" for c in COLUMNS for d in dict.fromkeys(res[c])]
            bad += [f"  note /{path}  {n}" for n in notes]
        site = []
        if not names:
            inv = list(csv.DictReader((ROOT / "Documents/website-migration/inventory.csv").open(encoding="utf-8-sig")))
            f = [x for x in pool.map(lambda r: check_forward(r, base), inv) if x]
            undecided = [r["path"] for r in inv if r["status"] == "decide"]
            ar = [x for l in pool.map(lambda p: check_archive(p, base), archive) for x in l]
            site = f + ar + [f"{u} is still marked decide in the inventory" for u in undecided]
    head = ["Page"] + COLUMNS + ["Loads"]
    w = [max(len(r[i]) for r in rows + [head]) for i in range(len(head))]
    for r in [head] + rows: print("  ".join(x.ljust(n) for x, n in zip(r, w)))
    print()
    for x in bad: print(x if x.startswith("  note") else "FAIL " + x)
    if not names: print(f"Old addresses: {len(inv)} checked, {len(f)} problem(s). Archive: {len(archive)} pages checked, {len(ar)} problem(s).")
    for x in site: print("FAIL " + x)
    if not seen: print("Not checked: weight and what only a browser sees" + ("" if a.no_browser else " (run npm ci first)") + ".")
    failed = site or any("FAIL" in r for r in rows)
    print("\nResult: " + ("problems to fix (above)." if failed else "everything passes."))
    sys.stdout.flush(); os._exit(1 if failed else 0)


if __name__ == "__main__":
    main()
