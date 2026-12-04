## Short version

Most of the $2,000 shouldn't be spent before launch. tidyenv is a free Go CLI with nothing to buy yet. Your best launch channels (Show HN, r/golang, Lobsters, awesome-go, Go and DevOps newsletters) cost nothing. Paid placements can help, but only a little. I'd spend about **$1,100**, keep about **$900** in reserve, and judge every dollar by GitHub stars plus sign-ups to a team-dashboard waitlist.

Timing: launch day, **Tuesday Dec 15**, is fine. Developer attention falls off quickly after about Dec 18, so don't pay for anything that runs between Dec 21 and Jan 1.

---

## Before spending anything (this week, $0)

1. **README that sells in 10 seconds.** A one-line pitch, a 15-second GIF or asciinema of tidyenv catching a committed secret, and `brew install` / `go install` instructions above the fold.
2. **An honest comparison** with gitleaks, trufflehog and dotenv-linter. HN and r/golang will ask "why not gitleaks?" in the first comment. Your answer is that tidyenv cleans .env files *and* catches secrets, so say exactly that.
3. **A landing page with a waitlist for the $15/mo team dashboard.** With zero paying users, waitlist sign-ups are the only signal of whether the paid product has demand. Without them, any money you spend can't be measured.
4. **UTM-tag every link** you pay for. GitHub's traffic tab shows referrers for 14 days, so screenshot it.

## Launch-day free channels (Dec 15, $0)

- **Show HN**, posted around 8–9am US Eastern, with you in the comments all day.
- **r/golang** (a "I built…" post with source; read the self-promo rules first) and **r/devops**.
- **Lobsters** (only if you or a friend has an account; don't ask for invites just for this).
- A **PR to awesome-go**, plus submissions to Golang Weekly's editorial links (free).
- **Product Hunt organic launch.** It's free and fine to do, but expect modest results: PH's audience isn't mainly Go CLI users.

On a good day these will beat everything below combined.

## Where the money goes

| Item | Spend | What you can realistically expect |
|---|---|---|
| One sponsored slot in a Go- or DevOps-focused newsletter (e.g. Golang Weekly or a similar DevOps/security weekly) | up to ~$800 | ~150–400 clicks, roughly 15–50 stars, a handful of waitlist sign-ups |
| Reddit ads test targeting r/golang, r/devops, r/netsec-type audiences (~$20/day) | ~$300 | ~100–300 clicks at an estimated $1–3 CPC, roughly 5–25 stars |
| Domain and landing page hosting | ~$25 | Needed for the waitlist |
| **Reserve** | **~$875** | See below |
| **Total spent at launch** | **~$1,125** | **~250–700 paid visits, roughly 20–75 stars, a few to ~20 waitlist sign-ups** |

These numbers are estimates, not quotes. Check the newsletter's current rate card before you book.

**Newsletter notes:** Book now. Slots for the week of Dec 14 may already be gone. If they are, take an **early-to-mid January** slot rather than a late-December one. A January slot is also a good "second wave" after the launch-day spike. Lead the ad with the secret-catching angle ("catches the AWS key you just committed"), not the .env tidying. Fear of leaked secrets gets clicks; formatting doesn't.

**Reddit test notes:** Set a kill rule. If you've spent $100 and the click-through rate is under about 0.3%, or there are zero new stars from the UTM link, stop and move the rest to the reserve.

**The reserve (~$875):** Spend it once you know something. Either repeat whichever paid channel actually produced stars and waitlist sign-ups, or hold it until the team dashboard has a beta. Paid acquisition makes much more sense when a click can turn into $15/mo.

## Honestly, these would be a waste of money

- **Upvote or "launch support" services for Product Hunt / HN.** They break both sites' rules and can get your launch flagged or your account banned. Never.
- **Product Hunt paid promotion.** Wrong audience for a Go CLI, and it doesn't fix a weak organic launch.
- **Google Search ads.** Almost nobody searches "env file cleaner". On "secret scanner" you'd be bidding against funded security companies for expensive clicks that turn into a free install.
- **LinkedIn and X ads.** Developer clicks are expensive, and these platforms target developers poorly for a CLI.
- **Big general dev newsletters.** A single slot in the largest ones usually costs more than your whole budget.
- **Press release distribution, "submit to 100 directories" bundles, AppSumo.** No press will pick it up, directory backlinks don't matter yet, and AppSumo needs a paid product you don't have.
- **Paid YouTube or influencer posts.** Anyone with a real developer audience costs more than $2k. Small accounts rarely move the needle.

## What success looks like by Jan 15

Track stars, installs (Homebrew analytics or release download counts) and waitlist sign-ups by source. If you have **50+ waitlist sign-ups**, the $15/mo dashboard is worth building and the reserve should go toward it. If waitlist sign-ups are in single digits while stars are healthy, people like the free tool but haven't shown they'd pay, and that's worth knowing before you spend more.
