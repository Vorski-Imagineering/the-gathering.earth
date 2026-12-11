# Point the archived pages' links at gatheringoftribes.earth (a domain we no longer hold) to our
# own archive instead.
# Usage: python3 -I fix-lapsed-links.py <site-folder> [<slug> ...]
#
# The links live in each page's design data, the JSON Canva's runtime draws the page from (inside
# index.html): "G":"<url>" for a linked element, "link":{"B":"<url>"} for linked text. Each is
# replaced by our own full address, https://the-gathering.earth/<page>/ or the site root. Not a
# relative path: Canva's runtime drops any link that is not a full http(s) address (tried "../x/",
# "/x/", "./../" and "#x": none was drawn as a link). The pages' other links to our own pages are
# full the-gathering.earth addresses too; until the domain moves they open Canva's copy. The words on the page
# (an old email address written in a sentence, say) are left as they were: it is an archive.
# A link that would point a page at itself goes to the site root. Prints every replacement;
# rerunning finds nothing left to change.
import os, re, sys

PAGES = ['2024-participants-guide', '2024-partnership-invitation', '2024-portugal',
         '2024-portugal-camp-build', '2024-portugal-choose-camp',
         '2024-portugal-es-gathering-of-tribes-2024-11-15-september-2024-portugal',
         '2024-portugal-pt-gathering-of-tribes-2024-11-15-september-2024-portugal', '2024-top',
         'archived-top-page', 'live-the-gathering-website-rebrand-2025', 'coherence-mvp',
         'project-guide-coherence-2025-mvp', 'website-coherence-2025-mvp-website',
         'connect-for-action', 'guatemala', 'guatemala-esp', 'czechia-2025-choose-camp',
         'czechia2025-coherence-studio', 'fifth-fire-pilgrimage-2025',
         'grandmother-circle-san-marcos']

def target(url, page):
    """The archived page an old gatheringoftribes.earth link belongs to, or '' for the root."""
    u = url.lower().rstrip('/')
    if page.startswith('guatemala'):
        return ''                                   # Guatemala's tickets were not the 2024 camps
    if u.endswith('invite.gatheringoftribes.earth/choose-your-camp') or '2024.gatheringoftribes.earth/camps' in u:
        return '2024-portugal-choose-camp'          # choosing a camp / ticket, and the camp pages
    if u.endswith('2024.gatheringoftribes.earth/glamping'):
        return '2024-portugal-camp-build'           # its "Camping & Glamping" section
    if u.endswith('//2024.gatheringoftribes.earth'):
        return '2024-portugal'                      # the 2024 Portugal site
    return ''                                       # the main site, /talk, /press, /join, mail

ROOT = 'https://the-gathering.earth/'
LINK = re.compile(r'("G":"|"link":\{"B":")((?:https?://|mailto:)[^"]*gatheringoftribes\.earth[^"]*)(")')

site = sys.argv[1]
total = 0
for page in sys.argv[2:] or PAGES:
    p = os.path.join(site, page, 'index.html')
    html = open(p, encoding='utf-8').read()
    done = []
    def swap(m):
        t = target(m.group(2), page)
        new = ROOT + (t + '/' if t and t != page else '')
        done.append((m.group(2), new))
        return m.group(1) + new + m.group(3)
    html2 = LINK.sub(swap, html)
    if html2 != html:
        open(p, 'w', encoding='utf-8').write(html2)
    for old, new in done:
        print(f'{page}\t{old}\t{new}')
    total += len(done)
print(f'{total} links replaced')
