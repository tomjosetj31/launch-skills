# Paid launch plan: tidyenv

Prepared 2026-12-03 for a launch on Tuesday 2026-12-15. Nothing has been booked or bought. Every price is marked `[get quote]` because none was supplied and published rate cards change often.

## Inputs
- **Product / type / stage:** tidyenv, a free, open source Go CLI that cleans .env files and catches committed secrets. Pre-launch, zero users who pay.
- **Launch date:** Tue 2026-12-15 (12 days from today)
- **Budget:** about $2,000 total. *Assumed:* $2,000 is a hard cap and can be spent over several months.
- **Primary goal (assumed):** reach among Go, DevOps and security-minded developers (repo visits, installs, stars that come naturally), plus emails on a waitlist for the future team dashboard.
- **Price & model:** the CLI is free. A team dashboard at $15/mo is planned but not built yet.
- **Signup → customer rate (assumed):** 3% of dashboard-waitlist signups eventually pay (range 1–5%).
- **Value per customer (assumed):** $180 first-year value ($15 × 12, assuming one team = one subscription, not per seat).
- **Free channels already planned:** not stated. *Assumed:* a free launch on Dec 15 (Show HN, r/golang, organic Product Hunt, awesome-go PR, link submission to Go newsletters). Use the launch-free-platforms skill for that. **The free launch is the main event; this plan only supports it.**

## What a signup is worth (the honest maths)
Here a "signup" means an email on the dashboard waitlist, because that is the only thing that turns into revenue.

- Each waitlist signup is worth roughly **$5.40** to you ($180 × 3%), range $1.80–$9.00.
- To keep a margin, pay no more than **~$2.50 per waitlist signup**.
- Working back from that, a paid **visit** is worth about **$0.10–$0.30** in dashboard revenue (if 2–6% of visitors join the waitlist).

**Result:** on dashboard economics, **no paid placement available to you pays back right now.** The estimates (see `roi-estimates.md`) put paid channels at roughly $15–$600 per waitlist signup. That is 3 to 100 times too much. That isn't a failure of the channels. You have nothing to sell yet, and a free CLI's visitors mostly install it and leave, which is fine.

So any money spent before the dashboard exists is **awareness spending**, and it should be small and judged on cost per visit. Ceiling used in this plan: **$1.50 per tracked visit** (a judgment call, not a revenue-based number). Anything above that is buying vanity.

## Recommendation in one line
Spend **about $600–$800 now** on one or two placements aimed squarely at Go developers. **Hold about $1,200** until the team dashboard has a page people can pay through. Then the same channels have something to convert to, and you'll have data from launch week to pick the winners.

## Chosen buys
| # | Placement | Date | Spend cap | Est. visits (low–high) | Est. $/visit | Why |
|---|---|---|---|---|---|---|
| 1 | **One Go-audience newsletter sponsor slot**, e.g. Golang Weekly (Cooperpress) or a comparable Go/backend weekly. Take the primary slot if it fits under the cap; otherwise the classified/secondary slot. | Issue on or right after Tue Dec 15. If that's booked out, **take the first issue on or after Jan 5**, not a Dec 22–Jan 1 issue. | **$500** `[get quote]` | 20–100 per 10k subscribers (primary) | depends on quote and list size; at $500 / 20k subs ≈ $2.50–$12.50 | The closest audience match you can buy. Newsletters are the most reliable paid channel for dev tools, and "launched this week" is a natural hook. |
| 2 | **DevHunt promoted slot** | Launch week (Dec 15–21) | **$100** `[get quote]` | 50–300 | ≈ $0.33–$2.00 at $100 | Dev-tools-only launch directory, cheap, and you control the timing. Also gives a backlink. The only paid directory worth it for a CLI. |
| 3 | *Optional test:* **EthicalAds**, aimed at Go / DevOps / security publishers | Dec 15 – Jan 15 | **$200** `[get quote: CPM and minimum spend]` | 100–500 per 100k impressions | depends on CPM | Developer ad network that respects privacy and sits on docs sites. Lower click rates. Run it only if the minimum spend fits under $200; otherwise skip it. |

**Booking rule for #1:** book the slot only if the quoted price is **at most ~$150 per 10k subscribers** (roughly $1.50/visit if 1% of subscribers click, which is already optimistic). If the primary slot costs more, take the classified slot. If that also costs more, skip it and move the $500 to the reserve. Don't book any newsletter that won't share open and click data.

**Committed now:** $600. **Optional test:** $200. **Held:** $1,200 (60%).

### Why the reserve is 60%, not the usual 20–30%
The usual reserve is there to scale whatever works during launch week. Here, even a placement that works can't earn money until the dashboard exists, and Dec 22 – Jan 1 is a dead fortnight for developer attention. Use the reserve in one of two ways:
- **January, if the launch-week numbers are good** (a placement came in under $1.50/visit): rebook that newsletter, or try a second one aimed at DevOps or security, in a January issue.
- **Better: on dashboard launch day.** Point a newsletter slot at the dashboard waitlist or pricing page. Then a waitlist signup has a real value and you can judge the spend against the $2.50 target.

