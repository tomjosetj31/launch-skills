# Launch checklist: Recapr (Product Hunt Wed 20 Jan 2027, 00:01 PT)

A = Founder A (public face: Product Hunt, HN, email). B = Founder B (store, X, Reddit, support, infra). Swap as you like.

## Week of 3 Dec: start the slow things
- [ ] (Both) Confirm the differentiator and the assumptions in `launch-brief.md`; update the tagline if needed
- [ ] (A) BetaList free submission, using `drafts/betalist.md`
- [ ] (Both) Start commenting genuinely in r/chrome_extensions, r/SideProject, r/GetStudying (no links)
- [ ] (B) Add UTM-aware analytics to the landing page; plan UTMs: producthunt, x, reddit-chromeext, reddit-sideproject, reddit-study, hackernews, betalist, indiehackers, directory-<name>

## Week of 7 Dec
- [ ] (B) Beta user survey: use cases, permission to quote, willingness to pay $6/mo
- [ ] (A) Tue 8 Dec: r/alphaandbetausers post (`drafts/reddit.md`)
- [ ] (B) Fri 11 Dec: landing page live with install CTA, pricing, privacy policy, FAQ ("Why not just use Gemini/ChatGPT?", "What data do you send?")

## Week of 14 Dec: store submission
- [ ] (B) Mon 14 Dec: Chrome Web Store final build + full listing (`drafts/chromewebstore.md`), visibility unlisted
- [ ] (B) Mon 14 Dec (optional): Edge Add-ons submission
- [ ] (B) Fri 18 Dec: check the review; if rejected, fix and resubmit before the holidays

## 21 Dec – 3 Jan: holidays, assets only
- [ ] (A) Mon 21 Dec: BetaList decision (expedite or drop)
- [ ] (Both) Demo video: 30–45 s cut for X, under 2 min cut for Product Hunt
- [ ] (Both) Product Hunt gallery, 4–5 images at 1270×760; thumbnail 240×240
- [ ] (A) Pick 3–5 beta testimonials and get written permission

## Week of 4 Jan
- [ ] (B) Mon 4 Jan: Pro checkout + `PH50` code tested end to end (fallback: "Pro coming soon" copy)
- [ ] (A) Wed 6 Jan: fill every `[X]`, `[N]` and `[link]` placeholder; re-run `python3 scripts/check_drafts.py launch-kit-recapr/drafts.json`
- [ ] (A) Thu 7 Jan: Product Hunt draft created, both makers added, assets uploaded, scheduled for 20 Jan 00:01 PT, previewed on mobile
- [ ] (A) Re-check live form limits: Product Hunt tagline (60) and description (260), Chrome Web Store summary (132)

## Week of 11 Jan
- [ ] (B) Mon 11 or Tue 12 Jan: Chrome Web Store visibility → Public (check whether this triggers a new review)
- [ ] (A) Tue 12 Jan: email 1 to beta users (public + honest review request; `drafts/email-beta-users.md`)
- [ ] (A) Wed 13 Jan: X teaser + demo
- [ ] (A) Fri 15 Jan: email 2 (launch date)
- [ ] (Both) Glance at the tech news calendar for 20 Jan; if a huge AI launch lands, consider moving to Wed 27 Jan

## Tue 19 Jan (T-1)
- [ ] (B) Every link + UTM clicked; install on a clean Chrome profile; sign-in; summary + chat on 3 different videos (short, 2 h long, auto-captions only)
- [ ] (B) Pro checkout + `PH50` live; support inbox monitored; error alerting on
- [ ] (B) API quota / rate limits raised; a hard daily cap on AI spend set, so a spike can't bankrupt you
- [ ] (A) Maker comment and X posts open in a doc, ready to paste
- [ ] (Both) Shifts agreed; 20 Jan fully blocked

## Wed 20 Jan: launch day
- [ ] (A) 00:01 PT: Product Hunt live → paste the maker comment immediately
- [ ] (B) ~06:00 PT: X launch post + video; link reply
- [ ] (A) ~07:00 PT: email 3 to beta users ("we're live", feedback not votes)
- [ ] (B) ~09:00 PT: X thread
- [ ] (Both) Reply to every Product Hunt comment within the hour, all day; log bugs and feature requests
- [ ] (Both) Do **not** ask anyone to upvote, anywhere

## Second wave
- [ ] (A) Thu 21 Jan: thank-you post on X; add the Product Hunt badge to the site if earned; record day-one numbers
- [ ] (B) Thu 21 Jan ~08:00 ET: r/chrome_extensions (check rules + flair first); reply for 3–4 h
- [ ] (A) Fri 22 Jan ~08:00 ET: r/SideProject; reply for 3–4 h
- [ ] (B) Mon 25 Jan: directory batch 1 (below)
- [ ] (A) Tue 26 Jan 07:00–09:00 ET (optional): Show HN + first comment; online for 4 h. Skip if trying it isn't easy.
- [ ] (A) Wed 27 Jan: X one-week numbers post
- [ ] (B) Thu 28 Jan: r/GetStudying or r/studytips value-first post (check self-promo rules)
- [ ] (A) Thu 28 Jan: Indie Hackers retrospective with the UTM table

## Tier 3: directories (use `drafts/directory.md`)
Pre-launch platforms only take pre-launch products. Everything below is post-launch, once the Chrome Web Store listing is public.

Batch 1, Mon 25 Jan:
- [ ] Futurepedia: futurepedia.io (free queue / paid)
- [ ] Toolify: toolify.ai (free queue / paid)
- [ ] Future Tools: futuretools.io (free, curated, not guaranteed)
- [ ] TopAI.tools: topai.tools (free / paid)
- [ ] Uneed: uneed.best (extension-friendly launch platform; free tier has a waiting list. **Submit early, in mid-December, and pick a launch date after 27 Jan**)

Batch 2, 1–12 Feb:
- [ ] SaaSHub: saashub.com (list as an alternative to Eightify / Glasp YouTube Summary; good for SEO)
- [ ] AlternativeTo: alternativeto.net (not in the skill's directory list; add as an alternative to Eightify) *(unverified)*
- [ ] Ben's Bites: bensbites.com (free submission for the AI newsletter; pitch the verifiable-answers angle)
- [ ] TLDR: tldr.tech (free submission; long shot)
- [ ] (Optional, paid) There's An AI For That: theresanaiforthat.com. Only if batch 1 drives meaningful installs.

## Compounding (Feb)
- [ ] (B) Wed 3 Feb: in-app prompt asking for an honest store review after a user's 5th video (no incentive)
- [ ] (Both) Decide on Peerlist Launchpad and Firefox based on launch data
