# Peerlist Launchpad

**When:** Add the project Thu 10 Dec; launch into the weekly cycle starting Mon 14 Dec (check the current cycle on peerlist.io/launchpad). It runs all week in the background, so no launch-day attention is needed.

## Tagline (47 chars)
```text
Clean up .env files and catch committed secrets
```

## Description
```text
tidyenv is an open-source Go CLI for the two .env problems every team has.

`tidyenv fix` removes duplicate keys, normalises quoting, sorts, and keeps .env.example in sync with the values stripped.

`tidyenv scan` checks your working tree and git history for .env files that were ever committed, and for your actual local values showing up anywhere - so it catches custom tokens that regex-based scanners miss.

Single static binary, no network calls, `--check` mode for pre-commit and CI. MIT licensed.

Stack: Go, go-git, goreleaser.
```

**Images:** demo GIF first, then a `fix` screenshot and a `scan` screenshot. **Links:** GitHub repo. **Stack/categories:** Go, CLI, Developer Tools, Security, Open Source.

## Feed post (Mon 14 Dec)
```text
Launched tidyenv on Launchpad this week.

It's a Go CLI that cleans up .env files and checks your git history for secrets you committed by accident.

Built with Go + go-git; ships as a single binary via goreleaser. The interesting bit: it searches history for your actual local values, not just regex patterns.

Would love your feedback: https://github.com/[you]/tidyenv
```
Ask your network to check it out and comment, not to upvote.
