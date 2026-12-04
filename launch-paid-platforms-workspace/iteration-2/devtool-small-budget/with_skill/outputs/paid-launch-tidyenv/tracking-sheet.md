# Paid launch tracking: tidyenv

One row per placement. Fill in the right-hand columns after it runs. "Signups" = dashboard waitlist emails (the business metric). Track GitHub visits and stars separately as the reach metric.

| Placement | Date | Cost | Link (unique UTM) | Promo/ref code | Target $/signup | Clicks | Waitlist signups | Stars/installs (approx) | Actual $/signup | Keep / scale / stop |
|---|---|---|---|---|---|---|---|---|---|---|
| Paid interviews (8) | 5–22 Jan | $400 | n/a | n/a | n/a: track "would pay $15/mo" count | | | | | |
| Newsletter classified test | 14–18 Dec or wk of 11 Jan | ≤$250 | `https://[landing]/?utm_source=nl-[name]-classified&utm_medium=paid&utm_campaign=launch` | ref=NL1 on waitlist form | ≤$15 | | | | | |
| DevHunt promoted | 15–18 Dec | ≤$100 | `https://[landing]/?utm_source=devhunt&utm_medium=paid&utm_campaign=launch` | ref=DH | ≤$15 | | | | | |
| (HELD) Newsletter primary | Jan | ≤$600 | `https://[landing]/?utm_source=nl-[name]-primary&utm_medium=paid&utm_campaign=launch` | ref=NL2 | ≤$15 | | | | | |
| (HELD) Reddit ads | Jan | $200 | `https://[landing]/?utm_source=reddit-ads&utm_medium=paid&utm_campaign=launch` | ref=RD | ≤$15 | | | | | |
| Free channels (baseline) | 15 Dec | $0 | `?utm_source=hn` / `reddit-organic` / `ph-organic` | | n/a | | | | | |

## Notes
- **GitHub doesn't keep UTMs**, so a paid link straight to the repo is untrackable. Send paid traffic to a small landing/waitlist page you control (or a redirect that logs the source), then on to the repo.
- Since the CLI is free, there's no promo code to redeem. Use a hidden `ref` field on the waitlist form instead, plus a "how did you hear about us?" question.
- Compare paid against the free baseline. If Show HN brings 20× the waitlist signups for $0, that's the answer.
- Check at T+1, T+7 and T+30. Write a 5-line post-mortem per placement.
- Stop rule: no re-buy, and pause, any placement above $15/waitlist signup or $2/visit once it has 100+ clicks, or 7 days after a one-off slot runs.
