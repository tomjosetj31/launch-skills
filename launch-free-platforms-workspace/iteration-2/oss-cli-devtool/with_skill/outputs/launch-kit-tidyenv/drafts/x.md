# X posts (standard account, 280 chars, all checked)

Rules for every post: attach the demo GIF/video to the first post, put the link in the first **reply** (link posts get less reach), reply to every reply, and never ask for stars.

## Tue 8 Dec: teaser (T-7)
```
Been building a small Go CLI that cleans up .env files and catches secrets that got committed by accident.

Open sourcing it properly next Tuesday.

Here's it catching a fake AWS key in a messy .env 👇
```
*Attach: the demo GIF. Use a fake key that's obviously fake (e.g. AWS's documented example key `AKIAIOSFODNN7EXAMPLE`).*

## Mon 14 Dec: tomorrow (T-1)
```
Tomorrow I'm launching tidyenv: an MIT-licensed Go CLI for the two .env problems every repo has.

1. The file is a mess (dead keys, duplicates, drift)
2. Someone committed a real key

One binary, runs locally. If you've got a repo with a crusty .env, I'd love you to break it.
```

## Tue 15 Dec ~11:00 ET: launch post (T-0)
```
tidyenv is out 🧹

A small open-source CLI (Go, MIT) that:
→ cleans up your .env files
→ catches secrets that got committed by accident

One binary, runs locally, nothing leaves your machine.

Point it at a repo and tell me what it gets wrong.
```
*Attach: the demo GIF/video. Drop "nothing leaves your machine" if `[LOCAL]` isn't confirmed.*

**Reply 1 (link):**
```
Repo + install: [REPO_URL]

[INSTALL]
```

**Reply 2 (optional, thread continues):**
```
Why I built it: [WHY]
```

**Reply 3:**
```
How it finds secrets: [DETECTION]. It's rule-based, so false positives happen. If it flags something dumb, open an issue and I'll fix it fast.
```

**Reply 4:**
```
It's not a replacement for gitleaks or GitHub push protection. It's the local, everyday check: tidy the .env, catch the leak before you push.

Feedback and issues very welcome.
```

## Tue 22 Dec: week-one retro (T+7)
```
tidyenv, one week after launch:

⭐ [N] stars
🐛 [N] issues from people I don't know
🔧 [N] PRs merged
📦 [top request]

Biggest lesson: [one honest lesson]

Thank you to everyone who tried it and told me what broke.
```
*Fill only with real numbers. If the numbers are small, post it anyway. Honest small-number retros do well with dev X.*

## During launch week (not posts, habits)
- Quote-post good feedback and fixes ("Fixed the thing @x found in 20 min, v0.x.1 is out").
- Search X for "committed .env" / "leaked api key" and reply helpfully where tidyenv genuinely fits. Not a link-drop in every thread.
