# GitHub: the README is your landing page

Every channel in this plan sends people to the repo. Whether they star it and try it depends almost entirely on the first screen of the README. Finish this by **Mon 7 Dec**.

## Repo settings
- **Description (83 chars):** `CLI in Go that cleans up .env files and catches secrets committed by accident. MIT.`
- **Website field:** leave empty, or link the docs if you have them
- **Topics** (up to 20): `golang`, `go`, `cli`, `dotenv`, `env`, `environment-variables`, `secrets`, `secret-scanning`, `security`, `devops`, `developer-tools`, `git`
- **Social preview image** (Settings, 1280×640): tool name, one-liner, and a slice of terminal output. This is the card that shows when the repo link is shared on X, HN and Slack. Without it you get a generic GitHub card.
- Turn on **Discussions** (optional) so "how do I…" questions stay out of issues.

## README: top section (above the fold)

```markdown
# tidyenv

Clean up .env files and catch secrets that were committed by accident.

![tidyenv demo](docs/demo.gif)

## Install

[install command, e.g. go install github.com/<you>/tidyenv@latest]
[brew / binary download line, only if it exists]

## Quick start

[the single command to run first, e.g. tidyenv check .]

[5-10 lines of real example output]

## What it does

- [cleanup capability 1]
- [cleanup capability 2]
- Flags secrets committed by accident ([what it scans])

## What it doesn't do

tidyenv doesn't rotate secrets. If it finds one that was already pushed, treat it as leaked and rotate it.

## How it compares

[2-3 honest lines on gitleaks / trufflehog / dotenv-linter. This answers the first question every visitor has.]

## License

MIT
```

Guidelines:
- **Demo GIF:** 10 to 20 seconds, one realistic messy `.env` going through tidyenv, under ~5 MB. Terminal recorders like VHS (charmbracelet) or asciinema + agg let you script it so you can re-record after changes. Use **fake** secrets in the demo, obviously, and pick ones that won't trip GitHub's own push protection.
- Keep badges to 2 or 3 (build, release, license).
- Put install + quick start before any long explanation.

## Contributor readiness (turns launch traffic into contributors)
- [ ] `LICENSE` (MIT) present
- [ ] `CONTRIBUTING.md`: how to build, test, and add a detection rule
- [ ] Issue templates: "false positive", "missed secret", "bug", "feature request". The first two make your most valuable launch feedback easy to file.
- [ ] 3 to 5 issues labelled `good first issue`
- [ ] `SECURITY.md`: how to report a vulnerability privately. Expected for a security-adjacent tool.

## First release (by Mon 7 Dec)
Tag `v[0.x.0]` with GitHub Release notes. If you want prebuilt binaries and a Homebrew tap, GoReleaser is the usual Go tool for this. It's optional: `go install` is enough for launch day if the setup would eat your week.

**Release notes draft:**
```
First public release of tidyenv.

- [cleanup capability 1]
- [cleanup capability 2]
- Detects secrets committed by accident ([what it scans])

Install: [install command]

Feedback welcome, especially false positives and missed cases. There are issue templates for both.
```

## Never
- Buy stars, join star-exchange schemes, or ask for stars in posts. It's detectable, it kills credibility, and it's the same vote-ring behavior HN and Reddit penalize.
