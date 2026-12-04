# Launch brief: Recapr

Filled 2026-12-03 from the founders' request. Anything marked **[assumed]** was not specified and is listed under Assumptions at the bottom. Correct those first, because several drafts depend on them.

## Product
- **One sentence:** A Chrome extension that summarizes YouTube videos with AI and lets you chat with the transcript.
- **Product type:** Browser extension + AI tool (consumer / prosumer)
- **Stage:** Private beta, about 150 users. Not launched publicly anywhere yet.
- **Live URL:** recapr.app **[assumed placeholder]**. Chrome Web Store listing exists as unlisted or private **[assumed]**.
- **Pricing:** Freemium. Free tier (daily cap **[assumed]**) plus Pro at $6/mo.

## Audience
- **Target user:** People who learn from long YouTube videos: students watching lectures, professionals watching conference talks, podcast listeners, tutorial followers.
- **Their problem, in their words:** "I have 200 videos in Watch Later." "I just want to know what they said about X without watching 90 minutes." "I don't trust the AI summary."
- **Where they hang out online:** r/chrome_extensions, r/SideProject, r/productivity, r/GetStudying / r/studytips, r/ChatGPT, X (AI/productivity tool crowd), Product Hunt, AI tool directories.

## Launch
- **Launch date & timezone:** Wednesday 20 January 2027. Product Hunt goes live at 00:01 PT; the rest of the schedule is in PT and ET.
- **Goal (primary metric):** Active installs (users who summarize at least one video), with Pro conversions second **[assumed]**.
- **Team available on launch day:** 2 founders, both available all day. Founder A is the "face" (Product Hunt and HN replies); Founder B handles X, Reddit replies, support and bug fixes.
- **Existing audience:** About 150 beta users (the biggest asset). X, LinkedIn and email list sizes not given; assumed small **[assumed]**.
- **Launch offer:** 50% off Pro for 3 months with code `PH50` for launch-week visitors. Beta users get Pro free for 3 months as a thank-you **[assumed; change freely]**.

## Assets available
- [ ] Logo (square, 240×240 for Product Hunt, 128×128 for Chrome Web Store)
- [ ] Screenshots (1280×800 for Chrome Web Store, 1270×760 for the Product Hunt gallery)
- [ ] Demo video (30–45 s for X, under 2 min for Product Hunt; product visible in the first 2 seconds, captions burned in)
- [ ] GIFs: sidebar summary, chat, clicking a timestamp to jump the video
- [ ] Landing page with install button, analytics, UTMs and privacy policy
- [ ] Testimonials: 3–5 quotes from beta users, collected with permission in December

## Core positioning (every draft derives from this)
- **One-liner (≤60 chars):** "Ask any YouTube video a question, jump to the answer" (52 chars). Plain-description fallback for directories: "Summarize YouTube videos and chat with the transcript" (53).
- **Problem:** Long videos pile up unwatched. AI summaries exist but give you a paragraph you can't check, and they can't answer the one question you actually have.
- **Solution / how it works:** On any YouTube video, Recapr opens a sidebar with a sectioned summary. You chat with the transcript, and every answer cites clickable timestamps that jump the player to the source moment.
- **Who it's for (and not for):** For people who watch lectures, talks, podcasts and tutorials to learn something. Not for music or entertainment, and not for videos without captions.
- **Differentiator vs. alternatives:** **Verifiable answers.** Summaries are a commodity; timestamp-cited answers you can check in 5 seconds are the hook. **[Assumed. This is the single most important thing to confirm. If Recapr's real edge is something else, such as speed, quality on very long videos, languages or price, swap it into the tagline and every draft.]**
- **Proof:** About 150 beta users over [N] months; [N] videos summarized in beta; 3–5 beta quotes; retention figure if it's good (e.g. "X% still use it weekly").
- **Call to action:** "Install free from the Chrome Web Store." On Product Hunt, HN and Reddit, ask for feedback, never votes.

## Competitors / alternatives (from Product Hunt search, 2026-12-03)

This category is **crowded**. At least 10 "summarize / chat with YouTube" products have launched on Product Hunt since 2022. Most generic ones finished with 100–300 points; the best (Gist AI, Recall) got there with broader scope or a sharper angle. Gemini in YouTube and ChatGPT also do this natively now. A tagline like "Summarize YouTube videos with AI" will disappear on the day, and that is why the copy leads with timestamped, verifiable answers.

| Name | Their positioning | Our difference |
|---|---|---|
| Eightify (PH Jan 2023, 481 pts) | "Summary with 8 key ideas, using GPT" | Q&A over the transcript, not a fixed summary; cited timestamps |
| Glasp YouTube Summary (Dec 2022, 323 pts) | Free summaries, part of a highlighting tool | Dedicated chat + verification |
| Gist AI (Oct 2023, 631 pts) | Free summarizer for web, YouTube, PDF | YouTube-only depth; timestamps you can click |
| ChatTube (May 2023, 96 pts) / Nobinge (Apr 2024, 122 pts) / Claras (Apr 2026, 105 pts) | "Chat with any YouTube video" | Same core idea. **These show that "chat with YouTube" alone isn't enough.** Lead with verifiability and proof from the beta. |
| InsightTube (Nov 2025, 226 pts, #4 of day) | "AI insights from YouTube" | Recent, comparable launch; worth studying their gallery and maker comment |
| Recall (multiple launches, #1 of day) | Knowledge base for everything you consume | Recapr is lightweight and inside YouTube; no knowledge-base setup |
| Gemini in YouTube / ChatGPT | Built-in or general-purpose | Answers stay grounded in the transcript with clickable citations, inside the player. **[Verify what Gemini-in-YouTube offers in your users' regions before claiming this.]** |

## Assumptions
1. **Differentiator = timestamp-cited, verifiable answers.** Every tagline depends on this. Confirm it or replace it.
2. The free tier has a daily cap (written as `[X] videos a day` in the drafts). Pro ($6/mo) gives unlimited videos and longer chats. **Pro billing will be live by 15 Jan.** If it won't be, launch as "free, Pro coming soon" and remove the `PH50` offer.
3. The extension currently ships to beta users as an unlisted or private Chrome Web Store item, so the public listing is a visibility change plus a listing update, not a brand-new review.
4. The extension requests access to youtube.com only, and reads YouTube's existing caption track (no audio transcription). The HN draft describes this; edit it if the pipeline differs.
5. Recapr needs sign-in to use the AI (likely, for metering). This matters for Show HN: provide a demo video for people who won't install.
6. Domain `recapr.app` and all links are placeholders.
7. Existing social audience is small, so the 150 beta users plus Product Hunt are the main launch engine, not followers.
8. Primary goal is active installs. If it's Pro revenue, weight Reddit niche subs and the IH write-up more and Product Hunt rank less.
9. Public-facing copy uses US spelling ("summarize") because that's what Chrome Web Store and Product Hunt users search for, even though you write "summarise".
10. The team is in a timezone that can cover 00:01 PT; if you're in Europe, 00:01 PT is 08:01 UK, which is convenient.
