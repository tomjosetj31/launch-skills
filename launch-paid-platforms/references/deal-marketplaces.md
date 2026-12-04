# Lifetime-deal (LTD) marketplaces

Last verified: 2026-12 (from general knowledge — revenue shares and programs change; read current partner terms)

Covers AppSumo and smaller LTD sites (e.g. Dealify, SaaS Mantra, Deal Mirror — check which are still active).

## What it is
You sell lifetime access (or a long-term plan) at a deep discount through the marketplace; it promotes the deal to a large audience of deal-hunting buyers and keeps a revenue share. Payment is not upfront ad spend — the cost is **the revenue share plus the discount plus every future support hour** for customers who will never pay again.

## When it fits
- B2B/prosumer SaaS that needs cash and a wave of users fast, and can handle support volume
- Products with low marginal cost per user (no heavy AI/API cost per use — or with strict usage caps)
- Founders who want feedback at scale and accept that LTD buyers are vocal and price-sensitive

## When it doesn't
- Products with real per-user costs (AI inference, storage, SMS) without hard caps — LTD users can become loss-making forever
- When the plan is premium positioning; LTDs anchor the product as cheap
- Tiny teams who can't answer a flood of support tickets and feature requests

## Estimating
Cost isn't a fixed fee, so model it as: `net revenue = units × deal price × (1 − marketplace share)` minus `units × expected lifetime support + infra cost`. Run `roi_estimate.py` with `cost` = expected support + infra cost of the cohort and `value-per-customer` = net revenue per unit, or just lay out the scenario table in the plan. Ask for the marketplace's current revenue share and payout terms (refund windows can claw revenue back).

## Copy format
Deal pages are usually written with the marketplace's team: headline benefit, "TL;DR" bullets, plan tiers (codes stack), who it's for, founder video. Be precise about limits in each tier — vague limits become support tickets and bad reviews.

## Alternatives that get similar cash and users with less risk
- **Founding-member plan:** a limited number of discounted annual or lifetime-price-locked seats sold directly (Stripe/Lemon Squeezy), no marketplace share, with normal usage limits.
- **Discounted annual plan** for launch week, promoted through your own channels and a newsletter sponsorship.
- **Capped LTD later:** if you still want AppSumo, do it after the main launch once usage costs per user are measured, with hard caps per tier.

## Checklist
- [ ] Usage caps per tier defined so heavy users can't make you lose money
- [ ] Support capacity planned for the first 2–4 weeks
- [ ] Roadmap promises kept minimal and written down
- [ ] Refund window and payout schedule understood
