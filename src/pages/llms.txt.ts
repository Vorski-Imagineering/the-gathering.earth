/* /llms.txt: a plain-text map of the site for language-model agents (llmstxt.org).
   Optional: delete this file to stop serving it. No major search engine or AI crawler is confirmed to read it,
   but it costs nothing and some agents do. Generated from the page registry, so it never
   drifts; pages without a `group` are left out. */
import type { APIRoute } from 'astro';
import { site } from '../site.config';
import { gatheringPages } from '../lib/gathering-pages';
import { archivePages } from '../lib/layout';
import { gatherings, gatheringUrl } from '../lib/gatherings';
import { ROUTES, ROUTE_KEYS, href, type Route } from '../lib/routes';

export const GET: APIRoute = ({ site: origin }) => {
  const base = origin ?? new URL(site.url);
  const groups = new Map<string, string[]>();
  for (const k of ROUTE_KEYS) {
    const r = ROUTES[k] as Route;
    if (!r.group) continue;
    groups.set(r.group, [...(groups.get(r.group) ?? []), `- [${r.title}](${new URL(href(k), base).href}): ${r.description}`]);
  }
  for (const g of gatheringPages.filter((x) => x.data.live)) groups.get('Gatherings')?.push(`- [${g.name}](${new URL(g.path, base).href}): ${g.data.description}`);
  const body = [
    `# ${site.name}`,
    '',
    `> ${site.description}`,
    '',
    'Every page below, except the archive, is complete HTML at its own address; no JavaScript is needed to read it.',
    `The same list as data: ${new URL('/pages.json', base).href}`,
    '',
    '## Gatherings coming up',
    '',
    ...(gatherings.length ? gatherings.map((g) => `- [${g.name ?? `The Gathering ${g.place}`}](${gatheringUrl(g)}): ${g.dates}${g.venue ? `, ${g.venue}` : ''}, ${g.place}`) : ['New dates coming soon.']),
    '',
    ...[...groups].flatMap(([name, lines]) => [`## ${name}`, '', ...lines, '']),
    '## Archive',
    '',
    'Pages from past Gatherings, kept as they were: their dates, prices and contacts are out of date. They need JavaScript.',
    '',
    ...archivePages.map((p) => `- [${p.label}](${new URL(p.path, base).href})`),
    '',
  ].join('\n');
  return new Response(body, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
