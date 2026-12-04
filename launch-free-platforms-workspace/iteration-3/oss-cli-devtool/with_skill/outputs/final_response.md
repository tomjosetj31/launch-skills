I've planned the tidyenv launch for **Tuesday 15 Dec** and written every post. From today (Thu 3 Dec), "next Tuesday" could mean 8 Dec, so I went with the date you gave.

**The plan.** You have 400 followers and no list, so the launch has to borrow other people's audiences. For an open-source Go CLI, Hacker News and developer subreddits are also the right ones. GitHub Trending ranks repos by stars gained in a short window, so I packed everything into one week:

- **Tue 15 Dec, 8:00 ET:** Show HN, the main event. Then your X thread at 8:30, linking the repo.
- **Wed 16:** r/golang, written as a "review my Go" post.
- **Thu 17:** r/devops, a discussion post about keeping secrets out of repos. Also submit to Golang Weekly, Changelog and Console.dev.
- **Fri 18:** r/commandline with the demo GIF, plus a Dev.to write-up, DevHunt and AlternativeTo.
- **Week of 4 Jan:** a retrospective thread and a PR to the awesome-go list. Nothing between 19 Dec and 3 Jan, because almost nobody is reading then. That also means **don't let the date slip**: 22 Dec would be a dead launch.

Each high-attention post gets its own day so you can reply to every comment. I left out Product Hunt for now: a CLI with no UI tends to do modestly there, and it would compete for your attention during launch week. It's a good option for mid-January if HN goes well. I also skipped LinkedIn, Indie Hackers and BetaList as poor fits.

**Do these 3 things first:**
1. **Today:** start leaving genuinely helpful comments in r/golang, r/devops and r/commandline, and read each sub's self-promo rules. Many subs auto-remove posts from accounts that only post their own links.
2. **By Mon 7 Dec:** fix the README, because every post sends people there. Put install and a quick start above the fold, add a 10–20 s demo GIF made with fake secrets, an honest "how it compares to gitleaks/trufflehog" section, a 1280×640 social preview image, and a tagged release. `drafts/github.md` has the exact README layout.
3. **By Thu 10 Dec:** write your answers to the 6 questions HN will almost certainly ask. "Why not gitleaks?" comes up in the first hour.

**On stars:** none of the posts ask for stars or upvotes, and I'd strongly advise against adding that. HN and Reddit treat it as vote manipulation and bury the post. The posts ask people to "try it on a repo and tell me what it gets wrong" instead. That gets you stars and also the usage and issues you said you want.

**Placeholders you need to fill.** I only know what you told me, so I didn't invent features, and these are bracketed in the drafts:
- what "cleans up" actually does (dedupe? sort? compare against `.env.example`?)
- what the secret scan covers and how (working tree or git history; patterns or entropy)
- the install command and repo URL
- your origin story
- one honest line on why tidyenv exists alongside gitleaks, trufflehog and dotenv-linter
- whether it works in pre-commit or CI, and whether it runs fully locally

HN commenters will read the code, so any claim that's even slightly off gets corrected in public.

**Checked:** all 21 drafts pass the length and rule checks (0 errors, 0 warnings). HN title is 79/80 chars and every X post is under 280. The limits come from general knowledge, not the live forms, so re-check the HN title limit and each subreddit's rules on the day. Run the check again after you fill the placeholders. The directory and newsletter forms aren't verified either.

Files are in `launch-kit-tidyenv/`:
- `launch-plan.md`: platforms, timeline, and what to do if Show HN flops
- `checklist.md`: day-by-day checkboxes
- `launch-brief.md`: positioning and assumptions
- `drafts/hackernews.md`, `drafts/reddit.md`, `drafts/x.md`, `drafts/github.md`, `drafts/directories-and-newsletters.md`
- `drafts.json`: what the checker validated
