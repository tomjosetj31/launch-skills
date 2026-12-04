# Launch brief: tidyenv

## Product
- **One sentence:** tidyenv is an open-source CLI, written in Go, that cleans up `.env` files and catches secrets that were committed by accident.
- **Product type:** Open source + dev tool (CLI)
- **Stage:** Public launch. The repo is already public on GitHub with roughly 0 stars, so this is the first real announcement.
- **Live URL:** `[github.com/<you>/tidyenv]`
- **Pricing:** Free, MIT-licensed

## Audience
- **Target user:** Developers who keep config in `.env` files: backend and full-stack devs, people running small teams, and DevOps folks who end up cleaning up after them.
- **Their problem (in their words):** "Our `.env` is a mess and nobody knows which keys are still used." / "Someone pushed an API key to the repo again." `[Swap in the actual moment that made you build it. Real stories make better hooks than my guesses.]`
- **Where they hang out online:** Hacker News, r/golang, r/devops, r/commandline, dev X, Dev.to, Golang Weekly readers

## Launch
- **Launch date & timezone:** **Tuesday 15 December 2026.** You wrote "next Tuesday (dec 15)". Counting from today (Thu 3 Dec), "next Tuesday" could also mean 8 Dec, so I went with the date you gave: 15 Dec. Times in this kit are US Eastern (ET) because HN and Reddit traffic peaks on US mornings. Convert them to your own timezone.
- **Calendar context:** 15 Dec falls in the last full working week before the holidays. From about 19 Dec to 3 Jan, developer attention drops a lot. That means (a) **don't let the date slip a week**, since 22 Dec would be a dead launch, and (b) all the high-attention posts have to land between 15 and 18 Dec. Follow-ups (retrospective, awesome-list PRs, any second launch platform) move to the week of 4 Jan. Check closer to the day that no big tech event (a major conference or model launch) lands on 15 Dec.
- **Goal (primary metric):** GitHub stars plus real usage (installs, issues opened, people running it on their repos). Stars come from attention packed into a few days, which is how a repo gets onto GitHub Trending. Usage comes from a README that gets someone from "huh" to running it in under a minute.
- **Team available on launch day:** Solo (assumed)
- **Existing audience:** ~400 X followers, no email list, no community
- **Launch offer:** None (it's free OSS)

## Assets available
- [ ] Logo (square): not mentioned, optional for a CLI
- [ ] Screenshots: needed (terminal output)
- [ ] Demo video: not needed, a terminal GIF does the job
- [ ] GIF: **needed, the single most important asset** (README hero + X post)
- [x] Landing page: the GitHub README *is* the landing page
- [ ] Testimonials: none yet (fine for a first launch)

## Core positioning (every draft derives from this)
- **One-liner (≤60 chars):** `Clean up .env files and catch committed secrets` (47)
- **Problem:** `.env` files pile up junk over time, and secrets end up committed to repos by accident. Once a secret is pushed, it has to be treated as leaked.
- **Solution / how it works:** One small Go CLI that does both jobs: it cleans up `.env` files `[what "clean up" means concretely, e.g. dedupe keys / sort / flag unused or empty vars / compare against .env.example. Fill this in, I didn't want to guess]` and scans for accidentally committed secrets `[what it scans: working tree, staged files, git history? How it detects: patterns, entropy, both?]`.
- **Who it's for (and not for):** For developers and small teams who use `.env` files and want a quick hygiene check. Not a replacement for a secrets manager (Vault, Doppler, etc.), and it doesn't rotate leaked keys for you.
- **Differentiator vs. alternatives:** Mature secret scanners like gitleaks and trufflehog exist, and so do dotenv linters. tidyenv puts `.env` cleanup and committed-secret detection in one tool. `[Add your real reason: smaller, faster to set up, focused on .env specifically, nicer output... only what's true.]`
- **Proof:** Open source (MIT), so people can read the code. No user numbers yet, and none are claimed.
- **Call to action:** "Try it on one of your repos and tell me what it gets wrong." (Feedback and issues. Never ask for stars.)

## Competitors / alternatives
These are tools I know of, not ones I researched for this launch. HN commenters *will* bring them up, so have a one-line answer ready for each.

| Name | Their positioning | Our difference |
|---|---|---|
| gitleaks | Secret scanner for git repos, widely used in CI | `[your answer, e.g. tidyenv also cleans the .env itself]` |
| trufflehog | Secret scanning, including verifying whether found keys are live | `[your answer]` |
| detect-secrets (Yelp) / git-secrets (AWS) | Pre-commit secret prevention | `[your answer]` |
| dotenv-linter | Linter for `.env` files | `[your answer, e.g. tidyenv also scans for committed secrets]` |

## Assumptions
- Launch date is Tue 15 Dec 2026 (the date given), not Tue 8 Dec.
- You are launching solo and can block ~4 hours on the morning of 15 Dec and ~2 hours on the mornings of 16 to 18 Dec.
- The tool works today and can be installed with one command (`go install …` at minimum). The exact command is a placeholder.
- I don't know exactly what "cleans up" covers or how secret detection works, so every feature-level claim in the drafts is a `[placeholder]`. Fill them in before posting. I'd rather leave placeholders than have HN correct an invented feature.
- Your Reddit account may be new or low-karma. If so, start commenting in the target subs now (see checklist), because many subs auto-remove promo posts from new accounts.
- No paid promotion. If you want any, see the `launch-paid-platforms` skill.
