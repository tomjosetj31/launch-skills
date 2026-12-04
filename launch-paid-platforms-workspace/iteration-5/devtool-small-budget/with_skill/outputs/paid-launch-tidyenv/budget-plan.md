# Paid launch plan — tidyenv

Prepared 2026-12-04. Nothing has been bought, booked or submitted.

## Inputs
- **Product / type / stage:** tidyenv — free, open-source Go CLI that cleans .env files and catches committed secrets. Pre-launch. Paid product (team dashboard, $15/mo) planned, not built; zero paying users.
- **Launch date:** Tuesday 15 December 2026
- **Budget:** total $2,000, hard cap $2,000 (assumed), spend window Dec 2026 – Jan 2027 (assumed; nothing forces it all into launch week)
- **Goal (primary metric):** reach for the open-source CLI (visits → installs/stars), plus evidence that teams would pay for the dashboard (waitlist signups with the price shown)
- **Price & model:** CLI free/open source; planned team dashboard $15/mo
- **Signup → customer rate (assumed):** 5% of dashboard-waitlist signups become paying teams (sensitivity 2–10%) — unproven
- **Value per customer (first-year):** $180 (12 × $15), assumed one team stays 12 months
- **Free channels already planned (assumed):** Show HN, r/golang, Product Hunt, DevHunt free listing, GitHub README — on or around Dec 15 (see launch-free-platforms)

## Positioning & readiness
- **Alternatives the audience already uses:** gitleaks, trufflehog and detect-secrets for secret scanning; GitHub secret scanning / push protection; dotenv-linter and hand-maintained .env.example files for .env hygiene.
- **Angle where we win:** on secret detection alone tidyenv is up against mature, free, widely-used scanners and GitHub's built-in protection — a new tool loses that headline. Lead with **.env cleanup**, with secret-catching as the second half of the same tool. All copy leads with that.
- **Demand proven?** **No.** The thing that would earn money (the dashboard) doesn't exist and nobody pays yet. Validation spend: **$400** on ~8 paid interviews ($50 gift card each, assumed rate) with developers/team leads who manage .env files across a team, plus a free waitlist section on the site that shows the $15/mo price.
- **Destination ready?** To confirm before any paid click: README/landing page states what it does in one line, shows the install command and a short terminal demo/GIF, and has the waitlist form with price. If the page isn't ready by Dec 14, move DevHunt promotion to January.
- **Calendar notes:** launch is Tue Dec 15. Treat **Dec 21 – Jan 1** as dead weeks — many developers are offline for the holidays — no paid spend then. Newsletter lead time: Cooperpress says it takes reservations a quarter ahead, so a Dec 15 Golang Weekly slot is unlikely; fallback is the first January issue (week of Tue Jan 5, 2027), when people are back at work. Avoid calendar-based claims in copy.

## What a signup is worth
Each dashboard-waitlist signup is worth roughly **$9** to you ($180 × 5%). Anything costing more than **~$4.50 per waitlist signup** loses money (leaves 50% margin).

**Honest finding:** no paid option clears that bar, even in its best case (cheapest best case: DevHunt at $11.30 per waitlist signup — see roi-estimates.md). Until the dashboard exists and its conversion is known, paid spend can't pay back through revenue. So placements are treated as **awareness spend for the CLI**, judged on **cost per visit (target ≤ $2.00)**, and kept small.

**Stop rule:** pause any placement costing more than **$2.00 per visit after 100 clicks or 3 days**, whichever comes first. Don't scale anything above **$15 per waitlist signup**.

## Chosen buys
| # | Placement | Date | Cost | Est. visits (low–high) | Est. waitlist signups (low–high) | Est. $/visit | Est. $/signup | Why |
|---|---|---|---|---|---|---|---|---|
| 1 | Validation: ~8 paid user interviews + priced waitlist | Dec 7 – Jan 15 | $400 | — | — | — | — | Cheapest way to learn if anyone will pay $15/mo; decides what happens to the reserve |
| 2 | DevHunt promoted slot (pay per click, $0.90/click) | Dec 15–18 | $150 cap | 166 | 3–13 | $0.90 | $11.30–$45.18 | Dev-tools-only audience, cheap, published price, lands on launch week |
| 3 | Golang Weekly sponsor slot | First available issue: on/after Dec 15, else week of Jan 5, 2027 | $600 cap `[get quote]` | 40–500 | 1–40 | $1.20–$15.00 | $15.00–$750.00 | Most precisely matched audience (Go developers). Book only if quote ≤ $600 **and** their average clicks per sponsor ≥ 300 (≤ $2/visit) |
| — | **Reserve** | decide Jan 5–16 | $850 | | | | | |
| | **Total** | | **$2,000** | | | | | |

