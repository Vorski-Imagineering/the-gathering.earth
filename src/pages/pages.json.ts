/* /pages.json: every page of the site and the upcoming gatherings as data, for agents and scripts.
   Made from _layout/site.json, the page registry and gatherings.js: never edit a copy by hand. */
import type { APIRoute } from 'astro';
import { site } from '../site.config';
import { ROUTES, ROUTE_KEYS, href, type Route } from '../lib/routes';
import { gatheringPages } from '../lib/gathering-pages';
import { archivePages } from '../lib/layout';
import { gatherings, gatheringUrl } from '../lib/gatherings';

export const GET: APIRoute = ({ site: origin }) => {
  const base = origin ?? new URL(site.url);
  const body = {
    name: site.name, url: base.href, description: site.description,
    gatherings: gatherings.map((g) => ({ name: g.name ?? `The Gathering ${g.place}`, place: g.venue ?? g.place, country: g.country, dates: g.dates, starts: g.starts, ends: g.starts?.length === 10 ? g.ends : undefined, url: gatheringUrl(g) })),
    pages: [
      ...ROUTE_KEYS.map((k) => { const r = ROUTES[k] as Route; return { path: href(k), url: new URL(href(k), base).href, title: r.title, description: r.description, group: r.group, language: r.lang ?? site.lang, status: 'current' }; }),
      ...gatheringPages.filter((g) => g.data.live).map((g) => ({ path: `/${g.path}`, url: new URL(g.path, base).href, title: g.name, description: g.data.description, group: 'Gatherings', language: g.data.lang ?? site.lang, status: 'current' })),
      ...archivePages.map((p) => ({ path: `/${p.path}`, url: new URL(p.path, base).href, title: p.label, description: 'A page from a past Gathering, kept as it was.', group: 'Archive', status: 'archive' })),
    ],
  };
  return new Response(JSON.stringify(body, null, 2) + '\n', { headers: { 'Content-Type': 'application/json; charset=utf-8' } });
};
