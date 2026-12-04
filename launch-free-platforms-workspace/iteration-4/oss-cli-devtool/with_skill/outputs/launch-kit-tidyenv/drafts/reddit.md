# Reddit — tidyenv

One sub per day, each post written for that sub. Never paste the same text in two subs.

| Day | Sub | Angle |
|---|---|---|
| Wed Dec 16, ~9am ET | r/golang | Go implementation — ask for code review |
| Thu Dec 17, ~9am ET | r/commandline | CLI ergonomics, show terminal output |
| Fri Dec 18, ~9am ET | r/opensource | Looking for users + first contributors |

Before posting (do this now, Dec 4–14)
- Read each sub's sidebar/rules: self-promotion policy, flair, link rules, karma/account-age minimums. Some subs restrict project posts to specific days or threads — follow that over this schedule.
- Comment genuinely in these subs between now and launch so your account isn't a link-only account.
- Optional extra subs if the first three go well: r/coolgithubprojects (low effort), r/devops (strict about promotion — only with a value-first post).

Stay in the thread for 2–3 hours after posting. Never ask for upvotes or stars.


---

## title — r/golang (Wed Dec 16)

~~~~
I built tidyenv, a Go CLI that cleans up .env files and catches accidentally committed secrets – code feedback welcome
~~~~

## body — r/golang (Wed Dec 16)

~~~~
Hey r/golang,

I've been working on tidyenv, an open source (MIT) CLI written in Go. It does two jobs: it cleans up .env files, and it catches secrets that got committed by accident.

[1–2 sentences: why you built it – the moment this problem bit you.]

A few Go-specific bits I'd love eyes on:
- [how the .env parsing is done – hand-rolled vs. a library, and why]
- [how the secret-detection rules are defined and loaded]
- [anything you're unsure about – CLI framework choice, testing approach, error handling]

Install: [install command]
Repo: [repo URL]

It's new on GitHub (basically 0 stars), so this is very much a first outing. Honest criticism of the code and the idea is welcome – especially if you already use something else for this and think tidyenv is pointless, I'd like to hear why.
~~~~

## title — r/commandline (Thu Dec 17)

~~~~
tidyenv: a small CLI to tidy messy .env files and catch secrets that slipped into a commit
~~~~

## body — r/commandline (Thu Dec 17)

~~~~
I kept running into [your real annoyance – e.g. .env files that drift into a mess across a project, or a key that ended up in git], so I wrote a small CLI for it.

tidyenv does two things:
1. Cleans up .env files – [what that looks like in practice, e.g. before/after of a file]
2. Catches secrets that got committed by accident – [what the output looks like when it finds one]

Example:
```
$ [command]
[paste real terminal output here]
```

It's written in Go and MIT licensed. Install: [install command]
Source: [repo URL]

I'd like feedback on the CLI ergonomics in particular: flag names, default behaviour, output format, and whether [specific design decision] is what you'd expect.
~~~~

## title — r/opensource (Fri Dec 18)

~~~~
tidyenv (MIT): a Go CLI that cleans up .env files and catches committed secrets – looking for first contributors
~~~~

## body — r/opensource (Fri Dec 18)

~~~~
tidyenv is a small open source CLI, written in Go and MIT licensed. It cleans up .env files and catches secrets that got committed by accident.

Why: [1–2 sentences of your own story].

Where it's at: it's new on GitHub and I'm looking for people to try it on real projects and tell me where it breaks. If you want to contribute, I've labelled a few issues as good first issues: [link to issues]. [Mention 1–2 concrete ones, e.g. adding a detection rule for a specific provider.]

Repo: [repo URL]
Install: [install command]

Feedback on the README and first-run experience is just as useful as code – if anything is confusing in the first five minutes, that's a bug.
~~~~
