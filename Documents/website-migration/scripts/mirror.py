# Mirror a Canva page: its HTML plus every file it needs, at the same paths.
# Usage: python3 -I mirror.py <output-folder> <slug> [<slug> ...]
# Newer Canva pages keep their files in <slug>/_assets/; older ones keep them in <slug>/ directly.
import re, os, sys, time, urllib.request, urllib.error, concurrent.futures as cf
BASE = 'https://the-gathering.earth'

def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (archive)'})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError:
            raise                      # a real 404 will not get better
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))    # timeouts and dropped connections: try again

def names(text, prefix):
    t = text.replace('\\/', '/').replace('\\u002F', '/').replace('\\\\/', '/')
    out = set()
    if prefix:
        out |= set(m.rstrip('\\') for m in re.findall(r'_assets/[A-Za-z0-9_./\-]+(?:\?[A-Za-z0-9=&]+)?', t))
    # webpack runtime: chunk files named as bare strings, e.g. "51bf1078e2a9204c.js"
    out |= set(prefix + m for m in re.findall(r'["\']([0-9a-f]{16}(?:\.[a-z0-9]+)*\.(?:js|css))["\']', t))
    # the HTML's own <link>/<script> files in the older layout, e.g. href="static_font_4.ltr.css"
    out |= set(prefix + m for m in re.findall(r'(?:href|src)="([A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*\.(?:js|css))"', t))
    # media, fonts, images, video and wasm, named in data, scripts or stylesheets
    out |= set(prefix + m for m in re.findall(r'(?<![\w/])((?:images|wasm|fonts|media|video)/[0-9a-f]{32}\.[a-z0-9]+)', t))
    return out

def mirror(slug, out):
    root = os.path.join(out, slug)
    os.makedirs(root, exist_ok=True)
    html = get(f'{BASE}/{slug}/')
    open(os.path.join(root, 'index.html'), 'wb').write(html)
    text = html.decode('utf-8', 'ignore')
    prefix = '_assets/' if '_assets/' in text else ''
    todo = names(text, prefix); done = set(); fails = []; total = 0
    while todo:
        batch = todo - done; done |= batch; todo = set()
        def fetch(n):
            dest = os.path.join(root, n.split('?')[0])
            if os.path.exists(dest):
                return n, open(dest, 'rb').read(), None
            try:
                data = get(f'{BASE}/{slug}/{n}')
            except Exception as e:
                return n, None, str(e)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            open(dest, 'wb').write(data)
            return n, data, None
        with cf.ThreadPoolExecutor(8) as ex:
            for n, data, err in ex.map(fetch, sorted(batch)):
                if err:
                    fails.append((n, err)); continue
                total += len(data)
                if n.split('?')[0].endswith(('.js', '.css', '.json')):
                    todo |= names(data.decode('utf-8', 'ignore'), prefix)
    return len(done), total, fails, prefix

if __name__ == '__main__':
    out = sys.argv[1]
    for slug in sys.argv[2:]:
        n, total, fails, prefix = mirror(slug, out)
        real = [f for f in fails if not f[0].endswith('.rtl.css')]
        print(f'{slug}: {n} files, {total/1e6:.1f} MB, layout={"_assets" if prefix else "flat"}, '
              f'{len(real)} failed (+{len(fails)-len(real)} rtl stylesheets Canva does not serve)')
        for f in real[:10]:
            print('  FAIL', *f)
