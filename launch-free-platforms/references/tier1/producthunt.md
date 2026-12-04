# Product Hunt

Last verified: 2026-12 (from general knowledge — re-check limits on the live launch form)

## What it is good for
A one-day spike of traffic, early adopters, backlinks and a "Featured on Product Hunt" badge. Best for SaaS, AI tools, consumer apps, dev tools and extensions with a polished, try-it-now product. Weak for enterprise-only or invite-only products.

## Mechanics
- The daily leaderboard resets at **12:01am Pacific time**. Launching right at the reset gives the full 24 hours.
- Launches can be scheduled ahead of time. Makers can hunt their own product; a well-known hunter is optional, not required.
- Being **Featured** (on the homepage) is decided by Product Hunt's curators, not votes alone. Quality, clarity and a working product matter.
- Day of week: Tuesday–Thursday is most competitive (more traffic, more rivals). Weekends and Monday are quieter — easier to rank, less traffic. Pick based on goal: badge → quieter day; traffic → mid-week.
- If the Product Hunt connector is available, `start_launch`, `prepare_launch_asset`, `update_launch` and `open_launch_editor` can create the draft launch for the person to review. Never call `submit_launch` without explicit confirmation from the person.

## Fields and limits (verify on the form)
| Field | Limit | Notes |
|---|---|---|
| Name | 40 chars | Product name only, no tagline in the name |
| Tagline | 60 chars | What it does, for whom. No "the best", no emoji spam |
| Description | 260 chars (verify — the form may now allow more; 260 is the safe target) | Expand on the tagline: problem → solution → key features |
| Thumbnail | 240×240, GIF allowed | Must read at small size |
| Gallery | 1270×760 recommended, at least 2 images | First image is the hero; show the product, not a logo |
| Video | YouTube/Loom link | Under ~2 minutes, product in first 10 seconds |
| Topics | up to 3 | Pick specific ones over broad ones |
| First (maker) comment | no hard limit, aim ~150–300 words | Posted by the maker right after launch |

## Rules that bite
- **Don't ask for upvotes** anywhere (copy, DMs, emails, social). Ask people to "check it out" or "share feedback". Product Hunt detects vote rings and new-account upvotes and can demote or remove the launch.
- Don't send people a direct link that bypasses normal browsing *en masse* from brand-new accounts — those votes are discounted.
- One launch per product unless there is a significant new version (generally months apart).

## Tone
Friendly, maker-to-maker, concrete. Show personality, but the tagline must be instantly clear to a stranger scrolling past.

## Templates

**Tagline patterns** (≤60 chars):
- `<Verb> <outcome> without <pain>` — "Ship docs without writing them"
- `<Category> for <audience>` — "Uptime monitoring for indie hackers"
- `<Outcome> in <time>` — "Turn any repo into a changelog in 1 click"

**Maker comment:**
```
Hey Product Hunt 👋 I'm <name>, maker of <product>.

The problem: <one or two sentences, specific, ideally personal>.

What <product> does:
• <feature → benefit>
• <feature → benefit>
• <feature → benefit>

<Who it's for / who it's not for.>

<Launch offer, if any — e.g. "PH community gets 3 months free with code PH2026".>

I'd love your honest feedback — especially <a specific question>. I'll be here all day answering questions.
```

## Launch-day checklist
- [ ] Draft launch scheduled for 12:01am PT, all assets uploaded, preview reviewed
- [ ] Maker comment ready to paste the moment it goes live
- [ ] Teammates added as makers so they show up in comments
- [ ] Notify existing audience (email, X, LinkedIn, communities) with "we're live, feedback welcome" — not "please upvote"
- [ ] Reply to every comment within the hour, all day
- [ ] Landing page shows a PH-specific welcome/offer if possible
- [ ] T+1: thank-you post, add badge to site, write down metrics

## Common mistakes
- Gallery made of logos and slogans instead of product screenshots
- Tagline that needs the description to make sense
- Launching with a waitlist only — most voters want to try it now
- Going quiet after the first hour
