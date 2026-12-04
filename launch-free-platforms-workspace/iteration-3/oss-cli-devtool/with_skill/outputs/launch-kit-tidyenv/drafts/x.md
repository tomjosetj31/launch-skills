# X posts

400 followers won't make the launch on their own, so X plays a supporting role: warm up your followers, give HN and Reddit visitors a human to follow, and get reposted by Go and devtools people. The demo GIF does most of the work. Post it natively, don't link to it.

All posts fit the standard 280-char limit (URLs count as 23).

---

## Tue 8 Dec: teaser (195)
```
Most .env files I've opened are a mess: stale keys, duplicates, and the occasional real API key that got committed.

I've been building a small open-source CLI to fix that. Shipping it next week.
```

## Thu 10 Dec: sneak peek with GIF (167)
```
Sneak peek of tidyenv: point it at a repo, it tidies the .env and flags secrets that were committed by accident.

Written in Go, MIT licensed. Out Tuesday.

[demo GIF]
```

---

## Tue 15 Dec, ~8:30 ET: launch thread (post after Show HN is up)

**1/5** (attach the demo GIF)
```
I just released tidyenv: a free, open-source CLI that cleans up .env files and catches secrets that got committed by accident.

Point it at a repo. Written in Go, MIT licensed.

[demo GIF]
```

**2/5**
```
Why: [your real story in 1-2 sentences, e.g. I found a live key in a repo's history that had been there for months].

[Why not just gitleaks? Your honest one-liner, e.g. I wanted one small tool for the whole .env side of things.]
```

**3/5** (attach a screenshot of real output)
```
What it does today:

- [cleanup feature 1]
- [cleanup feature 2]
- flags secrets committed by accident ([what it scans])

[screenshot of output]
```

**4/5**
```
What it doesn't do: rotate keys. If tidyenv finds a secret that was already pushed, treat it as leaked and rotate it. Deleting it isn't enough.
```

**5/5**
```
Try it on one of your repos and tell me what it gets wrong. False positives and missed cases are the most useful feedback right now.

Install + docs: https://github.com/you/tidyenv
```
Replace the URL with your repo. The link sits at the end of the thread, not in post 1, because link posts are widely reported to get less reach.

**Don't link the HN thread** and don't say "go upvote". Link the repo. If people want to join the HN discussion they'll find it. Sending a wave of votes from one link is exactly what HN penalizes.

---

## Wed 16 Dec: 24-hour follow-up (fill with real numbers, or skip if they're tiny)
```
24 hours of tidyenv: [N] people opened issues, [N] PRs, and [most interesting bug someone found].

Thanks to everyone who ran it on a real repo. Fix for [issue] ships today.
```

## Through launch week
- Quote-post good feedback and any interesting issue someone opens.
- Reply to every reply.
- When you ship a fix from launch feedback, post a short "fixed in v[x.y.z], thanks @[person]" (only tag people who are fine being tagged).
- Tag a tool or person only when it's genuinely relevant. No mass-tagging.

## Week of 4 Jan: retrospective (opener; expand to a thread with real numbers)
```
Launched my first open-source tool 3 weeks ago with 400 followers and no list.

What happened with tidyenv: [stars], [issues], [contributors], [what drove most of it: HN / Reddit / X].

What I'd do differently 👇
```
Only post this if the numbers are interesting or the lessons are honest. "Here's what didn't work" posts do well too.
