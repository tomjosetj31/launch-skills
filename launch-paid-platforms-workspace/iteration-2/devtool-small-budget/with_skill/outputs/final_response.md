Short version: **spend about $750 of the $2,000 now and hold the rest.** Paid reach won't pay for itself while there's nothing to buy. What's worth paying for right now is finding out whether teams will pay $15/mo.

**The maths.** Assume a team that pays $15/mo stays a year ($180), and 3% of dashboard-waitlist signups end up paying. Then each waitlist signup is worth about **$5.40**, and anything costing more than ~$3–5 per signup loses money. Every paid option I modelled comes in at **$17–$300 per signup**. So on revenue alone, all paid reach for tidyenv right now loses money. Whatever you spend is buying learning and early users, so I'd keep it small.

**Where the money goes**

| | Spend | When |
|---|---|---|
| Paid user interviews: 8 × 30 min with eng leads/DevOps, $50 gift card each | **$400** | recruit from 16 Dec, run 5–22 Jan |
| One small newsletter test (classified slot, a DevOps/AppSec newsletter or a Go weekly) | **≤ $250** [get quote] | launch week if a slot is open, otherwise week of 11 Jan |
| DevHunt promoted slot (dev and open-source only directory) | **≤ $100** [get quote] | 15–18 Dec |
| **Held** | **$1,250** | released only if, by ~29 Jan, interviews show teams will pay *and* the newsletter test came in at or under $15/signup. Then it goes on a January primary newsletter slot (≤$600) and maybe a $200 Reddit test. If not, don't spend it. |

**Honest list of what's a waste for you right now**
- **Product Hunt ads:** the audience is makers, not team leads with a secrets problem. Do organic PH for free instead.
- **TLDR or other big newsletters:** likely to cost most or all of your budget for one untested shot.
- **LinkedIn ads:** high cost per click, and there's nothing to sell yet.
- **AppSumo / lifetime deals:** nothing to sell yet, and it would anchor the dashboard as cheap before it exists.
- **AI-tool directories, generic launch directories, "submit to 100 directories" bundles, press-release wires:** wrong audience or no audience.
- **Bought GitHub stars or upvotes:** not an option. They break the platforms' rules, they're detectable, and fake stars on a *security* tool would hurt you badly.

**Two positioning warnings before you pay for any click**
1. On "catches committed secrets" alone, you lose to gitleaks, trufflehog and GitHub push protection, which are free and well known. Lead with the **.env cleanup**, and present the secrets check as the bonus of one tool doing both. Expect "why not gitleaks?" in every thread.
2. Put a **dashboard waitlist with the $15/mo price shown** in the README, plus a demo GIF, before launch. Without it, paid traffic tells you nothing about the paid product. Also, GitHub drops UTM tags, so send paid links to a small landing or waitlist page you control, not straight to the repo.

**First thing to do (by Mon 8 Dec):** email 2–3 newsletters for a classified slot. Ask for the price, **average clicks per sponsor link**, and whether 14–18 Dec is open. Book only if price ÷ average clicks is $1.50 or less. 12 days is short notice and launch week may be full. If so, take the week of 11 Jan, because **21 Dec–3 Jan is a dead zone**. Check DevHunt's price at the same time.

**Needs a quote:** newsletter slots (test and the held primary), DevHunt, Reddit's minimum budget. I didn't put a real price on any of them; the figures above are caps.

**Stop rule:** don't re-buy, and pause, any placement costing more than **$15 per waitlist signup or $2 per visit** once it has 100+ clicks, or 7 days after a one-off slot runs.

Assumptions I made: $180 first-year value, 3% waitlist→paid (1–5%), the budget can be spread over Dec–Jan, and the free launch (Show HN, r/golang, organic PH) happens on 15 Dec. The copy only uses facts you gave me. Add your license, install command and what "clean" actually does before you send any of it.

Files are in `paid-launch-tidyenv/`:
- `budget-plan.md`: full plan, schedule, rejected options
- `roi-estimates.md`: the modelled numbers and what drives them
- `copy/`: newsletter test, held January slot, DevHunt listing, held Reddit ad. Checked: 0 errors, 0 warnings.
- `tracking-sheet.md`: UTMs, ref codes, targets
