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
    // Pages retired in the move off Canva: the Mexico 2026 pages, then Portugal 2026.
    '/mexico/': '/',
    '/mexico-esp/': '/',
    '/que-es-the-gathering-mx/': '/',
    '/invitacion-camp-leaders/': '/',
    '/about-the-gathering-mx-eng-live/': '/',
    '/mexico-2026-crowdfunding/': '/',
    '/mexico-media-kit/': '/',
    '/mx-2026-artizen/': '/',
    // Drafts and templates that Canva had published by mistake.
    '/mexico-website-v3-esp-draft/': '/',
    '/partnership-camp-invitation-template/': '/',
    '/brand-agency-portfolio-website-in-white-black-sleek-monochrome-style/': '/',
    // Portugal 2026 and 2027 have their own website. The pages are kept, unpublished, in archive/portugal-2026-2027/.
    '/portugal/': 'https://gatheringoftribes.world/',
    '/portugal-pt/': 'https://gatheringoftribes.world/',
    '/portugal-camp-landing/': 'https://gatheringoftribes.world/',
    '/pt-partnership-camp-invitation-the-gathering-portugal-2027/': 'https://gatheringoftribes.world/',
    '/collaborator-webpage-portugal/': 'https://gatheringoftribes.world/',
    '/tgp27-collaborator-roles/': 'https://gatheringoftribes.world/',
    '/nft/': 'https://gatheringoftribes.world/',
    '/tgp26-crowdfunding/': 'https://gatheringoftribes.world/',
    '/tgp26-role-artist-and-media-hub-lead/': 'https://gatheringoftribes.world/',
    '/tgp26-role-camps-lead/': 'https://gatheringoftribes.world/',
    '/tgp26-role-production-lead/': 'https://gatheringoftribes.world/',
    '/tgp26-role-volunteer-coordinator-and-collaborator-weaver/': 'https://gatheringoftribes.world/',
    '/portugal-tickets/': 'https://gatheringoftribes.world/',
    '/tgp26-collaborator-roles/': 'https://gatheringoftribes.world/',
    '/partner-invitation/': '/partner/',
    '/czechia-pop-up/': '/czechia/',
    '/summit/': 'https://coherence.tv/',
  },
  // /sitemap.xml is src/pages/sitemap.xml.ts (the routes, none while the site is a draft).
});
