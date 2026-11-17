---
name: hackathon-research
description: Phase 2 of hackathon-final-skill. Deep, cited research on the problem space behind each hackathon track (real user pain, existing products and gaps, open datasets and APIs, technical feasibility, sponsor API limits) written to hack/RESEARCH.md with verified and inferred facts kept apart. Use after hackathon-recon, or when asked to "research this track", "is this feasible", "what exists already" during a hackathon.
---

# Hackathon Research

Goal: find the real problems worth solving and prove what is buildable in the time available. Output: `hack/RESEARCH.md`.

## Method

1. **Frame the questions** from `RECON.md`: for each track you're targeting, write 3–5 research questions. Example: "What do people who build X complain about most?" or "Which open datasets cover Y?"
2. **Fan out in parallel.** Use one Sonnet subagent per track or question cluster. Brief each with the questions, the time box (15–25 min) and the source list below. Each returns findings as `claim | source link | verified/inferred`.
3. **Sources, in order of signal:**
   - User pain: Reddit and Hacker News threads, app store and G2 reviews, GitHub issues on popular repos, Stack Overflow, X complaints. (Reddit blocks some crawlers. Use search-engine results, old.reddit mirrors, or ask the user to paste threads.)
   - What exists: Product Hunt, YC company list, GitHub topics, Devpost project gallery (search the theme), sponsor showcases
   - Data and APIs: sponsor docs, public datasets (Kaggle, Hugging Face, data.gov, government open data), free API tiers
   - Technical: official docs, quickstarts, and known-issue pages for each API you might use. Note rate limits, latency and auth steps.
4. **Feasibility spike list.** For each candidate integration, write the 10-minute test that proves it works ("call API X with key, get Y back"). Run the riskiest ones now if keys are available.
5. **Synthesis (you, not a subagent):** the 10 sharpest problem statements, each tied to evidence, and a "what's surprisingly easy now" list (new APIs or model abilities that make a hard thing buildable in a weekend).

## Rules

- Every fact has a link or says "inferred". Never fill gaps from memory for anything recent; search.
- Quote real user words for pain points. Judges respond to "users literally say X".
- Mark anything over 12 months old as possibly stale.
- Stop at the time box. Depth on 10 real problems beats breadth on 50 weak ones.

Gate: 10 problem statements with evidence, feasibility notes for each candidate API, and every claim cited. Log `GATE 2 PASSED`.
