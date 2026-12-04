# Launch plan: tidyenv (launch day Tue 15 Dec 2026, ET)

## Strategy in one paragraph
You have no audience, so the launch has to come from communities that already gather around this problem: Hacker News, plus a few Go/DevOps/CLI subreddits. Stars on GitHub mostly come from **GitHub Trending**, and Trending rewards stars packed into a short window. So the plan packs every high-attention post into **four days (Tue 15 to Fri 18 Dec)**, one big post per day so you can answer every comment. The README is the landing page for all of it. If someone lands there and can't install and see a result in 60 seconds, the posts are wasted. That's why the first week is about the repo, not the posts.

## Platforms chosen

| Platform | Role | Why |
|---|---|---|
| **GitHub repo + release** | The landing page | Every link points here. README, demo GIF, one-line install and social preview decide whether visits turn into users and stars. |
| **Hacker News (Show HN)** | The main spike, launch day | Best free channel for an open-source dev CLI. Technical audience that runs things. A front-page Show HN alone can put a repo on Trending. |
| **Reddit: r/golang, r/devops, r/commandline, r/coolgithubprojects** | Second wave, one sub per day | This is where the users are. Each sub gets its own angle: Go implementation, the leak problem, CLI ergonomics, a quick showcase. |
| **X** | Support, not the engine | 400 followers won't move the needle alone, but a demo-GIF post gives HN/Reddit visitors something to share, and it's your build-in-public record. |
| **Dev newsletters + DevHunt + AlternativeTo** | Long tail, T+3 onward | Golang Weekly, Console.dev and Changelog News reach exactly this audience for free (curated, so no guarantee). DevHunt is the dev-tool launch board. AlternativeTo lists you next to gitleaks. |
| **Homebrew tap + `go install`** | Distribution | "brew install" in the README noticeably lowers the bar to try it. |

## Platforms skipped (and why)
- **Product Hunt, skipped for now.** A CLI with no visual UI, no audience to show up on the day, and a mid-December Tuesday (busy) adds up to a weak launch there. PH also lets you launch a product only once without a big new version, so save it. Reconsider for a v1.0 in Q1 if you add a GitHub Action or a visual report.
- **LinkedIn and Indie Hackers.** Wrong audience for a free OSS CLI. Nothing to sell, and IH is founder/revenue focused.
- **BetaList.** Pre-launch products only, and its free queue takes weeks.
- **Peerlist Launchpad.** A fair fit, but it runs week-long and would compete with HN/Reddit for your attention. Optional in January.
- **r/netsec, r/cybersecurity.** Strict rules against tool self-promotion. Only post there later, with something valuable on its own (e.g. a write-up on how `.env` leaks happen), and only if their rules allow it.
- **awesome-go PR.** Worth doing, but awesome-go has quality requirements (check its CONTRIBUTING: typically a minimum repo age/history, tests, a Go Report Card grade, docs). Plan it for January, after launch-week fixes.

## Things to know before posting
- **r/golang has strict rules on project posts.** In 2025 it began sending small or new projects to a weekly pinned "Small Projects" thread instead of standalone posts. Read the sidebar the week before. If that thread still exists, post the r/golang draft *there* (it still gets read).
- **r/devops** also restricts self-promotion. Check the sidebar for promo days or flair requirements.
- **Account age/karma:** if your Reddit account is new or has almost no comment history, many subs auto-remove link posts. From today, leave real, useful comments in r/golang and r/devops (answer questions, no links). It helps, and it's how you learn each sub's tone.
- **HN:** link the GitHub repo, not a landing page. Post the first comment yourself straight away. Don't send anyone the HN link asking for votes. Sharing the *repo* on X is fine.
- **Never ask for stars or upvotes** anywhere (X included). Ask people to try it and tell you what breaks. Stars follow usage. Asking for them on HN/Reddit gets posts flagged.
- **If Show HN gets no traction:** that's common and not fatal. HN tolerates one repost after a while. Repost in early January with whatever you improved, or email hn@ycombinator.com and ask whether it could go into the second-chance pool. Don't repost the same week.
- **Holiday slump:** traffic drops sharply from about 21 Dec to 2 Jan. That's why the whole spike sits in 15–18 Dec and the long-tail work spills into January.

