# X

With 400 followers, X won't create the spike. Its job is to give people from HN and Reddit something to share, show you're actively maintaining it, and let you quote-post good feedback. Native GIF/video in the first post; the link goes in a reply or the last thread post (posts with links reportedly get less reach). Tag people only if genuinely relevant (e.g. if you use `vhs` or goreleaser, a thank-you tag in a reply is fine).

All posts are 280 chars or fewer on a standard account (checked; URLs counted as 23). Post 2/6 contains a placeholder, so re-check its length after you fill it in.

## Teaser: Tue 8 Dec (attach the demo GIF)
```text
Found a live API key in a repo's git history last month. Someone had committed .env "for a sec" a year ago.

So I built a tiny Go CLI that cleans up .env files and checks your history for exactly that.

Open-sourcing it properly next Tuesday. Here's a preview:
```

## Launch thread: Tue 15 Dec, ~1pm ET (after the HN morning)
Do not link to the HN post or mention voting.

### Launch thread 1/6, attach GIF/video
```text
Committing .env "just for a second" means the secret is in git history forever.

I built tidyenv: one Go binary that
- tidies your .env (dupes, quoting, sorting)
- keeps .env.example in sync
- finds your real .env values anywhere in git history

Open source, MIT. Demo:
```

### 2/6
```text
Why: [your incident in one or two lines - e.g. I found a production key in an old commit on a client project. It had been "deleted" the next day. Nobody had rotated it.]
```

### 3/6, screenshot of fix output
```text
tidyenv fix

Removes duplicate keys (and tells you which value was actually winning), normalises quoting, sorts keys, flags empty values, and rewrites .env.example with the values stripped.

No more "works on my machine because my .env has a key yours doesn't".
```

### 4/6, screenshot of scan output
```text
tidyenv scan

Because it reads your local .env, it searches git history for your actual values, not just regex patterns. Custom internal tokens get caught too.

It prints only a short prefix of anything it finds, makes zero network calls, and tells you to rotate.
```

### 5/6
```text
Both commands have --check, which exits non-zero, so you can drop it into a pre-commit hook or a CI step and never think about it again.

Install:
brew install [you]/tap/tidyenv
or
go install github.com/[you]/tidyenv@latest
```

### 6/6
```text
Repo: https://github.com/[you]/tidyenv

It's v1, so I want to hear what breaks: weird .env syntax, false positives, missing flags. Issues and PRs very welcome, and there are a few good-first-issues tagged if you want to contribute.
```

## Mid-week standalone post (Mon 21 Dec, link in first reply)
```text
Quick check worth running on any repo you've worked on:

Did a .env file ever get committed, even for one commit?

tidyenv scan tells you in a few seconds, and which values leaked. Free, open source, single binary. Link below.
```

First reply: `https://github.com/[you]/tidyenv`

## Retro: Tue 22 Dec (fill in real numbers; leave out any you don't have)
```text
tidyenv, one week after launch:

- [N] GitHub stars (from ~0)
- [N] release downloads
- [N] issues opened, [N] PRs merged from people I've never met
- biggest lesson: [one honest lesson]

Thanks to everyone who tried it and told me what broke.
```

## Through the week
- Reply to every reply. Quote-post useful feedback ("great catch, fixed in v1.0.1").
- Search X for "committed .env", "leaked api key", "dotenv" and join genuinely, only mentioning tidyenv where it actually answers the question.
