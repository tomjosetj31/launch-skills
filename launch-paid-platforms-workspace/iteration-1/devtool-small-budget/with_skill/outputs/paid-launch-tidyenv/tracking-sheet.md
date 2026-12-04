# Paid launch tracking: tidyenv

One row per placement. Fill the right-hand columns after it runs. "Signups" = dashboard waitlist emails. Also log installs or stars you can attribute, as reach signals.

**Important:** GitHub repo traffic doesn't record UTM parameters. Send paid links to `[tidyenv site]` (with analytics), not straight to github.com, and give the waitlist form a hidden `source` field filled from `utm_source`. There's nothing to buy, so there are no promo codes. Use a short memorable path per placement as backup attribution (e.g. `[tidyenv site]/go`), because forwarded newsletters lose UTMs.

| Placement | Date | Cost | Link (unique UTM) | Backup path | Target $/visit | Target $/waitlist signup | Clicks | Waitlist signups | Installs/stars (attributable) | Actual $/visit | Keep / scale / stop |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Go newsletter (Golang Weekly or other) | Dec 15–17 or Jan 5+ | ≤ $500 `[get quote]` | `https://[tidyenv site]/?utm_source=golangweekly&utm_medium=paid&utm_campaign=launch` | `/go` | ≤ $1.50 | (≤ $2.50 once dashboard exists) | | | | | |
| DevHunt promoted | Dec 15–21 | ≤ $100 `[get quote]` | `https://[tidyenv site]/?utm_source=devhunt&utm_medium=paid&utm_campaign=launch` | `/devhunt` | ≤ $1.50 | | | | | | |
| EthicalAds test (optional) | Dec 15 – Jan 15 | ≤ $200 `[get quote]` | `https://[tidyenv site]/?utm_source=ethicalads&utm_medium=paid&utm_campaign=launch` | n/a | ≤ $1.50 | | | | | | |
| *Reserve* | Jan / dashboard launch | $1,200 held | n/a | | | ≤ $2.50 | | | | | |

## Free-channel rows for comparison (no cost, same UTMs)
| Channel | Link |
|---|---|
| Show HN | `?utm_source=hackernews&utm_medium=organic&utm_campaign=launch` |
| r/golang | `?utm_source=reddit_golang&utm_medium=organic&utm_campaign=launch` |
| Product Hunt (organic) | `?utm_source=producthunt&utm_medium=organic&utm_campaign=launch` |

## Notes
- Check at T+1 (Dec 16), T+7 (Dec 22), T+30 (Jan 14).
- Write a 5-line post-mortem per placement: expected, actual, $/visit, waitlist signups, buy again?
- Compare paid $/visit with the free channels. If Show HN or r/golang sent 10× the traffic for $0, that tells you where the next effort should go.
