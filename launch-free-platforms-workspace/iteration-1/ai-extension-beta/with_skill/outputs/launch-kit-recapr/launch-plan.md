# Launch plan: Recapr (launch day: Wednesday 20 January 2027, Product Hunt at 00:01 PT)

## The short version

With two people, run **one big day and a measured second wave**, not eight platforms at once:

1. **Now to mid-December: start the slow queues.** Submit to BetaList, get the final Chrome Web Store listing approved, recruit a few more testers. The beta is your only pre-launch window: BetaList and similar "pre-launch" sites won't accept you once you're on Product Hunt.
2. **Mid-January: go public quietly on the Chrome Web Store** (Tue 12 Jan). Beta users can then leave real reviews before the big day, and no store review can block launch day.
3. **Wed 20 Jan: Product Hunt** is the spike, with X and an email to the beta users in support.
4. **21–28 Jan: second wave.** Spread Reddit posts across days, with Show HN as an optional extra on its own day.
5. **From 25 Jan: long tail.** AI directories and an Indie Hackers retrospective with real numbers.

## Platforms chosen, and why

| # | Platform | Role | Date | Why it fits Recapr |
|---|---|---|---|---|
| 1 | **Chrome Web Store** (Tier 2) | Distribution and search, the product itself | Listing approved by ~18 Dec; public 12 Jan | Every other channel ends here. Store search ("youtube summary") is the longest-lasting source of installs, and ratings at launch drive conversion. |
| 2 | **BetaList** | Pre-launch early adopters | Submit **3–4 Dec** (free queue) | You're still in beta, so you qualify now and won't after Product Hunt. Its free queue takes weeks to months, so submitting today is the only way it lands before 20 Jan without paying. |
| 3 | **r/alphaandbetausers** | Recruit testers, start a Reddit history | Tue 8 Dec | Gives you more feedback before launch and gives the account a real post history before the launch posts in January. |
| 4 | **Product Hunt** | Launch-day spike, badge, backlinks | **Wed 20 Jan, 00:01 PT** | Core platform for both browser extensions and AI tools. It's crowded for YouTube summarizers, so the angle (verifiable answers) and gallery quality decide whether you get Featured. |
| 5 | **X** | Amplifier, demo video | Teaser 13 Jan; launch thread 20 Jan; numbers 27 Jan | A visual demo (click a timestamp, the video jumps) is exactly what does well on X. Your audience is small, so treat it as support for Product Hunt, not a primary channel. |
| 6 | **Email to the 150 beta users** | Your warmest audience | 12 Jan (reviews), 15 Jan (date), 20 Jan (live) | They're the people who'll write honest, specific Product Hunt comments and Chrome Web Store reviews. Ask for feedback and reviews, **never upvotes**. |
| 7 | **Reddit: r/chrome_extensions** | Tailored launch post | Thu 21 Jan | Builder audience; lead with lessons from building an extension. |
| 8 | **Reddit: r/SideProject** | Story post | Fri 22 Jan | Story-led "I built this because…" format, with a pricing question to start discussion. |
| 9 | **Hacker News (Show HN)**, *optional* | Credibility, sceptical feedback | Tue 26 Jan, 7–9am ET | ◐ for browser extensions. Worth it **only if** someone can try it without much friction (or you link a demo video), and you're ready to discuss the retrieval/citation approach and privacy openly. Skip if you're tired after the first week; nothing else depends on it. |
| 10 | **Reddit: r/GetStudying or r/studytips** | Value-first niche post | Thu 28 Jan | Students are a natural core segment. A genuinely useful study routine with a disclosure line converts better and survives mod review. Check the sub's self-promo rules first; some ban tool links entirely. |
| 11 | **AI directories + long tail** (Tier 3) | SEO, slow trickle | 25 Jan → mid-Feb | You're an AI tool and an extension. Pick the 5–6 that matter (see checklist), not 50. |
| 12 | **Indie Hackers** | Retrospective with numbers | Thu 28 Jan | Cheap to do, earns credibility with makers, and the UTM data makes it real. |

