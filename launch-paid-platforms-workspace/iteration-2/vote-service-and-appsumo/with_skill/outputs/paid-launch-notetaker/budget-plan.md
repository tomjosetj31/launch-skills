# Paid launch plan — [Product] (AI meeting notetaker)

## Short answers
1. **The $300 "guaranteed top 5" service: no.** Nobody can guarantee a Product Hunt rank without faking votes (paid accounts, vote rings, or upvote exchanges). Product Hunt's rules ban that. It detects these patterns and can remove votes, drop you in the ranking, pull the launch or ban maker accounts, all on the one launch day you can't redo. Even if it "worked", a bought top-5 brings no customers: the traffic that matters comes from real people who want a notetaker. Spend $0 on it. See "Considered and rejected".
2. **AppSumo lifetime deal right after launch: not now, and not uncapped.** With $2/active user/month in API costs, a lifetime user covers their own costs for about 4–20 months, depending on deal price and revenue share (see `roi-estimates.md`). After that they lose you money every month, forever. Mid-to-late December is also the holiday dead zone, and you won't know your real per-user cost by then. If you want cash and early users quickly, sell a **founding-member plan** yourself (details below). Revisit a capped AppSumo deal in Q1 once real usage costs are measured.
3. **The $3k: spend little of it at first.** Under cautious assumptions a signup is worth only about $2 to you, so most paid channels lose money until your launch-day data says otherwise. Commit ~$275 to AI directories now, keep ~$700 for tests that only run if your numbers come in better, and hold the rest.

## Inputs
- **Product / type / stage:** AI meeting notetaker, launching (product exists)
- **Launch date:** Wednesday 9 December 2026, Product Hunt (organic)
- **Budget:** ~$3,000 total. Assumed hard cap $3,000, can be spent over Dec–Jan
- **Goal (primary metric):** paying customers (assumed). Signups only count if they convert or stay cheap
- **Price & model:** *not given*. Assumed $15/month paid plan plus a free tier or trial
- **Unit cost:** ~$2 API cost per active user per month (given). Applies to free users too
- **Signup → customer rate (assumed):** 4% (range 3–6%)
- **Value per customer (assumed):** ~$100 ($13/month margin × ~8 months)
- **Free channels already planned:** Product Hunt launch on 9 Dec (assumed: maker comment, own audience, email list, communities). Use the `launch-free-platforms` skill for that side.

## Positioning & readiness
- **Alternatives the audience already uses:** Otter, Fireflies, Fathom (generous free plan), tl;dv, Granola, and the AI notes now bundled into Zoom (AI Companion), Google Meet (Gemini) and Microsoft Teams (Copilot). Many buyers already have "good enough" notes for free inside their meeting tool.
- **Angle where we win:** `[fill in: the one thing you do that bundled Zoom/Meet/Teams notes and Fathom's free plan don't — e.g. a workflow, integration, privacy stance, language support or output format]`. Every piece of copy leads with this. If you can't name it, fix that before spending on reach. Paid traffic will compare you to free.
- **Demand proven?** Unknown. If you have no paying users yet, PH launch day is your validation: watch signup → activation → paid before scaling any spend.
- **Destination ready?** Check before 9 Dec: the landing page shows price and free-tier limits, the first meeting recorded and summarised within minutes of signup, and social proof is visible (beta quotes, PH badge once live).
- **Calendar notes:** 9–18 Dec is the usable window. 21 Dec – 3 Jan is a dead zone for a work tool (no meetings, so no product usage). The week of 11 Jan 2027 is the next strong moment: everyone is back in meetings and in "new year, new tools" mode. Newsletter slots usually book weeks ahead, so a January slot needs booking in December.

## What a signup is worth
Each signup is worth roughly **$2** to you: $100 value per customer × 4% conversion = $4, minus ~$2 of API cost for the free users who never pay.
Target: pay no more than **~$1.20 per signup** (leaves margin). If you cap the free tier hard or price at $20+, this rises to ~$2–6 (see sensitivity in `roi-estimates.md`).
**Stop rule:** pause any placement running above **$3 per signup** after 3 days or 300 clicks, whichever comes first. Scale only what lands at or under ~$1.20.

