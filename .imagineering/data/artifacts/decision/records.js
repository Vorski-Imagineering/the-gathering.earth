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
]);
