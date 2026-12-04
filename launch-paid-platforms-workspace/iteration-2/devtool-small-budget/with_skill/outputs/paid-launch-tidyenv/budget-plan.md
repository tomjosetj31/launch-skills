# Paid launch plan: tidyenv

## Inputs
- **Product / type / stage:** tidyenv, a free open-source Go CLI that cleans .env files and catches committed secrets. Pre-launch. Paid product (team dashboard) not built yet.
- **Launch date:** Tuesday 15 Dec 2026 (today is 3 Dec, so 12 days out)
- **Budget:** about $2,000 total. Assumed hard cap $2,000, and assumed it can be spent over Dec 2026 to Jan 2027.
- **Goal (primary metric):** for the CLI, reach (GitHub visits, installs, stars from real users). For the business, **evidence that teams will pay $15/mo**: waitlist signups with the price shown, and interviews.
- **Price & model:** CLI free forever; team dashboard planned at $15/mo. Zero paying users today.
- **Signup → customer rate (assumed):** 3% of dashboard-waitlist signups become paying teams (range 1–5%). Unproven.
- **Value per customer (assumed):** about $180 first-year ($15 × 12). Unproven; assumes a team stays a year.
- **Free channels already planned:** not stated. Assumed: Show HN, r/golang / r/devops posts, organic Product Hunt, Go/DevOps communities (use the launch-free-platforms skill for these).

## Positioning & readiness
- **Alternatives the audience already uses:** gitleaks, trufflehog, detect-secrets, GitHub secret scanning / push protection (free on public repos), pre-commit hooks; for .env hygiene, dotenv-linter and hand-written scripts.
- **Where we lose:** "catches committed secrets" on its own. Security-minded devs already have gitleaks or GitHub push protection, and they are free and mature. If the copy leads with secret scanning, readers will ask "why not gitleaks?"
- **Angle where we win:** **.env cleanup and committed-secret checks in one small tool.** Lead with the .env mess everyone has; the secret check is the second hook. (Only claims you gave me are used. Add specific features, such as what "clean" does, before sending copy.)
- **Demand proven?** **No.** Zero paying users, and the dashboard doesn't exist. Validation spend: **$400 on paid interviews** with team leads, plus a free waitlist that shows the $15/mo price.
- **Destination ready?** Check before any paid click: README with a 10–20s demo GIF, a one-line install (`go install` / Homebrew / release binaries), and a dashboard waitlist link **with the price shown**. Without the waitlist, paid traffic teaches you nothing about the $15/mo product.
- **Calendar notes:** Launch week (14–18 Dec) is the last real working week of the year. **21 Dec to 3 Jan is a dead zone** for devs and newsletters, so nothing paid runs then. 12 days is short notice for newsletters (popular ones book weeks ahead), so launch-week slots may be gone. January (from week of 11 Jan) is the second window, with a "new year cleanup" hook and teams back at work.

## What a signup is worth
Each dashboard-waitlist signup is worth roughly **$5.40** to you ($180 × 3%; $1.80–$9 across 1–5%). A CLI user who never joins the waitlist is worth less than that in cash.
**Honest result:** anything costing more than ~$3–5 per signup loses money, and **no paid placement in this plan gets near that** (best case ~$17/signup, see roi-estimates.md). On revenue terms, all paid reach for tidyenv right now loses money.

So the paid budget here is buying **learning and early adopters**, not revenue. Working ceiling: **$15 per waitlist signup or $1.50 per visit**. Stop rule: **don't re-buy, and pause, any placement costing more than $15 per waitlist signup or $2 per visit** once it has 100+ clicks, or 7 days after a one-off slot runs.

## Chosen buys
| # | Placement | Date | Cost | Est. visits | Est. waitlist signups | Est. $/signup | Why |
|---|---|---|---|---|---|---|---|
| 1 | Paid interviews: 8 × 30 min with eng leads/DevOps who manage team secrets, $50 gift card each | Recruit from 16 Dec, run 5–22 Jan | $400 | n/a | n/a | n/a | The most valuable money in this plan. Tells you whether teams pay $15/mo, and for what, before you build the dashboard. |
| 2 | Newsletter classified/secondary slot (DevOps/AppSec newsletter, or a Go weekly), small test | Launch week if a slot is open; otherwise week of 11 Jan | cap $250, [get quote] | 40–200 | 1–12 | $21–$313 | Cheapest way to test whether a matched dev newsletter beats free channels. Buy only if it shares average clicks. |
| 3 | DevHunt promoted slot | 15–18 Dec (launch week) | cap $100, [get quote] | 50–300 | 0–12 | needs price | Dev and open-source only directory, cheap, lands on launch week. Small traffic; buy only if it's under ~$100. |

