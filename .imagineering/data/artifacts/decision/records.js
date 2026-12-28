HOLON.data("artifacts/decision", [
{
  "id": "gathering-earth:decision/website-on-github-pages",
  "type": "decision",
  "title": "The website is a public GitHub repository served by GitHub Pages",
  "state": "agreed",
  "band": "finished",
  "body": "The Gathering's website lives in the public repository Vorski-Imagineering/the-gathering.earth, and GitHub Pages serves its main branch from the root (no build step), like audax.earth and coherence.tv. Until the move from Canva is done it shows at vorski-imagineering.github.io/the-gathering.earth with noindex, and the domain the-gathering.earth (DNS in Cloudflare) keeps serving the Canva site. Switching the domain needs Victor's say-so. Why: the website is edited as plain files with the rest of the work, and anyone can see it.",
  "files": [
    "CLAUDE.md",
    "README.md",
    "index.html"
  ],
  "runs": [],
  "evidence": null,
  "approved": null,
  "created": "2026-12-11",
  "updated": "2026-12-11",
  "by": [
    "victor-vorski"
  ],
  "decided_on": "2026-12-11"
},
{
  "id": "gathering-earth:decision/keep-the-old-canva-pages-as-mirrored-copies-in-the-website-r",
  "type": "decision",
  "title": "Keep the old Canva pages as mirrored copies in the website repository",
  "state": "agreed",
  "band": "finished",
  "body": "The historical pages are kept as exact copies of the Canva pages (HTML, Canva's scripts and files), served from this repository at their own paths, not rewritten. Rendering them to plain HTML lost fonts, layout and images in the pilot. Pictures used by several pages are kept once in /_shared/. Rewriting is only for the active pages.",
  "files": [],
  "runs": [],
  "evidence": null,
  "approved": null,
  "created": "2026-12-11",
  "updated": "2026-12-11",
  "by": [
    "victor-vorski"
  ],
  "decided_on": "2026-12-11"
},
{
  "id": "gathering-earth:decision/one-lockup-and-header-on-every-slide-in-the-official-logo-s",
  "type": "decision",
  "title": "Shared lockup and header, in a few named patterns",
  "state": "agreed",
  "band": "finished",
  "body": "The lockup (_lockup.html) and header (_header.html) are shared elements in the official logo's proportions, built from the mark, one rule and live text. They come in a few patterns that emerge as the templates are built: the standard header (the Gathering carousel) and the camp header (camp carousel: lockup further left, DATES / YEAR in the country colour, no rule). A new template uses an existing pattern or, when several templates share a new arrangement, adds a named one. We don't copy Canva's one-off hand-made variations (such as the cover's enlarged mark), and we don't force one pattern on every template. Clarified by Victor on 11 Dec: the one-header rule was meant for the follow-on slides, not for everything.",
  "files": [],
  "runs": [],
  "evidence": null,
  "approved": null,
  "created": "2026-12-11",
  "updated": "2026-12-11",
  "by": [
    "victor-vorski"
  ],
  "decided_on": "2026-12-11"
},
{
  "id": "gathering-earth:decision/the-home-page-copies-the-canva-design",
  "type": "decision",
  "title": "The home page copies the Canva design",
  "state": "agreed",
  "band": "finished",
  "body": "The home page follows the Canva design DAG6XUKe3pI: its wording word for word (typos included for now), its images, sizes and positions. The DNA section takes the look of the Figma thread's version (translucent hexagons, centred text) on the hexagon kit. Why: the live site comes from that Canva design, and the Figma DNA read better.",
  "files": [],
  "runs": [],
  "evidence": null,
  "approved": null,
  "created": "2026-12-11",
  "updated": "2026-12-11",
  "by": [
    "victor-vorski"
  ],
  "decided_on": "2026-12-11"
},
{
  "id": "gathering-earth:decision/brand-files-and-web-and-instagram-templates-live-here-office",
  "type": "decision",
  "title": "Brand files and web and Instagram templates live here; office templates stay in The Gathering Global",
  "state": "agreed",
  "band": "finished",
  "body": "The brand guide, logos, icons, the style kit and the web and Instagram templates live in this public repository, so whoever works on the brand or the website finds them in one place; new ones go here too. The Word and spreadsheet templates stay in The Gathering Global (Documents/brand/), with the team work. Because this repository is public, every push gets the public-review check, and photos of people and partner logos stay in the LDA Drive behind drive: paths.",
  "files": [],
  "runs": [],
  "evidence": null,
  "approved": null,
  "created": "2026-12-11",
  "updated": "2026-12-11",
  "by": [
    "victor-vorski"
  ],
  "decided_on": "2026-12-11"
},
{
  "id": "gathering-earth:decision/quote-slides-the-country-shows-in-the-lockup-only",
  "type": "decision",
  "title": "Quote slides: the country shows in the lockup only",
  "state": "agreed",
  "band": "finished",
  "body": "For the testimonial and quote template (global and local), the country colour goes in the lockup only (its country word under GATHERING); no country tint on the fades or elsewhere. Global shows no country word.",
  "files": [],
  "runs": [],
  "evidence": null,
  "approved": null,
  "created": "2026-12-21",
  "updated": "2026-12-21",
  "by": [
    "zainab-abbasi"
  ],
  "decided_on": "2026-12-21"
},
]);
