# Launch plan: tidyenv (launch day Tue 15 Dec 2026, times in US Eastern)

## Strategy in one paragraph
With 400 followers and no list, your audience is borrowed. It comes from Hacker News and Reddit, not from you. Stars come in spikes. **GitHub Trending** ranks repos by stars gained in a short window, so the plan packs your three highest-signal posts (Show HN, r/golang, r/devops) into three consecutive days, each on its own day so you can answer every comment. Usage comes from the README: if someone lands, sees a GIF and can install in one command, they try it. If they see a wall of text, they leave. So the first week of prep goes into the repo, not the posts.

## Platforms chosen

| Platform | Role | Why |
|---|---|---|
| **GitHub repo / README** (Tier 2) | The landing page | Every post links here. README, GIF, social preview, release and install path decide whether visitors turn into users. |
| **Hacker News, Show HN** | Main spike, T-0 | Matrix: core for open source and dev tools. A working, MIT, no-signup CLI is exactly what Show HN is for. A front-page Show HN is the single most likely way to go from 0 to hundreds of stars. |
| **Reddit: r/golang, r/devops, r/commandline** | Second wave, T+1 to T+3 | The people with the problem live in these niche subs. Each post is written differently: code-focused for r/golang, a question for r/devops, a terminal demo for r/commandline. |
| **X** | Amplifier + build-in-public | 400 followers won't make a spike, but a GIF-led thread gives HN and Reddit visitors something to share, and lets you quote-post feedback. Teaser T-7, thread T-0, retro T+7. |
| **Peerlist Launchpad** | Low-effort, week-long | Matrix: core for open source. Weekly cycle, technical audience. Runs in the background the week of 14 Dec without needing launch-day attention. |
| **Dev newsletters + DevHunt + awesome lists** (Tier 2/3) | Long tail, T+3 onward | Golang Weekly, Console.dev and Changelog News reach exactly the right readers. DevHunt is a dev-tool launch board. |

## Platforms skipped (and why)
- **Product Hunt: not on 15 Dec.** The matrix rates it "worth it if there's a fit" for open source, and it's a weak fit here. A CLI has no visual product for the gallery, PH voters lean toward SaaS and AI apps, and it costs a full extra day of replying, which would collide with HN. **Revisit in January** once you have stars, users and a quote or two to show.
- **LinkedIn:** blank in the matrix for open source, and you didn't mention a network there. Add a single post if you have dev colleagues on it. It's optional.
- **Indie Hackers / BetaList:** IH is about businesses and revenue, and BetaList is for pre-launch startups. tidyenv is neither.
- **Lobsters:** a good audience, but invite-only with strict self-promo norms. Only post it if you already have an account with history there.
- **Big generic subs (r/programming, r/webdev):** strict self-promo rules, and the post would land with the wrong crowd. r/opensource and r/coolgithubprojects are held back as optional early-January posts so you don't spread yourself thin.
- **Directory long tail ("submit everywhere"):** low value for an OSS CLI. Only the dev-focused ones (DevHunt, AlternativeTo, newsletters) are included.

## Timeline

| Date | T | Area | Action |
|---|---|---|---|
| Thu 3 Dec | T-12 | Brief | Read this kit. Fix any wrong feature assumptions in the drafts (see brief → Assumptions). |
| Thu 3 to Sun 6 Dec | T-12 to T-9 | **Repo** | README rewrite (see checklist), demo GIF with `vhs`, social preview image 1280×640, repo description + topics, tag **v1.0.0** with goreleaser binaries, Homebrew tap, CONTRIBUTING.md, 3 to 5 `good first issue` labels, Discussions on. |
| Thu 3 Dec onward | | Reddit | Start commenting genuinely (not promo) in r/golang, r/devops, r/commandline. Check your account karma and age. |
| Mon 7 Dec | T-8 | Beta users | Send it to 3 to 5 dev friends: "try it on a real repo, tell me what breaks." Fix what they find. This is your first real usage, and it gives you honest answers for HN. |
| Tue 8 Dec | T-7 | X | Teaser post with the GIF. |
| Wed 9 Dec | T-6 | Copy | Finalise all drafts and run `check_drafts.py` until clean (it currently passes). Write a short FAQ for yourself: why not gitleaks, false positives, Windows, data handling, "does it rewrite history?" |
| Thu 10 Dec | T-5 | Peerlist | Complete your profile, add the project (logo, GIF, tagline, description, stack). |
| Fri 11 Dec | T-4 | Reddit | Read sidebar rules for each of the 3 subs: self-promo policy, flair, promo-only days, link rules. Adjust days if a sub has a "Showoff" day. |
| Sat 12 Dec | T-3 | Ship | Final README pass. Fresh-machine install test (macOS + Linux container): `brew install`, `go install ...@latest`, binary download. |
| Mon 14 Dec | T-1 | Peerlist + QA | Launch on Peerlist Launchpad (if the weekly cycle starts Monday; check) + feed post. Click every link in every draft. Block 8am to 1pm ET Tue in your calendar. |
| **Tue 15 Dec** | **T-0, 8:00 to 9:00am ET** | **Hacker News** | Submit Show HN with the URL = the repo. **Paste the first comment immediately.** Stay online and reply for 3 to 4 hours. Don't share the HN link or ask anyone to visit it (HN discounts and penalises that). |
| Tue 15 Dec | T-0, ~1pm ET | X | Launch thread (GIF in post 1, repo link in post 6). Reply to everything. |
| Tue 15 Dec | T-0, evening | Repo | Triage issues. Ship small fixes fast; a v1.0.1 tomorrow morning is great material for the Reddit posts. |
| Wed 16 Dec | T+1, ~9am ET | Reddit | r/golang post. Stay for 2 to 3 hours. |
| Thu 17 Dec | T+2, ~9am ET | Reddit | r/devops post (or their weekly self-promo thread if the rules require it). |
| Fri 18 Dec | T+3, ~9am ET | Reddit | r/commandline post. |
| Fri 18 Dec | T+3 | Long tail | Submit to Golang Weekly, Console.dev, Changelog News, DevHunt. List on AlternativeTo (as an alternative to gitleaks / dotenv-linter). Get these in before the holiday slowdown. |
| Sat 19 to Sun 20 Dec | T+4 to T+5 | Write-up | Dev.to article: "What I learned scanning git history for leaked .env values" (technical, mentions tidyenv once). |
| Mon 21 Dec | T+6 | Dev.to / X | Publish the article. Post the standalone "quick check" X post with the link in a reply. |
| Tue 22 Dec | T+7 | X | Retro with real numbers. |
| Early Jan | T+3 weeks | Follow-up | If Show HN got no traction: HN allows a small number of reposts, so try once more on a weekday morning (e.g. Tue 5 Jan) with whatever changed. Optional: r/opensource, r/coolgithubprojects, awesome-go PR (check its CONTRIBUTING for eligibility first), Product Hunt. |

## Measuring "people actually using it" (no telemetry, which HN would punish)
- GitHub Insights → Traffic: unique visitors, clones, referrers (shows which platform worked).
- Release asset download counts (GitHub API), Homebrew tap install analytics if enabled.
- Issues and PRs opened by people you don't know. This is the best usage signal.
- Code search for `tidyenv` in other repos' `.pre-commit-config.yaml` / CI files after a few weeks.

## Rules that apply throughout
- Never ask for stars, upvotes or votes anywhere. Ask people to try it and report what breaks.
- No star-exchange or bought stars: they're detectable and ruin credibility.
- Write each post fresh (already done). Don't copy-paste the same text across subs on the same day.
- Reply to every comment, especially critical ones, without getting defensive.
