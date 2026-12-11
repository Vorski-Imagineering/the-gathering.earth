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

This repository is public. Before any `git push`, look at what would go
(`git log origin/main..` and `git diff origin/main --stat`) for anything private: contact details,
finance files, buyer lists, emails, keys. Those belong in The Gathering LDA Drive (see the parent
project's CLAUDE.md), never here. Push only after that check and the person's yes. The parent
project's `privacy-review` skill (`../The Gathering Global/.claude/skills/privacy-review/`) does this check in full.

## Brand

Anything with a look follows The Gathering's brand: start with `brand/README.md` (the full guide, the digital guide, the brand kit, logos and icons), then `style/README.md`, and
`Documents/brand/README.md` in the parent project.
