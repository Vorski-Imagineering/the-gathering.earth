# Open every archived page in a headless browser and report what failed to load.
# Usage: <python with playwright> check-archive.py <site-folder> [--browser chromium|webkit]
#        [--shots <folder>] [--pages slug,slug] [--mobile]
#
# Serves <site-folder> on a local port, opens each page, scrolls to the bottom so lazy images
# load, and reports per page: requests that failed or returned 400+, requests that tried to leave
# localhost (blocked), and <img> elements that loaded but could not be drawn. With --shots, saves
# one screenshot per screen of each page there (to compare before and after a change by eye).
# Audio and video requests the browser abandons (it streams them in ranges) are not counted.
# Canva's error reports to "_api/errors" are expected to fail on our host and are not counted.
import argparse, functools, http.server, os, socketserver, sys, threading
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

PAGES = ['2024-participants-guide', '2024-partnership-invitation', '2024-portugal',
         '2024-portugal-camp-build', '2024-portugal-choose-camp',
         '2024-portugal-es-gathering-of-tribes-2024-11-15-september-2024-portugal',
         '2024-portugal-pt-gathering-of-tribes-2024-11-15-september-2024-portugal', '2024-top',
         'archived-top-page', 'live-the-gathering-website-rebrand-2025', 'coherence-mvp',
         'project-guide-coherence-2025-mvp', 'website-coherence-2025-mvp-website',
         'connect-for-action', 'guatemala', 'guatemala-esp', 'czechia-2025-choose-camp',
         'czechia2025-coherence-studio', 'fifth-fire-pilgrimage-2025',
         'grandmother-circle-san-marcos']

ap = argparse.ArgumentParser()
ap.add_argument('site')
ap.add_argument('--browser', default='chromium')
ap.add_argument('--shots')
ap.add_argument('--pages')
ap.add_argument('--mobile', action='store_true')
a = ap.parse_args()
pages = a.pages.split(',') if a.pages else PAGES
MEDIA = ('.mp3', '.mp4', '.webm', '.mov', '.m4a')

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass
srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0),
                                      functools.partial(Quiet, directory=os.path.abspath(a.site)))
srv.daemon_threads = True
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
if a.shots:
    os.makedirs(a.shots, exist_ok=True)

bad_total = 0
with sync_playwright() as p:
    browser = getattr(p, a.browser).launch()
    opts = dict(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=a.browser != 'firefox',
                has_touch=True) if a.mobile else dict(viewport={'width': 1366, 'height': 900})
    for slug in pages:
        ctx = browser.new_context(**opts)
        page = ctx.new_page()
        failed, outside, requests, pics = [], set(), [0], [0]

        def route(r):
            host = urlparse(r.request.url).hostname
            if r.request.url.startswith(('data:', 'blob:')) or host in ('127.0.0.1', 'localhost'):
                return r.continue_()
            outside.add(host)
            r.abort()
        ctx.route('**/*', route)
        page.on('request', lambda r: requests.__setitem__(0, requests[0] + 1))
        page.on('requestfailed', lambda r: failed.append(('failed', r.url, r.failure))
                if '_api/errors' not in r.url and urlparse(r.url).hostname in ('127.0.0.1', 'localhost')
                and not (r.url.endswith(MEDIA) and 'ABORTED' in (r.failure or '')) else None)
        page.on('response', lambda r: pics.__setitem__(0, pics[0] + 1)
                if r.url.split('?')[0].endswith(('.png', '.jpg', '.jpeg', '.webp', '.gif', '.svg')) else None)
        page.on('response', lambda r: failed.append((r.status, r.url))
                if r.status >= 400 and '_api/errors' not in r.url else None)
        page.goto(f'http://127.0.0.1:{port}/{slug}/', wait_until='networkidle', timeout=120000)
        # Canva scrolls an inner element, not the window: find the tallest scrollable one.
        page.evaluate('''window.__sc = [...document.querySelectorAll('*')].filter(e =>
            /(auto|scroll)/.test(getComputedStyle(e).overflowY) && e.scrollHeight > e.clientHeight + 10)
            .sort((x, y) => y.scrollHeight - x.scrollHeight)[0] || document.scrollingElement''')
        h, vh = page.evaluate('[window.__sc.scrollHeight, window.__sc.clientHeight]')
        for i, y in enumerate(range(0, h, vh)):
            page.evaluate(f'window.__sc.scrollTo(0, {y})')
            page.wait_for_timeout(250)
            if a.shots and i < 40:
                try:
                    page.wait_for_load_state('networkidle', timeout=5000)
                except Exception:
                    pass
                page.screenshot(path=os.path.join(a.shots, f'{slug}-{i:02d}.png'))
        page.evaluate('window.__sc.scrollTo(0, 0)')
        try:
            page.wait_for_load_state('networkidle', timeout=30000)
        except Exception:
            pass
        page.wait_for_timeout(1500)
        broken = page.evaluate('''[...document.images].filter(i => i.complete && i.naturalWidth === 0
                                   && i.getAttribute('src')).map(i => i.src.slice(0, 120))''')
        imgs = page.evaluate('document.images.length')
        bad = len(failed) + len(outside) + len(broken)
        bad_total += bad
        print(f'{"OK " if not bad else "BAD"} {slug}: {requests[0]} requests, {pics[0]} pictures, {imgs} <img>, '
              f'{len(failed)} failed, {len(outside)} outside hosts, {len(broken)} undrawn images', flush=True)
        for f in failed[:8]:
            print('    ', *f)
        for o in sorted(outside):
            print('     outside:', o)
        for b in broken[:8]:
            print('     undrawn:', b)
        ctx.close()
    browser.close()
srv.shutdown()
sys.exit(1 if bad_total else 0)
