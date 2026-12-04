# ROI estimates — AI meeting notetaker launch

Generated with `scripts/roi_estimate.py options.json --value-per-customer 100 --signup-to-customer 0.04` (inputs in `options.json`).

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| There's An AI For That - featured/paid listing (launch week) | needs price | 200–1,500 | 10–180 | needs price | 0.4–7.2 | needs price | $40–$720 | — | needs price |
| Futurepedia or Toolify - fast-track/featured (pick one) | needs price | 100–800 | 4–80 | needs price | 0.2–3.2 | needs price | $16–$320 | — | needs price |
| Uneed + Microlaunch skip-the-line (two cheap dirs) | needs price | 50–400 | 2–32 | needs price | 0.1–1.3 | needs price | $6–$128 | — | needs price |
| Reddit ads test, $500 cap (assumes $0.50-2.00 CPC) | $500 | 250–1,000 | 5–60 | $8.33–$100.00 | 0.2–2.4 | $208.33–$2,500.00 | $20–$240 | 5.0 | loses money even in high case |
| Niche productivity/AI newsletter, 1 slot (example 50k subs - replace with media kit) | needs price | 100–500 | 5–75 | needs price | 0.2–3.0 | needs price | $20–$300 | — | needs price |
| Same Reddit test if signup-to-paid is 6% and value $150 (upside case) | $500 | 250–1,000 | 5–60 | $8.33–$100.00 | 0.3–3.6 | $138.89–$1,666.67 | $45–$540 | 3.3 | pays back only in high case |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## Assumptions that drive these numbers (none of them came from you — replace with real figures)
| Assumption | Value used | Why it matters |
|---|---|---|
| Paid plan price | $15/month | You didn't say. Value per customer scales directly with it. |
| Gross margin after API | $13/month ($15 − $2 API) | Uses your $2/active user/month figure. |
| Paid lifetime | ~8 months → **~$100 value per customer** | Typical early-SaaS churn; unproven for you. |
| Signup → paid | 4% (range 3–6%) | No data yet; your PH launch day gives the first real number. |
| Free-user API cost | ~$2 per signup (half of free signups active ~2 months × $2) | Free users are not free for you — this is the hidden cost. |
| Visits per directory listing | 50–1,500 depending on directory | Cautious skill base rates; no site-specific stats used. |
| Reddit CPC | $0.50–2.00 | Not a quoted price — a small test replaces this. |
| Newsletter size | 50,000 subscribers (example only) | Replace with the media kit's real clicks-per-sponsor figure. |

## Reading the table
- Revenue column = gross customer value only. It does **not** subtract free-user API cost; net value per signup ≈ $100 × 4% − $2 ≈ **$2**.
- At $2 per signup, a $500 Reddit test loses money even in the high case. It only pays back in the upside case (6% signup→paid, $150 value) and only at the top of the range.
- Directories and newsletters need quotes. **Maximum price worth paying ≈ expected signups × $2.** That gives: There's An AI For That ≤ ~$150, Futurepedia/Toolify ≤ ~$75, Uneed + Microlaunch ≤ ~$50 combined, a newsletter slot ≤ ~$100–150 at base economics. Most real newsletter slots for AI audiences cost more than that, so newsletters wait until you have real conversion data.

## Sensitivity: what changes the answer
| Scenario | Value per customer | Signup→paid | Free-user cost/signup | Net value per signup | Affordable $/signup (~60%) |
|---|---|---|---|---|---|
| Base (assumed) | $100 | 4% | $2.00 | $2.00 | ~$1.20 |
| Free tier capped hard (e.g. few meetings/month, or trial only) | $100 | 4% | $0.50 | $3.50 | ~$2.10 |
| $20/month price, 10-month lifetime | $180 | 4% | $2.00 | $5.20 | ~$3.10 |
| $20/month + capped free tier + 6% conversion | $180 | 6% | $0.50 | $10.30 | ~$6.20 |

The biggest levers are price and free-tier caps, not which placement you buy.

## AppSumo-style lifetime deal — months of API cost covered by one code
Net per code = deal price × your share of revenue. The deal prices and shares below are **illustrative scenarios, not AppSumo's terms** — get the current revenue share, refund window and payout schedule from AppSumo's partner team.

| Deal price | Your net share | Net per code | Months covered at $2/mo | Months covered at $4/mo (heavy LTD user) |
|---|---|---|---|---|
| $49 | 30% | $14.70 | 7.3 | 3.7 |
| $49 | 50% | $24.50 | 12.2 | 6.1 |
| $79 | 30% | $23.70 | 11.8 | 5.9 |
| $79 | 50% | $39.50 | 19.8 | 9.9 |
| $129 | 30% | $38.70 | 19.3 | 9.7 |
| $129 | 50% | $64.50 | 32.2 | 16.1 |

After the covered months, every still-active lifetime user costs you API money every month, forever, and never pays again.

Example cohort: 500 codes at $79, 30% net → **$11,850 once**. Assuming 70%/40%/25% of them active in years 1/2/3, API cost over 3 years ≈ **$16,200 at $2/month** or **$32,400 at $4/month** — before support time. Lifetime buyers also tend to stack codes and use the product heavily, which pushes them toward the $4 column.
