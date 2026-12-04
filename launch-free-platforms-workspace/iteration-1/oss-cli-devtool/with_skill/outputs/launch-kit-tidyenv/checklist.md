# tidyenv launch checklist (launch Tue 15 Dec 2026, times ET)

## Thu 3 Dec (today)
- [ ] Read launch-brief.md → Assumptions. Correct any feature claim in drafts/ that isn't true, and fill the `[brackets]`
- [ ] Check your Reddit account age and karma. Start genuine (non-promo) comments in r/golang, r/devops, r/commandline

## Fri 4 to Sun 6 Dec: repo = landing page (see drafts/github.md)
- [ ] Record demo GIF with `vhs` (fake demo repo, fake keys, 15 to 30 s)
- [ ] Rewrite README top section: one-liner, GIF, install in one command, 3-line usage
- [ ] Add pre-commit hook + GitHub Actions snippets to README
- [ ] Add "what it doesn't do" (point to gitleaks/trufflehog), privacy note, "rotate first" note
- [ ] Set repo description + topics
- [ ] Upload social preview image (1280×640)
- [ ] goreleaser config: macOS/Linux/Windows binaries, checksums, Homebrew tap
- [ ] Tag and publish **v1.0.0** with release notes
- [ ] CONTRIBUTING.md, 3 to 5 real `good first issue`s, Discussions enabled
- [ ] Make a square logo (Peerlist, DevHunt)

## Mon 7 Dec
- [ ] Send to 3 to 5 dev friends: "try it on a real repo, tell me what breaks" (not "star it")
- [ ] Fix what they find

## Tue 8 Dec
- [ ] X teaser with GIF (drafts/x.md)

## Wed 9 Dec
- [ ] Final pass on all drafts. Re-run `python3 scripts/check_drafts.py launch-kit-tidyenv/drafts.json` after edits
- [ ] Write your private FAQ (why not gitleaks, false positives, Windows, data handling, history rewriting)

## Thu 10 Dec
- [ ] Peerlist: complete profile, add project (GIF, screenshots, tagline, description, stack)

## Fri 11 Dec
- [ ] Read sidebar rules for r/golang, r/devops, r/commandline. Note flair, promo days, weekly threads
- [ ] Adjust Reddit days if a sub has a designated self-promo day

## Sat 12 Dec
- [ ] Fresh-machine install test: `brew install`, `go install ...@latest`, release binary (macOS + Linux container)
- [ ] Final README read-through on mobile (GitHub app / phone browser)

## Mon 14 Dec (T-1)
- [ ] Launch on Peerlist Launchpad (check the cycle start) + feed post
- [ ] Click every link in every draft
- [ ] Block calendar: Tue 8am to 1pm ET, Wed/Thu/Fri 9 to 11am ET
- [ ] Have hackernews.md open and ready to paste

## Tue 15 Dec: LAUNCH (T-0)
- [ ] 8:00 to 9:00am ET: submit Show HN (URL = repo, text empty)
- [ ] Immediately paste the first comment
- [ ] Reply to every comment for 3 to 4 hours. Open issues live for bugs
- [ ] Do NOT share the HN link or ask anyone to upvote
- [ ] ~1pm ET: X launch thread (GIF first, link in post 6)
- [ ] Evening: triage issues, prep v1.0.1 if there are quick fixes
- [ ] Note numbers: stars, traffic referrers

## Wed 16 Dec (T+1)
- [ ] Ship v1.0.1 if ready (mention it in the Reddit post)
- [ ] ~9am ET: r/golang post. Reply for 2 to 3 hours

## Thu 17 Dec (T+2)
- [ ] ~9am ET: r/devops post (or their weekly thread if rules require)

## Fri 18 Dec (T+3)
- [ ] ~9am ET: r/commandline post
- [ ] Submit: Golang Weekly
- [ ] Submit: Console.dev
- [ ] Submit: Changelog News
- [ ] Submit: DevHunt
- [ ] List on AlternativeTo (alternative to gitleaks / trufflehog / dotenv-linter)

## Sat 19 to Sun 20 Dec
- [ ] Write the Dev.to article (outline in drafts/long-tail.md)
- [ ] Find 2 to 3 relevant awesome lists, read their CONTRIBUTING, note eligibility

## Mon 21 Dec (T+6)
- [ ] Publish Dev.to article
- [ ] X standalone "quick check" post, link in reply

## Tue 22 Dec (T+7)
- [ ] X retro with real numbers (stars, downloads, issues/PRs from strangers, lesson)

## Early January
- [ ] If Show HN didn't get traction: one repost on a weekday morning (e.g. Tue 5 Jan) with what changed
- [ ] Optional: r/opensource, r/coolgithubprojects story posts with real numbers
- [ ] Optional: awesome-go PR if eligible
- [ ] Optional: decide on Product Hunt now that you have users and quotes
- [ ] Ask users who opened issues/PRs whether you can quote them in the README
