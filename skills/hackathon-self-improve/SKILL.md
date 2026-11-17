---
name: hackathon-self-improve
description: Phase 8 of hackathon-final-skill. The self-improving loop. After every hackathon (and at each phase gate, in light mode) it compares predicted vs actual (time per phase, judge scores vs the real result, which ideas won elsewhere), extracts evidence-backed lessons into hackathon-final-skill/LEARNINGS.md, applies small, specific edits to the named skill files, records them in CHANGELOG.md with a version bump, and prunes lessons that stop holding. Use after a hackathon ends, after results are announced, when the user says "retro", "improve the skills", "what did we learn", or at a gate with an OVERRUN logged.
---

# Hackathon Self-Improve

The pack gets better only from evidence. This skill turns each event into specific changes to specific files.

Pack folder: `~/.claude/skills/`. Ledger: `~/.claude/skills/hackathon-final-skill/LEARNINGS.md`. Log: `.../CHANGELOG.md`.

## Light mode (at every phase gate, 2 minutes)

Add `| budget <x> | actual <y>` to the gate's ledger line. Add a `surprise:` note only when something surprised you. Anything that ran past 125% of budget, any skipped step, or any step that added no value is flagged `RETRO-CANDIDATE`.

## Full retro (after the event, and again when results come out)

### 1. Collect evidence → `hack/RETRO.md`
- Time per phase: predicted vs actual (from the ledger)
- Our judge-simulation scores (`REVIEW-2.md`) vs the **real result** and any judge feedback (ask the user to paste it)
- Which projects won, and why (check the winners' gallery). Compare their ideas with our 40: were they on our list? Where did we score them? **Add every winner to `hackathon-grandmaster/CASES.md`** (same columns, with sources) and re-count its patterns table.
- Every `RETRO-CANDIDATE`, `OVERRUN` and `Ruling` from the ledger
- What the user says went well or badly (ask in one message)

### 2. Extract lessons (each must pass all 3 tests)
- **Specific:** names the phase and the exact behaviour ("Recon missed that judging was async video-only", not "do better recon")
- **Evidenced:** points to a ledger line, a score gap, judge feedback or a winner comparison
- **Actionable:** maps to an edit in a named skill file, or a new row in `LEARNINGS.md`

### 3. Apply
- **Rule-level lessons** (true across events) → edit the skill file directly (add a checklist row, change a budget, sharpen a filter or anchor). Make the smallest edit that fixes it. Never rewrite a whole skill from one event.
- **Context-level lessons** (true for an event type, sponsor or judge style) → add to `LEARNINGS.md` under the right heading, with the event name and date.
- **Calibration:** if judge-simulation scores were off by ≥2 points versus the real outcome, update the score anchors guidance in `hackathon-ideate` and the judge brief in `hackathon-double-review`.
- **Time budgets:** if a phase overran in 2+ events, change its % in `hackathon-final-skill/SKILL.md` and `PROMPT.md` together. Keep them in sync.
- **New skill:** if the same gap recurs in 2+ retros, draft a new sub-skill with `anthropic-skills:skill-creator`, add it to the skill map in `hackathon-final-skill/SKILL.md`, and note it in the changelog.

### 4. Guard rails
- Show the user every proposed edit as a diff summary before applying it (one message, all edits). Apply on approval, or immediately if they said "apply".
- One event = at most ~5 edits. Prefer the highest-impact ones.
- Never delete a lesson that has worked in an earlier event because of a single counter-example. Mark it `CONTESTED (event, date)` instead; remove it after 2 contradictions.
- Every 5 events: prune `LEARNINGS.md`, merging duplicates and removing lessons that are now built into the skill files.

### 5. Verify the pack

Run `python3 ~/.claude/skills/hackathon-final-skill/scripts/check_pack.py`. It must print PASS (names, references, budgets in `schedule.py`/`SKILL.md`/`PROMPT.md`, version vs changelog). Fix any failure before finishing. Budget changes are made in `schedule.py` first, then mirrored in the other two files.

### 6. Record
- `CHANGELOG.md`: `## vX.Y.Z — YYYY-MM-DD — <event>` with each edit: file, change, evidence. Patch bump = wording, minor = new checklist row/rule, major = phase or pipeline change. Update `version:` in `hackathon-final-skill/SKILL.md`.
- `LEARNINGS.md`: new lessons, each with `(event, date, evidence)`.
- Results table at the top of `LEARNINGS.md`: event | date | placed | prize | judge-sim score | real outcome. This is the pack's scoreboard.

### 7. Close the loop on results

Results often come out weeks after submission. Write the results date in the ledger and offer the user a reminder for that day (with `/schedule` or a cron job) that runs `hackathon retro` with the real outcome. The calibration step (judge-sim vs real result) is the most valuable lesson the pack gets.
