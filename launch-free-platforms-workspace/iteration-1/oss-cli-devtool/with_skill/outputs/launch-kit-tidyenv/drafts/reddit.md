# Reddit: three posts, three days, each written differently

Before posting anywhere: read each sub's sidebar/wiki rules (self-promo ratio, flair, promo days, account age/karma minimums). Comment genuinely in each sub during the week before. Never ask for upvotes or use alt accounts. Stay 2 to 3 hours after posting to reply.

---

## r/golang
**When:** Wed 16 Dec, ~9am ET

**Angle:** Code- and implementation-focused. r/golang readers like seeing how it's built and getting asked for code review. Check the sidebar: some Go subs require project posts to have source available (yours does) and may restrict promo frequency.

### Title
```text
I wrote a small Go CLI that cleans up .env files and checks git history for leaked values - feedback on the code welcome
```

### Body
```text
I kept running into the same two problems on projects: .env files full of duplicate keys and stale entries, and the occasional secret that ended up in git because someone committed .env for a minute and then removed it.

So I built tidyenv. It's a single binary with two commands:

- `tidyenv fix` - dedupes keys, normalises quoting, sorts, and regenerates .env.example with values stripped
- `tidyenv scan` - checks the working tree and git history for tracked .env files and for your actual local values showing up anywhere

A few Go-specific things that might be interesting here:

- History walking uses go-git, so there's no shell-out to git. [The tricky part was X - e.g. keeping memory flat on repos with a long history; I ended up streaming commits instead of loading the tree for each one.]
- The .env parser is hand-written rather than using an existing library, because I needed to preserve comments and ordering for the rewrite. [Mention anything you learned.]
- Releases are built with goreleaser; there's a Homebrew tap and `go install` works.

Repo (MIT): https://github.com/[you]/tidyenv

I'd really like feedback on the code structure and the parser - it's my first Go project of this size and I'm sure some of it isn't idiomatic. Issues and PRs are welcome; I've tagged a few good-first-issues.

[If HN feedback led to a fix yesterday, add one line: "Shipped v1.0.1 this morning based on feedback about X."]
```

---

## r/devops
**When:** Thu 17 Dec, ~9am ET

**Angle:** Framed as a genuine question about practice. r/devops is strict on vendor promo; if the rules push tools into a weekly thread, post there instead. Being open source and free helps, but follow the rules to the letter.

### Title
```text
How do you stop .env values leaking into git history? I built a pre-commit check and want to know what I'm missing
```

### Body
```text
Most of the secret leaks I've had to clean up weren't clever - someone committed .env "temporarily", removed it in the next commit, and the key sat in history until someone noticed.

The general scanners (gitleaks, trufflehog) are great, but on small teams I found nobody set them up, and their regex rules miss custom internal tokens. So I built something narrower: tidyenv, an open-source Go CLI that

- reads your local .env and checks whether any of those exact values appear anywhere in the repo or its history
- flags any .env file that was ever tracked
- keeps .env.example in sync (keys only) so people stop committing the real file to "show what's needed"
- has `--check` mode that exits non-zero, so it drops into pre-commit or a CI step

Pre-commit example:

```
- repo: https://github.com/[you]/tidyenv
  rev: v1.0.0
  hooks:
    - id: tidyenv-scan
```

It makes no network calls and only prints a short prefix of any matched value.

Repo (MIT): https://github.com/[you]/tidyenv

Genuine question for this sub: what does your team actually do here? Pre-commit hooks, CI scanning, a secrets manager so .env barely exists? I'd like to know whether this is useful in real pipelines or only on laptops, and what would stop you adopting it.
```

---

## r/commandline
**When:** Fri 18 Dec, ~9am ET

**Angle:** Demo-first. Upload the GIF as the post media if the sub allows image posts with text, otherwise link it at the top. Replace the sample output with real output.

### Title
```text
tidyenv: a single-binary CLI to tidy .env files and find secrets you committed by accident
```

### Body
```text
Small tool I've been working on. [GIF of `tidyenv fix` then `tidyenv scan` here]

```
$ tidyenv fix
  removed 3 duplicate keys (DATABASE_URL, STRIPE_KEY, DEBUG)
  sorted 41 keys, normalised quoting on 6
  updated .env.example (+2 keys, -1 key)

$ tidyenv scan
  .env was tracked in 2 commits (a1b2c3d, 9f8e7d6)
  STRIPE_KEY value (sk_live_4f...) found in config/old.yml @ 9f8e7d6
  -> rotate this key; removing it from history is not enough
```

[Replace the sample above with real output from your binary.]

- One static binary, no runtime deps, no network calls
- `--check` exits non-zero for scripts, hooks and CI
- `--json` output if you want to pipe it somewhere
- Install: `brew install [you]/tap/tidyenv` or `go install github.com/[you]/tidyenv@latest`

MIT, written in Go: https://github.com/[you]/tidyenv

Feedback on the flag names and output format is the thing I'd most like - I went back and forth on whether `fix` should rewrite in place by default.
```

---

## Optional, early January
- **r/opensource** and **r/coolgithubprojects**: short story-led post ("I open-sourced a tool after finding a leaked key in an old commit, here's what I learned in the first month"), with real numbers from the retro.
