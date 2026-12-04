# Recapr public launch plan

Target: public launch week of **Mon Jan 18 – Fri Jan 29, 2027**, with **Product Hunt on Wed Jan 20**.
Prepared Dec 3, 2026. Team: 2 people. Starting point: about 150 private beta users, no public presence yet.

## Assumptions (change these and parts of the plan change)

- Recapr is already on the Chrome Web Store as unlisted or private, or can be submitted there. If it isn't submitted yet, do that this week. Review for extensions that request broad host permissions can take anywhere from a few days to a few weeks.
- Core features: a one-click summary of any YouTube video with captions, timestamped key points, and chat with the transcript. Anything in the copy marked `[like this]` is a placeholder for a detail I don't know.
- Pro ($6/mo) can be live by launch day. If it can't, launch free and collect a "Pro waitlist". The order of the plan stays the same.
- The audience is mainly English-speaking students, researchers, people who learn from long videos (podcasts, lectures, tutorials), and knowledge workers.
- No paid budget. Every channel here is free.

## The one strategic problem to solve before launch: "Why not just use Gemini?"

This category is crowded. Eightify, Glasp, NoteGPT, Merlin, Monica, HARPA and others already do YouTube summaries, and YouTube/Gemini now summarise and answer questions about videos natively. On Product Hunt, Hacker News and Reddit, the first hard comment will be "how is this different from X?" A launch that only says "AI summaries for YouTube" will read as a me-too product.

Before writing anything final, pick **one sharp wedge** and put it in every headline. Some candidates, depending on what Recapr actually does best:

1. **Speed and focus.** A summary appears inside the YouTube page in about 2 seconds, with no new tab and no account wall.
2. **Answers you can trust.** Every answer in chat cites clickable timestamps, so you can check the claim in the video.
3. **Price.** A generous free tier and Pro at $6/mo, against $10–20/mo competitors and general AI bundles.
4. **A specific audience.** For example "for students and lectures" or "for long podcasts". A narrow audience is easier to win in communities.

The copy drafts lead with #2 (timestamp-cited answers) plus #1 (it stays on the page), because that's the most defensible honest wedge for a transcript-chat product. Swap it if your beta data says something else. **Ask your 150 beta users what they'd say to a friend.** Their words are your tagline.

## Where to launch, ranked by fit for Recapr

| # | Channel | Fit | Why / note |
|---|---|---|---|
| 1 | **Chrome Web Store listing** | Essential | This is where installs actually happen and where every other channel sends people. Ratings and the listing copy decide conversion. It also brings long-tail search traffic for months ("youtube summary"). |
| 2 | **Your 150 beta users** | Essential | They give you your first reviews, testimonials and launch-day comments. Do this first. |
| 3 | **Product Hunt** | High | Browser extensions and AI tools are core PH categories. A good launch gets a few hundred to a few thousand visits, early adopters, and a lasting backlink and badge. The leaderboard is competitive and featuring is curated, so don't stake everything on ranking. |
| 4 | **Reddit (targeted subs)** | High | Students and self-learners live here. It works only with a genuine, rules-compliant post per sub, and each sub's self-promo rules differ. |
| 5 | **Founder social (X, LinkedIn, Threads/Bluesky)** | Medium | It's small at first, but build-in-public posts and a demo video compound. Use it to amplify every other step. |
| 6 | **AI and extension directories** | Medium (cheap) | There's An AI For That, Futurepedia, Toolify, AlternativeTo (list as an alternative to Eightify and Glasp), SaaSHub. Each takes about 30 minutes, brings steady trickle traffic plus SEO backlinks, and some have review queues, so submit early. |
| 7 | **Hacker News (Show HN)** | Low–medium | HN is skeptical of AI-wrapper extensions and will ask about privacy and permissions. Do it only if you have a real technical or privacy angle (for example, "no account, transcripts never stored"). It's high variance: often nothing, occasionally huge. |
| 8 | **YouTube/TikTok creators and newsletters** | Medium, slower | Study-tips, productivity and AI-tools creators. Pitch them after launch with real numbers. Newsletters such as TLDR, Ben's Bites and There's An AI For That's newsletter take submissions or sponsorships. |

