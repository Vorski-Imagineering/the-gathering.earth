/* /sitemap.xml: the indexable pages. While the site is a draft every page is noindex, so the
   list is empty (a valid, empty urlset: robots.txt can name it, the checker can read it).
   Keep this the same as the Canva site's /sitemap.xml address, which the domain served before.

   At the switch (draft: false) it lists the pages Astro builds. The archive pages (frozen
   Canva copies) are not listed until the team decides whether they stay indexed; see
   docs/astro-migration-status.md. */
import type { APIRoute } from 'astro';
import { site } from '../site.config';
import { ROUTE_KEYS, href } from '../lib/routes';

export const GET: APIRoute = ({ site: origin }) => {
  const base = origin ?? new URL(site.url);
  const urls = site.draft ? [] : ROUTE_KEYS.map((k) => new URL(href(k), base).href);
  const body = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ...urls.map((u) => `  <url><loc>${u}</loc></url>`),
    '</urlset>',
    '',
  ].join('\n');
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
