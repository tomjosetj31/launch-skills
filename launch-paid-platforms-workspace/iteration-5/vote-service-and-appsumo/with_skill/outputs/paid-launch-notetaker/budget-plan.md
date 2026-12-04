# Paid launch plan — AI meeting notetaker (`[Product]`)

Prepared 2026-12-04. Figures marked *assumption* were not given by you — replace them and re-run `roi_estimate.py`.

## Short answers
1. **The $300 "guaranteed top-5" service: don't buy it.** It's paid vote manipulation (or a promise nobody can keep). Product Hunt forbids it and detects it, and the usual penalty is that your launch gets demoted or removed and the accounts get flagged. That would happen on the day you can't redo. Details below.
2. **AppSumo lifetime deal right after launch: not now.** With ~$2 per active user per month in API costs, an uncapped lifetime deal makes every active buyer lose you money after about 9–21 months, and keeps losing it for as long as they use it. If you want launch cash, sell a direct founding-member annual plan. Revisit a capped LTD once you've measured real per-user cost. Details below.

## Inputs
- **Product / type / stage:** AI meeting notetaker (SaaS, AI inference cost per user). Stage: launching publicly; paying-user count unknown *(assumption: working product, some beta users, little paid history)*.
- **Launch date:** Product Hunt, **Wednesday 2026-12-09**.
- **Budget:** total ~$3,000, treated as hard cap; spend window Dec 2026 – Jan 2027.
- **Goal (primary metric):** paying customers *(assumption)*. Signups only count if enough of them convert.
- **Price & model:** `[your price]`/month, freemium or free trial *(assumption: there's a free tier or trial)*. API cost ~$2 per active user per month (given).
- **Signup → customer rate (assumed):** 4% base, 6% optimistic.
- **Value per customer:** ~$100 base, ~$200 optimistic *(assumption: price minus $2/mo API, kept several months)*.
- **Free channels already planned:** Product Hunt launch Dec 9. Others unknown (see the launch-free-platforms skill for Show HN, Reddit and LinkedIn posts).

## Positioning & readiness
- **Alternatives the audience already uses** (from Product Hunt's AI notetakers category): Fathom (free plan, 4.95★ from 316 reviews), tl;dv, Fireflies.ai, Granola, Grain, Fellow, Bluedot, Tactiq. Several are free and well-reviewed, so a stranger coming from an ad will compare you against "free and good enough".
- **Angle where we win:** `[your differentiator — e.g. a workflow, integration, language or privacy angle the incumbents don't cover]`. If you can't name one in a sentence, paid traffic will mostly bounce to Fathom. Fix that before spending beyond the tests below.
- **Demand proven?** Unknown, so this plan treats it as **no**. Validation: **$250** in thank-you incentives (e.g. `[gift card amount]` each) for 20-minute calls with launch-week signups, covering both people who converted and people who didn't.
- **Destination ready?** Before paying for traffic, check that the landing page shows a demo, states how you differ from Fathom/Otter-type tools, and makes the free-tier limits clear. Put the Product Hunt badge and comments on it after launch day.
- **Free-tier cost risk:** every active free user costs ~$2/month. Cap free usage (`[minutes or meetings per month]`) so paid traffic can't produce a pile of free users who never convert and all cost money.
- **Calendar notes:** Dec 9 is a fine launch day. Dec 21 – Jan 3 is a dead stretch for work tools: fewer meetings, buyers away, and ad and newsletter results are hard to read. All paid spend in December stops by **Dec 18**. Popular newsletters book weeks ahead, so nothing worth having can be booked for launch week. Any newsletter test belongs in mid-January (week of Jan 11, 2027), when people are back in meetings.

## What a signup is worth
Each signup is worth roughly **$4** to you (≈$100 per customer × 4%). Subtract the API cost of free users who stay active (≈40% × 2 months × $2 ≈ $1.60) and it's about **$2.40**.
**Target: pay no more than ~$2 per signup.** Under optimistic economics ($200 × 6% = $12/signup) the ceiling rises to about $6. Most paid channels in this category don't get near $2, so this plan is mostly a test.
**Stop rule:** pause any placement above **$2 per signup** once it has had **300 visits or 3 days**, whichever comes first.

## Chosen buys
| # | Placement | Date | Cost (cap) | Est. visits (low–high) | Est. signups (low–high) | Est. cost/signup | Why |
|---|---|---|---|---|---|---|---|
| 1 | AI directory featured listings: There's An AI For That, Futurepedia, Toolify (split the cap by quote) | Book by Mon Dec 7. Live Dec 9–11 | $300 | 200–1,200 | 10–180 | $1.67–$30.00 | The only option whose best case beats the ~$2 ceiling. AI-tool browsers fit a notetaker, and a paid listing controls when it goes live. |
| — | Validation calls with launch signups | Dec 10–18 | $250 | — | — | — | Finds your winning angle against free incumbents before you spend more. |

**Reserve:** **$700 (23%)**, for Dec 10–18 only. It scales whichever placement beats $2/signup, or funds the runner-up (Product Hunt ads) if its real quote and first-day numbers point under the ceiling.
**Held, not spent in December:** **$1,750**. Decide in January (by Jan 8, 2027) using measured conversion rate and API cost per user. The likely use is one mid-January newsletter test (see "Needs a quote"), and only if a media kit's average clicks put it under the ceiling.

Total: $300 + $250 + $700 + $1,750 = **$3,000**.

### Runner-up (not bought for launch week)
**Product Hunt ads test, cap $300, Dec 9–16.** Estimated 120–600 visits and 6–72 signups, **$4.17–$50.00 per signup**. That's above your ~$2 ceiling even in the best case at base economics. It only works if your real value per signup is nearer $12 (optimistic case). You have no Product Hunt ad account yet. If you want to try it, set one up and get the quote/minimum; the reserve can fund it.

### Schedule
| Date | Action |
|---|---|
| Fri Dec 4 – Mon Dec 7 | Decline vote service. Request directory featured-listing quotes and book them for Dec 9. Cap free tier. Set up UTMs and codes (tracking-sheet.md). |
| Wed Dec 9 | Product Hunt launch (free). Directory listings go live. |
| Thu Dec 10 – Fri Dec 11 | Directory listings still live. Check $/signup at T+1. Start validation calls. |
| Sat Dec 12 | Apply the stop rule (3 days). Decide on the reserve: scale a winner or fund the PH ads test. |
| Fri Dec 18 | Last day of any December paid spend. |
| Dec 21 – Jan 3 | Dead weeks. No paid spend. |
| By Fri Jan 8, 2027 | Review T+30 numbers: conversion, API cost per active user. Decide on the $1,750 held, and whether a capped LTD or founding plan makes sense. |
| Week of Jan 11, 2027 | Optional newsletter test if it clears the ceiling on real media-kit numbers. |

## Considered and rejected
| Option | Why not |
|---|---|
| **"Guaranteed top-5" Product Hunt service ($300)** | A top-5 guarantee can only be delivered by buying votes or coordinated accounts, which Product Hunt's rules ban. Product Hunt detects vote rings and fresh or low-activity accounts and discounts them. Your launch can be demoted or removed and the maker accounts flagged, on your one launch day. Even if it "worked", a bought rank brings no users (0 visits in the model), and a top-5 with thin, generic comments is obvious to the people you want to impress. Ask the seller what exactly they do. If the answer involves votes, it's a no. Free alternative: line up genuine supporters (users, beta testers, your network) to try the product and leave real comments on launch day, without asking for upvotes. The launch-free-platforms skill covers this. |
| **AppSumo lifetime deal right after launch** | See the scenario below. Uncapped lifetime access at ~$2/active user/month turns each active buyer into a loss after ~9–21 months. LTD buyers also bring heavy support load and anchor you as cheap against free incumbents. |
| Reddit ads test (cap $300) | $5.00–$66.67 per signup. Loses money even in the high case at base economics. |
| AI/productivity newsletter in launch week | Popular slots book weeks ahead, so not bookable for Dec 9. Estimated $10.67–$160.00 per signup at a placeholder 50,000 reach. Reconsider only in January with real click data. |
| LinkedIn ads | High cost per click. Makes sense only if your customers are high-value B2B teams, which isn't established yet. |
| PR / press-release wires | Rarely worth it for an early-stage launch (pr-and-press.md). |

### AppSumo LTD scenario (why "not now")
*Assumptions:* deal price **$59** (placeholder; set your own), you keep **30–70%** of each sale (marketplace share depends on the program and on who drives the sale; get the current partner terms), API cost $2 per active user per month. Support time, refunds and payment fees are not included, so reality is worse.

| You keep | Net per unit | Months of usage until that buyer is a loss |
|---|---|---|
| 30% | $17.70 | 8.8 |
| 70% | $41.30 | 20.6 |

Example cohort: 300 units, 60% stay active.
| You keep | Revenue | API cost after 12 mo | after 24 mo | after 36 mo | Net at 36 mo |
|---|---|---|---|---|---|
| 30% | $5,310 | $4,320 | $8,640 | $12,960 | −$7,650 |
| 70% | $12,390 | $4,320 | $8,640 | $12,960 | −$570 |

**Better alternatives:**
- **Founding-member annual plan, sold directly** (Stripe or Lemon Squeezy): a limited number of seats at `[discounted annual price]` with normal usage limits. You get the cash upfront and pay no marketplace share. Promote it to launch-day visitors with code `PHLAUNCH`.
- **If you still want AppSumo later:** after 30–60 days of measured API cost per user, with **hard monthly caps per tier** (`[minutes/meetings per month]`) priced so the cap's API cost stays well under net revenue per unit. Keep it to a short campaign, and keep roadmap promises minimal and written down.

## Needs a quote
| Option | How to get it |
|---|---|
| There's An AI For That, Futurepedia, Toolify featured listings | Each site's "submit" / "advertise" page. Ask for the date it goes live, its placement, and past clicks for similar tools. Split the $300 cap; skip any whose quote alone exceeds it. |
| Product Hunt ads (runner-up) | Create an ad account in Product Hunt's ads portal and check formats and minimums. Ask for past click-through data on the Productivity/AI category. |
| January AI/productivity newsletter | Paved or Passionfroot listings, or the newsletter's media kit. Ask for average clicks per sponsor link, not just subscribers. |
| AppSumo partner terms (if revisited) | AppSumo partner application: revenue share, refund window, payout timing. |

## Assumptions
- Value per paying customer $100 base / $200 optimistic. Signup→paid 4% / 6%. Price unknown.
- About 40% of free signups stay active for about 2 months, at $2/month each.
- Directory visits 200–1,200 total and signup rate 5–15%. PH ads 120–600 visits at 5–12%. Reddit 150–600 visits at 3–10%. Newsletter reach 50,000 (placeholder) at 0.2–1% click and 5–15% signup. All are base-rate guesses from the reference files, not quotes.
- AppSumo: $59 deal price, 30–70% kept, 300 units, 60% active. All placeholders.
- No Product Hunt ad account exists (checked via the connector on 2026-12-04, no accounts returned).
- Product name and differentiator unknown, so copy uses `[placeholders]`.
