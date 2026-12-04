# Reddit: three subs, three different posts, three days

Before each post, read the sub's sidebar and rules for: self-promo policy, required flair, promo-only days, minimum account age and karma. Rules change, and I haven't checked them live. If your account is new or only posts your own links, these will get auto-removed. Start commenting helpfully in these subs **today** (3 Dec).

Post each one around 9:00 ET and stay for 2 to 3 hours to reply. Never ask for upvotes or stars, and don't use alt accounts.

---

## Wed 16 Dec: r/golang (developer + code-review angle)

**Title (102):**
`I wrote a Go CLI that cleans up .env files and flags accidentally committed secrets – feedback welcome`

**Body:**
```
Hey r/golang. I've been working on tidyenv, an MIT-licensed CLI that does two things: cleans up .env files ([concretely what cleanup means]) and scans for secrets that got committed by accident.

Why I built it: [1-2 sentences, your real story].

A few Go-specific things I'd love eyes on:
- [design decision 1, e.g. how the .env parser handles quoting/multiline values]
- [design decision 2, e.g. how detection rules are defined and tested]
- [dependency choice, or 'zero external deps' only if true]

Install: [go install command]
Repo: [repo url]

It's early. I know [known limitation]. If you run it on a repo and it flags something wrong (or misses something), an issue with the example would help a lot. Happy to take criticism of the code too.
```
Why this angle: r/golang responds to "review my Go" much better than "use my tool". It also tends to bring PRs, which turns visitors into contributors.

---

## Thu 17 Dec: r/devops (value-first discussion)

r/devops is strict about self-promotion. Lead with the discussion. The tool is one paragraph, not the point. Edit the bullet list so it matches what *you* actually do.

**Title (88):**
`How do you keep secrets out of repos when your team lives in .env files? Here's my setup`

**Body:**
```
Every team I've seen uses .env files somewhere, and two things keep happening: the files drift into a mess (stale keys, duplicates, values nobody can explain), and sooner or later a real credential gets committed.

What I've seen work so far:
- a committed .env.example as the source of truth for which keys exist
- .env in .gitignore from day one, not after the first incident
- a secret scanner in pre-commit and/or CI (gitleaks, trufflehog, detect-secrets all work)
- when something does leak: rotate first, clean history second, since anything pushed should be treated as leaked

I built tidyenv (open source, Go, MIT) to cover the .env side of this: it [concretely what cleanup means] and flags secrets that got committed by accident. [Where it fits: local check / pre-commit / CI, whichever is true.] Repo: [repo url]

Not trying to replace gitleaks or a secrets manager. Genuinely curious what your setup looks like and where something like this would or wouldn't fit.
```
If the sub only allows promo in a weekly thread, post a shortened version there instead.

---

## Fri 18 Dec: r/commandline (show-the-UX)

**Title (83):**
`tidyenv: a small CLI that tidies .env files and catches committed secrets (Go, MIT)`

**Body:**
```
[demo GIF or link to it]

tidyenv is a CLI I wrote in Go. Point it at a project and it [concretely what cleanup does] and flags secrets that were committed by accident.

Install: [install command]
Usage: [the one command people should run first, e.g. tidyenv check .]

Repo: [repo url]

I spent a while on the output format ([only if true]) so it's readable in a terminal. Feedback on the UX (flags, output, exit codes) is very welcome.
```

---

## Held for January (week of 4 Jan)
- **r/opensource** and **r/coolgithubprojects**: short link posts. Lower intent, but cheap.
- Skip r/programming (it removes most self-promo) and r/SideProject (the audience isn't developers with `.env` problems).