## Platforms skipped, and why

- **LinkedIn:** a poor fit for a consumer YouTube tool. Founders can reshare the launch personally if they have a network there, but it's not in the plan and has no draft.
- **Peerlist Launchpad:** ◐ for extensions. A week-long cycle on top of everything else is too much for two people in launch week. Revisit in February if you want a second bump.
- **Firefox / Safari stores:** Safari needs Xcode packaging and App Store review, and Firefox needs a port. Not worth it before launch. **Edge Add-ons** is cheap, since Chrome extensions usually port as-is, so it's in the checklist as optional.
- **Review sites (G2 etc.):** B2B-oriented; not relevant.
- **Paid directory fast-tracks and newsletter sponsorships:** hold off until you know your Pro conversion rate. Free submissions only for now (one optional paid AI directory is flagged in the checklist).
- **Mass "submit to 100 directories":** low-quality backlinks and noise. Five good AI directories plus SaaSHub/AlternativeTo (for "Eightify alternatives"-style searches) is enough.

## Key sequencing decisions

- **Chrome Web Store public on 12 Jan, not on launch day.** Store reviews for AI extensions that touch page content can take days, and the holidays (21 Dec – 3 Jan) slow everything down. Get the final build and listing approved before the holidays, go public a week early, and have beta users leave honest reviews. Launch day then has zero store risk. (Check whether changing visibility from unlisted to public triggers a fresh review on the current dashboard. If it does, do it on 11 Jan to leave buffer.)
- **Nothing important during 21 Dec – 3 Jan.** Use the holiday for the demo video and gallery, not for posting.
- **Product Hunt on a Wednesday:** this is your requested date and a high-traffic day, but also the most competitive. If being Featured or a top-5 badge matters more to you than raw traffic, a Monday (25 Jan) or weekend launch is easier to rank on. I kept 20 Jan. Avoid Mon 18 Jan: it's MLK Day in the US and the prep day would fall on a weekend.
- **Reddit and HN never share a day, and neither shares Product Hunt's day.** Each needs hours of replies, and you only have two people.
- **Each post is rewritten per sub.** Reddit's spam filter catches near-duplicates.
- **Distinct UTM per platform** (`?utm_source=producthunt&utm_medium=launch`, etc.), so the 27–28 Jan retrospective has real numbers.
- **If anything big drops on 20 Jan** (a major AI model launch, or Google shipping "chat with video" broadly in YouTube), consider moving Product Hunt a week to Wed 27 Jan. The plan just shifts.

## Timeline

