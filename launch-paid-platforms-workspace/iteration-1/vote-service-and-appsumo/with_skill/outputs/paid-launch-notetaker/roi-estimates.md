# ROI estimates — AI meeting notetaker

Generated with `roi_estimate.py` from `options.json`. All volumes are assumptions (see budget-plan.md); costs marked 'needs price' need a quote.

## Base case: value per customer $100, 4% signup→customer (a signup is worth ~$4)

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| There's An AI For That - paid/featured listing | needs price | 100–600 | 3–60 | needs price | 0.1–2.4 | needs price | $12–$240 | — | needs price |
| Futurepedia or Toolify - fast-track/featured | needs price | 50–400 | 2–40 | needs price | 0.1–1.6 | needs price | $6–$160 | — | needs price |
| Uneed skip-the-line (launch-week) | needs price | 50–300 | 2–24 | needs price | 0.1–1.0 | needs price | $6–$96 | — | needs price |
| Product Hunt ads - small test, capped at $300 | $300 | 24–288 | 1–35 | $8.68–$312.50 | 0.0–1.4 | $217.01–$7,812.50 | $4–$138 | 3.0 | loses money even in high case |
| Reddit promoted post test, $300 (r/productivity, r/remotework, r/sales etc.) | $300 | 60–720 | 2–58 | $5.21–$166.67 | 0.1–2.3 | $130.21–$4,166.67 | $7–$230 | 3.0 | loses money even in high case |
| Niche productivity/remote-work newsletter, secondary slot | $500 | 60–240 | 3–29 | $17.36–$166.67 | 0.1–1.2 | $434.03–$4,166.67 | $12–$115 | 5.0 | loses money even in high case |
| LinkedIn sponsored content test, $500 | $500 | 24–160 | 1–16 | $31.25–$520.83 | 0.0–0.6 | $781.25–$13,020.83 | $4–$64 | 5.0 | loses money even in high case |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## Upside case: value per customer $200, 6% signup→customer (a signup is worth ~$12)

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| There's An AI For That - paid/featured listing | needs price | 100–600 | 3–60 | needs price | 0.2–3.6 | needs price | $36–$720 | — | needs price |
| Futurepedia or Toolify - fast-track/featured | needs price | 50–400 | 2–40 | needs price | 0.1–2.4 | needs price | $18–$480 | — | needs price |
| Uneed skip-the-line (launch-week) | needs price | 50–300 | 2–24 | needs price | 0.1–1.4 | needs price | $18–$288 | — | needs price |
| Product Hunt ads - small test, capped at $300 | $300 | 24–288 | 1–35 | $8.68–$312.50 | 0.1–2.1 | $144.68–$5,208.33 | $12–$415 | 1.5 | pays back only in high case |
| Reddit promoted post test, $300 (r/productivity, r/remotework, r/sales etc.) | $300 | 60–720 | 2–58 | $5.21–$166.67 | 0.1–3.5 | $86.81–$2,777.78 | $22–$691 | 1.5 | pays back only in high case |
| Niche productivity/remote-work newsletter, secondary slot | $500 | 60–240 | 3–29 | $17.36–$166.67 | 0.2–1.7 | $289.35–$2,777.78 | $36–$346 | 2.5 | loses money even in high case |
| LinkedIn sponsored content test, $500 | $500 | 24–160 | 1–16 | $31.25–$520.83 | 0.1–1.0 | $520.83–$8,680.56 | $12–$192 | 2.5 | loses money even in high case |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## Reading this
- **Directories:** volume of 3–60 signups each means the price decides it. Break-even ceiling at $4/signup: ~$12 (low case) to ~$240 (high case) for There's An AI For That. Paying ≤ $100 gives a reasonable chance; above ~$150, skip.
- **Ad tests:** in the base case nothing pays back even at the high end ($5–$9 per signup at best vs. $4 value). In the upside case, Reddit and PH ads pay back only in the high case. That's why they're small, capped tests with a stop rule, not the core of the plan.
- **LinkedIn / newsletters:** too expensive per signup for this price point.
- **Vote service:** not modelled as a channel — it delivers no buyers and breaks Product Hunt rules.
- **Biggest drivers:** your real price and signup→paid rate. Double either and the value of a signup doubles.

## AppSumo scenarios (appsumo_model.py)

| Deal price | You keep | Net per code | Scenario | Monthly cost per code sold | Months until each code is loss-making | 36-month profit per 1,000 codes sold |
|---|---|---|---|---|---|---|
| $59 | 30% | $10.79 | Uncapped, average usage ($2/mo, 50% active) | $0.85 | 13 | $-19,805 |
| $59 | 30% | $10.79 | Uncapped, LTD power users ($3/mo, 60% active) | $1.53 | 7 | $-44,285 |
| $59 | 30% | $10.79 | Hard cap ~$1/mo of API per code, 50% active | $0.42 | 25 | $-4,505 |
| $59 | 50% | $20.82 | Uncapped, average usage ($2/mo, 50% active) | $0.85 | 24 | $-9,775 |
| $59 | 50% | $20.82 | Uncapped, LTD power users ($3/mo, 60% active) | $1.53 | 14 | $-34,255 |
| $59 | 50% | $20.82 | Hard cap ~$1/mo of API per code, 50% active | $0.42 | 49 | $5,525 |
| $99 | 30% | $20.99 | Uncapped, average usage ($2/mo, 50% active) | $0.85 | 25 | $-9,605 |
| $99 | 30% | $20.99 | Uncapped, LTD power users ($3/mo, 60% active) | $1.53 | 14 | $-34,085 |
| $99 | 30% | $20.99 | Hard cap ~$1/mo of API per code, 50% active | $0.42 | 49 | $5,695 |
| $99 | 50% | $37.82 | Uncapped, average usage ($2/mo, 50% active) | $0.85 | 44 | $7,225 |
| $99 | 50% | $37.82 | Uncapped, LTD power users ($3/mo, 60% active) | $1.53 | 25 | $-17,255 |
| $99 | 50% | $37.82 | Hard cap ~$1/mo of API per code, 50% active | $0.42 | 89 | $22,525 |
