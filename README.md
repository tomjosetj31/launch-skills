# launch-skills

Two Claude skills for planning a product launch: one for **free platforms**, one for **paid placements**. They work on their own or together.

| Skill | Use it when | You get |
|---|---|---|
| [`launch-free-platforms`](launch-free-platforms/SKILL.md) | You're launching or announcing a product without a paid budget, or need launch copy for Product Hunt, Show HN, Reddit, X, LinkedIn, etc. | A launch kit: brief and positioning, which platforms to use (and which to skip), a dated timeline, platform-native drafts checked against each platform's limits and rules, and a checklist |
| [`launch-paid-platforms`](launch-paid-platforms/SKILL.md) | You have a launch budget, or are asking "is X worth paying for?" (newsletter sponsorships, directory fast-tracks, launch ads, AppSumo, crowdfunding, PR) | A budget plan built on what a signup is worth to you, ROI estimates per option, a sequenced buy schedule, sponsored copy, and UTM/promo-code tracking |

## Ground rules both skills follow

- **Draft, don't act.** They write plans and copy; you post and pay. No automated posting, and no purchases without your confirmation.
- **No vote, review or star buying or soliciting.** Product Hunt, Hacker News, Reddit and app stores penalise it.
- **No invented facts.** Copy only states what you told the skill. Anything else becomes a `[placeholder]`. Prices and audience stats are never made up; they're marked `[get quote]`.
- **Honest fit.** Weak channels are left out, and the paid skill will tell you to hold off spending if the product or landing page isn't ready.

## Install

**Claude Code (recommended):** install both skills as a plugin. You get updates when this repo changes.

```
/plugin install launch-skills --marketplace tomjosetj31/launch-skills
```

On older Claude Code versions, add the marketplace first:

```
/plugin marketplace add tomjosetj31/launch-skills
/plugin install launch-skills@launch-skills
```

**Claude apps (claude.ai / desktop):** download `launch-free-platforms.skill` and/or `launch-paid-platforms.skill` from the [latest release](https://github.com/tomjosetj31/launch-skills/releases/latest), then upload them under *Settings → Capabilities → Skills*.

**Manual:** copy the skill folders into your skills directory:

```bash
git clone https://github.com/tomjosetj31/launch-skills.git
cp -r launch-skills/launch-free-platforms launch-skills/launch-paid-platforms ~/.claude/skills/
```

Then just ask, e.g. *"We're launching our Chrome extension on Jan 20 — where should we launch and can you draft the copy?"* or *"I have $1,500 for launch, is a TLDR sponsorship worth it?"*

## Repo layout

```
launch-free-platforms/
  SKILL.md                      # workflow and rules
  references/tier1/             # full playbooks: Product Hunt, HN, Reddit, X, LinkedIn, Indie Hackers, BetaList, Peerlist
  references/tier2/             # store & marketplace checklists: app stores, extensions/IDE, integrations, dev & AI registries
  references/tier3-directories.csv
  references/timing-and-sequencing.md
  scripts/check_drafts.py       # character limits, banned phrases, unsupported-claim check (--source)
  scripts/limits.json           # limits and rules the checker uses
  templates/                    # launch brief, timeline
  evals/                        # test prompts + graders
launch-paid-platforms/
  SKILL.md
  references/                   # directories, newsletters, ads, deal marketplaces, crowdfunding, PR, red flags, price tiers
  scripts/roi_estimate.py       # visits / signups / customers / cost per result, with ranges
  scripts/check_copy.py         # sponsored-copy checks
  templates/                    # budget plan, tracking sheet
  evals/
*.skill                         # packaged skills for upload
```

## Scripts

Both are Python 3, standard library only.

```bash
# Check drafts against limits and rules; --source flags claims not found in the user's own words
python3 launch-free-platforms/scripts/check_drafts.py drafts.json --source source.md

# Estimate return per paid option
python3 launch-paid-platforms/scripts/roi_estimate.py options.json --value-per-customer 120 --signup-to-customer 0.05
```

## Evals

Each skill has three test cases in `evals/<case>/` (a prompt plus graders). Run outputs (with vs. without the skill), grading, benchmarks and review pages are kept on the [`eval-results`](https://github.com/tomjosetj31/launch-skills/tree/eval-results) branch, so installs from `main` stay small. Locally, new runs go in `<skill>-workspace/iteration-N/`, which is gitignored on `main`.

| Skill | Cases | With skill | Without skill |
|---|---|---|---|
| launch-free-platforms (iteration 4) | AI extension beta · OSS CLI dev tool · narrow B2B SaaS | 100% | 33–50% |
| launch-paid-platforms (iterations 4–5) | small dev-tool budget · B2B newsletter choice · vote service + AppSumo | 100% | 71–86% |

In iteration 3 the free skill still let some invented facts into copy (team roles, UI placement, "not for" lines), scoring 83–100%. The unsupported-claim check (`check_drafts.py --source` plus a required `claims.md`) fixed this in iteration 4.

For the paid skill, iterations 4–5 tightened the checks (ranges and figures in the chat reply must match the plan, no unsourced industry claims in copy, a costed runner-up when fewer than two buys are recommended). Iteration 5 reran only the two affected cases.

## Keeping it current

Platform rules and prices change. Each reference file has a `Last verified` date. When a limit changes, update the reference file and `scripts/limits.json` together. After editing a skill, rebuild its `.skill` package so the upload matches the folder.

## License

[MIT](LICENSE). Both skills are free to use, modify and share.
