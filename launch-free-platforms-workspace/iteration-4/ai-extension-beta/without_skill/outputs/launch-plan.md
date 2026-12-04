# Recapr: Public Launch Plan

**Launch day:** Wednesday 20 January 2027 (Product Hunt)
**Today:** Friday 4 December 2026, about 6.5 weeks out
**Team:** 2 people. Called "A" (product/eng) and "B" (marketing/community) below. Swap the roles if that suits you better.

---

## 1. The short version

1. **The Chrome Web Store listing is the real landing page.** Every channel below sends people to it. Get it right first: screenshots, a short video, the summary text and real reviews from beta users.
2. **Product Hunt is the main event, on Wed 20 Jan.** It suits an AI Chrome extension with a free tier, and it gives you a badge, backlinks and a spike of early adopters.
3. **Do the slow queues now.** BetaList, AI directories and AlternativeTo take days to weeks to review, so submit in December and they'll go live around launch.
4. **Treat 21 Dec to 3 Jan as dead time.** Traffic on every platform drops over the holidays. Use it to polish, not to post.
5. **Run Reddit, Indie Hackers and an optional Show HN in the two weeks after PH,** one at a time, so both of you can stay in the comments.
6. **Have Pro ($6/mo) live and payable on launch day.** Launch traffic is the most motivated traffic you'll get. If upgrading isn't possible, you lose that signal.

### Ranked channel list

