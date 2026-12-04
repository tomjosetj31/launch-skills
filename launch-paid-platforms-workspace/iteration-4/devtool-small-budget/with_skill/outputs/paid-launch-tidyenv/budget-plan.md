# Paid launch plan — tidyenv

Prepared 2026-12-04 (launch is 11 days away). Nothing has been bought, booked or submitted.

## Inputs
- **Product / type / stage:** tidyenv — free, open-source Go CLI that cleans .env files and catches committed secrets. Pre-launch. Paid product (team dashboard, $15/mo) is planned, not built; zero paying users.
- **Launch date:** Tue Dec 15, 2026
- **Budget:** total $2,000, hard cap $2,000 (assumed), spend window Dec 4, 2026 – Jan 16, 2027 (assumed; can be spent over weeks)
- **Goal (primary metric):** reach for the free CLI (visits to the landing page/repo, installs, stars), plus **validating the $15/mo dashboard** (waitlist signups with price shown, interviews). Not revenue — there is nothing to buy yet.
- **Price & model:** CLI free/OSS; dashboard $15/mo per team (planned)
- **Signup → customer rate (assumed):** 5% of dashboard-waitlist signups become paying teams (a guess; no paying users exist)
- **Value per customer:** $180 (first year: $15 × 12, assuming 12 months' retention)
- **Free channels already planned:** none stated — assumed the free launch (Show HN, r/golang, Product Hunt organic, awesome-go PR, Golang Weekly editorial suggestion) runs on Dec 15; see the launch-free-platforms skill. Paid here supports that launch; it isn't the launch.

## Positioning & readiness
- **Alternatives the audience already uses:** gitleaks, trufflehog, detect-secrets for secret scanning; GitHub secret scanning / push protection (free on public repos); dotenv-linter for .env linting; plain `.gitignore` discipline.
- **Honest comparison:** on secret detection alone, tidyenv is a new tool against mature, widely-trusted free scanners — it will lose a "which scanner catches more" comparison until proven otherwise. Don't lead with that.
- **Angle where we win:** one tool for .env hygiene **and** the committed-secret check — the cleanup job the other scanners don't do. All copy leads with "clean up .env files" first, secrets second, and makes no detection-rate or "better than gitleaks" claims.
- **Demand proven?** **No.** The dashboard doesn't exist and nobody has paid. → **Validation spend: $400** on 8 paid interviews ($50 gift card each) with engineering/team leads who manage shared env config, plus a free waitlist on the landing page that shows the $15/mo price.
- **Destination ready?** Unknown — assumed not yet confirmed. Before any paid link goes live, the landing page needs: one-line pitch, install command, a terminal GIF of a real run, GitHub link, and the dashboard waitlist with price. Paid traffic to a bare repo wastes the money.
- **Calendar notes:** Dec 15 is a Tuesday — good. Dec 21 – Jan 1 is a dead fortnight for developers and many newsletters skip or run thin issues: no paid traffic then. Newsletters book weeks ahead, so the week-of-Dec-15 slot may already be gone; fallback is the first week of January (Jan 4–8), when people are back at work. Booking deadline for all quotes: **Mon Dec 7**.

## What a signup is worth
Each dashboard-waitlist signup is worth roughly **$9** to you ($180 × 5%). To leave margin, you'd want to pay no more than **~$4.50 per waitlist signup** — and **none of the paid options below get there** (see roi-estimates.md: Golang Weekly and EthicalAds lose money even in the high case; DevHunt only breaks even in its high case).

So the paid buys are judged as **reach for a free tool**, with a cost-per-visit target of **≤ $1.50 per visit** and a hard stop at **$2.00 per visit**.
**Stop rule:** pause any placement costing more than **$2.00 per visit** after **150 clicks or 3 days**, whichever comes first. Book no second newsletter issue unless the first came in under $1.50 per visit.

## Chosen buys
| # | Placement | Date | Cap | Est. visits (low–high) | Est. $/visit | Est. waitlist signups | Est. $/signup | Why |
|---|---|---|---|---|---|---|---|---|
| 1 | Paid user interviews (8 × $50) — validation | Dec 16 – Jan 15 | $400 | n/a | n/a | n/a | n/a | Cheapest way to learn if the $15/mo dashboard is wanted before spending on reach for it |
| 2 | Golang Weekly primary sponsor (Cooperpress) | Week of Dec 15; fallback Jan 4–8 | $600 `[get quote]` | 200–800 | $0.75–$3.00 | 2–32 | $18.75–$300.00 | Readers are exactly Go developers; best audience match of any paid option |
| 3 | DevHunt promoted slot | Dec 15 (launch week) | $100 `[get quote]` | 50–300 | $0.33–$2.00 | 0.5–12 | $8.33–$200.00 | Dev-tools-only directory, cheap, lands on launch day |
| 4 | EthicalAds test (Go / DevOps / security topics) — only if the minimum is ≤ $300 | Dec 15–19, Jan 5–16 | $300 `[get quote]` | 60–300 | $1.00–$5.00 | 0.3–6.0 | $50.00–$1,000.00 | Privacy-friendly dev ads; small test only, weakest of the three |
| | **Paid placements total** | | **$1,000** | **310–1,400** | | **2.8–50** | | |

**Reserve:** **$600 (30%)**. Use it only for a second issue/sister newsletter if Golang Weekly comes in under $1.50 per visit, or to extend EthicalAds if it beats $1.50 per visit. **If nothing beats the target, don't spend it** — keep it for when the dashboard exists and there's something to sell. Unspent is an acceptable outcome.

**Total:** $400 + $600 + $100 + $300 + $600 reserve = **$2,000**.

## Honest verdict: what's a waste
- At this stage, **most paid reach doesn't pay for itself** — there's no paid product, so even the best placement here can't earn its cost back in dashboard revenue (roi-estimates.md, Table 1). That's why only half the budget ($1,000) goes to placements, $400 goes to validation, and $600 waits.
- The biggest wins for a free Go CLI are free: Show HN, r/golang, awesome-go, a good README and GIF. If those aren't ready, fix them before buying anything.

## Considered and rejected
| Option | Why not |
|---|---|
| TLDR (or other big general tech newsletters) | Price tier ($$$–$$$$, unverified) likely uses most or all of the budget in one send, to a broad audience, for a free tool with nothing to sell yet |
| Product Hunt ads | Audience is makers/early adopters, not Go devs choosing a CLI; $$–$$$$ tier. Do the organic Product Hunt launch for free instead |
| Carbon Ads | $$$ tier — likely half the budget or more for one test; EthicalAds tests the same idea for less |
| Reddit ads (r/golang, r/devops) | Developers there are ad-averse and promoted-post comments can turn hostile in public; post organically on r/golang instead. Revisit only from reserve if the organic post does well |
| X ads / LinkedIn ads | Broad targeting / high cost per click; nothing to sell yet at $15/mo |
| AI tool directories (TAAFT, Futurepedia, etc.) | tidyenv isn't an AI tool |
| Launch-directory bundles ("submit to 100+ directories") | Most sites have no audience; low-quality links |
| AppSumo / lifetime deals | The CLI is free and the dashboard doesn't exist |
| Press-release wires | Not worth it for an early OSS CLI |
| Paid GitHub stars, upvotes, comments | **Refused.** Violates GitHub, Hacker News, Product Hunt and Reddit rules, gets detected, and can get the repo/launch removed |

## Needs a quote
| Option | How to get it |
|---|---|
| Golang Weekly primary slot | Contact Cooperpress (cooperpress.com → advertise). Ask price, average clicks per primary sponsor (last 3 months), and first available issue on/after Dec 15. Book only if ≤ $600 and they share click data |
| DevHunt promoted slot | devhunt.org submit page lists paid options. Book only if ≤ $100 and it runs in the week of Dec 14–18 |
| EthicalAds | ethicalads.io advertiser enquiry: minimum spend, CPM/CPC for Go/DevOps/security topics. Run only if minimum ≤ $300 |

## Validation plan ($400)
- 8 × 30-min calls, $50 gift card each, with people who run a dev team or own a shared repo's config.
- Recruit free: people who star/open issues on launch week, Show HN / r/golang commenters who mention teams, your own network. Don't buy panel recruits.
- Ask: how do they share/rotate .env values today, what went wrong last time, what would a team dashboard need to do, and would they pay $15/mo for it (and who approves that).
- Pass bar (assumption): if fewer than 3 of 8 say they'd pay or put it in front of their approver, don't spend the reserve on reach — rethink the dashboard.

## Dated schedule
| Date | Paid | Free (for context) |
|---|---|---|
| Fri Dec 4 | Email Cooperpress + EthicalAds for quotes; check DevHunt paid options; set up UTMs + waitlist (price shown) | Submit free DevHunt listing; draft README/GIF |
| Mon Dec 7 | Decide on quotes; book Golang Weekly if ≤ $600 and an issue is open | — |
| Dec 8–14 | Landing page live with waitlist; test every UTM link | Prepare Show HN, r/golang, Product Hunt organic |
| **Tue Dec 15** | DevHunt promoted; EthicalAds starts; Golang Weekly if this week | Free launch day |
| Dec 16–18 | T+1 check against stop rule; start interview recruiting | Answer comments/issues |
| Dec 19 – Jan 3 | **Pause all paid** (holidays) | — |
| Jan 4–8 | Golang Weekly fallback issue; EthicalAds resumes if it passed | — |
| Jan 5–15 | Interviews | — |
| Fri Jan 15 | Reserve decision (spend on what beat $1.50/visit, or keep it) | — |
| ~Jan 15 | T+30 review for Dec 15 buys | — |

## Assumptions
- Hard cap equals the $2,000 total; can be spent over ~6 weeks.
- First-year value $180 per team (12 months × $15); 5% of waitlist signups pay. Both are guesses — there are no paying users.
- Visit → waitlist signup 1–4% from newsletter/directory traffic, 0.5–2% from display ads.
- Visit volumes (Golang Weekly 200–800, DevHunt 50–300, EthicalAds 60–300) are planning assumptions, not seller figures — replace with media-kit numbers and re-run `roi_estimate.py`.
- Spending caps ($600 / $100 / $300) are what's worth paying, not prices — every price is `[get quote]`.
- tidyenv has a landing page (or will by Dec 14) where UTMs can be tracked; GitHub itself drops UTMs.
- No free channels were named; assumed the standard free launch runs on Dec 15.
