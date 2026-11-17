---
name: hackathon-build
description: Phase 5 of hackathon-final-skill. Builds the hackathon product like an elite full-stack team, with a tech lead dispatching fresh engineer subagents in parallel per task from hack/PLAN.md, test-first on critical logic, eyes-on verification, commit after every working step, a demoable main branch at all times, systematic debugging and cut rules. Use when building a hackathon project, or when asked to "build it", "start coding", "ship the MVP" during a hackathon.
---

# Hackathon Build: the SDE team

You are the **tech lead**. You don't write most of the code; you brief, unblock, merge and verify. Engineers are fresh subagents.

Core disciplines from the most-used public skills: fresh subagent per task with review after each (Superpowers subagent-driven-development); test-first on critical logic (Superpowers TDD); evidence before "done" (Superpowers verification-before-completion); and the Karpathy rules (`karpathy-guidelines`). If the `superpowers` plugin is installed you may use its skills directly; this file is the self-contained version.

## Setup (once)

- Git repo, `.gitignore` covering env files, `.env.example`, a linter/formatter, and one test runner (Vitest/Jest or pytest).
- Deploy the empty skeleton **in the first hour** to wherever judges will use it: Vercel (or similar) for web apps; for platform-locked events, the platform's deploy/install path (Forge deploy + install on a test site, Firebase hosting, QNX VM image, etc.). Deployment must never be a last-minute surprise.
- Secrets only in env vars. Never commit keys. Use the sponsor's test keys where possible.

## The task loop

For each ready task in `PLAN.md` (dispatch tasks that don't touch the same files **in parallel, in one message**; use `isolation: "worktree"` when parallel tasks share a repo):

1. **Brief the engineer** from `templates/engineer-brief.md` (Sonnet subagent; use Opus only for the hardest algorithmic or AI-prompting task). The brief contains:
   - The one-liner and the demo path (from `SPEC.md`)
   - This task: goal, files to touch, contracts/types, done-test
   - Rules: follow `karpathy-guidelines`; touch only listed files; no new dependencies without stating why; if blocked, report back instead of guessing
   - Required report: what changed, the test output, the run output (curl response, screenshot path, or CLI output), and any assumptions made
2. **Engineer works test-first on logic** (parsers, scoring, data transforms, AI output handling): write a failing test, make it pass, refactor. UI is verified by running it and looking (Playwright screenshot via `webapp-testing`, or the browser).
3. **Tech lead verifies.** Read the diff, run the done-test yourself, and check the output with your own eyes. No "should work". Then commit: `feat(<area>): <what> [T<id>]`.
4. **Quick review** for anything touching auth, payments, data writes or AI output parsing: one Sonnet reviewer reads the diff against the task spec. Fix the findings, then merge.
5. Log in `LEDGER.md`: `T<id> DONE <time> | evidence: <test/run output> | notes`.

## Keep main demoable

- Walking skeleton first. After that, every merge keeps the full demo path working. Run the smoke test after each merge (`python3 smoke_test.py <url>`, from `templates/smoke_test.py`), and fix or revert immediately if it fails. If AI logic changed, run the eval set too and log the pass rate.
- Redeploy after every few merges and click through the live URL.

## When stuck (20-minute rule)

1. Reproduce reliably → 2. isolate (smallest failing case) → 3. read the actual error, logs and docs, not memory → 4. one hypothesis at a time → 5. fix the root cause and add a test for it.
After 20 minutes, escalate: a fresh subagent with only the minimal repro. After 45 minutes on the same issue, **cut it**: use a mock (labelled), switch the approach, or trigger the fallback, and log the ruling.

## Rulings, not stalls

Don't pause to ask the user between tasks. Decide ambiguities using the spec and the judging criteria, and log `Ruling: <decision> — <why> — <cost if wrong>`. Stop only for: paid or irreversible actions, security-sensitive actions, rule conflicts, or a plan that is broken beyond repair.

## UI quality

The demo screens get a real design pass: use `frontend-design` or `impeccable`, with one clear visual direction, real copy (no lorem ipsum), loading states, empty states and error states. Judges see the UI before the code.

## AI features

Use the `claude-api` skill. Stream long responses. Validate structured output. Set timeouts and fallbacks. Cache demo inputs so the demo is fast and repeatable (and say so).

## Multi-week online events

Each working day: `hackathon resume` → pick the day's tasks from `PLAN.md` → build → deploy → smoke test → update the ledger with a one-line day summary. Re-check the event's Updates tab once a week. Don't let a day end with `main` broken.

## Human teammates

Humans own the tasks agents do worst (user interviews, design taste, recording, pitching). Put them in `PLAN.md` with an owner and a done-test like any other task. A teammate's code goes through the same review and smoke test.

## Platform-locked proof (when there is no public URL)

Forge, QNX, embedded, CLI and many mobile builds can't be smoke-tested with a public URL. "The demo works" then means:
- **Web UI behind a login** (Forge/Atlassian, Firebase auth): `smoke_test.py --login` once, then `--auth auth.json` on every run.
- **No web UI**: a scripted check (shell script or CLI test) that runs the demo path's core and prints PASS/FAIL, plus a **screen-recorded run** saved to `hack/proof/` after each major merge.
- **Judge access**: an install link, test-site invite, VM image or build artifact, plus test credentials, listed in `SUBMISSION.md`.

## Gate

The demo path runs end to end where judges will run it (public URL from a fresh browser, or the platform-locked proof above); the smoke test or scripted check passes; the ledger shows evidence for every completed task.
**Online-long events** also need a **submittable v1**: a rough demo video (`hackathon-demo` v1 mode), a README draft, and a draft submission on the platform if it allows edits. Log `GATE 5 PASSED`.
