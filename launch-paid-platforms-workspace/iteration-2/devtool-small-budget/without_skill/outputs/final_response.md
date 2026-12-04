Short answer: for a free, open-source Go CLI with no paying users, most of a $2,000 launch budget buys very little. Developers find CLIs through Hacker News, GitHub, Reddit, Go and security communities, and word of mouth. All of those are free. Ads mostly don't work on them. I'd spend about $500–700 before Dec 15 and keep the rest for after launch, when you'll know what actually works.

Some assumptions, since I couldn't ask: you're solo or a very small team, the code works and is on GitHub, you can write your own launch posts, and the main goal right now is adoption (stars, installs, people using it in CI) plus early signs that teams would pay for the dashboard. Prices below are rough ranges from memory. I didn't check them live.

## Where I'd put the money

| Item | Est. cost | Why |
|---|---|---|
| Domain + simple docs/landing site | $15–40 | `tidyenv.dev` or similar. Host it free on GitHub Pages, Cloudflare Pages, Netlify or Vercel. Don't pay for a premium domain. |
| Email on the domain (forwarding is fine) | $0–6/mo | Free forwarding through Cloudflare or your registrar is enough. It lets you list a real contact address for security reports. |
| **Dashboard waitlist + demand check** | $0–20 | Add a "Team dashboard: get early access" form to the README and site (Tally or Buttondown free tiers). Signups are your first real data on the $15/mo plan. |
| **Paid user interviews** | $300–500 | 6–10 calls of 30 minutes with people who run tidyenv on a team, with a $40–50 gift card each, held in the 2–4 weeks after launch. This is the best use of the money: it tells you whether the dashboard is worth building and what goes in it. |
| Demo assets | $0 | Record the terminal GIF yourself with `vhs` (charmbracelet) or asciinema. Paying someone for a CLI demo video isn't worth it. |
| Release and supply-chain hygiene | $0 | GoReleaser, a Homebrew tap, `go install`, checksums, signing with cosign/Sigstore, SBOM. People are reluctant to trust a secrets tool, so signed releases and a "no telemetry, nothing leaves your machine" line in the README help more than any ad. |
| One small newsletter test (optional, **after** launch) | $0–400 | Only if the organic launch gets some traction. Try one niche Go or devsecops newsletter. Many of them, plus curated lists like Console.dev, will cover OSS tools free if you just submit. Ask for their CTR and click numbers before paying. Good slots often book weeks ahead, so a Dec 15 slot is unlikely anyway. |
| **Reserve** | ~$1,100–1,500 | Keep it for whichever channel actually works in January, or for dashboard infra and a Stripe setup once you have waitlist demand. |

## Where the money would be wasted

- **Paid ads (Google, X, Reddit, LinkedIn, Carbon) for a free CLI.** With $2k you'd get some clicks, few installs, and nothing you could learn from. Developers mostly ignore ads, and you have nothing to sell yet, so there's no conversion to measure.
- **Product Hunt "launch services," upvote groups and paid hunters.** They break PH rules, can get you de-ranked, and a CLI isn't PH's best audience anyway. Do a free PH launch if you like, but put most of your energy into Show HN.
- **Big newsletter sponsorships (TLDR-tier).** One placement can cost about the whole budget, and the audience is broad. Not worth it at this stage.
- **Windows code-signing certs (~$200–500/yr) and an Apple Developer account ($99/yr) right now.** Go devs mostly install through `go install`, Homebrew or Scoop, so you don't need these to launch. Revisit if users report SmartScreen or Gatekeeper problems.
- **A paid logo or branding package, swag and stickers.** Too early. A clean wordmark is fine.
- **Building or hosting the dashboard before anyone signs up for it.** Make the waitlist first.
- **A paid "security audit" for credibility.** A real audit costs far more than $2k, and a cheap one carries no weight. Spend your own time on fuzz tests (Go's native fuzzing), a public detection-rules list, and a clear SECURITY.md.

## The free stuff that actually decides the launch

1. **Positioning.** gitleaks, trufflehog, detect-secrets and GitHub push protection already catch committed secrets, and all are free. Lead with what's different: cleaning, deduping and validating `.env` files, and keeping `.env.example` in sync. If the headline is "secret scanner," you'll be compared with gitleaks and lose. If the headline is "fix your messy .env files (and it catches leaked secrets too)," you stand out.
2. **README.** A one-line pitch, a GIF in the first screen, a one-command install, and a "how is this different from gitleaks?" section. Most of your conversions happen here.
3. **A GitHub Action / pre-commit hook.** CI usage is what leads teams to a team dashboard, so ship this by launch if you can.
4. **Launch day, Tue Dec 15.** Post a Show HN in the morning US Eastern time and stay in the thread all day. Then r/golang (follow its self-promo rules), relevant security and devops subreddits, Lobsters if you have an invite, Go Slack/Discord, Bluesky/X/Mastodon, and dev.to. Submit to Golang Weekly, Console.dev and awesome-go (and check awesome-go's quality requirements first). All free.
5. **Timing.** Dec 15 is fine, but traffic drops sharply from about Dec 20 through the new year. Expect a slow second week and plan a follow-up push (a v0.2 post or a write-up) for mid-January. That's another reason to hold your reserve.

## What to watch to decide on the reserve (by ~Jan 20)

- GitHub stars and installs (Homebrew analytics, release downloads), with traffic sources from GitHub Insights
- Dashboard waitlist signups, especially from work email domains
- What interviewees say they'd pay for: shared policies, an org-wide audit trail, Slack alerts, and so on

If you have 50+ waitlist signups and interviews keep raising the same needs, spend the reserve building a minimal paid dashboard and test-charging a handful of teams. If not, the reserve is still there, and you haven't spent it on ads that taught you nothing.

**Bottom line:** spend about $500–700 for now, mostly on user interviews, a domain, and possibly one small newsletter test after launch. Keep about $1,300. The rest of the launch is your time, a sharp README, and showing up in Show HN and Go communities.
