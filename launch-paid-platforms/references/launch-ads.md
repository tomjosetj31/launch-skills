# Launch ads

Last verified: 2026-12 (from general knowledge — ad specs and minimums change; check each ads manager)

Scope: ads that target launch audiences — Product Hunt, Reddit, X, LinkedIn, and developer ad networks. General performance marketing (Google Search, Meta) is out of scope for a launch plan; mention it only if the person asks.

## Principles
- **Start small, with a kill rule.** Set a daily budget and a target cost per signup; pause anything above it after enough clicks to judge (a few hundred, not twenty).
- **Run ads after social proof exists** (e.g. during/after a Product Hunt launch, with real comments and reviews to point to).
- **Target narrowly.** Communities and job titles that match the product beat broad interests.
- Expect cold traffic to convert lower than community traffic.

## Product Hunt ads
- Sponsored placements on Product Hunt (feed/newsletter). Audience: makers, early adopters, tech buyers.
- If the Product Hunt connector is available: `ads_get_context` returns current formats/specs and account state; `ads_start_draft` / `ads_update_draft` / `ads_prepare_image` build a draft; `ads_get_performance` reports results. **Only call `ads_prepare_checkout` or `ads_submit_campaign` after the person confirms the item and total.**
- Use the specs `ads_get_context` returns rather than assuming.

## Reddit ads
- Target specific subreddits and interests — the strongest feature for niche products.
- Promoted posts look like posts; the comments are visible and can turn negative — monitor and reply.
- Headline up to 300 chars, but short (≤100) performs better; image or video creative.
- Write like a Reddit post, not a banner ad; same tone rules as organic Reddit.

## X ads
- Promoted posts; target by keywords, interests, follower look-alikes of relevant accounts.
- Use the organic launch post/video if it already performed well — promote what works.
- Same character limits as normal posts (280 for standard text).

## LinkedIn ads
- Precise B2B targeting (job title, company size, industry) at a high cost per click.
- Sponsored content: intro text up to ~600 chars (first ~150 visible), headline ~70 chars recommended.
- Worth it for B2B products with high customer value; rarely for cheap consumer tools.

## Developer ad networks
- **Carbon Ads** (BuySellAds) and **EthicalAds**: small text+image units on developer sites/docs. Short text (~80–100 chars). Good brand fit for dev tools; privacy-friendly; modest CTR.
- **Stack Overflow / dev community sponsorships**: larger budgets.
- Note: **Hacker News does not sell ads** (only YC job postings). Don't promise HN placement.

## Estimating
Use `reach` (impressions) × `click_rate` (CTR). Cautious starting CTRs: Reddit/X promoted 0.2–1%, LinkedIn 0.3–0.8%, dev text ads 0.1–0.5%. Better: a small test campaign, then re-run `roi_estimate.py` with real numbers.

## Copy format
```
Headline (≤100 chars): <Outcome> for <audience> — <proof or offer>
Body (1–2 lines): <problem>. <what it does>. <offer>.
CTA: Try free / Learn more
Creative: product UI or 10–20 s demo, product visible in first 2 s
```
Avoid "guaranteed", "#1", "best" and other claims ad platforms reject without substantiation.
