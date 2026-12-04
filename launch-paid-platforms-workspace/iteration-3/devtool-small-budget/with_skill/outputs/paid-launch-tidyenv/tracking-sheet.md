# Paid launch tracking — tidyenv

Send paid traffic to the **landing page**, not straight to GitHub. GitHub drops UTM parameters, so you couldn't tell which placement sent whom. The landing page needs the install command, a GitHub link and the dashboard waitlist form (price shown). Store the UTM with each waitlist signup.

Base URL placeholder: `https://[tidyenv-site]/`

| Placement | Date | Cost | Link (unique UTM) | Promo code | Target $/signup | Clicks | Signups (waitlist) | Installs/stars (est.) | Actual $/visit | Actual $/signup | Keep / scale / stop |
|---|---|---|---|---|---|---|---|---|---|---|---|
| User interviews (validation) | Dec 7 – Jan 15 | $300 ($50 × 6) | n/a: recruit from waitlist + launch threads | n/a | n/a: goal is 6 calls | | | | | | |
| DevHunt promoted slot | Dec 15 | [get quote] (cap $100 with Uneed) | `https://[tidyenv-site]/?utm_source=devhunt&utm_medium=paid&utm_campaign=launch` | DEVHUNT (waitlist "how did you hear" option) | ≤ $5 | | | | | | |
| Uneed skip-the-line | Dec 15 | [get quote] | `https://[tidyenv-site]/?utm_source=uneed&utm_medium=paid&utm_campaign=launch` | UNEED | ≤ $5 | | | | | | |
| Reddit promoted post (r/golang, r/devops) — only if organic post lands well | Dec 15–18 | $150 max ($40/day) | `https://[tidyenv-site]/?utm_source=reddit&utm_medium=paid&utm_campaign=launch` | REDDIT | ≤ $5 (stop > $20) | | | | | | |
| Golang Weekly sponsor slot | launch-week issue, else first Jan issue | [get quote] (cap $600) | `https://[tidyenv-site]/?utm_source=golangweekly&utm_medium=paid&utm_campaign=launch` | GOLANGWEEKLY | ≤ $5 (stop > $20) | | | | | | |
| Reserve | Jan 5–22 only, if rules met | $850 | new UTM per buy | | ≤ $5 | | | | | | |

## Notes
- No discount codes exist yet because there's nothing to buy. Instead, put a "where did you hear about us?" dropdown on the waitlist form with the codes above. It catches forwarded emails that lose the UTM.
- GitHub traffic (Insights → Traffic → Referring sites) gives a rough cross-check for each source.
- Check at T+1, T+7 and T+30. Write a 5-line post-mortem per placement: expected, actual, buy again?
- **Stop rule:** pause or don't rebook anything costing more than **$1.50 per landing visit** or **$20 per waitlist signup** after 300 clicks or 3 days (newsletters run once, so for them the rule means don't rebook).
