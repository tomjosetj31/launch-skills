# tidyenv launch plan: Tuesday, Dec 15, 2026

## The situation, honestly

- **Audience you have:** ~400 X followers, no email list, ~0 stars.
- **What that means:** your own audience can't carry this launch. Your followers might bring 10–40 stars. The real wins come from **borrowed audiences**: Hacker News (Show HN), a few subreddits, Go and DevOps newsletters, and curated lists.
- **The one swing factor is Show HN.** If you reach the front page, expect a few hundred to 1,000+ stars in 48 hours. If you don't, a solid Reddit + X + newsletter push usually gets you 50–200. Plan for the second case and set things up so the first case can happen.
- **Stars come from the launch. Usage comes from cutting friction.** People actually keep using a tool like this when it fits into something they already run: a pre-commit hook, a GitHub Action, `brew install`. That's why half of this plan is repo work, not posting.

### Assumptions (change any that are wrong)
1. The commands are roughly: `tidyenv fix` (sort, dedupe, normalize quoting/whitespace in .env files), `tidyenv scan` (finds secrets in .env files **and in git history**), and `tidyenv example` (generates a `.env.example` with values stripped). **I wrote every post around these three. Swap in your real command names and flags before posting.**
2. It runs fully offline. It makes no network calls and sends no telemetry. If that isn't true, fix it or say so up front, because HN *will* ask.
3. It's a single static Go binary for macOS, Linux and Windows.
4. You can put in about 1–2 hours a day between now and the launch, and keep launch day clear.
5. The repo lives at `github.com/YOURNAME/tidyenv`. I used that placeholder everywhere. Find-and-replace it.

### Goals (realistic)
| Metric | Floor (no HN front page) | Good | Great (HN front page) |
|---|---|---|---|
| Stars by Dec 22 | 75 | 250 | 800+ |
| Installs / clones (GitHub Insights → Traffic) | 100 unique cloners | 300 | 1,000+ |
| Issues / PRs from strangers | 3 | 10 | 25+ |
| New X followers | +30 | +100 | +300 |

"People actually using it" is the metric that matters, and the best proxy is **issues filed by strangers**. Treat every issue as a gift and reply within hours during launch week.

---

## Positioning (use this everywhere)

**One-liner:** tidyenv is a tiny Go CLI that cleans up messy `.env` files and catches secrets you committed by accident.

**Why it's different.** Your first HN comment will be "why not gitleaks / trufflehog / detect-secrets?" Answer it before anyone asks:
- gitleaks and trufflehog are **secret scanners for whole repos and orgs**. They're great, and heavier. tidyenv is **scoped to the `.env` workflow**: it keeps the files tidy, keeps `.env.example` in sync, and warns when a real value has leaked into git. It's one tool for the thing every project has.
- Zero config, one binary, and it runs in under a second on a typical repo. *(Verify the speed claim before you make it.)*
- Don't trash the alternatives. Say "if you need org-wide scanning, use gitleaks; tidyenv is for the everyday .env hygiene part." That honesty earns goodwill on HN.

**The hook (the emotional part):** almost everyone has either committed a `.env` once or had a teammate do it. Lead with that moment, not the feature list.

---

## Channel plan (ranked by expected impact)

| # | Channel | Why | When |
|---|---|---|---|
| 1 | **Show HN** | Biggest audience for a dev CLI, and it doesn't need followers | Tue Dec 15, 8:00–9:00 AM ET |
| 2 | **r/golang** | Go devs love small, sharp Go CLIs and will read your code | Tue Dec 15, ~11:00 AM ET |
| 3 | **X launch thread** | Your base, plus quote-tweets from dev accounts you warm up | Tue Dec 15, ~9:30 AM ET |
| 4 | **r/devops** | The secrets-in-git pain lives here | Wed Dec 16, ~10:00 AM ET |
| 5 | **r/commandline** | Friendly to small CLIs; a GIF does well | Thu Dec 17 |
| 6 | **dev.to / Hashnode / your blog** | Long-tail SEO ("committed .env file to git") | Thu Dec 17 |
| 7 | **Newsletters** (Golang Weekly, Console.dev, Changelog News, DevOps Weekly, TLDR) | Free reach to the exact audience. Submit *before* launch, since they work a week or more ahead | Submit Dec 8–10 |
| 8 | **awesome-go + other awesome lists** | Slow but permanent stream of stars | PR around Dec 17. Check eligibility (see below) |
| 9 | **LinkedIn** | Optional. Coworkers and ex-coworkers star things out of goodwill | Tue Dec 15 |

