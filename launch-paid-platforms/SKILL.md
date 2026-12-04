---
name: launch-paid-platforms
description: Plan and write a PAID product launch — decide which paid placements are worth the money, estimate cost per signup and break-even, split a budget, sequence the buys around launch day, write the sponsored copy, and set up tracking. Covers paid directory fast-tracks and featured listings (BetaList, Uneed, AI tool directories), newsletter sponsorships (TLDR, Ben's Bites, niche newsletters), launch ads (Product Hunt ads, Reddit, X, LinkedIn, Carbon/EthicalAds), lifetime-deal marketplaces (AppSumo), crowdfunding and paid PR. Use this skill whenever someone has a launch budget, asks "is X worth paying for", "where should I spend $N on my launch", "should I sponsor a newsletter", "is AppSumo worth it", wants sponsored/ad copy for a launch, or compares paid launch options — even if they don't say "paid". For free platforms (organic Product Hunt, Show HN, Reddit posts), use the launch-free-platforms skill instead; the two work together.
---

# Launch on paid platforms

Help someone spend a launch budget where it actually pays back, and avoid the many paid options that don't.

What this skill adds over generic advice:
1. **Unit economics first.** Every buy is judged against what a signup or customer is worth to *this* product, with the maths done by `scripts/roi_estimate.py`, not vibes.
2. **Honest vetting.** A lot of paid "launch services" are low-value or break platform rules. Say so.
3. **Sequenced, tracked buys.** Each placement gets a date, a unique UTM and promo code, so the person learns what worked.

## Ground rules

- **The person pays, not you.** Draft plans, copy and campaign drafts; never complete a purchase or submit a paid campaign. If the Product Hunt connector is available, you may create and edit an ad draft (`ads_get_context`, `ads_start_draft`, `ads_update_draft`, `ads_prepare_image`), but call `ads_prepare_checkout` or `ads_submit_campaign` only after the person has confirmed the exact item and total in chat.
- **Never invent prices or audience stats.** Prices and reach change constantly. Use figures the person gives you, a current rate card/media kit you can read, or mark the field `[get quote]` and tell them how to get it. `references/paid-options.csv` only has rough price *tiers*, all marked unverified.
- **Never buy votes, reviews, stars or followers.** Paid upvote services, review farms and star sellers violate Product Hunt, G2, app store and GitHub rules, get accounts banned, and are detectable. Refuse to plan them and explain why. See `references/red-flags.md`.
- **Paid supports a launch; it rarely is one.** Paid placements work best pointed at a product that already converts and a launch moment that already exists (often the free launch from `launch-free-platforms`). If the landing page or onboarding is weak, say spending should wait.

## Workflow

### 1. Intake

Fill `templates/budget-plan.md`. Ask only for what's missing and changes the answer:
- product, product type, stage, launch date
- **budget**: total and hard cap; whether it can be spent over weeks
- **goal**: signups, paying customers, awareness, beta testers, pre-orders/backers
- **economics**: price, expected free→paid conversion, rough lifetime value (LTV) or first-year value per customer. For free/open-source products, the goal is reach — judge by cost per visit/signup.
- what's already planned for free channels
- **the audience's calendar around launch** — holidays and dead weeks, the buyer's industry cycle (budget or benefits resets, tax season, conferences), and newsletter/ad booking lead times. It decides when a placement runs and can give the copy its hook (e.g. "benefits just reset — fill your January recall chairs")

If they're unsure about conversion or LTV, use conservative ranges, label them assumptions, and show how the answer changes.

### 2. Work out what a signup is worth

From the economics, compute the **maximum affordable cost per signup** (value per customer × signup→customer rate, and leave margin — aim to pay well under it). This number is the filter for everything else. Put it at the top of the plan in plain words: "Each signup is worth roughly $X to you; anything costing more than ~$Y per signup loses money."

### 3. Check positioning and readiness before spending

Paid traffic amplifies whatever it lands on — including a weak pitch. Before choosing placements, answer briefly in the plan:
- **What will people compare this to?** Name the free or incumbent alternatives the audience already uses (e.g. gitleaks/trufflehog and GitHub push protection for a secrets scanner). If the product loses that comparison on its headline feature, say so and lead the copy with the angle where it wins.
- **Is demand proven for the thing being sold?** If there are no paying users yet, or the paid product doesn't exist (a planned dashboard, a "coming" Pro tier), the cheapest high-value spend is often **validation**, not reach: a handful of paid user interviews, a waitlist with a price shown, or a pre-order test. Recommend that before (or alongside) placements and say how much to set aside.
- **Will the destination convert?** Landing page, onboarding and the store listing need to work and show social proof before paying to send people there.

If any answer is "no", shrink the paid plan to a small test and put the rest in reserve or validation.

### 4. Shortlist options

Read only the references that fit:

| Option type | Read | Typical fit |
|---|---|---|
| Directory fast-tracks & featured listings | `references/paid-directories.md` | cheap; good for AI tools, SaaS, indie products on a tight budget |
| Newsletter sponsorships | `references/newsletter-sponsorships.md` | dev tools, AI tools, B2B — the most reliable paid launch channel when the audience matches |
| Launch ads (Product Hunt, Reddit, X, LinkedIn, dev ad networks) | `references/launch-ads.md` | when you can target the exact niche and test small |
| Lifetime-deal marketplaces | `references/deal-marketplaces.md` | SaaS wanting cash + users fast, accepting support load and low prices |
| Crowdfunding | `references/crowdfunding.md` | hardware, games, consumer products needing pre-orders |
| PR & press | `references/pr-and-press.md` | rarely worth it early; usually skip |

Use `references/paid-options.csv` to filter by `best_for` and `price_tier` (rough USD tiers: `$` <100, `$$` 100–500, `$$$` 500–2,000, `$$$$` >2,000 — unverified, for shortlisting only). Then cut the list to options whose cost is plausibly below the affordable cost per signup. Two or three well-chosen buys beat ten scattered ones.

### 5. Estimate each option

Write the shortlisted options to `options.json` and run:

```bash
python3 scripts/roi_estimate.py <output-folder>/options.json --value-per-customer 120 --signup-to-customer 0.05
```

`options.json` — every rate can be a number or a `[low, high]` range:
```json
[
  {"name": "Niche dev newsletter, 1 primary slot", "cost": 900,
   "reach": 25000, "click_rate": [0.005, 0.015], "signup_rate": [0.05, 0.15]},
  {"name": "BetaList expedite", "cost": "[get quote]",
   "visits": [150, 600], "signup_rate": [0.05, 0.12]}
]
```
Use `reach` + `click_rate` (impressions, subscribers) or `visits` directly (directories). Options with a `[get quote]` cost are still estimated for volume and shown as needing a price. Save the output straight to a file (`python3 scripts/roi_estimate.py ... > <output-folder>/roi-estimates.md`) rather than retyping it through the shell, where `$` amounts get mangled. Show the person the low/high range, not a single number, and say which assumptions drive it. Base rates in the reference files are starting points; prefer the option's own published stats.

### 6. Vet

Run each remaining option through `references/red-flags.md`. Drop anything that fails; note anything borderline.

### 7. Allocate and sequence

- **Test before you scale.** Start with the cheapest credible option or the smallest ad budget; scale what beats the target cost per signup.
- Keep a **reserve (~20–30%)** to double down on whatever works during launch week.
- **Fit the audience's calendar**: avoid dead weeks; run placements when the buyer is in-market (from intake).
- **Time each buy**: newsletter slots often book weeks ahead; directory fast-tracks should land on or right after the free launch day; ads run while the launch has social proof (after Product Hunt goes live, not before).
- Don't stack paid traffic on a day the team can't handle support.

Put the dated buys in the plan alongside (not instead of) the free launch timeline.

### 8. Write the copy

Write the creative for each buy following the format in its reference file (newsletter blurb, ad headline + body, directory listing). Keep facts identical to the brief. Every claim must trace to something the person told you — features, outcomes ("no IT team needed"), roadmap status ("coming" stays "coming"), numbers and offers; anything else goes in a `[placeholder]`. Sponsor copy is read by strangers deciding whether to trust you, so an invented feature costs more here than anywhere.

Claims about the **audience or industry** count too, and they slip in through the calendar hook: "most patients' dental benefits reset in January", "every dev team is cleaning up secrets after the holidays". If the person didn't say it and you can't cite a source, soften it to what is safely true ("for many patients", "if your clinic sees a January rush") or leave it out. A wrong generalisation in a hook is the first thing a reader in that industry notices. Write them into `copy.json` and run:

```bash
python3 scripts/check_copy.py <output-folder>/copy.json
```
It checks format limits from `scripts/limits.json` and flags risky claims ("guaranteed", "#1", unbacked superlatives that ad platforms reject). Fix errors; re-run until clean. Newsletters and directories each publish their own specs — when they differ from `limits.json`, theirs win.

### 9. Tracking

Fill `templates/tracking-sheet.md`: one row per buy with a unique UTM (`?utm_source=<placement>&utm_medium=paid&utm_campaign=launch`), a unique promo code where possible, the date, cost, and the target cost per signup. Paid launches without per-placement tracking can't be evaluated or repeated.

### 10. Deliver

Write to `paid-launch-<product>/`:
```
budget-plan.md       # economics, affordable cost per signup, chosen buys + why, rejected options + why, dated schedule, reserve
roi-estimates.md     # roi_estimate.py output + assumptions
copy/<placement>.md  # ready-to-send creative per buy, with specs and booking notes
copy.json            # what the checker validated
tracking-sheet.md    # UTMs, codes, targets; columns to fill in after launch
```
Finish in chat with:
- the budget split, as a table with one row per buy: cap, expected visits or signups as a **low–high range**, and cost per signup low–high
- the **runner-up**: if you recommend fewer than two buys for launch week, name the best option you didn't pick, with its cap, estimate and why it falls short ("Product Hunt ads test, cap $300, est. $8–40 per signup — above your $3.60 ceiling"). The person asked how to spend a budget, so show them what the next dollar would buy even when the answer is "hold it"; they may weigh reach or timing differently than the numbers do
- the first buy to make (and by when)
- what needs a quote
- the stop rule ("pause any placement costing more than $Y per signup after N days")

Most people read only the chat reply, so it has to carry the ranges, not just point to `roi-estimates.md`. **Copy every number in the reply from the plan files rather than recomputing or rounding it from memory.** Before sending, check that each figure and date in the reply (ranges, best and worst cases, reserve, totals, run dates, dead weeks) matches `budget-plan.md` and `roi-estimates.md`, and that the buys add up to the budget. A summary that disagrees with its own plan ("best case ~$19 per signup" when the plan says $5) makes the person trust neither.

## Updating this skill

Prices and specs change fastest here. When you verify one, update `paid-options.csv` (`last_verified`) and the reference file; when an ad format's limits change, update `scripts/limits.json`.