**Reserve:** **$850 (42.5%)** — larger than the usual 20–30% because demand is unproven. Release it in January only if (a) a placement beat $2.00/visit **and** (b) interviews/waitlist show teams would pay. Otherwise keep it for when the dashboard exists — spending it now would most likely be waste.

**Runner-up (not bought):** Reddit ads test in r/golang + r/devops, cap $250, est. 100–400 visits, $0.62–$2.50 per visit, $12.50–$250.00 per waitlist signup. Falls short because the volume estimate is a guess until Ads Manager forecasts it, cold promoted posts convert lower than community traffic, and your free r/golang post reaches the same people. First thing to fund from the reserve in January if DevHunt/Golang Weekly beat $2/visit.

## Schedule (paid alongside free)
| Date | Action |
|---|---|
| Fri Dec 4 | Email Cooperpress: Golang Weekly availability (Dec 15 issue or first January issue), price, media kit with average clicks per sponsor |
| Tue Dec 8 | Decide on Golang Weekly from the quote (book only if it meets the rule above) |
| Dec 7–14 | Add waitlist with $15/mo price to the site; set UTMs; recruit interviewees |
| Tue Dec 15 | Free launch (Show HN, r/golang, Product Hunt, DevHunt free listing). Start DevHunt promoted clicks, cap $150 |
| Dec 15–18 | Watch cost per visit daily; apply stop rule |
| Dec 21 – Jan 1 | No paid spend (holiday dead weeks) |
| Week of Jan 5, 2027 | Golang Weekly slot (if booked for January); remaining interviews |
| Jan 5–16 | Reserve decision: release to winner/Reddit test, or hold for the dashboard |

## Considered and rejected
| Option | Why not |
|---|---|
| EthicalAds (Security topic) | $1,000 minimum — half the budget in one test. At $4.35 CPM that's ~230k impressions → est. 230–345 visits, $2.90–$4.35 per visit. Over the $2 target even in the best case |
| Carbon Ads | Tier $$$ and usually sold in larger flights; same economics problem as EthicalAds at this budget |
| TLDR / big tech newsletters | Price tier $$$–$$$$ would eat most or all of the budget for a broad audience; Golang Weekly is cheaper per relevant reader |
| Product Hunt ads | No PH ad account exists (checked read-only); needs a quote; general maker audience. Your free PH launch covers that crowd |
| LinkedIn ads | High CPC; built for high-value B2B. A $15/mo product with unproven demand can't carry it |
| X ads | Broad targeting; promote an organic post only if it already performed well — not planned |
| AI directories (TAAFT, Futurepedia, Toolify) | tidyenv isn't an AI tool; wrong audience |
| "Submit to 100+ directories" bundles | Most target sites have no real audience — waste |
| AppSumo / lifetime deals | Nothing to sell yet; would lock in low prices before you know demand |
| PR wire release | No news value to journalists for a pre-revenue OSS CLI — waste |
| Paid GitHub stars, upvotes, reviews | **Refused.** Violates GitHub/PH/HN rules, detectable, and destroys credibility with exactly the security-minded audience you need |
| Any paid spend Dec 21 – Jan 1 | Holiday dead weeks — paying for clicks while the audience is away |

## Needs a quote
| Option | How to get it |
|---|---|
| Golang Weekly sponsor slot | Cooperpress contact form / media kit (cooperpress.com/advertising). Ask: price per slot type, average clicks per sponsor, Dec 15 vs first January issue availability, past dev-tool sponsors |
| Reddit ads (runner-up) | Reddit Ads Manager → set up a draft targeting r/golang, r/devops; read the forecast CPC/reach before spending |

## Assumptions
- $2,000 is the hard cap and can be spent across Dec–Jan.
- Waitlist → paid 5% (2–10%); visit → waitlist 2–8% (1–5% for cold ads); $180 first-year value.
- Golang Weekly reach 20,000–50,000 is a **placeholder**, not a published figure; replace from the media kit.
- Reddit $250 → 100–400 visits is an assumption pending Ads Manager forecast.
- Interview incentive $50 each × 8 is a choice, not a quoted price.
- Free launch channels as listed above.
- DevHunt $0.90/click and EthicalAds pricing read from their sites on 2026-12-04.
