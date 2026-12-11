From: Victor Vorski
To: Abdul Wasay Farooqui, Zainab Abbasi
Date: 11 December 2026
Sent: 11 December 2026, by email from Victor's Gmail

**Subject:** The new the-gathering.earth: our own website, and how to get started

Hi Wasay, hi Zainab,

Thank you both for everything you've put into The Gathering's comms and production. I'm bringing you into the work on our new website, and I'd love your eyes on it.

## The big one: we are moving the website off Canva

the-gathering.earth is today 54 separate Canva pages. We're replacing them with our own site, at the same address, with every URL kept. The pages we still use get rewritten so we can keep them up to date; the old ones are kept exactly as they are, as an archive. The Canva site stays live until the new one is ready.

You can already see the draft: https://vorski-imagineering.github.io/the-gathering.earth/

## Where the work lives, and how we work there

All of it is in one shared place: a GitHub repository, **the-gathering.earth**. It holds the website itself, the plan for the move, the list of every page, and the decisions we've made. Whatever goes into it shows on the draft site about a minute later.

You don't need to know GitHub. You work through an assistant, Claude Code (Codex works the same): you paste a short prompt, and it does the rest and records what you did. This way of working is new and still in development, so please tell me what's awkward or missing.

The repository is public: anyone can read it, so contact details and anything private stay out of it.

## How to get access

- **Wasay:** you're in, with your GitHub account AbdulWasay9.
- **Zainab:** you're in too, with your GitHub account Zundapp-2005.

## Start (once)

Do this in **Claude Code**, step by step. Not in a claude.ai chat, a Claude Project or Cowork: those can read the repository but don't have the plugin, so they make up pages instead of showing the real dashboard. (If you use Codex instead, the same prompts work there.)

1. **Install the Claude desktop app** from [claude.com/download](https://claude.com/download) and sign in. Claude Code is its **Code** tab. (Or use [Claude Code](https://claude.com/claude-code) in a terminal.)
2. **Open the Code tab** (not Chat, not Cowork) and start a new session in your home folder.
3. **Get the project.** Paste:

```
Clone the GitHub repository https://github.com/Vorski-Imagineering/the-gathering.earth into the folder Documents/Imagineering in my home folder. If I'm not signed in to GitHub yet, help me sign in first, in my browser with GitHub's own gh tool, and accept my invitation. Then tell me the full path of the project folder.
```

   You approve the GitHub sign-in in your browser with a short code; you never type a password into the chat.

4. **Open the project folder.** In the Code tab, start a **new session** and choose that folder (in a terminal: `cd` into it and run `claude`). Every session for this project starts in that folder.
5. **Add the Imagineering plugin.** When it asks whether to trust the folder, say yes. It then offers the Imagineering plugin, which the project uses: say yes, and restart if it asks you to. If it doesn't offer it, paste:

```
Install the Imagineering plugin from the Vorski-Imagineering/imagineering marketplace, then tell me if I need to restart.
```

6. **Set yourself up.** Paste (Wasay):

```
I'm Abdul Wasay Farooqui. Set me up in this project, show the dashboard, and tell me what's waiting on me.
```

   or (Zainab):

```
I'm Zainab Abbasi. Set me up in this project, show the dashboard, and tell me what's waiting on me.
```

7. **Check you're in the right place.** Its answer names the project, and the dashboard opens within seconds, beside the chat or in your browser. If it starts writing a page, "puts it online" or makes an artifact, you're in the wrong place: go back to step 4.

## What's there already

- **The plan for the move:** `Documents/website-migration/README.md`: what the site is today, what we keep, rewrite or archive, and what's broken.
- **Every page:** `Documents/website-migration/inventory.csv`, one row per page with what we propose to do with it.
- **The draft home page**, built on the brand's style kit, and the **20 historical pages** already archived at their own addresses.
- **Two decisions, agreed:** the website is a public GitHub repository served by GitHub Pages; the old Canva pages are kept as mirrored copies in the repository.

## What I'd love you to do next

1. **Both:** look through the draft site and tell me what's missing or wrong.
2. **Both:** answer the "Questions for the team" at the end of the plan, the ones you know: is Mexico 2026 over, which Portugal pages are still in use, which pages shouldn't be public, and who will update the site day to day. Don't worry about answering them all.

Paste this to answer:

```
Open Documents/website-migration/README.md, take me through the "Questions for the team" one at a time, and record my answers.
```

## Every time

Paste these into Claude Code or Codex in the repository folder, one at a time. You can stop after any of them and pick up later.

**1. Get up to date:**

```
Pull the latest from the repository and show the dashboard.
```

**2. See what's yours:**

```
What's my work?
```

**3. Do the work:**

```
Help me with my work in The Gathering — Website, one thing at a time, starting with the Questions for the team in the website migration plan, and record what I did.
```

**4. Send an update** (as an email; or say "as a Slack post" or "as a short message" instead):

```
Draft my team update for The Gathering — Website as an email: what I did and decided, and what is still open. Follow our team-update and team-emails prompts.
```

The assistant drafts it for you to check. Send it yourself, or tell it "send it" if your email or Slack is connected.

**5. Check in, last** (what you did, what's next, what you need; it also saves and shares your work):

```
Check in.
```

Victor
