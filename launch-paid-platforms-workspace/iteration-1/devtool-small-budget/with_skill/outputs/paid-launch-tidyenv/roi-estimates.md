# ROI estimates: tidyenv paid launch

Generated with `scripts/roi_estimate.py options.json --value-per-customer 180 --signup-to-customer 0.03` on 2026-12-03.

"Signups" = dashboard waitlist emails. "Customers" = future paying teams at $15/mo ($180 first-year value). These are all assumptions; see budget-plan.md.

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| Go-focused newsletter, primary slot (PER 10k subscribers - scale by media kit) | needs price | 20–100 | 0.4–6.0 | needs price | 0.0–0.2 | needs price | $2–$32 | — | needs price |
| Go-focused newsletter, classified/secondary slot (PER 10k subscribers) | needs price | 10–40 | 0.2–2.4 | needs price | 0.0–0.1 | needs price | $1–$13 | — | needs price |
| DevHunt promoted slot, launch week | needs price | 50–300 | 1–18 | needs price | 0.0–0.5 | needs price | $5–$97 | — | needs price |
| EthicalAds test (PER 100k impressions - CPM needs quote) | needs price | 100–500 | 1–20 | needs price | 0.0–0.6 | needs price | $5–$108 | — | needs price |
| Reddit promoted post r/golang etc. (PER 100k impressions) | needs price | 200–1,000 | 2–30 | needs price | 0.1–0.9 | needs price | $11–$162 | — | needs price |
| Generic launch directories featured (Uneed/Microlaunch/Fazier, each) | needs price | 30–200 | 0.1–4.0 | needs price | 0.0–0.1 | needs price | $1–$22 | — | needs price |
| BREAK-EVEN CHECK: $500 newsletter slot, 20k subs, mid-case | $500 | 40–200 | 1–12 | $41.67–$625.00 | 0.0–0.4 | $1,388.89–$20,833.33 | $4–$65 | 2.8 | loses money even in high case |
| BREAK-EVEN CHECK: $300 EthicalAds at ~100k impressions | $300 | 100–500 | 1–20 | $15.00–$300.00 | 0.0–0.6 | $500.00–$10,000.00 | $5–$108 | 1.7 | loses money even in high case |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## How to read this
- Rows marked **PER 10k subscribers** or **PER 100k impressions** are scaled to a unit, because no list size or CPM was supplied. Multiply visits and signups by (real subscribers ÷ 10,000) and divide your quoted price by the result.
- The two **BREAK-EVEN CHECK** rows use **spend caps from this plan ($500, $300), not quoted prices**. They show the core finding: even at the high end, a waitlist signup from paid traffic costs $15+ against a value of ~$5.40. So **none of this pays back on dashboard revenue before the dashboard exists.** Judge launch-week spend by cost per visit (ceiling $1.50) as awareness.
- What drives the answer: the visitor→waitlist rate (2–6%) and waitlist→paid rate (3%). If real waitlist conversion is much higher (say 10% of visitors, 10% pay), a signup is worth ~$18 and the best newsletter cases start to break even. Re-run with real numbers after launch week.

## Cost per visit at the proposed caps (rough)
| Placement | Cap | Visits (low–high) | $/visit |
|---|---|---|---|
| Go newsletter, primary, assuming 20k subscribers | $500 | 40–200 | $2.50–$12.50 |
| Go newsletter, primary, assuming 50k subscribers | $500 | 100–500 | $1.00–$5.00 |
| DevHunt promoted | $100 | 50–300 | $0.33–$2.00 |
| EthicalAds, if $200 buys ~70k impressions | $200 | 70–350 | $0.57–$2.86 |

Subscriber counts and impressions above are hypothetical scenarios to show sensitivity. Replace them with quoted figures.
