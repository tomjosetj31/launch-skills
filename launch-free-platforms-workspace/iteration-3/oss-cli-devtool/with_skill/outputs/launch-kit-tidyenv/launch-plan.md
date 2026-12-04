# Launch plan: tidyenv (launch day Tue 15 Dec 2026, times in US Eastern)

## Strategy in one paragraph
With 400 followers and no list, borrowed audiences have to do the work: Hacker News and developer subreddits. For an open-source dev tool they are also the best fit. GitHub Trending is driven by stars gained in a short window, so all the high-attention posts are packed into **Tue 15 to Fri 18 Dec**, one per day so you can actually reply to every comment. The README converts visitors into stars and users, so it gets fixed first. Late December is dead, so everything after 18 Dec waits until the week of 4 Jan.

## Chosen platforms (and why)
| Platform | Role | Day |
|---|---|---|
| **GitHub README + release** | The landing page everything links to. Install, demo GIF, honest comparison | Ready by Mon 7 Dec |
| **Hacker News (Show HN)** | Main spike. HN likes open-source Go CLIs and security tooling. Best shot at the front page and Trending | Tue 15 Dec, 8:00 ET |
| **X** | Supporting role: teaser, demo GIF, launch thread linking the repo, follow-ups. Gives visitors a person to follow | 8 Dec, 10 Dec, 15 Dec 8:30 ET, ongoing |
| **r/golang** | Developers who will read the code and send PRs | Wed 16 Dec |
| **r/devops** | The people who clean up leaked secrets. Value-first discussion post | Thu 17 Dec |
| **r/commandline** | CLI-UX audience, GIF-led | Fri 18 Dec |
| **Newsletters + Dev.to + DevHunt + AlternativeTo** | Long-tail discovery and backlinks, ~1 hour total | 17 to 18 Dec |
| **awesome-go PR + retrospective** | Lasting discovery. The retro turns the launch into a second post | Week of 4 Jan |

## Skipped or deferred (and why)
- **Product Hunt:** deferred, optional. PH audiences lean toward SaaS and consumer, and a CLI with no GUI tends to do modestly there. It would also be a second high-attention day you'd have to staff in launch week. If HN goes well, consider a PH launch in mid-January with your new GitHub social proof. I can write it then.
- **Peerlist Launchpad:** deferred to a January week. It's a good fit for OSS dev tools, but it runs as a week-long cycle and would compete for your attention with HN and Reddit. A week starting 4 or 11 Jan works.
- **LinkedIn:** skipped. Weak fit for open-source CLIs, and no network was mentioned. Post there if you have a dev-heavy network.
- **Indie Hackers / BetaList:** skipped. IH is for revenue-focused founders, BetaList is for pre-launch startups. Neither fits free OSS.
- **Lobsters:** invite-only. Only post if you already have an account, and follow its strict self-promo norms.
- **Package registries:** Go modules are installed from the repo itself (`go install`), so there's nothing to "list". An optional Homebrew tap via GoReleaser is in the GitHub draft.

## Timeline
| Date | T | Platform / area | Action | Done |
|---|---|---|---|---|
| Thu 3 Dec | T-12 | Reddit | Start genuine participation in r/golang, r/devops, r/commandline (comments, not posts). Read each sub's rules | ☐ |
| Thu 3 Dec | T-12 | Copy | Fill the `[placeholders]` in the brief, especially what "cleanup" does and what the secret scan covers | ☐ |
| Fri 4 Dec | T-11 | GitHub | Rewrite README top section, set description and topics, add LICENSE / CONTRIBUTING / SECURITY / issue templates | ☐ |
| Sat 5 to Sun 6 Dec | T-10 | Assets | Record the demo GIF (fake secrets only), make the 1280×640 social preview image, take an output screenshot | ☐ |
| Mon 7 Dec | T-8 | GitHub | Tag first release with notes. Test install on a clean machine (macOS + Linux) | ☐ |
| Tue 8 Dec | T-7 | X | Teaser post | ☐ |
| Wed 9 Dec | T-6 | Feedback | Ask 3 to 5 developer friends to run it on a real repo and tell you what broke (not to star or vote). Fix the rough edges | ☐ |
| Thu 10 Dec | T-5 | X | Sneak-peek post with the GIF | ☐ |
| Thu 10 Dec | T-5 | HN prep | Write your answers to the 6 likely HN questions (drafts/hackernews.md) | ☐ |
| Fri 11 Dec | T-4 | Copy | Placeholders filled, re-run `check_drafts.py`, read every post out loud once | ☐ |
| Mon 14 Dec | T-1 | QA | Install command works, README renders, GIF loads, social card shows (paste the repo link into a DM to preview). Block calendar: Tue 8 to 12, Wed to Fri 9 to 11 ET | ☐ |
| **Tue 15 Dec** | **T-0 08:00** | **Hacker News** | **Submit Show HN, post first comment immediately, stay ~4 h** | ☐ |
| Tue 15 Dec | T-0 08:30 | X | Launch thread (repo link, not the HN link) | ☐ |
| Tue 15 Dec | T-0 all day | GitHub | Triage issues fast, label them, thank reporters. Ship a quick fix if something obvious breaks | ☐ |
| Wed 16 Dec | T+1 09:00 | r/golang | Post, stay 2 to 3 h | ☐ |
| Wed 16 Dec | T+1 | X | 24-hour follow-up (only if numbers are worth sharing) | ☐ |
| Thu 17 Dec | T+2 09:00 | r/devops | Discussion post, stay 2 to 3 h | ☐ |
| Thu 17 Dec | T+2 | Newsletters | Submit to Golang Weekly, Changelog News, Console.dev | ☐ |
| Fri 18 Dec | T+3 09:00 | r/commandline | Post, stay 2 to 3 h | ☐ |
| Fri 18 Dec | T+3 | Long tail | Dev.to write-up, DevHunt, AlternativeTo | ☐ |
| 19 Dec to 3 Jan | holidays | GitHub | Nothing new launched. Answer issues, merge PRs, cut a v[0.x.1] with launch feedback | ☐ |
| Mon 4 to Fri 8 Jan | T+20 | X | Retrospective thread with real numbers | ☐ |
| Week of 4 Jan | T+20 | Awesome lists | awesome-go PR (check requirements), 1 or 2 other relevant lists | ☐ |
| Week of 4 Jan | T+20 | Reddit | r/opensource, r/coolgithubprojects | ☐ |
| Jan (optional) | — | Peerlist / Product Hunt | Second launch moment if HN went well | ☐ |

## If Show HN flops (it often does the first time)
That's normal and not the end. Reddit still runs 16 to 18 Dec. One HN repost a couple of weeks later (early January, with a sharper title) is tolerated, or you can email hn@ycombinator.com to ask about the second-chance pool. Never ask anyone to upvote it.

## Measuring it
- Stars per day: GitHub Insights → Traffic shows referrers (HN, Reddit, X) and unique visitors for the last 14 days. **Screenshot it before it rolls off**, it's the data for your retrospective.
- Usage signals: issues opened, PRs, clones (also in Traffic), "I ran it on X" replies.
