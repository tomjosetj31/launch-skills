I wrote a launch plan for tidyenv on Tuesday, Dec 15, and every post you'll need. There are two files:

- **launch-plan.md**: the timeline, the README checklist, a ranking of where to post, and what to track
- **posts.md**: ready-to-paste text for Show HN, X, LinkedIn, Reddit, dev.to, warm-up DMs, newsletter pitches and awesome-list entries

**Before you post anything:** I don't know tidyenv's real commands, so I used made-up ones (`tidyenv scan`, `fix`, `check --staged`, a Homebrew tap). Everything in `[brackets]` needs your real commands, numbers and stories. The leaked-key story especially has to be true.

**The strategy:**

With 400 followers and no email list, your own audience won't carry this. You need to reach other people's audiences, mainly Hacker News and r/golang. Your GitHub README is the page everyone lands on, so it decides whether a visit becomes a star.

**Timeline (times US Eastern):**

1. **This weekend (Dec 4–6), the most important part: get the repo ready.**
   - Add a short demo GIF at the top of the README (record it with `vhs`).
   - Make install one line: a `go install` command, a Homebrew tap, and downloadable binaries built with GoReleaser.
   - Add a pre-commit hook. This is what turns people who try it once into people who keep using it.
   - Say clearly that it runs offline and sends nothing anywhere.
   - Add a "found a secret? rotate it first" section.
   - Add a short, honest comparison with gitleaks, trufflehog and dotenv-linter.
2. **Next week (Dec 7–11): warm up.**
   - Post 3–4 times on X, building up to the launch.
   - DM 10–15 dev friends and ask them to try it and give honest feedback. Don't ask anyone to upvote on HN: it detects coordinated voting and will bury the post.
3. **Launch day (Tue Dec 15):**
   - Post the Show HN around 8:00–8:30am and add the first comment I wrote for you right away.
   - Post the X thread and LinkedIn post around 8:30.
   - Post to r/golang around 11am, with the focus on how it's built in Go.
   - Stay at your desk and answer every comment until about 6pm. If someone reports a bug, ship a fix that day and reply with the link.
4. **Rest of that week:**
   - Wed: the dev.to article ("I scanned my old side projects for leaked secrets…") and an r/devops post
   - Thu: r/commandline and pull requests to awesome-lists (awesome-go has quality requirements, so read its rules first)
   - Fri: a recap post on X with real numbers
   - Pitch Golang Weekly, Console.dev, TLDR and DevOps Weekly too.
5. **Skip Product Hunt for now.** For an open-source CLI with no audience it costs a full day for few installs. Reconsider in January.

**Be ready for one question:** "Why not just use gitleaks?" Answer honestly. gitleaks and trufflehog are better for scanning secrets in CI. tidyenv is for the local `.env` workflow: it cleans the file *and* catches the "oops, I committed my `.env`" mistake. Prepared replies are in posts.md.

**Realistic expectations:** with a strong README and an active launch day, 100–300 stars in the first week is a good result. A Show HN that reaches the front page could bring 1,000 or more, but that's partly luck. If it doesn't take off, you're allowed to post it to HN once more a few days later.
