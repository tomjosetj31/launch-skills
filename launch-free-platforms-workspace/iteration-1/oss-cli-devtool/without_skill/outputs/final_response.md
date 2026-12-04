The plan and all the posts are ready, in two files:

- **`launch-plan.md`**: the strategy, a day-by-day checklist from now to Dec 15, an hour-by-hour plan for launch day, and the follow-up through early January
- **`posts.md`**: every post ready to paste: X warm-up tweets, the 8-tweet launch thread, follow-ups and reply templates, the Show HN title and first comment with prepared FAQ answers, three Reddit posts (r/golang, r/devops, r/commandline), LinkedIn, a dev.to/blog post, newsletter pitches, a DM to early testers, v0.1.0 release notes, and a README header

**The core strategy:**

1. **Your 400 followers won't carry this, and that's fine.** For a Go CLI, the big audiences are people you don't need followers to reach: **Show HN** (Tue Dec 15, about 8:15 AM ET), **r/golang** the same day, and r/devops and r/commandline later in the week. Newsletters like Golang Weekly, Console.dev and Changelog plan a week or more ahead, so **pitch them by Dec 10**. X is there to back these up, not to be the main channel.

2. **Getting people to actually use it is mostly repo work, not posting.** Before Tuesday you need:
   - a demo GIF at the top of the README (made with `vhs`)
   - `brew install` and `go install` both working
   - a **pre-commit hook** and a **GitHub Action**

   That's how a star turns into a user. You have about 4 days of repo work (Dec 3–6).

3. **Answer "why not gitleaks?" before anyone asks.** It will be the first HN comment. Position tidyenv as the narrow, zero-config tool for everyday `.env` files. Gitleaks and trufflehog are the right choice for scanning a whole org. Be generous about them; that earns trust on HN.

4. **Don't ask anyone to upvote on HN.** HN detects voting rings and buries the post. Ask friends to *try it and file an issue* instead. That's the DM template in `posts.md`.

5. **Plan a second push on Jan 5–6.** Dec 21 to Jan 4 is dead time. Ship v0.2 with the most-requested feature and post a "what happened when I launched" write-up. It often does better than the launch itself.

**What to expect:** if Show HN doesn't reach the front page, the plan should still get you about 75–250 stars in the first week. If it does, 800 or more is plausible. The best sign that people are really using it is issues filed by strangers. Reply to those within hours during launch week.

**Assumptions I made (please check them):**
- The commands are `tidyenv fix`, `tidyenv scan` (which also covers git history) and `tidyenv example`. Every post is built around these, so swap in your real commands and flags.
- It runs fully offline, with no telemetry.
- It ships as a single binary.
- The repo is `github.com/YOURNAME/tidyenv`. Find-and-replace that everywhere.
- I left `[brackets]` where only you can fill in true details: your origin story, how detection works, known limitations, and real numbers. Don't publish anything you haven't verified, especially speed claims. Test `fix` against comments and multiline values first, because someone on HN will try exactly that.

I skipped Product Hunt on purpose. It's weak for open-source CLIs without an existing audience, and it would pull your attention away from HN on launch day. Nothing has been posted anywhere; it's all drafts for you to publish.
