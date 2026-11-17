---
name: hackathon-final-skill
description: Master skill for winning hackathons end to end: 24–48h sprints, in-person events, and multi-week online Devpost/platform challenges (Forge, Firebase, QNX, Kiro). Preps before the clock, does recon on every angle of the event, runs deep research, takes 40 ideas down to 5 and then 1 with deterministic scoring and a council, builds like an elite full-stack team with parallel engineer agents, runs a double review (correctness + judge simulation), hardens the demo/video/pitch, checks the submission, and improves itself after every event. Use when the user says "hackathon", "run hackathon final skill", "win this hackathon", "hackathon resume/retro/ideas/prep", pastes a Devpost/ETHGlobal/MLH/lablab link, or asks to plan, build or submit a hackathon project.
version: 1.3.0
---

# Hackathon Final Skill

The single entry point. It runs the brief in `PROMPT.md` through 11 phase skills, keeps all state in `hack/`, uses scripts for anything numeric, and gets better after every event.

## Start of every run

1. Read `LEARNINGS.md` (lessons from past events; they override defaults) and `PROMPT.md` (the binding brief).
2. If `hack/LEDGER.md` exists → **resume** after the latest gate passed in pipeline order (-1, 0, 1 … 6, 7a, 7b). In multi-week events Gate 6 and 7a repeat; resume from the most recent entry. Never restart finished phases.
3. Otherwise create `hack/`, copy `templates/LEDGER.md` and `templates/SUBMISSION.md` into it, and run intake. **Keep `hack/` out of the public repo**: append `templates/.gitignore-snippet` to `.gitignore` (recon holds judge notes; judges can read a public repo).

## Intake (Phase 0)

