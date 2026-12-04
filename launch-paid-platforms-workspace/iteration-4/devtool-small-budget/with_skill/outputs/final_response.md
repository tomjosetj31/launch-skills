The short version: for a free CLI with no paid product yet, **most of $2,000 spent on reach won't earn itself back**, so I'd only put **$1,000 into placements**, use **$400 to check whether anyone wants the $15/mo dashboard**, and keep **$600 in reserve**. It's fine if you never spend the reserve.

**Why:** say a waitlist signup turns into a paying team 5% of the time and a team is worth $180 in year one. Then each signup is worth about **$9**, and you'd want to pay under ~$4.50. None of the paid options get close (estimates below). So treat the placements as **reach for a free tool**. The target is **≤ $1.50 per visit**, and you stop at $2.00.

**Positioning check:** on secret detection alone, tidyenv is up against gitleaks, trufflehog and GitHub push protection, which are free and mature. It will lose a "which scanner catches more" comparison. Lead with **cleaning .env files**, mention the committed-secret check second, and don't claim it beats anyone.

| Buy | When | Cap | Est. visits | $/visit | Est. waitlist signups | $/signup |
|---|---|---|---|---|---|---|
| Paid user interviews (8 × $50) to validate the dashboard | Dec 16 – Jan 15 | $400 | — | — | — | — |
| Golang Weekly primary sponsor | Week of Dec 15, or Jan 4–8 if that's full | $600 | 200–800 | $0.75–$3.00 | 2–32 | $18.75–$300.00 |
| DevHunt promoted slot | Dec 15 | $100 | 50–300 | $0.33–$2.00 | 0.5–12 | $8.33–$200.00 |
| EthicalAds test (Go/DevOps/security), only if their minimum is ≤ $300 | Dec 15–19, Jan 5–16 | $300 | 60–300 | $1.00–$5.00 | 0.3–6.0 | $50.00–$1,000.00 |
| Reserve (30%) | Decide Jan 15 | $600 | — | — | — | — |
| **Total** | | **$2,000** | **310–1,400** (paid) | | **2.8–50** | |

The visit numbers are my assumptions because nobody has quoted yet. Once you have the media kits, swap in their real figures.

**What's a waste here (skip it):**
- **TLDR and other big newsletters:** one send probably costs most of the budget, for a broad audience.
- **Product Hunt ads:** do the free Product Hunt launch instead.
- **Carbon Ads:** too expensive for a test.
- **Reddit, X and LinkedIn ads:** developers on r/golang dislike ads, and you have nothing to sell yet. Post there for free.
- **AI directories:** tidyenv isn't an AI tool.
- **"Submit to 100 directories" bundles, press-release wires and AppSumo.**
- **Paid GitHub stars or upvotes:** don't. They break GitHub, Hacker News and Product Hunt rules and can get the repo or the launch pulled.

**First thing to do: today (Fri Dec 4).** Email Cooperpress for a Golang Weekly quote, their average clicks per sponsor, and the first issue on or after Dec 15. **Decide by Mon Dec 7.** Book only if it's ≤ $600 and they share click data. If the Dec 15 week is full, take Jan 4–8. Don't run anything in the Dec 21 – Jan 1 holiday weeks.

**Needs a quote:**
- Golang Weekly (Cooperpress)
- DevHunt's promoted slot (book only if ≤ $100)
- EthicalAds' minimum spend and CPC (run only if the minimum is ≤ $300)

**Stop rule:** pause any placement costing more than **$2.00 per visit** after **150 clicks or 3 days**, whichever comes first. Spend the reserve only on something that came in under $1.50 per visit. And if fewer than 3 of the 8 interviewees would pay $15/mo, keep the reserve and rethink the dashboard.

**Before any paid link goes live:** your landing page needs the install command, a terminal GIF, the GitHub link and a waitlist that shows the $15/mo price. GitHub drops UTM tags, so paid links should point to your own page.

Assumptions I made:
- The $2,000 can be spent through mid-January.
- A paying team stays 12 months, and 5% of waitlist signups pay.
- Your free launch (Show HN, r/golang, Product Hunt) happens on Dec 15.

Files are in `paid-launch-tidyenv/`:
- `budget-plan.md`
- `roi-estimates.md`
- `copy/` with the Golang Weekly, DevHunt and EthicalAds copy, which passed the copy checker
- `tracking-sheet.md`
