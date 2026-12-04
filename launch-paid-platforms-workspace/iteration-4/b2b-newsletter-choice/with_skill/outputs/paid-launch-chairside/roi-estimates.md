# ROI estimates — Chairside paid launch (January 2027)

Generated with `scripts/roi_estimate.py options.json --value-per-customer 1422 --signup-to-customer 0.25` on 2026-12-04.
"Signup" = free-trial start. "Customer" = trial that converts to paid.

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| AADOM (dental office managers) newsletter sponsorship — cap $1,500, get quote | $1,500 | 86–344 | 3–28 | $54.44–$580.72 | 0.6–6.9 | $217.77–$2,322.88 | $918–$9,795 | 1.1 | pays back only in high case |
| Dentistry Today weekly e-newsletter sponsorship — cap $1,500, get quote | $1,500 | 180–720 | 4–43 | $34.72–$416.67 | 1–11 | $138.89–$1,666.67 | $1,280–$15,358 | 1.1 | pays back only in high case |
| Capterra PPC test (dental software category) — $750 budget you set | $750 | 94–250 | 5–30 | $25.00–$159.57 | 1.2–7.5 | $100.00–$638.30 | $1,671–$10,665 | 0.5 | pays back even in low case |
| TLDR Founders primary slot — HYPOTHETICAL: if it cost the whole $5,000 (real price: get quote) | $5,000 | 780–3,900 | 1–20 | $256.41–$6,410.26 | 0.2–4.9 | $1,025.64–$25,641.03 | $277–$6,932 | 3.5 | pays back only in high case |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## How to read this
- Each trial signup is worth about **$355.50** ($1,422 × 25%). Break-even is $355.50 per trial; the target is **≤ $120 per trial** (about a third of break-even, leaving margin because $1,422 is revenue, not profit).
- The **Cost** column for the dental newsletters and Capterra is the **cap** we'd spend, not a quoted price. If a quote comes in under the cap, cost per signup improves proportionally; if it comes in above, don't book.
- The TLDR row is **hypothetical**: TLDR publishes no prices (custom proposals only), so it is modelled at the whole $5,000 budget purely to show the shape of the outcome. Even at the high end it needs ~3.5 customers to break even, and its low case is about 1 trial.

## Assumptions (none of these came from Chairside; all are mine)
| Input | Value | Source / reasoning |
|---|---|---|
| Value per customer | $1,422 | $79/mo × 18 months (given). Revenue, not gross margin. |
| Trial → paid | 25% | Given. Assumes newsletter/ad trials convert like current trials — they may convert lower (cold traffic). If they convert at 15%, each trial is worth ~$213 and the $120 target still holds with less margin. |
| AADOM reach | 28,700 | AADOM sponsorship page: "28,700+ dental leaders". This is AADOM's total reach, **not** confirmed newsletter subscribers — ask for the newsletter's list size, opens and clicks. |
| AADOM click rate | 0.3–1.2% of reach | Above the generic 0.2–1% newsletter range because the audience runs scheduling and recall day to day; unverified. |
| Dentistry Today reach | 90,000 | Dentistry Today 2026 media kit: weekly e-newsletter, 90,000+ opt-in subscribers. Ask for opens and average sponsor clicks. |
| Dentistry Today click rate | 0.2–0.8% of subscribers | Generic newsletter starting range from `references/newsletter-sponsorships.md`, trimmed at the top since dentists are not a click-heavy newsletter audience. |
| Newsletter visit → trial | 2–8% | Matched B2B audience on a trial offer; unverified. |
| Capterra visits | 94–250 for $750 | Assumes $3–8 per click in the dental software category — **an assumption, check the minimum bids shown in Capterra's vendor portal** and re-run. |
| Capterra visit → trial | 5–12% | Searchers comparing dental software have buying intent; unverified. |
| TLDR Founders reach | 390,000 | advertise.tldr.tech (390K subscribers, 47% open). |
| TLDR click rate | 0.2–1% | Generic newsletter range. |
| TLDR visit → trial | 0.1–0.5% | Almost no TLDR readers run or manage a dental clinic; the few that click are mostly curious, not buyers. |

## What drives the answer
- **Audience match dominates.** TLDR gets 2–10× the visits of the dental newsletters, but the visit→trial rate is the lever, and it is near zero for a dental-clinic product.
- **Single sends are lumpy.** Both dental newsletters pay back only in the high case as a one-off; that's why each is a single test with a cap, and 25% stays in reserve to repeat whichever one hits ≤ $120 per trial.
- **Re-run with real numbers** as soon as media kits arrive (subscriber count, average opens, average clicks per sponsor link, price).
