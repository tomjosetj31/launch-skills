# Paid launch plan — AI meeting notetaker ([Product])

Prepared 2026-12-03. Nothing has been bought, booked or submitted.

## Inputs
- **Product / type / stage:** AI meeting notetaker, SaaS, launching publicly
- **Launch date:** Product Hunt, Wednesday 2026-12-09 (6 days from today)
- **Budget:** about $3,000 total, treated as the hard cap; can be spent over Dec 9 – Jan
- **Goal (primary metric):** paying customers (signups as the leading indicator)
- **Price & model:** *assumed* $15/user/month subscription with a free plan — **not given, replace with yours**
- **Cost to serve:** ~$2 API cost per active user per month (given)
- **Signup → paying customer (assumed):** 4% (range 2–6%)
- **Value per customer (assumed):** ~$100 first-year gross profit ($15 − $2 = $13/month × ~8 months average paid life)
- **Free channels already planned:** the Product Hunt launch itself

## What a signup is worth
Each signup is worth roughly **$4** to you ($100 × 4%; range $2–$6 depending on conversion).
Target: pay no more than **$2 per signup** (leaves margin).
**Stop rule:** pause any placement costing more than **$4 per signup** after 200 clicks or 3 days, whichever comes first. Scale only placements under $2.

If your real price or conversion is higher (team plans, annual billing), redo this: at $200 value and 6% conversion a signup is worth $12, and small Reddit / Product Hunt ad tests start to pay back in the high case (see roi-estimates.md).

## The vote service: no
The "$300 guaranteed top-5" offer is a vote-buying service. It breaks Product Hunt's rules, and Product Hunt detects coordinated or bought votes; the usual outcome is the launch being pushed down or removed from the leaderboard and the accounts flagged. Even at best, a ranking is not a customer: the service sends no buyers of its own. Nobody can honestly guarantee a top-5 finish, so it's either manipulation or a promise they can't keep. Spend $0 on it. The legitimate ways to influence launch day are free (warm up your own users and network, a strong first comment, maker replies all day) or paid through Product Hunt's own ads.

## Chosen buys
| # | Placement | Date | Cost | Est. signups (low–high) | Est. cost/signup | Why |
|---|---|---|---|---|---|---|
| 1 | There's An AI For That — paid/featured listing | Book Dec 3–4, live Dec 9–11 | [get quote], buy only if ≤ ~$100 | 3–60 | depends on quote; at $100: $1.67–$33 | Largest AI directory; buyers of AI tools browse it. Cheapest credible option |
| 2 | Futurepedia **or** Toolify — fast-track/featured (pick the cheaper) | Book Dec 3–4, live Dec 9–11 | [get quote], buy only if ≤ ~$100 | 2–40 | at $100: $2.50–$50 | Second AI directory; timing control for launch week |
| 3 | Uneed skip-the-line | Dec 9 | [get quote], expect `$` tier | 2–24 | at $30: $1.25–$15 | Cheap launch-day leaderboard; extra backlink |
| 4 | Reddit promoted post test (r/productivity, r/remotework, r/sales, r/consulting — check sizes) | Dec 10–16 | $300 cap (~$40/day) | 2–58 | $5.21–$167 | Subreddit targeting fits; runs after PH social proof exists. Test only |
| 5 | Product Hunt ads — small test | Dec 9–13 | $300 cap, [get quote/minimum] | 1–35 | $8.68–$313 | Reaches early adopters during your launch; only if their minimum fits $300 |

**Committed: up to ~$850** (≤$100 + ≤$100 + ~$50 + $300 + $300). Under the assumptions none of the ad tests pay back on the base case — they're $300 experiments to get real numbers, with the stop rule above.

**Reserve: ~$2,150 (about 70%)** — higher than the usual 20–30% because the base-case maths says cold paid traffic is marginal for you. Use it only to scale a placement that actually comes in under $2/signup. If none do, keep it; that's a good outcome, not a failure.

