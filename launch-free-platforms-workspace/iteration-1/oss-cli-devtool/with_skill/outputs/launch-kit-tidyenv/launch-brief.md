# Launch brief: tidyenv

## Product
- **One sentence:** An open-source Go CLI that cleans up .env files and finds secrets that were committed to git by accident.
- **Product type:** Open source + Dev tool (CLI)
- **Stage:** Public launch (repo exists, about 0 stars, never announced)
- **Live URL:** https://github.com/[you]/tidyenv (the README is the landing page)
- **Pricing:** Free, MIT licensed

## Audience
- **Target user:** Developers on small teams, freelancers and agencies, and the one DevOps person at a startup. People with lots of repos and nobody setting up secret scanning.
- **Their problem (in their words):** "Someone committed .env and deleted it the next day. Is the key still in history?" / "My .env has 60 keys, half are duplicates, and .env.example hasn't matched it in months."
- **Where they hang out online:** Hacker News, r/golang, r/devops, r/commandline, Go and DevOps corners of X, Golang Weekly readers, Peerlist.

## Launch
- **Launch date & timezone:** Tuesday 15 Dec 2026. Times in this kit are US Eastern (ET), because HN and Reddit traffic peaks on US mornings. Convert to your own timezone.
- **Goal (primary metric):** GitHub stars, plus real usage (release downloads, `brew` installs, issues and PRs from strangers).
- **Team available on launch day:** Solo (assumed).
- **Existing audience:** about 400 X followers, no email list, no communities.
- **Launch offer:** None. It's free. The "offer" is good-first-issues for contributors.

## Assets available
- [ ] Logo (square). Needed for Peerlist, DevHunt and the GitHub social preview.
- [ ] Screenshots. Needed: real terminal output of `fix` and `scan`.
- [ ] Demo GIF. **Must have.** Record it with `vhs` (charmbracelet) or asciinema. 15 to 30 seconds: messy .env, then `tidyenv fix`, then `tidyenv scan` finding a leaked value.
- [x] Landing page: the GitHub README (needs the work listed in the checklist)
- [ ] Testimonials: none yet. Get 3 to 5 dev friends to try it before launch.

## Core positioning (every draft is built from this)
- **One-liner (60 chars max):** Clean up .env files and catch committed secrets (47 chars)
- **Problem:** .env files rot (duplicate keys, a stale .env.example, inconsistent quoting). Worse, they get committed "for a second", and the secret stays in git history long after the file is deleted.
- **Solution / how it works:** A single Go binary.
  - `tidyenv fix` dedupes, normalises, sorts and regenerates .env.example with the values stripped.
  - `tidyenv scan` finds .env files that were ever tracked, and searches the working tree and history for your *actual local values*.
  - `--check` exits non-zero, for pre-commit and CI.
- **Who it's for (and not for):** For individual devs and small teams who want a zero-config guard around .env. Not for org-wide secret scanning with provider-specific rules. That's gitleaks or trufflehog, and the copy says so openly.
- **Differentiator vs. alternatives:**
  - It's the only tool in this set that does both .env hygiene *and* leak detection.
  - It searches for your real values, so custom internal tokens get caught, not only known regex patterns.
  - No network calls, and it prints values only partially.
- **Proof:** None yet. After launch, use real numbers: stars, downloads, issues from strangers. Never invent numbers.
- **Call to action:** "Try it on a repo you've worked on and tell me what breaks." (feedback + install, never "star/upvote")

## Competitors / alternatives
| Name | Their positioning | Our difference |
|---|---|---|
| gitleaks | General secret scanner with regex rules, widely used in CI | Narrower. Knows your actual .env values, also fixes the file itself. Zero config. |
| trufflehog | Deep secret discovery plus live verification of keys | No network calls, no verification. Focused on the .env workflow, lighter. |
| detect-secrets (Yelp) | Baseline-based secret prevention, Python | Single Go binary, no baseline file to maintain |
| git-secrets (AWS) | Pre-commit hook blocking AWS-style patterns | Covers any value in your .env, not only AWS patterns |
| dotenv-linter | Linter/fixer for .env files (Rust) | Adds leak detection in git history and .env.example sync |

Expect "why not gitleaks?" as the first HN comment. The answer is already in the first comment: be gracious, say gitleaks is great for broad scanning, and explain that tidyenv is the narrow .env tool.

## Assumptions (check these, and fix any copy that's wrong)
1. **Features.** I only knew "cleans up .env files and catches committed secrets", so I wrote the drafts assuming the following. Edit any that aren't true:
   - `fix` (dedupe, sort, quoting, .env.example sync) and `scan` (tracked .env files, plus your local values in history)
   - a `--check` exit code, `--json` output
   - go-git for history walking, a hand-written parser, no network calls, partial value printing
   - install via a Homebrew tap and `go install`, a pre-commit hook id `tidyenv-scan`

   Anything in `[square brackets]` in the drafts is a placeholder for you to fill.
2. **Date.** "Next Tuesday" from today (Thu 3 Dec) would be 8 Dec. I went with the date you wrote: **Tue 15 Dec 2026**, 12 days out. That's enough time to get the README and GIF right, which matters more than the date.
3. You're solo, and your Reddit account has some history. If it's new or low-karma, start commenting in the target subs now. Many subs auto-remove promo posts from new accounts.
4. Windows support is unknown, so it's marked "lightly tested" as a placeholder.
5. Timezone: assumed you can be online 8am to 1pm ET on launch day. If you're in Europe or Asia, that's afternoon or evening for you, which is fine.
6. **Holidays.** 15 Dec is clean, but T+7 lands in Christmas week (low traffic). Directory and newsletter submissions go in before 19 Dec, and anything that missed goes to the first week of January.