| Date | T | Platform / area | Action | Owner | Done |
|---|---|---|---|---|---|
| Thu 3 Dec | T-48 | Positioning | Confirm the differentiator and the assumptions in `launch-brief.md` | Both | ☐ |
| Thu 3 – Fri 4 Dec | T-47 | BetaList | Submit (free queue). Needs a public landing page with a signup/request-access form | A | ☐ |
| Thu 3 Dec → | T-48 → | Reddit | Both founders start genuinely participating in r/chrome_extensions, r/SideProject, r/GetStudying (comments, no links) | Both | ☐ |
| Mon 7 Dec | T-44 | Beta users | Survey: what they use it for, permission to quote, would they pay $6. Collect 3–5 testimonials | B | ☐ |
| Tue 8 Dec | T-43 | Reddit | r/alphaandbetausers recruitment post | A | ☐ |
| by Fri 11 Dec | T-40 | Landing page | Live with install CTA, analytics, privacy policy, UTM handling, Pro pricing section | B | ☐ |
| Mon 14 Dec | T-37 | Chrome Web Store | Submit final build + full listing (name, summary, description, screenshots, promo tiles, privacy tab, permission justification). Keep visibility unlisted | B | ☐ |
| Mon 14 Dec | T-37 | Edge Add-ons (optional) | Submit the same build | B | ☐ |
| Fri 18 Dec | T-33 | Chrome Web Store | Check the review. If rejected, fix and resubmit **before** the holidays | B | ☐ |
| Mon 21 Dec | T-30 | BetaList | No date yet? Decide: pay to expedite (check current price) or drop it. It must go live **before** 20 Jan or not at all | A | ☐ |
| 21 Dec – 3 Jan | T-30→T-17 | Assets (low intensity) | Record the demo video; make 4–5 gallery images (1270×760); write alt text | Both | ☐ |
| Mon 4 Jan | T-16 | Billing | Pro checkout and `PH50` code working end to end (if not ready by 15 Jan, switch copy to "Pro coming soon") | B | ☐ |
| Wed 6 Jan | T-14 | Copy | Fill all `[X]`/`[N]` placeholders; re-run `check_drafts.py`; final read of every draft | A | ☐ |
| Thu 7 Jan | T-13 | Product Hunt | Create the launch draft, add both makers, upload assets, schedule for **Wed 20 Jan 00:01 PT**; preview on mobile | A | ☐ |
| Mon 11 – Tue 12 Jan | T-9/-8 | Chrome Web Store | Switch listing to **Public** | B | ☐ |
| Tue 12 Jan | T-8 | Email (beta) | "We're public on the Chrome Web Store. If Recapr's been useful, an honest review would help a lot." No incentive attached (store policy) | A | ☐ |
| Wed 13 Jan | T-7 | X | Teaser post + 30 s demo | A | ☐ |
| Fri 15 Jan | T-5 | Email (beta) | "Launching Wed 20 Jan on Product Hunt. We'd love your honest comments on the day" + the beta users' Pro gift | A | ☐ |
| Tue 19 Jan | T-1 | QA | Test every link + UTM; install flow on a clean Chrome profile; sign-in; Pro checkout; `PH50`; support inbox; server/API quota headroom for 10× usual load; set a hard daily cap on AI spend | B | ☐ |
| Tue 19 Jan | T-1 | Calendar | Block 20 Jan entirely for both founders; agree on shifts (A: 00:00–10:00 PT, B: 06:00–18:00 PT, both after) | Both | ☐ |
| **Wed 20 Jan 00:01 PT** | **T-0** | **Product Hunt** | Live. Post the maker comment immediately | A | ☐ |
| Wed 20 Jan ~06:00 PT | T-0 | X | Launch post + video; link in reply; then thread later in the morning (~09:00 PT) | B | ☐ |
| Wed 20 Jan ~07:00 PT | T-0 | Email (beta) | "We're live." Feedback, not votes | A | ☐ |
| Wed 20 Jan all day | T-0 | All | Reply to every Product Hunt comment within the hour; fix bugs live; log feedback | Both | ☐ |
| Thu 21 Jan ~08:00 ET | T+1 | Reddit | r/chrome_extensions post; stay 3–4 h for replies | B | ☐ |
| Thu 21 Jan | T+1 | Product Hunt | Thank-you post on X; add the badge to the site if earned; record day-one metrics | A | ☐ |
| Fri 22 Jan ~08:00 ET | T+2 | Reddit | r/SideProject post | A | ☐ |
| Mon 25 Jan | T+5 | Tier 3 | AI directory submissions batch 1 (see checklist) | B | ☐ |
| Tue 26 Jan 07:00–09:00 ET | T+6 | Hacker News (optional) | Show HN + first comment straight away; Founder A online for 4 h | A | ☐ |
| Wed 27 Jan | T+7 | X | One-week numbers post | A | ☐ |
| Thu 28 Jan | T+8 | Reddit | r/GetStudying (or r/studytips) value-first post | B | ☐ |
| Thu 28 Jan | T+8 | Indie Hackers | Retrospective with the UTM table filled in | A | ☐ |
| 1–12 Feb | T+12→ | Tier 3 | Directory batch 2; newsletter submissions | B | ☐ |
| Wed 3 Feb | T+14 | Reviews | Ask new active users (in-app, after their 5th video) for an honest store review | B | ☐ |
