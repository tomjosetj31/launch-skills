# Show HN: the main launch (Tue 15 Dec, ~8:00 ET)

This is your best channel. HN likes open-source Go CLIs, and a front-page Show HN is the most likely route to a GitHub Trending spot.

## Submit
- **Title (79 chars):**
  `Show HN: Tidyenv – A Go CLI to clean up .env files and catch committed secrets`
- **Alternative (79):** `Show HN: Tidyenv – Clean up .env files and catch accidentally committed secrets`
- **URL:** your GitHub repo `[repo url]`. Link the repo directly, not a landing page.
- **Text field:** leave empty. Post the first comment below straight after submitting.

## First comment (post immediately)

```
Hi HN, I'm [name]. I built tidyenv because [the specific moment, e.g. finding a live API key in a repo's history / inheriting a 200-line .env nobody understood].

tidyenv is a small CLI written in Go that does two related jobs: it cleans up .env files ([concretely what cleanup means, e.g. duplicate keys, empty values, keys missing from .env.example]) and it flags secrets that were committed to a repo by accident.

How it works: [the technically interesting part: what it scans (working tree / staged files / git history), how it detects secrets (patterns, entropy, both), how it avoids false positives].

What it doesn't do: it doesn't rotate anything. If it finds a secret that has already been pushed, treat that secret as leaked and rotate it; removing it from the file or history isn't enough. [Other known limitations, e.g. formats it doesn't parse yet, expected false positives.]

On alternatives: gitleaks and trufflehog are mature, widely used secret scanners, and dotenv-linter lints .env files. tidyenv [honest one-line reason it exists alongside them].

It's MIT-licensed. Install: [install command]. Repo: [repo url]

I'd appreciate feedback, particularly on false positives and on .env conventions it should handle that it currently doesn't.
```

The "How it works" paragraph is what HN actually upvotes. Make it specific (rule format, how you parse `.env` quoting, how you scan history). Don't replace it with feature bullets.

## Questions to prepare answers for (write these down before Tuesday)
1. **"Why not gitleaks / trufflehog?"** Asked within the first hour, almost guaranteed. Be generous about them and specific about your niche.
2. **"Does it scan git history or just the working tree?"**
3. **"What's your false-positive rate / how do I ignore a finding?"** (allowlist file? inline comment? Say so if neither exists yet.)
4. **"Can I run it in pre-commit / CI?"** Only say yes if it works today. Exit codes matter here.
5. **"Does it send anything anywhere?"** For a secrets tool, say plainly that it runs locally (only if true). Commenters will check the code.
6. **"Should I be using .env at all? Use a secrets manager."** Agree it's a different layer. tidyenv is hygiene for the `.env` files people use anyway.

## Rules
- Don't share the HN link asking people to upvote, and don't ask friends to. HN detects voting rings and will bury the post. On X, link to the GitHub repo, not the HN thread.
- If it gets no traction, don't resubmit the same day. One later repost is tolerated. You can also email hn@ycombinator.com to ask about the second-chance pool.
- Stay online 8:00 to 12:00 ET. Reply to every comment, especially critical ones, without getting defensive. "Good point, opened an issue: [link]" goes over well.
