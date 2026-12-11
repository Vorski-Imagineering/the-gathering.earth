# Shrink the archived Canva pages' photos: re-encode opaque PNGs as WebP under the same name.
# Usage: python3 -I shrink-archive.py <site-folder> [<folder> ...]   (default folders: the 20
#        archived pages and _shared/)    Needs macOS `sips` and `cwebp` (brew install webp).
#
# Canva saves photos as full-size PNG files. Canva's runtime asks for each picture by its file
# name, so the name stays (".png") and only the bytes change: browsers decide the format from the
# bytes, not the name. Checked in Chromium and WebKit (Safari) before this was kept.
# - only PNGs with no alpha channel (`sips -g hasAlpha`), so transparency is never touched;
# - only files over 300 KB, and only when the WebP comes out at least 10% smaller;
# - a file that already holds WebP bytes is skipped, so the script can be rerun.
# Pictures are not covered by Canva's integrity checksums (those pin only .js and .css files),
# so nothing else needs to change.
import concurrent.futures as cf, os, subprocess, sys, tempfile

DEFAULT = ['2024-participants-guide', '2024-partnership-invitation', '2024-portugal',
           '2024-portugal-camp-build', '2024-portugal-choose-camp',
           '2024-portugal-es-gathering-of-tribes-2024-11-15-september-2024-portugal',
           '2024-portugal-pt-gathering-of-tribes-2024-11-15-september-2024-portugal', '2024-top',
           'archived-top-page', 'live-the-gathering-website-rebrand-2025', 'coherence-mvp',
           'project-guide-coherence-2025-mvp', 'website-coherence-2025-mvp-website',
           'connect-for-action', 'guatemala', 'guatemala-esp', 'czechia-2025-choose-camp',
           'czechia2025-coherence-studio', 'fifth-fire-pilgrimage-2025',
           'grandmother-circle-san-marcos', '_shared']
MIN_BYTES = 300 * 1024

site = sys.argv[1]
folders = sys.argv[2:] or DEFAULT

def is_webp(p):
    with open(p, 'rb') as f:
        head = f.read(12)
    return head[:4] == b'RIFF' and head[8:12] == b'WEBP'

def has_alpha(p):
    out = subprocess.run(['sips', '-g', 'hasAlpha', p], capture_output=True, text=True).stdout
    return 'hasAlpha: yes' in out

def shrink(p):
    size = os.path.getsize(p)
    if size < MIN_BYTES or is_webp(p):
        return p, 'skip', size, size
    if has_alpha(p):
        return p, 'alpha', size, size
    fd, tmp = tempfile.mkstemp(suffix='.webp')
    os.close(fd)
    try:
        r = subprocess.run(['cwebp', '-quiet', '-q', '82', '-metadata', 'none', p, '-o', tmp],
                           capture_output=True, text=True)
        if r.returncode or not os.path.getsize(tmp):
            return p, 'error: ' + r.stderr.strip()[:200], size, size
        new = os.path.getsize(tmp)
        if new > size * 0.9:
            return p, 'not smaller', size, size
        os.replace(tmp, p)
        return p, 'webp', size, new
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)

files = [os.path.join(d, f) for folder in folders
         for d, _, fs in os.walk(os.path.join(site, folder)) for f in fs if f.lower().endswith('.png')]
counts, before, after = {}, 0, 0
with cf.ThreadPoolExecutor(os.cpu_count() or 4) as ex:
    for p, what, a, b in ex.map(shrink, files):
        key = what if not what.startswith('error') else 'error'
        counts[key] = counts.get(key, 0) + 1
        if what == 'webp':
            before += a; after += b
        elif key == 'error':
            print('ERROR', p, what)
print(f'{len(files)} PNG files: ' + ', '.join(f'{v} {k}' for k, v in sorted(counts.items())))
print(f're-encoded: {before/2**20:.0f} MB -> {after/2**20:.0f} MB')
