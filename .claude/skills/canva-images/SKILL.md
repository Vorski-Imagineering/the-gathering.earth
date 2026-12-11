---
name: canva-images
description: Get images out of Canva at full size, into The Gathering LDA Drive - a whole Canva folder (squiggles, icons, brand assets), whatever a search in Uploads finds ("mask", "frame", "logo"), the images a live Canva page uses, or the full catalogue of every upload to choose from. Use when someone says "export the images from Canva", "download the squiggles / icons / masks", "get the photos from the Portugal page", "what images do we have in Canva?", "make a contact sheet of our uploads", or hands over a list of Canva image IDs to download.
---

# Canva images out to the Drive

Four ways in, one place out: **every image goes to the LDA Drive under `Website/Canva images/`**
(`drive:Website/Canva images/<folder>`), never into this public repository. Photos show people,
and file names can name private or unannounced work. Only an image that is going on the website
is copied into the repository later, resized for the web, after the `public-review` skill.

## What each tool can and can't do

- **The Canva connector** lists folders and images and gives each image's name, original size,
  owner and tags (`list-folder-items`, `search-folders`, `get-assets`), but only a 200 px preview.
  It can't download an original. `get-assets` rate-limits: send 10 IDs at a time, wait and retry
  `too_many_requests`. `permission_denied` means the image sits in another person's Canva account;
  an owner team other than ours (`oBYh7lGHUMHSub6YJj_6qY`) means Canva's library, which can't be
  used outside Canva.
- **Canva's own Download, in the person's Chrome** (signed in to Canva) gives the originals. Use
  the `chrome-browser` skill. One click downloads many files, so Chrome must allow **Automatic
  downloads** for canva.com: if only one file arrives, ask the person to set it (site settings
  icon at the left of the address bar → Site settings → Automatic downloads → Allow) and reload.
  You can't change it yourself.
- **The live site** (`the-gathering.earth`, until the move) serves every image a page uses from its
  `_assets/`, mostly at full size. `scripts/site_images.py` reads each page's media manifest, so
  images are matched to pages by Canva ID, not by eye.

Downloading is a step the person asks for. Say what will be downloaded and where it goes; after
their yes, do it.

## 1. A Canva folder

1. Find the folder ID: `search-folders` by name, or `list-folder-items` on `uploads` (Uploads
   has folders of its own: Squiggles, The Gathering ReBranded Assets, Eternal Forest) or on
   `root`, following sub-folders.
2. In Chrome open `https://www.canva.com/folder/<folder id>`, wait for it to load, then select
   the images and press Download in one script (`javascript_tool`):

   ```js
   await new Promise(r => setTimeout(r, 4000));
   const boxes = [...document.querySelectorAll('input[type=checkbox]')]
     .filter(c => (c.getAttribute('aria-label') || '').startsWith('Select '));
   const files = boxes.filter(c => /\.(png|jpe?g|svg|webp|gif|avif)/i.test(c.getAttribute('aria-label')));
   boxes.forEach(c => { if (c.checked !== files.includes(c)) c.click(); });   // sub-folders off
   await new Promise(r => setTimeout(r, 800));
   const b = [...document.querySelectorAll('button')].find(b => /^Download/.test(b.getAttribute('aria-label') || ''));
   b?.click();
   `${files.length} of ${boxes.length} selected; ${b?.getAttribute('aria-label')}`
   ```

   A selected sub-folder hides the Download button, hence "sub-folders off". Canva names images
   loosely: if `files` misses some, select by checkbox instead and read the names back.
3. Wait about 15 seconds, then move the files to the Drive:
   `python3 -I scripts/grab_downloads.py "<folder name>"` (it takes what arrived in `~/Downloads`
   in the last 90 seconds, unzips zips, drops duplicates). Check the count against Canva's.

## 2. A search in Uploads

Open `https://www.canva.com/folder/uploads`, type the query into the **Search folder** box and
press Return; then run the script from step 2 above. Results can mix images with designs (an
imported PDF is a design): the button then reads "Download images and designs" and opens a
dialog. PDF keeps vector shapes, which is what you want for masks and frames; a design meant as a
picture is better as PNG at 2× (set the size box to 2). `grab_downloads.py` unzips what Canva
zips.

## 3. The images a live page uses

```bash
python3 -I scripts/site_images.py --work <scratch> --paths /portugal /dna --download
python3 -I scripts/site_images.py --work <scratch> --download --to-drive active --assets <scratch>/meta/assets_*.jsonl
```

The second copies every image used on the pages with that status in `inventory.csv` to
`Website/Canva images/active pages/<page>/`, with an `index.csv`. Give it the `get-assets` details
(section 4, step 2) so the index says which images are ours, which are Canva's library (named
`STOCK-…`, to be replaced) and which Canva has bigger than the site serves (`original larger`):
fetch those originals with method 1 or 2.

## 4. The full catalogue, to choose from

Everything in Canva, with where it is used, for the person to pick from. Work in a scratch folder
outside the repository (`<work>`). The listing is large, so give it to subagents that write to
files:

1. `python3 -I scripts/site_images.py --work <work>/site --download` (the pages and their images).
2. One subagent lists every upload: `list-folder-items` on `root` and `uploads` with
   `item_types ["folder","image"]`, following `continuation` and every sub-folder, one JSON line
   per image in `<work>/meta/uploads.jsonl` (`id, name, created_at, updated_at, folder_id,
   folder_name`). Then `get-assets` for the uploads not in `<work>/site/site_raster_ids.txt`,
   10 at a time, into `<work>/meta/assets_uploads.jsonl` (`id, name, owner_team_id, width, height,
   smart_tags, error`), copying each returned thumbnail file to `<work>/thumbs/<id>.<ext>`.
3. Two to four more subagents run `get-assets` on `site_raster_ids.txt` split in parts, into
   `<work>/meta/assets_<n>.jsonl` (no thumbnails needed).
4. `python3 -I scripts/build_catalogue.py --work <work>` writes `images.csv` and
   `contact-sheet.html` (with `previews/`) to `Website/Canva images/catalogue/`.

The person opens the contact sheet, ticks images, presses **Copy selected IDs** and pastes the
list back. Download those with method 1 or 2: search Uploads for each image's name from
`images.csv`, or open its folder.

## After

Say what went where (folder, count, size) and anything that didn't come through. Add a line to
the log in `Documents/website-migration/README.md` naming the Drive folder. Close the Chrome tabs
you opened.
