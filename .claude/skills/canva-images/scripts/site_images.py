"""Find every image the live Canva pages use, and optionally download the site's copies.

Each published Canva page carries a media manifest: {"type":"RASTER","id":"MA…","files":[{url,width,height}]}.
This reads it for every page in inventory.csv (or the paths given) and writes <work>/site_media.json:
  { canva media id: {type, pages[], url, w, h, base} }

  python3 -I site_images.py --work DIR                       # manifest only
  python3 -I site_images.py --work DIR --download            # + the site's copy of every raster image
  python3 -I site_images.py --work DIR --to-drive active     # + copy one status's images to Drive, per page
"""
import argparse, csv, json, os, re, shutil, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from common import INVENTORY, SITE, OUR_TEAM, images_dir

MANIFEST = re.compile(r'\{"type":"([A-Z_]+)","id":"(M[A-Za-z0-9_-]{10})","version":\d+,"files":(\[.*?\])\}')


def fetch(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest):
        return True
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        data = urllib.request.urlopen(req, timeout=90).read()
        open(dest, 'wb').write(data)
        return True
    except Exception as e:
        print('FAIL', url, e, file=sys.stderr)
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--work', required=True, help='scratch folder (outside the repository)')
    ap.add_argument('--paths', nargs='*', help='page paths; default: every non-broken page in inventory.csv')
    ap.add_argument('--download', action='store_true', help="download the site's copy of each raster image")
    ap.add_argument('--to-drive', metavar='STATUS', help='copy images used on pages with this inventory status to Drive, one folder per page')
    ap.add_argument('--assets', nargs='*', default=[], help='get-assets JSONL files, to mark ours / STOCK / no access')
    a = ap.parse_args()

    inv = {r['path']: r['status'] for r in csv.DictReader(open(INVENTORY))}
    paths = a.paths or [p for p, s in inv.items() if s != 'broken']
    pages_dir = os.path.join(a.work, 'pages'); os.makedirs(pages_dir, exist_ok=True)

    def page(p):
        fn = os.path.join(pages_dir, (p.strip('/') or 'home').replace('/', '_') + '.html')
        return p, fn, fetch(SITE + p, fn)

    media = {}
    with ThreadPoolExecutor(8) as ex:
        for p, fn, ok in ex.map(page, paths):
            if not ok:
                continue
            html = open(fn, encoding='utf-8', errors='replace').read()
            for m in MANIFEST.finditer(html):
                typ, mid = m.group(1), m.group(2)
                try: files = json.loads(m.group(3))
                except Exception: files = []
                best = max(files, key=lambda f: (f.get('width') or 0) * (f.get('height') or 0), default={})
                d = media.setdefault(mid, {'type': typ, 'pages': set(), 'url': '', 'w': 0, 'h': 0})
                d['pages'].add(p)
                if best.get('url') and (best.get('width') or 0) * (best.get('height') or 0) >= d['w'] * d['h']:
                    d.update(url=urllib.parse.urljoin(SITE + p.rstrip('/') + '/', best['url']),
                             w=best.get('width') or 0, h=best.get('height') or 0)
    out = {k: {**v, 'pages': sorted(v['pages'])} for k, v in media.items()}
    json.dump(out, open(os.path.join(a.work, 'site_media.json'), 'w'), indent=1)
    rasters = [k for k, v in out.items() if v['type'] == 'RASTER']
    open(os.path.join(a.work, 'site_raster_ids.txt'), 'w').write('\n'.join(sorted(rasters)) + '\n')
    print(f'{len(paths)} pages, {len(out)} media ({len(rasters)} raster) -> {a.work}/site_media.json')

    if not (a.download or a.to_drive):
        return
    img_dir = os.path.join(a.work, 'siteimg'); os.makedirs(img_dir, exist_ok=True)

    def get(k):
        u = out[k]['url']; ext = u.split('?')[0].rsplit('.', 1)[-1][:5]
        dest = os.path.join(img_dir, f'{k}.{ext}')
        return k, dest if fetch(u, dest) else None
    with ThreadPoolExecutor(12) as ex:
        local = dict(ex.map(get, [k for k in rasters if out[k]['url']]))
    print(f'{sum(1 for v in local.values() if v)} of {len(rasters)} images downloaded -> {img_dir}')

    if a.to_drive:
        assets = {}
        for f in a.assets:
            for line in open(f):
                if line.strip():
                    x = json.loads(line); assets[x['id']] = x
        dest_root = images_dir(f'{a.to_drive} pages')
        rows = []
        for p in [p for p, s in inv.items() if s == a.to_drive]:
            folder = os.path.join(dest_root, p.strip('/') or 'home'); os.makedirs(folder, exist_ok=True)
            for k in rasters:
                if p not in out[k]['pages'] or not local.get(k):
                    continue
                x = assets.get(k, {})
                kind = 'ours' if x.get('owner_team_id') == OUR_TEAM else 'canva-library' if x.get('owner_team_id') else 'no-access' if x else 'unknown'
                name = re.sub(r'[^A-Za-z0-9]+', '-', (x.get('name') or '').rsplit('.', 1)[0])[:40].strip('-')
                if re.fullmatch(r'[0-9a-f]{20,}', name): name = ''
                ext = local[k].rsplit('.', 1)[1]
                fn = ('STOCK-' if kind == 'canva-library' else '') + k + (f'-{name}' if name else '') + '.' + ext
                shutil.copy(local[k], os.path.join(folder, fn))
                ow = x.get('width')
                rows.append({'page': p, 'file': f"{p.strip('/') or 'home'}/{fn}", 'canva id': k, 'source': kind,
                             'web copy size': f"{out[k]['w']}x{out[k]['h']}",
                             'canva original size': f"{ow}x{x.get('height')}" if ow else '',
                             'original larger': 'yes' if ow and ow > out[k]['w'] * 1.3 else '',
                             'canva name': x.get('name') or ''})
        if rows:
            with open(os.path.join(dest_root, 'index.csv'), 'w', newline='') as f:
                w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
        print(f'{len(rows)} files -> {dest_root}')


if __name__ == '__main__':
    main()
