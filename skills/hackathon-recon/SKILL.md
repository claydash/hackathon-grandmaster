---
name: hackathon-recon
description: Phase 1 of hackathon-final-skill. Analyses every angle of a hackathon before any idea is chosen (rules, judging criteria and weights, each judge, prizes and stacking, sponsors and their APIs, past winners, submission format, constraints, theme subtext, crowd behaviour) and writes hack/RECON.md ending in a win thesis. Use when starting a hackathon, given a hackathon link, or asked "analyse this hackathon", "who are the judges", "what wins here".
---

# Hackathon Recon

Goal: know the event better than any other team before writing a line of code. Output: `hack/RECON.md`.

## How to run it

1. Collect sources: the event page, rules/FAQ, Devpost/ETHGlobal/lablab page, Discord or Slack announcements (ask the user to paste them if they're behind a login), sponsor docs, and judges' LinkedIn/X pages.
2. Split the checklist across **3–4 parallel Sonnet subagents** (A: rules + submission; B: judges; C: prizes + sponsors; D: past winners + crowd). Give each the event links and its checklist section only. Each returns rows with a source link or "not found".
3. Merge the results, resolve conflicts (the official rules page wins), and write the thesis yourself.

## Where to look (search recipes)

- **Devpost:** the event's Overview, Rules, Prizes and Judges sections; the **Updates** and **Discussions** tabs (rule clarifications); `<event>.devpost.com/project-gallery` (once open, see what rivals are building); the previous edition's gallery, filtered to winners; `devpost.com/software/search?query=<theme>` for similar past winners.
- **ETHGlobal:** `ethglobal.com/showcase` filtered by event and prize; partner prize pages for each sponsor's exact criteria.
- **lablab.ai / MLH:** event page, past event galleries, sponsor challenge briefs.
- **Platform-locked events:** the platform's changelog for the last 3 months (what they'll want showcased), sample apps, developer forum threads about the hackathon, and the app approval or listing requirements.
- **Judges:** their X/LinkedIn posts from the last 6 months, products they've built or invested in, and any "what I look for" talks or threads.
- **Reddit/X/Discord:** blocked or behind login? Search through a search engine (`site:` queries), or ask the user to paste threads. Never claim to have read what you couldn't open.

## Checklist (fill every row; write "not found" rather than guessing)

**A. Rules and logistics**
- Eligibility (location, student status, age), team size limits, solo allowed?
- Allowed tools: AI coding assistants, pre-existing code or templates, open-source libraries
- IP, licence and ownership terms; any open-source requirement
- Disqualification triggers; code-of-conduct items that affect the build
- Deadline with time zone; check-in and judging times; is there an in-person expo?
- Submission format: required fields, video length limit, repo visibility, deployment requirement, slides, team member listing

**B. Judges and judging**
- Exact criteria and their weights (quote them). If there are no weights, assume equal weights and say so.
- Each judge: role, company, what they've built or funded, their recent public posts, and a likely bias ("rewards technical depth", "cares about real users", "sponsor wants API usage").
- Judging format: live pitch, async video, expo table, or mixed. Minutes per team. Q&A?
- What do judges at this event say they are tired of? (Look for blog posts, X threads, past feedback.)

**C. Prizes and sponsors**
- Every prize: track, sponsor, amount, requirements. Mark which ones can **stack** on one build.
- Expected value per prize ≈ amount ÷ estimated number of competing teams in that track.
- Sponsors: API/SDK, free credits and how to claim them, rate limits, docs quality, sample apps, and what they are trying to promote this quarter (check their recent launches).

**D. Past winners and the crowd**
- The last 2–3 editions of this event and 3–5 similar events: winning projects, their one-line pitch, stack, demo format, and why they won (judge quotes if available).
- Patterns: what kinds of projects win here (polish vs depth vs social impact vs novelty).
- Crowd forecast: the 5 ideas most teams will build given this theme. These are the ideas to avoid or to beat clearly.

**E. Event type**
- Which `PLAYBOOKS.md` sections apply (list the numbers), and the 2–3 playbook rules that matter most here

**F. Constraints**
- Hours left, team members and their real strengths, machines, paid API keys available, budget, data access.

**G. Beyond the list**
- Theme subtext: what is the organiser really trying to promote?
- Timing: news in this space this month that judges will have in mind
- Unfair advantages: anything the user has (domain knowledge, data, existing users, network) that other teams don't
- Risks: flaky sponsor APIs, venue Wi-Fi, account approval delays (start these now)

## Close with

```
## Win thesis
<One paragraph: which prize(s) to target, what judges here reward, the type of project that wins, what to avoid, and our unfair advantage.>

## Do now
<Account signups, API key requests, credit claims: anything with a waiting time.>
```

Gate: every row is filled or marked "not found", every fact has a link, and the thesis is written. Log `GATE 1 PASSED` in `hack/LEDGER.md`.
