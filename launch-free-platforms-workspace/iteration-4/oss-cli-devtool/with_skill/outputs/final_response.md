Your launch plan and all the posts are ready in `launch-kit-tidyenv/`. One thing to check first: today is Friday Dec 4, so "next Tuesday" could mean **Dec 8**. I planned for **Tue Dec 15**, the date you gave. Dec 8 leaves too little time to get the README and demo ready.

**The plan:** with ~0 stars, 400 followers and no list, your stars and users will come from Hacker News and a few subreddits, all pointing at a README that makes people want to try it. GitHub Trending counts stars gained in a short window, so the big posts go on four days in a row:

- **Tue Dec 15, ~8am ET:** Show HN (the main event). Block 8am–1pm to reply to comments.
- **Wed Dec 16:** r/golang (Go angle, asking for code review)
- **Thu Dec 17:** r/commandline (how the CLI feels to use, with real terminal output)
- **Fri Dec 18:** r/opensource (looking for first users and contributors)
- **X** backs these up: a teaser on Dec 8, a launch thread on Dec 15, a 48-hour recap and a one-week retro. Peerlist is optional. Golang Weekly, Console.dev, Changelog News, DevHunt and a Dev.to write-up come after launch.

All of it is done before the holiday slump, which starts around Dec 19. If the README and demo GIF won't be ready by Dec 14, launch on **Tue Jan 12** instead of a half-ready launch the week before Christmas.

**Skipped:** Product Hunt. A CLI with no web UI looks weak in its gallery, Tuesday is its busiest day, and running it alongside Show HN alone is too much. It could work in January for a bigger release. LinkedIn, Indie Hackers and BetaList don't fit a free open source CLI.

**Do these 3 things first:**
1. **Today:** read the rules of r/golang, r/commandline and r/opensource, and start commenting there for real. Brand-new accounts that only post links get filtered.
2. **By Dec 7:** rewrite the README (what it is and why, demo GIF, one-line install, an example, a Limitations section). Add repo topics, issue templates and a few good-first-issues. Every post links here.
3. **By Dec 7:** record a 15–45 second terminal GIF showing a messy .env being cleaned up and a committed secret being caught. Also make the 1280×640 preview image that shows when the repo link is shared.

**The Show HN post** (the rest are in `drafts/`):
> **Show HN: tidyenv – Clean up .env files and catch committed secrets (Go, MIT)**
>
> The first comment covers why you built it, what "clean up" does, how detection works, limitations, and how it compares with gitleaks, trufflehog and dotenv-linter. HN will ask about all of these, so fill them in honestly.

None of the posts ask for stars or upvotes. HN and Reddit penalize that, and a vote ring can sink the launch. They ask people to try it and tell you what it gets wrong. That's also how you get real users: issues and PRs, not just stars.

**Placeholders to fill (by Dec 9):** you only told me what it does at a high level, so I didn't invent features. Fill in:
- your name and your story of why you built it
- the repo URL and install command
- what "clean up" actually does
- how the secret detection works: patterns or entropy, and whether it checks the working tree, staged files or git history
- which secrets it misses, and whether it rewrites history
- an honest comparison with existing tools

I deliberately didn't claim a pre-commit hook, CI mode, specific providers, speed or Homebrew. Add any of them only if they're true. After filling in, re-run `check_drafts.py`. The current drafts pass the check with 0 errors and 0 warnings.

**Check on the live sites:** the platform rules came from general knowledge, not the live sites. Before posting, check the Show HN guidelines, each subreddit's sidebar (self-promo days, karma minimums), the start day of the Peerlist Launchpad cycle, and awesome-go's requirements (likely a January PR).

Files in `launch-kit-tidyenv/`:
- `source.md`
- `launch-brief.md`
- `launch-plan.md`
- `drafts/` (hackernews, reddit, x, peerlist, github, directory)
- `drafts.json`
- `claims.md`
- `checklist.md`
