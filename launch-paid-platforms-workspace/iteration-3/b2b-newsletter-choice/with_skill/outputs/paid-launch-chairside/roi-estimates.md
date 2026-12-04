# ROI estimates — Chairside paid launch

Generated with `scripts/roi_estimate.py options.json --value-per-customer 1422 --signup-to-customer 0.25` (inputs in `options.json`).

"Signup" here = a free-trial start. Value per customer = $79/mo x 18 months = $1,422 revenue (gross margin unknown; this is a ceiling, not profit).

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| TLDR primary sponsor slot (one edition) | needs price | 1,000–5,000 | 0–10 | needs price | 0.1–2.5 | needs price | $71–$3,555 | — | needs price |
| Dental office-manager / practice newsletter, primary slot (per 10k subscribers) | needs price | 30–100 | 0.9–8.0 | needs price | 0.2–2.0 | needs price | $320–$2,844 | — | needs price |
| Dental newsletter primary slot, 25k subscribers, if priced at 2000 | $2,000 | 75–250 | 2–20 | $100.00–$888.89 | 0.6–5.0 | $400.00–$3,555.56 | $800–$7,110 | 1.4 | pays back only in high case |
| TLDR slot, if it cost the full 5000 budget | $5,000 | 1,000–5,000 | 0–10 | $500.00–$25,000.00 | 0.1–2.5 | $2,000.00–$100,000.00 | $71–$3,555 | 3.5 | loses money even in high case |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## How to read this
- **No prices or audience sizes here are quoted from TLDR or any dental newsletter.** Rows marked "needs price" need a media-kit quote. The two rows with a cost ("if priced at 2000", "if it cost the full 5000 budget") are *what-if* rows to show break-even, not real rates.
- **TLDR** visits (1,000–5,000) are an illustrative click range, not TLDR's numbers — replace with their published average clicks per sponsor. What sinks TLDR is not the click count but the **signup rate: 0.02–0.2% of clickers**, because TLDR's readers are developers and tech workers; almost none run or manage a dental clinic. Even at the high end it yields ~10 trials. Whatever the slot costs, it only breaks even if it costs under ~$355 x trials, i.e. under roughly $70–$3,500 *for the whole slot* — and a TLDR primary slot is in the `$$$–$$$$` tier.
- **Dental newsletter** rows assume 0.3–1% of subscribers click a primary slot (skill's conservative base rate) and 3–8% of clicks start a trial (in-market, matched audience). The per-10k row lets you scale to any newsletter: multiply by (subscribers / 10,000). Prefer the newsletter's own average-clicks figure once you have it.
- **Biggest swing factor:** click rate of the dental newsletter. At 25k subscribers and $2,000, the slot pays back from ~1.4 customers; the low case doesn't get there, the high case returns ~3.5x. That's why the plan books one slot as a test, not a series.

## Break-even rules of thumb (no prices assumed)
- Value per trial = $1,422 x 25% = **~$355** (hard ceiling).
- Target = **≤ $120 per trial** (≈ customer acquisition cost of $480, a third of lifetime revenue).
- **Newsletter slot is worth booking if** price ≤ $120 x (subscribers x expected click rate x 5%). E.g. a 10k-subscriber list with 1% clicks → 100 clicks → ~5 trials → pay ≤ ~$600.
- **Capterra / LinkedIn max cost per click** = target $/trial x visit→trial rate. At 5–10% visit→trial: **$6–$12 per click** target, **$18–$36** absolute ceiling. Ask Capterra for the minimum bid in its dental category before committing.
