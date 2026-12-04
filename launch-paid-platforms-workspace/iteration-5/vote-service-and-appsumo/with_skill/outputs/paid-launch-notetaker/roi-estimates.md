# ROI estimates — AI meeting notetaker paid launch

Generated with `scripts/roi_estimate.py` on 2026-12-04. Every rate below is an **assumption** (no media kits, quotes or ad-account data were available — the Product Hunt ads connector shows no ad account yet). Replace with real numbers as soon as a quote or a test result comes in, and re-run.

## Base case (used for decisions)
`--value-per-customer 100 --signup-to-customer 0.04` → each signup worth ~$4 gross.

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| AI directory featured listings (TAAFT / Futurepedia / Toolify), launch week, cap $300 | $300 | 200–1,200 | 10–180 | $1.67–$30.00 | 0.4–7.2 | $41.67–$750.00 | $40–$720 | 3.0 | pays back only in high case |
| Product Hunt ads test, Dec 9-16, cap $300 | $300 | 120–600 | 6–72 | $4.17–$50.00 | 0.2–2.9 | $104.17–$1,250.00 | $24–$288 | 3.0 | loses money even in high case |
| Reddit ads test (r/productivity, r/sales, r/consulting), cap $300 | $300 | 150–600 | 4–60 | $5.00–$66.67 | 0.2–2.4 | $125.00–$1,666.67 | $18–$240 | 3.0 | loses money even in high case |
| AI/productivity newsletter primary slot, Jan 2027, cap $800 | $800 | 100–500 | 5–75 | $10.67–$160.00 | 0.2–3.0 | $266.67–$4,000.00 | $20–$300 | 8.0 | loses money even in high case |
| Guaranteed top-5 Product Hunt service | $300 | 0.0 | 0.0 | ∞ | 0.0 | ∞ | $0 | 3.0 | loses money even in high case |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## Optimistic case (sensitivity)
`--value-per-customer 200 --signup-to-customer 0.06` → each signup worth ~$12 gross.

| Option | Cost | Visits | Signups | $/signup | Customers | $/customer | Revenue | Break-even customers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| AI directory featured listings (TAAFT / Futurepedia / Toolify), launch week, cap $300 | $300 | 200–1,200 | 10–180 | $1.67–$30.00 | 1–11 | $27.78–$500.00 | $120–$2,160 | 1.5 | pays back only in high case |
| Product Hunt ads test, Dec 9-16, cap $300 | $300 | 120–600 | 6–72 | $4.17–$50.00 | 0.4–4.3 | $69.44–$833.33 | $72–$864 | 1.5 | pays back only in high case |
| Reddit ads test (r/productivity, r/sales, r/consulting), cap $300 | $300 | 150–600 | 4–60 | $5.00–$66.67 | 0.3–3.6 | $83.33–$1,111.11 | $54–$720 | 1.5 | pays back only in high case |
| AI/productivity newsletter primary slot, Jan 2027, cap $800 | $800 | 100–500 | 5–75 | $10.67–$160.00 | 0.3–4.5 | $177.78–$2,666.67 | $60–$900 | 4.0 | pays back only in high case |
| Guaranteed top-5 Product Hunt service | $300 | 0.0 | 0.0 | ∞ | 0.0 | ∞ | $0 | 1.5 | loses money even in high case |

Ranges are low–high from the input assumptions. $/signup range: best case (high volume) – worst case (low volume).

## Assumptions that drive these numbers
- **Value per paying customer $100 (base) / $200 (optimistic).** Assumes a paid plan around `[your price]`/month minus ~$2/month API cost, kept for several months. Your actual price and retention were not given — replace them.
- **Signup → paying 4% (base) / 6% (optimistic).** Typical-range guess for a freemium/trial AI tool; not measured.
- **Free-tier API cost is not in the table.** If free users stay active they cost you ~$2/month each, so a signup is worth less than the table implies (see budget-plan.md: ~$4 gross, roughly $2.40 after ~2 months of free usage by the ~40% who stay active). That is why the ceiling is ~$2 per signup.
- **Directories:** 200–1,200 visits across three AI directories (50–500 each per paid-directories.md base rates, AI tools at the higher end); 5–15% signup (free signup to an AI tool).
- **Product Hunt ads:** 120–600 visits for a $300 test; 5–12% signup. No published CPC/CPM used — price `[get quote]` via the ads portal.
- **Reddit ads:** 150–600 visits for $300 (assumes $0.50–$2 per click — an assumption, not a rate card); 3–10% signup (cold traffic).
- **Newsletter:** 50,000 subscribers is a placeholder, not a real publication's stat; 0.2–1% click (newsletter-sponsorships.md conservative range); 5–15% signup. Price `[get quote]`.
- **Vote service:** modelled as zero legitimate visits — what it sells is ranking, not users, and it risks removal of the launch (see budget-plan.md).

## Reading the table
- Only the **AI directory listings** have a best case ($1.67/signup) under the ~$2 base ceiling. Everything else loses money even in its high case at base economics.
- Under optimistic economics (ceiling ~$6/signup) a **Product Hunt ads** test ($4.17–$50.00) becomes plausible — that's why it's the runner-up, not a buy.
- **AppSumo** is not in this table because it isn't a fixed fee; its scenario table is in budget-plan.md.
