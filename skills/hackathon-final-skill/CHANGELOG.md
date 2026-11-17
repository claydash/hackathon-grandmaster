# Changelog

## v1.3.0 — 2026-11-17 — skill-first + multi-event
- **Skill-first rule** (main SKILL.md operating rules + PROMPT hard rule 9): search for the best existing skill (skills.sh installs + GitHub stars, official vendors first), vet, install, then use it with Claude's own knowledge, adding fixes as overlays. New `hackathon-skill-scout` with `scout.py` (per-query ranking, star lookup, verdicts) and `REGISTRY.md`.
- Installed + vetted official vendor sets: firebase/agent-skills (13), atlassian/forge-skills (7), remotion-dev/skills (13). Audit: no unpinned downloads (Forge scanners are checksum-pinned); vendor files left unedited so updates work.
- New `hackathon-portfolio` (`portfolio.py` + `events.csv` seeded with the user's 7 events from their official rules pages: IST deadlines, prizes, blockers).
- New `hackathon-platforms`: Forge, Firebase hybrid, Kiro, QNX, plus Cognizant / Deck the Pixels / HETIC, each with the event's exact proof and submission rules.
- New `hackathon-video` (Remotion or bundled ffmpeg; no system ffmpeg on this Mac) and `hackathon-afterglow` (portfolio entry, posts via the user's skills, sponsor note).
- Evidence: 4 research agents (7 Devpost rule sets; Forge + Firebase docs; Kiro + QNX docs) and a registry search, 2026-11-17. Key corrections: Firebase closes 1 Dec 03:30 IST; Kiroween only accepts projects started 30 Oct+ and needs `/.kiro` committed; HETIC is students-only, teams of 2–4.

## v1.2.0 — 2026-11-17 — GM persona
- New `hackathon-grandmaster` (GM): `PROMPT.md` (the brief), `PLAYBOOK.md` (12 triggered thinking moves, 13 build rules, winning instincts), `CASES.md` (30 sourced tier-1 winners + pattern counts + anti-patterns), `SOURCES.md` (25 tagged sources; unsourced people are explicitly excluded).
- Evidence: 3 parallel research passes (winning projects; serial winners and judges; elite coders and builders), 2026-11-17.
- Wired in: GM is active in every phase by default; ideation Lens E + 7 GM idea filters; council lead writes as GM; self-improve grows CASES.md.

## v1.1.0 — 2026-11-16 — refinement pass
- New `hackathon-prep` skill (Phase -1: waiting-time items, rules on pre-existing code, tooling, recording). Evidence: Playwright's browser was missing on this Mac during testing; the Kiroween form needs a platform ID.
- New `PLAYBOOKS.md`: 10 event-type playbooks. Evidence: the user's events are mostly multi-week online Devpost and platform-locked (Codegeist/Forge, Firebase, QNX, Kiroween, Cognizant); v1.0 assumed a 24–48h sprint.
- New scripts: `schedule.py` (tiers + hour caps + online milestones), `score_ideas.py` (deterministic ranking, blind-scorer gaps), `check_pack.py` (consistency).
- New templates: engineer brief, two reviewer briefs, Playwright `smoke_test.py` (tested pass + fail), `ideas.csv`.
- Fixes: phase budgets summed to 101% (Demo+submit 15% → 14%); idea scoring let internal factors (3.5) swamp official criteria (1.0), rebalanced to about 50/50 with a warning.
- Independent review (Sonnet, 15 findings, all fixed): Gate 5 for online-long now needs a rough video + README + draft submission; platform-locked proof route when there is no public URL (login state, scripted CLI check, recorded run, judge access); prep/build no longer assume Next.js/Vercel; standard tier defaults to 16h/day (sleep); ideation counts per tier with the gate tied to the tier; `hack/` kept out of public repos (.gitignore snippet); scorer handles case, blanks, trailing commas, unknown weights; check_pack also checks the LEDGER template; gates 7a/7b + resume order; judge bar 8 → 7 with a 2-round cap; submission rows for platform proof, licence visibility, built-with, private files; video recipe (`smoke_test.py --record`, screencapture, ffmpeg); hook spoken over the product in the first 10s; council and blind scorers skipped for sprints or ≤ 3 survivors; check_pack dropped from prep; lighter gate logging. smoke_test: domcontentloaded + retries, press/upload/sleep, auth state, JS errors as warnings unless --strict.
- Upgrades: recon search recipes; ideate winning traits and anti-patterns; council sprint mode; architect eval set + smoke test; build daily cadence and human teammates; review 2 async/video mode; demo Raskin/Duarte frameworks and plain-English rule; submit silent-failure verification; self-improve pack check and results-day reminder.

## v1.0.0 — 2026-11-16 — initial build
- Created pack: hackathon-final-skill (orchestrator + PROMPT.md) and 10 phase skills: recon, research, ideate, council, architect, build, double-review, demo, submit, self-improve.
- Vendored karpathy-guidelines (MIT) and webapp-testing (Apache-2.0).
- Seeded LEARNINGS.md from public judge/winner advice (see SOURCES.md).
- Evidence: research pass on X and the web, Nov 2026 (Reddit blocked the search crawler; used mirrors/roundups).
