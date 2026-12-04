# tidyenv launch copy

Everything in `[brackets]` is a placeholder. Swap in the real command names, output, numbers and links before posting. Times are US Eastern.

Repo link used throughout: `https://github.com/[you]/tidyenv`

---

## 1. Show HN (Tue Dec 15, 8:00 to 8:30am ET)

**Title** (HN allows 80 characters; this one is 79):

```
Show HN: Tidyenv – Clean up .env files and catch accidentally committed secrets
```

Alternative (72 characters):
```
Show HN: Tidyenv – a Go CLI that tidies .env files and finds leaked keys
```

**URL:** `https://github.com/[you]/tidyenv`
(Leave the text box empty when you give a URL. Post the text below as your first comment straight away.)

**First comment (maker comment):**

```
Hi HN, I built tidyenv after [the real story, e.g.: finding a live Stripe key
in a .env.backup file that had been sitting in a side project's git history
for two years].

It does two things:

1. Tidies .env files: finds duplicate keys, malformed lines, inconsistent
   quoting, and keys that exist in .env but not in .env.example (and vice
   versa). `tidyenv fix` rewrites the file in place, keeping comments.

2. Catches secrets that got committed: it scans tracked files and git history
   for things that look like real credentials (AWS, GitHub tokens, Stripe,
   private keys, [others]) and tells you which commit introduced them.

Quick try:

  brew install [you]/tap/tidyenv     # or: go install github.com/[you]/tidyenv@latest
  cd your-project && tidyenv scan

It's a single Go binary, needs no config, runs fully offline and sends nothing
anywhere. MIT licensed. There's a pre-commit hook if you want it to run on
every commit.

How it relates to existing tools: gitleaks and trufflehog are excellent, much
more thorough secret scanners, and if you need broad detector coverage in CI
you should use them. tidyenv is narrower and aimed at the local .env workflow:
it keeps env files sane and catches the classic "oops, committed .env" mistake
before or right after it happens. dotenv-linter covers part of the hygiene
side; tidyenv combines both in one step.

One important note: if it finds a secret in your history, rotate the secret.
Rewriting history doesn't help once it has been pushed.

Things I'm unsure about and would love feedback on:
- false positives (the detectors are [regex + entropy]; how noisy is it on your repos?)
- whether `fix` should be opt-in per rule
- what else in your .env workflow annoys you

Happy to answer anything.
```

