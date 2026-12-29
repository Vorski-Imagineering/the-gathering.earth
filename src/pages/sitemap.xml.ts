/* /sitemap.xml: the indexable pages. While the site is a draft every page is noindex, so the
   list is empty (a valid, empty urlset: robots.txt can name it, the checker can read it).
   Keep this the same as the Canva site's /sitemap.xml address, which the domain served before.

   Once live (draft: false) it lists the pages Astro builds and the archive (the pages of past
   Gatherings, public and found by search engines as they were on Canva). */
import type { APIRoute } from 'astro';
import { site } from '../site.config';
import { gatheringPages } from '../lib/gathering-pages';
import { archivePages } from '../lib/layout';
import { ROUTE_KEYS, href } from '../lib/routes';

export const GET: APIRoute = ({ site: origin }) => {
  const base = origin ?? new URL(site.url);
  const urls = site.draft ? [] : [...ROUTE_KEYS.map((k) => href(k)), ...gatheringPages.filter((g) => g.data.live).map((g) => `/${g.path}`), ...archivePages.map((p) => `/${p.path}`)].map((p) => new URL(p, base).href);
  const body = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ...urls.map((u) => `  <url><loc>${u}</loc></url>`),
    '</urlset>',
    '',
  ].join('\n');
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
