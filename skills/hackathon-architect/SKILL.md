---
name: hackathon-architect
description: Phase 4 of hackathon-final-skill. Turns the chosen hackathon idea into hack/SPEC.md (user, problem, click-by-click demo path, must vs nice-to-have, data model, APIs, stack) and hack/PLAN.md (small tasks with done-tests, owners, estimates, demo-path-first order, risk spikes first). Use after the idea is chosen, or when asked to "spec this", "plan the build", "pick the stack" for a hackathon.
---

# Hackathon Architect

Staff-engineer pass. Opus writes this phase. Output: `hack/SPEC.md`, `hack/PLAN.md`, plus a passed risk spike.

## SPEC.md

1. **One-liner:** `<product> helps <user> <do X> by <mechanism>, unlike <current way>.`
2. **Demo path:** the exact sequence judges will see, numbered, with what's on screen at each step and the target time (whole path ≤ 2 min). This is the product's real spec; everything else is optional.
3. **Must-have** (needed for the demo path) vs **nice-to-have** (only after the freeze-ready build). Be ruthless: most hackathon losses come from nice-to-haves eating must-have time.
4. **Real vs mocked:** list each component as real, cached-real, or mocked, and how the demo/README will disclose it.
5. **Stack.** If the event is platform-locked (`PLAYBOOKS.md` §1), the platform supplies the stack; fill in only the gaps. Otherwise default to boring and fast:
   - Web: Next.js (App Router) + TypeScript + Tailwind + shadcn/ui, deployed on Vercel
   - Backend/data: Next.js route handlers or FastAPI; Supabase (Postgres + auth + storage) or SQLite for single-user demos
   - AI: Claude API via `claude-api` skill (latest models, streaming, tool use); structured outputs for anything the UI parses
   - Mobile: Expo. Realtime: Supabase Realtime or WebSockets. Voice: the sponsor's stack if there is one.
   - Pick tech the team already knows; each new tool costs about 1 hour of learning.
6. **Data model and API contracts:** tables/types and endpoint shapes, written as code (TypeScript types or Pydantic) so parallel engineers can build against them.
7. **Architecture diagram** in Mermaid. It goes into the README later.
8. **Failure plan:** for each external dependency, what the demo does if it's slow or down (cache, fallback, retry).
9. **AI quality bar** (if AI is core): a 10-case eval set (input → expected behaviour) in `hack/evals/`, a pass-rate target, and the prompt/model choice. The build runs it after each change to the AI logic.
10. **Smoke test:** copy `templates/smoke_test.py` into the repo and write the demo path as its `STEPS`. This is the definition of "the demo works".

## PLAN.md

- Tasks of **30–90 minutes**, each with: id, title, owner (Eng-1…Eng-5), dependencies, files touched, **done-test** (a command or visible check), estimate.
- **Order:**
  1. Risk spikes (riskiest integration first, 30 min max each)
  2. Walking skeleton: the whole demo path end to end with stubs, deployed
  3. Replace stubs with real logic, demo-path order
  4. UI polish on demo screens only
  5. Nice-to-haves (only if ahead of schedule)
- Mark tasks that can run **in parallel** (they don't touch the same files) so the build phase can fan them out.
- Put the **feature freeze** time and **submission** time on the schedule.

## Gate

The riskiest spike has run and passed (or the fallback idea was triggered); the demo path is written; every task has a done-test. Log `GATE 4 PASSED`.
