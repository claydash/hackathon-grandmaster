# hackathon-grandmaster

![The pipeline: intake, recon, research, ideate, architect, build with parallel agents, double review, demo and submit, then a retro that edits the skills](docs/pipeline.svg)

**How I build with agents: [frontier-arudra.vercel.app/how-i-built](https://frontier-arudra.vercel.app/how-i-built)**

Claude Code skills that run a hackathon from the first link to the submitted demo. You paste an event link and the agents plan, research, pick an idea, build, review and record the video.

## Why I built it

Most hackathon teams pick an idea too fast, build too much and demo something fragile. I wanted one workflow that makes those decisions the way repeat winners do, and that improves after every event.

## How it works

Start with "run hackathon final skill" and paste a link.

1. **Plan and prep.** `hackathon-portfolio` splits hours across events. `hackathon-prep` sets up accounts, keys and recording.
2. **Recon and research.** Rules, judges, prizes, sponsors and past winners, then cited problem research.
3. **Ideas.** `hackathon-ideate` runs 40 ideas down to 5 and then to 1, with deterministic scoring. A five-voice council makes the final call.
4. **Build.** A tech lead agent writes the spec and demo path, then parallel engineer agents build against it.
5. **Review.** Two passes: one for correctness, one that simulates the judges.
6. **Demo and submit.** Demo hardening, pitch, video (Remotion or ffmpeg) and a submission checklist.
7. **Retro.** `hackathon-self-improve` edits the skills from evidence, then runs `check_pack.py`.

`GM`, the grandmaster persona, is built from 30 sourced tier-1 winners, 14 serial winners and judges, and the documented methods of elite coders. It applies 12 triggered thinking moves at each decision point. Sources are listed in `SOURCES.md`.

## Architecture

```mermaid
flowchart TD
  U["You: 'run hackathon final skill' plus an event link"] --> F["hackathon-final-skill<br/>orchestrator, state in hack/LEDGER.md"]
  F --> P0["Prep and intake<br/>hackathon-prep, hackathon-portfolio, hackathon-platforms<br/>schedule.py sets the time budget"]
  P0 --> R["Recon<br/>hackathon-recon"]
  R --> RS["Research<br/>hackathon-research"]
  RS --> I["Ideate 40 to 5 to 1<br/>hackathon-ideate, score_ideas.py, hackathon-council"]
  I --> A["Architect<br/>hackathon-architect: SPEC.md and the demo path"]
  A --> B["Build<br/>hackathon-build"]
  B --> E1["engineer agent"]
  B --> E2["engineer agent"]
  B --> E3["engineer agent"]
  E1 --> DR["Double review<br/>hackathon-double-review: correctness, then judge simulation"]
  E2 --> DR
  E3 --> DR
  DR --> D["Demo and submit<br/>hackathon-demo, hackathon-video, hackathon-submit"]
  D --> AG["hackathon-afterglow<br/>portfolio entry and posts"]
  D --> S["Retro<br/>hackathon-self-improve edits the skills, check_pack.py"]
  S -.->|next event| F
  GM(["GM persona<br/>hackathon-grandmaster"]) -.-> I
  GM -.-> A
  GM -.-> DR
  SC(["hackathon-skill-scout<br/>skill-first, REGISTRY.md"]) -.-> A
  SC -.-> B
```

Each phase ends at a gate: the orchestrator writes `GATE n PASSED: <evidence>` in the ledger before it moves on.

## Choices and trade-offs

- **Skills, not one big prompt.** Each stage is its own skill, so a stage can be rerun or replaced alone. The cost is more files to keep consistent, which is what `check_pack.py` is for.
- **Skill-first.** Before building anything, `hackathon-skill-scout` looks for an existing skill and vets it. Vendored skills keep their licences (`karpathy-guidelines`, MIT; `webapp-testing`, Apache-2.0).
- **Gates and budgets.** The orchestrator stops at gates and tracks time budgets, so the agents cannot drift through the clock.
- **Self-improving.** The skills are symlinked from `~/.claude/skills/` into this repo, so a retro edits the repo directly.

## Quickstart

```bash
git clone https://github.com/claydash/hackathon-grandmaster.git ~/hackathon-grandmaster
~/hackathon-grandmaster/install.sh
```

`install.sh` links every skill into `~/.claude/skills/`, installs the vendor skill sets the pack relies on (Firebase, Atlassian Forge, Remotion) and Playwright's browser, and runs the pack check.

Then open Claude Code anywhere and say "run hackathon final skill" with an event link. To check the pack on its own:

```bash
python3 ~/.claude/skills/hackathon-final-skill/scripts/check_pack.py
```

## Requirements

Claude Code, Python 3.9+, Node 20+, git and `gh`. Python packages: `playwright` and `imageio-ffmpeg`.

## Stack

Claude Code skills (Markdown with YAML front matter), Python for everything numeric (`schedule.py`, `score_ideas.py`, `check_pack.py`, `scout.py`, `portfolio.py`), Playwright for testing web apps, Remotion or ffmpeg for the demo video.

## Licence

MIT, see `LICENSE`. Vendored skills keep their own licences: `karpathy-guidelines` (MIT) and `webapp-testing` (Apache-2.0, see `skills/webapp-testing/LICENSE.txt`).
