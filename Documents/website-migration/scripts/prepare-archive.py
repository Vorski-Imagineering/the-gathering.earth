# Copy mirrored Canva pages into the site, made to work at any address prefix.
# Usage: python3 -I prepare-archive.py <mirror-folder> <site-folder> <slug> [<slug> ...]
#
# Canva pages assume they sit at the domain root: <base href="/slug/"> and a connection check
# at "/_online". Both are made relative to the page, so the same files work at
# vorski-imagineering.github.io/the-gathering.earth/slug/ now and at the-gathering.earth/slug/ later.
import os, re, shutil, sys

src, dst, slugs = sys.argv[1], sys.argv[2], sys.argv[3:]
for slug in slugs:
    a, b = os.path.join(src, slug), os.path.join(dst, slug)
    if os.path.exists(b):
        shutil.rmtree(b)
    shutil.copytree(a, b)
    p = os.path.join(b, 'index.html')
    html = open(p, encoding='utf-8').read()
    html, n1 = re.subn(r'<base href="/' + re.escape(slug) + r'/">', '<base href="./">', html)
    html, n2 = re.subn(r'"/_online"', '"_online"', html)
    open(p, 'w', encoding='utf-8').write(html)
    open(os.path.join(b, '_online'), 'w').close()
    print(f'{slug}: base {n1}, _online {n2}')