## Timeline (all dates 2026; posting times ET)

| Date | T | Area | Action |
|---|---|---|---|
| Thu 3 Dec | T-12 | Repo | Audit the README against `drafts/github.md`. Decide the facts for every `[slot]` in the brief. |
| Fri 4 Dec | T-11 | Repo | Record the terminal demo GIF (e.g. with `vhs` or `asciinema` + `agg`): messy .env goes in → cleanup diff + a caught fake secret. 10–20 s. |
| Sat 5 – Sun 6 Dec | T-10/9 | Repo | Tag `v0.x.0` with prebuilt binaries (goreleaser makes this a single step) and add a Homebrew tap. Check that `go install` works on a clean machine. Set the repo description, topics and social preview. Add LICENSE (have), CONTRIBUTING.md, issue templates and 3–5 "good first issue" labels. |
| Daily from Thu 3 Dec | — | Reddit | 10 minutes of real, link-free comments in r/golang and r/devops. Read both sidebars. |
| Mon 7 Dec | T-8 | Users | DM 3–5 developer friends: "Can you run this on a real repo and tell me what's confusing?" Not for stars, for bugs. Fix what they hit. |
| Tue 8 Dec | T-7 | X | Teaser post (draft in `drafts/x.md`) with the GIF. |
| Wed 9 – Fri 11 Dec | T-6 to T-4 | Repo | Fix bugs from friends. Write `docs/how-it-works.md`, or a README section, covering how detection works and its limits. HN will ask. |
| Sat 12 Dec | T-3 | Copy | Fill every `[slot]` in the drafts. Re-run `check_drafts.py`. Read each sub's rules one last time. |
| Mon 14 Dec | T-1 | QA | Fresh install on macOS + Linux (+ Windows if you support it). All links work. Calendar cleared 8am–2pm ET on Tue. X "tomorrow" post. |
| **Tue 15 Dec 8:00 ET** | **T-0** | **Hacker News** | **Show HN post + first comment within a minute. Reply to every comment for 4+ hours.** |
| Tue 15 Dec ~11:00 ET | T-0 | X | Launch post (GIF) + repo link in the first reply. Then the short thread. |
| Tue 15 Dec all day | T-0 | GitHub | Triage issues fast. A quick fix with a "thanks, fixed in v0.x.1" reply turns a visitor into a user. |
| Wed 16 Dec 9:00 ET | T+1 | Reddit | r/golang (or its Small Projects thread). Go-implementation angle. |
| Thu 17 Dec 9:00 ET | T+2 | Reddit | r/devops. Leak-prevention angle. |
| Fri 18 Dec 9:00 ET | T+3 | Reddit | r/commandline in the morning; r/coolgithubprojects in the afternoon (low-attention sub, fine to share the day). |
| Fri 18 Dec | T+3 | Newsletters | Submit to Golang Weekly, Console.dev, Changelog News. |
| Sat 19 – Mon 21 Dec | T+4 to T+6 | Directories | DevHunt (check its launch queue/date), AlternativeTo (as an alternative to gitleaks / dotenv-linter), SaaSHub, StackShare. Optional: Dev.to post "How .env secrets end up in git (and how I catch them)". |
| Tue 22 Dec | T+7 | X | Week-one retro with real numbers (stars, issues, PRs, what people asked for). |
| Early Jan 2027 | T+3 wk | Follow-up | awesome-go PR if you meet its criteria. Optional Show HN repost if the first one stalled. Consider Product Hunt/Peerlist for v1.0. |

## What "success" looks like (realistic)
For a 0-star OSS CLI with no audience: a front-page Show HN can mean hundreds to a few thousand stars in a week. A Show HN that doesn't catch, plus decent Reddit posts, usually means tens to low hundreds. Both outcomes are normal. The thing to track for your actual goal ("people using it") is **issues and PRs from strangers**, not stars. Add `?utm_source=` tags to any non-GitHub link you control; GitHub's own Insights → Traffic shows referrers for 14 days, so screenshot it on T+7.
