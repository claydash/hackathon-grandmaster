# Atlassian Forge (Codegeist 2026)

**Event:** https://codegeist2026.devpost.com/ · deadline **22 Dec 2026, 12:00 PT (23 Dec 01:30 IST)** · $120k · categories Software Teams / Business Teams / Specialized Industries · video **< 5 min**, public YouTube · judges install your app via a **sharing link** · 5 criteria × 20%: Technological Implementation, Design, Potential Impact, Innovation/Idea, Presentation.
**Bonus prizes ($1.5k × 6 winners each):** Rovo Agents, Atlassian MCP, Teamwork Graph, Marketplace-published app. Pick the one or two your build naturally earns. Stacking rules not found; check the rules page.
**Load:** `forge-app-builder` (build), `forge-debugger` (errors), `forge-app-review` (pre-submit), `forge-security-review` (before sharing), `forge-connector` (Teamwork Graph ingestion).

## Setup (start in prep)
- Node 22.x/24.x via nvm (never sudo). `npm install -g @forge/cli` → `forge login` with a **scoped API token** (id.atlassian.com → API tokens → "with scopes" → Forge).
- A free Cloud **developer site** (go.atlassian.com/cloud-dev) or `forge install --demo-site` (90 days). Provisioning time isn't documented, so create it on day 1.
- Hello world: `forge create` (UI Kit or `rovo-agent` template) → `forge deploy` → `forge install` → `forge tunnel`. About 15–30 min with a site ready.

## Architecture choices for a hackathon
- **UI Kit** by default (fast, native look judges like). Custom UI only if the design needs it.
- Storage: KVS (simple) → Custom Entity Store (queryable) → **Forge SQL** (relational; parameterise queries, since Ecoscanner flags SQL injection).
- AI: **Forge LLMs** (`@forge/llm`, "Runs on Atlassian" badge; adding it forces a major version upgrade needing admin approval on installed sites), or **Rovo agents/actions** (`rovo:agent`, `rovo:action`, `rovo:mcp`). An external LLM via egress loses the badge.
- Newest features (Nov 2026 changelog): `requestTeamworkGraph()` (Preview), `global:ui` sidebar (Preview), acting for unlicensed/portal users, inline-bodied Confluence macros. Showcasing the newest feature earns sponsor-judge points.

## Gotchas
1. Manifest changes (scopes, modules, egress) need `forge deploy` **and** `forge install --upgrade`, or you get silent 403s. [U]
2. Egress is blocked unless the domain is allowlisted in `permissions.external.fetch`. [U]
3. `forge tunnel` is dev only. **Judges install production:** `forge deploy -e production`, then test that exact link.
4. Rovo agents pick actions by their **description text**. Poor wording means the action is never called.
5. Sharing link: developer console → Distribution → Sharing → copy the link. The recipient must be a **site admin**, so give judges setup steps. Generating a new link kills the old one. Licensed apps can't be shared by link.
6. Env vars: max 50 plain + 10 secret per environment, 3 KB each.
7. `spawn ts-node ENOENT` → unset `NODE_ENV`. Run commands inside the app directory.

## Proof and submission
Installation link + config steps in the submission; explain how the app meets the Forge + product requirement; video < 5 min that shows the app *inside* Jira/Confluence. Run `forge-app-review` and `forge-security-review` before generating the final link.
**Winner pattern:** the 2025 Software Teams winner was a narrow, secure tool living inside Jira (`hackathon-grandmaster/CASES.md` #30).
