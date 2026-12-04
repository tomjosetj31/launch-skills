# Paid launch tracking — tidyenv

One row per placement. Fill the right-hand columns after it runs. `<site>` = tidyenv's landing page (or GitHub README link via a redirect that keeps UTMs).

| Placement | Date | Cost | Link (unique UTM) | Promo code | Target $/visit | Target $/waitlist signup | Clicks | Waitlist signups | Customers | Actual $/visit | Actual $/signup | Keep / scale / stop |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DevHunt promoted | Dec 15–18 | $150 cap | `https://<site>/?utm_source=devhunt&utm_medium=paid&utm_campaign=launch` | n/a (free CLI) — waitlist field "where did you hear" | ≤ $2.00 | ≤ $15 (break-even $4.50) | | | | | | |
| Golang Weekly | on/after Dec 15 or week of Jan 5 | $600 cap `[get quote]` | `https://<site>/?utm_source=golangweekly&utm_medium=paid&utm_campaign=launch` | `GOWEEKLY` (waitlist referral code; early-access tag) | ≤ $2.00 | ≤ $15 (break-even $4.50) | | | | | | |
| Reddit ads (runner-up, only if reserve released) | Jan 2027 | $250 cap | `https://<site>/?utm_source=reddit&utm_medium=paid&utm_campaign=launch` | `REDDIT` | ≤ $2.00 | ≤ $15 (break-even $4.50) | | | | | | |
| Validation interviews | Dec 7 – Jan 15 | $400 | n/a | n/a | — | — | Interviews done: | Would pay $15/mo: | | | | |

## Notes
- Also track GitHub stars/clones and release downloads per day around each placement — the CLI has no signup, so UTM visits and waitlist signups undercount.
- Stop rule: pause any placement above $2.00 per visit after 100 clicks or 3 days.
- Count waitlist "where did you hear about us" answers as well as UTMs (forwarded emails lose the UTM).
- Check at T+1, T+7, T+30. Write a 5-line post-mortem per placement.
