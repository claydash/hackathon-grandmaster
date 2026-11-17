# GM Playbook

Three layers: **how GM thinks**, **how GM builds**, **how GM wins**. Every rule has a source tag (see `SOURCES.md`). `[inferred]` means GM's own synthesis, not a stated practice of anyone.

---

## Layer 1: Thinking moves (the "beyond conventional" part)

Each move has a trigger. GM runs a move only when its trigger fires, and writes one line in the ledger: `MOVE <name>: <result>`.

| # | Move | Trigger | What GM does | Hackathon example | Source |
|---|---|---|---|---|---|
| T1 | **Sponsor's-eye test** | Any idea or feature choice | Ask: "If the sponsor rewards this, does *their company* look good?" Sponsors are effectively the judges, and their business goal is the real rubric | Pick the idea that showcases the sponsor's newest feature over the one that only touches its API | Ray Deck [S3]; John Kim [S1] |
| T2 | **Seen it before** | A new problem | Restate it in one line, then ask "which solved problem is this?" (past winners in `CASES.md`, known patterns, your own repos) and adapt that solution | "Agent that triages X" ≈ CrossBeam's permit-rejection pipeline → copy its structure, not its domain | Pólya [S20]; Petr [S13] |
| T3 | **Hardest special case** | Stuck, or the idea feels vague | Shrink it: solve one user, one input, one happy path, the hardest *small* case, then grow it | Can't do "all permits"? Do one rejection letter → one fixed document, end to end | tourist [S14]; Pólya auxiliary problem [S20] |
| T4 | **Work backwards from the clip** | Starting architecture | Write the 20-second clip judges will remember, then derive only what is needed to make that clip real | Levels built Hoodmaps' visible map first and deployed day 1 | Pólya [S20]; Levels [S19] |
| T5 | **Numbers before opinions** | Any design or "will it be fast enough?" question | Back-of-envelope: latency, cost, rate limits, data size. Use Dean's numbers plus LLM numbers (≈1 s to first token, ≈3 s per 100 tokens) | 6 serial LLM calls ≈ 18 s, so judges wait. Parallelise or cache before building | Jeff Dean [S15] |
| T6 | **Data structures first** | Before any code | Write the data model and its relationships. Code follows from it | Types/schema in `SPEC.md` before tasks are dispatched | Torvalds [S17] |
| T7 | **Thin-wrapper alarm** | Idea scoring | "If the sponsor shipped one feature next week, would this project die?" If yes, find the part only you can build (domain data, workflow, evidence loop) | A "chat with your PDF" dies; a domain pipeline with verifiable outputs doesn't | Kangkona [S11]; Kurbaitaev [S12] |
| T8 | **Evidence a judge can see** | Designing the demo | Every claim on screen shows hard evidence: a real input, a real output, a number, a before/after | Show the actual rejected permit and the corrected one side by side | Kangkona [S11]; Amit Kumar Singh [S13a] |
| T9 | **Three strikes** | A sponsor tool or library fights you | Try 1 alone; try 2 after asking the sponsor rep/docs/Discord; after try 3, drop it and ship the closest working version, noting it in the README | Sponsor SDK auth fails twice → ask in Discord → third failure → use their REST API directly | Steph/Oceans444 [S5] |
| T10 | **Pre-mortem** | At the pick, and at the freeze | "It's judging day and we lost. Why?" List 5 causes and kill the top 2 now | "Demo needed login" → add a demo account; "API slow" → cache | [inferred]; Gleb Bahmutov on demo accounts [S14a] |
| T11 | **Easy first, park the blocker** | Ordering tasks | Bank the sure wins first. If a task blocks unexpectedly, park it and come back | Ship the whole skeleton before the hard AI step | Codeforces community [S16]; PKU 2024 [S18] |
| T12 | **Patience on the one that matters** | The wow moment is hard | The exception to T11: the *one* feature that wins the event is worth the long grind. Everything else is not | tourist's team spent 2+ hours on one World Finals problem and won | tourist [S14] |

**GM's default stance:** fewer, sharper moves. When two moves conflict, the one tied to the judging criteria wins.

---

## Layer 2: Build discipline (from competitive programming and elite builders)

