// @ts-check
import { defineConfig } from 'astro/config';
import { site } from './src/site.config.ts';

// Static output, one folder per page (/dna/ -> dna/index.html), every internal URL ends in a
// slash. GitHub Pages serves dna/index.html at /dna/ and redirects /dna to it.
//
// Sub-path preview: before the domain moves, the site can be shown at
// https://vorski-imagineering.github.io/the-gathering.earth/ by building with
// BASE_PATH=/the-gathering.earth (and SITE_URL=https://vorski-imagineering.github.io).
// Links in the pages are relative to the page, so only Astro's own assets need the base.
export default defineConfig({
  site: process.env.SITE_URL || site.url,
  base: process.env.BASE_PATH || '/',
  output: 'static',
  trailingSlash: 'always',
  build: { format: 'directory' },
  // Moved pages: Astro writes a noindex meta-refresh page with a canonical to the target.
  // GitHub Pages has no server redirects. These are the stubs the old site had at the root
  // (they pointed at the archived copies of pages that were once published on Canva).
  redirects: {
    '/es/': '/2024-portugal-es-gathering-of-tribes-2024-11-15-september-2024-portugal/',
    '/pt/': '/2024-portugal-pt-gathering-of-tribes-2024-11-15-september-2024-portugal/',
    '/choose-camp/': '/2024-portugal-choose-camp/',
    '/eternalforest/': '/2024-portugal-choose-camp/',
    '/regenaissancecamp/': '/2024-portugal-choose-camp/',
    '/gatherers-guide/': '/2024-participants-guide/',
  },
  // /sitemap.xml is src/pages/sitemap.xml.ts (the routes, none while the site is a draft).
});
