"""Move what Canva just downloaded from ~/Downloads into the Drive, once each.

Chrome may deliver the same file twice (a retry after a blocked download), and Canva sends
designs as a zip of PDFs. This takes every file in ~/Downloads changed in the last N seconds,
unzips zips into the destination, drops byte-identical duplicates and strips " (1)" suffixes.

  python3 -I grab_downloads.py "squiggles"            # -> Drive: Website/Canva images/squiggles/
  python3 -I grab_downloads.py "frames/canva originals" --since 120
"""
import argparse, hashlib, os, shutil, sys, time, zipfile
sys.path.insert(0, os.path.dirname(__file__))
from common import images_dir


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dest', help='folder inside Drive: Website/Canva images/')
    ap.add_argument('--since', type=int, default=90, help='seconds back to look (default 90)')
    ap.add_argument('--downloads', default=os.path.expanduser('~/Downloads'))
    a = ap.parse_args()

    dest = images_dir(*a.dest.split('/'))
    now, seen, moved = time.time(), set(), 0
    existing = {hashlib.sha256(open(os.path.join(dest, f), 'rb').read()).hexdigest()
                for f in os.listdir(dest) if os.path.isfile(os.path.join(dest, f))}
    for f in sorted(os.listdir(a.downloads), key=len):
        p = os.path.join(a.downloads, f)
        if not os.path.isfile(p) or f.endswith('.crdownload') or now - os.path.getmtime(p) > a.since:
            continue
        if f.lower().endswith('.zip'):
            with zipfile.ZipFile(p) as z:
                for m in z.infolist():
                    name = os.path.basename(m.filename)
                    if not name or m.is_dir():
                        continue
                    data = z.read(m)
                    h = hashlib.sha256(data).hexdigest()
                    if h in seen or h in existing:
                        continue
                    seen.add(h); moved += 1
                    open(os.path.join(dest, name.replace('.pdf.pdf', '.pdf')), 'wb').write(data)
            os.remove(p)
            continue
        h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
        if h in seen or h in existing:
            os.remove(p); continue
        seen.add(h); moved += 1
        shutil.move(p, os.path.join(dest, f.replace(' (1)', '')))
    print(f'{moved} files -> {dest}')


if __name__ == '__main__':
    main()
