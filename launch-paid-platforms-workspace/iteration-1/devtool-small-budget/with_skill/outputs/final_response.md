**Short answer: spend about $600–$800 around launch and hold about $1,200 until the team dashboard exists.** Most of the paid launch options on the market are a waste for a free Go CLI.

**Why so little now.** There's nothing to buy yet, so paid traffic can only buy attention. I assumed $15/mo per team ($180 for the first year) and that 3% of people on a dashboard waitlist end up paying. That makes each waitlist email worth about **$5.40**, so you shouldn't pay more than about $2.50 for one. Every paid option I estimated comes out at **roughly $15–$600 per waitlist email**. None of it pays back before the dashboard ships. So I treated launch spending as an awareness cost and set a ceiling of **$1.50 per visit**. Your free launch on Dec 15 (Show HN, r/golang, Product Hunt without ads, a pull request to awesome-go) will do more than any of this.

**The split ($2,000):**
| | Placement | Cap | When |
|---|---|---|---|
| 1 | One Go newsletter sponsor slot (e.g. Golang Weekly) | $500 | The issue on or right after Dec 15. If that's full, the first issue on or after Jan 5 |
| 2 | DevHunt promoted slot (a launch directory for dev tools only) | $100 | Dec 15–21 |
| 3 | EthicalAds test aimed at Go, DevOps and security sites (optional) | $200 | Dec 15 – Jan 15, only if their minimum spend fits |
| | **Held back** | **$1,200** | January if something clearly works, or better, the day the dashboard launches |

For #1, only book if the price is **at most about $150 per 10,000 subscribers**. Otherwise take the cheaper small text slot, or skip it.

**What's a waste for tidyenv:**
- **Featured slots on general launch directories** (Uneed, Microlaunch, Fazier and similar). Their visitors are mostly other founders, not Go developers.
- **"Submit to 100+ directories" bundles.**
- **Product Hunt ads, LinkedIn ads and X ads.**
- **TLDR and other big newsletters.** One send would eat the whole budget. Maybe later, for the dashboard.
- **AI directories, BetaList, G2/Capterra, AppSumo and press-release wires.**
- **Bought upvotes or GitHub stars.** I won't plan these at all. They break the platforms' rules, they get detected, and on a security tool getting caught would destroy trust.
- **Reddit ads:** not in the first round. A $150 test in January is reasonable if you want one.

**Two things to fix before spending anything:**
- **GitHub doesn't record campaign tags (UTM links).** You can't tell which paid placement sent a visitor if links go straight to the repo. Send paid links to a small landing page with analytics.
- **Add a "Team dashboard: get notified" form.** Give it a hidden field that records where the visitor came from. Without it, paid visitors have nothing to sign up for.

If those won't be ready by Dec 15, move the newsletter buy to January.

**First step, by Thu Dec 4:** email Cooperpress (Golang Weekly) and one or two other Go newsletters. Ask about rates and availability for the issue after Dec 15 and the first one after Jan 5. Ask for subscriber count, open rate and average clicks per sponsor. Also ask DevHunt and EthicalAds for prices. Book by **Mon Dec 8**. Slots this close to launch, before the holidays, go fast.

**Still need quotes:** the Go newsletter(s), DevHunt promoted slot, EthicalAds price per thousand views and minimum spend. I haven't put in any prices, and nothing has been booked or bought.

**When to stop:** pause or don't rebook any placement that costs more than **$1.50 per tracked visit**. For ads, judge after 7 days or about 200 clicks. Once the dashboard is live, switch the limit to **$2.50 per waitlist email**.

The visit and conversion rates are standard starting guesses, not your numbers. Newsletter estimates are per 10,000 subscribers because I don't know list sizes. Re-run the estimates once you have media kits and launch-week data.

Files are in `paid-launch-tidyenv/`:
- `budget-plan.md`: full plan, rejected options, dated schedule
- `roi-estimates.md`
- `copy/`: newsletter, DevHunt and EthicalAds text, all passed the copy checker; the only open item is filling in your install command
- `tracking-sheet.md`: tracking links per placement
