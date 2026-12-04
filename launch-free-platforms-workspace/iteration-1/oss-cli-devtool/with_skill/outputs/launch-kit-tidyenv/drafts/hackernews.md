# Hacker News: Show HN

**When:** Tue 15 Dec 2026, 8:00 to 9:00am ET. Be online until at least 1pm ET.
**URL field:** https://github.com/[you]/tidyenv (the repo, not a landing page)
**Text field:** leave empty. Post the explanation as the first comment immediately after submitting.

## Title (78/80 chars)
```text
Show HN: Tidyenv – A Go CLI that tidies .env files and finds committed secrets
```

Alternative if you prefer the story form (check length):
`Show HN: I built a CLI to find .env values that leaked into git history`

## First comment (paste within a minute of submitting)
```text
Hi HN, I'm [name]. I built tidyenv after [the specific incident - e.g. finding a live Stripe key in a repo's history six months after someone committed .env "just for a sec"].

It's a single Go binary that does two related jobs:

1. `tidyenv fix` cleans up .env files: removes duplicate keys (and tells you which value was winning), normalises quoting and whitespace, sorts keys, flags empty values, and regenerates .env.example with the values stripped so it stops drifting from the real file.

2. `tidyenv scan` looks for secrets that were committed by accident - .env files that were tracked at some point, plus the actual values from your local .env showing up anywhere in the working tree or git history.

How it works: the scanner walks history with go-git, so there's no dependency on a git binary. Because it knows your real local values, it can search for those exact strings instead of relying only on regexes and entropy, which keeps false positives low for the .env case. It never prints full values (only a short prefix and the commit/file/line), and it makes no network calls.

Both commands have a `--check` mode that exits non-zero, so it works as a pre-commit hook or CI step.

What it isn't: a general-purpose secret scanner. If you need org-wide scanning with hundreds of provider-specific rules, gitleaks and trufflehog are the right tools. tidyenv is deliberately narrow: the .env file itself, and the leaks that come from it. Also, if it finds something, rewriting history isn't enough - rotate the key. The output says so.

Known limitations: [e.g. no support yet for multi-line values / .env.* variants beyond .env.local and .env.production; Windows is lightly tested].

It's MIT-licensed. Install with `brew install [you]/tap/tidyenv` or `go install github.com/[you]/tidyenv@latest`.

I'd appreciate feedback, particularly on the scan output format and any .env edge cases that break the parser.
```

Fill the `[brackets]` with real details. A concrete, true incident in the first line is the single biggest improvement you can make.

## Prepared answers (have these ready, don't paste verbatim)
- **"Why not gitleaks/trufflehog?"** Agree they're excellent. tidyenv is narrower: it knows your real values (catches custom tokens), fixes the .env itself, and is zero-config. Many people could run both.
- **"Searching for my real secrets sounds dangerous."** It reads the local file, compares in memory, makes no network calls, and prints only a prefix. Point to the code path.
- **"Just use a secrets manager."** Agree that's the better end state. tidyenv is for the many teams that still have .env files today.
- **False positives / short values:** explain any minimum-length or ignore rules (e.g. skip values under N chars, `DEBUG=true`). If there's no such rule yet, say it's on the list and open an issue live.
- **Bug reports:** thank them, open an issue, link it in the reply. Shipping a fix the same day goes down very well.

## Rules
- Don't share the HN link with friends or on X, and don't ask anyone to upvote or comment. HN detects it and penalises the post.
- No exclamation marks, emoji or marketing words (the checker passed these drafts).
- If it sinks without comments, don't delete and repost the same day. Try once more in early January; mods sometimes also give posts a "second chance".