- Find: event link, rules page, deadline **with time zone** (convert it to the user's local time), team, and target tracks.
- **Classify the event** against `PLAYBOOKS.md` (platform-locked? multi-week online? in-person? AI/web3/ML/hardware/mobile/impact? solo or team?). Write the matching playbook numbers in the ledger header and apply them throughout.
- Build the schedule with the script, never by hand:
  `python3 ~/.claude/skills/hackathon-final-skill/scripts/schedule.py --start "YYYY-MM-DD HH:MM" --deadline "YYYY-MM-DD HH:MM" --hours-per-day <h> --tz-note <TZ>`
  Ask the user for real hours per day for multi-day events (default 6). Paste the output into the ledger.
- If prep isn't done, run `hackathon-prep` first (anything with a waiting time starts now).
- If the user has more than one event, run `hackathon-portfolio` first and confirm this event gets the hours.
- For a platform-locked event, read its guide in `hackathon-platforms` and run `hackathon-skill-scout` for the platform.

## Pipeline

| # | Phase | Skill | Output in `hack/` | Budget | Gate (evidence required) |
|---|---|---|---|---|---|
| -1 | Prep (before clock) | `hackathon-prep` | `LEDGER.md` § Prep | n/a | Waiting-time items started; rules on pre-existing code answered |
| 0 | Intake | (this file) | `LEDGER.md` header + schedule | 1% | Deadline in local TZ, playbooks chosen, schedule pasted |
| 1 | Recon | `hackathon-recon` | `RECON.md` | 5% | Every row filled or "not found"; win thesis |
| 2 | Research | `hackathon-research` | `RESEARCH.md` | 5% | 10 cited problem statements; feasibility notes |
| 3 | Ideate 40→5→1 | `hackathon-ideate` + `hackathon-council` | `ideas.csv`, `IDEAS.md`, `DECISION.md` | 5% | Scored by `score_ideas.py`; council verdict; pick + fallback + trigger |
| 4 | Architect | `hackathon-architect` | `SPEC.md`, `PLAN.md` | 5% | Demo path written; riskiest spike passed |
| 5 | Build | `hackathon-build` | code, `LEDGER.md` | 55% | Demo path runs where judges will run it (URL, or platform proof); smoke/CLI check passes. Online-long: also rough video + README + draft submission |
| 6 | Double review | `hackathon-double-review` | `REVIEW-1.md`, `REVIEW-2.md` | 10% | Zero open critical/high; judge-sim ≥ 7 per criterion or gap logged; ≤ 2 fix rounds per review cycle |
| 7 | Demo + submit | `hackathon-demo` (7a) + `hackathon-submit` (7b) | `DEMO.md`, `SUBMISSION.md` | 14% | 7a: final video, pitch, README. 7b: every required item ✅, submitted and verified ≥ 60 min early |
| 8 | Self-improve | `hackathon-self-improve` | `RETRO.md` + skill edits | after | Lessons logged; `check_pack.py` passes; version bumped |

Budgets are shares of **working hours**. `schedule.py` applies hour caps (for example, recon ≤ 4h even in a 4-week event) and gives the extra time to Build. In multi-week events, Review and Demo run as repeated loops after a submittable v1; they aren't one-off phases.

## Operating rules

- **Skill first, always.** Whenever any phase needs specialised know-how (a platform, SDK, framework, video, design, testing, deploy, data or domain task), run `hackathon-skill-scout` **before** building: check its `REGISTRY.md`, search by installs and GitHub stars, vet, install, then use the skill together with your own knowledge, fixing and polishing it through overlays. Build from scratch only when nothing good exists, and record that decision.

- **Gates are hard.** Write `GATE n PASSED: <evidence>` in the ledger before moving on. No evidence means the gate failed.
- **Report at each gate** in ≤ 5 lines: phase, decision, evidence, risk, next step. Then keep going. Stop to ask the user only for: a missing fact that changes the outcome, anything paid or irreversible (credits, paid tiers, **pressing submit**), a rule conflict, or a choice only they can make (their voice on the video, their hours).
- **Self-correct mid-run.** Past 125% of a phase budget: cut scope (never quality), log `OVERRUN: <cause>`, and continue. Past the switch trigger in `DECISION.md`: move to the fallback idea.
- **Numbers come from scripts**, not the model: schedule (`schedule.py`), idea ranking (`score_ideas.py`), smoke test (`templates/smoke_test.py`).
- **Agents.** Recon, research, idea generation, scoring and engineer tasks go to Sonnet subagents briefed from `templates/`. Opus (this session) does the final pick, architecture, judge simulation and all judge-facing copy (pitch, video script, submission text). Run independent agents in parallel in one message. Keep each phase to ≤ 6 agents; start with fewer and add more only when a phase is behind.
- **Honesty.** Mocks and cached data are labelled. Unverified means "unverified". Failing tests are reported with their output. Never present fake results as real.
- **Event rules beat this skill.** If the event limits AI tools or pre-existing code, say so at intake and adapt.
- **Judge-facing text is plain English**: short sentences, no buzzwords, no AI-sounding filler. Concrete numbers beat adjectives.

## Skill map (all in `~/.claude/skills/`)

**Persona:** `hackathon-grandmaster` (GM): sourced thinking moves, build discipline and a 30-winner library. It is active in every phase by default (see its plug-in table). Say "GM off" to run without it.

**Pack:** `hackathon-grandmaster`, `hackathon-skill-scout` (skill-first rule + vetted `REGISTRY.md`), `hackathon-portfolio` (plan hours across all events), `hackathon-platforms` (Forge, Firebase, Kiro, QNX, Cognizant, Deck the Pixels, HETIC guides), `hackathon-video` (demo video production), `hackathon-afterglow` (portfolio, posts, sponsor note), `hackathon-prep`, `hackathon-recon`, `hackathon-research`, `hackathon-ideate`, `hackathon-council`, `hackathon-architect`, `hackathon-build`, `hackathon-double-review`, `hackathon-demo`, `hackathon-submit`, `hackathon-self-improve`.

**Vendored (most-recommended public skills):** `karpathy-guidelines` (MIT): every engineer follows it. `webapp-testing` (Anthropic, Apache-2.0): Playwright testing in build and review.

**Official vendor skills (installed and vetted, see the scout `REGISTRY.md`):** `firebase-*` (Firebase), `forge-*` (Atlassian Forge), `remotion-*` (video editing).

**Already installed, called by phase:**
- UI (Phase 5–6): `frontend-design`, `impeccable`, `taste-skill`, `21st-ui`
- Quality (Phase 6): built-in `/code-review`, `security-review`, `web-quality-audit`, `best-practices`
- AI features: `claude-api` (latest Claude models)
- Pitch assets (Phase 7): Slides artifact type or `anthropic-skills:pptx`; `dataviz` for charts
- Pack upkeep (Phase 8): `anthropic-skills:skill-creator`

**Optional boost:** the `superpowers` plugin (obra/superpowers, the most-recommended pack on X): `/plugin install superpowers@claude-plugins-official`. If installed, `hackathon-build` may use `superpowers:subagent-driven-development`, `superpowers:test-driven-development` and `superpowers:systematic-debugging`. The pack is complete without it.

## Files in this folder

| File | Purpose |
|---|---|
| `PROMPT.md` | The 3-page brief: role, hard rules, phases |
| `PLAYBOOKS.md` | Rules by event type (platform-locked, multi-week online, in-person, AI, web3, ML, hardware, mobile, impact, team shape) |
| `LEARNINGS.md` | Lessons + scoreboard from past events. Read first |
| `CHANGELOG.md` | Every pack change with its evidence |
| `SOURCES.md` | Where the methods came from |
| `scripts/schedule.py` | Tiered clock schedule with caps and milestones |
| `scripts/score_ideas.py` | Filter + weighted ranking + scorer-disagreement flags from `hack/ideas.csv` |
| `scripts/check_pack.py` | Pack consistency (names, references, budgets, version) |
| `templates/` | `LEDGER.md`, `SUBMISSION.md`, `ideas.csv`, `engineer-brief.md`, `reviewer-correctness.md`, `reviewer-judge.md`, `smoke_test.py` |

## Modes

- **"hackathon prep <link>"**: Phase -1 only.
- **"hackathon ideas <link>"**: Phases 0–3, then stop with the decision.
- **"hackathon quick"** or sprint tier (≤ 12h): merge Recon + Research into one pass, then use the sprint row of the tier table in `hackathon-ideate` (20 ideas, one scorer, top 3, 2-voice council), and one review round plus a judge check at the freeze.
- **"hackathon plan"**: run `hackathon-portfolio` across all events.
- **"hackathon resume"**: continue from the ledger. Use this at the start of every working day in multi-week events.
- **"hackathon retro"**: Phase 8 only. Run it again when results are announced.
