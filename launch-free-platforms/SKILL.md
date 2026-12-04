---
name: launch-free-platforms
description: Plan and write a product launch on FREE platforms — pick the right ones for the product, build a dated timeline, and draft platform-native copy for Product Hunt, Hacker News (Show HN), Reddit, X, LinkedIn, Indie Hackers, BetaList, Peerlist, app stores, extension and integration marketplaces, GitHub and free launch directories, then check every draft against each platform's limits and rules. Use this skill whenever someone is launching, relaunching or announcing a product, app, SaaS, AI tool, dev tool, open-source project, browser extension, MCP server or Claude skill without a paid budget, or asks for a launch plan, launch checklist, launch-day copy, a Product Hunt tagline or maker comment, a Show HN post, "where should I launch", or "help me get my first users" — even if they only name one platform. For paid placements, sponsorships, ads or fast-track fees, use the launch-paid-platforms skill instead (both can be used together).
---

# Launch on free platforms

Turn one product brief into a launch kit for the platforms that cost nothing to use: which ones, in what order, with copy written for each community and checked against its rules.

The value of this skill over generic launch advice is in three things, so protect them:
1. **Platform-native copy.** Each community punishes the wrong tone (marketing speak on Hacker News, a bare link on Reddit). One core message, rewritten per platform.
2. **Hard limits and rules, checked by a script** rather than eyeballed.
3. **A dated, ordered plan** — launches fail more from bad sequencing (no assets ready, everything posted the same hour) than bad copy.

**Scope:** free submissions, free listings and organic posts. Where a platform also sells a paid upgrade (BetaList expedite, Uneed skip-the-line, AI-directory fast-tracks), plan the free path here and mention that a paid option exists. If the person has a budget for paid placements, sponsorships or ads, use the `launch-paid-platforms` skill alongside this one.

## Ground rules

