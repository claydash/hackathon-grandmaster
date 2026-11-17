# Kiro (Kiroween 2026)

**Event:** https://kiroween.devpost.com/ · deadline **4 Dec 2026, 14:00 PT = 5 Dec 03:30 IST** · $100k+: 1st $30k / 2nd $20k / 3rd $10k; category $5k × 4 (Resurrection, Frankenstein, Skeleton Crew, Costume Contest); Best Startup $10k; Ghost of Kiroween Past $2k; Kiro Crew App $1k; Best Demo $1k; student prizes $1.5k × 4 (all-student teams with proof); Blog bonus (100 × 2,000 credits); Social Blitz (#KiroweenHackathon26) · **stacking: one Overall OR one Category prize + any number of Bonus prizes** · team ≤ 3 · Stage 1 pass/fail on theme fit and Kiro use; Stage 2 has 5 criteria × 20%: Potential Impact, Technological Implementation, Design, Innovation/Idea, Presentation.
**Must:** a working app **built with Kiro** ("insufficient use of Kiro will result in disqualification"); **only new projects started 30 Oct–4 Dec**; public **GitHub** repo with an OSI licence in About; **`/.kiro` at the repo root, NOT gitignored** (specs, hooks, steering); a written explanation of Kiro use (specs, hooks, steering, MCP, powers, PBT, custom agents); a working app URL; video < 3 min, public YouTube, no copyrighted music. Skeleton Crew needs two app folders.
**Tip:** request Kiro credits from the event's Resources tab. The free tier's 50 credits/month run out fast on spec runs.

## Setup
- Sign up at app.kiro.dev (social login or AWS Builder ID). Install the IDE from kiro.dev/downloads; CLI: `curl -fsSL https://cli.kiro.dev/install | bash` (official installer; read it before running).
- **"Kiro user ID" for registration:** location not documented [U]. Check the IDE account/profile or app.kiro.dev, or ask in the event Discord.
- Hello world, 20–30 min: empty folder + `git init` → chat in **Spec** mode → approve `requirements.md` → `design.md` → `tasks.md` → "Run all tasks".

## Primitives to show off
- **Specs:** requirements → design → tasks (Requirements-First or Design-First; Quick Spec skips gates; "Analyze Requirements" finds gaps; run-all executes independent tasks in parallel waves).
- **Steering:** `.kiro/steering/*.md` with front matter modes `always` / `fileMatch` / `manual` / `auto` (`auto` needs `name` + `description`). AGENTS.md is always included.
- **Hooks:** `.kiro/hooks/<name>.json`, `{version:"v1", hooks:[{name, trigger, matcher?, action:{type:"command"|"agent"}}]}`; triggers include PostFileSave, PreToolUse, PostToolUse, Stop.
- **MCP:** a `mcpServers` JSON config (command palette: "Kiro: Open workspace MCP config").

## Working with Claude Code (important)
Judges read `.kiro` and its history to judge **real** Kiro use. Kiro must visibly drive the build: specs, tasks and hooks generated and run in Kiro. Use Claude Code only for supporting work (research, review, video, README), and say so honestly in the write-up. If that split doesn't work for an idea, this event isn't the place for a Claude-built app.

## Gotchas
1. `.kiro` caught by a global gitignore → disqualification. Check `git check-ignore -v .kiro`.
2. Steering front matter must be the very first lines.
3. Malformed MCP JSON fails silently.
4. Custom agents only load steering if `resources` includes `file://.kiro/steering/**/*.md`.
5. Hooks on every save can loop and burn credits; scope them with `matcher`.
6. Projects started before 30 Oct, including Kiroween 2025 ones, are ineligible.

## Proof
Commit `.kiro/` early and often; screenshot or record the spec approval flow; link spec and hook files in the README; show the Kiro UI in the video.
