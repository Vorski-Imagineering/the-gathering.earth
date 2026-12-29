/* The upcoming gatherings, read from gatherings.js (the one list people edit) while the site is
   built, so the dates are in the page's own HTML, in llms.txt, in pages.json and in the Event
   data. In the browser gatherings.js draws the same list again and drops what has passed. */
import source from '../../gatherings.js?raw';
import { site } from '../site.config';
import { event } from './structured-data';

export interface Gathering { place: string; country?: string; name?: string; venue?: string; dates: string; starts?: string; ends: string; link: string }

const list = source.match(/window\.GATHERINGS\s*=\s*(\[[\s\S]*?\n\]);/);
if (!list) throw new Error('gatherings.js: the list "window.GATHERINGS = [ ... ];" was not found');
const all = new Function(`return ${list[1]}`)() as Gathering[];
for (const g of all) if (!g.place || !g.dates || !/^\d{4}-\d\d-\d\d$/.test(g.ends) || !g.link)
  throw new Error(`gatherings.js: every gathering needs place, dates, ends (YYYY-MM-DD) and link: ${JSON.stringify(g)}`);

const today = new Date().toISOString().slice(0, 10);
export const gatherings = all.filter((g) => g.ends >= today).sort((a, b) => (a.ends < b.ends ? -1 : 1));

/** The gathering's page as a full address. */
export const gatheringUrl = (g: Gathering) =>
  /^https?:/.test(g.link) ? g.link : `${site.url}${g.link.replace(/\/?$/, '/')}`;

/** schema.org Event. Needs `starts`: a day, or only a year while the dates are not set. */
export const gatheringEvent = (g: Gathering) => event({
  name: g.name ?? `The Gathering ${g.place}`,
  description: `${g.name ?? `The Gathering ${g.place}`}, ${g.dates}${g.venue ? `, at ${g.venue}` : ''}. ${site.description}`,
  startDate: g.starts!,
  ...(g.starts!.length === 10 && { endDate: g.ends }),
  url: gatheringUrl(g),
  place: { name: g.venue ?? g.place, country: g.country },
});
export const gatheringEvents = gatherings.filter((g) => g.starts).map(gatheringEvent);
export const eventsFor = (path: string) => gatherings.filter((g) => g.starts && g.link.replace(/\/?$/, '/') === path).map(gatheringEvent);
