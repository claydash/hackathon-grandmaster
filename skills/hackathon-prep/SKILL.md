---
name: hackathon-prep
description: Phase -1 of hackathon-final-skill, done before the hackathon clock starts. Covers accounts, API keys and credits, platform sign-ups with waiting times, a starter repo the rules allow, deploy target, recording setup, the team and roles, and a one-line check of the rules on pre-existing code. Use when the user registers for a hackathon, says "prep for <hackathon>", "get ready for the hackathon", or when intake finds setup items with waiting times.
---

# Hackathon Prep (before the clock)

Teams that win usually show up with tools ready. Everything here is allowed preparation. **Pre-built project code usually isn't.** Check the rules first.

## 1. Rules check (5 min, first)

From the rules page, answer: May we use pre-existing code, templates or boilerplate? Must all project code be written during the event? Are AI coding tools allowed, and must their use be disclosed? Is a team required, and of what size?
If boilerplate isn't allowed, use only public open-source starters and libraries, created fresh during the event, and say so in the README.

## 2. Things with waiting times (start immediately)

- Platform accounts and CLIs (Forge, Firebase, cloud consoles, SDK/VM images, licences, Kiro), plus any **ID the registration form asks for**
- Sponsor API keys and free credits; rate-limit increases if the demo needs them
- Deploy target (Vercel or the platform's hosting) linked to GitHub
- Domain or short-link tool, if wanted
- Teammates, if the event requires a team

Log each item with its status in `hack/LEDGER.md` under `## Prep`.

## 3. Tooling check (the machine)

- git, `gh`, Python 3 and the event's own toolchain run: the **platform CLI/SDK** for platform-locked events (Forge CLI, Firebase CLI, QNX SDP/VM, Kiro IDE), otherwise Node LTS + Vercel CLI.
- Playwright with its browser, for web UIs: `python3 -c "import playwright"` then `python3 -m playwright install chromium`.
- Screen recorder works (needed for every event type).
- Optional: the `superpowers` plugin (`/plugin install superpowers@claude-plugins-official`).

## 4. Starter kit (only if the rules allow; otherwise prepare the commands, not the code)

**Platform-locked:** the starter is the platform's own hello-world template, deployed or installed on a test site/VM, with the steps written in the ledger.

**Otherwise**, have the commands ready to create, in under 15 minutes:
`create-next-app` (TypeScript, Tailwind, App Router) → `shadcn init` → Claude SDK + env wiring → one route that calls Claude and streams → `templates/smoke_test.py` for the demo path → first deploy.
Note the time it takes in the ledger. That number improves the schedule next time.

## 5. Recording setup

Screen recorder (QuickTime/OBS) at 1080p+, a decent mic, quiet room, and a test recording of 30 seconds. Check the event's video host (YouTube unlisted, Vimeo, Loom) and its length limit.

## 6. Platform and skills

Read the event's guide in `hackathon-platforms` (setup steps with waiting times are there), and run `hackathon-skill-scout` for the platform and any specialised need.

## 7. Pre-read

`LEARNINGS.md` and the matching sections of `PLAYBOOKS.md` for this event type.

Gate: every waiting-time item is started; rules answers are written down; the tooling check passes. Log `GATE -1 PASSED`.
