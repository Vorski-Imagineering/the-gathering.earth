# Add a small "archive" bar to the top of each archived Canva page, linking to today's site.
# Usage: python3 -I add-archive-banner.py <site-folder> [<slug> ...]
#
# Inline style and markup only, no script. The bar is fixed at the top, 36 px tall, in the brand's
# dark green with canvas-coloured Newsreader (from style/assets/fonts/); the page body is pushed
# down by the same 36 px so the bar never covers Canva's content (Canva's page scrolls inside a
# box sized to the body). The link and font paths are relative to the page ("../" is the site
# root), so they work under github.io and on the domain.
# Idempotent: the bar sits between marker comments and is replaced, not added again, on a rerun.
import os, re, sys

YEAR = {'archived-top-page': 2025, 'live-the-gathering-website-rebrand-2025': 2025,
        'coherence-mvp': 2025, 'project-guide-coherence-2025-mvp': 2025,
        'website-coherence-2025-mvp-website': 2025, 'connect-for-action': 2024,
        'guatemala': 2025, 'guatemala-esp': 2025, 'czechia-2025-choose-camp': 2025,
        'czechia2025-coherence-studio': 2025, 'fifth-fire-pilgrimage-2025': 2025,
        'grandmother-circle-san-marcos': 2025,
        'glamping-guide': 2024}
PAGES = ['2024-participants-guide', '2024-partnership-invitation', '2024-portugal',
         '2024-portugal-camp-build', '2024-portugal-choose-camp',
         '2024-portugal-es-gathering-of-tribes-2024-11-15-september-2024-portugal',
         '2024-portugal-pt-gathering-of-tribes-2024-11-15-september-2024-portugal',
         '2024-top'] + list(YEAR)

START, END = '<!-- archive-banner -->', '<!-- /archive-banner -->'
STYLE = '''<style>
@font-face{font-family:"TG Newsreader";src:url("../style/assets/fonts/Newsreader-Regular.ttf") format("truetype");font-weight:400;font-display:swap}
@font-face{font-family:"TG Newsreader";src:url("../style/assets/fonts/Newsreader-Medium.ttf") format("truetype");font-weight:500;font-display:swap}
html body{box-sizing:border-box!important;padding-top:36px!important}
.tg-archive{position:fixed;top:0;left:0;right:0;z-index:2147483647;box-sizing:border-box;height:36px;margin:0;padding:0 12px;display:flex;align-items:center;justify-content:center;gap:.6em;background:#192f2b;border-bottom:1px solid #b9bb72;color:#f6f7ee;font:400 15px/1 "TG Newsreader",Newsreader,Georgia,serif;letter-spacing:0;white-space:nowrap;overflow:hidden;-webkit-text-size-adjust:100%}
.tg-archive a{color:#f6f7ee;font-weight:500;text-decoration:underline;text-decoration-color:#b9bb72;text-underline-offset:3px}
.tg-archive a:hover,.tg-archive a:focus-visible{color:#b9bb72}
@media (max-width:420px){.tg-archive{font-size:13px;gap:.45em;padding:0 8px}}
</style>'''
BAR = ('<div class="tg-archive" role="note" lang="en">Archive: this page is from {year}. '
       '<a href="../">The Gathering today &rarr;</a></div>')

site = sys.argv[1]
for slug in sys.argv[2:] or PAGES:
    year = YEAR.get(slug) or int(slug[:4])
    p = os.path.join(site, slug, 'index.html')
    html = open(p, encoding='utf-8').read()
    html = re.sub(re.escape(START) + '.*?' + re.escape(END), '', html, flags=re.S)   # earlier copy
    html = html.replace('</head>', f'{START}{STYLE}{END}</head>', 1)
    html, n = re.subn(r'(<body[^>]*>)', lambda m: m.group(1) + START + BAR.format(year=year) + END, html, count=1)
    if html.count(START) != 2 or not n:
        sys.exit(f'{slug}: no <head>/<body> to put the bar in')
    open(p, 'w', encoding='utf-8').write(html)
    print(f'{slug}: archive bar, {year}')
