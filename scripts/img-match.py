#!/usr/bin/env python3
"""Find, for each picture saved from a live Canva page (docs/live/img/<page>/), the same picture in
images/pages/ (our own web copies, from which Canva stock images were left out). Pictures are
compared by a 9x8 difference hash (resampled with macOS `sips`), so a re-encoded or resized copy
still matches. Writes docs/live/img-map.json: {page: {live file: local path or null}}.

    python3 scripts/img-match.py [--max-distance 8]
A live picture with no match is not published (it may be a Canva library image, or not exported yet).
"""
import json, os, struct, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAXD = int(sys.argv[sys.argv.index("--max-distance") + 1]) if "--max-distance" in sys.argv else 8
tmp = Path(tempfile.mkdtemp())


def dhash(path):
    out = tmp / "x.bmp"
    r = subprocess.run(["sips", "-s", "format", "bmp", "-z", "8", "9", str(path), "--out", str(out)], capture_output=True)
    if r.returncode or not out.exists():
        return None
    b = out.read_bytes()
    off = struct.unpack_from("<I", b, 10)[0]
    w, h = struct.unpack_from("<ii", b, 18)
    bpp = struct.unpack_from("<H", b, 28)[0] // 8
    row = (w * bpp + 3) // 4 * 4
    rows = []
    for y in range(abs(h)):
        px = []
        for x in range(w):
            o = off + y * row + x * bpp
            px.append(int(0.299 * b[o + 2] + 0.587 * b[o + 1] + 0.114 * b[o]) if bpp >= 3 else b[o])
        rows.append(px)
    bits = 0
    for r_ in rows:
        for x in range(8):
            bits = (bits << 1) | (1 if r_[x] > r_[x + 1] else 0)
    out.unlink()
    return bits


lib = {}
for f in sorted((ROOT / "images/pages").rglob("*")):
    if f.suffix.lower() in (".webp", ".jpg", ".jpeg", ".png"):
        hsh = dhash(f)
        if hsh is not None:
            lib[str(f.relative_to(ROOT))] = hsh
print(f"{len(lib)} local pictures hashed")
result = {}
for d in sorted((ROOT / "docs/live/img").glob("*")):
    m = {}
    for f in sorted(d.iterdir()):
        h = dhash(f)
        best = (99, None)
        if h is not None:
            for p, hh in lib.items():
                dist = bin(h ^ hh).count("1")
                if dist < best[0]:
                    best = (dist, p)
        m[f.name] = best[1] if best[0] <= MAXD else None
        m[f.name + "#d"] = best[0]
    result[d.name] = m
    got = sum(1 for k, v in m.items() if not k.endswith("#d") and v)
    print(f"{d.name}: {got}/{len(m)//2} matched")
(ROOT / "docs/live/img-map.json").write_text(json.dumps(result, indent=1))
