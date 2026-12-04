## Short answer: spend about $600 to $900 now, keep at least $1,000 for January, and skip paid ads for launch day

tidyenv is a free CLI and nobody pays you anything yet. So every dollar spent to win a CLI user right now gets you a GitHub star, not revenue. Your launch traffic will mostly come from free channels: Show HN, the Go and DevOps subreddits, and dev newsletters that link to new tools for free. Money is most useful for two things. First, making the tool look trustworthy, which matters a lot for a tool that reads people's secrets. Second, a small, targeted boost to dev audiences after you have some proof the tool works for people.

Your launch is **Tuesday, Dec 15**, 11 days from now. That's a fine launch day, but it's the last good week before the holidays. Traffic drops off from about Dec 20 to Jan 5, and many newsletters take a break. So plan for one strong week, then pick up again in January.

---

## Where I'd put the $2,000

| # | Item | Est. cost | Why |
|---|------|-----------|-----|
| 1 | **Signed, verifiable releases**: Apple Developer Program ($99/yr) to notarize macOS binaries. cosign/Sigstore signing, SLSA provenance via GoReleaser, and a Homebrew tap are free. | ~$100 | A secrets scanner from an unknown author is a trust problem. "Signed, notarized, reproducible builds" is the first thing a careful security engineer looks for, and it also stops macOS Gatekeeper from blocking the binary. Best value per dollar on this list. |
| 2 | **Domain + simple landing/docs page** (tidyenv.dev or similar; host free on Cloudflare Pages or GitHub Pages) with a **"Team dashboard: join the waitlist"** form (free tier of Buttondown, Tally or similar) | ~$15 to $50 | The waitlist is the most important thing you can run at launch. It tells you whether anyone wants the $15/mo product before you build or advertise it. |
| 3 | **One dev newsletter sponsorship, in the week after launch** (Dec 16 to 19, or the first issue in January if Dec is booked). Good fits: Golang Weekly, DevOps Weekly, SRE Weekly, or a security newsletter such as tl;dr sec. | ~$300 to $700 (check current rate cards, slots often sell out weeks ahead) | This is the only paid channel I'd expect to work for you. The readers are exactly the people who commit .env files, and the ad fits in as content. Run one, track it with a UTM link, then decide whether to buy more. |
| 4 | **Small polish budget**: a clean terminal demo (asciinema/VHS are free) and maybe $100 to $200 for a designer on a logo and README header | $0 to $200 | A good README GIF matters more on HN and GitHub than any ad. Do it yourself if you can. |
| 5 | **Reserve** | **~$1,000 to $1,300** | Keep it. Use it in January, either to repeat whichever channel actually brought installs or waitlist signups, or to put an ad in front of teams once the dashboard has a waitlist. |

**Total committed now: about $600 to $900. Kept: about $1,100 to $1,400.**

---

## Being honest: what's a waste for you right now

- **Product Hunt paid promotion or ads.** PH can be worth a free launch for a dev tool, but CLIs rarely do well there, and paid placement is aimed at consumer and SaaS buyers. If you post on PH, do it for free and treat it as a bonus channel.
- **Google Search ads.** People don't search for "env file cleaner." The keywords you'd want, like "secret scanning," are owned by GitGuardian, GitHub, and TruffleHog, and clicks are expensive. You'd pay for clicks with no revenue to make up for it.
- **X/Twitter, LinkedIn and Meta ads.** Developers mostly ignore them, the targeting is poor, and LinkedIn's per-click prices would use up your budget in days.
- **Reddit ads.** Cheaper and better targeted, but r/golang and r/devops readers distrust ads. Posting there yourself as the author, following each sub's self-promo rules, will do better than ads. A $100 test would be OK at most. I wouldn't bother before launch.
- **Big general newsletters (TLDR, Bytes, etc.).** A single placement often costs more than your whole budget, and the audience is too broad.
- **"Launch services," upvote or star sellers, PH/HN promotion groups.** These break HN and PH rules, can get you flagged or banned, and fake stars hurt your credibility with exactly the security-minded people you want. Don't.
- **PR agencies, press releases, swag, conference booths.** Wrong scale and wrong timing for a free CLI in December.
- **Building or advertising the dashboard before the waitlist shows demand.** Zero paying users means you haven't proven anyone wants it yet. Let the waitlist tell you.

---

## The free work that will matter more than the money (next 11 days)

1. **README first:** a one-line pitch, a 10-second GIF, `brew install` / `go install` / curl one-liners, and a clear "what it scans for, what it never sends anywhere" section. Say plainly that it runs fully locally with no telemetry, if that's true.
2. **Ship a GitHub Action and a pre-commit hook.** "Catches secrets before they're committed" is your strongest hook, and both are free ways for the tool to spread inside teams. They also lead naturally into the team dashboard later.
3. **Show HN on Dec 15**, around 8 to 9am US Eastern. Title like "Show HN: tidyenv – clean up .env files and catch committed secrets (Go, OSS)". Stay in the thread all day and answer every comment, especially "how is this different from gitleaks/trufflehog?" Have a calm, honest answer ready (likely: .env hygiene and cleanup plus scanning in one small tool, not a full scanner replacement).
4. **Same week, spread out over the days:** r/golang, r/devops, r/selfhosted if relevant, Lobsters (you need an invite), dev.to/Hashnode write-up ("We found N secrets in .env files in public repos, here's how to catch them"), and free submissions to Golang Weekly, Console.dev, and Changelog News.
5. **Measure** stars, installs (GitHub release downloads / Homebrew analytics), and waitlist signups per channel. These numbers decide what the $1,000+ reserve goes to in January.

**Bottom line:** spend about $100 on trust (signing and notarization), about $50 on a home for the waitlist, and one tightly targeted newsletter sponsorship. Keep the rest until real numbers tell you where it works. Most of what people usually spend launch money on (ads, PH promotion, launch services) wouldn't get you paying customers at this stage.
