#!/usr/bin/env python3
"""Write the shared header, footer and site map into every page of the site.

The menu, the footer links and the site map all come from one file, _layout/site.json.
Each page marks where they go with comments, and this script fills in what is between them:

    <!-- site-header --> ... <!-- /site-header -->            the header with the menu
    <!-- site-header over-hero --> ... <!-- /site-header -->  the homepage lockup and host link
    <!-- site-footer --> ... <!-- /site-footer -->            the footer
    <!-- site-map --> ... <!-- /site-map -->                  the full list of pages (/sitemap/)
    <!-- site-dna --> ... <!-- /site-dna -->                  the shared DNA section

The result is plain HTML in each page, so people, search engines and agents read the menu
without running any code. Links are relative to the page, so the site works both on the
github.io preview (under /the-gathering.earth/) and on the domain.

Run from anywhere:  python3 scripts/build-layout.py          (writes the pages)
                    python3 scripts/build-layout.py --check  (fails if a page is out of date)
Standard library only.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = json.loads((ROOT / "_layout" / "site.json").read_text(encoding="utf-8"))

# Folders that are never pages with the shared layout.
SKIP_DIRS = {".git", ".imagineering", ".claude", "_shared", "_layout", "brand", "style",
             "Documents", "Research", "Transcripts", "scripts", "images", "node_modules"}
ARCHIVE = {p["path"].strip("/") for g in SITE["groups"] if g["title"] == "Archive" for p in g["pages"]}

MARK = re.compile(r"(<!-- (site-header|site-footer|site-map|site-dna)((?: [a-z-]+)*) -->)(.*?)(<!-- /\2 -->)", re.S)

e = html.escape


def page_path(file):
    """The page's own path from the site root, as site.json writes it ("" for the home page)."""
    rel = file.relative_to(ROOT).parent.as_posix()
    return "" if rel == "." else rel + "/"


def link(root, here, path, label, cls=""):
    current = ' aria-current="page"' if path == here else ""
    klass = f' class="{cls}"' if cls else ""
    return f'<a{klass} href="{e(root + path) or "./"}"{current}>{e(label)}</a>'


def header(root, here, options):
    cta = SITE["cta"]
    cta_link = (
        '<a class="tg-btn tg-btn--tickets site-cta" href="https://invite.the-gathering.earth/">Invitation to host</a>'
        if here == "host-invite/" else link(root, here, cta["path"], cta["label"], "tg-btn tg-btn--tickets site-cta")
    )
    logo = f'<a class="site-logo" href="{e(root) or "./"}" aria-label="The Gathering, connect for action, home"><img src="{e(root)}brand/logos/the-gathering-connect-for-action--on-light.svg" alt="" width="263" height="85"></a>'
    if "over-hero" in options:
        return f"""
<header class="site-head site-head--over">
  <div class="site-head-in">
    {logo}
    {cta_link}
  </div>
</header>
"""
    items = "\n".join(f"        <li>{link(root, here, m['path'], m['label'])}</li>" for m in SITE["menu"])
    return f"""
<header class="site-head">
  <div class="site-head-in">
    {logo}
    <a class="site-menu-btn" href="{e(root)}sitemap/" aria-controls="site-nav" aria-expanded="false">Menu</a>
    <nav class="site-nav" id="site-nav" aria-label="Main">
      <ul>
{items}
        <li class="site-cta-item">{link(root, here, cta['path'], cta['label'], 'tg-btn tg-btn--tickets site-cta')}</li>
      </ul>
    </nav>
  </div>
</header>
<script>(function(){{var b=document.querySelector('.site-menu-btn');if(!b)return;var h=b.closest('.site-head');b.addEventListener('click',function(ev){{ev.preventDefault();var o=h.classList.toggle('is-open');b.setAttribute('aria-expanded',o?'true':'false');b.textContent=o?'Close':'Menu';}});}})();</script>
"""


