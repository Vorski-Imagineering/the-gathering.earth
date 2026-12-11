@AGENTS.md

## This repository: the-gathering.earth

The Gathering's website and the work around it. It is an Imagineering project (short name
`gathering-earth`), a sub-project of The Gathering Global (`gathering-global`), whose repository
sits next to this one, at `../The Gathering Global`. The two never share commits; that project
holds only a link named `the-gathering.earth` pointing here, which its Git ignores.

## GitHub and the website

- **Repository:** https://github.com/Vorski-Imagineering/the-gathering.earth, **public**.
  Everything pushed here can be read by anyone, including `.imagineering/` and the history.
- **GitHub Pages:** serves `main` from the repository root ("deploy from a branch", no build step,
  no Actions workflow). `.nojekyll` makes GitHub serve the files as they are. A push to `main` is
  live about a minute later.
- **Address now:** https://vorski-imagineering.github.io/the-gathering.earth/. The pages carry
  `<meta name="robots" content="noindex">` while they are a draft.
- **The domain the-gathering.earth** still serves the Canva site. Its DNS is in Cloudflare
  (nameservers `amir` and `brenna.ns.cloudflare.com`). Switch it only when the person says the move
  from Canva is ready: add a `CNAME` file containing `the-gathering.earth`, point the apex and `www`
  at GitHub Pages in Cloudflare, set the custom domain in the Pages settings, enforce HTTPS and
  remove the `noindex` lines. audax.earth and coherence.tv (TheCoherenceCompany) are set up this way.
- The plan for the move and the list of Canva pages are in `Documents/website-migration/`.

## Before every push

This repository is public, and a push to `main` is live on GitHub Pages a minute later. Run the
`public-review` skill (`.claude/skills/public-review/`) before any `git push`, and push only after
a clean review and the person's yes. Contact details, finance files, buyer lists, emails, keys,
unannounced plans, and photos or logos we have no right to publish belong in The Gathering LDA
Drive (see the parent project's CLAUDE.md) or in The Gathering Global, never here.

## What lives here

The website, and everything The Gathering makes that has a look: the brand guide, logos and
icons (`brand/`), the style kit (`style/`) and the Instagram templates (`brand/instagram/`).
New web and Instagram templates go here too. The Word and spreadsheet templates stay in The
Gathering Global (`Documents/brand/`), with the team work (finance, reconciliation, members,
decisions).

## Brand

Anything with a look follows The Gathering's brand: start with `brand/README.md` (the full guide, the digital guide, the brand kit, logos and icons), then `style/README.md`.
