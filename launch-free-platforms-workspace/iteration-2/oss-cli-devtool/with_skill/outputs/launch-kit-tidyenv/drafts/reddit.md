# Reddit: one sub per day, a different post each

Before each post: read the sidebar (self-promo rules, flair, promo days, karma minimums). Post as a text post with the link inside, unless the sub requires link posts. Stay 2–3 hours to reply. Never ask for upvotes or stars.

---

## Wed 16 Dec, r/golang (Go-implementation angle)
**Check first:** r/golang has been routing new/small projects to a weekly pinned "Small Projects" thread. If that's still the rule, post the body below as a comment in that thread instead (drop the title).

**Title:** `I wrote a small Go CLI that cleans up .env files and flags committed secrets – feedback on the design welcome`

**Body:**
```
I kept running into [WHY], so I wrote tidyenv: [REPO_URL]

What it does:
- [CLEANUP]
- finds secrets that made it into the repo: [DETECTION], across [SCOPE]

Some Go-specific bits I'd like opinions on:
- [an implementation decision, e.g. "parsing .env myself instead of using godotenv because I needed to keep comments and ordering"]
- [another, e.g. "how I structured detection rules so they're easy to add", "keeping it a single static binary with no CGO"]
- [testing approach, e.g. "golden-file tests for the cleanup output"]

Install: [INSTALL]
MIT licensed. [LOCAL]

Code review style feedback is very welcome, especially on [specific package/file]. It's my first [real OSS release / Go CLI], so roast away.
```
*(Keep the last line only if it's true.)*

---

## Thu 17 Dec, r/devops (problem angle: leaks and drift)
**Title:** `How do you stop .env files leaking keys into git? I built a small local check and want to know what I'm missing`

**Body:**
```
Every team I've worked with has had some version of this: a .env gets committed, or a key ends up in .env.example, and someone finds out weeks later. Plus .env files that slowly fill with dead and duplicate keys nobody dares remove.

GitHub push protection and gitleaks in CI catch a lot, but [WHY / the gap you saw, e.g. "they run after the fact, and nothing helped with the messy .env itself"].

So I built tidyenv, a single Go binary that runs locally:
- [CLEANUP]
- flags secrets using [DETECTION] across [SCOPE]
- [CI] (e.g. "non-zero exit code so it works as a pre-commit hook or CI step")

[LOCAL]. MIT licensed: [REPO_URL]

Genuinely curious how others handle this: do you enforce anything on .env files, or rely only on server-side scanning? And if you try tidyenv, what false positives do you hit?
```

---

## Fri 18 Dec (morning), r/commandline (CLI ergonomics angle)
**Title:** `tidyenv – a small CLI for tidying .env files and catching secrets before they get pushed`

**Body:**
```
[GIF or asciinema link of the demo]

tidyenv is a single-binary CLI (Go, MIT): [REPO_URL]

    [INSTALL]
    tidyenv [main command]

It [CLEANUP] and warns when a secret shows up where it shouldn't ([DETECTION], [SCOPE]).

I tried to keep the output [describe: diff-style / quiet by default / colour only on TTY / JSON output for scripts]. Interested in feedback on flags and output format, since that's the part I'm least sure about.
```

---

## Fri 18 Dec (afternoon), r/coolgithubprojects (quick showcase)
**Title:** `tidyenv – clean up .env files and catch secrets committed by accident (Go, MIT)`
**Body/link:** link to `[REPO_URL]`. If text is allowed, add:
```
Small Go CLI: [CLEANUP], and flags secrets in your repo ([DETECTION]). Runs locally. Feedback and issues welcome.
```

---

## Optional, later: r/opensource
Only if the first three went well. Angle: what you learned shipping your first OSS CLI (README, releases, first issues from strangers), with tidyenv as the example. Wait until you have real lessons from launch week.