def footer(root, here, options):
    cols = []
    for g in SITE["groups"]:
        if g["title"] == "Archive":
            continue
        lis = "\n".join(f"          <li>{link(root, here, p['path'], p['label'])}</li>" for p in g["pages"])
        cols.append(f"""      <div>
        <h2>{e(g['title'])}</h2>
        <ul>
{lis}
        </ul>
      </div>""")
    cols.append(f"""      <div>
        <h2>More</h2>
        <ul>
          <li>{link(root, here, 'sitemap/', 'Site map')}</li>
          <li><a href="{e(root)}sitemap/#archive">Past Gatherings</a></li>
        </ul>
      </div>""")
    social = "\n".join(
        f'        <a href="{e(s["url"])}" aria-label="{e(s["label"])}" target="_blank" rel="noopener">'
        f'<span class="tg-icon{" site-social-wide" if s.get("wide") else ""}" style="-webkit-mask-image:url({e(root)}style/assets/icons/social/{s["icon"]}.svg);'
        f'mask-image:url({e(root)}style/assets/icons/social/{s["icon"]}.svg)"></span></a>'
        for s in SITE["social"])
    return f"""
<footer class="site-foot">
  <div class="site-foot-in">
    <nav class="site-foot-links" aria-label="All pages">
{chr(10).join(cols)}
    </nav>
    <div class="site-foot-base">
      <a class="site-foot-logo" href="{e(root) or './'}" aria-label="The Gathering, home"><img src="{e(root)}brand/logos/the-gathering--on-dark.svg" alt="" width="600" height="160"></a>
      <div class="site-foot-r">
        <p>Connect For Action</p>
        <nav class="site-social" aria-label="The Gathering elsewhere">
{social}
        </nav>
      </div>
    </div>
  </div>
</footer>
"""


def sitemap(root, here, options):
    out = []
    for g in SITE["groups"]:
        gid = re.sub(r"[^a-z0-9]+", "-", g["title"].lower()).strip("-")
        about = f'\n    <p class="sm-about">{e(g["about"])}</p>' if g.get("about") else ""
        lis = []
        for p in g["pages"]:
            desc = f' <span>{e(p["about"])}</span>' if p.get("about") else ""
            lis.append(f"      <li>{link(root, here, p['path'], p['label'])}{desc}</li>")
        out.append(f"""  <section class="sm-group" id="{gid}" aria-labelledby="{gid}-h">
    <h2 id="{gid}-h">{e(g['title'])}</h2>{about}
    <ul class="sm-list">
{chr(10).join(lis)}
    </ul>
  </section>""")
    return "\n" + "\n".join(out) + "\n"


def dna(root, here, _options):
    template = (ROOT / "_layout" / "dna.html").read_text(encoding="utf-8")
    page_number = {"": 8, "dna/": 5, "host-invite/": 10}.get(here)
    page_attributes = f' data-canva-page="{page_number}"' if page_number else ""
    return "\n" + template.replace("{{root}}", root).replace("{{page_attributes}}", page_attributes)


BUILD = {"site-header": header, "site-footer": footer, "site-map": sitemap, "site-dna": dna}


def pages():
    for f in ROOT.rglob("*.html"):
        parts = f.relative_to(ROOT).parts
        if any(p in SKIP_DIRS or p.startswith(".") for p in parts[:-1]):
            continue
        if parts[0] in ARCHIVE:
            continue
        yield f


def main():
    check = "--check" in sys.argv
    stale, written = [], []
    for f in sorted(pages()):
        text = f.read_text(encoding="utf-8")
        if "<!-- site-" not in text:
            continue
        here = page_path(f)
        root = "../" * here.count("/")

        def fill(m):
            options = m.group(3).split()
            return m.group(1) + BUILD[m.group(2)](root, here, options) + m.group(5)

        new = MARK.sub(fill, text)
        if new != text:
            (stale if check else written).append(f.relative_to(ROOT).as_posix())
            if not check:
                f.write_text(new, encoding="utf-8")
    if check:
        if stale:
            print("Out of date (run python3 scripts/build-layout.py):", *stale, sep="\n  ")
            sys.exit(1)
        print("Every page's header, footer and site map is up to date.")
    else:
        print("Updated:", *written, sep="\n  ") if written else print("Nothing to update.")


if __name__ == "__main__":
    main()
