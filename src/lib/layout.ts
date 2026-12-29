/* The shared header, footer and site map, from _layout/site.json (one file for the menu,
   the footer links and the site map). Links are relative to the page, like the old
   hand-written pages, so the site works at the domain and under a sub-path alike. */
import data from '../../_layout/site.json';

import { gatheringPages } from './gathering-pages';

export interface PageLink { label: string; path: string; about?: string }
export interface Group { title: string; about?: string; inFooter?: boolean; pages: PageLink[] }
export interface Social { label: string; icon: string; url: string; wide?: boolean }

export const layout = data as unknown as {
  cta: { label: string; path: string };
  menu: PageLink[];
  groups: Group[];
  social: Social[];
};

// The gatherings with a facts file (gatherings/) join the Gatherings column by themselves.
const column = layout.groups.find((g) => g.title === 'Gatherings');
for (const g of gatheringPages) if (g.data.live && column && !column.pages.some((p) => p.path === g.path))
  column.pages.push({ label: `${g.data.place} ${g.data.year}`, path: g.path, about: `${g.name}, ${g.data.dates}.` });

/** `here` is the page's own path from the site root ("" for home, "dna/"). */
export const rootOf = (here: string) => '../'.repeat(here.split('/').length - 1);

/** A link target relative to the page. */
export const rel = (here: string, path: string) => rootOf(here) + path || './';

/* Pages this site has: the ones Astro builds, and the archive (frozen Canva pages copied into
   dist by scripts/copy-static.mjs). Every other address in site.json is a page that is still
   on Canva and has not been rebuilt here (portugal/, czechia/, podcasts/, ...). Until it is,
   its link points at the full address on the domain, so it keeps working while Canva serves
   that domain and shows up as the gap it is in docs/plans/url-map.md. When a page is built,
   add it to BUILT_PAGES and the link becomes relative again. */
export const BUILT_PAGES = ['', 'dna/', 'sitemap/', 'podcasts/', 'host-invite/', 'partner/', 'brand/', 'czechia/', ...gatheringPages.map((g) => g.path)];
export const archivePages = layout.groups.filter((g) => g.title === 'Archive').flatMap((g) => g.pages);
const archive = new Set(layout.groups.filter((g) => g.title === 'Archive').flatMap((g) => g.pages.map((p) => p.path)));
/** Portugal has its own website: every Portugal link goes there. A full address is used as it is. */
export const isExternal = (path: string) => /^https?:/.test(path);
export const isBuilt = (path: string) => BUILT_PAGES.includes(path) || archive.has(path);

import { site } from '../site.config';
/** The href for a menu or footer link on the page at `here`. */
export const linkTo = (here: string, path: string) =>
  isExternal(path) ? path : isBuilt(path) ? rootOf(here) + path || './' : `${site.url}/${path}`;