**Skip for now:** paid ads (no clear LTV yet), AppSumo or lifetime deals (they lock in AI costs you can't control), and launching on many small "launch platforms" the same week. These can wait until February.

## Order and timeline

The order rests on three principles:

- Warm audiences come before cold ones.
- Product Hunt traffic needs to land on a Web Store listing that already has reviews.
- Never run two high-attention launches on the same day with only 2 people.

### Phase 0: Foundations (Dec 3 – Dec 18)
- [ ] **Decide the wedge** (see above). Send a 3-question survey to beta users: what do you use it for, what would you tell a friend, what would you pay for. Ask permission to quote them.
- [ ] **Pro billing live and tested**, including a launch offer (suggested: beta users get 50% off for life; PH and launch-week visitors get the first 2 months at $3).
- [ ] **Cost and abuse guardrails.** Set daily summary/chat limits on the free tier, a global spend cap or alert on your LLM provider, and graceful "busy" messages. A good PH day can bring 1–5k installs in 48 hours. Model the worst-case API bill.
- [ ] **Chrome Web Store compliance.** Use minimal permissions (for example, host permission only for `youtube.com`), complete the privacy-practices tab, and link a privacy policy. Don't use YouTube's logo or "YouTube" as the first word of the name. "Recapr – AI Summaries & Chat for YouTube videos" style naming is the norm.
- [ ] **Analytics.** Track installs → first summary → 3+ summaries → Pro conversion. Add UTM links per channel (`?ref=producthunt`, `?ref=reddit-<sub>`, and so on) on the landing page.
- [ ] Simple **landing page** with a demo GIF, install button, pricing and privacy FAQ.

### Phase 1: Assets during the holiday lull (Dec 19 – Jan 3)
Light-load work you can do in quiet hours:
- [ ] 45–60s **demo video** (no voiceover needed, captions on screen) plus 3–5 GIFs.
- [ ] Web Store **screenshots** (1280×800) and promo tile (440×280). Make the first screenshot the "hero".
- [ ] Product Hunt **gallery images** (1270×760) and thumbnail (240×240).
- [ ] Final copy (drafts in `launch-copy.md`).
- [ ] Each founder posts 2–3 build-in-public updates on X/LinkedIn so the accounts aren't cold on launch day.

### Phase 2: Warm-up (Jan 4 – Jan 15)
- [ ] **Jan 4–8: Submit the final launch build to the Chrome Web Store.** Leave at least 10 days of buffer for review. Freeze features after Jan 13; only bug fixes from then on.
- [ ] **Jan 5: Email beta users (Email #1)** with three asks: leave an honest Web Store review, reply with a one-line testimonial, and follow the PH upcoming page. Goal: **15–30 Web Store reviews before launch.**
- [ ] **Jan 5: Create the Product Hunt launch draft and schedule it** for Jan 20 at 12:01am PT. Make sure both founders have PH accounts that have been active (comments, upvotes) for a few weeks. Brand-new accounts carry little weight.
- [ ] **Jan 6–15:** Become a genuine participant in the 4–6 target subreddits: comment helpfully, and read each sub's self-promo rules and any "self-promo thread" day.
- [ ] **Jan 11–15: Submit to directories** (There's An AI For That, Futurepedia, Toolify, AlternativeTo, SaaSHub, Chrome extension lists). Some take 1–2 weeks to approve.
- [ ] Line up 10–20 friends and peers who will genuinely try the product and comment on launch day. **Don't ask anyone for upvotes.** PH penalises vote solicitation and vote rings. Ask them to "check it out and share honest feedback".
- [ ] Prepare a FAQ doc of answers for launch day: privacy, "vs Gemini/Eightify", languages, videos without captions, pricing, roadmap.

### Phase 3: Launch weeks (Jan 18 – Jan 29)

| Date | Action | Owner (suggested) |
|---|---|---|
| **Mon Jan 18** (MLK Day, US) | Make the Web Store listing **public**. Landing page live. Email beta users (Email #2, "we're public tomorrow-ish, here's your founder discount"). Low-traffic day, so a good soft open to catch bugs. | Both |
| **Tue Jan 19** | Bug-fix buffer. Final PH asset check. Schedule social posts. Sleep. | Both |
| **Wed Jan 20: LAUNCH DAY** | **Product Hunt** goes live at 12:01am PT. Post the maker comment immediately. Founder A covers PH comments all day (reply to every one within about 30 min). Founder B covers support, bugs, infra and costs, plus the X/LinkedIn launch posts and the launch email to the waitlist. | A: PH · B: ops + social |
| **Thu Jan 21** | Thank-you posts. First Reddit post (the best-fit sub, for example r/chrome_extensions or a study sub). | A |
| **Fri Jan 22 – Wed Jan 27** | One Reddit post per day max, each tailored to the sub (see the copy). Never cross-post the same text. | A |
| **Tue Jan 26** (optional) | **Show HN**, posted 8–10am ET, only if you have the privacy or technical angle. The poster must be free all day to answer. | B |
| **Thu Jan 28 – Fri Jan 29** | Pitch 10–15 creators and newsletters with real numbers ("X installs, Y summaries in week one"). Write the "launch retro" build-in-public post. | Both |

### Phase 4: After launch (February onward)
- Ask happy users for reviews in-product (after their 5th summary), not before.
- SEO: write 3–5 pages that target "summarize YouTube video", "chat with YouTube video", and "[Competitor] alternative".
- A weekly founder post with real numbers and lessons.
- Revisit pricing after 30 days of conversion data.

## Launch-day metrics to watch
- Web Store installs per day and the uninstall rate
- Activation: % of installs that run a first summary within 24 hours
- Free → Pro conversion and trial starts
- LLM spend per day against your cap
- Product Hunt: comments and visits matter more than rank

## Rough goals (sanity check, not promises)
- 15–30 Web Store reviews averaging 4.5★ or better before Jan 20
- 1,000–3,000 installs across launch week (PH plus Reddit plus directories)
- At least 40% activation, and 1–3% of active users trying Pro in the first month

## Risks and mitigations
| Risk | Mitigation |
|---|---|
| Web Store review delays the launch build | Submit by Jan 8. Keep launch-day changes server-side or behind feature flags where possible. |
| API costs spike | Free-tier limits, a provider spend cap, caching summaries per video ID (popular videos get summarised many times) |
| "It's just a GPT wrapper / Gemini does this" | Lead with the wedge. Prepare an honest comparison answer. |
| Privacy pushback (extension reads pages) | Minimal permissions, a clear "what we store" section, no account needed for the free tier if possible |
| Videos without captions or non-English | Graceful message. State supported languages up front. |
| Reddit removals or bans | Read the rules, get mod approval where required, disclose that you're the maker, one sub per day |
| 2-person burnout | Split roles on launch day. Pre-write replies. Block out Jan 19–22 from other work. |
