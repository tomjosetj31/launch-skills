# ROI estimates: tidyenv

Run: `roi_estimate.py options.json --value-per-customer 180 --signup-to-customer 0.03`

Costs marked CAP are the most you should pay, not quoted prices. Real prices are [get quote]. Visits and signup rates are cautious assumptions, not published stats for any of these outlets.

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| Go-focused weekly newsletter, primary slot (e.g. Golang Weekly) - CAP $600, price [get quote] | $600 | 150–600 | 3–36 | $16.67–$200.00 | 0.1–1.1 | $555.56–$6,666.67 | $16–$194 | 3.3 | loses money even in high case |
| DevOps/AppSec newsletter, classified/secondary slot - CAP $250, price [get quote] | $250 | 40–200 | 1–12 | $20.83–$312.50 | 0.0–0.4 | $694.44–$10,416.67 | $4–$65 | 1.4 | loses money even in high case |
| DevHunt promoted slot (launch week) | needs price | 50–300 | 0–12 | needs price | 0.0–0.4 | needs price | $3–$65 | — | needs price |
| EthicalAds test on dev/docs sites - budget you set $300 | $300 | 100–400 | 1–12 | $25.00–$300.00 | 0.0–0.4 | $833.33–$10,000.00 | $5–$65 | 1.7 | loses money even in high case |
| Reddit promoted post r/golang r/devops - budget you set $200 | $200 | 80–400 | 1–12 | $16.67–$250.00 | 0.0–0.4 | $555.56–$8,333.33 | $4–$65 | 1.1 | loses money even in high case |
| Product Hunt ads (REJECTED - shown for comparison) | needs price | 100–600 | 0–12 | needs price | 0.0–0.4 | needs price | $3–$65 | — | needs price |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## What this says
- **Nothing pays back on revenue.** A waitlist signup is worth ~$5.40 ($180 × 3%). The best case here is ~$17/signup. Even the high case for the newsletter primary slot gets ~1 paying team.
- **Biggest driver:** the visit→waitlist rate (2–6% assumed). A README that shows the dashboard and its price can move this most. A README that hides it makes paid traffic worthless for validation.
- **Second driver:** the newsletter's real average clicks. Ask for them; the 150–600 range is a guess.
- **Cost per visit** (the reach view for an OSS tool): Go/DevOps newsletter ~$1.00–$4.00/visit at the $600 cap, classified ~$1.25–$6.25, Reddit ~$0.50–$2.50, EthicalAds ~$0.75–$3.00.
- **If you assume 5% waitlist→paid and a 2-year team life** ($360 value, $18/signup), the high case for the newsletter primary slot roughly breaks even. That's why it's held until a test shows real numbers.
- Product Hunt ads are shown only for comparison. The lower signup rate assumed reflects a maker audience rather than team buyers.
