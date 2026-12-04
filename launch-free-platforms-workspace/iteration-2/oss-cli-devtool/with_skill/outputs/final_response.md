The plan and all the posts for tidyenv's launch are written and saved in `launch-kit-tidyenv/`. Every draft passed the checker for platform length limits and banned phrases (vote or star requests, hype words on HN). Nothing has been posted.

**Date:** I planned for **Tuesday 15 December**, the date you gave. Today is Thursday 3 December, so "next Tuesday" could also mean 8 December. If you meant the 8th, tell me and I'll squeeze the timeline.

**The plan in short:** with 400 followers and no list, your audience can't carry the launch. Hacker News and a few Go/DevOps subreddits can. Stars on GitHub mostly come from GitHub Trending, which rewards stars gained in a short burst. So all the big posts land in four days, one per day, leaving you time to answer every comment:

- **Tue 15 Dec, 8:00 ET:** Show HN, linking straight to the repo. This is the main push.
- **Same day, ~11:00 ET:** X post with a demo GIF.
- **Wed 16:** r/golang
- **Thu 17:** r/devops
- **Fri 18:** r/commandline and r/coolgithubprojects, plus submissions to Golang Weekly, Console.dev and Changelog News
- **19–22 Dec:** DevHunt, AlternativeTo and a week-one recap on X
- **January:** an awesome-go pull request, once launch-week fixes are in

**What I left out:** Product Hunt (a CLI with no visual demo and no audience makes a weak launch there, and you only get one, so save it for a v1.0), LinkedIn, Indie Hackers and BetaList.

**First three things to do (this week, before any posting):**
1. **Make the README the landing page.** Put a 10–20 second terminal demo GIF at the top, then a one-line install (`go install` plus a Homebrew tap) and a short output example. `drafts/github.md` has the new README top section, repo description, topics and release notes. Every post links here, and if people can't try it within a minute, the posts are wasted.
2. **Cut a tagged release with prebuilt binaries** (goreleaser makes this one step) and test the install on a clean machine.
3. **Get 3–5 developer friends to run it on real repos by Monday 7 December.** You're after bugs, not stars. Also start leaving genuinely helpful comments (no links) in r/golang and r/devops now, so your account isn't a cold, brand-new poster on the day.

**Fill these placeholders first.** I didn't make up any features, so the drafts have eight slots. Fill them once in `launch-brief.md` and paste them through:
- `[REPO_URL]` and `[INSTALL]`
- `[CLEANUP]`: what "clean up" actually does
- `[DETECTION]`: how secrets are found
- `[SCOPE]`: working tree only, or git history too? People will assume "committed" means history, so say plainly if it doesn't.
- `[LOCAL]`: confirm it makes no network calls. Nobody will run a 0-star secrets tool without knowing this, so only claim it if it's true.
- `[CI]`: exit codes, pre-commit hook, or none yet
- `[WHY]`: the real reason you built it

**Expect "why not gitleaks?" as the first HN comment.** I've drafted an honest answer: tidyenv is narrower and focused on `.env` files, a local companion rather than a replacement. If it does something gitleaks can't, name it, because that will be your strongest line.

**On stars:** none of the drafts ask for stars or upvotes, and the README shouldn't either. HN and Reddit treat that as vote-begging and bury the post. Ask people to try it and tell you what breaks; stars come from use. The best sign that people are really using it is issues and pull requests from strangers, which is why the plan includes "good first issue" labels.

**Check before posting:**
- r/golang has been sending small or new projects to a weekly "Small Projects" thread instead of allowing standalone posts. Check the sidebar; the draft works there too.
- r/devops limits self-promotion, so read its rules too.
- The platform limits I used come from general knowledge as of December 2026. Glance at the live forms.

**Files:**
- `launch-kit-tidyenv/launch-brief.md`: positioning, competitors, assumptions, placeholder table
- `launch-kit-tidyenv/launch-plan.md`: platforms chosen and skipped, the dated timeline, what to do if HN doesn't take off
- `launch-kit-tidyenv/checklist.md`: every step as a checkbox, in date order
- `launch-kit-tidyenv/drafts/`: copy for HN, Reddit, X, the repo, and directories/newsletters
- `launch-kit-tidyenv/drafts.json` and `check_output.txt`: what the checker validated
