# ROI estimates: Chairside

Command:
```
python3 scripts/roi_estimate.py options.json --value-per-customer 1422 --signup-to-customer 0.25
```
"Signups" = free-trial starts. Value per customer ,422 ( x 18 months, revenue). Trial -> paid 25%.

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| TLDR primary slot (price: [get quote]) | needs price | 1,000–12,000 | 0–24 | needs price | 0.1–6.0 | needs price | $71–$8,532 | — | needs price |
| TLDR primary slot IF it cost $5,000 (illustrative) | $5,000 | 1,000–12,000 | 0–24 | $208.33–$25,000.00 | 0.1–6.0 | $833.33–$100,000.00 | $71–$8,532 | 3.5 | pays back only in high case |
| Dental practice-management newsletter, primary slot (illustrative $1,500) | $1,500 | 25–400 | 1–40 | $37.50–$2,000.00 | 0–10 | $150.00–$8,000.00 | $267–$14,220 | 1.1 | pays back only in high case |
| Dental newsletter, secondary/classified test (illustrative $500) | $500 | 10–160 | 0–16 | $31.25–$1,666.67 | 0.1–4.0 | $125.00–$6,666.67 | $107–$5,688 | 0.4 | pays back only in high case |
| LinkedIn ads test, dental owners/office managers ($750 budget) | $750 | 50–125 | 1.0–7.5 | $100.00–$750.00 | 0.2–1.9 | $400.00–$3,000.00 | $356–$2,666 | 0.5 | pays back only in high case |
| Capterra PPC, dental software category ($500 budget) | $500 | 25–100 | 1–15 | $33.33–$400.00 | 0.3–3.8 | $133.33–$1,600.00 | $444–$5,332 | 0.4 | pays back only in high case |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## How to read this
- Every row says "pays back only in high case" because the inputs are wide guesses. That's honest: the range narrows once you have real media-kit click numbers. Re-run with them.
- **The deciding comparison is the best case.** TLDR's *best* case ($208/trial at a hypothetical $5,000) is already above the $120 target and close to the $355 break-even value of a trial. The dental options' best cases are $31-$38/trial. A niche slot only has to deliver about a third of its optimistic case to beat target; TLDR can't hit target even in its optimistic case.
- The TLDR cost is not a real price (marked illustrative); the real price is `[get quote]`. If it's lower, the per-trial cost improves in proportion, but the audience mismatch (0.02-0.2% of clicks qualified) stays.
- Conservative check at 12-month value ($948): break-even customers rise ~50% but the ranking doesn't change.

## Assumptions that drive the answer
1. **Share of clicks that start a trial** (3-10% dental, 0.02-0.2% TLDR qualified). This is the whole TLDR question.
2. Newsletter average clicks per sponsor. Get it from the media kit.
3. Trial -> paid holds at 25% for paid traffic (cold traffic often converts lower; check at T+30).
