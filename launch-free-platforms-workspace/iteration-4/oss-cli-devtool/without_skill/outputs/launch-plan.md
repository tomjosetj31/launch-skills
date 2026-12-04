# tidyenv launch plan: Tuesday, Dec 15, 2026

**Goal:** GitHub stars, plus people who install it and keep running it. Installs are worth more than stars, so every post should lead to a one-line install and a 10-second "aha" moment.

**Starting position:** 0 stars, about 400 X followers, no email list. Your own audience won't carry this. You have to borrow other people's: Hacker News, Reddit, dev.to, Go newsletters and awesome-lists. That shapes the plan:

1. **The repo is the landing page.** Most traffic goes straight to GitHub. If the README doesn't convince someone in 15 seconds, the launch fails no matter how good the posts are.
2. **One big shot (Show HN) on launch day, then a staggered tail.** Don't post to every subreddit in the same hour. It looks spammy, and you can't answer comments in five places at once.
3. **Being there is the strategy.** Plan to be at your desk answering comments from 8am to 6pm ET on launch day. Fast, honest, non-defensive replies are what push HN and Reddit posts up.

> **Placeholders:** I don't know tidyenv's exact commands or flags. In the posts I've written plausible ones (`tidyenv scan`, `tidyenv fix`, `tidyenv check --staged`). Search the posts for `[` and swap in the real commands, numbers and links before anything goes out.

---

## The one question you will get everywhere

**"How is this different from gitleaks / trufflehog / detect-secrets / dotenv-linter?"**

You will be asked this in the first 10 minutes on HN. Have a short, honest answer ready. Positioning I'd suggest (adjust it to what's actually true):

- gitleaks and trufflehog are **secret scanners**. They're great for CI and whole-repo history audits.
- dotenv-linter is a **.env linter**.
- tidyenv is aimed at **the .env workflow on a developer's laptop**. It cleans and normalizes .env files (duplicates, ordering, blank or malformed lines, a missing `.env.example`) *and* flags real secrets that are, or were, committed. That's one small binary, with no config, that you run before you commit.
- Say plainly where the others are better ("if you need 800 detectors in CI, use gitleaks; tidyenv isn't trying to replace it"). HN rewards that kind of honesty and punishes overclaiming.

**Don't overclaim on security.** If a secret is found in git history, the correct advice is "rotate it". Deleting it from history doesn't make it safe. Say that in the README and in replies. Security people will check.

---

## Timeline

### Fri Dec 4 to Sun Dec 6: get the repo launch-ready (most important)

