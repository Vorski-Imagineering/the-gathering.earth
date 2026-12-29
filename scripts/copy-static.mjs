#!/usr/bin/env node
/* Copy what Astro does not build into dist/, after `astro build`.
     node scripts/copy-static.mjs            copy, then verify
     node scripts/copy-static.mjs --verify   verify only (dist/ already holds the copy)

   The repository root still holds the old hand-written site beside the Astro sources. What
   goes into dist/ is an explicit list, so nothing private or internal is published by
   accident (Documents/, Research/, Transcripts/, .imagineering/, brand/instagram/ ...):

   - the archive: the frozen Canva copies of past Gatherings' pages (the "Archive" group of
     _layout/site.json), each with its own _assets/; they are mirrors and are not rewritten
   - _shared/, images/, style/, brand/logos/, gatherings.js: files the pages and the archive load
   Not published: home-figma.html (the designer's alternative home page, kept in the repository
   until the team chooses between it and the home page), style/assets/hex/hex-defs.html (a fragment).

   The three archived Portugal 2024 pages (English, Portuguese, Spanish) get <link rel=alternate
   hreflang> tags injected into their <head> in dist/ (the source files stay frozen). */
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.resolve(import.meta.dirname, '..');
const DIST = path.join(ROOT, 'dist');
const layout = JSON.parse(fs.readFileSync(path.join(ROOT, '_layout/site.json'), 'utf8'));
const ORIGIN = (process.env.SITE_URL || 'https://the-gathering.earth').replace(/\/+$/, '');

const archive = layout.groups.find((g) => g.title === 'Archive').pages.map((p) => p.path.replace(/\/$/, ''));
const SHARED = ['_shared', 'images', 'style', 'brand/logos', 'gatherings.js', 'host-invite/manifest-video-poster.jpg'];
const COPY = [...archive, ...SHARED];

// hreflang group: the same page in English, Portuguese and Spanish (all archived).
const EN = '2024-portugal';
const PT = '2024-portugal-pt-gathering-of-tribes-2024-11-15-september-2024-portugal';
const ES = '2024-portugal-es-gathering-of-tribes-2024-11-15-september-2024-portugal';
const HREFLANG = { [EN]: 'en', [PT]: 'pt', [ES]: 'es' };

// Draft: every page is noindex, the frozen archive pages too (injected in dist/ only).
const DRAFT = /draft:\s*true/.test(fs.readFileSync(path.join(ROOT, 'src/site.config.ts'), 'utf8'));
const NOINDEX = '<meta name="robots" content="noindex">';

const verifyOnly = process.argv.includes('--verify');
if (!fs.existsSync(DIST)) { console.error('dist/ not found: run astro build first'); process.exit(1); }

if (!verifyOnly) {
  for (const p of COPY) {
    const from = path.join(ROOT, p);
    if (!fs.existsSync(from)) { console.error(`missing source: ${p}`); process.exit(1); }
    const to = path.join(DIST, p);
    fs.mkdirSync(path.dirname(to), { recursive: true });
    fs.cpSync(from, to, { recursive: true, mode: fs.constants.COPYFILE_FICLONE });
  }
  const links = Object.entries(HREFLANG).map(([dir, lang]) =>
    `<link rel="alternate" hreflang="${lang}" href="${ORIGIN}/${dir}/">`).join('')
    + `<link rel="alternate" hreflang="x-default" href="${ORIGIN}/${EN}/">`;
  fs.rmSync(path.join(DIST, 'style/assets/hex/hex-defs.html'), { force: true });
  if (DRAFT) {
    for (const a of archive) {
      const f = path.join(DIST, a, 'index.html');
      const html = fs.readFileSync(f, 'utf8');
      if (!html.includes('name="robots"')) fs.writeFileSync(f, html.replace('<meta charset="utf-8">', `<meta charset="utf-8">${NOINDEX}`));
    }
  }
  // Share and search tags the frozen pages lack (in dist/ only; the sources stay as they were).
  for (const p of layout.groups.find((g) => g.title === 'Archive').pages) {
    const f = path.join(DIST, p.path, 'index.html');
    let html = fs.readFileSync(f, 'utf8');
    const url = `${ORIGIN}/${p.path}`;
    const about = `${p.label}. A page from a past Gathering, kept as it was.`;
    const add = [
      [/rel="canonical"/, `<link rel="canonical" href="${url}">`],
      [/name="description"/, `<meta name="description" content="${about}">`],
      [/property="og:url"/, `<meta property="og:url" content="${url}">`],
      [/property="og:title"/, `<meta property="og:title" content="${p.label}">`],
      [/property="og:description"/, `<meta property="og:description" content="${about}">`],
      [/property="og:image"/, `<meta property="og:image" content="${ORIGIN}/og/home.jpg">`],
      [/name="twitter:card"/, '<meta name="twitter:card" content="summary_large_image">'],
    ].filter(([re]) => !re.test(html)).map(([, tag]) => tag).join('');
    if (add) fs.writeFileSync(f, html.replace(/<meta charset="utf-8" ?\/?>/i, (m) => m + add));
  }
  for (const dir of Object.keys(HREFLANG)) {
    const f = path.join(DIST, dir, 'index.html');
    let html = fs.readFileSync(f, 'utf8');
    if (!html.includes('hreflang=')) {
      html = html.replace('<meta charset="utf-8">', `<meta charset="utf-8">${links}`);
      fs.writeFileSync(f, html);
    }
  }
}

// Verify: every listed path is in dist/, every archive page has an index.html, hreflang is in.
let bad = 0;
for (const p of COPY) if (!fs.existsSync(path.join(DIST, p))) { console.error(`not in dist: ${p}`); bad++; }
for (const a of archive) if (!fs.existsSync(path.join(DIST, a, 'index.html'))) { console.error(`archive page has no index.html: ${a}`); bad++; }
for (const dir of Object.keys(HREFLANG)) {
  const html = fs.readFileSync(path.join(DIST, dir, 'index.html'), 'utf8');
  if (!/hreflang="en"/.test(html) || !/hreflang="pt"/.test(html) || !/hreflang="es"/.test(html)) { console.error(`no hreflang set in ${dir}`); bad++; }
}
if (DRAFT) for (const a of archive) {
  if (!fs.readFileSync(path.join(DIST, a, 'index.html'), 'utf8').includes(NOINDEX)) { console.error(`draft but no noindex: ${a}`); bad++; }
}
if (bad) process.exit(1);
console.log(`static: ${archive.length} archive pages and ${SHARED.length} shared paths in dist/, hreflang on ${Object.keys(HREFLANG).length} pages`);
