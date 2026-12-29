/* A page per gathering, from one facts file each: gatherings/<address>.json (how-to: gatherings/README.md).
   Only files with "live": true become pages, menu entries and listings; GATHERING_PREVIEW=1 builds the
   others too, the example included, to look at them before they are ready. */
export interface Block { title: string; text: string[] }
export interface GatheringPage {
  live: boolean; place: string; year: string; headline: [string, string]; dates: string; starts: string; ends: string;
  venue: string; venueLink?: string; country: string; description: string; lang?: string;
  button: { label: string; link: string }; inShort?: string[]; themes?: Block[];
  land: { text: string; amenities?: string; photos: [string, string][] };
  logistics?: Block[]; ticketIncludes?: string[]; ticketExcludes?: string[]; policies?: Block[];
  partners?: { name: string; logo: string; link: string }[]; team?: { name: string; photo: string; link?: string }[]; faq?: Block[];
}
const files = import.meta.glob<GatheringPage>('../../gatherings/*.json', { eager: true, import: 'default' });
const NEEDED = ['place', 'year', 'headline', 'dates', 'starts', 'ends', 'venue', 'country', 'description', 'button', 'land'] as const;

export const gatheringPages = Object.entries(files)
  .map(([file, data]) => ({ file: file.replace('../../', ''), slug: file.split('/').pop()!.replace(/^_|\.json$/g, ''), data }))
  .filter(({ data }) => data.live || (globalThis as { process?: { env: Record<string, string | undefined> } }).process?.env.GATHERING_PREVIEW === '1')
  .map((g) => {
    const say = (m: string) => { throw new Error(`${g.file}: ${m}`); };
    if (!/^[a-z0-9-]+$/.test(g.slug)) say('name the file with lower-case letters, digits and hyphens: it is the page address');
    for (const k of NEEDED) if (!g.data[k]) say(`"${k}" is missing`);
    if (!/^\d{4}(-\d\d-\d\d)?$/.test(g.data.starts)) say('"starts" is a day like 2028-06-05, or only the year');
    if (!/^\d{4}-\d\d-\d\d$/.test(g.data.ends)) say('"ends" is the last day, like 2028-06-09');
    if (g.data.live && g.data.country === 'XX') say('"country" is still the example\'s XX: use the two letters of the country');
    if (g.data.land.photos?.length !== 4) say('"land" needs exactly four photos: the hexagons are arranged for four');
    return { ...g, path: `${g.slug}/`, name: `The Gathering ${g.data.place} ${g.data.year}` };
  });
