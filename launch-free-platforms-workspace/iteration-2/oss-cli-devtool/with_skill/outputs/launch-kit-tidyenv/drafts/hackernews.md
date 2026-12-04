# Hacker News: Show HN (Tue 15 Dec 2026, ~8:00 ET)

**URL field:** `[REPO_URL]` (the GitHub repo itself, not a landing page)
**Text field:** leave empty. Post the explanation as the first comment straight away.

## Title (pick one, all ≤80 chars, checked)
1. `Show HN: Tidyenv – Clean up .env files and catch secrets committed by accident` *(78)*, recommended
2. `Show HN: Tidyenv – A Go CLI that tidies .env files and finds leaked secrets` *(75)*
3. `Show HN: I built a small Go CLI to find secrets that slipped into git via .env` *(78)*, use only if `[SCOPE]` includes git history

## First comment (paste right after posting)

```
Hi HN, I'm [NAME]. I built tidyenv because [WHY].

tidyenv is a single Go binary you run inside a repo. It does two things:

1. Cleans up .env files: [CLEANUP].
2. Looks for secrets that ended up committed: [DETECTION], across [SCOPE].

It runs entirely locally: [LOCAL]. Install with [INSTALL], then run it in any repo.

Why not gitleaks or trufflehog? They're general-purpose scanners and very good at that. tidyenv is deliberately narrower: it's about the .env workflow specifically, so the hygiene part (dead and duplicate keys, drift from .env.example) and the "did this file leak" part live in one small tool. If you already run gitleaks in CI, tidyenv is more of a local, everyday companion than a replacement.

Limitations: [be specific, e.g. "detection is rule-based, so expect some false positives on random-looking strings", "doesn't scan git history yet", "no Windows builds yet"]. If it finds a real committed secret, rotate the credential. Rewriting history doesn't make a key that's already been pushed safe again.

It's MIT-licensed. I'd really like to hear where it gets things wrong: false positives, .env syntax it chokes on, or cleanup it does that you wouldn't want.
```

## Replies to prepare (you'll get these, so have answers ready)
- **"Why not gitleaks / trufflehog / detect-secrets?"** Answer honestly with the narrower scope. Don't knock them. If tidyenv does something specific they don't, say exactly what.
- **"How does detection work / what's the false positive rate?"** Link the how-it-works section. If you haven't measured a rate, say so.
- **"Does it phone home?"** Answer with `[LOCAL]` and point to the code (e.g. "no net/http import outside of X").
- **"Does it rewrite history?"** Say what it does. Repeat that rotation is the real fix.
- **"Why not just use direnv / a secrets manager / never commit .env?"** Agree that's the ideal. tidyenv is for the world where `.env` files exist anyway.
- **Critical comment:** thank them, fix it if they're right, reply with the commit link. Fixing things in public on launch day earns a lot of goodwill.

## Posting notes
- Be at your desk 8:00–12:00 ET at least. Replying in the first hours matters more than the title.
- Don't share the HN link anywhere asking for votes, and don't have friends upvote. HN detects it and buries the post. Sharing the *repo* link on X is fine.
- If it doesn't catch by midday, leave it. See "If Show HN gets no traction" in `launch-plan.md`.
