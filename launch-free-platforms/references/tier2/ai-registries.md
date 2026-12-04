# AI tool directories & agent registries — checklist

Last verified: 2026-12 (from general knowledge — this space changes fastest of all; verify every listing before submitting)

Covers: AI tool directories (There's An AI For That, Futurepedia, Toolify, etc.), MCP server registries, Claude skill/plugin registries, GPT Store, Hugging Face Spaces.

## AI tool directories
Most accept a form submission; many charge for fast-track or featured placement and offer free listing with a long queue. Prioritise the 3–5 with real traffic for the product's niche rather than paying for dozens. Full list with URLs in `../tier3-directories.csv` (filter `best_for` contains `ai`).

Prepare once, reuse everywhere:
- [ ] Name, one-liner (≤60 chars), 150-word description
- [ ] Category and tags (task-focused: "meeting notes", "image upscaling")
- [ ] Pricing model: free / freemium / paid / open source — directories filter by this
- [ ] Logo (square, 512×512) and 1–3 screenshots (16:9)
- [ ] Demo video link

## MCP servers
- [ ] Publish to the **official MCP Registry** (registry.modelcontextprotocol.io) with a `server.json`; package on npm/PyPI/Docker so clients can install it
- [ ] Add to community directories and awesome-mcp lists (open a PR)
- [ ] README: what tools it exposes, a one-line install config for Claude Desktop / Claude Code / Cursor, required env vars, example prompts
- [ ] If the Product Hunt connector is available, `search_mcp_servers` shows how similar servers are positioned

## Claude skills & plugins
- [ ] Public GitHub repo with `SKILL.md` (frontmatter `name` + a description that says *when* to use it)
- [ ] Listed on skills registries (e.g. skills.sh — installable via `npx skills add <owner>/<repo>`) and community marketplaces; aggregators often index public repos automatically
- [ ] For plugins: a `.claude-plugin/marketplace.json` so users can `/plugin marketplace add <owner>/<repo>`
- [ ] README shows an example prompt and the output it produces

## GPT Store
- Requires a verified builder profile; name, description, conversation starters and a logo. Usage drives ranking.

## Hugging Face Spaces
- A free Gradio/Streamlit demo is great for ML models and AI tools — link it from the README, Show HN and Product Hunt. Spaces can trend on the HF homepage.
