/* The one place for facts about this site. Everything else (head, JSON-LD, robots.txt,
   llms.txt) reads from here. The look is not here: it comes from brand/tokens.json
   (generated from style/tokens/*.css by scripts/css-to-tokens.py) and from the site's own
   stylesheets (style/, layout.css, site.css), which the layout imports as they are. The
   header, menu, footer and site map come from _layout/site.json. */

export const site = {
  /** Production origin, no trailing slash. The build uses SITE_URL from the environment
      when it is set (the shared workflows set it), else this. */
  url: 'https://the-gathering.earth',
  name: 'The Gathering',
  description:
    'The Gathering is a co-created festival and conference that brings together companies, communities, villages, tribes and DAOs to connect for action and build ecosystems of collaboration.',
  lang: 'en',
  locale: 'en_US',
  /** 1200×630 share card under public/. */
  defaultImage: '/og/home.jpg',
  defaultImageAlt: 'Mountains at dawn above The Gathering logo: connect for action',
  logo: '/logo.svg',
  favicon: '/favicon.svg',
  organization: {
    name: 'The Gathering',
    sameAs: [
      'https://www.linkedin.com/company/the-gathering-earth/',
      'https://www.youtube.com/@thegatheringearth',
      'https://www.facebook.com/thegathering.earth',
      'https://x.com/gathering_earth',
      'https://www.instagram.com/thegathering.earth/',
    ] as string[],
  },
  /** Draft: every page carries `<meta name="robots" content="noindex">` and is left out of
      the sitemap. Set to false in the same change that moves the domain from Canva (see
      docs/astro-migration-status.md). */
  draft: false,
  /** robots.txt policy. 'open' allows every crawler. While `draft` is true the pages' own
      noindex keeps them out of search results; robots.txt must stay open so crawlers can see it. */
  robots: 'open' as 'open' | 'closed',
  /** Old hash-routed links to forward on the home page. None: the Canva site had real paths. */
  hashForward: {} as Record<string, string>,
} as const;

export type Site = typeof site;
