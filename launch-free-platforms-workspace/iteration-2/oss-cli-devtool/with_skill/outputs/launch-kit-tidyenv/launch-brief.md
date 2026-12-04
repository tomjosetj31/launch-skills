# Launch brief: tidyenv

## Product
- **One sentence:** tidyenv is an open-source Go CLI that cleans up `.env` files and catches secrets that were committed to a repo by accident.
- **Product type:** Open source + dev tool (CLI)
- **Stage:** Public launch (the repo is already public, with roughly 0 stars)
- **Live URL:** `[REPO_URL]` (github.com/[you]/tidyenv)
- **Pricing:** Free, MIT licence

## Audience
- **Target user:** Developers who keep config in `.env` files (backend, full-stack, indie and small teams), plus the DevOps/platform people who end up cleaning up after a leaked key.
- **Their problem, in their words:** "Our .env has 80 keys, half of them dead, and nobody knows which ones matter." / "Someone committed the .env with the Stripe key in it again."
- **Where they hang out:** Hacker News, r/golang, r/devops, r/commandline, r/coolgithubprojects, Go and dev-tool newsletters, dev X.

## Launch
- **Launch date and timezone:** **Tuesday 15 December 2026**, US Eastern (ET) for posting times. Note: today is Thu 3 Dec, so "next Tuesday" could also mean Tue 8 Dec. I went with the date you wrote (15 Dec), which also gives 12 days to prepare.
- **Goal:** (1) people actually installing and using it, (2) GitHub stars as a result of that. Stars come from attention packed into a few days (GitHub Trending), and they only last if the README turns visitors into users.
- **Team on launch day:** Solo (assumed).
- **Existing audience:** about 400 X followers, no email list, no community.
- **Launch offer:** None. It's free and open source, so it doesn't need one.

## Assets available (assumed: none exist yet, all are built before launch)
- [ ] Logo (square)  - [ ] Terminal demo GIF (the most important asset)  - [ ] GitHub social preview 1280x640  - [ ] README with one-command install  - [ ] Tagged release with binaries  - [ ] Early-user quotes (none yet)

## Fill these facts once, then paste them into every draft
Every draft uses the same bracketed slots. Fill them here first so the posts stay consistent. **Don't publish any draft that still has a bracket in it.**

| Slot | What to write | Why it matters |
|---|---|---|
| `[REPO_URL]` | Full GitHub URL | Used everywhere |
| `[INSTALL]` | e.g. `go install github.com/[you]/tidyenv@latest` and/or `brew install [you]/tap/tidyenv` | Install in one line, or people bounce |
| `[CLEANUP]` | What "clean up" actually does, e.g. "removes duplicate keys, sorts, flags empty values and keys missing from .env.example". **Write only what it really does.** | HN and r/golang will test it |
| `[DETECTION]` | How secrets are found, e.g. known key formats (AWS, Stripe, GitHub tokens), entropy checks, custom rules | The first technical question you'll get |
| `[SCOPE]` | Does it scan only the working tree, or git history too? Staged files? | "Committed by accident" means people will assume it checks history. Say plainly if it doesn't |
| `[LOCAL]` | Confirm it makes no network calls and sends nothing anywhere | Nobody runs a 0-star secret tool without knowing this. Only state it if it's true |
| `[CI]` | Exit codes / pre-commit hook / GitHub Action? (or "not yet") | Decides whether people keep using it after day one |
| `[WHY]` | One or two true sentences on why you built it (a leak you saw, a messy .env you inherited) | Show HN and Reddit posts that open with a story do better |

## Core positioning (every draft is rewritten from this)
- **One-liner (≤60 chars):** Clean up .env files and catch committed secrets *(47 chars)*
- **Problem:** `.env` files drift (duplicate, dead and undocumented keys), and they're the most common way real credentials end up in git.
- **Solution / how it works:** One small Go binary. Run it in a repo: it `[CLEANUP]`, and it scans for secrets using `[DETECTION]` across `[SCOPE]`. `[LOCAL]`.
- **Who it's for:** Devs and small teams that use `.env` files. **Not for:** org-wide secret scanning across hundreds of repos with dashboards. gitleaks/trufflehog/GitHub secret scanning do that better.
- **Differentiator:** Narrow and opinionated. It's about the `.env` workflow specifically (hygiene plus leak detection in one tool) rather than a general-purpose scanner. Single static binary, MIT. *(Confirm this matches how you see it. If tidyenv does something gitleaks can't, name it here and in every post.)*
- **Proof:** None yet (0 stars, no users). Don't fake it. The demo GIF *is* the proof. After launch, use real numbers (issues opened, contributors).
- **Call to action:** "Try it on one of your repos and tell me what it gets wrong." Never ask for stars.

## Competitors / alternatives (from general knowledge, so check each one's current features before claiming a difference)
| Name | Their positioning | Our difference |
|---|---|---|
| gitleaks | General secret scanner for repos and history, widely used in CI | tidyenv focuses on .env files and also cleans them up |
| trufflehog | Secret discovery plus live verification across many sources | Broader and heavier; tidyenv is a small local CLI for one workflow |
| detect-secrets (Yelp) | Baseline-based secret detection, Python | Go single binary, plus .env hygiene |
| dotenv-linter | Lints .env file formatting (Rust) | Closest on hygiene; tidyenv adds secret detection |
| GitHub secret scanning / push protection | Built into GitHub | Server-side and GitHub-only; tidyenv runs locally before the push |

Expect "why not gitleaks?" as the top HN comment. A drafted reply is in `drafts/hackernews.md`.

## Assumptions
- Launch is Tue 15 Dec 2026 (as written), not Tue 8 Dec.
- Solo maker, launch-day posting times in US Eastern.
- No demo GIF, release binaries, Homebrew tap or social preview exist yet. All are in the plan.
- The feature details above are slots, not facts. I didn't invent any capabilities.
- Your X account is a normal (non-Premium) account, so posts are kept to 280 characters.
- Your Reddit and HN accounts exist and aren't brand new. If they are, see the account note in `launch-plan.md`.
