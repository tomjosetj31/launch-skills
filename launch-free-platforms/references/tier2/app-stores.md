# App stores — submission checklist

Last verified: 2026-12 (from general knowledge — store requirements change often; check App Store Connect / Play Console help before submitting)

Covers: Apple App Store (iOS/iPadOS/macOS), Google Play, Microsoft Store, Setapp, F-Droid, and games stores (Steam, itch.io).

**Timeline impact:** store review and testing requirements are the slowest part of most mobile launches. Put "submit for review" at T-14 or earlier, and plan a buffer for rejection and resubmission.

**Go live before the big launch day.** Release (or open pre-orders/pre-registration) about a week before the main launch spike (Product Hunt, press, Reddit) and ask beta users to rate it. A store page with real ratings converts launch-day traffic far better than a brand-new one with none.

## Apple App Store
| Field | Limit |
|---|---|
| App name | 30 chars |
| Subtitle | 30 chars |
| Keywords | 100 bytes, comma-separated, no spaces after commas, don't repeat words in the name |
| Promotional text | 170 chars (editable without a new review) |
| Description | 4,000 chars |
| What's New | 4,000 chars |
| Screenshots | Required for the largest iPhone size (6.9" class) and iPad if supported; up to 10 per size |
| App preview video | up to 30 s, up to 3 per size |

Checklist:
- [ ] Privacy policy URL and App Privacy ("nutrition label") answers
- [ ] Support URL; demo account for reviewers if login is required
- [ ] Sign in with Apple offered if other third-party logins are (check current guideline)
- [ ] Account deletion available in-app if accounts can be created
- [ ] Age rating questionnaire
- [ ] Use phased release or "manually release" so launch day is under your control
- [ ] Pre-order (optional) to collect demand before launch

## Google Play
| Field | Limit |
|---|---|
| App title | 30 chars |
| Short description | 80 chars |
| Full description | 4,000 chars |
| Icon | 512×512 PNG |
| Feature graphic | 1024×500 |
| Screenshots | 2–8 per device type |

Checklist:
- [ ] **New personal developer accounts must run a closed test with a minimum number of testers (12) for 14 days before production access** — start this early (verify current numbers)
- [ ] Data safety form, privacy policy, content rating, target audience
- [ ] Pre-registration (optional) to collect installs before launch
- [ ] Staged rollout percentage chosen

## ASO (both stores)
- Put the most important keyword in the title/subtitle naturally
- First 2–3 screenshots carry the pitch: caption each with a benefit
- Localise listing for top markets if cheap to do

## Others
- **Microsoft Store**: free individual developer registration (verify); MSIX or Win32 packages accepted.
- **Setapp** (Mac/iOS subscription bundle): curated application; good for polished Mac utilities.
- **F-Droid**: free/open-source apps only; builds from source; metadata in the app repo (fastlane structure).
- **Steam**: Steam Direct fee per app (recoupable after revenue threshold — verify); the store page should go live months early to collect **wishlists**, which drive launch visibility. Steam Next Fest demos are a major launch lever.
- **itch.io**: instant publishing; good for jams, demos and indie games; pay-what-you-want supported.
