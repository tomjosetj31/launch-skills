# Launch brief — tidyenv

## Product
- **One sentence:** tidyenv is an open source CLI in Go that cleans up .env files and catches secrets that got committed by accident.
- **Product type:** Open source / Dev tool (CLI)
- **Stage:** public launch (code is already public on GitHub; this is the first announcement)
- **Live URL:** [repo URL]
- **Pricing:** open source, MIT licensed

## Audience
- **Target user:** developers who keep config in .env files and commit to git — Go developers first (they'll trust and read a Go codebase), then CLI users and anyone who has worried about pushing a key.
- **Their problem:** .env files get messy; secrets end up in commits by accident. [Your own story of when this happened — needed for every draft.]
- **Where they hang out online:** Hacker News, r/golang, r/commandline, r/opensource, Golang Weekly readers, X dev circles, Peerlist.

## Launch
- **Launch date & timezone:** Tuesday, December 15, 2026, US Eastern (Show HN ~8am ET). You wrote "next Tuesday (dec 15 2026)". Today is Friday Dec 4, so "next Tuesday" could also mean Dec 8. I used **Dec 15** because you gave that date, and it's a Tuesday. Dec 8 would leave 2 working days for the README, demo GIF and Reddit warm-up, which is too little.
- **Calendar around that date:** Dec 15 is the last full working week before the holidays. From about Dec 19 to Jan 4 many developers are on break and HN/Reddit traffic and engagement drop. So the whole spike (HN → Reddit ×3) is packed into Tue–Fri Dec 15–18. Nothing important is scheduled for Dec 21–Jan 1 apart from a light retrospective. If you can't get assets ready by Dec 14, move to **Tue Jan 12, 2027** rather than launching half-ready into the holidays.
- **Goal (primary metric):** GitHub stars + real usage (installs, issues, PRs). Usage signals to watch: issues opened (especially false-positive/false-negative reports), clones/traffic in GitHub Insights, first outside PR.
- **Team available on launch day:** solo (assumed)
- **Existing audience:** ~400 X followers; no email list; LinkedIn/communities not mentioned.
- **Launch offer:** n/a (open source)

## Assets available
- [ ] Logo (square)  - [ ] Screenshots  - [ ] Demo video  - [ ] GIF  - [x] Landing page (the GitHub README)  - [ ] Testimonials / early-user quotes

Must-make before launch: **demo GIF** (terminal recording, e.g. with vhs or asciinema) showing a messy .env being cleaned and a committed secret being caught; **GitHub social preview image** (1280×640).

## Core positioning (every draft derives from this)
- **One-liner (≤60 chars):** Clean up .env files and catch committed secrets (47)
- **Problem:** .env files get messy, and secrets get committed by accident.
- **Solution / how it works:** a CLI written in Go that does both jobs. [How cleanup works.] [How detection works.]
- **Who it's for:** developers who use .env files and git. (No "not for" line. You haven't told me any exclusions.)
- **Differentiator vs. alternatives:** two jobs in one tool (.env hygiene + catching committed secrets). [Your honest one-liner on how it relates to gitleaks / trufflehog / dotenv-linter.]
- **Proof:** none yet (basically 0 stars). Use the demo GIF and an honest "Limitations" section in its place. Do not invent numbers.
- **Call to action:** "Try it on a real repo and tell me what it gets wrong." Never "star the repo".

## Competitors / alternatives
| Name | Their positioning | Our difference |
|---|---|---|
| gitleaks | Secret scanner for git repos | [fill in — HN will ask] |
| trufflehog | Secret discovery/verification across sources | [fill in] |
| detect-secrets (Yelp) | Baseline-based secret detection, pre-commit | [fill in] |
| dotenv-linter | Linter/fixer for .env files | [fill in] — tidyenv also catches committed secrets |

(I didn't check these tools' current features live. Confirm them before you compare yourself to them in public.)

## Assumptions
- Launch date is Tue Dec 15, 2026 (not Dec 8), US Eastern time zone.
- Solo maker, can block ~8am–1pm ET on Dec 15 and ~2–3 hours each morning Dec 16–18.
- You have (or can make) a Reddit account and are willing to comment in r/golang / r/commandline / r/opensource before posting.
- Your name, repo URL, install command, what "clean up" means concretely, how detection works, which secret types it catches, whether it scans git history / staged files / working tree, whether it has a pre-commit hook or CI mode: **all unknown → left as `[placeholders]`**. None of these are claimed in the copy.
- No funding/team claims are made anywhere.
