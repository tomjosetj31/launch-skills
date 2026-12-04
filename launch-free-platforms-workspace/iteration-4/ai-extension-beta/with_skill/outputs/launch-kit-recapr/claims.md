# Claims check — Recapr

Every factual claim in every draft, mapped to a quote from `source.md` or kept as a `[placeholder]`. Source quote abbreviations:
- **Q1**: "We have a Chrome extension in private beta called Recapr"
- **Q2**: "it summarises YouTube videos with AI and lets you chat with the transcript"
- **Q3**: "~150 beta users"
- **Q4**: "free with a $6/mo pro tier coming"
- **Q5**: "We haven't launched publicly anywhere yet; aiming for a public launch around Jan 20 2027"
- **Q6**: "Team is 2 people"

| draft | claim | source quote from source.md |
|---|---|---|
| all | Product name is Recapr; it is a Chrome extension | Q1 |
| all | Summarises YouTube videos with AI | Q2 |
| all | Lets you chat with the transcript / ask questions about what was said | Q2 ("lets you chat with the transcript"). "Ask questions about what was said" restates chatting with a transcript and adds no capability |
| PH description, BetaList, X launch, Reddit SideProject, directory | "so you can ask a video questions instead of scrubbing through it" | Q2. Benefit framing of transcript chat. "Scrubbing" describes the user's alternative, not a product feature |
| PH maker comment, CWS | "see what a video covers before (or instead of) watching all of it" | Q2 (it summarises the video). Describes what a summary is, nothing more |
| PH, BetaList, CWS, Reddit ×3, directory, X | Free | Q4 "free" |
| PH, BetaList, CWS, Reddit ×3, directory | "$6/mo Pro tier is coming" (always "coming", never "is $6/mo") | Q4 "a $6/mo pro tier coming" |
| PH, BetaList, X, Reddit ×3, directory, email | About 150 beta users / ~150 | Q3 "~150 beta users" (always "about"/"~") |
| PH, BetaList, Reddit, CWS, directory | Private beta | Q1 "in private beta" |
| PH maker comment | "this is our first public launch anywhere" | Q5 "We haven't launched publicly anywhere yet" |
| BetaList | "haven't launched publicly yet" | Q5 |
| Reddit ×3, BetaList, CWS, directory, PH | "team of two" / "the two of us" | Q6 "Team is 2 people". No roles, founder titles or funding are claimed |
| X teaser, email T-7, Reddit alpha, directory | Public launch next week / in January / on Wed 20 Jan | Q5 "around Jan 20 2027". The exact date of 20 Jan is the plan's choice (Assumption 1) |
| Reddit alphaandbetausers | "planning a public launch in January" | Q5 |
| X launch, email T-7 | Listed publicly on the Chrome Web Store | Q1 (Chrome extension) + the plan's T-7 step. True only once you switch it to public on 13 Jan |
| all | Differentiator vs. other summarisers | **[differentiator]**, not stated |
| PH, Reddit SideProject | Personal problem story / lessons from beta | **[placeholder]** |
| PH | Beta-user quote | **[optional beta-user quote, with permission]** |
| PH | What Pro will add | **[placeholder]** |
| BetaList | Early-user perk | **[perk, if any]** |
| CWS | Where the UI appears / how you open Recapr | **[how the user opens Recapr]**. Deliberately not guessed (no "sidebar"/"button" claims) |
| CWS, Reddit chrome_extensions | Privacy / data handling, permissions | **[placeholder]** |
| Reddit alpha | How testers get access | **[placeholder]** |
| Reddit alpha | Kind of videos best users watch | **[placeholder]** |
| X retro | Installs, ratings, feedback counts, learnings | **[placeholders]**. Use real numbers only |
| CWS | "We read every message" | Commitment from you, not a product fact. Delete if untrue |

Claims I deliberately left out because the source doesn't state them: which AI model is used, speed ("in seconds"), languages supported, video-length limits, where the UI sits on YouTube, free-tier limits, what Pro includes, any launch discount, who the beta users are (e.g. students), founder roles/funding.

`check_drafts.py` result: 24 drafts, 0 errors, 0 CLAIM lines. 3 warnings, all "no limit defined" for CWS detailed description and the two emails, which is expected.
