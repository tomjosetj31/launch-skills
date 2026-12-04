Short version: spend about $1,150 of the $2,000. Keep the other $850 until January, and only spend it if real teams tell you they'd pay $15/mo.

**Why I'm being careful with your money**

tidyenv is free, and the dashboard isn't built yet, so paid ads have nothing to sell. I modelled each option with these assumptions:
- $15/mo is per team, which makes a paying team worth about $180 in its first year.
- 2–8% of people who join the waitlist end up paying.

On those numbers, each waitlist signup is worth about **$4–$14**. Not one paid option comes close to paying for itself: the best realistic case is around $19 per signup, and many land well above that. So think of this money as buying reach and answers, not revenue.

Your free launch (Show HN, r/golang, Product Hunt, awesome-go, sending tidyenv to Golang Weekly's editors for their free picks) will reach more Go developers than this whole budget.

**Where the money should go**

| What | When | Cost |
|---|---|---|
| 6 paid 30-min interviews with eng leads/DevOps ($50 gift card each): would they pay $15/mo, and what does the dashboard need to show? | recruit Dec 7–18, calls Jan 5–15 | $300 |
| DevHunt promoted slot + Uneed skip-the-line, both on launch day | Dec 15 | up to $100 (get prices) |
| Golang Weekly sponsor slot, the only paid audience that is exactly Go developers | launch-week issue, else first January issue | up to $600 (get quote) |
| Reddit promoted post in r/golang + r/devops, **only** if your organic post there goes well | Dec 15–18, $40/day | up to $150 |
| Reserve | Jan 5–22, only if ≥3 of 6 interviewees say yes **and** something came in under $1.50/visit | $850 |

**What would be a waste**
- **One big newsletter (TLDR-size) for the whole budget.** It's the most likely way to burn the $2k in a day. It's probably booked for Dec 15, the audience is broad, and modelled at $2,000 it costs more per signup than the small buys.
- **Product Hunt ads.** I checked: you have no ad account, and the price is quote-only. The audience is makers, not Go/DevOps teams. Do the free Product Hunt launch instead.
- **LinkedIn ads, AppSumo and press-release wires.** There's nothing to sell yet, and a lifetime deal would undercut your $15/mo price before it exists.
- **AI directories and BetaList.** Wrong audience and wrong stage.
- **Any paid traffic Dec 19 – Jan 4.** Developers are on holiday.
- **Bought GitHub stars or upvote services.** They break platform rules, get detected, and would wreck a security tool's credibility. Not planned at any budget.

**Fix before spending anything**
- People will compare you to gitleaks, trufflehog and GitHub push protection, which are free and well known. You'll probably lose a head-to-head on secret detection alone. Lead with ".env cleanup + secret check in one small Go CLI", and write one true sentence on how you differ. I left that as a placeholder in the copy.
- Send paid traffic to a landing page, not the GitHub repo. GitHub drops tracking links, so you couldn't tell which placement worked. The page needs:
  - the install command
  - a demo GIF
  - a waitlist showing "$15/mo per team, coming"
  - a "where did you hear about us?" field

**First thing to do:** today or Monday (Dec 7), email Cooperpress for Golang Weekly's price, launch-week availability and **average clicks per sponsor link**. Decide by Dec 11. Book it only if it's ≤ $600 and in launch week or the first January issue.

**Still needs a price:** Golang Weekly, DevHunt, Uneed, and EthicalAds (January option only). I didn't make up any prices; the numbers above are your spending limits, not their rates.

**Stop rule:** pause or don't rebook anything that costs more than **$1.50 per landing-page visit or $20 per waitlist signup** after 300 clicks or 3 days. If the interviews say teams won't pay, keep the $850 and put it toward whatever they say they would pay for.

Assumptions I made: $15/mo is per team; a free launch happens on Dec 15; a landing page can be ready by Dec 14.

Files are in `paid-launch-tidyenv/`:
- `budget-plan.md`: the full plan, schedule, rejected options and assumptions
- `roi-estimates.md`
- `copy/`: Golang Weekly ad, directory listing, Reddit post
- `copy.json`: passed the copy check with no errors; the only warnings are the two placeholders you need to fill
- `tracking-sheet.md`: a tracking link for each placement