**Skipped on purpose:**
- **Product Hunt.** It's weak for open-source CLIs, it needs an existing audience to rank, and it splits your launch-day attention away from HN. Revisit it for v1.0 in 2027 if you want.
- **r/programming.** It's hostile to "I made a thing" posts.
- **Lobsters.** Invite-only, and self-promo from new accounts lands badly. Only post there if you already have an account with history.

**Timing note:** Dec 15 is fine, but **Dec 21 to Jan 4 is a dead zone**. Get everything done by Fri Dec 18, then plan a second push (v0.2 + "what I learned launching" post) for **Tue Jan 5 or 6**. Second pushes often beat the first one.

---

## Pre-launch checklist: Dec 3 → Dec 14

### Thu Dec 3 – Sun Dec 6: make the repo convert
A visitor decides in about 10 seconds whether to star. The README is your landing page.

- [ ] **Demo GIF at the very top of the README.** Use [charmbracelet/vhs](https://github.com/charmbracelet/vhs) so it's scripted and re-recordable. Show a messy `.env` → `tidyenv fix` → clean file → `tidyenv scan` catching a fake `AWS_SECRET_ACCESS_KEY` in git history. Keep it under 15 seconds. **Use obviously fake keys** (e.g. AWS's documented `AKIAIOSFODNN7EXAMPLE`).
- [ ] **README structure:** one-liner → GIF → install (3 options) → 30-second quickstart → features → "how it compares" (gitleaks/trufflehog, short and fair) → pre-commit / CI usage → privacy note ("runs offline, no telemetry") → contributing → license.
- [ ] **Install options that take one line:**
  - `go install github.com/YOURNAME/tidyenv@latest`
  - `brew install YOURNAME/tap/tidyenv` (GoReleaser builds the Homebrew tap for you)
  - Prebuilt binaries on GitHub Releases (GoReleaser: macOS/Linux/Windows, amd64/arm64)
- [ ] **Usage hooks (this is what turns stars into users):**
  - A **pre-commit hook** config (`.pre-commit-hooks.yaml` in the repo) so people can add it to `.pre-commit-config.yaml`
  - A **GitHub Action** (even a simple composite action) → `uses: YOURNAME/tidyenv@v0`
  - Clear exit codes (non-zero on secrets found) so it works in CI
- [ ] **Tag a real release**, `v0.1.0` (or `v1.0.0` if you're confident), with release notes (drafted in posts.md).
- [ ] **Repo hygiene:** description + topics (`go`, `cli`, `dotenv`, `env`, `secrets`, `security`, `devtools`, `git`), social preview image (Settings → Social preview, 1280×640: the name, the one-liner, a terminal screenshot), a CONTRIBUTING.md, 3–5 issues labeled `good first issue`, and a `SECURITY.md`. A secrets tool without one looks odd.
- [ ] **Go Report Card A+**, a passing CI badge, and docs on pkg.go.dev. Go devs check these, and awesome-go requires them.
- [ ] **Run it on 10+ real repos** (yours, plus popular open-source ones cloned locally) to shake out false positives. A false-positive screenshot in the HN thread hurts more than anything else.

### Mon Dec 7 – Wed Dec 9: warm up X and pitch newsletters
- [ ] Post 2–3 build-in-public tweets (drafts in posts.md). They establish context, so the launch tweet isn't out of nowhere.
- [ ] **Submit to newsletters** (blurbs in posts.md):
  - Golang Weekly: email/submit via golangweekly.com
  - Console.dev: they review dev tools and take submissions on their site
  - Changelog News: changelog.com/news/submit
  - DevOps Weekly / TLDR: submit forms on their sites
  - Ask for the week of Dec 14 if they allow it, but take any slot.
- [ ] Spend 15 minutes a day **replying thoughtfully** to Go/DevOps/security accounts with 5k–50k followers. Don't pitch. Become a familiar name so they'll consider a quote-tweet on the 15th.

### Thu Dec 10 – Sat Dec 12: line up early users
- [ ] **DM 10–15 people** who'd actually use this (ex-coworkers, Go friends, people who've tweeted about leaking a .env). Ask them to **try it and file one honest issue or bit of feedback before Tuesday**. Template in posts.md.
  - **Do not ask anyone to upvote on HN.** HN detects voting rings and will flag or bury the post. Asking for feedback, and for stars on GitHub from people who like it, is fine.
- [ ] Fix whatever they find. A couple of closed issues from real people makes the repo look alive.
- [ ] Pre-write your HN first comment and FAQ answers (in posts.md).

### Sun Dec 13 – Mon Dec 14: final prep
- [ ] Fresh-machine test: `go install`, `brew install`, download a binary. All three must work.
- [ ] Re-read the README as a stranger. Does the GIF load fast? Is the quickstart copy-pasteable?
- [ ] Schedule nothing. You'll post manually so you can respond in real time.
- [ ] Clear your calendar for Tue 8 AM to 6 PM ET. Sleep.

---

## Launch day: Tue Dec 15 (times in ET; convert if you're elsewhere)

| Time | Action |
|---|---|
| 7:30 | Final README check. Make sure the release is published. Coffee. |
| **8:15** | **Submit Show HN** (title + URL = GitHub repo). Post your first comment right away. |
| 8:15–12:00 | **Stay in the HN thread.** Reply to every comment within ~10 min. Be humble, specific, thankful. Agree with good criticism and open issues for it publicly ("good call, tracking in #12"). |
| 9:30 | **Post the X launch thread.** Link the GitHub repo, *not* the HN post (linking to HN to drive votes is penalized). Pin it. |
| 10:00 | LinkedIn post (optional). |
| 11:00 | **r/golang post.** Check the subreddit rules first; some weeks they push self-promo into a megathread. Reply to every comment. |
| 12:00–18:00 | Rotate HN → Reddit → X replies every 20–30 min. Quote-tweet anyone who mentions it. Fix small bugs live and say so ("fixed in v0.1.1, thanks @x"). That signals the project is alive. |
| ~14:00 | **If HN didn't take off** (fewer than ~5 points after 2 hours, off /show), don't repost the same day. HN allows a repost after a while if it got no traction; consider one more try Wed or Thu at 8 AM ET with a sharper title. You can also email hn@ycombinator.com to ask about the second-chance pool. |
| 18:00 | Post a short "day 1" update on X with an honest number (stars, a favorite piece of feedback). Ship a v0.1.1 if you fixed things. |

**Response rules:**
- Never argue. "That's fair" plus a fix beats being right.
- Security-minded commenters will poke at the detection logic. Thank them, and invite PRs with test cases.
- When someone says "I just found a leaked key with this," ask if you can quote them (anonymized) on X. That's your best social proof.
- Always remind people: **if tidyenv finds a secret in git history, rotate it.** Rewriting history isn't enough once it's been pushed. Saying this makes you look trustworthy.

---

## Post-launch: Dec 16 → Jan 6

| Date | Action |
|---|---|
| Wed Dec 16 | r/devops post (different angle: CI + pre-commit). X: share one great piece of feedback or a "found a real leaked key" story. |
| Thu Dec 17 | r/commandline post (GIF-first). Publish the dev.to/blog post. Open the awesome-go PR if eligible; otherwise list the requirements as issues. |
| Fri Dec 18 | X: "launch week by the numbers" post (stars, issues, contributors, what you're building next). Thank contributors by handle. Merge any first PRs fast. |
| Dec 19 – Jan 4 | Low effort. Triage issues, merge PRs, build the top-requested feature. |
| **Tue Jan 5/6** | **Second push:** ship v0.2 with the top requested feature. Post "I launched an open-source CLI with 400 followers: here's what happened" on X, your blog and dev.to (people love launch retros, and it links back). Re-pitch any newsletters that didn't pick it up, now with "N stars, used by X". |

### Other lists worth a PR (after you've got some stars)
- **awesome-go** (Security or Command Line sections). Check their CONTRIBUTING first. As of my knowledge they require things like a pkg.go.dev page, Go Report Card, test coverage, and a repo that's been public for a while. If you don't qualify yet, set a reminder.
- awesome-cli-apps, awesome-devsecops, awesome-security (read each list's rules).
- **Do this after launch day.** Some lists want evidence of traction.

---

## What to track
Check once in the evening each day, not hourly:
- GitHub → Insights → Traffic: views, unique visitors, **referring sites** (tells you which channel worked), clones
- Stars ([star-history.com](https://star-history.com) gives you a shareable chart for your retro post)
- Issues/PRs from non-friends
- Homebrew tap installs, if you add analytics there (optional)

Write down what worked. It's the content for the Jan 5 retro post.
