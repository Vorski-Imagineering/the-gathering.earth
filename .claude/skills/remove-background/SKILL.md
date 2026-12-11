---
name: remove-background
description: Remove the background from a photo, so the person or object stands on its own (a transparent PNG with a clean edge), on Windows, macOS or Linux, with nothing uploaded. Use when someone asks to remove or cut out a background, make a cut-out, isolate a person, "edge-remove" an image, make a transparent PNG, or when a slide or page wants a subject without its background (the Instagram camp leader slide).
---

# Remove a background

The tool is `brand/instagram/cutout.py`: [rembg](https://github.com/danielgatis/rembg) (MIT)
with the BiRefNet model, then an edge cleanup so no halo of the old background shows on our
light pages. It runs on the person's own computer; nothing is uploaded.

## Photos of people stay in Drive

This repository is public. Never copy a photo of a person, or its cut-out, into it. Work on the
photo where it lives in The Gathering LDA Drive (`drive:<path inside ✨ The Gathering LDA>`); the
cut-out is written next to it there, as `<name>-cutout.png`. A photo the person hands you from
elsewhere: ask where in the Drive it belongs, copy it there (the Drive folder is synced on the
computer; see `CLAUDE.md`), and cut it out there.

## Cut it out

1. **uv** must be installed (`uv --version`). If not, tell the person the one-line install from
   https://docs.astral.sh/uv/getting-started/installation/ (macOS/Linux: `curl -LsSf
   https://astral.sh/uv/install.sh | sh`; Windows PowerShell: `powershell -ExecutionPolicy ByPass
   -c "irm https://astral.sh/uv/install.ps1 | iex"`) and let them run it. uv brings its own Python
   (3.10–3.13; the model runtime doesn't run on newer ones yet) and the packages.
2. From `brand/instagram/`, run it in the background (the first run downloads the model, about
   900 MB, into `~/.u2net`; after that about 15 seconds a photo):

   ```bash
   uv run cutout.py "drive:<folder>/<photo>.jpg"
   ```

   Several photos at once: list them all. `--force` cuts again over an existing cut-out; `--raw`
   skips the edge cleanup; `--model isnet-general-use` tries a lighter model. Local files work too
   (a plain path), for brand graphics that aren't of people.
3. **Look at it yourself** before showing it: composite it on the page colour (`#F6F7EE`, or white)
   and check the edge at full size: hair, hands, fingers, a dark or coloured rim, holes in the
   subject, bits of background left behind.
4. **Show the person** the cut-out on the page colour and say where it is in the Drive.

## On an Instagram slide

Don't cut it out by hand: add `"cutout": true` to the slide in the post file. `render.py` makes
the cut-out the first time and reuses it (see `brand/instagram/README.md`, "Cutting a person out
of a photo").

## When it comes out badly

A busy background, hair against a similar colour or a subject cut by the frame can fool the model.
Try `--model isnet-general-use --force`, or `--raw` if the cleanup ate a fine detail. If neither is
good, the person removes the background by hand (Canva's background remover, or on a Mac,
Preview's Remove Background) and saves it as `<name>-cutout.png` in the same Drive folder; the
render picks it up.
