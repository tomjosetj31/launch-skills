# GitHub: the landing page (finish by Sun 6 Dec)

Every post links here, so this decides whether visitors turn into users and stars.

## Repo description (About box, checked ≤120)
```
Clean up .env files and catch secrets committed by accident. Single Go binary, runs locally.
```
*(Drop "runs locally" if `[LOCAL]` isn't confirmed.)*

## Topics (up to 20)
`dotenv`, `env`, `environment-variables`, `secrets`, `secret-scanning`, `security`, `devsecops`, `cli`, `golang`, `go`, `developer-tools`, `git`, `leak-detection`, `pre-commit`, `devops`

## Social preview (Settings → Social preview, 1280×640)
Dark terminal screenshot: the tool catching a (fake) secret, with "tidyenv: clean up .env files, catch committed secrets" in large text. This is the card that shows when the link is shared on X, HN, Slack and Discord.

## README: top section (replace what's there now)
````markdown
# tidyenv

Clean up `.env` files and catch secrets that got committed by accident.

![tidyenv demo](docs/demo.gif)

## Install

```sh
[INSTALL]
```

Or download a binary from [Releases]([REPO_URL]/releases).

## Use

```sh
cd your-repo
tidyenv [main command]
```

[Short real output sample: 6–10 lines showing a cleanup and a caught fake secret]

## What it does
- **Cleans up:** [CLEANUP]
- **Catches secrets:** [DETECTION], across [SCOPE]
- **Runs locally:** [LOCAL]
- **CI / hooks:** [CI]

## What it doesn't do
[Honest list, e.g. "doesn't verify whether a key is live", "doesn't rewrite git history". Found a committed secret? Rotate it first.]

## How it compares
gitleaks and trufflehog are excellent general-purpose secret scanners. tidyenv is narrower: it's focused on the `.env` workflow, combining hygiene and leak checks in one small tool. Use them together if you like.

## Contributing
Issues and PRs welcome, see [CONTRIBUTING.md](CONTRIBUTING.md). Good first issues are [labelled]([REPO_URL]/labels/good%20first%20issue).

MIT licensed.
````

**No "star this repo" line** anywhere in the README. It's what HN/Reddit visitors see first, and it reads as begging.

## First release: v0.x.0 (GitHub Releases)
```
First public release of tidyenv.

- [CLEANUP]
- Secret detection: [DETECTION] ([SCOPE])
- Prebuilt binaries for [macOS (arm64/amd64), Linux (amd64/arm64), Windows]
- Install: [INSTALL]

Known limitations: [list]

Feedback and bug reports very welcome: [REPO_URL]/issues
```

## Repo checklist
- [ ] Demo GIF at the top (10–20 s, made with `vhs` or `asciinema` + `agg`). Use fake keys only, e.g. AWS's documented `AKIAIOSFODNN7EXAMPLE`
- [ ] Install in one line, tested on a clean machine
- [ ] Release tagged with binaries (goreleaser) + Homebrew tap (`[you]/homebrew-tap`)
- [ ] LICENSE (MIT, have), CONTRIBUTING.md, bug/feature issue templates
- [ ] 3–5 `good first issue` labels (e.g. new detection rules, new .env edge cases). Strangers' first PRs are the strongest "people use this" signal
- [ ] Badges: at most build, release and licence (Go Report Card if it's an A, which also helps with awesome-go later)
- [ ] Discussions on (optional), so questions don't clutter Issues
- [ ] A `SECURITY.md`. Expected for a security tool, and cheap to add
