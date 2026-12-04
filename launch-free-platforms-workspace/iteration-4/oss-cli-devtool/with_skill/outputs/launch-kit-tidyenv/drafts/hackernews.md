# Show HN — tidyenv

**When:** Tue Dec 15, 2026, ~8:00am ET (5:00am PT). Block 8am–1pm ET to reply to comments.
**URL field:** the GitHub repo URL (Show HN requires something people can try — the repo + install command is it).
**Text field:** leave empty; post the first comment below immediately after submitting.

Posting notes
- Fill every `[placeholder]` with the real answer before posting. HN commenters will ask exactly these questions (how detection works, false positives, "why not gitleaks?"). Vague answers get punished; honest "it doesn't do that yet" gets respect.
- Do not share the HN link with "please upvote", and don't ask friends to vote or comment. On X, mention you're on Show HN; link the repo, not the HN thread.
- If it gets no traction, don't repost the same day. HN tolerates one repost after a while if the first got no attention; moderators also run a "second chance" pool.
- Re-check https://news.ycombinator.com/showhn.html before posting (rules last verified from general knowledge).


---

## title

~~~~
Show HN: tidyenv – Clean up .env files and catch committed secrets (Go, MIT)
~~~~

## first_comment

~~~~
Hi HN, I'm [your name]. tidyenv is an open source CLI written in Go. It does two jobs: it cleans up .env files, and it catches secrets that got committed by accident.

Why I built it: [one or two specific sentences about when this bit you – the messy .env file, or the key you found in a commit].

What "clean up" means today: [list only what it actually does – e.g. sorting keys, removing duplicates, flagging empty values].

How the secret detection works: [the technically interesting part – pattern rules vs. entropy, whether it looks at the working tree, staged files or git history, and how you keep false positives down].

Try it:
  [install command]
  [one command to run against a repo]

Limitations: [be explicit – which kinds of secrets it will miss, and what it does NOT do, e.g. whether it rewrites history. If it doesn't, say what to do after a hit: rotate the key].

Compared with existing tools: [one honest sentence on gitleaks / trufflehog / dotenv-linter – why you wanted these two jobs in one tool, or what you do differently].

It's MIT licensed and the repo is basically brand new. I'd appreciate feedback, particularly on false positives/negatives in the secret detection and whether the .env cleanup does what you'd expect on your own files.
~~~~
