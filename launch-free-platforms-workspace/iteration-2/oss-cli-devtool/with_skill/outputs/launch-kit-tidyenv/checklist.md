# tidyenv launch checklist (in date order)

## Thu 3 – Sun 6 Dec: make the repo worth landing on
- [ ] Fill the 8 fact slots in `launch-brief.md` (REPO_URL, INSTALL, CLEANUP, DETECTION, SCOPE, LOCAL, CI, WHY)
- [ ] Record the demo GIF (10–20 s, fake keys only) and put it at the top of the README
- [ ] Rewrite the README top section (`drafts/github.md`)
- [ ] Set the repo description, topics and 1280×640 social preview
- [ ] Tag v0.x.0 with prebuilt binaries (goreleaser) + release notes
- [ ] Homebrew tap working; `go install ...@latest` tested on a clean machine
- [ ] CONTRIBUTING.md, SECURITY.md, issue templates, 3–5 `good first issue` labels
- [ ] Read the sidebar rules of r/golang (Small Projects thread?), r/devops, r/commandline, r/coolgithubprojects
- [ ] Start daily link-free helpful comments in r/golang and r/devops

## Mon 7 – Sat 12 Dec: real users before the public
- [ ] Mon 7: ask 3–5 dev friends to run it on a real repo and report confusion and bugs (not stars)
- [ ] Tue 8: X teaser post with GIF
- [ ] Wed 9 – Fri 11: fix friend-reported bugs; write the "how detection works and its limits" section
- [ ] Sat 12: replace every `[slot]` in all drafts; re-run `python3 scripts/check_drafts.py drafts.json`; no brackets left

## Mon 14 Dec: T-1
- [ ] Fresh install + run on macOS / Linux (/ Windows)
- [ ] All links in drafts open the right page
- [ ] Block 8am–2pm ET Tuesday
- [ ] X "tomorrow" post

## Tue 15 Dec: launch day
- [ ] 8:00 ET: Show HN (title option 1, URL = repo)
- [ ] 8:01 ET: post the first comment
- [ ] 8:00–12:00+: reply to every HN comment; fix quick bugs live and link the commits
- [ ] ~11:00 ET: X launch post + GIF, link in reply 1, thread replies 2–4
- [ ] All day: triage GitHub issues fast; ship v0.x.1 if needed

## Wed 16 – Fri 18 Dec: second wave (one sub per day)
- [ ] Wed 16, 9:00 ET: r/golang (or its Small Projects thread); stay 2–3 h
- [ ] Thu 17, 9:00 ET: r/devops; stay 2–3 h
- [ ] Fri 18, 9:00 ET: r/commandline
- [ ] Fri 18 afternoon: r/coolgithubprojects
- [ ] Fri 18: submit to Golang Weekly, Console.dev, Changelog News

## Sat 19 – Tue 22 Dec: long tail and retro
- [ ] Sat 19: DevHunt (free queue), AlternativeTo (alternative to gitleaks / trufflehog / dotenv-linter)
- [ ] Mon 21: SaaSHub, StackShare; optional Dev.to write-up
- [ ] Tue 22: screenshot GitHub Insights → Traffic (referrers last 14 days); post the X week-one retro with real numbers

## January 2027
- [ ] awesome-go PR (check criteria first) + 1–2 other awesome lists
- [ ] If the Show HN stalled: one repost with improvements, or email hn@ycombinator.com about the second-chance pool
- [ ] Optional: r/opensource "lessons from launching" post; consider Product Hunt / Peerlist for a v1.0
