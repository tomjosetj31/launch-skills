# tidyenv: all launch copy, ready to paste

Before posting anything:
- Find-and-replace `YOURNAME` with your GitHub username.
- Swap the command names (`fix`, `scan`, `example`) and any flags for your real ones.
- Replace every `[bracketed]` item with real info. **Don't publish numbers you haven't measured.**
- Each X post is kept under 280 characters.

---

## 1. X: pre-launch warm-up (Dec 7–12)

Post one every day or two. These build context, so they shouldn't read like ads.

**Warm-up 1 (Mon Dec 7): the origin story**
> Confession: I once committed a .env with a live API key to a public repo. Found out from an automated email 40 minutes later.
>
> So I've been building a small Go CLI to make sure that never happens again. Shipping it next week.

*(Only use this if it's true. If it isn't, use the variant below.)*

> Every team I've worked on has had "the .env incident" at least once.
>
> Duplicate keys, a .env.example that's 6 months stale, and one day a real secret ends up in git history.
>
> Building a tiny Go CLI to fix all three. Shipping next week.

**Warm-up 2 (Wed Dec 9): show, don't tell**
*(Attach a short screen recording or the VHS GIF.)*
> Before / after running it on one of my old projects' .env files:
>
> - 3 duplicate keys
> - inconsistent quoting
> - .env.example missing 4 vars
>
> One command. Single Go binary, runs offline.

**Warm-up 3 (Fri Dec 11): ask for input (gets replies, which helps reach)**
> Building a .env cleanup + leaked-secret check CLI.
>
> What's the most cursed thing you've seen in a .env file? Need test cases 👀

**Warm-up 4 (Mon Dec 14): the heads-up**
> Open-sourcing tidyenv tomorrow.
>
> It cleans up messy .env files and catches secrets you committed by accident, including ones buried in git history.
>
> Go, MIT, zero config. If you've ever leaked a key, this one's for you.

---

## 2. X: launch thread (Tue Dec 15, ~9:30 AM ET, then pin it)

Attach the demo GIF to tweet 1. Put the repo link in tweet 1 *and* the last tweet.

