---
name: hackathon-portfolio
description: Plans hours across several hackathons at once. Keeps events.csv (deadline in IST, reachable prizes, win chance, hours needed, blockers) for every event the user has entered, picks the set with the best expected value that fits before each deadline, prints a week-by-week plan, flags clashes and blockers (team needed, missing IDs), and checks whether any work can be shared across events under their rules. Use when the user has more than one hackathon, asks "which hackathon should I do", "plan my hackathons", "where should my hours go", registers for a new one, or each Monday to re-plan.
---

# Hackathon Portfolio

Seven events with overlapping deadlines lose to focus. This skill decides where the hours go.

## Run it
```
python3 ~/.claude/skills/hackathon-portfolio/portfolio.py ~/.claude/skills/hackathon-portfolio/events.csv \
  --start "<now, YYYY-MM-DD HH:MM IST>" --hours-per-week <real hours>
```
Ask the user for **real** hours per week (exams, internship and job search count). Paste the output, then give a 5-line recommendation: what to do this week, what to drop, and which blocker to clear today.

## Keep `events.csv` true
- **New registration:** add a row from the event's rules page (deadline converted to IST; `reachable_usd` = the prizes one build can realistically take **under the event's stacking rule**).
- **After recon** of an event: update `p_win` (start low: 0.02–0.10 for open online events; higher for niche spec or student events) and `hours_needed` (from the `schedule.py` plan).
- **After submitting:** set status `submitted` and drop it from planning. **After results:** status `won`/`lost`, and feed the outcome to `hackathon-self-improve` so estimates calibrate.
- `blocker` is only for things that stop entry (no team, a missing account ID). Prep tasks go in `notes`.

## Sharing work across events (check the rules every time)
- One codebase rarely serves two events: each requires different tech (AI Logic, Kiro, QNX, Forge, the agentic-web spec), and some require work created inside their window (Kiroween from 30 Oct; Deck the Pixels newly created). Most rules don't address submitting the same project elsewhere. Treat it as **not allowed unless the rules say so**, and never submit identical work twice.
- What *can* be shared: research, the GM case library, your design system, demo/video templates, and skills you got good at (for example agent design for both Cognizant and HETIC).

## Decision rules
- Highest **$/hour** first, but never start an event you can't finish: a half-built entry is worth $0.
- Deadlines inside 7 days get protected hours; don't split a week across more than 2 builds.
- Cheap, no-code entries (Deck the Pixels) fill gaps between builds.
- Re-plan every Monday, or whenever an event slips past its schedule by more than 25%.