## Considered and rejected
| Option | Why not |
|---|---|
| "Guaranteed top-5" Product Hunt vote service ($300) | Vote manipulation — against PH rules, detectable, risks removal. Refused (see above) |
| AppSumo lifetime deal "right after" launch | Uncapped LTD users cost $2+/month forever; at assumed terms each code goes underwater in 7–25 months. Revisit with hard caps, not before Feb (see AppSumo section) |
| LinkedIn ads | Estimated $31–$521 per signup; far above the $4 a signup is worth |
| Big AI newsletters (TLDR AI, Ben's Bites, The Rundown) | `$$$–$$$$` tier would eat most of the budget in one shot, and they book weeks ahead — not possible for Dec 9 |
| Niche productivity newsletter, launch week | Too late to book a good slot; estimated $17–$167/signup at default rates. Revisit in January with one that shares clicks-per-sponsor data |
| "Submit to 100+ directories" bundles | Most target sites have no audience (red-flags.md) |
| PR wire / press release | Rarely worth it at this stage |

## Needs a quote
| Option | How to get it |
|---|---|
| There's An AI For That | Their "submit"/"advertise" page; ask for featured-listing price, launch-week date, and past click numbers for similar AI tools |
| Futurepedia / Toolify | Submit/pricing pages; ask for fast-track price and date guarantee |
| Uneed | Submit page — skip-the-line price for Dec 9 |
| Product Hunt ads | Product Hunt's advertise page (or I can build a draft via the PH ads connector once you OK it) — ask for minimum spend and formats for Dec 9–13 |
| AppSumo | Partner/sell-on-AppSumo application — current revenue share, refund window, payout schedule, any listing fees |

## AppSumo lifetime deal — the numbers
A lifetime deal turns a recurring $2/user/month cost into a one-off payment. Modelled in `appsumo_model.py` (output: `appsumo_model_output.md`). Assumptions: $59 or $99 per code, you keep 30% or 50% after AppSumo's cut **[get current terms]**, 15% refunds, $5 support per code, 50–60% of buyers stay active.

| Scenario ($59 code, you keep 30%) | Net per code | Code becomes loss-making after | 36-month result per 1,000 codes |
|---|---|---|---|
| Uncapped, average $2/mo usage | $10.79 | ~13 months | −$19.8k |
| Uncapped, LTD power users at $3/mo | $10.79 | ~7 months | −$44.3k |
| Hard cap ≈ $1/mo API per code | $10.79 | ~25 months | −$4.5k |

Only the combination of a **higher price, a better split and hard usage caps** comes out ahead over 3 years ($99 code, 50% kept, capped: +$22.5k per 1,000 codes). LTD buyers also tend to be heavier users than average, so the $2 figure is likely optimistic for that cohort.

Recommendation:
1. **Don't run it right after Product Hunt.** It would anchor your price at "$59 forever" just when launch traffic is deciding whether to pay $15/month, and you won't yet know your real cost per heavy user.
2. **Earliest: February–March 2027**, after 6–8 weeks of real usage and conversion data.
3. **Only with hard caps** per tier (meeting hours/month), no rollover, and paid top-ups for extra hours; size the cap so the maximum API cost per code over 3 years is covered by net revenue per code.
4. Get AppSumo's current share and refund terms in writing, then re-run `appsumo_model.py` with them.
5. Plan support capacity for 2–4 weeks of heavy ticket volume.

## Schedule
| Date | Action |
|---|---|
| Thu Dec 3 – Fri Dec 4 | Request quotes (TAAFT, Futurepedia/Toolify, Uneed, PH ads). Set up UTMs and promo codes (tracking-sheet.md) |
| Mon Dec 7 | Decide buys from quotes using the ≤$100 directory ceiling; book directory dates for Dec 9–11 |
| Wed Dec 9 | PH launch (free). Directory listings go live. PH ads test starts if booked |
| Thu Dec 10 | Reddit test starts, linking to the live launch for social proof |
| Sat Dec 12 – Sun Dec 13 | First check: kill anything over $4/signup with ≥200 clicks |
| Wed Dec 16 | Reddit test ends; decide whether to scale anything from the reserve |
| Jan 8, 2027 | T+30 review: signup→paid rate, real value per customer; decide on a January niche-newsletter test and whether to start AppSumo talks |

## Assumptions (not given by you — replace with real numbers)
- Price $15/user/month; free→paid 4% (2–6%); ~8 months average paid life
- Directory visits and signup rates from the skill's cautious base rates (50–600 visits; 3–10% signup)
- Ad CTRs 0.2–0.8%; impressions per $300 (12k–36k PH, 30k–90k Reddit) are rough placeholders until a test gives real numbers
- AppSumo price points, revenue share, refund rate, active rate and support cost are all assumptions
