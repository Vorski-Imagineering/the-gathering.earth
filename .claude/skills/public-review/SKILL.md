---
name: public-review
description: Check what a push would publish before it goes to GitHub, because this repository is public and GitHub Pages serves it to anyone. Use before every git push here, when moving files in from The Gathering Global or the LDA Drive, and whenever someone asks "is this safe to push?", "can this go public?", "review before we push", or a wrap-up or check-in is about to push.
---

# Public review before a push

This repository is **public**: anyone can read every file and its whole history, and GitHub
Pages serves `main` to the web about a minute after a push. A file removed later stays in the
history. So the bar is not "is this for the team?" but "would we put this on the website?".

Private material lives in the synced Drive folder **✨ The Gathering LDA** (its path is in the
parent project's `CLAUDE.md`, `../The Gathering Global/CLAUDE.md`). Working notes that only the
team should read belong in The Gathering Global, which is shared with members only. Nothing is
moved, reworded or pushed without the person's yes.

## 1. See exactly what would go

```bash
git fetch -q && git log --oneline @{u}..HEAD     # commits not yet on GitHub
git diff --stat @{u}..HEAD                        # files they touch
git status --porcelain                            # anything not committed yet
```

Review every file the commits add or change, including images, `.docx`, `.xlsx`, `.pdf` and
the data under `.imagineering/`.

## 2. Run the automatic checks

```bash
python3 .imagineering/holon guard scan-all
git diff @{u}..HEAD | python3 .imagineering/holon guard scan-text
```

Also look for what the guard doesn't catch: links to Drive, Docs or Canva files that carry a
sharing key, METIS links that need a login, crypto addresses, payment ids (`pi_`, `cus_`),
pasted email headers. For binaries check the metadata too: `unzip -p file.docx docProps/core.xml`,
and `exiftool` (or `mdls`) for GPS and camera data in photos.

## 3. Read it with judgment

| Can be public | Stays out (Drive, or The Gathering Global) |
|---|---|
| Pages, styles, templates, the brand guide, logos, icons | Contact details of anyone, in any form |
| What is already announced: dates, places, prices on sale | Plans, prices, venues or partners not yet announced |
| Photos of people the team has the right to publish | Photos of people without that right, children, or anyone who asked not to be shown |
| Partner logos the partner has agreed to show | Other organisations' logos and material, unless they agreed |
| Names of the team and hosts as they appear on the site | Names of buyers, guests or applicants, and anything about their money |
| How a page or template works | Finance, contracts, agreements, internal decisions and disagreements |
| Fonts and assets whose licence allows it (the brand fonts are OFL) | Paid fonts, stock photos and AI-made people (the brand forbids the last two anyway) |

Photos of people and partner logos are kept in the LDA Drive (`Canva migration/images`) and
referenced with `drive:` paths; renders made from them are git-ignored (see
`brand/instagram/README.md`). Keep it that way. When in doubt, it stays out, and the
repository says where it is.

## 4. Report, then fix on the person's yes

Show one list, file by file: **clean**, **reword** (with the new wording), or **keep out**
(with where it goes instead). For each fix they accept:

- Copy the material into the right Drive folder (or the parent project), and in this
  repository leave the public part and a line saying where the rest is.
- If it is in an **unpushed** commit, a new commit that removes it still publishes the old one.
  Offer to rewrite the unpushed commits (`git rebase` onto `@{u}`), and do it only on their yes.
- If it was **already pushed**, it is public now. Say so plainly, and ask whether to purge it
  from the history (that needs a force-push and GitHub support for cached views).

## 5. Push only after a clean review

Say in a line what the push will publish (topics, not a file list), and that it goes live on
GitHub Pages. Push on the person's yes, then confirm with `git log --oneline @{u}..HEAD`.
