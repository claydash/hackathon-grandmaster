# hackathon-grandmaster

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

## Choices and trade-offs

- **Skills, not one big prompt.** Each stage is its own skill, so a stage can be rerun or replaced alone. The cost is more files to keep consistent, which is what `check_pack.py` is for.
- **Skill-first.** Before building anything, `hackathon-skill-scout` looks for an existing skill and vets it. Vendored skills keep their licences (`karpathy-guidelines`, MIT; `webapp-testing`, Apache-2.0).
- **Gates and budgets.** The orchestrator stops at gates and tracks time budgets, so the agents cannot drift through the clock.
- **Self-improving.** The skills are symlinked from `~/.claude/skills/` into this repo, so a retro edits the repo directly.

## Install

```bash
git clone https://github.com/claydash/hackathon-grandmaster.git ~/hackathon-grandmaster
~/hackathon-grandmaster/install.sh
```

`install.sh` links every skill into `~/.claude/skills/`, installs the vendor skill sets the pack relies on (Firebase, Atlassian Forge, Remotion) and Playwright's browser, and runs the pack check.

## Requirements

Claude Code, Python 3.9+, Node 20+, git and `gh`. Python packages: `playwright` and `imageio-ffmpeg`.
