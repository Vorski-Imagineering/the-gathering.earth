# Exit Canva: the quest plan for METIS

The plan for the METIS quest **Exit Canva**: its missions and actions, each with who does it,
its description and the prompt to paste into Claude Code to do it, and the skills the prompts use.
The work itself happens here, in the website repository. **METIS holds the work** (who, what,
when, done or not): https://app.the-gathering.earth/the-gathering-global/quests/. This file is the
plan it was made from and keeps the prompts in one place.

- **In METIS since 11 Dec 2026:** quest Exit Canva (2557), https://app.the-gathering.earth/the-gathering-global/quests/?open=quest:2557, with missions Website off
  Canva (2562) and LinkedIn off Canva (2589). The Instagram mission is 2490 in the quest Closing
  2026 (METIS can't move a mission between quests). If you change an action here, change it in
  METIS too: METIS is what people follow.
- Drafted: 2026-12-11 (Victor Vorski, with Claude). Moved here from The Gathering Global the same
  day, so the whole team can read it.
- **Deadline:** the website and the templates we still use are done by **Friday 18 December
  2026**, so we can decide before **27 December** whether to quit Canva.
- METIS words: a **quest** is held by an organisation; its **missions** are its parts; the work
  is **actions**, each with one person responsible and a due date. Every action's follow-up date
  is on or before 18 December.
- Documents the actions point to, all in the website repository:
  - Website plan: `Documents/website-migration/README.md` (inventory: `inventory.csv`)
  - Test plan: `Documents/website-migration/test-plan.md` (problems go in `test-results.md`)
  - Template checklist: `Documents/instagram-templates/README.md`
  - Brand: `brand/README.md` and `style/README.md`

## How to use the prompts

Open Claude Code in your copy of the website repository (`the-gathering.earth`), start a new
session for each action, and paste the action's prompt. Each prompt names the skill to use. Every
session ends the same way, so it is not repeated in each prompt: Claude ticks the box in the
document the action points to, commits, runs the `public-review` skill before any push, and asks
you before pushing. Then mark the action Done in METIS.

## Skills

### Already there

In the website repository, `.claude/skills/`:

| Skill | What it does |
|---|---|
| `canva-images` | Gets images out of Canva at full size into the LDA Drive: a folder, a search, a live page's images, the full catalogue |
| `canva-to-template` | Onboards a Canva design (post, carousel, story) as an HTML template in `brand/instagram/`, matched side by side |
| `instagram-post` | Makes an Instagram post or carousel from the templates, rendered to PNG |
| `hexagons` | The brand's hexagons on pages and templates, done right |
| `remove-background` | Cuts a person or object out of a photo, on this computer |
| `public-review` | Checks what a push would publish before it goes to GitHub |
| `rebuild-page` | **Takes a person through rebuilding one Canva page** as our own page, step by step: choose the page and claim it, look at Canva together and agree the sections (what's out of date, typos), copy Canva's words and positions exactly, use the images in `images/pages/`, build it with the shared layout, compare side by side with `scripts/compare-page.py` until the person says it matches, record the test plan's parts A and B, commit and push on their yes. Built 11 Dec 2026 |

From the Imagineering plugin: `my-part` (what's waiting on me), `check-in`, `wrap-up`.

### To build

Four new skills and two extensions (`rebuild-page`, the one Wasay uses most, is already built). Each is built from what this migration has already worked
out (the home page rebuild, the mirror scripts, the test plan), so the work is written down
once and the next person doesn't have to work it out again. All but one stay useful after the
migration.

| Skill | What it does | During the migration | Afterwards |
|---|---|---|---|
| `site-page` | Add or change a page of our site: the shared layout markers, its line in `_layout/site.json`, the build, the brand, the facts in text, JSON-LD, `llms.txt` and `sitemap.xml`, the site checker | Every rebuilt page, the agent-readable site | Every change to the website: the answer to "who edits the site day to day" |
| `test-page` | Walk someone through the test plan for one page (A automated, B side by side, C devices), record each problem in `test-results.md`, and build the site checker on first use | Every page before the switch | Every page change before it goes live |
| `archive-page` | Freeze a page as it is into the archive: `mirror.py`, relative paths, de-duplication, photo shrinking, the banner, the site map's Archive list | The `decide` pages that become archive (Mexico 2026 and others) | Every past gathering's page, when its event is over |
| `gathering-page` | Make the page for a new gathering or camp from the country-page template: country colour, lockup, dates, place, tickets, Event data | The country-page template's how-to | Every new gathering: replaces Canva's two website templates |
| `canva-images`, extended | Also download whole designs as a backup (PDF and PNG of each page) | The Canva backup | Before any Canva design is retired |
| `canva-to-template` and `instagram-post`, extended | Any size (3:4, 9:16, 16:9, LinkedIn banner, cover and event sizes) and PDF carousels for LinkedIn | Missions 2 and 3 | Every social template and post |

The only one-off is the domain switch; the repository's `CLAUDE.md` and the test plan's
go/no-go already cover it.

## Quest: Exit Canva

- **Held by:** The Gathering Global (METIS 1729). **Stage:** Active. **Responsible:** Victor.
- **Team:** Victor Vorski, Abdul Wasay Farooqui (METIS 54), Zainab Abbasi (METIS 744).
- **Description:** Move everything The Gathering keeps in Canva into things we own. The website
  the-gathering.earth moves to our own repository on GitHub Pages at the same address, with
  every URL kept and the old pages kept as an archive. Our Instagram and LinkedIn templates are
  rebuilt as our own HTML templates in the brand. When the missions are done, we decide what to
  do with Canva itself.
- **Done when:** the domain serves our site, every template we still use is rebuilt and in use,
  and the Canva decision is made.

### Actions in the quest

**Build the skills for the migration** · Victor
Build the four new skills and the two extensions in "Skills" above, in the website repository's
`.claude/skills/`, first `site-page` and `test-page` (`rebuild-page` is built already), then `archive-page` and the `canva-images` extension, then `gathering-page` and
the template extensions when those missions reach them. Done when each skill has been used once
for real and fixed after.
> **Prompt:** In the-gathering.earth, read `Documents/website-migration/README.md`, `test-plan.md`
> and the "Skills" section of `Documents/exit-canva/README.md`. Using the `skill-creator` skill, build the `<skill>` skill in
> `.claude/skills/<skill>/`, from what this repository already does (the home page, the scripts,
> the learned notes). Keep it short, point to the scripts instead of repeating them, and try it on
> one real case before you call it done.

**Download a backup of every Canva design in the inventory** · Wasay
Before anything is unpublished, download each design listed in the website inventory (design IDs
in `inventory.csv`) from Canva as a PDF and a PNG of each page, into the LDA Drive under
`Website/Canva backups/`. Done when every row with a design ID has its files.
> **Prompt:** Use the `canva-images` skill (its design backup part) to download a backup of every
> Canva design in `Documents/website-migration/inventory.csv` that has a design ID, as a PDF and a
> PNG of each page, into the LDA Drive under `Website/Canva backups/`, one folder per page path.
> Then list any design you couldn't download and why.

**Back up the archive mirror and the Canva originals to MEGA, and sort out the site's images** · Victor
The full mirror of the old site (`~/Holons/The Gathering/website-archive/`, 1.7 GB) and the
original uploads behind the website's images go to MEGA for reference, not for serving. Check
there is room in the MEGA account first. With it, sort out the images the repository still
carries: about 570 MB of the 626 MB served is the archive (`_shared/` 166 MB, then the old Canva
copies), and Git history still holds the 410 MB of PNGs replaced by WebP, so a fresh clone is
about 850 MB. The option on the table: move the archive into its own repository (served at
`archive.the-gathering.earth`, with a small redirect page at each old path here) and rewrite this
repository's history without the archive and the old PNGs, so a clone is about 60 MB. That needs
everyone to clone again and the other sessions to stop pushing while it's done, so it waits until
Wasay and Zainab are at a pause; until then the repository stays as it is for their work. Done
when both are in MEGA with sizes checked, and the archive and image question is decided and done.
> **Prompt:** Check the free space on the MEGA remote (`rclone about VictorsMega:`) and tell me.
> On my yes, copy `~/Holons/The Gathering/website-archive/` to `VictorsMega:The Gathering/Website
> archive mirror/` and check it with `rclone check`. Then tell me how we'll get the Canva originals
> (see the `canva-images` skill and the findings in the website plan's Log). Then size the
> repository's images and history again, and lay out moving the archive into its own repository
> and slimming this one's history: what moves, what redirects, how long, and who must clone again.
> Do nothing to the repository until I say so and Wasay and Zainab have pushed their work.

**Decide whether we still need Canva, and on which plan** · Victor
Once the missions are done: see who still uses Canva and for what, then cancel, downgrade or keep
it. Done when the decision is recorded.
> **Prompt:** Read the Exit Canva plan and the website and template checklists, and tell me what
> still lives in Canva and who uses it (the Canva connector lists recent designs and who edits
> them). Then help me decide: cancel, downgrade or keep. Record the decision in The Gathering
> Global with `python3 .imagineering/holon`.

### Mission 1: Website off Canva

- **Lead:** Wasay, building with Claude.
- **Description:** Move the-gathering.earth from Canva to our own site, at the same address, with
  every URL kept. Rewrite the 10 pages we still use in the brand, keep the 20 old pages as an
  archive, and switch the domain once every page passes the test plan.
- **Done when:** the domain serves our site, every active page is signed off, and no old URL
  breaks.

**Answer the team questions and settle the undecided pages** · Wasay, with Victor
Answer the 9 "Questions for the team" in the website plan (Mexico 2026, the Portugal 2026 pages,
the glamping guide, which pages stay public, the Portugal 2027 helpers, `/summit`, editing,
templates for local gatherings) and choose for each of the 24 `decide` rows in the inventory:
rewrite, archive, redirect or drop. Done when no row is left on `decide`.
> **Prompt:** Open `Documents/website-migration/README.md` and `inventory.csv`. Take me through
> the "Questions for the team" one at a time, then each row marked `decide`: show me the live page
> (https://the-gathering.earth/<path>) and ask me rewrite, archive, redirect or drop. Write my
> answers into the README and the inventory, and list the questions only Victor can answer.

**Finish the archive of the old pages** · Wasay
On the 20 archived pages: re-encode the big photos so the site fits GitHub Pages, point the links
to the lapsed gatheringoftribes.earth at our own archive, restore or redirect the six pages that
only survive on the Wayback Machine, and add the small archive banner linking to the home page.
Website plan, step 2. Done when every archived page renders as before with its banner and the
site is under 1 GB. *(Started 11 Dec 2026: an agent is doing it; Wasay checks the result.)*
> **Prompt:** Use the `archive-page` skill to check the archive: open every page in the site map's
> Archive list on the preview and tell me any page that looks broken, has no archive banner, or
> links to gatheringoftribes.earth. Check the six old paths (`/choose-camp`, `/gatherers-guide`,
> `/es`, `/pt`, `/eternalforest`, `/regenaissancecamp`) each land somewhere sensible. Report the
> site's size.

**Finish the home page, and choose the Canva or Figma version** · Victor
Check the programme and host sections side by side with the Canva design, decide whether to fix
the typos copied from Canva, check the phone layout, and choose between the Canva copy
(`index.html`) and the Figma version (`home-figma.html`). Done when the home page passes the test
plan and Victor signs it off.
> **Prompt:** Use the `rebuild-page` skill on the home page (Canva design `DAG6XUKe3pI`), from
> its step 5: show me the programme and host sections side by side with Canva, list the typos copied from
> Canva for me to accept or fix, show me the phone layout, and show me `index.html` and
> `home-figma.html` next to each other so I can choose.

**Rebuild /dna** · Wasay
Rewrite the Canva page "The Gathering DNA" (design `DAG7yaNu_FI`) as our own page in the brand,
with the shared header and footer, its words word for word and its images from
`images/pages/dna/`. Done when it passes the test plan.
> **Prompt:** Use the `rebuild-page` skill to take me through rebuilding `/dna` (Canva design
> `DAG7yaNu_FI`). I'll check each step with you.

**Rebuild /host-invite** · Wasay
As /dna, for "The Gathering's Invitation To Host" (design `DAG7BPsSLDE`, images in
`images/pages/host-invite/`). This is the page the header's "Invitation to host" button opens.
> **Prompt:** Use the `rebuild-page` skill to take me through rebuilding `/host-invite` (Canva design
> `DAG7BPsSLDE`). I'll check each step with you.

**Rebuild /partner** · Wasay
As /dna, for "Partnership Invitation The Gathering" (design `DAGiK1i3VOc`, images in
`images/pages/partner/`).
> **Prompt:** Use the `rebuild-page` skill to take me through rebuilding `/partner` (Canva design
> `DAGiK1i3VOc`). I'll check each step with you.

**Rebuild /podcasts** · Wasay
As /dna, for "The Gathering's Podcasts" (design `DAGlh5h-iX8`, images in
`images/pages/podcasts/`).
> **Prompt:** Use the `rebuild-page` skill to take me through rebuilding `/podcasts` (Canva design
> `DAGlh5h-iX8`). I'll check each step with you.

**Rebuild /czechia** · Wasay
As /dna, for "The Gathering Czechia 2027" (design `DAHA7GORzVg`, images in
`images/pages/czechia/`), in Czechia's country colour. It becomes one of the models for the
country-page template.
> **Prompt:** Use the `rebuild-page` skill to take me through rebuilding `/czechia` (Canva design
> `DAHA7GORzVg`), in Czechia's country colour and lockup, with its Event data. I'll check each step with you.

**Rebuild /portugal and /portugal-pt** · Wasay
As /dna, for "The Gathering Portugal" (design `DAG8UhP5DDQ`) and its Portuguese twin (design
`DAHD2caQ6qk`), images in `images/pages/portugal/` and `images/pages/portugal-pt/`, in Portugal's
colour, with the two languages linked to each other. Dates: 10 to 16 May 2027.
> **Prompt:** Use the `rebuild-page` skill to take me through rebuilding `/portugal` (Canva design
> `DAG8UhP5DDQ`) and then `/portugal-pt` (`DAHD2caQ6qk`), in Portugal's country colour and
> lockup, with the two languages linked to each other (a language switch and `hreflang`) and
> the Event data. I'll check each step with you.

**Rebuild /brand** · Wasay
Only once the team has decided the page stays public (question 4). The repository's `brand/`
folder already uses that path for the brand kit, so decide which one lives at `/brand` first.
> **Prompt:** The team decided `/brand` is <public / not public>. If public: the `brand/` folder
> already answers at `/brand/`, so propose how the page and the brand kit share that path, and on
> my yes use the `rebuild-page` skill to take me through rebuilding it (Canva design
> `DAG4ku4VJ9I`). If not public: make `/brand` redirect where the team
> said, with the `site-page` skill.

**Build the shared header, menu and footer, and /sitemap as real links** · Wasay · *done*
Done 11 Dec 2026: `_layout/site.json` holds the menu, footer links and site map;
`scripts/build-layout.py` writes them into every page; `/sitemap/` lists every page in plain
links. Every new page gets the markers and a line in `site.json`.
> **Prompt (to change the menu later):** Use the `site-page` skill to <add / rename / remove> the
> menu link <label> → `/<path>/`. Change `_layout/site.json`, run `python3
> scripts/build-layout.py`, and show me the header on desktop and phone.

**Make the country-page template for local gatherings** · Wasay
Canva has two website templates that local gatherings copy to make their own page. Make our own
from the rebuilt /czechia and /portugal: a page any new gathering or camp can copy and fill in,
with a short how-to. Depends on the answer to question 9. Done when a new gathering's page can
be made from it without help.
> **Prompt:** Compare the rebuilt `/czechia` and `/portugal` pages and the two Canva website
> templates ("Local Gathering Website Template" and "CAMP ONBOARDING - The Gathering Website
> Template"; find them with the Canva connector). Make one country-page template from what they
> share, with the country's colour, lockup, dates, place and tickets as the fields to fill in.
> Then help Victor build the `gathering-page` skill around it, and try it by making a test page for
> an imaginary gathering (not published).

**Make the site easy for agents to read** · Wasay
So any agent (and search engine) can understand the site and find every fact: an `llms.txt` at the
root (what The Gathering is, every page with one line, where the facts are), schema.org JSON-LD
on each page (Organization on the home page, an Event for each gathering with dates, place and
tickets), `sitemap.xml` and `pages.json` made from `site.json`, and every fact (dates, places,
prices, how to take part, contacts) in the page's text, never only inside an image. Done when
test plan check A10 passes on every page.
> **Prompt:** Use the `site-page` skill to make the site easy for agents to read: generate
> `llms.txt`, `sitemap.xml` and `pages.json` from `_layout/site.json` in `scripts/build-layout.py`,
> add Organization JSON-LD to the home page and Event JSON-LD to each gathering page, and list
> every fact that is only inside an image so I can put it in text. Then ask a fresh agent, given
> only the preview address, five questions about The Gathering (when is Portugal 2027, how do I
> host, …) and show me what it found and missed.

**Write the site checker** · Wasay
`scripts/check-site.py`: the automated checks in part A of the test plan (every page and old path
answers, no broken links or files, nothing loads from Canva, alt text, page weight, the shared
layout, agent readability). Runs before every push. Done when it runs on the preview and the
local copy and reports what fails.
> **Prompt:** Use the `test-page` skill to write `scripts/check-site.py`, the automated checks in
> part A of `Documents/website-migration/test-plan.md`. Standard library only, run against a local
> server or the preview address, one line per problem. Run it on the whole site now and show me
> what fails.

**Check each rebuilt page side by side with Canva** · Wasay
Part B of the test plan, for every rebuilt page: the live Canva page and ours open next to each
other at desktop width, section by section, top to bottom. Check the words are the same word for
word, the same images are in the same place and cropped the same way (and no Canva stock image),
every link and button goes where Canva's goes, the look follows the brand, and nothing out of
date (past dates, old prices, old contacts). Write each problem in `test-results.md` under the
page, marked *must fix* or *later*. Done when every page has been checked and has no *must fix*
left open.
> **Prompt:** (Part B is done inside every rebuild by the `rebuild-page` skill. For a page rebuilt
> earlier, or after a change:) Use the `test-page` skill for part B on `/<page>`: open the live Canva page
> (https://the-gathering.earth/<page>) and our preview next to each other at desktop width, and
> take me through them section by section. Compare the words for me and point out every
> difference; I'll look at the images, links and look. Record each problem I confirm in
> `test-results.md`, marked must fix or later, and update the page's row in the test plan.

**Test each page on a phone, tablet and laptop** · Zainab
Part C of the test plan, as each page is built: a real phone (Safari or Chrome), a tablet or a
narrowed window, and a laptop (Chrome, and Safari or Firefox). Check it loads quickly, nothing
spills off the side, text reads without zooming, photos and hexagons sit right, the menu and
every button work, and the Portuguese page is Portuguese throughout. Write each problem in
`test-results.md` with the device and browser; screenshots go in the LDA Drive
(`Website/test screenshots/`). Done when every page has been tested.
> **Prompt:** Use the `test-page` skill for part C on `/<page>`. Give me the preview link to open
> on my phone and laptop, and the list of checks. I'll tell you what I see on each device; record
> each problem in `test-results.md` with the device and browser, marked must fix or later, and
> update the page's row in the test plan.

**Set up redirects so every old URL keeps working** · Wasay
`/path` and `/path/` both work; redirect pages for the broken links (`/choose-camp`,
`/partner-invitation`, `/portugal-tickets`, `/tgp26-collaborator-roles` →
`/tgp27-collaborator-roles`) and for every page the team retires. Done when the site checker finds
every path in the inventory and every link on the old site answering.
> **Prompt:** Use the `site-page` skill to make every old URL work: a redirect page for each
> broken link in the website plan and each inventory row marked redirect or drop, each to where the
> inventory says. Then run `scripts/check-site.py` over every path in the inventory and every link
> found on the old site, and show me anything that doesn't answer.

**Switch the domain to our site** · Victor
In the Vorski.com Cloudflare account: after the go/no-go in the test plan, lower the TTL a day
ahead, add the `CNAME` file, point the apex and `www` at GitHub Pages, set the custom domain and
HTTPS in the Pages settings, and remove the `noindex` lines. Write down the Canva records first so
we can switch back. Done when https://the-gathering.earth/ serves our site with a valid
certificate and the after-switch checks pass.
> **Prompt:** Take me through the go/no-go in `Documents/website-migration/test-plan.md` and tell
> me what isn't ready. If everything is: write down the current DNS records for
> the-gathering.earth, then walk me through the switch in `CLAUDE.md` step by step (I make the
> Cloudflare and GitHub changes), and run the after-switch checks.

**Submit the sitemap and watch for 404s for two weeks** · Wasay
After the switch: submit `sitemap.xml` in Google Search Console and check the 404s twice a week
for two weeks, fixing or redirecting each one. Done after two clean weeks.
> **Prompt:** It's <date>, <n> days after the switch. Help me read the 404s in Google Search
> Console (I'll paste them or show you), and for each one use the `site-page` skill to add a
> redirect or fix the link. Note today's check in the website plan's Log.

**Unpublish the Canva site** · Wasay
A month after the switch, with nothing pointing back at Canva: unpublish the Canva pages (keep the
designs). Done when no page is published on Canva's domain settings for the-gathering.earth.
> **Prompt:** Check nothing on our site, our social profiles or our emails still links to a Canva
> address (my.canva.site, canva.com/design). Then give me the list of Canva designs published on
> the-gathering.earth, from the inventory, to unpublish one by one in Canva, keeping the designs.

### Mission 2: Instagram templates off Canva

- **Already in METIS:** mission 2490, "Move from Canva to Claude", in the quest Closing 2026, led
  by Zainab, with three actions: *Make a plan for this mission* (Zainab; this plan answers it),
  *Set up initial template* (Victor; templates 1 and 2) and *Audit last 6 months posts* (Zainab;
  the post types). Renamed "Instagram templates off Canva" on 11 Dec 2026 and kept in Closing 2026,
  because METIS can't move a mission between quests; *Make a plan* is Done, and the rest below
  were added to it.
- **Lead:** Zainab (as in METIS), with Victor building.
- **Description:** Rebuild the 15 "For METIS" Canva post templates as our own HTML templates in
  `brand/instagram/`, matched to Canva side by side, so posts fill in from data we already have.
  The step-by-step list for each template is in the template checklist.
- **Done when:** every post type we keep has a template that matches Canva, and a real post has
  been made from each.

**Get sign-off that templates 1 and 2 match Canva** · Wasay *(in METIS as "Set up initial template", Victor)*
Look at the side-by-side of the Gathering announcement carousel and the camp announcement carousel
with their Canva originals, and say whether they match (the lockup and header differ on purpose).
Done when both are signed off and a real post has been made from each.
> **Prompt:** Use the `canva-to-template` skill to show me templates 1 and 2 (the Gathering and
> camp announcement carousels) side by side with their Canva originals, slide by slide. Record
> what I say matches or needs fixing in `Documents/instagram-templates/README.md`.

**Make render.py render every size** · Victor
Today it only renders 1080 × 1350. Take the size from the template: 3:4 (1080 × 1440), 9:16
(1080 × 1920) and 16:9 (1920 × 1080). Done when a template of each size renders.
> **Prompt:** Using the `instagram-post` skill, make `brand/instagram/render.py` take each
> template's size from the template (3:4, 9:16, 16:9 and the LinkedIn sizes) instead of always
> 1080 × 1350, add a PDF output for carousels, update the skill and the README, and render one
> example of each size.

**Agree which post types we keep** · Zainab, with Wasay and Victor *(in METIS as "Audit last 6 months posts")*
Our lists don't match: the Drive list of 12 is the newest, and the tracking sheet leaves out the
6-post grid and the local reel cover. Agree one list, so we only rebuild what we use. Done when
the template checklist shows the agreed list.
> **Prompt:** Compare the post types in `Documents/instagram-templates/README.md` with "Types of
> Social Media Posts" (METIS-pub corpus, or the Drive list) and the tracking sheet, and show me
> where they differ. I'll choose; write the agreed list into the checklist and mark the templates
> we drop.

**Rebuild template N: <name>** (one action for each of templates 3–15) · whoever takes it
Take the template by putting your name in its row of the checklist, then follow "Each template,
step by step": agree the fields, read Canva's geometry, export the images, build it on the shared
pieces, make the example posts, show the side-by-side and get it matched, and make one real post.
Zainab starts with 7 (single photo) and 10 (question card). Done when the person who asked for it
says it matches and one real post is made.
> **Prompt:** Use the `canva-to-template` skill to onboard template <N>, "<name>" (Canva design
> `<id>`, in `Documents/instagram-templates/README.md`). Put my name on it in the checklist, then
> follow its step-by-step list: agree the fields with me first, and show me the side-by-side with
> Canva before you call it done. Use `canva-images` for its images and `remove-background` for any
> cut-out.

**Add the missing country renders and location symbols** · Victor
Only Guatemala's location render is in `brand/instagram/assets/renders/`; find the others, and the
location symbols (Incas, Aztecs, Ndebele), in the brand kit or Canva. Done when every country in
`countries.json` has both.
> **Prompt:** Use the `canva-images` skill to find the location renders and location symbols for
> every country in `brand/instagram/countries.json` (search Canva for "render", "location" and each
> country). Export them at full size, add them to `brand/instagram/assets/`, and tell me which are
> still missing.

**Check Canva's Brand Kit for anything not yet in brand/** · Wasay
Go through Canva's Brand Kit (logos, colours, fonts, graphics) and list anything missing from
`brand/`. Done when the list is in the checklist and the missing files are exported.
> **Prompt:** Use the Canva connector to list what's in our Canva Brand Kit (logos, colours, fonts,
> graphics) and compare it with `brand/` and `style/`. Show me what's missing, and on my yes use
> the `canva-images` skill to export it.

**Decide whether the templates move into METIS** · Victor
METIS renders single cards today; carousels and posts made from data are new. Decide, and if yes
draft the request to the developers for Victor to approve before it is filed. Done when decided.
> **Prompt:** Read "Merging with METIS" in `brand/instagram/README.md` and tell me what moving the
> templates into METIS would take. If I say yes, draft the request to the METIS developers for me
> to approve; don't file it.

**Clean up Canva** · Victor
Trash the scratch export design and the four prep leftovers named in the checklist, and archive
the Canva originals of each template we have rebuilt. Done when the checklist's clean-up is ticked.
> **Prompt:** Show me the Canva designs listed under "Cleaning up Canva" in
> `Documents/instagram-templates/README.md`, and which originals we've rebuilt. I'll trash and
> archive them in Canva myself; tick each one I confirm.

### Mission 3: LinkedIn off Canva

- **Lead:** Wasay.
- **Description:** Rebuild the LinkedIn designs we still make in Canva as our own templates in
  `brand/`, and make LinkedIn posts from the Instagram templates. In Canva today: the company
  banner and logo (ReBrand 2025), event covers for each gathering (USA, Portugal, Mexico,
  Guatemala, Pakistan), team profile covers, an article cover, and some LinkedIn carousels.
- **Done when:** the company page and the 2027 events use covers from our templates.

**List the LinkedIn designs we still use** · Wasay
Go through the LinkedIn designs in Canva and mark each keep or drop, with its size. Done when the
list is in the template checklist.
> **Prompt:** Search Canva for our LinkedIn designs (company banner, logo, event covers, profile
> covers, article cover, carousels) and list them with their size and when they were last changed.
> I'll mark each keep or drop; add a LinkedIn section with the kept ones to
> `Documents/instagram-templates/README.md`.

**Build the LinkedIn templates** · Zainab, with Victor
As HTML templates rendered to PNG, like the Instagram ones: company banner (1128 × 191), event
cover in each country's colour (1920 × 1080), profile cover (1584 × 396) and article cover.
Matched to Canva side by side. Done when each kept design has a template.
> **Prompt:** Use the `canva-to-template` skill to onboard the LinkedIn <banner / event cover /
> profile cover / article cover> (Canva design `<id>`) as a template in `brand/`, at its LinkedIn
> size, with the country's colour as a field for event covers. Show me the side-by-side with Canva
> before you call it done.

**Make LinkedIn posts and carousels from the Instagram templates** · Victor
4:5 posts work on LinkedIn as they are; a carousel uploads as a PDF. Done when one Instagram
carousel has been posted on LinkedIn as a PDF.
> **Prompt:** Use the `instagram-post` skill to make <post> as a LinkedIn carousel: render it and
> join the slides into one PDF for LinkedIn's document upload.

**Put the new banner and event covers on LinkedIn** · Wasay
Update the company page's banner and logo, and the 2027 events' covers, from the new templates.
Done when they are live.
> **Prompt:** Render the LinkedIn company banner and the event cover for each 2027 gathering from
> our templates, and give me the files and where each goes on LinkedIn. I'll upload them.

## How it goes into METIS

Through METIS's API, with the METIS-pub client (`scripts/metis_api.py`), on Victor's yes:

Done on 11 Dec 2026, from a script holding this plan as data; the follow-up dates are all by
18 December. How it was done:

1. Create the quest under The Gathering Global (`POST /api/v1/holons`, class `quest`, step
   `active`).
2. Add Wasay and Zainab to its team (`memberships:bulk-add`). Their actions can only be theirs
   once they are on the team; anyone without a METIS login yet keeps Victor as responsible until
   they sign up.
3. Create the three missions, then the actions (`POST /api/v1/actions`), each with its person, its
   description and its prompt (the prompt at the end of the description, so whoever opens the
   action in METIS can copy it). The header and footer action goes in as Done.
4. The two 2027 missions go in a separate quest, 2027 Launch, kept in The Gathering Global.
5. From a script holding this plan as data, so it can run again safely (METIS refuses
   duplicates), writing the METIS ids back here.