| # | Channel | Why | Effort | When |
|---|---------|-----|--------|------|
| 1 | Chrome Web Store (listing + SEO) | Where every install actually happens. Ratings and keywords keep paying off after launch week | Medium | Polish by 18 Dec |
| 2 | Your 150 beta users | Warmest audience. Source of CWS reviews, testimonials and launch-day comments | Low | Now through launch |
| 3 | Product Hunt | Best single-day fit for AI and browser-extension products | High | **Wed 20 Jan** |
| 4 | X / LinkedIn (founders' personal accounts) | Build-in-public lead-up plus launch-day amplification | Low–Med, ongoing | Start now |
| 5 | Reddit (niche subs, value-first) | Students, researchers and learners, the people who actually watch long YouTube videos | Medium | 22 Jan – 5 Feb |
| 6 | BetaList | Early-adopter list. The free queue is slow | Low | **Submit this week** |
| 7 | AI tool directories (There's An AI For That, Futurepedia, Toolify, etc.) | Long-tail SEO and steady trickle of installs | Low | Submit Dec |
| 8 | AlternativeTo | Catches "alternative to Eightify / NoteGPT / Glasp" searches | Low | Submit Dec |
| 9 | Indie Hackers | Founder audience. Good for an honest "launch numbers" post | Low | Week after PH |
| 10 | Show HN | Optional. HN is sceptical of "AI summariser" products, so only go if you have a real technical angle | Medium | Optional, Tue 26 Jan |
| 11 | Small launch sites (Uneed, Microlaunch, Peerlist Launchpad) | Cheap extra backlinks and small spikes | Low | Late Jan – Feb |

**Skip:** paid "PH upvote" services and upvote-swap groups (against PH rules and they get launches penalised), DevHunt (developer tools only), and general subs like r/technology and r/Futurology (self-promo gets removed).

---

## 2. Positioning: decide this before writing anything else

YouTube AI summarisers are a crowded category (Eightify, NoteGPT, Glasp, Merlin, Monica, ChatGPT itself and more). The launch only works if one sentence explains why Recapr is different. Before 11 Dec, pick **one** angle from what's actually true of the product and your beta feedback:

- **Chat, not just a summary.** "Ask the video a question and get an answer with a clickable timestamp." This is the strongest if it's true.
- **Speed and no friction.** One click, in-page, no tab switching, no account needed for the free tier.
- **Who it's for.** Students revising lectures, devs skimming conference talks, researchers working through long interviews. Use whichever segment your 150 beta users actually come from.
- **Price.** $6/mo is below most competitors. Say it plainly.

Action: send the beta users a two-question survey: "What do you use Recapr for most?" and "What would you miss if it disappeared?". Their wording becomes your copy. The drafts in `launch-copy.md` use the chat + timestamps angle with [brackets] where you need to confirm facts.

---

## 3. Timeline

### Week 1: Fri 4 Dec – Fri 11 Dec (foundations)
- [ ] **B:** Submit to BetaList (free queue; ask for a date around mid-Jan if it gives you the option).
- [ ] **B:** Survey beta users (see above). Ask happy users for a **Chrome Web Store review**. Ask for an honest one, don't offer incentives. Aim for 20+ reviews before launch.
- [ ] **A:** Make sure Pro checkout works end to end (Stripe or similar): upgrade, cancel, receipt, and gating inside the extension.
- [ ] **A:** Put cost guardrails on the free tier: daily summary/chat limits and an LLM spend cap or alerts. A PH spike can mean thousands of new users in 24 hours.
- [ ] **Both:** Lock the positioning line and a 60-character tagline.
- [ ] **B:** Start posting from both founders' X and LinkedIn accounts, 2–3 times a week: build-in-public, beta learnings, short demo clips.

### Week 2: Mon 14 Dec – Fri 18 Dec (assets)
- [ ] **A:** Redo the CWS listing: 5 screenshots at 1280×800 with captions, a 30–60s promo video, a keyword-rich description (people search "YouTube summary", "YouTube transcript", "AI video summary"), and an up-to-date privacy policy and data disclosures.
- [ ] **B:** Make PH assets: thumbnail/logo (240×240), 4–6 gallery images (1270×760), and a 30–60s demo video with no voiceover needed and captions burned in.
- [ ] **B:** Create the Product Hunt product page and schedule the launch for **Wed 20 Jan** (scheduling opens about a month ahead). Set up the "coming soon"/upcoming page if available so people can follow it.
- [ ] **B:** Submit to AI directories: There's An AI For That, Futurepedia, Toolify, AI Tools Directory, TopAI.tools. Use only the free listings. Submit to AlternativeTo too, listing Recapr as an alternative to the main competitors.
- [ ] **A:** Build a simple landing page at recapr.[domain] if you don't have one: headline, demo GIF, "Add to Chrome" button, pricing, privacy. PH and HN visitors like to click through to a site.

### Holiday freeze: Mon 21 Dec – Sun 3 Jan
- No launches and no big posts. Low-key X posts are fine.
- **A:** Fix bugs from beta feedback and harden the transcript fetching: videos without captions, non-English videos, very long videos, Shorts, live streams. Whatever fails will fail in front of PH commenters.
- **B:** Write all the copy (drafts are in `launch-copy.md`) and pre-write answers to likely questions (see section 5).

### Week of Mon 4 Jan – Fri 8 Jan (lock the build)
- [ ] **A: Submit the launch build to the Chrome Web Store by Fri 8 Jan.** Review can take several days, and a pending review on launch day is a disaster. **No extension releases from 15 Jan to 22 Jan** unless something is on fire.
- [ ] **B:** Email beta users (Email #1, the heads-up). Tell them when you're launching and that you'd love them there. **Don't ask for upvotes.** Ask them to check out the launch and leave honest feedback.
- [ ] **B:** Post a soft-launch feedback request in r/chrome_extensions or r/SideProject. That gets you real feedback and warms up your Reddit account.

### Week of Mon 11 Jan – Sun 17 Jan (warm-up)
- [ ] **Both:** Do a full dry run: fresh Chrome profile, install, first summary, chat, upgrade to Pro, cancel.
- [ ] **B:** Personally message 20–40 people you know who are active on PH (DMs, not mass blasts) to say it's coming next Wednesday.
- [ ] **B:** Post the "launching next week" teaser on X and LinkedIn.
- [ ] **A:** Set up a launch-day dashboard: installs, active users, Pro conversions, LLM spend and error rate.
- Mon 18 Jan is MLK Day in the US. Keep it light and get a final check done Tue 19 Jan.

### LAUNCH: Wed 20 Jan 2027
PH days run from 00:01 Pacific (08:01 UK / 13:31 IST). Plan shifts so someone is awake for all 24 hours, especially the first 4 and the US afternoon.

| Time (PT) | Who | What |
|-----------|-----|------|
| 00:01 | A or B | Confirm the launch is live and post the maker comment straight away |
| 00:05–00:30 | B | Email #2 to beta users, plus X thread, LinkedIn post and IH post, all linking to the PH page |
| All day | Both | Reply to **every** PH comment within about 15 minutes. Be specific and thank people for critical feedback |
| All day | A | Watch errors, LLM spend and rate limits. Hotfix the backend only, no extension releases |
| 09:00, 14:00 | B | Mid-day update on X ("we're #N, here's what people asked for...") |
| 23:59 | Both | Note final rank, installs and Pro signups |

PH launch offer: **"PH: first 3 months of Pro for $3/mo"** (or use a code). It gives people a reason to try Pro and lets you test price sensitivity. Pick a number and keep it simple.

### Thu 21 Jan – Fri 5 Feb (follow-on, one channel at a time)
- **Thu 21 Jan:** Thank-you post on X and LinkedIn with real numbers. Add the PH badge to the CWS listing and landing page if you placed well.
- **Fri 22 Jan:** Indie Hackers post: "Launched our Chrome extension on Product Hunt, here are the numbers."
- **Tue 26 Jan (optional):** Show HN. Only go if you can write it as an engineering story (handling transcripts, chunking long videos, keeping LLM costs under $X per user). Both founders need to be in the comments for 3–4 hours. If the HN post is only "AI summariser", skip it.
- **26 Jan – 5 Feb:** Reddit, one sub every 2–3 days. **Read each sub's rules first**; many only allow self-promo in weekly threads.
  - r/SideProject and r/chrome_extensions: self-promo friendly
  - r/productivity: use its self-promotion thread
  - r/GetStudying, r/studytips, r/college: only if students are a real segment, and lead with the study method rather than the product
  - r/ArtificialInteligence or r/ChatGPT weekly tool threads
- **Early Feb:** Uneed, Microlaunch and Peerlist Launchpad, one per week.

---

## 4. Goals for launch week (sanity check, not promises)

| Metric | Reasonable | Great |
|--------|-----------|-------|
| PH rank | Top 10 of the day | Top 5 / Product of the Day badge |
| New installs (week 1) | 1,000 | 3,000+ |
| CWS rating | 4.5+ with 20+ reviews | 4.7+ with 50+ |
| Free → Pro (first 30 days) | 1–2% | 3%+ |
| Week-1 retention | 25% | 40% |

Use retention and Pro conversion to decide whether the launch worked. Rank matters less.

---

## 5. Prepare answers for these (they'll come up)

1. "How is this different from Eightify / NoteGPT / just pasting into ChatGPT?" Have a one-line answer plus a concrete example.
2. "What data do you collect? Do you store my history?" Link your privacy policy and answer plainly.
3. "Which LLM do you use?"
4. "Does it work on videos without captions / in other languages / on long videos?"
5. "Firefox / Safari / Edge / mobile?" (Edge can usually install Chrome extensions. Say so if you've tested it.)
6. "Why $6/mo? What do I get in Pro?"
7. "Is it open source?"

---

## 6. Risks

| Risk | Mitigation |
|------|-----------|
| LLM bill spike from free users | Free-tier daily limits, spend alerts, cache summaries per video ID |
| YouTube changes break transcript fetching on launch day | Monitor errors, keep a fallback path, keep a status message ready to post |
| CWS review delays | Submit by 8 Jan, freeze releases 15–22 Jan |
| Crowded category, so the launch reads as "another summariser" | Lead with one sharp differentiator and a demo that shows it in 5 seconds |
| Two people burning out on launch day | Plan sleep shifts. Pre-written answers. The launch is one day, the follow-on lasts two weeks |
| Reddit removals or bans | Follow each sub's rules, post from accounts with history, give value first |

---

*Note: platform rules, submission queues and launch mechanics change. Check the current Product Hunt, BetaList, Reddit and Chrome Web Store guidelines before you submit. Nothing has been posted or submitted anywhere.*
