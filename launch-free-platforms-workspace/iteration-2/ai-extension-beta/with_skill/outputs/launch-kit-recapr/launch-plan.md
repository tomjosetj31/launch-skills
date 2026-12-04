# Launch plan: Recapr (public launch Wed 2027-01-20, US Pacific)

## The order, in one line
**BetaList now (Dec 3)** → **Chrome Web Store listing polished and reviewed (mid-Dec)** → **Product Hunt on Jan 20**, with X and the beta email the same day → **Reddit, one sub per day, Jan 21–26** → **AI/launch directories Jan 21–29** → **Indie Hackers + X retrospective Jan 27** → **ask for Chrome Web Store reviews from Feb 3**

## Chosen platforms and why

| # | Platform | Role | Why it fits Recapr |
|---|---|---|---|
| 1 | **Chrome Web Store** | The product's home. Every other channel sends people here. | Installs, ratings and the listing's first lines decide whether visitors convert, and CWS search keeps sending traffic after launch week. Review can take days, so finish it in December. |
| 2 | **BetaList** | Pre-launch early adopters | You're still in private beta and haven't launched anywhere, so you're eligible *now* and won't be after Jan 20. The free queue can take weeks to months, so submit today. |
| 3 | **Product Hunt** | The launch-day spike (Jan 20) | AI tools and Chrome extensions are core PH categories, and you get a badge and backlinks. Caveat: this exact category has launched many times (see brief), so the differentiator decides whether you get Featured. |
| 4 | **X** | Amplification on launch day + build-in-public | A 30–45 s demo video is the asset. It's useful even with a small following because extension demos are visual. |
| 5 | **Reddit** (3 subs, separate days) | Where the users are | r/SideProject (story), r/chrome_extensions (category), and one niche sub where heavy YouTube learners are (r/productivity *or* r/GetStudying, whichever's self-promo rules allow it). |
| 6 | **Directories (Tier 3)** | Long-tail SEO + steady installs | AI directories send real search traffic for "YouTube summarizer". Uneed, Fazier and SaaSHub also accept extensions. All free paths. |
| 7 | **Indie Hackers** | T+7 retrospective only | Cheap to do and gives credibility. A two-person team building a $6 tool is exactly what IH readers want numbers on. |
| — | **Email to 150 beta users** | Day-one comments, reviews, quotes | Your only warm audience. Use it for feedback and honest reviews, never to ask for upvotes. |

## Skipped (and why)
- **Hacker News (Show HN):** HN readers tend to dismiss "AI summary of YouTube" as a thin wrapper, and the format only works if there's a technically interesting story to tell. Skip unless you have one (e.g. how you handle 3-hour transcripts, cost per summary, local/on-device processing). If you do, post it on a separate day **after** Jan 26, never on PH day.
- **LinkedIn:** extensions aimed at individual learners don't get far on LinkedIn, and a 2-person team can't cover another channel. Optional: one founder post on launch day reusing the X story.
- **Peerlist Launchpad:** week-long cycle with a developer audience, a weak fit for a consumer YouTube tool. Optional later (February) if you want an extra badge.
- **Edge Add-ons:** optional. It's a near-zero-effort port with its own free review queue, but it isn't core. Submit in December only if the build ports cleanly.
- **Firefox/Safari:** not built (assumed). Skip.
- **Paid fast-tracks:** BetaList expedite and AI-directory featured placements exist, but they're out of scope here (use the launch-paid-platforms skill if you get a budget).

## Why this order
- **BetaList has to come before Product Hunt.** It only takes not-yet-launched products, and the free queue is slow. If it's not live by ~Jan 13, decide whether to pay to expedite or drop it.
- **The Chrome Web Store has to be done before anything links to it.** A rejection on Jan 18 would kill the launch. Submit the final listing by Dec 14 so there's slack for a rejection plus resubmission before the holidays.
- **One high-attention post per day.** With 2 people, one founder can't answer PH comments *and* Reddit threads properly at the same time. PH gets Jan 20 to itself, and each Reddit post gets its own day after.
- **Dec 21–Jan 3 is dead time** for launches (holidays). Use it for the demo video, gallery and drafts.
- **Wednesday PH:** mid-week brings the most traffic and the most competition. That suits an installs goal. If the badge matters more, a weekend is easier to rank on (Tue/Thu are no easier than Wed). Keep Jan 20 unless a big AI launch lands that day; if one does, move to Thu Jan 21 and shift everything by a day.

## Timeline (all dates real; Pacific time)

| Date | T | Platform / area | Action | Owner | Done |
|---|---|---|---|---|---|
| Thu Dec 3 | T-48 | BetaList | Submit (free queue) with landing page + beta signup. Draft in `drafts/betalist.md` | A | ☐ |
| Thu Dec 3 | T-48 | Beta users | Email the 150: ask for one sentence on why they use it + permission to quote | B | ☐ |
| Fri Dec 4 | T-47 | Analytics | UTM links per channel; install → first-summary funnel tracked | B | ☐ |
| Mon Dec 7 | T-44 | Positioning | Pick the one true differentiator from beta answers; fill `[placeholders]` in the brief | A+B | ☐ |
| Dec 7–11 | T-44 | Reddit | Both founders start genuinely participating in target subs (comments, help), with no links | A+B | ☐ |
| Dec 7–11 | T-44 | Chrome Web Store | Rewrite listing (`drafts/chromewebstore.md`), privacy tab, permission justifications, 1280×800 screenshots, promo tiles | A | ☐ |
| Mon Dec 14 | T-37 | Chrome Web Store | **Submit final launch build + listing for review** (keep visibility unlisted) | A | ☐ |
| Mon Dec 14 | T-37 | Edge (optional) | Submit to Edge Add-ons | B | ☐ |
| Dec 14–18 | T-37 | Assets | Demo video (30–60 s), PH gallery 1270×760 ×4–5, 240×240 thumbnail/GIF | A | ☐ |
| Dec 21–Jan 3 | — | Holidays | Light week. Fix review issues if any; finish drafts | — | ☐ |
| Mon Jan 4 | T-16 | Copy | Fill all placeholders, re-run `check_drafts.py`, both founders proofread | A+B | ☐ |
| Tue Jan 5 | T-15 | Directories | Prep the reusable directory pack (`drafts/directories.md`) | B | ☐ |
| Wed Jan 6 | T-14 | Pro tier | Decide: Pro live on Jan 20 or "coming soon"? Update copy accordingly | A+B | ☐ |
| Mon Jan 11 | T-9 | Product Hunt | Create the launch, upload assets, add both makers, **schedule for Wed Jan 20 00:01 PT** | A | ☐ |
| Tue Jan 12 | T-8 | X | Teaser post ("launching next Wednesday") + demo clip | A | ☐ |
| Wed Jan 13 | T-7 | BetaList | If not live yet: decide whether to pay to expedite or drop it | A | ☐ |
| Fri Jan 15 | T-5 | Email | Tell beta users the date and what's changing (Pro? limits?) | B | ☐ |
| Mon Jan 18 | T-2 | Chrome Web Store | **Switch listing to Public** and confirm it appears in CWS search. Check whether the visibility change goes through review; if it does, do this on Jan 14 instead | A | ☐ |
| Tue Jan 19 | T-1 | QA | All links + UTMs, fresh-profile install, signup/upgrade flow, support inbox, block calendars | A+B | ☐ |
| **Wed Jan 20 00:01** | **T-0** | **Product Hunt** | Live → post maker comment immediately | A | ☐ |
| Wed Jan 20 ~06:30 | T-0 | X | Launch thread with video, link in reply | A | ☐ |
| Wed Jan 20 ~07:00 | T-0 | Email | "We're live. Feedback welcome" to beta users (no vote asks) | B | ☐ |
| Wed Jan 20 all day | T-0 | All | A answers every PH comment; B handles support/bugs and X replies | A+B | ☐ |
| Thu Jan 21 ~08:00 | T+1 | Reddit | r/SideProject story post; stay 3 h | B | ☐ |
| Thu Jan 21 | T+1 | Product Hunt | Thank-you post, add badge to site, record metrics | A | ☐ |
| Fri Jan 22 ~08:00 | T+2 | Reddit | r/chrome_extensions post (check promo rules) | A | ☐ |
| Tue Jan 26 ~08:00 | T+6 | Reddit | Niche sub (r/productivity or r/GetStudying), value-first, per its rules | B | ☐ |
| Jan 21–29 | T+1→T+9 | Directories | Submit to the directories in `checklist.md` (2–3/day) | B | ☐ |
| Wed Jan 27 | T+7 | Indie Hackers + X | Retrospective with real numbers | A | ☐ |
| Wed Feb 3 | T+14 | Chrome Web Store | Ask engaged users for an honest CWS review (no incentives) | B | ☐ |
| Feb | T+30 | Optional | Show HN (if technical angle), Peerlist, Pro launch post | — | ☐ |

## Launch-day split for a 2-person team
- **[Founder A]:** awake at 00:01 PT to post the maker comment; answers PH comments for the first 3 hours, sleeps, then covers PH again 06:00–18:00. Posts the X thread.
- **[Founder B]:** monitors errors, AI costs and rate limits (a PH spike can be 10× your normal daily load; set a spend cap), handles support email, replies on X, and steps in on PH while A sleeps.