## Chosen buys
| # | Placement | Date | Cost cap | Est. signups (low–high) | Est. cost/signup | Why |
|---|---|---|---|---|---|---|
| 1 | There's An AI For That — paid/featured listing | live 9 Dec | ≤ $150 `[get quote]` | 10–180 | ~$0.80–15 at $150 | Largest AI directory, and prosumer AI tool buyers browse it. Highest volume per dollar of the options. |
| 2 | Futurepedia **or** Toolify — fast-track/featured (one, not both) | live 9–10 Dec | ≤ $75 `[get quote]` | 4–80 | ~$0.95–19 at $75 | Second AI directory, for timing control and a backlink. Pick whichever quotes cheaper with a launch-week date. |
| 3 | Uneed + Microlaunch skip-the-line | 9–11 Dec | ≤ $50 combined `[get quote]` | 2–32 | ~$1.50–25 | Cheap launch-week presence plus backlinks. Small but low risk. |
| — | **Committed now** | | **≤ $275** | | | |
| 4 | *Conditional:* Reddit ads test (r/productivity, r/sales, r/consulting, r/startups — check each sub's ad eligibility) | 14–18 Dec | $300 | ~3–36 at $300 | $8–100 at base | **Run only if** PH-day data shows signup→paid or trial→paid tracking ≥ 6% *and* you've capped free usage. At base numbers it loses money, which is why it waits for your data. |
| 5 | *Conditional:* one niche productivity/AI newsletter, secondary slot | week of 11 Jan 2027 | ≤ $400 `[get quote]` | depends on media kit | target ≤ $3 | Book in mid-December **only if** the directories hit ≤ $3/signup and the newsletter shares clicks-per-sponsor data at least ~2× its price ÷ $3. |
| — | **Conditional total** | | **$700** | | | |

**Reserve:** ~$2,025 (≈67%). Higher than the usual 20–30% on purpose. At ~$2 per signup there is nothing yet that's proven worth scaling, and unspent budget is not a loss. Release it in January to whatever beat the target, or put it toward the founding-member push.

## Instead of AppSumo now: founding-member plan ($0 platform cost)
- Sell a limited number (e.g. first 100–200) of **annual** founding seats at a launch discount, price-locked for life, directly through Stripe or Lemon Squeezy. Offer it on PH day and for one week after (end it on a stated date).
- Keep normal usage limits (meeting hours/month), so even heavy users cost at most the plan's own cap.
- An annual price of, e.g., ~$99–120 covers $24/year of API cost with room to spare, and you keep 100% minus payment fees.
- This gets you the cash and committed early users you'd want from AppSumo, without forever-costs or cheap positioning.

## If you still want AppSumo later (Q1 2027)
- Measure real API cost per active user for 6–8 weeks first, including the heaviest 10% of users.
- Every tier has a **hard monthly cap** on recorded hours or meetings, and stacking codes raises the cap rather than removing it.
- Price the tiers so net per code covers at least 24 months of capped cost.
- Get current revenue share, refund window and payout timing from AppSumo, then re-run the scenario table in `roi-estimates.md`.
- Plan for 2–4 weeks of heavy support load and keep roadmap promises written and minimal.

## Considered and rejected
| Option | Why not |
|---|---|
| "$300 guaranteed top-5 on Product Hunt" service | A guaranteed rank only works by buying or coordinating votes, which breaks Product Hunt's rules. It's detectable, and the penalty (votes removed, demotion, launch or account removed) lands on your only launch day. Even if it goes undetected, bought votes don't use your product. We won't plan it. Put the effort into getting real users and your own network to show up and comment. |
| AppSumo LTD in Dec 2026 | Per-user API cost makes uncapped lifetime users loss-making after ~4–20 months. Holiday timing. Real costs not measured yet. It anchors you as cheap, and your LTD buyers are exactly the people who'd otherwise subscribe. |
| Product Hunt ads on launch day | Price `[get quote]`. You'd be paying to reach an audience that's already seeing your organic launch. Reconsider in January with real conversion data; the PH ads connector can fetch current formats and pricing then. |
| LinkedIn ads | High cost per click against ~$2 signup value. Only worth it if you sell team plans at much higher value. |
| TLDR / Ben's Bites / The Rundown AI primary slots | Price tier ($$$–$$$$) is far above what ~$2 signups justify, and they'd eat most of the budget in one shot. |
| "Submit to 100+ directories" bundles | No real audience behind most of those sites, and the links are low quality. |
| Paid PR / press-release wire | Rarely moves an early-stage tool. Skip. |

## Needs a quote
| Option | How to get it |
|---|---|
| There's An AI For That | Its submit/advertise page. Ask for a featured slot dated 9 Dec, what it includes (homepage, newsletter, duration) and past listings' click numbers. |
| Futurepedia / Toolify | Submit/pricing pages. Ask for a fast-track that goes live 9–10 Dec and get both prices. |
| Uneed / Microlaunch | Submit pages list the skip-the-line price. Choose the 9 Dec slot. |
| Niche newsletter (Jan) | Search Paved, Passionfroot or beehiiv's ad network for productivity, sales, consulting or remote-work newsletters. Ask for average clicks per sponsor link, audience job titles, and whether past SaaS sponsors rebooked. |
| AppSumo (later) | Partner application. Ask for current revenue share, refund window, payout schedule and how usage caps are shown on the deal page. |

## Dated schedule (paid alongside free)
| Date | Action |
|---|---|
| Thu 3 – Fri 4 Dec | Request quotes (TAAFT, Futurepedia/Toolify, Uneed, Microlaunch). Decide free-tier caps. Set up founding-member checkout and the UTM links below. |
| Mon 7 Dec | Buy the directory slots that came in under their caps, dated 9 Dec. Final landing page check. |
| **Wed 9 Dec** | PH launch (organic). Directory listings go live. Founding-member offer opens. Team stays on support all day. |
| Thu 10 – Fri 11 Dec | Read the numbers: signups, activation (first meeting recorded) and paid per source. |
| Mon 14 Dec | Decision point. If conversion beats ~6% and free usage is capped, run the $300 Reddit test 14–18 Dec. Otherwise skip. If directories hit ≤ $3/signup, book a January newsletter slot. |
| Fri 18 Dec | Paid spend stops for the holidays. Founding-member offer ends (or on a date you choose and state). |
| 21 Dec – 3 Jan | No paid spend (dead zone). |
| Week of 11 Jan 2027 | Newsletter slot runs (if booked). Review reserve. |
| Feb 2027 | Use 6–8 weeks of cost data to decide on a capped AppSumo deal. |

## Assumptions
- $15/month price, ~8-month paid lifetime → ~$100 per customer (not given)
- 4% signup → paid (not given)
- Half of free signups stay active ~2 months → ~$2 API cost per signup (from your $2/user/month)
- Directory visits 50–1,500 per listing; Reddit CPC $0.50–2.00 (base rates, not quotes)
- Goal is paying customers rather than raw signups
- "Next Wednesday" = 9 December 2026
