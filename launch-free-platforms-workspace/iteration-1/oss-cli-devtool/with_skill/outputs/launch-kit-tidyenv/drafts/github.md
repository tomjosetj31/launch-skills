# GitHub repo: the real landing page

Do this first (3 to 6 Dec). Every other post sends people here.

## Repo description (About box)
```text
Go CLI that tidies .env files, keeps .env.example in sync, and finds secrets that were committed by accident.
```

**Topics** (add all): `go`, `golang`, `cli`, `dotenv`, `env`, `environment-variables`, `secrets`, `secret-scanning`, `security`, `devops`, `pre-commit`, `git`, `devtools`

**Social preview** (Settings → Social preview, 1280×640): dark terminal screenshot of `tidyenv scan` catching a leak + the one-liner "Clean up .env files and catch committed secrets". This is the card that shows when the repo is shared on X, HN, Slack or Discord.

## README top section (above the fold)
```markdown
# tidyenv

Clean up .env files and catch secrets that were committed by accident.

![demo](docs/demo.gif)

## Install
brew install [you]/tap/tidyenv
# or
go install github.com/[you]/tidyenv@latest
# or grab a binary from Releases

## Use
tidyenv fix     # dedupe, sort, normalise .env; sync .env.example
tidyenv scan    # find tracked .env files and leaked values in git history
tidyenv scan --check   # exit 1 if anything is found (pre-commit / CI)
```

Then, in this order:
1. **Why** (3 lines, your incident)
2. **Pre-commit hook** snippet + **GitHub Actions** snippet. Copy-paste usage is what turns visitors into users.
3. **What it does / doesn't do**, including "for org-wide scanning use gitleaks/trufflehog". This honesty earns trust.
4. **Privacy:** no network calls, values never printed in full.
5. **If it finds a secret:** rotate it first; history rewriting (git filter-repo) is second.
6. Contributing, License (MIT).

Keep badges to 3 (build, release, license).

## Demo GIF spec
- Record with `vhs` (charmbracelet; a scripted `.tape` file you can re-record when output changes) or asciinema + agg.
- 15 to 30 seconds, under about 5 MB, terminal font 16 to 18 px, around 100 columns wide.
- Script: `cat .env` (messy: duplicate keys, mixed quotes) → `tidyenv fix` → `cat .env` (clean) → `tidyenv scan` → shows a leaked value in an old commit, plus the "rotate this key" message.
- Use a fake demo repo with fake keys (e.g. `sk_test_...`), never real ones.

## Release v1.0.0
- goreleaser: darwin/linux/windows, amd64/arm64, checksums, Homebrew tap formula.
- Release notes: 5 bullet points of what it does + install commands.

## Contributor on-ramp
- CONTRIBUTING.md (how to build/test in 3 commands)
- 3 to 5 `good first issue`s that are real and small (e.g. "support `export KEY=...` syntax", "add `--quiet` flag", "add .env.staging to default globs")
- Enable Discussions for questions so issues stay clean
