"""Shared paths for the canva-images scripts."""
import glob
import os

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
INVENTORY = os.path.join(REPO, 'Documents', 'website-migration', 'inventory.csv')
SITE = 'https://the-gathering.earth'
OUR_TEAM = 'oBYh7lGHUMHSub6YJj_6qY'  # The Gathering's Canva team id, as get-assets reports it


def drive_root():
    """The synced '✨ The Gathering LDA' folder (Google Drive for desktop)."""
    hits = glob.glob(os.path.expanduser('~/Library/CloudStorage/GoogleDrive-*/My Drive/✨ The Gathering LDA'))
    if not hits:
        raise SystemExit('The LDA Drive folder is not synced on this computer (see the parent CLAUDE.md).')
    return hits[0]


def images_dir(*parts):
    d = os.path.join(drive_root(), 'Website', 'Canva images', *parts)
    os.makedirs(d, exist_ok=True)
    return d