**Held back:** **$1,250 (62%)**. That's more than the usual 20–30% reserve, on purpose: demand is unproven. Release it only if **both** are true by ~29 Jan:
1. Interviews and waitlist show real willingness to pay (rough bar: 3+ of 8 interviewees say they'd pay $15/mo, and the waitlist with price shown is growing from free traffic).
2. Buy #2 came in at or under $15/waitlist signup.

If both are true, from mid-Jan to Feb: a **primary slot in the best-performing newsletter (cap $600)** and/or a **$200 Reddit test** on r/golang / r/devops. If either is false, **don't spend it.** Put it toward building or testing the dashboard instead.

Split: validation $400 / reach tests $350 / held $1,250 = $2,000.

## Considered and rejected
| Option | Why not |
|---|---|
| **Product Hunt ads** | The audience is makers and early adopters, not team leads with secrets problems. Likely to eat a big share of $2k for traffic that won't pay. Use organic PH for free instead. |
| **TLDR / big tech newsletter primary slot** | Likely priced at or above the whole budget [get quote to confirm]. Broad audience, and one shot with no test. Revisit after a paid dashboard exists. |
| **LinkedIn ads** | High cost per click, built for B2B products with real customer value. You have nothing to sell yet. |
| **Carbon Ads** | Good dev fit, but likely to need more spend than a test should [get quote]. EthicalAds is the cheaper version if you ever test dev display ads. |
| **EthicalAds at launch** | Modest click rates. Modelled at $25–$300/signup. Not now; maybe later from the held money. |
| **AI-tool directories (TAAFT, Futurepedia, Toolify)** | tidyenv isn't an AI tool. Wrong audience. |
| **Generic launch directories (Uneed, Microlaunch, Fazier, etc.)** | Mostly makers and tool collectors, not your users. Submit free if you like; don't pay. |
| **"Submit to 100+ directories" bundles** | Waste. No real audience, low-quality links. |
| **Press-release wire** | Waste for an OSS CLI. Nobody reads the syndicated pages. Pitch 10–20 Go/DevOps newsletter writers and podcasters directly, for free. |
| **AppSumo / lifetime deals** | There's nothing to sell yet. An LTD would also anchor the dashboard as cheap before it exists. |
| **Bought GitHub stars, upvotes, Reddit/HN votes** | Not an option. They break GitHub, Product Hunt, HN and Reddit rules, they're detectable, and devs will notice fake stars on a security tool. |

## Needs a quote
| Option | How to get it |
|---|---|
| Newsletter classified/secondary slot | Email 2–3 newsletters (one DevOps/AppSec, one Go weekly, e.g. via Cooperpress for Golang Weekly) or check Paved/Passionfroot. Ask for: price, **average clicks per sponsor link**, open rate, whether 14–18 Dec is open, and past dev-tool sponsors. Book only if price ÷ average clicks is ≤ $1.50/click. |
| Newsletter primary slot (held) | Same contacts, for a January issue. Same $1.50/click rule. |
| DevHunt promoted slot | DevHunt's submit/pricing page. Book only if under ~$100 and it can land 15–18 Dec. |
| Reddit ads (held) | ads.reddit.com. Check the minimum daily budget for subreddit targeting. |

## Dated schedule (paid alongside free)
| Date | Action |
|---|---|
| 3–5 Dec | Add waitlist (price shown) and demo GIF to README. Email newsletters for quotes. Check DevHunt pricing. |
| by 8 Dec | Book buy #2 if a launch-week slot is open and passes the $1.50/click rule. Otherwise ask for the week of 11 Jan. Book DevHunt for 15 Dec. |
| 15 Dec (Tue) | Free launch: Show HN, r/golang, organic PH. DevHunt slot live. |
| 15–18 Dec | Newsletter test (if booked). Reply to every comment. Note who has team-sized problems, since they're your interview list. |
| 16–20 Dec | Recruit 8 interviewees: launch commenters, GitHub issue openers, waitlist signups. |
| 21 Dec–3 Jan | **No paid spend** (holiday dead zone). |
| 5–22 Jan | Run interviews. Newsletter test runs week of 11 Jan if it wasn't in launch week. |
| ~29 Jan | Decision point: release the held $1,250 or don't. |

## Assumptions
- $180 first-year value (12 months × $15) and 3% waitlist-to-paid (1–5%). Neither is proven; both come from the plan, not data.
- Visit and signup ranges in roi-estimates.md are cautious placeholders from the skill's base rates, **not** any newsletter's or site's real stats. Replace them with the media kit's average clicks.
- "Signup" means a dashboard-waitlist email, not a GitHub star or install.
- Interviews at $50 per 30 minutes are an assumed incentive; adjust to what your network accepts.
- License, install method and specific cleanup features weren't given, so the copy avoids them. Add them before sending.
