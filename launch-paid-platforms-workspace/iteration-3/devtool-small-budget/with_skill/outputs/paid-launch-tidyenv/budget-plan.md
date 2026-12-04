# Paid launch plan — tidyenv

## Inputs
- **Product / type / stage:** tidyenv. A free, open-source Go CLI that cleans .env files and catches committed secrets. Launching; no paying users. A paid team dashboard ($15/mo) is planned but **not built**.
- **Launch date:** Tuesday 15 Dec 2026 (today is Fri 4 Dec, 11 days out)
- **Budget:** ~$2,000 total. Assumed hard cap $2,000, which can be spent over Dec–Jan
- **Goal (primary metric):** (1) find out whether teams will pay $15/mo (validation); (2) reach Go/DevOps developers who install the CLI. Measured as landing-page visits, installs/stars and **dashboard waitlist signups**
- **Price & model:** CLI free/OSS. Dashboard $15/mo, assumed per team, flat
- **Signup → customer rate (assumed):** waitlist → paying team 2–8%
- **Value per customer:** ~$180 first-year (12 × $15), assumed
- **Free channels already planned:** not stated. Assumed: Show HN, organic r/golang/r/devops posts, Product Hunt (free), awesome-go PR, submitting to Golang Weekly's editorial picks (free). These will bring more developers than everything in this plan put together. Use the launch-free-platforms skill for them.

## Positioning & readiness
- **Alternatives the audience already uses:** gitleaks, trufflehog, detect-secrets, git-secrets, GitHub secret scanning / push protection (free on public repos), and dotenv-linter for .env linting. All free.
- **Angle where we win:** on "catches committed secrets" alone, tidyenv is up against mature, free, well-known scanners and will probably lose that comparison. Lead with **.env cleanup + secret check in one small Go CLI**. Before any copy goes out, fill in `[how it differs from gitleaks / trufflehog / GitHub push protection]`. If you can't fill it in, that's the first thing to fix, before spending anything.
- **Demand proven?** **No.** Zero paying users, and the paid product doesn't exist yet. Validation spend: **$300** for 6 × $50 paid 30-minute interviews with engineering leads / DevOps people who manage shared .env files. Ask what they do today, what a team dashboard would need to show, and whether $15/mo is a yes. Also put a waitlist with the price shown on the landing page (free).
- **Destination ready?** Unknown. It needs a landing page (not just the GitHub README) with the install command, a 20-second demo GIF, the GitHub link, and a waitlist form that shows "$15/mo per team, coming" and asks "where did you hear about us?". Social proof can only be real GitHub stars and launch comments. **Never buy stars.**
- **Calendar notes:** Dec 15–18 is the last full working week before the holidays. Dec 21 – Jan 1 is a dead zone for developer attention and B2B decisions, so put no paid traffic there. Jan 5–22 is back-to-work: teams plan the year and some tooling budgets reset, which is a natural hook for the *team* dashboard ("start the year with clean .env files"). Newsletter slots often book weeks ahead, so the launch-week issue may already be gone. Ask today; fall back to the first January issue, never the Dec 22/29 issues.

## What a signup is worth
Each dashboard-waitlist signup is worth roughly **$3.60–$14.40** to you ($180 × 2–8%), and only if the dashboard ships and sells.
Target: pay no more than **~$5 per waitlist signup** to break even on revenue. Honest view: no paid option here is likely to hit that (see roi-estimates.md). Treat the paid spend as a capped cost of reaching people and learning, not as something that pays for itself.
**Stop rule:** pause or don't rebook any placement costing more than **$1.50 per landing visit or $20 per waitlist signup** after 300 clicks or 3 days.

## Chosen buys
| # | Placement | Date | Cost | Est. waitlist signups (low–high) | Est. cost/signup | Why |
|---|---|---|---|---|---|---|
| 1 | Paid user interviews (6 × $50 gift cards) | Recruit Dec 7–18, calls Jan 5–15 | $300 | n/a (6 conversations) | n/a | Highest-value spend: tells you whether the $15/mo dashboard is worth building before you pay for reach |
| 2 | DevHunt promoted slot + Uneed skip-the-line | Dec 15 (launch day) | [get quote], cap $100 combined | 1–20 | $5–$125 | Cheapest per visit ($0.20–$1.25). DevHunt is dev-tools-only. Mainly buys a guaranteed launch-day date |
| 3 | Golang Weekly sponsor slot | Launch-week issue if open, else first January issue | [get quote], cap $600 | 2–32 | $19–$300 (at $600) | The only paid audience that is exactly "Go developers". Book only if they share average clicks per sponsor link and the price fits under the cap |
| 4 | Reddit promoted post, r/golang + r/devops (conditional) | Dec 15–18, $40/day | $150 max | 0.4–9 | $17–$400 | Only promote your organic launch post, and only if it got a good reception. Otherwise skip and add the $150 to the reserve |