- **Draft, don't post.** Produce copy and a plan; the person posts it themselves. Never automate posting, upvoting or comment seeding — Product Hunt, Hacker News and Reddit all detect coordinated activity, and a penalty can sink the launch.
- **Never ask for votes or stars, on any platform.** No "upvote us", no "a star would mean a lot", not on Product Hunt, Hacker News or Reddit, and not in the X/LinkedIn/email posts that point people there either — those posts are what turns into a vote ring. Ask for feedback, or to "check it out", instead. `scripts/check_drafts.py` flags this.
- **Don't present guesses as facts.** Every factual claim in copy must trace back to something the person told you. If it doesn't, use a `[placeholder]` and list it under assumptions. Launch copy gets quoted back by commenters; an invented "two-way sync" or "no card needed" becomes a public correction. The easy-to-miss kinds:
  - **features and integrations** ("zero config", "clickable timestamps", "works in CI")
  - **roadmap status** — something "coming" stays "coming" ("Pro tier coming soon", not "Pro is $6/mo")
  - **UI and speed** ("right next to the player", "in seconds")
  - **numbers and people** (user counts, percentages, "most of our users are students"; "team of 2" doesn't mean "two co-founders, no funding")
  - **hidden assumptions** — claims smuggled into questions or "who it's not for" lines ("is the button on the YouTube page in the way?" assumes where the UI is; "not for clinics without Dentrix" turns "integrates with" into "requires")
  - **offers** (discounts, launch codes, trial terms)
  Strong-sounding copy built on guesses is worse than plainer copy with a few placeholders.
- **Rules go stale.** Each reference file has a `Last verified` date. If it is more than ~6 months old, or the launch is high-stakes, tell the person which limits to re-check on the live submission form (and re-check yourself if you have web access).
- **Be honest about fit.** If a platform is a poor match (a B2B dental tool on Product Hunt, a landing page with no product on Show HN), say so plainly, suggest where the buyers actually are, and leave weak channels out rather than padding the plan.

## Workflow

### 1. Intake — fill the launch brief

First save the person's own words — every message they sent about the product, verbatim, nothing added — to `source.md` in the output folder. This is the record every claim is checked against; your brief is not, because the brief is where inferences creep in. Append to it if they tell you more later.

Copy `templates/launch-brief.md` into the output folder and fill it from the conversation. Ask only for what is missing *and* changes the plan; the essentials are:
- what the product is, in one sentence, and the **product type** (see matrix below)
- **stage**: pre-launch / beta / public launch / relaunch / major update
- target user and the problem they have
- launch date (or "flexible") and timezone — if a relative date ("next Tuesday") is ambiguous, say which date you used
- **what's happening around that date for this audience** — holidays and dead weeks (late December), the buyer's industry calendar (budget or benefits resets, tax season, back-to-school, major conferences, big product events in the category). Note anything that should move the date or shape the message, e.g. "insurance benefits reset Jan 1, so January copy can lead with filling recall chairs"
- what exists already: live URL, demo video, screenshots, existing audience (email list, followers, community)
- goal: signups, paying users, GitHub stars, feedback, press

If the person wants to move fast, make sensible assumptions, write them in the brief under "Assumptions", and carry on.

### 2. Core positioning

Before any platform copy, write the core message in the brief: one-liner (≤60 chars), the problem, who it is for, what makes it different, proof (numbers, users, demo), and the call to action. Every platform draft is a rewrite of this — keeping it in one place stops the drafts drifting into different products.

If the Product Hunt connector is available (`mcp__producthunt__*` tools), use the read-only `search_products` / `get_alternatives` to find competitors and see how they position themselves; note real differentiators in the brief.

### 3. Pick platforms

✅ = core for this type, ◐ = worth it if there is time or a fit, blank = usually skip.

| Platform | B2B SaaS | Dev tool / API | AI tool | Open source | Mobile app | Browser ext | Consumer web | Game |
|---|---|---|---|---|---|---|---|---|
| Product Hunt | ✅ | ✅ | ✅ | ◐ | ✅ | ✅ | ✅ | ◐ |
| Hacker News (Show HN) | ◐ | ✅ | ◐ | ✅ | | ◐ | ◐ | ◐ |
| Reddit (niche subs) | ◐ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| X | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| LinkedIn | ✅ | ◐ | ✅ | | | | | |
| Indie Hackers | ✅ | ◐ | ◐ | | ◐ | ◐ | ◐ | |
| BetaList (pre-launch/beta only) | ✅ | ◐ | ✅ | | ✅ | ◐ | ✅ | |
| Peerlist Launchpad | ◐ | ✅ | ✅ | ✅ | ◐ | ◐ | ◐ | |
| App stores (Tier 2) | | | | | ✅ | | | ✅ |
| Extension / IDE marketplaces (Tier 2) | | ✅ | ◐ | ◐ | | ✅ | | |
| Integration marketplaces (Tier 2) | ✅ | ◐ | ◐ | | | | | |
| Package registries & GitHub (Tier 2) | | ✅ | ◐ | ✅ | | | | |
| AI registries (Tier 2) | | ◐ | ✅ | ◐ | | | | |
| Review sites (free listing) | ✅ | ◐ | ◐ | | | | | |
| Free directory long tail (Tier 3) | ✅ | ✅ | ✅ | ◐ | ◐ | ✅ | ✅ | |

For niche B2B products (dental, legal, construction…), the best free channels are usually outside this table: the partner/integration directories of the software they already use, industry forums and Facebook/LinkedIn groups, and review sites. Name them.

Narrow to what the person can actually execute — two platforms done well beat eight done badly. A solo founder with no audience usually gets the most from: Reddit niche subs + one launch platform + X, with Show HN if technical.

### 4. Read only the references you need

| Tier | When | Read |
|---|---|---|
| 1 — full playbook | each chosen Tier 1 platform | `references/tier1/<platform>.md` (producthunt, hackernews, reddit, x, linkedin, indiehackers, betalist, peerlist) |
| 2 — category checklist | product ships through a store or marketplace | `references/tier2/<category>.md` (app-stores, extensions-ide, integration-marketplaces, dev-registries, ai-registries) |
| 3 — long tail | person wants "submit everywhere" coverage | `references/tier3-directories.csv` — free or free-queue listings; filter by `best_for` |

Also read `references/timing-and-sequencing.md` when building the timeline.

### 5. Build the timeline

Fill `templates/timeline.md` with real dates working back from launch day (T-30 → T+7). Sequence so that:
- store/marketplace approvals and BetaList's free queue start earliest (they take days to weeks)
- store and marketplace listings **go public about a week before the spike day** (T-7), with beta users asked to rate them — not on launch day
- the dates avoid dead weeks and use the audience's calendar noted in intake
- the big spike platform (usually Product Hunt) gets its own day, with supporting posts timed around it
- **each high-attention post (Product Hunt, Show HN, each Reddit sub) gets its own day** when the team is small — the person needs hours to answer comments on each
- the person has blocked time to reply to comments for the first several hours on every platform

### 6. Draft per platform

For each chosen platform, write drafts following its reference file's template and tone notes. Keep the facts identical to the core positioning; change length, tone, structure and emphasis.

Then write all drafts into `drafts.json` (format below) and run:

```bash
python3 scripts/check_drafts.py <output-folder>/drafts.json --source <output-folder>/source.md
```

The script checks character limits from `scripts/limits.json` and flags rule-breaking phrases (vote or star requests, hype words on HN, etc.). Fix every ERROR. For WARNINGs, fix or note why it is fine.

It also prints **CLAIM** lines: wording that usually smuggles in an unstated fact (team roles, "not for"/"requires" lines, where the UI sits, speed, offers, features, numbers) and that does not appear in `source.md`. These are the claims that slipped through in past runs even when the copy otherwise looked careful, so do not wave them through. For each one, either quote the sentence in `source.md` that states it, or rewrite it: use the person's exact words ("a team of two", "integrates with Dentrix"), make it a `[placeholder]`, or delete it. Keep in mind that a question ("is the button in the way?") or a "who it's not for" line asserts a fact just as much as a statement does. Re-run until there are no ERRORs and every remaining CLAIM is backed by a quote.

The script only catches wording patterns, so finish with a **claims pass** written to `claims.md`: one table row for every factual claim in every draft (feature, integration, number, status, UI, speed, team, offer, exclusion), with columns `draft | claim | source quote from source.md`. Quote `source.md`, not the brief. A row with no quote means the claim becomes a `[placeholder]` in the draft (and an entry under Assumptions) or comes out. Only deliver once every row has a quote or a placeholder.

```json
[
  {"platform": "producthunt", "field": "tagline", "text": "..."},
  {"platform": "hackernews", "field": "title", "text": "Show HN: ..."},
  {"platform": "reddit", "field": "title", "text": "...", "note": "r/SideProject"}
]
```
Valid `platform`/`field` pairs are the keys in `scripts/limits.json`. Fields with no limit (e.g. `maker_comment`) can still be included so the phrase checks run on them.

### 7. Deliver the launch kit

Write to a folder named `launch-kit-<product>/`:

```
source.md              # the person's own words, verbatim
launch-brief.md        # filled brief + positioning + assumptions
launch-plan.md         # chosen platforms (and why), skipped platforms (and why), timeline
drafts/<platform>.md   # ready-to-paste copy per platform, with asset specs and posting notes
drafts.json            # what the checker validated
claims.md              # every factual claim → quote from source.md, or [placeholder]
checklist.md           # every action as a checkbox, in date order, incl. Tier 3 submissions
```

Scale the kit to the request: if the person asked for two pieces of copy, deliver those (plus a short note on channel fit) rather than a full 30-day plan.

Finish with a short summary in chat: the platforms chosen, launch day, the 3 things to do first, any `[placeholders]` to fill, and any limits that need re-verifying on the live forms.

## Updating this skill

When a run invents a fact the checker missed, add the wording pattern to `claim_rules` in `scripts/limits.json`.

When a platform changes a rule or limit, update both the reference file (and its `Last verified` date) and `scripts/limits.json`. Add new free directories as rows in the Tier 3 CSV rather than new files.