**Prepared replies** (adapt; don't paste them word for word):

- *"Why not just gitleaks?"* → "Honestly, for CI-level secret scanning, gitleaks is the better choice and I use it too. tidyenv is for the local loop: it fixes the .env file itself (dupes, missing example keys, formatting) and catches the obvious committed-.env case. Different job, some overlap."
- *"Regex secret detection is noisy."* → "Agreed, and it's the part I most want to improve. Right now it's [approach]. If you hit a false positive, an issue with the (redacted) pattern would help a lot. There's also `# tidyenv:ignore` [if true]."
- *"Does it phone home?"* → "No. No network calls at all; you can check [file/package]. Running it with the network off works."
- *"Why Go?"* → "Single static binary, easy cross-compiling with GoReleaser, quick startup for a pre-commit hook."
- A bug report → "Good catch, thanks. Fixing now." Then actually ship v0.1.1 and reply with the link.

---

## 2. X / Twitter

### Pre-launch posts (Mon Dec 7 to Fri Dec 11), pick 3 or 4

**Mon Dec 7, war story:**
```
I once found a live API key in a repo I'd made public 2 years earlier.

It was in .env.backup. Not even .env. The backup.

So I built a tool that catches that. Launching it next Tuesday. 🧵 soon
```
(Drop the emoji if it's not your style. Replace the story with your real one; it needs to be true.)

**Wed Dec 9, GIF teaser:**
```
tidyenv: one command that cleans up your .env and tells you if you've ever
committed a secret.

[GIF]

Open source, written in Go, launching Tuesday.
```

**Thu Dec 10, ask:**
```
Quick poll for devs: have you ever committed a .env file by accident?

- yes, and caught it
- yes, and found out later 😬
- never (sure)
- I don't use .env
```
(X polls do well with small accounts. On launch day, reply to the poll with the link.)

**Fri Dec 11, behind the scenes:**
```
Things I learned building a secret detector for .env files:

1. Entropy checks alone flag every UUID in existence
2. [real learning]
3. [real learning]

Shipping it Tuesday, open source.
```

### Launch thread (Tue Dec 15, about 8:30am ET)

**1/**
```
I just open-sourced tidyenv 🧹

A tiny Go CLI that:
→ cleans up messy .env files
→ catches secrets you committed by accident (even ones deep in git history)

One binary. No config. Runs offline.

[GIF]
```

**2/**
```
Why: every project I've worked on had a .env that was
- full of duplicate keys
- out of sync with .env.example
- one `git add .` away from leaking something

and I've seen that last one happen for real. [one-line story]
```

**3/**
```
Try it in 10 seconds:

brew install [you]/tap/tidyenv
cd your-project
tidyenv scan

[screenshot of output]
```

**4/**
```
Want it on every commit? There's a pre-commit hook:

- repo: https://github.com/[you]/tidyenv
  rev: v0.1.0
  hooks:
    - id: tidyenv
```

**5/**
```
It's MIT licensed and very early. I'd really like:
- false positive reports
- rules you wish it had
- a ⭐ if it's useful

https://github.com/[you]/tidyenv
```

Then pin the thread. In the evening, quote-tweet it:
```
tidyenv day 1: [N] stars, [N] issues from strangers, and [best piece of feedback].
Thanks everyone who tried it. v0.1.1 already shipped with [fix].
```

### Fri Dec 18 recap
```
I launched an open source CLI this week with 400 followers and no email list.

What worked:
- [channel]: [N] stars
- [channel]: [N] stars
What didn't:
- [honest thing]

Biggest lesson: [lesson]

The tool: https://github.com/[you]/tidyenv
```

---

## 3. LinkedIn (Tue Dec 15, about 8:30am ET)

```
I just open-sourced a small tool I've wanted for years: tidyenv.

It's a command-line tool that cleans up .env files (duplicates, formatting,
drift from .env.example) and catches API keys and secrets that were committed
to git by accident, including ones buried in old commits.

Why it matters: leaked credentials in git history are still one of the most
common ways real breaches start, and it's almost always an honest mistake.

- Single binary, no config, runs fully offline
- Works as a pre-commit hook
- Free and MIT licensed

If your team uses .env files, I'd love for you to try it and tell me what's
missing: https://github.com/[you]/tidyenv

#opensource #golang #devops #security
```

---

## 4. Reddit

### r/golang (Tue Dec 15, about 11am ET)

**Title:**
```
I built tidyenv, a CLI that tidies .env files and finds secrets committed to git history
```

**Body:**
```
Hey r/golang, I've been working on tidyenv, an MIT-licensed CLI that:

- normalizes .env files (dupes, quoting, malformed lines, drift vs .env.example)
- scans the working tree and git history for committed secrets

Repo: https://github.com/[you]/tidyenv

Some Go-specific bits that might be interesting:
- [git access: go-git vs shelling out to git, and why you chose it]
- [how you parse .env while keeping comments and ordering]
- [concurrency for scanning history, e.g. worker pool over commits]
- Releases via GoReleaser, single static binary, [N] ms on a [size] repo

I'd especially like feedback on [the parser / the CLI structure (cobra? stdlib
flag?) / testing approach]. Code review welcome, be brutal.
```
(r/golang likes code-level discussion. Lead with that, not marketing.)

### r/devops (Wed Dec 16, morning ET)

**Title:**
```
Pre-commit hook to stop .env files and secrets leaking into git (open source)
```

**Body:**
```
We kept having the same two problems: .env files drifting from .env.example
(new dev clones repo, nothing works), and the occasional credential sneaking
into a commit.

I wrote tidyenv to handle both locally, before CI ever sees it:

  tidyenv check --staged   # in pre-commit: fail if a secret is staged
  tidyenv scan --history   # one-off audit of the whole repo history
  tidyenv fix              # normalize .env, sync keys with .env.example

It isn't meant to replace gitleaks/trufflehog in CI. It's the cheap first line
of defense on the laptop. Offline, single binary, MIT.

https://github.com/[you]/tidyenv

Curious how other teams handle .env.example drift. Do you generate it, lint it,
or just hope?
```

### r/commandline (Thu Dec 17)

**Title:**
```
tidyenv: clean up .env files and catch committed secrets from the terminal
```
**Body:** the GIF, the 3-line install and usage, the repo link. Keep it short; this sub is GIF-driven.

---

## 5. dev.to article (Wed Dec 16)

**Title:** `I scanned my old side projects for leaked secrets. Here's what I found.`
**Tags:** `#go #security #opensource #devops`
**Cover image:** the social preview image or a still from the GIF.

```markdown
Last month I went through [N] of my old repos looking for one thing: secrets
I'd committed by accident.

I found [N]. [Describe honestly and redacted: e.g. "two AWS keys (both already
dead, thankfully), a Postgres URL with a password, and a Slack webhook that
still worked."]

None of them were in `.env` itself. I'd always gitignored that. They were in:

- `.env.backup`
- `.env.local.old`
- a `docker-compose.override.yml`
- [real example]

## Why this keeps happening

[2 or 3 short paragraphs: .gitignore only covers the exact filename; copies and
backups slip through; `git add .`; once pushed, it's in history forever, even
after you delete the file.]

## What to do if you find one

1. **Rotate the key first.** Assume it's compromised. Deleting the file or
   rewriting history does not un-leak it.
2. Then clean history if you need to (`git filter-repo`).
3. Then stop it happening again.

## The tool I built for step 3

I turned the scripts I wrote for this into **tidyenv**, an open source Go CLI:

[GIF]

    brew install [you]/tap/tidyenv
    tidyenv scan            # current files
    tidyenv scan --history  # every commit
    tidyenv fix             # tidy the .env itself

It also cleans up the .env files themselves: duplicate keys, broken lines,
keys missing from `.env.example`. Those were the bugs that actually cost me
the most time day to day.

Add it as a pre-commit hook:

    - repo: https://github.com/[you]/tidyenv
      rev: v0.1.0
      hooks:
        - id: tidyenv

## How it compares

[Short and honest paragraph on gitleaks / trufflehog / dotenv-linter.]

## Try it on your own repos

It's MIT, offline, and very new. I'd love false-positive reports and feature
ideas: https://github.com/[you]/tidyenv

What did *you* find? Let me know in the comments.
```

---

## 6. Warm-up DMs (Mon Dec 7 to Wed Dec 9)

```
Hey [name], quick favor if you have 5 minutes: I built a small open source
CLI that cleans up .env files and catches committed secrets. Would you run it
on one of your repos and tell me what's confusing or broken?

brew install [you]/tap/tidyenv && tidyenv scan

Honest feedback > nice feedback. I'm launching it next Tuesday.
```

**Launch day follow-up:**
```
It's live! https://github.com/[you]/tidyenv
Also on HN here if you want to join the discussion: [HN link]
Thanks again for testing it last week, [specific thing they suggested] made it in.
```
(Don't ask for upvotes. Sharing a link and letting people decide is fine.)

---

## 7. Newsletter submissions (send Fri Dec 11 or launch day)

Targets: **Golang Weekly** (Cooper Press submission form/email), **Console.dev** (devtools newsletter, has a submit form), **TLDR** (submit form), **DevOps Weekly**, **Changelog News** (submit form), **Go Time / Changelog** "news" submissions. Check each site for its current submission method.

```
Subject: tidyenv: open source Go CLI for .env hygiene + committed-secret detection

Hi [name],

I recently released tidyenv, an MIT-licensed Go CLI that cleans up .env files
(duplicates, formatting, drift from .env.example) and detects secrets that were
committed to git, including in history. Single binary, offline, works as a
pre-commit hook.

Repo: https://github.com/[you]/tidyenv
Demo GIF: [link]

Thought it might suit [newsletter]'s readers. Happy to provide anything else.

Thanks,
[Name]
```

---

## 8. Awesome-list PRs (Thu Dec 17)

PR line format (match each list's existing style):
```
- [tidyenv](https://github.com/[you]/tidyenv) - Clean up .env files and detect secrets committed to git.
```
Candidates: `avelino/awesome-go` (Security section; **read CONTRIBUTING first**, as they have quality bars and may want the repo to have some age and history), `agarrharr/awesome-cli-apps`, `sbilly/awesome-security` and similar, plus any dotenv/secret-management awesome-lists.
