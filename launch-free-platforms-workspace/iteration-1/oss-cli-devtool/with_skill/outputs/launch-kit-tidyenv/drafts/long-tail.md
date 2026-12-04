# Long tail: newsletters, DevHunt, directories, write-up

Submit Fri 18 Dec (before the holiday slowdown). Reuse these texts.

## One-liner
```text
Clean up .env files and catch committed secrets
```

## Short description
```text
tidyenv is a free, MIT-licensed Go CLI. `tidyenv fix` dedupes, sorts and normalises .env files and keeps .env.example in sync. `tidyenv scan` finds .env files that were ever committed and searches git history for your actual secret values. Single binary, no network calls, pre-commit and CI friendly via `--check`.
```


## Where
| Site | Type | Note |
|---|---|---|
| Golang Weekly | newsletter | Submit the repo via their link-suggestion option, or reply to an issue email. Highest-fit audience. |
| Console.dev | newsletter | Dev-tools newsletter, curated submission form |
| Changelog News | newsletter | Submit news |
| DevHunt (devhunt.org) | launch board | Dev-tool launch platform; free option |
| AlternativeTo | directory | List as an alternative to gitleaks, trufflehog, dotenv-linter |
| Dev.to | write-up | Article below |
| awesome-go | awesome list | Read CONTRIBUTING first; it has quality/age requirements you may not meet yet. Likely a January task. |
| Other awesome lists | awesome list | Search GitHub for `awesome devsecops`, `awesome-cli-apps`. One-line PR in the existing style. |

URLs and policies are unverified (from the skill's directory list), so check each site's current submission page.

## Dev.to article outline (publish Mon 21 Dec)
**Title:** What I learned scanning git history for leaked .env values
1. The incident (short, real)
2. Why "delete the file in the next commit" doesn't work (git objects, forks, clones, CI caches)
3. How to check a repo by hand (`git log --all -- .env`, `git log -S`)
4. Where regex scanners fall short on custom tokens, and the "search for your real values" approach
5. What to do when you find one: rotate first, then `git filter-repo`
6. "I wrapped this up in an open-source CLI, tidyenv" + repo link + pre-commit snippet

Tags: `go`, `security`, `git`, `devops`. Useful on its own even for people who never install tidyenv, which is what makes it shareable.