**1/**
> I just open-sourced tidyenv 🧹
>
> A tiny Go CLI that cleans up messy .env files and catches secrets you committed by accident, even ones buried deep in git history.
>
> MIT. Single binary. Runs offline.
>
> github.com/YOURNAME/tidyenv

**2/**
> Why: every project has a .env, and every .env slowly rots.
>
> Duplicate keys. Weird quoting. A .env.example nobody updated since March.
>
> And eventually someone commits the real one.

**3/**
> `tidyenv fix`
> Sorts, dedupes, and normalizes your .env so diffs are actually readable.
>
> `tidyenv example`
> Generates a .env.example with values stripped, so new teammates know what they need.

**4/**
> `tidyenv scan`
> Checks your .env files AND your git history for real-looking secrets (AWS keys, Stripe keys, private keys, tokens…).
>
> Exits non-zero if it finds something, so it drops straight into CI or a pre-commit hook.

**5/**
> Install:
>
> brew install YOURNAME/tap/tidyenv
> go install github.com/YOURNAME/tidyenv@latest
>
> Or grab a binary from Releases (mac / linux / windows).

**6/**
> Not trying to replace gitleaks or trufflehog. Those are great for org-wide scanning.
>
> tidyenv is the everyday part: keep .env tidy, keep the example in sync, and get yelled at before a secret leaks.

**7/**
> PSA: if it finds a secret in your history, rotate it. Deleting the commit isn't enough once it's been pushed.

**8/**
> It's v0.1, so I'd genuinely love:
> ⭐ a star if it's useful
> 🐛 issues for anything it gets wrong
> 🙋 PRs (there are good-first-issues)
>
> github.com/YOURNAME/tidyenv

---

## 3. X: launch-week follow-ups

**Day 1 evening (Tue):**
> Day 1 of tidyenv:
>
> ⭐ [N] stars
> 🐛 [N] issues from people I've never met
> 🚢 shipped v0.1.1 with fixes from today's feedback
>
> Favorite comment: "[short quote]"
>
> Thank you all. Back to the issue queue.

**Social proof (whenever it happens, with permission):**
> Someone ran tidyenv on their company's monorepo today and found a live [service] key from 2023 in git history. (Rotated now.)
>
> This is exactly why I built it. github.com/YOURNAME/tidyenv

**End of week (Fri Dec 18):**
> tidyenv launch week, by the numbers:
>
> ⭐ [N] stars
> 👥 [N] contributors
> 🔀 [N] PRs merged
> 📦 [N] releases
>
> Next up: [top requested feature]. Thanks @[contributor] @[contributor] for the first PRs 🙏

**Reply templates (for people who reply to the thread):**
- To "nice, how is this different from gitleaks?" → "gitleaks is great for scanning whole repos/orgs! tidyenv is narrower: .env cleanup + keeping .env.example in sync + a leak check, in one zero-config binary. A lot of people will want both."
- To "found a bug" → "Thank you! Mind opening an issue with the (redacted) line? I'll fix it today."
- To a quote-tweet → reply with a thank-you plus one specific detail from what they said. Don't just like it.

---

## 4. Show HN (Tue Dec 15, ~8:15 AM ET)

**URL:** `https://github.com/YOURNAME/tidyenv`

**Title** (pick one; under 80 chars, no hype words, no emoji):
- `Show HN: Tidyenv – Clean up .env files and catch secrets committed to Git` ← recommended
- `Show HN: Tidyenv – A small Go CLI for .env hygiene and leaked-secret detection`
- `Show HN: I built a CLI that finds .env secrets hiding in your Git history`

**First comment (post right after submitting):**

> Hi HN, I built tidyenv after [one sentence, true story: e.g. "a teammate and I spent an afternoon rotating keys after a .env slipped into a public repo"].
>
> It's a single Go binary with three commands:
>
> - `tidyenv fix`: sorts, dedupes, and normalizes quoting/whitespace in .env files so diffs are readable.
> - `tidyenv example`: generates or updates `.env.example` with values stripped, and flags keys that are in .env but missing from the example (or the other way round).
> - `tidyenv scan`: looks for real-looking secrets in .env files and in git history (commits that added or modified any `.env*` file). It exits non-zero when it finds something, so it works as a pre-commit hook or CI step.
>
> A few things I cared about:
>
> - It runs entirely offline: no network calls, no telemetry. Your secrets never leave the machine.
> - Zero config by default. Detection rules are [regex + entropy based / describe honestly] and can be extended in `[config file name]`.
> - It's deliberately narrow. If you need org-wide scanning across every file type, gitleaks and trufflehog are excellent and more thorough. tidyenv is aimed at the everyday .env workflow, and I see it as complementary.
>
> Known limitations: [be honest, e.g. "only scans .env-style files, not secrets hardcoded in source"; "false positives on long random-looking non-secret values; there's an allowlist"].
>
> And the obvious-but-important note: if it finds something in your history, rotate the secret. Rewriting history doesn't help once it's been pushed or cloned.
>
> It's MIT licensed. I'd especially love feedback on detection false positives and false negatives. Test cases are very welcome.

**HN FAQ (prepare answers in advance):**

| Likely question | Answer outline |
|---|---|
| Why not gitleaks / trufflehog / detect-secrets? | They're broader and more thorough. tidyenv combines formatting + .env.example sync + a leak check for the .env workflow specifically, with zero config. Use both if you want. |
| Does it phone home? | No. Point to the code: no HTTP client imports, no telemetry. Link the relevant file. |
| How does detection work? / What about false positives? | Explain honestly (patterns for known providers + entropy?). Mention the allowlist/ignore mechanism. Invite test cases. |
| Does it rewrite git history? | [Answer truthfully.] If not: "No, on purpose. It tells you the commit and file; rotation is the real fix. For cleanup, git-filter-repo is the right tool." |
| Why not just use .gitignore? | .gitignore stops *future* commits of the file, but doesn't catch a secret that's already in history, a copied `.env.local`, or `.env.production` committed under a different name. And it does nothing for the formatting/example-sync part. |
| Does `fix` preserve comments / multiline values / `export` prefixes? | [Answer truthfully. Test this before launch, because someone will try it.] |
| Why Go? | Single static binary, fast startup, easy to drop into CI and pre-commit without a runtime. |

**HN rules to follow:**
- Don't ask anyone to upvote, and don't link the HN post on X or in DMs asking for votes. Voting rings get detected and the post gets buried.
- Don't post from a brand-new account if you can avoid it. If your account is new, spend 20 minutes this week leaving a few genuine comments on other threads.
- Reply to everything, calmly.

---

## 5. Reddit

Read each subreddit's rules the morning of. Some require flair or limit self-promo to a weekly thread. Post a text post (body + link), not a bare link, and stay in the comments.

### r/golang (Tue Dec 15, ~11 AM ET)

**Title:** `I built tidyenv: a CLI to clean up .env files and catch secrets committed to git (feedback welcome)`

**Body:**
> Hey r/golang, I've been working on a small CLI and just open-sourced it: https://github.com/YOURNAME/tidyenv
>
> **What it does:**
> - `tidyenv fix`: sorts, dedupes, and normalizes .env files
> - `tidyenv example`: keeps `.env.example` in sync (values stripped)
> - `tidyenv scan`: finds real-looking secrets in .env files and in git history, and exits non-zero for CI/pre-commit
>
> **Go-specific bits you might find interesting:**
> - [e.g. "Reads git history with go-git, so it doesn't shell out to git" / "uses os/exec + git log; here's why"]
> - [e.g. "Parser is hand-written to preserve comments and ordering when fixing"]
> - [e.g. "CLI built with cobra / plain flag package"]
> - Releases built with GoReleaser (brew tap + binaries)
>
> It's v0.1 and MIT licensed. I'd really appreciate code review, especially on [the parser / the git history walk / however you structured detection]. Happy to answer anything.

*(r/golang responds well to talking about implementation. Fill in the Go bits with real details. That's what earns upvotes there.)*

### r/devops (Wed Dec 16, ~10 AM ET)

**Title:** `Open-sourced a small tool that fails CI when a real secret lands in a .env file (or is already in git history)`

**Body:**
> We've all seen it: someone commits `.env.production`, and the key sits in git history for months before anyone notices.
>
> I built **tidyenv** (Go, MIT, single binary) to cover the .env side of that:
>
> - `tidyenv scan` checks .env files and git history for real-looking secrets, and exits non-zero → drop it into a pipeline or pre-commit
> - `tidyenv example` keeps `.env.example` in sync so onboarding doesn't break
> - `tidyenv fix` normalizes formatting so .env diffs are reviewable
>
> GitHub Action:
> ```yaml
> - uses: YOURNAME/tidyenv@v0
>   with:
>     command: scan
> ```
> pre-commit:
> ```yaml
> - repo: https://github.com/YOURNAME/tidyenv
>   rev: v0.1.0
>   hooks:
>     - id: tidyenv-scan
> ```
>
> Runs fully offline. It isn't a replacement for gitleaks/trufflehog org-wide scanning. It's the lightweight .env-specific layer.
>
> Repo: https://github.com/YOURNAME/tidyenv. I'd love to hear how you'd want it to fit in your pipelines.

*(Make sure the Action and pre-commit snippets match what you actually ship.)*

### r/commandline (Thu Dec 17)

**Title:** `tidyenv: tidy your .env files and catch leaked secrets from the terminal [Go, MIT]`

**Body:** Upload or embed the GIF first, then:
> Small CLI I just released. It sorts/dedupes .env files, generates .env.example, and scans git history for secrets you committed by accident. Single binary, no config.
>
> `brew install YOURNAME/tap/tidyenv`
>
> https://github.com/YOURNAME/tidyenv. Feedback welcome!

---

## 6. LinkedIn (optional, Tue Dec 15)

> I just open-sourced my first developer tool: **tidyenv**.
>
> It's a small command-line tool that cleans up `.env` configuration files and catches secrets (API keys, tokens, passwords) that were accidentally committed to git, including ones buried in old history.
>
> Leaked credentials in repos are one of the most common, and most avoidable, security incidents. I wanted something zero-config that any team can drop into CI in five minutes.
>
> It's free and MIT licensed: github.com/YOURNAME/tidyenv
>
> If your team deals with this, I'd love your feedback. And a ⭐ on GitHub helps a lot more than you'd think for a new open-source project.

---

## 7. Blog / dev.to post (Thu Dec 17)

**Title options:**
- `You probably have a secret in your git history. Here's how to check in 10 seconds.` ← best for search and clicks
- `Why I built tidyenv, a tiny CLI for .env hygiene`

**Tags (dev.to):** `go`, `security`, `devops`, `opensource`

**Draft:**

> # You probably have a secret in your git history. Here's how to check in 10 seconds.
>
> Adding `.env` to `.gitignore` is one of the first things we learn. And yet leaked credentials in git repos remain one of the most common security mistakes out there, because `.gitignore` only protects you going forward.
>
> It doesn't help when:
> - the `.env` was committed *before* someone added the ignore rule
> - someone commits `.env.production`, `.env.local.bak`, or `config.env`
> - a real key gets pasted into `.env.example` "just for a sec"
>
> Once it's pushed, it's in every clone, fork and CI cache. Deleting it in a new commit doesn't remove it from history.
>
> ## Check your repo
>
> I built a small open-source tool for this called **tidyenv**:
>
> ```bash
> brew install YOURNAME/tap/tidyenv   # or: go install github.com/YOURNAME/tidyenv@latest
> cd your-repo
> tidyenv scan
> ```
>
> [Screenshot of real output with a FAKE key, e.g. AKIAIOSFODNN7EXAMPLE]
>
> It walks your git history for any `.env`-style files and flags values that look like real secrets: cloud keys, payment provider keys, private keys, tokens. Everything runs locally. Nothing leaves your machine.
>
> ## If it finds something
>
> 1. **Rotate the secret first.** Assume it's compromised. This is the only step that actually fixes the problem.
> 2. Then, optionally, clean history with `git filter-repo` (and tell collaborators to re-clone).
> 3. Add `tidyenv scan` to pre-commit or CI so it doesn't happen again (snippets below).
>
> ## The other half: .env files rot
>
> While building this I realized the leak is usually the *last* symptom of a messy .env workflow. Duplicate keys, inconsistent quoting, and a `.env.example` that no longer matches reality all lead to people sharing real .env files over Slack, and then committing them.
>
> So tidyenv also does:
> - `tidyenv fix`: sort, dedupe, normalize
> - `tidyenv example`: regenerate `.env.example` with values stripped, and warn about keys missing from either file
>
> ## Add it to CI / pre-commit
>
> [Paste the same GitHub Action + pre-commit snippets as in the r/devops post.]
>
> ## How it compares
>
> If you need broad, org-wide secret scanning across all file types, use gitleaks or trufflehog. They're excellent. tidyenv is intentionally narrow: the everyday .env workflow, zero config, one binary. Plenty of teams will want both.
>
> ## Try it, break it, tell me
>
> It's v0.1, MIT licensed, and I'd love issues, especially false positives and false negatives: **github.com/YOURNAME/tidyenv**
>
> If it saves you from a bad day, a ⭐ helps other people find it.

---

## 8. Newsletter submissions (send Dec 8–10)

Keep these short. Editors skim.

**Golang Weekly / general Go newsletters**
> Subject: tidyenv: Go CLI for .env cleanup + leaked secret detection
>
> Hi! I'm releasing tidyenv on Dec 15, a small MIT-licensed Go CLI that tidies .env files (sort/dedupe/normalize), keeps .env.example in sync, and scans git history for secrets committed by accident. Single static binary, offline, built with GoReleaser.
>
> https://github.com/YOURNAME/tidyenv
>
> Thought it might fit a tools/libraries slot. Thanks for the newsletter!
> [Your name]

**Console.dev / Changelog News / DevOps Weekly / TLDR**
> **tidyenv**: an open-source CLI that cleans up messy .env files, keeps .env.example in sync, and catches secrets accidentally committed to git (including old history). Single Go binary, zero config, runs offline, works as a pre-commit hook or GitHub Action. MIT. https://github.com/YOURNAME/tidyenv

---

## 9. DM to early testers (send Dec 10–11)

> Hey [name]! I'm open-sourcing a small CLI next Tuesday called tidyenv. It cleans up .env files and catches secrets that got committed to git by accident.
>
> Would you be up for running it on one of your repos before then and telling me what's broken or confusing? Even one sentence of feedback (or a GitHub issue) would help a ton.
>
> `go install github.com/YOURNAME/tidyenv@latest` → `tidyenv scan`
>
> No pressure at all. Thanks!

*(Don't mention HN or ask for votes. If they like it, they'll star it on their own. You can say "a star would mean a lot" after they've tried it.)*

---

## 10. GitHub release notes: v0.1.0

> ## tidyenv v0.1.0 🧹
>
> First public release! tidyenv cleans up `.env` files and catches secrets you committed by accident.
>
> ### Features
> - `tidyenv fix`: sort, dedupe, and normalize quoting/whitespace (preserves comments)
> - `tidyenv example`: generate/update `.env.example` with values stripped; warn on drift
> - `tidyenv scan`: detect real-looking secrets in `.env*` files and git history; non-zero exit on findings
> - Pre-commit hook and GitHub Action
> - Runs fully offline, no telemetry
>
> ### Install
> ```
> brew install YOURNAME/tap/tidyenv
> go install github.com/YOURNAME/tidyenv@latest
> ```
> Or download a binary below (macOS, Linux, Windows; amd64 and arm64).
>
> ### Found a secret?
> Rotate it. Removing it from history is not enough once it's been pushed.
>
> Feedback and issues very welcome, especially false positives/negatives.

---

## 11. README top section (paste above your existing content)

```markdown
# tidyenv 🧹

**Clean up messy `.env` files and catch secrets you committed by accident.**

![tidyenv demo](./demo.gif)

[![Go Report Card](https://goreportcard.com/badge/github.com/YOURNAME/tidyenv)](https://goreportcard.com/report/github.com/YOURNAME/tidyenv)
[![CI](https://github.com/YOURNAME/tidyenv/actions/workflows/ci.yml/badge.svg)](https://github.com/YOURNAME/tidyenv/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

- 🧽 **`tidyenv fix`**: sort, dedupe and normalize `.env` files
- 📄 **`tidyenv example`**: keep `.env.example` in sync, values stripped
- 🔍 **`tidyenv scan`**: find secrets in `.env` files *and* git history (CI-friendly exit codes)
- 🔒 Runs 100% offline. No telemetry. Single binary, zero config.

## Install

    brew install YOURNAME/tap/tidyenv
    # or
    go install github.com/YOURNAME/tidyenv@latest

## 30-second quickstart

    cd your-project
    tidyenv scan      # anything leaked?
    tidyenv fix       # tidy .env
    tidyenv example   # regenerate .env.example
```
