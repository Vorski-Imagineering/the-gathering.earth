/* The page registry for the pages Astro builds. One entry per page; title, description,
   canonical, share card and llms.txt derive from it. The archive pages (frozen Canva
   copies, copied into dist as they are) and the Canva addresses are not here: see
   docs/plans/url-map.md and scripts/copy-static.mjs.

   Fields: title, description (og:description too, unless `socialDescription` is set),
   socialDescription, group (heading in llms.txt), image (1200×630 under public/), imageAlt. */

export interface Route {
  title: string;
  description: string;
  socialDescription?: string;
  /** Page language when it differs from the site's. */
  lang?: string;
  /** The same page in other languages: [hreflang, route key]. Each page of a pair lists the other. */
  alternates?: [string, string][];
  group?: string;
  image?: string;
  imageAlt?: string;
}

export const ROUTES = {
  home: {
    group: 'The Gathering',
    title: 'The Gathering · Connect for action',
    description:
      'The Gathering is a co-created festival and conference that brings together companies, communities, villages, tribes and DAOs to connect for action and build ecosystems of collaboration.',
    socialDescription: 'A co-created festival and conference in nature, building ecosystems of collaboration.',
    image: '/og/home.jpg',
    imageAlt: 'Mountains at dawn above The Gathering logo: connect for action',
  },
  dna: {
    group: 'The Gathering',
    title: 'Our DNA · The Gathering',
    description:
      'The six patterns every Gathering shares: co-creation, action, nature, weaving, celebration and belonging. Why we gather, and our vision: a regenerative ecosystem of collaboration.',
    socialDescription:
      'The six interconnected patterns that make a Gathering: co-creation, action, nature, weaving, celebration and belonging.',
    image: '/og/dna.jpg',
    imageAlt: 'Mountains at dawn: the six patterns every Gathering shares',
  },
  sitemap: {
    group: 'The Gathering',
    title: 'Site map · The Gathering',
    description:
      'Every page of the-gathering.earth: The Gathering, the gatherings coming up, how to host or partner, and the pages of past Gatherings.',
  },
  podcasts: {
    group: 'The Gathering',
    title: "Podcasts · The Gathering",
    description: "The Gathering's podcasts: listen to systems change ecosystem weavers and event organisers.",
  },
  czechia: {
    group: 'Gatherings',
    title: 'The Gathering Czechia 2027 · Co-creating regenerative futures',
    description: 'Five days at Zámek Hostačov, Czechia, in 2027: camps, workshops and circles on learning, inner foundations and AI for collaboration. Join the waiting list.',
  },
  brand: {
    group: 'The Gathering',
    title: 'Brand guidelines · The Gathering',
    description: 'The Gathering’s 2025 brand guidelines: logo, colours, typography, imagery, graphics, icons, buttons and templates.',
  },
  'host-invite': {
    group: 'Get involved',
    title: 'Invitation to Host · The Gathering',
    description: 'Bring The Gathering to your region. Host a co-created gathering with a global network of regenerative communities, organisations and changemakers.',
  },
  partner: {
    group: 'Get involved',
    title: 'Partnership invitation · The Gathering',
    description: 'Partner up as a camp leader in The Gathering: an invitation to organisations working on a better future for humanity.',
  },
} satisfies Record<string, Route>;

export type RouteKey = keyof typeof ROUTES;

/** The key served at `/`. */
export const HOME: RouteKey = 'home';

/** `/<key>/` (home at `/`), plus `#section` when given. */
export const href = (key: RouteKey, section?: string): string =>
  (key === HOME ? '/' : `/${key}/`) + (section ? `#${section}` : '');

export const route = (key: RouteKey): Route => ROUTES[key];

export const ROUTE_KEYS = Object.keys(ROUTES) as RouteKey[];
