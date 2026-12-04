# Developer registries & open-source discovery — checklist

Last verified: 2026-12 (from general knowledge)

Covers: GitHub, npm, PyPI, crates.io, Homebrew, Docker Hub, awesome-lists, developer newsletters.

For dev tools and open source, the **README is the landing page**. Most of the work happens there.

## GitHub repo
- [ ] Repo description (shown in search, ~350 chars max — keep it one sentence) and topics (up to 20) set
- [ ] Social preview image set (1280×640) — this is what appears when the repo link is shared on X/HN/Slack
- [ ] README top section: one-line what/why, a GIF or screenshot, install in one command, a minimal example
- [ ] Badges kept few and meaningful (build, version, licence)
- [ ] LICENSE, CONTRIBUTING.md, issue templates, a few "good first issue" labels
- [ ] First release tagged with release notes (GitHub Releases)
- [ ] Optional: GitHub Discussions on, for questions

**GitHub Trending** is driven by stars gained in a short window — concentrating attention on one day (Show HN + Reddit + X on the same day or consecutive days) is what gets a repo onto it. Never buy stars or use star-exchange schemes; they are detectable and destroy credibility.

## Package registries
| Registry | Fields that drive discovery |
|---|---|
| npm | `name`, `description`, `keywords`, `repository`, `homepage`; README rendered |
| PyPI | `description` (short), `long_description` (README, set content type to markdown), classifiers, `project_urls` |
| crates.io | `description`, `keywords` (max 5), `categories`, `repository` |
| Homebrew | Own tap first (`brew tap you/tool`); homebrew-core has notability requirements |
| Docker Hub / GHCR | Short description (100 chars), full description from README |

## Awesome lists
Find 2–5 relevant `awesome-*` lists, read each CONTRIBUTING.md, and open a PR adding one line in the existing style. Many require the project to be a certain age or have a minimum number of stars — check.

## Developer newsletters & sites
Console.dev (dev tools — submission form), Changelog News, TLDR (submit a link), language-specific weeklies (JavaScript Weekly, Python Weekly, Golang Weekly, This Week in Rust, etc.), Dev.to and Hashnode for a launch write-up. See the Tier 3 CSV for URLs.
