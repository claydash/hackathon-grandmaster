---
name: hackathon-council
description: Five-voice decision council for hackathon go/no-go calls (pick 1 of the top 5 ideas, ship vs cut a feature, switch to the fallback). Launches Skeptic, Pragmatist, Critic and Judge-Proxy subagents with no shared context to avoid anchoring, then synthesises a verdict that keeps the strongest dissent visible. Use inside hackathon-ideate, or when a hackathon decision has several credible paths.
---

# Hackathon Council

Adapted from the `council` skill in affaan-m/everything-claude-code (MIT), whose author won an Anthropic hackathon. A Judge-Proxy voice is added here.

## When

- Choosing the winner from the finalists (required unless the tier table in `hackathon-ideate` says otherwise)
- Mid-build forks: cut a feature, switch to the fallback, change the stack
- Not for code review (use `hackathon-double-review`) or plain execution

## Steps

1. **Frame one question**, plus the constraints (hours left, team, judging criteria with weights) and a success test ("wins <prize>").
2. **Write your own position first, as GM** (`hackathon-grandmaster`): your pick, 3 reasons using moves T1, T7 and T10, the closest winner from `CASES.md`, and the main risk. Do this before reading the other voices so you don't just echo them.
3. **Launch 4 voices in parallel** as fresh subagents (Sonnet). Give each only the question, the top-5 cases and the judging criteria. Never pass the conversation.

```
You are the <ROLE> on a hackathon decision council.
Question: <question>
Context: <top-5 cases, judging criteria + weights, hours left, team skills>
Reply in under 300 words:
1. Position (1–2 sentences)  2. Reasoning (3 bullets)
3. Biggest risk in your recommendation  4. One thing the others will miss
Be direct. No hedging.
```

| Voice | Lens |
|---|---|
| Skeptic | Challenge the premise. Is the problem real? Is there a simpler idea that scores higher? |
| Pragmatist | What can actually be built and demoed reliably in the hours left? |
| Critic | How does each option fail: in the demo, with the APIs, at judge Q&A? |
| Judge-Proxy | Score each option as the actual judges from `RECON.md` would. Which one would they remember tomorrow? |

4. **Synthesise.** Show all positions before the verdict. If two or more voices disagree with your position, treat that as a real signal and say whether it changed your mind. Never hide dissent.

```
## Council: <decision>
**Lead:** … **Skeptic:** … **Pragmatist:** … **Critic:** … **Judge-Proxy:** …
### Verdict
Consensus: … | Strongest dissent: … | Premise check: … | Decision: … | Fallback + trigger: …
```

Keep it to one round. Run a second round only if new evidence arrives (for example, a kill test fails).

**Sprint tier (≤ 12h):** use only Pragmatist + Judge-Proxy, at ≤ 150 words each.
**Mid-build forks:** give the voices the ledger's last 10 lines and hours left instead of the top-5 cases.
