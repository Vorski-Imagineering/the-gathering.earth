"""Build the image catalogue: images.csv and a contact sheet to choose from, in the Drive.

Inputs, all in --work (see the skill for how each is made):
  site/site_media.json  (site_images.py --work <work>/site)
  meta/uploads.jsonl    {id,name,created_at,updated_at,folder_id,folder_name} per upload
  meta/assets_*.jsonl   get-assets details {id,name,owner_team_id,width,height,smart_tags,error}
  prev/<id>.jpg, thumbs/<id>.*  previews (website copies, connector thumbnails)
Output: Drive  Website/Canva images/catalogue/  images.csv, contact-sheet.html, previews/

  python3 -I build_catalogue.py --work DIR
"""
import csv, json, sys, os, glob, html, datetime, collections, argparse, shutil
sys.path.insert(0, os.path.dirname(__file__))
from common import INVENTORY, OUR_TEAM, images_dir

ap = argparse.ArgumentParser(); ap.add_argument('--work', required=True); _a = ap.parse_args()
S = _a.work
INV = INVENTORY
OUT_DIR = images_dir('catalogue')
OUT_CSV = os.path.join(OUT_DIR, 'images.csv')
def jl(path):
    out = []
    for f in glob.glob(path):
        for line in open(f):
            line = line.strip()
            if line:
                try: out.append(json.loads(line))
                except Exception: pass
    return out

status = {r['path']: r['status'] for r in csv.DictReader(open(INV))}
site = json.load(open(f'{S}/site/site_media.json'))
uploads = {u['id']: u for u in jl(f'{S}/meta/uploads.jsonl')}
assets = {}
for a in jl(f'{S}/meta/assets_*.jsonl'):
    if a.get('id') and (a['id'] not in assets or not a.get('error')):
        assets[a['id']] = a

def day(ts):
    try: return datetime.datetime.fromtimestamp(int(ts), datetime.timezone.utc).strftime('%Y-%m-%d')
    except Exception: return ''

def source(i, a):
    if i in uploads: return 'our upload'
    if 'permission' in (a.get('error') or ''): return 'no access (another account)'
    if a.get('error'): return 'not found in Canva'
    if a.get('owner_team_id') == OUR_TEAM: return 'our team (not in our folders)'
    if a.get('owner_team_id'): return 'Canva library'
    return 'unknown'

GROUP_ORDER = ['active', 'decide', 'historical', 'unused']
rows = []
ids = set(k for k, v in site.items() if v['type'] == 'RASTER') | set(uploads)
for i in ids:
    s, a, u = site.get(i, {}), assets.get(i, {}), uploads.get(i, {})
    pages = s.get('pages', [])
    sts = sorted({status.get(p, '?') for p in pages}, key=lambda x: GROUP_ORDER.index(x) if x in GROUP_ORDER else 9)
    group = sts[0] if sts else 'unused'
    rows.append({
        'canva id': i,
        'name': a.get('name') or u.get('name', ''),
        'source': source(i, a),
        'canva folder': u.get('folder_name', ''),
        'uploaded': day(u.get('created_at') or a.get('created_at')),
        'original size': f"{a['width']}x{a['height']}" if a.get('width') else '',
        'website copy size': f"{s['w']}x{s['h']}" if s.get('w') else '',
        'best use': group,
        'pages': len(pages),
        'used on': ' '.join(pages),
        'canva tags': ', '.join((a.get('smart_tags') or [])[:6]),
        'keep': '',
        'notes': a.get('error') or '',
    })

def px(r):
    try: w, h = r['original size'].split('x'); return int(w) * int(h)
    except Exception: return 0
rows.sort(key=lambda r: (GROUP_ORDER.index(r['best use']) if r['best use'] in GROUP_ORDER else 9,
                         r['source'] != 'our upload', -r['pages'], -px(r)))
with open(OUT_CSV, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)

# contact sheet
os.makedirs(f'{OUT_DIR}/previews', exist_ok=True)
def make_prev(i):
    # a 320 px preview of the website copy (macOS sips; elsewhere the copy itself)
    src = glob.glob(f'{S}/site/siteimg/{i}.*')
    if not src: return
    os.makedirs(f'{S}/prev', exist_ok=True)
    dst = f'{S}/prev/{i}.jpg'
    if shutil.which('sips'):
        os.system(f'sips -s format jpeg -s formatOptions 70 -Z 320 "{src[0]}" --out "{dst}" >/dev/null 2>&1')
    if not os.path.exists(dst): shutil.copy(src[0], dst)

def prev(i):
    if not os.path.exists(f'{S}/prev/{i}.jpg') and not glob.glob(f'{S}/thumbs/{i}.*'): make_prev(i)
    for src in (f'{S}/prev/{i}.jpg', *glob.glob(f'{S}/thumbs/{i}.*')):
        if os.path.exists(src):
            ext = src.rsplit('.', 1)[-1]
            dst = f'{OUT_DIR}/previews/{i}.{ext}'
            if not os.path.exists(dst):
                shutil.copy(src, dst)
            return f'previews/{i}.{ext}'
    return ''