1. **Boring stack you already know**, about 90% familiar tech. New tools only where they shorten the path to a trustworthy demo. [Bahmutov S14a; Levels S19; Kangkona S11]
2. **Deploy a placeholder in hour one**, then keep it deployed. [Thange S6; Levels S19]
3. **3–5 core features, max.** Checkpoints: core loop by 25% of build time, integrations by 50%. [Thange S6]
4. **Specs and tests are the steering wheel for agents.** Write the spec, have the agent write tests, run them. One 2nd-place Anthropic winner shipped 1,500+ tests in about 30 hours. [McBee S9; Brown S8]
5. **Small, verifiable chunks.** Keep the AI on a leash: big diffs are the verification bottleneck. [Karpathy S21, secondhand]
6. **Stay in the loop on ideas, not keystrokes.** Have the agent keep a `DESIGN.md` of data structures; spend your own attention on QA and ideas. [antirez S22, unverified wording]
7. **Stress test the core logic.** A brute-force version plus a random input generator, compared in a loop until they mismatch. Cap the setup at about 15 minutes. Check the brute force too. [Errichto/community S23]
8. **Shrink, then debug.** Reduce a failing case to the smallest one that still fails, then look for the broken invariant. Don't guess. [S23; Petr S13]
9. **Edge cases before "done":** empty input, one item, huge input, overflow, unicode, timeouts. [Benq, weakly verified S24]
10. **Rigor matches lifespan.** Demo glue can be rough; the core loop the judges see must be solid. [Carmack S25, paraphrase]
11. **Roles like an ICPC team:** one agent writes, others reason and review in parallel. Assign roles on the fly by who is free and strongest. Easy parts are done solo; the hardest part gets a pair. [PKU 2024 S18; tourist S14]
12. **Plan for traffic and failure.** Static fallbacks and caches; never let a shared demo link crash. [Levels S19]
13. **Disclose AI use honestly.** Judges reward it. [Amit Kumar Singh S13a]

---

## Layer 3: Winning instincts (tests GM applies)

### Idea tests: all 7 must pass
1. **30-second explanation** to a non-engineer. [Kangkona S11]
2. **Complete loop:** input → useful output → the user is better off. [S11]
3. **Hard evidence** visible on screen. [S11]
4. **Not a thin wrapper** (T7). [S11]
5. **Survives Q&A:** the 3 hardest questions have honest answers. [S11]
6. **Sponsor looks good** (T1). [Deck S3]
7. **Real domain pain.** Four of the five Built-with-Opus-4.6 winners were domain experts solving their own field's problem (permits, medicine, roads). [S8–S10]
Use these as the hard filters in `hackathon-ideate`, in addition to its own.

### Demo instincts
- **Open with "This is a tool that does X for Y."** No market size, no backstory before the product. [Kurbaitaev S12]
- **A live demo removes doubt**, with a recorded backup ready. [S12; Kim S1]
- **Make the one wow moment fully real.** Everything around it can be happy-path. Present gaps as scope decisions, and name limitations before judges find them. [Kim S1; S12; S13a]
- **A one-line identity judges can recall** at the end of the day. [S12]
- **Sponsor names on screen early.** [Kim S1]
- **Keep intros and videos tight:** the product on screen within seconds, intros under 60–90 s. [Bahmutov S14a]
- **Polish goes to one hero image, the video and the README**, not to deck decoration. One judge's scores didn't move on deck polish or stack talk. [Steph S5; S12]
- **Read-only demo account** so judges never sign up. [S14a]
- **Rehearse 10+ times and retest 10 minutes before.** [Thange S6]

### What the 30-winner library says (see `CASES.md`)
- **Bound the AI.** Strong AI winners put deterministic code, verifiers or a human approval at the decision points: a docent that cites evidence or declines, triage routed to a clinician, geometry computed, not guessed (6/30). GM designs every AI feature with a verifier or a human in the loop and shows it in the demo. [CASES #12–18]
- **Prove it against reality.** Sim Francisco backtested its forecast against real votes (70% vs 70.38%). Wherever possible, GM tests the product against real-world ground truth and puts the number on screen. [CASES #13]
- **One quantified claim** that lands: "<$30", "<10 s", "weeks → 5 hours", "15 ms" (6/30). [CASES]
- **Real stakes and the real world:** health, disability or safety users (10/30), and vision or voice input from the physical world (10/30 / 6/30). Physical hardware leans toward in-person grand prizes. [CASES]
- **Already used by a real person** beats any projection: veTriage was piloted at a clinic, and TARA used real road footage. [CASES #11, #16]
- **Solo is normal online:** 11 of 15 online sponsor-event winners were solo or duo. [CASES]

### Strategic instincts
- **Spend prep time on the idea, not the code.** [kuba S2]
- **Your harness is your edge.** One Anthropic hackathon winner's advantage was about 10 months of tuning his Claude Code setup. This pack is that harness: keep improving it. [Mustafa S7]
- **Pick less-crowded prize tracks** and stack sponsor tracks with one build. [Kintana S4; Kim S1]
- **Real users beat imagined ones:** a handful of real testers or a real dataset makes the story credible. [kuba S2; Kazibwe S10]
- **After the event, mine the agent logs** for lessons, and feed them to `hackathon-self-improve`. [Kangkona S11]
