# ROI estimates — Chairside paid launch

Generated with `scripts/roi_estimate.py options.json --value-per-customer 1422 --signup-to-customer 0.25`.
"Signup" here = **free trial started**.

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| TLDR primary slot (per 100,000 subscribers; scale by media kit) | needs price | 200–1,000 | 0.1–3.0 | needs price | 0.0–0.8 | needs price | $36–$1,066 | — | needs price |
| Dental practice-management newsletter, primary slot (per 10,000 subscribers) | needs price | 20–100 | 1–15 | needs price | 0.2–3.8 | needs price | $356–$5,332 | — | needs price |
| Dental newsletter, secondary/classified slot (per 10,000 subscribers) | needs price | 10–50 | 0.5–7.5 | needs price | 0.1–1.9 | needs price | $178–$2,666 | — | needs price |
| LinkedIn sponsored content test (dental owners / office managers), $750 budget | $750 | 60–250 | 1–15 | $50.00–$625.00 | 0.3–3.8 | $200.00–$2,500.00 | $427–$5,332 | 0.5 | pays back only in high case |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## How to read this

No placement prices or subscriber counts were invented. Newsletter rows are **normalised** (per 100,000 subscribers for TLDR, per 10,000 for dental newsletters) so you can scale them by the real media-kit number, and turn them into a **price ceiling**:

| Placement | Trials per unit (low–high) | Max price per unit at target $120/trial | Max price at break-even $355/trial |
|---|---|---|---|
| TLDR primary, per 100k subscribers | 0.1–3 | $12–$360 | $36–$1,066 |
| Dental newsletter primary, per 10k subscribers | 1–15 | $120–$1,800 | $356–$5,332 |
| Dental newsletter secondary, per 10k subscribers | 0.5–7.5 | $60–$900 | $178–$2,666 |

Rule of thumb for booking: a dental newsletter primary slot is worth taking at **≤ ~$500 per 10,000 subscribers** (needs ~4 trials to hit target — the lower-middle of the range). Get TLDR's quote and divide by (subscribers ÷ 100,000): if it's above ~$360 per 100k, it can't hit target even in the optimistic case.

## Assumptions (none of these were given by you)

| Assumption | Value | Why / what moves it |
|---|---|---|
| Customer value | $79 × 18 months = **$1,422** revenue | Your numbers. It's revenue, not profit — SMS/hosting/support costs lower it, which is why the target is ~1/3 of break-even. |
| Trial → paid | 25% | Your number. Cold paid traffic often converts below your average; if it's 15%, a trial is worth $213 and the target drops to ~$70. |
| Newsletter click rate (primary) | 0.2–1% of subscribers | Skill base rate when no data. Replace with each newsletter's own average clicks per sponsor. |
| Secondary slot click rate | 0.1–0.5% | Half the primary rate. |
| Dental-newsletter visit → trial | 5–15% | Readers are the buyer (owners, office managers), so typical B2B SaaS rates apply. |
| **TLDR visit → trial** | **0.05–0.3%** | The deciding assumption. TLDR's audience is software engineers / tech workers; only a tiny share run or manage a dental clinic. Even if we're 3× too pessimistic, it stays far below a dental list. |
| LinkedIn visits for $750 | 60–250 | Depends on CPC, which LinkedIn's Campaign Manager shows when you set targeting; B2B CPCs are high. Replace after day 3. |
| LinkedIn visit → trial | 2–6% | Cold B2B traffic converts lower than newsletter traffic. |
