# ROI estimates — tidyenv paid launch

Generated with `scripts/roi_estimate.py` on 2026-12-04. Every rate below is an **assumption** (no media kits or quotes yet) — replace with each seller's own numbers and re-run.

## Table 1 — waitlist signups and dashboard payback

Command: `roi_estimate.py options.json --value-per-customer 180 --signup-to-customer 0.05`

"Signup" here = someone joins the **$15/mo team dashboard waitlist** (price shown) from that placement's UTM link. "Customer" = a team that later pays $15/mo; value = first-year revenue $15 × 12 = $180.

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| Golang Weekly primary sponsor slot (cap $600, [get quote]) | $600 | 200–800 | 2–32 | $18.75–$300.00 | 0.1–1.6 | $375.00–$6,000.00 | $18–$288 | 3.3 | loses money even in high case |
| DevHunt promoted slot, launch week (cap $100, [get quote]) | $100 | 50–300 | 0–12 | $8.33–$200.00 | 0.0–0.6 | $166.67–$4,000.00 | $4–$108 | 0.6 | pays back only in high case |
| EthicalAds test, Go/DevOps/security topics (cap $300, minimum [get quote]) | $300 | 60–300 | 0.3–6.0 | $50.00–$1,000.00 | 0.0–0.3 | $1,000.00–$20,000.00 | $3–$54 | 1.7 | loses money even in high case |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

Note: DevHunt's low case is 0.5 signups (shown as 0 by the script's rounding).

## Table 2 — cost per visit (the real metric for a free OSS tool)

Command: `roi_estimate.py options-per-visit.json` (same options with `signup_rate` = 1, so the "Signups" column = visits and "$/signup" = **cost per visit**).

| Option | Cost | Visits | Signups | $/signup |
|---|---|---|---|---|
| Golang Weekly primary sponsor slot (cap $600, [get quote]) | $600 | 200–800 | 200–800 | $0.75–$3.00 |
| DevHunt promoted slot, launch week (cap $100, [get quote]) | $100 | 50–300 | 50–300 | $0.33–$2.00 |
| EthicalAds test, Go/DevOps/security topics (cap $300, minimum [get quote]) | $300 | 60–300 | 60–300 | $1.00–$5.00 |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).
Pass --value-per-customer and --signup-to-customer to see customers, revenue and break-even.

## Assumptions that drive the answer
| Input | Value used | Source | Moves the answer how |
|---|---|---|---|
| Golang Weekly visits from one primary slot | 200–800 | Assumption (no media kit yet). Replace with Cooperpress' average clicks per primary sponsor. | Directly scales visits and $/visit |
| DevHunt promoted slot visits | 50–300 | Assumption, reference base rate for featured directory listings (50–500), trimmed | Same |
| EthicalAds visits for $300 | 60–300 | Assumption (CPM/CPC and minimum spend unknown → `[get quote]`) | Same |
| Visit → waitlist signup | 1–4% (newsletter, DevHunt); 0.5–2% (cold display ads) | Assumption; most visitors want the free CLI, not a paid dashboard | Main reason $/signup is high |
| Waitlist signup → paying team | 5% | Assumption; no paying users exist yet, so this is a guess | At 2% every option loses more; at 15% Golang Weekly's high case (~4.8 customers, $864) would pay back |
| Value per customer | $180 (12 months × $15) | From the person's price; 12-month retention assumed | Doubling LTV halves break-even customers |
| Costs | Caps we set ($600 / $100 / $300), not quoted prices | Person's $2,000 budget | If the quote is above the cap, don't book |

## What this says
- **No paid placement pays back on dashboard revenue** under these assumptions — Golang Weekly and EthicalAds lose money even in the high case; DevHunt only breaks even in its high case. That's expected: the paid product doesn't exist yet and nobody has paid.
- Judged as **reach for a free tool**, the newsletter is reasonable: **$0.75–$3.00 per visit** from Go developers. DevHunt **$0.33–$2.00 per visit**. EthicalAds **$1.00–$5.00 per visit** is the weakest and is a test only.
