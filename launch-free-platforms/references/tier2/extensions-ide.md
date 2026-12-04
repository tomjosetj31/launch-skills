# Browser extension & IDE marketplaces — submission checklist

Last verified: 2026-12 (from general knowledge — verify on each developer dashboard)

Covers: Chrome Web Store, Firefox Add-ons (AMO), Microsoft Edge Add-ons, Safari extensions, VS Code Marketplace, Open VSX, JetBrains Marketplace.

**Timeline impact:** review can take from hours to several weeks, longer for broad permissions. Submit by T-14.

## Chrome Web Store
| Field | Limit / spec |
|---|---|
| Name (manifest `name`) | 75 chars (short names read better — aim ≤45) |
| Summary (manifest `description`) | 132 chars |
| Detailed description | long text; first lines show in search |
| Icon | 128×128 |
| Screenshots | 1280×800 or 640×400, 1–5 |
| Small promo tile | 440×280 |
| Marquee promo tile | 1400×560 (needed for featuring) |

Checklist:
- [ ] One-time developer registration fee paid
- [ ] **Single purpose** clearly stated; request only the permissions needed, with a written justification for each
- [ ] Privacy practices tab + privacy policy if any user data is handled
- [ ] Remote code not loaded (Manifest V3 requirements)
- [ ] Publish as "unlisted" first to test, then **switch to public about a week before the main launch (T-7)** — not on launch day. That week lets beta users install from the public listing and leave ratings/reviews, so Product Hunt and Reddit visitors land on a listing with social proof instead of "0 ratings". Changing visibility or pushing a new version can trigger another review, so don't leave it to the last 48 hours.

## Firefox Add-ons (AMO)
- Free; listed add-ons are reviewed (automated + possible manual review). Source code may be required if the code is minified/bundled.
- Summary 250 chars (verify); screenshots and a clear description.

## Edge Add-ons
- Free; Chrome extensions usually port with little change. Separate review queue.

## Safari
- Requires an Apple developer account and packaging as an app (Xcode Safari Web Extension converter); goes through App Store review — see `app-stores.md`.

## VS Code Marketplace
| Field | Notes |
|---|---|
| `displayName` | What users see; include the key term people search |
| `description` | One line, shown in search |
| `icon` | PNG, at least 128×128 |
| `categories`, `keywords` | Up to 30 keywords (verify) |
| README.md | Rendered as the listing page — lead with a GIF of it working |
| CHANGELOG.md | Shown as a tab |

Checklist:
- [ ] Publisher created; publish with `vsce publish`
- [ ] Also publish to **Open VSX** (`ovsx publish`) so Cursor, Windsurf, VSCodium and other forks can install it
- [ ] `repository`, `bugs`, `license` fields filled

## JetBrains Marketplace
- Plugin reviewed by JetBrains before first publication; `plugin.xml` description supports HTML; include screenshots and compatible IDE version range.
