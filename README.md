# hackathon-grandmaster

Claude Code skills that run a hackathon end to end: plan across events, prep, recon, research, 40 ideas → 5 → 1, build with parallel engineer agents, double review, demo video, submission, and a retro that improves the skills after every event. **GM**, the grandmaster persona, is built from 30 sourced tier-1 winners, 14 serial winners and judges, and the documented methods of elite coders.

Start with **"run hackathon final skill"** and paste a hackathon link. Other commands: `hackathon plan`, `hackathon prep <link>`, `hackathon ideas <link>`, `hackathon resume`, `hackathon retro`, `GM this: <idea>`.

## Skills

| Skill | Role |
|---|---|
| `hackathon-final-skill` | Orchestrator: pipeline, gates, budgets, the 3-page `PROMPT.md`, playbooks, learnings, scripts, templates |
| `hackathon-grandmaster` | GM persona: 12 triggered thinking moves, build discipline, 30-winner case library |
| `hackathon-skill-scout` | Skill-first rule: find, vet and use the best existing skill before building (`scout.py`, `REGISTRY.md`) |
| `hackathon-portfolio` | Plan hours across several events (`portfolio.py`, `events.csv`) |
| `hackathon-platforms` | Guides: Atlassian Forge, Firebase hybrid AI, Kiro, QNX, Cognizant, Deck the Pixels, HETIC |
| `hackathon-prep` | Before the clock: rules, accounts, keys, tooling, recording |
| `hackathon-recon` | Rules, judges, prizes, sponsors, past winners, win thesis |
| `hackathon-research` | Cited problem research and feasibility |
| `hackathon-ideate` | 40 → 5 → 1 with deterministic scoring |
| `hackathon-council` | Five-voice decision council |
| `hackathon-architect` | Spec, demo path, plan, smoke test |
| `hackathon-build` | Tech lead + parallel engineer agents |
| `hackathon-double-review` | Correctness review + judge simulation |
| `hackathon-demo` | Demo hardening, pitch, README |
| `hackathon-video` | Footage, voice, editing (Remotion or ffmpeg), captions, upload |
| `hackathon-submit` | Submission checklist and verification |
| `hackathon-afterglow` | Portfolio entry, posts, sponsor note |
| `hackathon-self-improve` | Evidence-based retro that edits the skills |
| `karpathy-guidelines` | Vendored, MIT, from forrestchang/andrej-karpathy-skills |
| `webapp-testing` | Vendored, Apache-2.0, from anthropics/skills (licence in folder) |

## Install

```bash
git clone https://github.com/claydash/hackathon-grandmaster.git ~/hackathon-grandmaster
~/hackathon-grandmaster/install.sh
```

`install.sh` links every skill into `~/.claude/skills/`, installs the official vendor skill sets the pack relies on (Firebase, Atlassian Forge, Remotion), installs Playwright's browser, and runs the pack check. Optional: `/plugin install superpowers@claude-plugins-official` inside Claude Code.

## Requirements

Claude Code, Python 3.9+, Node 20+, git, `gh`. Python packages: `playwright`, `imageio-ffmpeg` (provides ffmpeg for video).

## Keeping it in sync

The skills in `~/.claude/skills/` are symlinks into this repo, so retros and edits land here. After a retro, `hackathon-self-improve` runs `check_pack.py`; then commit and push.
