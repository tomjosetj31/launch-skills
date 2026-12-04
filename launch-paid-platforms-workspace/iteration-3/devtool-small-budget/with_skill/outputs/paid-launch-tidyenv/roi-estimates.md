# ROI estimates — tidyenv paid launch

Generated with `scripts/roi_estimate.py options.json --value-per-customer 180` (per-option `signup_to_customer` = 2–8%). Raw output below, unedited.

**What "signup" and "customer" mean here.** tidyenv itself is free, so a "signup" is a **team-dashboard waitlist signup on the tidyenv landing page** (with the $15/mo price shown). A "customer" is a waitlist signup that later pays for the dashboard. The dashboard does not exist yet, so every customer/revenue number is a guess about the future.

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| Golang Weekly sponsor slot (price unknown) | needs price | 200–800 | 2–32 | needs price | 0.0–2.6 | needs price | $7–$461 | — | needs price |
| Golang Weekly sponsor slot IF quoted at our $600 cap | $600 | 200–800 | 2–32 | $18.75–$300.00 | 0.0–2.6 | $234.38–$15,000.00 | $7–$461 | 3.3 | loses money even in high case |
| Reddit ads test, r/golang + r/devops ($150 budget we set) | $150 | 75–300 | 0.4–9.0 | $16.67–$400.00 | 0.0–0.7 | $208.33–$20,000.00 | $1–$130 | 0.8 | loses money even in high case |
| DevHunt promoted slot (price unknown) | needs price | 50–300 | 0–12 | needs price | 0.0–1.0 | needs price | $2–$173 | — | needs price |
| Uneed skip-the-line (price unknown) | needs price | 30–200 | 0.3–6.0 | needs price | 0.0–0.5 | needs price | $1–$86 | — | needs price |
| DevHunt + Uneed IF together within our $100 cap | $100 | 80–500 | 1–20 | $5.00–$125.00 | 0.0–1.6 | $62.50–$6,250.00 | $3–$288 | 0.6 | pays back only in high case |
| EthicalAds dev-docs campaign, Jan (price/minimum unknown) | needs price | 100–500 | 0–10 | needs price | 0.0–0.8 | needs price | $2–$144 | — | needs price |
| REJECTED: TLDR-sized newsletter slot (price unknown) | needs price | 500–3,000 | 2–60 | needs price | 0.1–4.8 | needs price | $9–$864 | — | needs price |
| REJECTED: whole $2,000 into one big slot (illustration) | $2,000 | 500–3,000 | 2–60 | $33.33–$800.00 | 0.1–4.8 | $416.67–$40,000.00 | $9–$864 | 11.1 | loses money even in high case |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).
Pass --value-per-customer and --signup-to-customer to see customers, revenue and break-even.

## Cost per landing-page visit (the reach view, which matters more for a free OSS tool)

| Option | Cost | Visits (low–high) | $/visit |
|---|---|---|---|
| Golang Weekly slot at our $600 cap | $600 | 200–800 | $0.75–$3.00 |
| Reddit ads test | $150 | 75–300 | $0.50–$2.00 |
| DevHunt + Uneed within $100 cap | $100 | 80–500 | $0.20–$1.25 |
| One big $2,000 slot (rejected) | $2,000 | 500–3,000 | $0.67–$4.00 |

## How to read this

- **On dashboard revenue, nothing pays back.** Even the high cases return less than the spend. That's expected: you're paying to get your first users and to test demand, not to make money. Count the spend as a cost of learning, not as an investment you expect to recover.
- **The biggest unknown is the visit→waitlist rate (1–4% assumed).** Most developers will install the CLI and never think about a team dashboard. If the real rate is under 1%, every paid source costs more than $20 per waitlist signup. Measure it on the free launch traffic before scaling anything.
- **Second-biggest is visits per placement.** Ask Golang Weekly (Cooperpress) for their average clicks per sponsor link and re-run with that number, which beats the 200–800 assumption.
- A bigger single buy doesn't fix the maths. The $2,000 row costs more per waitlist signup than the small buys at every point in the range.

## Assumptions (none of these came from you, and none are verified)

| Assumption | Value | Why |
|---|---|---|
| Dashboard price | $15/mo **per team** (flat) | Your wording, "$15/mo team dashboard". If it's per seat, value goes up |
| Value per paying team | $180 (first-year) | 12 × $15. No churn data exists |
| Waitlist → paying team | 2–8% | Waitlist with a price shown, unproven product, conservative |
| Landing visit → waitlist signup | 1–4% (directories, newsletter), 0.5–3% (ads, docs ads) | Cold developer traffic, most of whom only want the free CLI |
| Golang Weekly visits | 200–800 | Placeholder until the media kit gives average clicks per sponsor link |
| Reddit visits for $150 | 75–300 | Assumes $0.50–$2.00 per click. Check in Reddit Ads Manager |
| DevHunt / Uneed visits | 50–300 / 30–200 | Reference base rate for small featured listings |
| Prices for Golang Weekly, DevHunt, Uneed, EthicalAds | unknown, `[get quote]` | Never invented. The "$600 cap" and "$100 cap" rows are **our maximums**, not their prices |