TITLES = {'active': 'Used on active pages', 'decide': 'Used on pages still to decide',
          'historical': 'Only on historical pages', 'unused': 'Uploads not used on any live page'}
counts = collections.Counter((r['best use'], r['source']) for r in rows)
sections = []
for g in GROUP_ORDER:
    rs = [r for r in rows if r['best use'] == g]
    if not rs: continue
    tiles = []
    for r in rs:
        p = prev(r['canva id'])
        stock = r['source'] == 'Canva library'
        tiles.append(f'''<label class="tile{' stock' if stock else ''}" data-id="{r['canva id']}">
<input type="checkbox" value="{r['canva id']}">
{'<img loading="lazy" src="' + p + '" alt="">' if p else '<div class="noimg">no preview</div>'}
<div class="meta"><b>{html.escape(r['canva id'])}</b> · {html.escape(r['source'])}<br>
original {r['original size'] or '?'} · web {r['website copy size'] or '–'}<br>
<span class="pages">{html.escape(r['used on'] or (r['canva folder'] or '') + ' ' + r['uploaded'])}</span></div></label>''')
    sub = ', '.join(f'{n} {s}' for (gg, s), n in sorted(counts.items()) if gg == g)
    sections.append(f'<section><h2>{TITLES[g]} <small>({len(rs)}: {sub})</small></h2><div class="grid">{"".join(tiles)}</div></section>')

page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Canva images: contact sheet</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Newsreader:wght@500&family=Red+Hat+Display:wght@500;700&family=Red+Hat+Text&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#F6F7EE;color:#192F2B;font:14px/1.4 'Red Hat Text',sans-serif}}
header{{position:sticky;top:0;z-index:2;background:#192F2B;color:#F6F7EE;padding:14px 24px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}}
h1{{font:500 24px Newsreader,serif;margin:0;flex:1}}
h2{{font:700 18px 'Red Hat Display',sans-serif;margin:28px 24px 10px;border-bottom:2px solid #989B4B;padding-bottom:4px}}
h2 small{{font-weight:500;opacity:.7}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px;padding:0 24px}}
.tile{{background:#fff;border:2px solid transparent;border-radius:6px;overflow:hidden;cursor:pointer;position:relative}}
.tile img,.noimg{{width:100%;height:170px;object-fit:cover;display:block;background:#eef0e2}}
.noimg{{display:grid;place-items:center;color:#6c6e35}}
.tile input{{position:absolute;top:8px;left:8px;width:20px;height:20px}}
.tile:has(input:checked){{border-color:#2c6784;box-shadow:0 0 0 2px #2c6784}}
.tile.stock{{opacity:.55}}
.meta{{padding:6px 8px;font-size:12px}} .pages{{color:#555;word-break:break-all}}
button,label.f{{font:500 13px 'Red Hat Display',sans-serif;background:#989B4B;color:#192F2B;border:0;border-radius:4px;padding:7px 12px;cursor:pointer}}
label.f{{background:transparent;color:#F6F7EE}}
body.hidestock .tile.stock{{display:none}}
p.intro{{margin:16px 24px;max-width:900px}}
</style></head><body>
<header><h1>Canva images: contact sheet</h1><span id="n">0 selected</span>
<label class="f"><input type="checkbox" id="hs"> hide Canva library images</label>
<button id="copy">Copy selected IDs</button></header>
<p class="intro">Every image our Canva uploads hold, and every photo the live the-gathering.earth pages use, with where each one is used. Faded tiles come from Canva's library: they can't be exported for use outside Canva. Tick the ones worth keeping, press <b>Copy selected IDs</b> and paste the list back to Claude; the originals are then downloaded from Canva. Built {datetime.date.today()}; the same data is in <code>images.csv</code> beside this page.</p>
{''.join(sections)}
<script>
const n=document.getElementById('n'),key='canva-pick';
const saved=new Set(JSON.parse(localStorage.getItem(key)||'[]'));
document.querySelectorAll('.tile input').forEach(c=>{{c.checked=saved.has(c.value);c.onchange=upd}});
function upd(){{const s=[...document.querySelectorAll('.tile input:checked')].map(c=>c.value);localStorage.setItem(key,JSON.stringify(s));n.textContent=s.length+' selected';return s}}
upd();
document.getElementById('copy').onclick=()=>{{navigator.clipboard.writeText(upd().join('\\n'));n.textContent+=' (copied)'}};
document.getElementById('hs').onchange=e=>document.body.classList.toggle('hidestock',e.target.checked);
</script></body></html>'''
open(f'{OUT_DIR}/contact-sheet.html', 'w').write(page)
print(len(rows), 'rows')
for k, v in sorted(counts.items()): print(k, v)
