#!/usr/bin/env python3
"""Get this computer ready to work on the website and the templates. Safe to run again.

    python3 scripts/setup.py          # check everything, set up what it can
    python3 scripts/setup.py --check  # only check, change nothing

It checks, in order, and says plainly what is missing and how to fix it:
  1. Python 3.10 or later
  2. Git, and that this folder is up to date with GitHub
  3. The tools environment (brand/instagram/.venv: Playwright, Pillow, Django) and its Chromium,
     which compare-page.py, check-site.py and the Instagram templates use. Sets it up if missing.
  4. cwebp, to make WebP images (optional: only for adding new images)
  5. The Imagineering plugin (.imagineering/holon), and who you are in the project
  6. The local preview: starts nothing, tells you how
Things it cannot check from here (it reminds you): the Canva connector in Claude, signed in with
your Canva account, and your METIS login.
Standard library only.
"""
import os
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
VENV = ROOT / "brand" / "instagram" / ".venv"
WIN = os.name == "nt"
VPY = VENV / ("Scripts/python.exe" if WIN else "bin/python")
CHECK_ONLY = "--check" in sys.argv
problems = []


def say(ok, what, fix=None):
    print(("  ok   " if ok else "  MISSING  ") + what)
    if not ok and fix:
        print("         → " + fix)
        problems.append(what)


def run(cmd, **kw):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, **kw)


print("Setting up the-gathering.earth on this computer\n")

# 1. Python
say(sys.version_info >= (3, 10), f"Python {sys.version.split()[0]}",
    "Install Python 3.10 or later from https://www.python.org/downloads/")

# 2. Git
if shutil.which("git"):
    run(["git", "fetch", "--quiet"])
    st = run(["git", "status", "-sb"]).stdout.splitlines()[:1]
    behind = st and "behind" in st[0]
    say(not behind, "Git, and this folder is up to date" if not behind else "This folder is behind GitHub",
        "Run: git pull")
else:
    say(False, "Git", "Install Git: https://git-scm.com/downloads")

# 3. The tools environment
def venv_ok():
    if not VPY.exists():
        return False
    return run([str(VPY), "-c", "import playwright, PIL, django"]).returncode == 0

if not venv_ok() and not CHECK_ONLY:
    print("  …    setting up the tools environment (a few minutes, once)")
    if not VPY.exists():
        run([sys.executable, "-m", "venv", str(VENV)])
    r = run([str(VPY), "-m", "pip", "install", "-q", "-r", str(VENV.parent / "requirements.txt")])
    if r.returncode:
        print(r.stderr[-800:])
    run([str(VPY), "-m", "playwright", "install", "chromium"])
say(venv_ok(), "Tools environment (Playwright, Pillow, Django)",
    "Run: python3 scripts/setup.py   (or see brand/instagram/README.md, 'Set up once')")
if venv_ok():
    r = run([str(VPY), "-c", "from playwright.sync_api import sync_playwright as s\n"
             "with s() as p: p.chromium.launch().close()"])
    if r.returncode and not CHECK_ONLY:
        run([str(VPY), "-m", "playwright", "install", "chromium"])
        r = run([str(VPY), "-c", "from playwright.sync_api import sync_playwright as s\n"
                 "with s() as p: p.chromium.launch().close()"])
    say(r.returncode == 0, "Headless Chromium, for screenshots and side-by-sides",
        f"Run: {VPY} -m playwright install chromium")

# 4. cwebp
say(bool(shutil.which("cwebp")), "cwebp, for new WebP images (only needed to add images)",
    "Mac: brew install webp · Windows: https://developers.google.com/speed/webp/download")

# 5. Imagineering
holon = ROOT / ".imagineering" / "holon"
if holon.exists():
    r = run([sys.executable, str(holon), "whoami"])
    who = (r.stdout or r.stderr).strip().splitlines()[-1:] if (r.stdout or r.stderr) else []
    plugin_ok = r.returncode == 0 and "not installed" not in (r.stdout + r.stderr)
    say(plugin_ok, "Imagineering plugin" + (f" ({who[0]})" if who and plugin_ok else ""),
        "In Claude Code: /plugin, marketplace Vorski-Imagineering/imagineering, plugin imagineering. "
        "Then tell Claude who you are: \"I'm <your name>. Set me up in this project.\"")
else:
    say(False, "Imagineering records (.imagineering/)", "Run: git pull")

# 6. Preview
print("\nTo see the site while you work: in the Claude app, open the preview \"site\"")
print("(from .claude/launch.json), or run  python3 -m http.server 8768  here and open")
print("http://127.0.0.1:8768/")
print("\nCheck these yourself, once: Claude's Canva connector is connected with your Canva")
print("account (Settings → Connectors), and you can log in to METIS:")
print("https://app.the-gathering.earth/the-gathering-global/quests/")

print("\n" + ("All set." if not problems else f"{len(problems)} thing(s) to fix above."))
sys.exit(1 if problems else 0)
