# /// script
# requires-python = ">=3.10,<3.14"  # onnxruntime (the model runtime) lags new Pythons
# dependencies = ["rembg[cpu]>=2.0.60", "pillow", "numpy"]
# ///
"""Cut a person or object out of a photo: the background becomes transparent.

    uv run cutout.py <photo> [<photo> ...]          # writes <name>-cutout.png beside each
    uv run cutout.py "drive:Canva migration/images/camp-leader.png"

Runs on this computer (Windows, macOS or Linux); nothing is uploaded. It uses
rembg (MIT) with the BiRefNet model. The first run downloads the model, about
900 MB, into ~/.u2net (outside the repository); after that it takes a few
seconds a photo. `uv run` installs what it needs by itself; without uv:
`pip install "rembg[cpu]" pillow numpy` and `python cutout.py ...`.

After the cut, the edge is cleaned: pixels along the edge keep the colour of
the subject rather than of the old background (otherwise a dark or green halo
shows on our light pages), and the edge is pulled in by a pixel.

Photos of people stay in the LDA Drive: the repository is public. A cut-out of
a Drive photo is written next to it in the Drive.

Options: --model <name> (another rembg model, e.g. isnet-general-use),
--force (cut again even if <name>-cutout.png exists), --raw (no edge cleanup).
"""
from __future__ import annotations

import argparse
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
MODEL = "birefnet-general"


def drive_roots() -> list[pathlib.Path]:
    # The same places render.py looks for the synced LDA Drive folder.
    env = os.environ.get("TG_LDA_DRIVE")
    if env:
        return [pathlib.Path(env)]
    globs = ["Library/CloudStorage/GoogleDrive-*/My Drive/✨ The Gathering LDA",
             "My Drive/✨ The Gathering LDA",
             "Google Drive/My Drive/✨ The Gathering LDA"]
    roots = [r for g in globs for r in sorted(pathlib.Path.home().glob(g))]
    for letter in "GHIJKLMNOPQRSTUVWXYZ":  # Windows: Drive for desktop mounts a drive letter
        p = pathlib.Path(f"{letter}:/My Drive/✨ The Gathering LDA")
        if os.name == "nt" and p.exists():
            roots.append(p)
    return roots


def resolve(value: str) -> pathlib.Path:
    if value.startswith("drive:"):
        roots = drive_roots()
        if not roots:
            sys.exit("The LDA Drive folder isn't synced on this computer (needed for drive: paths). "
                     "Set TG_LDA_DRIVE to its path.")
        return roots[0] / value[len("drive:"):]
    return pathlib.Path(value).expanduser().resolve()


def cutout_path(photo: pathlib.Path) -> pathlib.Path:
    return photo.with_name(photo.stem + "-cutout.png")


def clean_edge(img):
    """Give semi-transparent edge pixels the subject's own colour, and pull the
    edge in by about a pixel, so no trace of the old background shows."""
    import numpy as np
    from PIL import Image, ImageFilter

    rgba = np.asarray(img.convert("RGBA")).astype(np.float32) / 255.0
    rgb, a = rgba[..., :3], rgba[..., 3]
    solid = (a > 0.97).astype(np.float32)

    def box(x, r, axis):
        # running mean over 2r+1 pixels along one axis (edges padded)
        pad = [(0, 0)] * x.ndim
        pad[axis] = (r + 1, r)
        c = np.cumsum(np.pad(x, pad, mode="edge"), axis=axis, dtype=np.float64)
        n = x.shape[axis]
        hi = np.take(c, np.arange(2 * r + 1, 2 * r + 1 + n), axis=axis)
        lo = np.take(c, np.arange(0, n), axis=axis)
        return ((hi - lo) / (2 * r + 1)).astype(np.float32)

    def blur(x, r):
        # three box blurs make a close stand-in for a Gaussian of radius r
        k = max(1, round(r / 1.7))
        for _ in range(3):
            x = box(box(x, k, 0), k, 1)
        return x

    # Colour of the nearby solid subject, spread outwards over the edge band.
    fill = np.zeros_like(rgb)
    weight = np.zeros_like(a)
    for r in (2, 5, 12):
        w = blur(solid, r)
        c = np.stack([blur(rgb[..., i] * solid, r) for i in range(3)], -1)
        take = (weight < 1e-3) & (w > 1e-3)
        fill[take] = c[take] / w[take][:, None]
        weight[take] = 1.0
    edge = (a < 0.97) & (weight > 0)
    out_rgb = rgb.copy()
    out_rgb[edge] = fill[edge]

    # Pull the edge in by ~1px and soften it a touch.
    a_img = Image.fromarray((a * 255).astype(np.uint8), mode="L")
    a_img = a_img.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.6))
    out_a = np.asarray(a_img, dtype=np.float32) / 255.0

    out = np.dstack([out_rgb, out_a])
    return Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8), mode="RGBA")


def cut(photos: list[pathlib.Path], model: str = MODEL, force: bool = False, raw: bool = False) -> list[pathlib.Path]:
    from PIL import Image, ImageOps
    from rembg import new_session, remove

    session = None
    done = []
    for photo in photos:
        if not photo.exists():
            sys.exit(f"No such photo: {photo}")
        out = cutout_path(photo)
        if out.exists() and not force:
            print(f"already cut out: {out.name} (use --force to cut again)")
            done.append(out)
            continue
        if session is None:
            print(f"Loading the {model} model (the first time, it downloads it)…", flush=True)
            session = new_session(model)
        img = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
        result = remove(img, session=session)
        if not raw:
            result = clean_edge(result)
        result.save(out)
        print(f"cut out: {out.name}")
        done.append(out)
    return done


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("photos", nargs="+", help="photo files, or drive:<path inside the LDA Drive folder>")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--raw", action="store_true", help="skip the edge cleanup")
    args = ap.parse_args()
    cut([resolve(p) for p in args.photos], args.model, args.force, args.raw)


if __name__ == "__main__":
    main()