**Committed max:** $1,150. **Reserve: $850 (42%)**. That's more than the usual 20–30% because demand isn't proven. Spend it Jan 5–22 only if both are true: (a) at least 3 of the 6 interviewees say they'd pay $15/mo, and (b) a buy above came in under $1.50/visit. Candidates then: rebook whatever worked, an EthicalAds test on dev-docs sites ([get quote] minimum), or a DevOps-focused newsletter ([get quote]). **If interviews say no, don't spend the reserve on launch ads.** Keep it for building the thing people asked for.

## Considered and rejected
| Option | Why not |
|---|---|
| TLDR (or any big tech newsletter) with the whole budget | Likely costs most or all of $2k ([get quote]) and is probably booked for Dec 15. The audience is broad, and modelled at $2,000 it costs $33–$800 per waitlist signup, worse than the small buys. That's the biggest potential waste here |
| Product Hunt ads | Checked the connector: no ad account exists, and pricing is only available via a quote. The audience is makers and early adopters, not Go/DevOps teams. Do the free Product Hunt launch instead |
| LinkedIn ads | High cost per click, and nothing to sell yet. Revisit only once the dashboard has paying teams |
| X ads | Weak targeting for a niche CLI. If an organic launch post takes off, boosting it is the only version worth $50 |
| BetaList expedite | Built for pre-launch products; you're launching. The audience skews to SaaS and consumer products |
| AI directories (TAAFT, Futurepedia, Toolify…) | tidyenv isn't an AI tool |
| AppSumo / lifetime deals | There's no paid product, and a lifetime deal would anchor your $15/mo price at nothing |
| Press-release wires / PR agency | Syndicated releases nobody reads. Personal pitches to Go newsletter editors and podcasters are free and work better |
| "Submit to 100+ directories" bundles | No real audience behind most of the sites |
| Bought GitHub stars, upvotes, or HN/PH vote services | Against platform rules, detectable, and fatal for a security tool's credibility. Not planned under any budget |
| G2 / Capterra | No reviews, no paid product |

## Needs a quote
| Option | How to get it |
|---|---|
| Golang Weekly sponsor slot | Cooperpress advertising page / media kit. Ask for: launch-week and first-January availability, price, subscribers, **average clicks per sponsor link**, and past dev-tool sponsors who rebooked |
| DevHunt promoted slot | devhunt.org submit/pricing page. Confirm a Dec 15 date |
| Uneed skip-the-line | uneed.best submit page. Pick Dec 15 |
| EthicalAds (January, reserve only) | ethicalads.io advertiser page. Ask for the minimum spend and whether you can target Go/DevOps docs |
| Reddit ads | Self-serve. You set the budget; check CPC estimates for r/golang and r/devops in Ads Manager |

## Dated schedule (alongside the free launch)
| Date | Action |
|---|---|
| Fri Dec 4 – Mon Dec 7 | Email Cooperpress for a Golang Weekly quote and availability. Check DevHunt/Uneed prices. Build the landing page with waitlist + price + "where did you hear about us?" |
| Dec 7–11 | Fill the competitor-difference placeholder. Record a demo GIF. Draft the interview screener |
| Dec 11 | Decide on Golang Weekly: book only if price ≤ $600 and there's a launch-week or early-January issue |
| **Tue Dec 15** | Free launch (Show HN / Reddit / PH). DevHunt + Uneed go live. Golang Weekly if launch-week issue |
| Dec 15–18 | If the organic Reddit post did well, promote it at $40/day. Apply the stop rule daily. Invite waitlist signups to interviews |
| Dec 19 – Jan 4 | No paid traffic (holidays). Reply to issues and PRs |
| Jan 5–15 | Interviews. Golang Weekly slot if January. Review the tracking sheet |
| Jan 15–22 | Decide on the reserve using the rule above |

## Assumptions
- $15/mo is per team, flat. First-year value is $180. Waitlist→paid is 2–8%. Visit→waitlist is 0.5–4%.
- Visits per placement are reference base rates, not published stats (see roi-estimates.md).
- The free launch happens on Dec 15 and carries most of the reach.
- A landing page separate from GitHub can be ready by Dec 14.
- $50 per interview is a typical gift-card incentive for a 30-minute developer call. Adjust to your market.
- No prices were quoted by any vendor. Every `[get quote]` and every "cap" is your ceiling, not their price.
