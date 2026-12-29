#!/usr/bin/env python3
"""Turn a hand-built root page (index.html, dna/index.html, host-invite/index.html) into its Astro page.

While the old files at the root are still what GitHub Pages publishes, people keep editing them
(the home page, /dna/, /host-invite/). This script regenerates the Astro page from the root file so the
two cannot drift: the markup is copied as it is; the shared header, footer, site map and DNA section
become components; scripts become `is:inline`; the page's own stylesheet is imported.

    python3 scripts/root-to-astro.py index.html home
    python3 scripts/root-to-astro.py dna/index.html dna
    python3 scripts/root-to-astro.py host-invite/index.html host-invite
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
file, key = sys.argv[1], sys.argv[2]
# These pages are edited in src/pages/ now; converting the old root file again would undo that work.
if key in ("home", "dna", "host-invite", "sitemap"):
    sys.exit(f"{key}: edit its page in src/pages/ directly. The old {file} is no longer used.")
src = (ROOT / file).read_text(encoding="utf-8")
here = "" if file == "index.html" else file.replace("index.html", "")
depth = here.count("/")
up = "../" * (depth + 1)            # from src/pages/<here> to src/
pagedir = ROOT / "src" / "pages" / here

body = src[src.index("<body>") + 6 : src.rindex("</body>")]

# Shared blocks become components.
def comp(m):
    kind, opts = m.group(1), m.group(2).strip()
    over = " over" if "over-hero" in opts else ""
    name = {"site-header": "Header", "site-footer": "Footer", "site-map": "SiteMap", "site-dna": "Dna"}[kind]
    return f'<{name} here="{here}"{over} />'
body = re.sub(r"<!-- (site-header|site-footer|site-map|site-dna)((?: [a-z-]+)*) -->.*?<!-- /\1 -->", comp, body, flags=re.S)

# Scripts and styles in the body stay as written.
body = re.sub(r"<script(?![^>]*is:inline)", "<script is:inline", body)
body = re.sub(r"<style(?![^>]*is:inline)", "<style is:inline", body)
# An HTML comment holding `{` or `}` is fine; stray braces in text would be expressions.
if re.search(r"(?<![\"'=])[{}](?![^<]*>)", re.sub(r"<(script|style)\b.*?</\1>|<[^>]*>|<!--.*?-->", "", body, flags=re.S)):
    sys.exit(f"{file}: stray braces in text; escape them before converting")

used = [n for n in ("Header", "Footer", "SiteMap", "Dna") if f"<{n} " in body]
css = re.findall(r'<link rel="stylesheet" href="(page\.css)">', src)
imports = [f"import Page from '{up}layouts/Page.astro';"]
imports += [f"import {n} from '{up}components/{n}.astro';" for n in used]
imports += [f"import '{'../' * (depth + 2)}{here}page.css';" for _ in css]
text = f"""---
/*
  Generated from {file} by scripts/root-to-astro.py; edit {file} and run the script again.
  The header, menu, footer, site map and DNA section are shared components.
*/
{chr(10).join(imports)}
---
<Page page="{key}">{body.rstrip()}
</Page>
"""
(pagedir).mkdir(parents=True, exist_ok=True)
(pagedir / "index.astro").write_text(text, encoding="utf-8")
print("wrote", (pagedir / "index.astro").relative_to(ROOT))
