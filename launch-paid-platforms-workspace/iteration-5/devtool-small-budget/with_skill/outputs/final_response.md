Short version: spend about **$1,150** of the $2,000 and hold **$850**. You asked for honesty, so here it is. With no paid product and no paying users, none of these buys will pay for itself in dashboard revenue. The $1,150 buys reach for the CLI and the answer to whether teams will pay $15/mo. Most of what's left would be wasted if you spent it now.

**The maths.** Assume 5% of dashboard-waitlist signups become paying teams, each worth $180 in the first year. Then a waitlist signup is worth about **$9**, and anything above **~$4.50 per signup** loses money. Nothing I could find gets under that, even in the best case. The cheapest best case is DevHunt at $11.30. So I'm judging the paid spend as awareness, by **cost per visit (target $2.00 or less)**, and keeping it small.

**Where it goes**

| Buy | When | Cap | Est. visits | Est. waitlist signups | $/visit | $/signup |
|---|---|---|---|---|---|---|
| Validation: ~8 paid user interviews ($50 each) + waitlist page that shows the $15/mo price | Dec 7 – Jan 15 | $400 | — | — | — | — |
| DevHunt promoted slot ($0.90/click, published price) | Dec 15–18 | $150 | 166 | 3–13 | $0.90 | $11.30–$45.18 |
| Golang Weekly sponsor slot `[get quote]` | first issue on or after Dec 15, else week of Jan 5 | $600 | 40–500 | 1–40 | $1.20–$15.00 | $15.00–$750.00 |
| Reserve | decide Jan 5–16 | $850 | | | | |
| **Total** | | **$2,000** | | | | |

The Golang Weekly range is wide because they publish no subscriber or click numbers. I used a placeholder of 20,000–50,000 readers, so replace it with their media kit. Book it only if the quote is $600 or less **and** their average clicks per sponsor is at least 300 (about $2 per visit).

**Runner-up:** a Reddit ads test in r/golang and r/devops. Cap $250, estimated 100–400 visits, $0.62–$2.50 per visit and $12.50–$250.00 per waitlist signup. It falls short because the volume is a guess until Ads Manager gives a forecast, and your free r/golang post reaches the same people. It's the first thing to fund from the reserve in January if the other two come in under $2 per visit.

**What would be a waste**
- **EthicalAds:** $1,000 minimum, which is half your budget. At their $4.35 CPM that's an estimated $2.90–$4.35 per visit.
- **TLDR and other big newsletters:** they'd eat most or all of the budget for a broad audience.
- **LinkedIn ads, AI directories, "submit to 100 directories" bundles, PR wires, AppSumo:** wrong audience, or nothing to sell yet.
- **Product Hunt ads:** you have no ad account, and your free PH launch already reaches that crowd.
- **Any paid spend Dec 21 – Jan 1,** when many developers are offline.
- **Bought stars or upvotes:** not an option. They break GitHub and PH rules, and a security-minded audience would notice.

**Positioning:** on secret scanning alone you're up against gitleaks, trufflehog and GitHub's push protection, and a new tool loses that comparison. So all the copy leads with **.env cleanup** and treats catching secrets as the second half of the same tool.

**First move: today (Fri Dec 4),** email Cooperpress for Golang Weekly availability, price and average clicks per sponsor, and decide by **Tue Dec 8**. They book about a quarter ahead, so the first January issue is the likely slot. Get the priced waitlist live by Dec 14.

**Needs a quote:** Golang Weekly (Cooperpress media kit), and Reddit Ads Manager's forecast if you release the reserve.

**Stop rule:** pause any placement costing more than **$2.00 per visit after 100 clicks or 3 days**, and don't scale anything above $15 per waitlist signup. Only release the $850 if something beats $2 per visit **and** the interviews or waitlist show teams would pay.

Nothing has been bought, booked or submitted. Everything is in `paid-launch-tidyenv/`: the plan with assumptions, the ROI estimates, ready-to-send copy for Golang Weekly, DevHunt and Reddit, and a tracking sheet with UTMs.