## Considered and rejected (be honest: these are mostly waste for tidyenv)
| Option | Verdict | Why not |
|---|---|---|
| Paid upvotes, GitHub stars, fake reviews | **Refuse** | Breaks Product Hunt, HN and GitHub rules. It gets detected and can get the launch removed. Bought stars on a security tool would also wreck trust if anyone noticed. |
| "Submit to 100+ directories" bundles | **Waste** | Most of those sites have no audience. Their links are low quality. |
| Generic launch directories featured slots (Uneed, Microlaunch, Fazier, TinyLaunch, Launching Next) | **Waste for this product** | Their audience is other makers and tool collectors, not Go developers. They're cheap but the estimate is ~0–4 waitlist signups each. Free listings are fine. |
| AI directories (TAAFT, Futurepedia, Toolify) | **Not relevant** | tidyenv isn't an AI tool. |
| BetaList | **No** | Only for products in beta or before launch. You're launching publicly. |
| TLDR / big general tech newsletters | **Not now** | Price tier ($$$–$$$$) would use up most or all of the budget on one send to a broad audience. Also, with 12 days' notice, slots are probably booked. Reconsider when the dashboard launches, and only if a smaller Go newsletter proved the message works. |
| Product Hunt ads | **Skip** | Broad maker audience, mid-to-high price tier, and a CLI converts poorly there. Launch organically on Product Hunt instead. |
| Reddit ads (r/golang, r/devops, r/netsec) | **Not in the first round; possible January test** | Targeting is good, but developers there dislike ads and the comments on promoted posts are public. Launch-day organic posts in those subreddits will do more. If the reserve gets used in January, a $150 test with a strict stop rule is reasonable. |
| X ads | **Skip** | Weak targeting for this niche at this budget. |
| LinkedIn ads | **Waste** | High cost per click, built for B2B with high contract value. Not a free CLI. |
| Carbon Ads | **Probably skip** `[get quote]` | Good fit for devs, but the price tier ($$$) probably exceeds what you should spend now. |
| G2 / Capterra | **No** | Needs real reviews and a paid product. Neither exists yet. |
| AppSumo / lifetime deals | **No** | Nothing to sell, and it would make the future $15/mo plan look cheap. |
| PR wire (PRWeb, EIN etc.) | **Waste** | Syndicated pages nobody reads. Pitch 10–20 Go and security newsletter writers or creators directly for free instead. |
| Crowdfunding | **No** | Wrong fit for a dev CLI. |

## Before you spend anything (prerequisites)
1. **GitHub doesn't record UTM parameters.** Repo Insights shows referring sites only, so a paid link straight to the repo can't be measured per placement. Point paid links at a small landing/docs page with analytics (`[tidyenv site]`) that links to the repo. Or at least use separate short redirect paths per placement (e.g. `/go`, `/devhunt`).
2. **Add a "Team dashboard: get notified" waitlist** (email form with a hidden `source` field) on that page and in the README. Without it, paid traffic has nowhere to turn into anything.
3. **README sells it in 10 seconds:** one-line install, a demo GIF or terminal recording, and one example of a secret being caught.
4. If any of these won't be ready by Dec 15, **don't buy traffic for launch week**. Move buy #1 to January.

## Dated schedule (alongside the free launch)
| Date | Action |
|---|---|
| **Wed Dec 3 – Thu Dec 4** | Email Cooperpress (Golang Weekly) and 1–2 other Go/backend newsletters asking about availability and rates for the issue on or after Dec 15 and the first issue on or after Jan 5. Ask for open rate, average clicks per sponsor and repeat sponsors. Ask DevHunt for promoted-slot price and dates. Ask EthicalAds for CPM and minimum spend. |
| **By Mon Dec 8** | Decide and book (you pay; nothing has been purchased). Send newsletter copy from `copy/go-newsletter.md`. |
| Dec 8–12 | Landing page, waitlist form with source tracking, UTM links, README demo. |
| **Tue Dec 15** | Free launch (Show HN, r/golang, Product Hunt organic, etc.). DevHunt promoted slot goes live. EthicalAds test starts. Newsletter issue goes out if booked. |
| Dec 16 | Check T+1 numbers. |
| Dec 22 | T+7 check. Apply stop rule to EthicalAds. |
| Jan 5–9 | Fallback newsletter issue, if launch week was booked out. Decide what to do with the reserve. |
| Dashboard launch (TBD) | Main use of the $1,200 reserve. |

## Stop rule
- **Ads (EthicalAds, any later Reddit test):** pause after 7 days or ~200 clicks, whichever comes first, if cost per tracked visit is above **$1.50**.
- **One-off buys (newsletter, DevHunt):** don't rebook if cost per tracked visit came in above **$1.50**, or if it produced fewer than ~5 waitlist signups per $100.
- **After the dashboard ships:** switch to the revenue target. Pause anything above **$2.50 per waitlist signup** (or above the cost per paying team you can afford once real conversion data exists).

## Needs a quote
| Option | How to get it |
|---|---|
| Golang Weekly / Cooperpress sponsorship | Cooperpress advertising page / media kit. Ask for the rate, subscriber count, open rate, average sponsor clicks, and availability on/after Dec 15 and Jan 5. |
| Other Go/backend newsletters | Their "sponsor" pages, or marketplaces like Paved / Passionfroot that list rates and stats. |
| DevHunt promoted slot | DevHunt's submit/pricing page. |
| EthicalAds | ethicalads.io advertiser page. Ask for CPM, minimum spend, and topic targeting (Go, DevOps, security). |
| Carbon Ads (only if curious) | BuySellAds / Carbon advertiser page. |

## Assumptions (all mine, none supplied)
- $2,000 is a hard cap. Spend can stretch past launch week.
- Team dashboard = $15/mo per team. First-year value $180. 3% of waitlist signups pay (1–5%).
- 2–6% of cold visitors from Go newsletters or DevHunt join the waitlist; 1–4% from ads; 0.5–2% from generic directories.
- Newsletter click rates 0.2–1% of subscribers (primary) and 0.1–0.4% (classified). Dev text-ad click rate 0.1–0.5%. Directory listing 50–300 visits (DevHunt), 30–200 (generic). These are the skill's cautious base rates, not anything a vendor published. Replace them with the media kit's numbers when you get them.
- Newsletter estimates are shown **per 10k subscribers** because no subscriber count was provided. Multiply by the real list size.
