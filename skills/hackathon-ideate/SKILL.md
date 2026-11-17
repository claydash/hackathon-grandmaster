---
name: hackathon-ideate
description: Phase 3 of hackathon-final-skill. Generates 40 distinct hackathon ideas, removes those failing hard filters, scores survivors on the event's weighted judging criteria plus demo wow, feasibility and prize stacking, writes cases for the top 5, then runs hackathon-council to pick one winner and a fallback. Outputs hack/IDEAS.md and hack/DECISION.md. Use when asked for hackathon ideas, "top 40", "narrow to 5", or "what should we build".
---

# Hackathon Ideate: 40 → 5 → 1

Input: `RECON.md`, `RESEARCH.md`, `LEARNINGS.md`. Output: `hack/IDEAS.md`, `hack/DECISION.md`.

## Counts by tier (the gate uses the row for this event)

| Tier (from `schedule.py`) | Ideas | Scorers | Finalists | Council |
|---|---|---|---|---|
| sprint (≤ 12h) | 20 | 1 (you) | 3 | 2 voices (Pragmatist + Judge-Proxy) |
| standard (12–72h) | 40 (30 if solo and behind) | 2 blind | 5 | 4 voices |
| online-long | 40 | 2 blind | 5 | 4 voices |

If 3 or fewer ideas survive the filters, skip the blind scorers and the council: write the cases and decide.

## Step 1: Generate ideas (spread, not repetition)

Use 4 parallel Sonnet subagents, each giving a quarter of the idea count. Give each a different lens so the list doesn't collapse into one idea:
- **Lens A, sponsor-first:** what would make each sponsor's API look best?
- **Lens B, pain-first:** the 10 problem statements from research
- **Lens C, wow-first:** what demo moment would make a judge say "wait, show that again"? (live voice, real-time, physical-world, agent doing a real task, before/after)
- **Lens D, contrarian:** the opposite of the crowd forecast in recon; overlooked users; unglamorous but valuable problems
- **Lens E, GM** (`hackathon-grandmaster`): 8 extra ideas built from the winner patterns in its `CASES.md`: bounded AI, real-world input, proof against reality, real stakes, a real user already in reach

Each idea is one row in `hack/ideas.csv` (copy `templates/ideas.csv`): id, name, user, problem, wow, sponsor_tech, lens. Mirror it as a readable table in `IDEAS.md`.

**What winning ideas tend to have** (brief every generator with this):
- One specific user with a painful, frequent problem (name the person, not "businesses")
- A wow moment that is *visible*: something happens live that the judge didn't think was possible yet
- Deep use of the sponsor's newest feature, not a token API call
- A before/after that makes the value obvious in one sentence
- A credible path to real use after the event

**Anti-patterns (score feasibility/judge fit low, or cut):** a generic chatbot over documents; an "AI for X" dashboard with no action; a to-do, notes or habit app; anything needing data you don't have; ideas whose wow needs a long setup explanation; the crowd forecast from recon without a sharp twist.
Remove near-duplicates (same user + same mechanism) and top up to the tier's count.

## Step 2: Hard filters (pass/fail; one fail means the idea is cut)

1. **Demoable end to end** in ≤ 60% of the build time with this team's skills
2. **Rule-compliant** (AI use, pre-existing code, track requirements)
3. **Uses required tech** for the targeted prize(s)
4. **Not a plain clone** of a known product or of the crowd forecast, unless it has a sharp new angle stated in one line
5. **Has a visible "wow" within the first 30 seconds of the demo**

Then apply GM's 7 idea tests (`hackathon-grandmaster/PLAYBOOK.md`, Layer 3) as filters 6–12: 30-second explanation, complete loop, hard evidence, not a thin wrapper, survives Q&A, sponsor looks good, real domain pain. Add them as `f_` columns in `ideas.csv`.

Show the filter table: idea × filter → ✅/❌, plus the survivors count.

## Step 3: Weighted score

Columns: each official judging criterion at its official weight (equal weights if none are given), plus these internal factors:
- Demo wow (0.3), Feasibility/risk (0.3), Prize stacking (0.1), Judge fit from recon (0.1), Unfair advantage (0.1); add Platform depth (0.2) for platform-locked events
- Official criteria sum to 1.0 and internal factors to about 0.9–1.1, so **the event's own criteria carry about half the score**. The script warns if internal factors outweigh them.

Score 1–10. Before scoring, **write anchors** for each criterion (what a 3, 6 and 9 look like at this event) in `IDEAS.md`, so scores are consistent and Review 2 can reuse them.

Have 2 independent Sonnet scorers fill the filter columns and the `_a`/`_b` score columns blind (each sees the anchors and ideas, not the other's scores). Fill `prize_stack`, `judge_fit` and `unfair_adv` yourself from recon. Then rank with the script. Never add up scores by hand:

```
python3 ~/.claude/skills/hackathon-final-skill/scripts/score_ideas.py hack/ideas.csv --top 5 \
  --weights "<crit1>=<w1>,<crit2>=<w2>,...,demo_wow=0.3,feasibility=0.3,prize_stack=0.1,judge_fit=0.1,unfair_adv=0.1"
```

Official weights go in as published, scaled to sum to 1. For platform-locked events, add `platform_depth=0.2`. Settle every flagged disagreement with a written reason, edit the CSV and re-run. Paste the script output into `IDEAS.md`.

## Step 4: Top 5 cases (you write these)

For each of the top 5, half a page:
- **Demo story** in 5 sentences (what judges see, in order)
- **Architecture** in 3 lines (front end, back end, AI/data, sponsor APIs)
- **Biggest risk**, and **the kill test**: the one spike that would prove it can't work (run it if it takes under 15 min)
- **Prizes** it can stack
- **Why it beats the crowd**

## Step 5: Council → decision

Run `hackathon-council` on the top 5. Then write `hack/DECISION.md`:

```
Pick: <idea>  Fallback: <idea>  (switch to fallback if <specific trigger> by <clock time>)
Why it wins: <3 bullets tied to criteria>
Strongest dissent: <quote> → how we address it
Prizes targeted: <list>
Kill tests run: <results>
```

Gate (counts from the tier table): ideas listed, filter table, score table with anchors, finalist cases, council verdict (if required by the tier), pick + fallback + switch trigger. Log `GATE 3 PASSED`.
