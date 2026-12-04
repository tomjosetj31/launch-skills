# ROI estimates — AI meeting notetaker paid launch

Generated with `scripts/roi_estimate.py options.json` (see `options.json`). All visit and conversion rates are **assumptions** (cautious base rates from the skill's reference files), not published stats from any seller. Replace them with each seller's own numbers (average clicks per sponsor, listing traffic) before buying.

## Value assumptions (you gave only API cost; the rest are mine)
- Subscription price: **$15/user/month** — ASSUMED, replace with your real price.
- API cost: **$2 per active user per month** (from you) → gross margin ≈ $13/month per paying user.
- Average paid lifetime ≈ 10 months → **value per customer ≈ $130** (pessimistic case $80).
- Free signup → paid: **3%** base (5% optimistic, 2% pessimistic).
- → **Each signup is worth ≈ $3.90** base ($1.60 pessimistic, $6.50 optimistic). Target: pay **≤ $2 per signup**.

## Base case (value $130, 3% signup → customer)
| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| AI tool directory featured listing (e.g. There's An AI For That / Futurepedia), 1 listing | needs price | 100–500 | 3–50 | needs price | 0.1–1.5 | needs price | $12–$195 | — | needs price |
| Small launch directories skip-the-line (Uneed + Microlaunch), 2 listings | needs price | 50–300 | 2–24 | needs price | 0.0–0.7 | needs price | $6–$94 | — | needs price |
| Productivity/AI newsletter, secondary slot (~30k subs, via Paved/Passionfroot) | needs price | 60–300 | 3–36 | needs price | 0.1–1.1 | needs price | $12–$140 | — | needs price |
| Reddit ads test, $400 budget, Dec 10-18 (visits = assumption until test data) | $400 | 150–600 | 4–48 | $8.33–$88.89 | 0.1–1.4 | $277.78–$2,962.96 | $18–$187 | 3.1 | loses money even in high case |
| Product Hunt ads (sponsored placement), after launch day | needs price | 100–500 | 4–50 | needs price | 0.1–1.5 | needs price | $16–$195 | — | needs price |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## Optimistic (value $130, 5%)
| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| AI tool directory featured listing (e.g. There's An AI For That / Futurepedia), 1 listing | needs price | 100–500 | 3–50 | needs price | 0.2–2.5 | needs price | $20–$325 | — | needs price |
| Small launch directories skip-the-line (Uneed + Microlaunch), 2 listings | needs price | 50–300 | 2–24 | needs price | 0.1–1.2 | needs price | $10–$156 | — | needs price |
| Productivity/AI newsletter, secondary slot (~30k subs, via Paved/Passionfroot) | needs price | 60–300 | 3–36 | needs price | 0.2–1.8 | needs price | $20–$234 | — | needs price |
| Reddit ads test, $400 budget, Dec 10-18 (visits = assumption until test data) | $400 | 150–600 | 4–48 | $8.33–$88.89 | 0.2–2.4 | $166.67–$1,777.78 | $29–$312 | 3.1 | loses money even in high case |
| Product Hunt ads (sponsored placement), after launch day | needs price | 100–500 | 4–50 | needs price | 0.2–2.5 | needs price | $26–$325 | — | needs price |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## Pessimistic (value $80, 2%)
| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| AI tool directory featured listing (e.g. There's An AI For That / Futurepedia), 1 listing | needs price | 100–500 | 3–50 | needs price | 0.1–1.0 | needs price | $5–$80 | — | needs price |
| Small launch directories skip-the-line (Uneed + Microlaunch), 2 listings | needs price | 50–300 | 2–24 | needs price | 0.0–0.5 | needs price | $2–$38 | — | needs price |
| Productivity/AI newsletter, secondary slot (~30k subs, via Paved/Passionfroot) | needs price | 60–300 | 3–36 | needs price | 0.1–0.7 | needs price | $5–$58 | — | needs price |
| Reddit ads test, $400 budget, Dec 10-18 (visits = assumption until test data) | $400 | 150–600 | 4–48 | $8.33–$88.89 | 0.1–1.0 | $416.67–$4,444.44 | $7–$77 | 5.0 | loses money even in high case |
| Product Hunt ads (sponsored placement), after launch day | needs price | 100–500 | 4–50 | needs price | 0.1–1.0 | needs price | $6–$80 | — | needs price |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## Maximum price worth paying (break-even, base case)
For the "needs price" rows, the most you could pay and break even = revenue column (signups × $3.90):
| Option | Break-even price, low–high volume | Buy only if quote is under |
|---|---|---|
| AI directory featured listing | $12–$195 | ~$100 (aim for half the high case) |
| Small launch directories (2) | $6–$94 total | ~$50 each |
| Newsletter secondary slot (~30k subs) | $12–$140 | ~$100, or the newsletter shows avg clicks ≥ 300 |
| Product Hunt ads | $16–$195 | ~$100 for a test unit |

## What drives the answer
1. **Value per signup is low (~$4)** because a $15/month notetaker with ~3% free→paid conversion earns little per signup, and free users who stay active also cost you ~$2/month each in API. Paid cold traffic rarely gets under $2–4 per signup in a category where Fathom, tl;dv, Fireflies, Granola etc. are free or freemium.
2. **Reddit at $400 loses money even in the high case** ($8–$89 per signup vs. ~$3.90 value). Only run it if your real price/conversion are much higher than assumed.
3. If your real price is higher (e.g. team plans at $30+/seat) or conversion is 8%+, re-run with `--value-per-customer` / `--signup-to-customer` — the newsletter and PH ads become viable first.

## The $300 "guaranteed top-5" service
Not estimated as a channel: it buys votes, not users. It produces no signups by itself and risks the launch being demoted/removed and accounts flagged (see budget-plan.md).

## AppSumo lifetime deal — per-unit sensitivity
Revenue share and deal price are NOT known — AppSumo's current partner terms are **[get quote]**. The table shows net per unit sold at illustrative deal prices and marketplace shares, minus your **$2/active user/month** API cost (from you). It ignores support time, refunds and payment fees, so reality is worse.

| Deal price | Marketplace keeps | You net per unit | Months of API cost that covers (fully active user) | 50% active for 12 mo | 50% active for 24 mo | 50% active for 36 mo | 100% active for 36 mo |
|---|---|---|---|---|---|---|---|
| $49 | 30% | $34.30 | 17 | +$22.30 | +$10.30 | −$1.70 | −$37.70 |
| $49 | 50% | $24.50 | 12 | +$12.50 | +$0.50 | −$11.50 | −$47.50 |
| $49 | 70% | $14.70 | 7 | +$2.70 | −$9.30 | −$21.30 | −$57.30 |
| $69 | 30% | $48.30 | 24 | +$36.30 | +$24.30 | +$12.30 | −$23.70 |
| $69 | 50% | $34.50 | 17 | +$22.50 | +$10.50 | −$1.50 | −$37.50 |
| $69 | 70% | $20.70 | 10 | +$8.70 | −$3.30 | −$15.30 | −$51.30 |

Example: 1,000 units at $49 with a 50% share and buyers who stay fully active for 3 years = **$24,500 in, ~$72,000 out in API cost → about −$47,500**. Every LTD buyer who keeps using it past ~1–2 years is a permanent loss, and LTD buyers skew to power users (more meetings → above-average API cost). Meanwhile the same user on your subscription would have been worth ~$13/month.
