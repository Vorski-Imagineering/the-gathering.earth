/* What only a browser sees, for scripts/check-site.py: node scripts/check-browser.mjs <base> <devices?> <page>...
   Prints JSON: per page the bytes loaded, files that failed, other sites called and layout problems. With
   devices it opens each page at four widths and saves screenshots in .compare/devices/ (ignored by Git). */
import fs from 'node:fs';
import { chromium } from 'playwright';
const [base, devices, ...pages] = process.argv.slice(2);
const open = async () => { for (const o of [{}, { channel: 'msedge' }, { channel: 'chrome' }]) try { return await chromium.launch(o); } catch { /* the next one */ } throw new Error('no browser found: npx playwright install chromium'); };
const b = await open(), out = {}, origin = new URL(base).host, dir = '.compare/devices';
if (devices) fs.mkdirSync(dir, { recursive: true });
const jobs = pages.flatMap((p) => (devices ? [390, 768, 1024, 1440] : [1440]).map((w) => [p, w]));
for (const p of pages) out[p] = { bytes: 0, failed: [], outside: [], layout: [] };
async function run([p, w]) {
  const r = out[p], c = await b.newContext({ viewport: { width: w, height: 900 } }), g = await c.newPage(), size = [];
  g.on('request', (q) => { const u = new URL(q.url()); if (/^http/.test(u.protocol) && u.host !== origin && !r.outside.includes(u.href)) r.outside.push(u.href); });
  g.on('requestfailed', (q) => { if (!/ERR_ABORTED/.test(q.failure()?.errorText ?? '')) r.failed.push(`${q.url()} did not load`); });
  g.on('response', (s) => { if (s.status() >= 400) r.failed.push(`${s.url()} answered ${s.status()}`); });
  g.on('requestfinished', (q) => size.push(q.sizes().then((s) => s.responseBodySize).catch(() => 0)));
  g.on('pageerror', (e) => r.failed.push(`script error: ${e.message.split('\n')[0]}`));
  await g.goto(base + (p === 'home' ? '' : p), { waitUntil: 'load', timeout: 60000 });
  await g.evaluate(async () => { for (let y = 0; y < document.documentElement.scrollHeight; y += 700) { scrollTo(0, y); await new Promise((f) => setTimeout(f, 40)); } scrollTo(0, 0); });
  await g.waitForTimeout(400);
  const m = await g.evaluate(() => ({ over: document.documentElement.scrollWidth - innerWidth, broken: [...document.images].filter((i) => i.complete && !i.naturalWidth && i.getAttribute('src')).map((i) => i.src) }));
  const cut = await g.evaluate(() => [...document.querySelectorAll('main p, main h1, main h2, main h3, main li, main a')].filter((e) => { const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1 && e.innerText?.trim() && getComputedStyle(e).visibility !== 'hidden' && (r.right > innerWidth + 1 || r.left < -1); }).slice(0, 3).map((e) => e.innerText.trim().slice(0, 40)));
  for (const s of cut) r.layout.push(`text runs off the screen at ${w} px: "${s}"`);
  if (m.over > 1) r.layout.push(`scrolls sideways at ${w} px (${m.over} px too wide)`);
  r.failed.push(...m.broken.map((s) => `picture did not load: ${s}`));
  const menu = g.locator('.site-menu-btn');
  if (await menu.count() && await menu.first().isVisible()) {
    await menu.first().click(); await g.waitForTimeout(250);
    if (!await g.locator('.site-nav').first().isVisible()) r.layout.push(`the menu does not open at ${w} px`);
    await menu.first().click();
  }
  if (devices) await g.screenshot({ path: `${dir}/${p.replace(/\W+$/, '')}-${w}.png`, fullPage: true });
  if (w === 1440) r.bytes = (await Promise.all(size)).reduce((x, y) => x + y, 0);
  await c.close();
}
await Promise.all([1, 2, 3, 4].map(async () => { while (jobs.length) await run(jobs.shift()); }));
await b.close();
console.log(JSON.stringify(out));
