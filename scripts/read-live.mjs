#!/usr/bin/env node
/* Read a live Canva page of the-gathering.earth the way a visitor sees it, and save what is on it:
   every paragraph (its text with the line breaks Canva makes, size, weight, colour, box, links)
   and every picture (address, size, box). Used to rebuild a page's words exactly and to check the
   rebuilt page against it. Needs playwright (npm i) and the installed Chrome.

     node scripts/read-live.mjs --out docs/live host-invite partner ...
     node scripts/read-live.mjs --base https://the-gathering.earth --out docs/live czechia

   Output: <out>/<page>.json and the pictures under <out>/img/<page>/. docs/live/ is git-ignored:
   it holds the live pages' full text, which may include contact details that never go in this
   repository. */
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';

const argv = process.argv.slice(2);
const opt = (n, d) => { const i = argv.indexOf(`--${n}`); return i < 0 ? d : argv[i + 1]; };
const BASE = opt('base', 'https://the-gathering.earth').replace(/\/$/, '');
const OUT = path.resolve(opt('out', 'docs/live'));
const pages = argv.filter((a, i) => !a.startsWith('--') && !(argv[i - 1] || '').startsWith('--'));
const WIDTH = Number(opt('width', 1440));

const browser = await chromium.launch({ channel: 'chrome' });
for (const page of pages) {
  const ctx = await browser.newContext({ viewport: { width: WIDTH, height: 900 }, reducedMotion: 'reduce' });
  const p = await ctx.newPage();
  const resp = await p.goto(`${BASE}/${page}`, { waitUntil: 'networkidle', timeout: 90000 });
  // Canva pages scroll inside a container and draw only the sections near the screen, so scroll
  // that container step by step and collect what each step shows.
  const scrollerOf = () => {
    let best = document.scrollingElement, bh = best.scrollHeight - best.clientHeight;
    for (const e of document.querySelectorAll('*')) {
      const s = getComputedStyle(e);
      if (/(auto|scroll)/.test(s.overflowY) && e.scrollHeight - e.clientHeight > bh) { best = e; bh = e.scrollHeight - e.clientHeight; }
    }
    return best;
  };
  const collect = () => {
    const sc = scrollerOf(); const sr = sc === document.scrollingElement ? { top: 0, left: 0 } : sc.getBoundingClientRect();
    const rect = (e) => { const r = e.getBoundingClientRect(); return { x: Math.round(r.left - sr.left), y: Math.round(r.top - sr.top + sc.scrollTop), w: Math.round(r.width), h: Math.round(r.height) }; };
    const texts = [];
    for (const e of document.querySelectorAll('p')) {
      const c = e.cloneNode(true);
      c.querySelectorAll('br').forEach((b) => b.replaceWith('\n'));
      const raw = c.textContent.replace(/\u00a0/g, ' ');
      if (!raw.trim()) continue;
      const first = e.querySelector('span, a') || e;
      const cs = getComputedStyle(first);
      const rc = rect(e);
      if (rc.w === 0 || rc.h === 0) continue;
      const links = [...e.querySelectorAll('a[href]')].map((a) => ({ href: a.href, text: a.textContent.trim() }));
      texts.push({ raw, fs: parseFloat(cs.fontSize), fw: cs.fontWeight, italic: cs.fontStyle === 'italic', color: cs.color, upper: getComputedStyle(e.querySelector('a') || first).textTransform === 'uppercase', ...rc, links });
    }
    const imgs = [...document.images].map((i) => ({ src: i.currentSrc, nw: i.naturalWidth, nh: i.naturalHeight, alt: i.alt, ...rect(i) })).filter((i) => i.w > 0 && i.h > 0);
    const anchors = [...document.querySelectorAll('a[href]')].map((a) => ({ href: a.href, text: a.textContent.trim(), ...rect(a) }));
    const iframes = [...document.querySelectorAll('iframe')].map((f) => ({ src: f.src, ...rect(f) }));
    return { texts, imgs, anchors, iframes, height: sc.scrollHeight, view: sc.clientHeight };
  };
  await p.evaluate(`window.__sc = ${scrollerOf.toString()}`);
  const seen = { texts: new Map(), imgs: new Map(), anchors: new Map(), iframes: new Map() };
  let height = 0;
  for (let y = 0; ; y += 500) {
    await p.evaluate((yy) => { window.__sc().scrollTo(0, yy); }, y);
    await p.waitForTimeout(350);
    const c = await p.evaluate(`(${collect.toString()})()`.replace('scrollerOf()', 'window.__sc()'));
    height = c.height;
    for (const k of ['texts', 'imgs', 'anchors', 'iframes']) for (const it of c[k]) {
      const key = k === 'texts' ? `${it.raw}|${it.x}|${it.y}` : `${it.src || it.href}|${it.x}|${it.y}`;
      if (!seen[k].has(key)) seen[k].set(key, it);
    }
    if (y + c.view >= c.height) break;
  }
  await p.evaluate(() => window.__sc().scrollTo(0, 0));
  const data = {
    title: await p.title(),
    description: await p.evaluate(() => document.querySelector('meta[name=description]')?.content || ''),
    lang: await p.evaluate(() => document.documentElement.lang),
    height,
    bodyText: await p.evaluate(() => document.body.innerText),
    texts: [...seen.texts.values()], imgs: [...seen.imgs.values()], anchors: [...seen.anchors.values()], iframes: [...seen.iframes.values()],
  };
  data.status = resp?.status();
  data.url = `${BASE}/${page}`;
  fs.mkdirSync(path.join(OUT, 'img', page), { recursive: true });
  let n = 0;
  for (const im of data.imgs) {
    if (!im.src.startsWith('http') || !/_assets\/media\//.test(im.src)) continue;
    try {
      const r = await ctx.request.get(im.src);
      if (r.ok()) { const f = path.basename(new URL(im.src).pathname); fs.writeFileSync(path.join(OUT, 'img', page, f), await r.body()); im.file = f; n++; }
    } catch { /* decoration or gone */ }
  }
  fs.writeFileSync(path.join(OUT, `${page}.json`), JSON.stringify(data, null, 1));
  console.log(`${page}: ${data.status}, ${data.texts.length} paragraphs, ${data.imgs.length} pictures (${n} saved), ${data.iframes.length} iframes, ${data.height}px`);
  await ctx.close();
}
await browser.close();
