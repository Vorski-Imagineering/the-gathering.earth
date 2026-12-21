#!/usr/bin/env python3
"""Map every address of the Canva site to this repository's new site, and list the gaps.

    python3 scripts/url-map.py            # write docs/plans/url-map.md and url-map.json
    python3 scripts/url-map.py --check    # fail if they are out of date, or if a sitemap address is lost

Inputs: docs/plans/canva-sitemap-2026-12-20.txt (the 33 addresses of the live Canva sitemap, read
on 2026-12-20), Documents/website-migration/inventory.csv (the 63 known Canva paths and what to
do with each), _layout/site.json (the archive), src/pages/ (pages Astro builds) and the
`redirects` in astro.config.mjs. Standard library only.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
site = json.loads((ROOT / "_layout/site.json").read_text(encoding="utf-8"))
archive = {p["path"].strip("/") for g in site["groups"] if g["title"] == "Archive" for p in g["pages"]}
canva = [u.replace("https://the-gathering.earth", "").strip("/") for u in
         (ROOT / "docs/plans/canva-sitemap-2026-12-20.txt").read_text().split()]
inv = {r["path"].strip("/"): r for r in csv.DictReader((ROOT / "Documents/website-migration/inventory.csv").open(encoding="utf-8"))}

built = {""}
for f in (ROOT / "src/pages").rglob("*.astro"):
    rel = f.relative_to(ROOT / "src/pages").with_suffix("")
    if rel.name == "404":
        continue
    built.add("" if str(rel) == "index" else rel.parent.as_posix() if rel.name == "index" else rel.as_posix())
cfg = (ROOT / "astro.config.mjs").read_text(encoding="utf-8")
redirects = {a.strip("/"): b.strip("/") for a, b in re.findall(r"'(/[^']*)':\s*'(/[^']*)'", cfg)}


EMAIL = "the live page prints a role email address of the organisation; the guard refuses it in this public repository until Victor allows it"
HELD = {
    "czechia": EMAIL,
    "mexico": EMAIL,
    "mexico-esp": EMAIL,
    "que-es-the-gathering-mx": EMAIL,
    "portugal-camp-landing": EMAIL,
    "invitacion-camp-leaders": EMAIL + "; also an invitation to camp leaders that may not be meant to be public",
    "tgp26-crowdfunding": EMAIL + "; also embeds a Canva page and is a past crowdfunding",
    "brand": "carries Canva edit links and MEGA and Google Drive folder links with sharing keys (public-review: stay out); the plan says /brand stays off until the team decides it is public",
    "partnership-camp-invitation-template": "a template (the inventory: probably should not be public)",
}


def where(p):
    if p in built:
        return "built", "/" + p + ("/" if p else "")
    if p in archive:
        return "archive", "/" + p + "/"
    if p in redirects:
        return "forwarded", "/" + redirects[p] + "/"
    if p in HELD:
        return "held", ""
    return "GAP", ""


rows = []
for p in canva:
    kind, new = where(p)
    r = inv.get(p, {})
    rows.append({"old": "/" + p, "inSitemap": True, "kind": kind, "new": new, "inventory": r.get("status", ""), "treatment": r.get("proposed treatment", ""), "why": HELD.get(p, "")})
for p, r in inv.items():
    if p in canva:
        continue
    kind, new = where(p)
    rows.append({"old": "/" + p, "inSitemap": False, "kind": kind, "new": new, "inventory": r["status"], "treatment": r["proposed treatment"], "why": HELD.get(p, "")})

sm = [r for r in rows if r["inSitemap"]]
count = lambda rs, k: sum(1 for r in rs if r["kind"] == k)
lines = [
    "# URL map: the Canva addresses and where each one goes",
    "",
    "Written by `python3 scripts/url-map.py` (do not edit by hand). Canva sitemap read on 2026-12-20: "
    f"{len(sm)} addresses. Inventory: {len(rows)} known Canva paths in all ([inventory](../../Documents/website-migration/inventory.csv)).",
    "",
    f"Of the {len(sm)} sitemap addresses: **{count(sm, 'built')} built** (Astro), **{count(sm, 'archive')} archive** (frozen copy at the same address), "
    f"**{count(sm, 'forwarded')} forwarded**, **{count(sm, 'held')} held back** (built, not committed; reason in the last column), **{count(sm, 'GAP')} gaps** (no page, nothing built).",
    "",
    "Kinds: **built** = an Astro page at the same path; **archive** = the frozen Canva copy, same path; "
    "**forwarded** = a redirect page to the archive page; **held** = the page is rebuilt (docs/held/, git-ignored) but not in the build, for the reason given; **GAP** = nothing here yet, so after the domain moves this address would return 404 "
    "until the page is rebuilt (or a forward is added). Canva's addresses have no trailing slash; GitHub Pages redirects `/dna` to `/dna/`.",
    "",
    "## The 33 addresses of the live Canva sitemap",
    "",
    "| Canva address | Kind | New address | Canva status | Proposed treatment | Why held |",
    "|---|---|---|---|---|---|",
]
fmt = lambda r: f"| `{r['old']}` | {r['kind']} | {('`' + r['new'] + '`') if r['new'] else ''} | {r['inventory']} | {r['treatment']} | {r['why']} |"
lines += [fmt(r) for r in sm]
lines += ["", "## The other Canva pages (live, but not in the sitemap)", "",
          "| Canva address | Kind | New address | Canva status | Proposed treatment | Why held |", "|---|---|---|---|---|---|"]
lines += [fmt(r) for r in rows if not r["inSitemap"]]
gaps = [r for r in rows if r["kind"] == "GAP"]
lines += ["", "## Gaps by what the inventory says to do", ""]
for t in sorted({(r["inventory"], r["treatment"]) for r in gaps}):
    names = ", ".join(f"`{r['old']}`" for r in gaps if (r["inventory"], r["treatment"]) == t)
    lines.append(f"- **{t[0]} / {t[1]}**: {names}")
lines.append("")
md = "\n".join(lines)
js = json.dumps({"canvaSitemap": "docs/plans/canva-sitemap-2026-12-20.txt", "rows": rows}, indent=1) + "\n"
out_md, out_js = ROOT / "docs/plans/url-map.md", ROOT / "docs/plans/url-map.json"
if "--check" in sys.argv:
    if not (out_md.exists() and out_md.read_text() == md and out_js.read_text() == js):
        sys.exit("docs/plans/url-map.* are out of date: run python3 scripts/url-map.py")
    print("url map is current")
else:
    out_md.write_text(md, encoding="utf-8")
    out_js.write_text(js, encoding="utf-8")
    print(f"{len(sm)} sitemap addresses: " + ", ".join(f"{count(sm, k)} {k}" for k in ('built', 'archive', 'forwarded', 'held', 'GAP')) + f"; {len(rows)} paths in all")
