#!/usr/bin/env node
/* Check that a rebuilt page says what the live Canva page says. For each page: every visible
   paragraph read from the live page (docs/live/<page>.json, from read-live.mjs) must be in the
   rebuilt page's <main> text, whitespace and case aside, and the rebuilt page must hold no
   paragraph the live page lacks.
     node scripts/check-live-text.mjs --base http://localhost:4330 podcasts nft portugal ...  */
import fs from 'node:fs';
import { chromium } from 'playwright';

const argv = process.argv.slice(2);
const base = argv[argv.indexOf('--base') + 1];
const pages = argv.filter((a, i) => !a.startsWith('--') && argv[i - 1] !== '--base');
const norm = (s) => s.replace(/[\u2028\u00a0]/g, ' ').replace(/\s+/g, '').toLowerCase().replace(/[“”]/g, '"').replace(/[’‘]/g, "'");
const SHARED = new Set(['connectforaction', 'invitationtohost', 'the', 'gathering', 'thegathering']);
const NOISE = /^\d+(\.\d+)?s$/;

const b = await chromium.launch({ channel: 'chrome' });
let bad = 0;
for (const page of pages) {
  const live = JSON.parse(fs.readFileSync(`docs/live/${page}.json`, 'utf8'));
  const H = live.height;
  const paras = live.texts.filter((t) => t.fs >= 12).map((t) => ({ t, n: norm(t.raw), y: t.y }))
    .filter((p) => p.n && !NOISE.test(p.n) && !(SHARED.has(p.n) && (p.y < 220 || p.y > H - 420)));
  const pg = await b.newPage();
  await pg.goto(`${base}/${page}/`);
  const main = await pg.evaluate(() => [...document.querySelectorAll('main p, main h1, main h2, main h3')].map((e) => e.textContent));
  await pg.close();
  const all = norm(main.join(' '));
  const missing = paras.filter((p) => !all.includes(p.n));
  // extras: our paragraphs that are not a live paragraph
  const liveAll = norm(paras.map((p) => p.t.raw).join(' '));
  const extra = main.filter((m) => norm(m) && !liveAll.includes(norm(m)));
  console.log(`${page}: ${paras.length} live paragraphs, ${missing.length} missing, ${extra.length} extra`);
  for (const m of missing.slice(0, 8)) console.log('   missing:', JSON.stringify(m.t.raw.slice(0, 90)));
  for (const m of extra.slice(0, 5)) console.log('   extra:  ', JSON.stringify(m.slice(0, 90)));
  bad += missing.length + extra.length;
}
await b.close();
process.exit(bad ? 1 : 0);
