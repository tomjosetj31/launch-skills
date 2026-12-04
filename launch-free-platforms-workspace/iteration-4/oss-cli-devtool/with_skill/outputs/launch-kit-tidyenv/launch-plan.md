# Launch plan — tidyenv (launch day: Tue 2026-12-15, US Eastern)

## Strategy in one paragraph
For an open source Go CLI with ~0 stars, 400 X followers and no list, stars and users come from **Hacker News + a few targeted subreddits, pointing at a README that converts**. GitHub Trending is driven by stars gained in a short window, so the high-attention posts go on **four consecutive days** (Show HN Tue → r/golang Wed → r/commandline Thu → r/opensource Fri). That's one big thread per day, which you can handle alone, and the stars still land close enough together to give you a shot at Trending in Go. X amplifies but won't carry the launch on its own. Everything is finished before the holiday slump (from about Dec 19).

## Platforms chosen
| Platform | Why | Day |
|---|---|---|
| GitHub README/release (Tier 2) | Every channel lands here. It's the landing page, the install guide and the conversion point for stars. | ready by Fri Dec 11 |
| **Hacker News — Show HN** | Core for open source dev tools. A repo you can try is exactly what Show HN is for. Biggest possible star spike. | **Tue Dec 15, ~8am ET** |
| **Reddit — r/golang** | The people most likely to read the code, try it and contribute | Wed Dec 16 |
| **Reddit — r/commandline** | CLI users. Different angle (ergonomics + terminal output) | Thu Dec 17 |
| **Reddit — r/opensource** | Recruiting first users and contributors. Lower-stakes Friday post | Fri Dec 18 |
| **X** | 400 followers: teaser, launch thread, 48h recap, retro. Amplification and build-in-public only. | Dec 8, 10, 15, 17, 22 |
| Peerlist Launchpad (optional) | Core for open source on the matrix, low effort, week-long cycle. Skip if you're stretched. | week of Dec 14 |
| Newsletters/directories (Tier 3) | Golang Weekly, Console.dev, Changelog News, DevHunt (free path), Dev.to write-up; awesome-go once eligible | Dec 16–22 |

## Platforms skipped (and why)
- **Product Hunt.** It's only ◐ for open source. A CLI with no web UI shows poorly in a PH gallery, Tuesday is PH's most competitive day, and you can't run PH and Show HN on the same day alone. Reconsider in January for a bigger release (e.g. a v1 or a GitHub Action), on a quieter day (Mon or weekend).
- **LinkedIn.** Weak for open source CLIs, and you didn't mention a network there.
- **Indie Hackers / BetaList.** Built for products looking for paying customers or beta signups. tidyenv is free and already public.
- **Lobsters.** Invite-only and strict about self-promotion. Only post if you're already a member, and then as a normal story, weeks later.
- **r/devops / r/netsec / r/programming.** Strict about promotion, or not a good audience for a first launch. Consider a value-first post (e.g. "what I learned scanning for committed secrets") in January.

## Timeline
| Date | T | Platform / area | Action | Done |
|---|---|---|---|---|
| Fri Dec 4 | T-11 | Reddit | Read rules of r/golang, r/commandline, r/opensource; start commenting genuinely (daily, through Dec 14) | ☐ |
| Fri Dec 4 – Mon Dec 7 | T-11→T-8 | GitHub | README rewrite (what/why, demo GIF, one-line install, example, Limitations), topics, LICENSE visible, CONTRIBUTING, issue templates, 3–5 good-first-issues | ☐ |
| Mon Dec 7 | T-8 | Assets | Record demo GIF (15–45 s): messy .env → cleaned; committed secret → caught. Social preview image 1280×640 | ☐ |
| Tue Dec 8 | T-7 | X | Teaser post with GIF | ☐ |
| Wed Dec 9 | T-6 | Copy | Fill every `[placeholder]` in drafts/; re-run `check_drafts.py` | ☐ |
| Thu Dec 10 | T-5 | X | Build-in-public post | ☐ |
| Fri Dec 11 | T-4 | GitHub | Tag release with notes; test the install command from a clean machine/container; check pkg.go.dev picks it up | ☐ |
| Fri Dec 11 | T-4 | Testing | Ask 2–3 developer friends to run it on a real repo and file issues. That's honest feedback and early issues, not stars. | ☐ |
| Mon Dec 14 | T-1 | QA | Click every link in every draft; README renders; GIF loads; calendar blocked Tue 8am–1pm ET | ☐ |
| Mon Dec 14 | T-1 | Peerlist (opt.) | Add project to profile; launch into this week's cycle | ☐ |
| **Tue Dec 15 ~8:00am ET** | **T-0** | **Show HN** | Submit repo URL + post first comment immediately. Reply to everything for 4–5 h | ☐ |
| Tue Dec 15 ~9:00am ET | T-0 | X | Launch thread (4 posts, link in last) | ☐ |
| Tue Dec 15 evening | T-0 | GitHub | Triage issues; fix any quick install/README problems the same day | ☐ |
| Wed Dec 16 ~9am ET | T+1 | r/golang | Post; stay 2–3 h | ☐ |
| Wed Dec 16 | T+1 | Newsletters | Submit to Golang Weekly, Console.dev, Changelog News | ☐ |
| Thu Dec 17 ~9am ET | T+2 | r/commandline | Post; stay 2–3 h | ☐ |
| Thu Dec 17 evening | T+2 | X | 48h recap with real numbers | ☐ |
| Fri Dec 18 ~9am ET | T+3 | r/opensource | Post; stay 2–3 h | ☐ |
| Fri Dec 18 | T+3 | Directories | DevHunt (free), AlternativeTo (if overlap is real), Dev.to launch write-up | ☐ |
| Tue Dec 22 | T+7 | X | One-week retrospective + what you're fixing | ☐ |
| Jan 2027 | T+4w | awesome-go, follow-ups | awesome-go PR if eligible; consider PH for a bigger release; value-first post in r/devops | ☐ |

## Measuring it
Write down a baseline on Dec 14 (stars, GitHub Insights traffic/clones). Then record daily through Dec 22: stars, unique visitors by referrer (GitHub Insights shows news.ycombinator.com, reddit.com, t.co), issues opened, PRs. "People actually using it" shows up as issues and PRs more than as stars. Make filing one easy (issue templates for false positives/negatives).

## Rules to re-verify on the live sites
All platform rules here were last verified from general knowledge (2026-12), not the live sites. Re-check: the Show HN guidelines (news.ycombinator.com/showhn.html), each subreddit's sidebar (self-promo days, karma minimums, flair), the Peerlist Launchpad cycle start day, and the awesome-go CONTRIBUTING requirements.