Checklist (see "README must-haves" below):
- [ ] README rewritten: one-line pitch, demo GIF, install in one line, 3 example commands, comparison section, FAQ.
- [ ] **Demo GIF** at the top of the README, recorded with [`vhs`](https://github.com/charmbracelet/vhs) so it's crisp and reproducible. Show: a messy `.env` → `tidyenv scan` finds a duplicate key and an AWS key → `tidyenv fix` → clean file. Keep it under 15 seconds.
- [ ] **Releases:** tagged `v0.1.0` (or `v1.0.0` if it's stable) built with GoReleaser: binaries for macOS (arm64/amd64), Linux and Windows, plus checksums.
- [ ] **Install paths:** `go install github.com/[you]/tidyenv@latest`, a Homebrew tap (`brew install [you]/tap/tidyenv`), and a curl one-liner if you have one. Homebrew alone noticeably raises the install rate among Mac devs.
- [ ] **pre-commit hook** (`.pre-commit-hooks.yaml`) and/or a **GitHub Action**. This turns a one-time try into ongoing usage, which is the "people actually using it" part of your goal. If you only have time for one, do the pre-commit hook.
- [ ] Repo hygiene: description and topics (`go`, `cli`, `dotenv`, `env`, `secrets`, `security`, `devtools`, `secret-scanning`), a social preview image (Settings → Social preview), LICENSE (MIT, done), CONTRIBUTING.md, 3 to 5 issues labelled `good first issue`, Discussions turned on.
- [ ] Go credibility signals: a Go Report Card badge, a pkg.go.dev link, CI badge, tests passing. Go devs check these, and awesome-go requires them.
- [ ] Test the install from scratch on a clean machine or container. A broken install on launch day is the most common way these launches die.

### Mon Dec 7 to Fri Dec 11: warm up (light touch)

- [ ] **Build in public on X**, 3 or 4 posts across the week (drafts in posts.md, "Pre-launch"). Show the GIF, a war story about a leaked key, and "launching Tuesday".
- [ ] **DM 10 to 15 dev friends or colleagues** individually (template in posts.md). Ask them to *try it and give honest feedback*, not to upvote. On launch day, send them the links and let them decide what to do. **Never ask for HN upvotes.** HN detects voting rings and will kill the post. "Here's the link if you want to comment" is fine.
- [ ] Get 3 to 5 real people to run it this week. Their feedback becomes your first issues, and any quote ("found a Stripe key in a repo from 2023") is great launch-day material.
- [ ] Pre-write the dev.to article (in posts.md) and save it as a draft.
- [ ] Optional: email the newsletters on Friday (templates in posts.md) so the item is already in their queue.

### Mon Dec 14: final check

- [ ] Fresh-machine install test again. Release is tagged, Homebrew works, GIF renders on GitHub mobile.
- [ ] Fill every `[placeholder]` in posts.md.
- [ ] Block out your calendar for Tuesday 8am to 6pm ET.

### Tue Dec 15: launch day (all times US Eastern)

| Time (ET) | Action |
|---|---|
| 8:00 to 8:30am | **Submit Show HN.** Title and URL in posts.md; the URL is the GitHub repo. Then **immediately** post your first comment (the "maker comment" in posts.md). |
| 8:30am | **X launch thread** with the GIF, linking to GitHub (not HN). |
| 8:30am | Post on LinkedIn (dev colleagues share there more than on X). |
| 9:00am | DM your warm-up list: "it's live, here's the repo and the HN thread if you want to weigh in." |
| 8am to 6pm | **Answer every HN comment within about 15 minutes.** Thank critics. Fix small bugs live and reply "fixed in v0.1.1". People love seeing that. |
| ~11:00am | **r/golang** post (Reddit rewards a weekday morning in the US). r/golang is friendly to "I built X in Go" posts if you talk about the Go side: libraries, design, what you learned. |
| Evening | Quote-tweet your thread with the results so far ("X stars in 10 hours, top feedback was..."). |

If Show HN doesn't take off (it often doesn't, and it's partly luck), **you may repost once**, a few days later, with a different angle. HN moderators allow a repost if the first one got little attention. You can also email hn@ycombinator.com and ask about the "second chance pool".

### Wed Dec 16 to Fri Dec 18: the tail

| Day | Action |
|---|---|
| Wed | **dev.to article**, "I scanned my old side projects for leaked secrets. Here's what I found" (in posts.md). Cross-post to Hashnode/Medium using a canonical URL. |
| Wed | **r/devops** post (different angle: pre-commit and CI hygiene). |
| Thu | **r/commandline** (short, GIF-first). |
| Thu | Open the **awesome-list PRs** (see below). |
| Fri | X post: "what I learned launching tidyenv" with numbers. These recap posts often do better than the launch itself with a small audience. |

### Week of Dec 21 onward (holidays, low traffic)

- Ship v0.2 from launch feedback before Dec 23 and post the changelog. "Shipped your feature requests" is a second launch moment.
- Lobsters: only if someone you know has an invite and you're already a member. Don't ask strangers.
- Product Hunt: **skip for now.** For an OSS CLI with no audience, PH costs a full day for few installs. Revisit in January when there's social proof.
- Early January: as people come back to work and audit their setups, a "new year, rotate your keys" post is a natural hook.

---

## Channels, ranked by expected payoff for you

1. **Show HN.** Biggest single upside. A front-page Show HN for a dev CLI often brings hundreds to a few thousand stars. It's high variance, though.
2. **r/golang.** Reliable, friendly audience of about 300k. Often brings 50 to 200 stars for a solid Go tool with a good README.
3. **Newsletters** (Golang Weekly, Console.dev, TLDR, DevOps Weekly, Changelog News). Free to submit, slow to land (1 to 3 weeks), and they bring a steady tail of installs.
4. **awesome-go and other awesome-lists.** Small but permanent discovery. Check awesome-go's rules first: it requires things like a Go Report Card, pkg.go.dev docs, test coverage, and, I believe, a minimum repo age or history. Read their CONTRIBUTING before opening a PR. Also consider awesome-dotenv lists, awesome-security and awesome-cli-apps.
5. **dev.to.** Good long tail and SEO for "leaked .env secrets".
6. **X / LinkedIn.** With 400 followers, these matter mostly for credibility and friends resharing, not reach. Tag people only when it's genuinely relevant (for example, if you use charmbracelet libraries, mentioning that is fair).
7. **r/devops, r/commandline, r/netsec.** Secondary. r/netsec is strict about tool posts, so only post there with a substantive write-up, not a bare repo link.

**Read each subreddit's self-promotion rules before posting.** Several require a ratio of participation to self-promotion. Comment helpfully in r/golang this week so your account isn't a cold one.

---

## README must-haves (in this order)

1. Name plus a one-line pitch: *"Clean up your .env files and catch secrets you committed by accident. One Go binary, zero config."*
2. Demo GIF.
3. Install (brew / go install / binary).
4. Quick start: 3 commands with example output.
5. What it checks: a short list of the .env hygiene rules, plus which secret types it detects.
6. Use it in pre-commit / CI (copy-paste snippets).
7. "Found a secret? Rotate it first." A short section with links on how to rotate AWS, GitHub and Stripe keys, and how to purge history (git filter-repo) *after* rotating.
8. How it compares (gitleaks, trufflehog, dotenv-linter), honest and short.
9. Privacy: "runs fully offline, sends nothing anywhere." Say this explicitly. It's the first thing security-minded devs will want to know.
10. Contributing plus a link to good-first-issues.

---

## What to measure

Record these at the end of Tue, Wed, Fri and one week later:
- GitHub stars, plus Insights → Traffic (referrers tell you which channel worked).
- Release download counts and Homebrew installs (if you use analytics; brew taps don't give counts by default).
- Issues and PRs opened by people you don't know. This is the best signal of real usage.
- pre-commit hook / Action adoption: search GitHub for `[you]/tidyenv` in `.pre-commit-config.yaml` files after a few weeks.

**Realistic targets:** with a good README and an active launch day, 100 to 300 stars in the first week is a solid outcome. A front-page Show HN can bring 1,000 or more. Don't count on it; plan for the tail.
