# Keep each repeated picture, font or video of the archived Canva pages once.
# Usage: python3 -I dedupe-archive.py <site-folder> <slug> [<slug> ...]
#
# Duplicates are found by content (SHA-256), not by name, as Rao's librarian does: two pages can
# hold different files under the same name, and the same file under different names.
# A file found in two or more pages moves to <site>/_shared/<sha256[:32]>.<ext>, and every
# reference to it in that page's HTML, scripts and stylesheets is rewritten to point there.
# Canva resolves these names against the page's "_assets/" folder, so the new name is
# "../../_shared/...", which works at any address prefix.
# Pages in Canva's older flat layout (no _assets/ folder) are left as they are.
import hashlib, os, re, shutil, sys, collections

site, slugs = sys.argv[1], sys.argv[2:]
KINDS = ('media', 'images', 'fonts', 'video', 'wasm')
shared = os.path.join(site, '_shared')
os.makedirs(shared, exist_ok=True)

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

pages = [s for s in slugs if os.path.isdir(os.path.join(site, s, '_assets'))]
found = {}                                  # (slug, 'media/x.png') -> sha
where = collections.defaultdict(set)        # sha -> slugs
for s in pages:
    for kind in KINDS:
        d = os.path.join(site, s, '_assets', kind)
        if not os.path.isdir(d):
            continue
        for f in os.listdir(d):
            h = sha(os.path.join(d, f))
            found[(s, f'{kind}/{f}')] = h
            where[h].add(s)

saved = 0
for s in pages:
    moves = {}
    for (slug, rel), h in found.items():
        if slug != s or len(where[h]) < 2:
            continue
        name = h[:32] + os.path.splitext(rel)[1]
        src = os.path.join(site, s, '_assets', rel)
        dst = os.path.join(shared, name)
        if os.path.exists(dst):
            saved += os.path.getsize(src)
            os.remove(src)
        else:
            shutil.move(src, dst)
        moves[rel] = '../../_shared/' + name
    if not moves:
        continue
    pat = re.compile(r'(?<![0-9A-Za-z])(' + '|'.join(re.escape(r) for r in moves) + r')(?![0-9A-Za-z])')
    for d, _, fs in os.walk(os.path.join(site, s)):
        for f in fs:
            if not f.endswith(('.html', '.js', '.css', '.json')):
                continue
            p = os.path.join(d, f)
            t = open(p, encoding='utf-8', errors='surrogateescape').read()
            if f == 'index.html':                       # absolute "/slug/_assets/" -> relative
                t = t.replace(f'"/{s}/_assets/', '"_assets/')
            t2 = pat.sub(lambda m: moves[m.group(1)], t)
            if t2 != t:
                open(p, 'w', encoding='utf-8', errors='surrogateescape').write(t2)
    print(f'{s}: {len(moves)} files now shared')

total = sum(os.path.getsize(os.path.join(shared, f)) for f in os.listdir(shared))
print(f'_shared: {len(os.listdir(shared))} files, {total/2**20:.0f} MB; removed {saved/2**20:.0f} MB of repeats')

# Canva pins every script and stylesheet with a Subresource Integrity checksum (in index.html and,
# for chunks loaded later, in the runtime script). Rewritten files get new checksums, and a file
# that holds checksums changes in turn, so repeat until nothing changes.
import base64
def digests(data):
    return {a: base64.b64encode(hashlib.new(a, data).digest()).decode() for a in ('sha256', 'sha384', 'sha512')}

mirror = os.environ.get('MIRROR')       # the untouched mirror, to know each file's original checksum
for s in pages:
    root = os.path.join(site, s)
    code = [os.path.relpath(os.path.join(d, f), root) for d, _, fs in os.walk(root) for f in fs
            if f.endswith(('.js', '.css'))]
    texts = [os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs
             if f.endswith(('.html', '.js', '.css', '.json'))]
    claimed = {}
    for rel in code:
        orig = os.path.join(mirror, s, rel)
        if os.path.exists(orig):
            claimed[rel] = digests(open(orig, 'rb').read())
    fixed, changed = 0, True
    while changed:
        changed = False
        for rel, old in claimed.items():
            new = digests(open(os.path.join(root, rel), 'rb').read())
            if new == old:
                continue
            for p in texts:
                t = open(p, encoding='utf-8', errors='surrogateescape').read()
                t2 = t
                for a in old:
                    t2 = t2.replace(old[a], new[a])
                if t2 != t:
                    open(p, 'w', encoding='utf-8', errors='surrogateescape').write(t2)
            claimed[rel] = new; changed = True; fixed += 1
    print(f'{s}: {fixed} checksums updated')
