---
name: hackathon-double-review
description: Phase 6 of hackathon-final-skill. Two independent reviews of a hackathon build, Review 1 (correctness, security, tests vs spec, on the diff) and Review 2 (a judge simulation that runs the demo path cold on the deployed app, times it and scores it on the real judging criteria), then fixes every critical/high finding and re-runs both until clean. Use after each major slice, before the feature freeze, or when asked to "review", "double review", "is it ready", "judge this" during a hackathon.
---

# Hackathon Double Review

Two reviewers who never see each other's output. One asks "is it correct?", the other "does it win?". Output: `hack/REVIEW-1.md`, `hack/REVIEW-2.md`.

## When

- After the walking skeleton, after each major slice, and a **full pass before the freeze**. A final quick pass runs after the freeze fixes.

## Review 1: Correctness (Sonnet subagent, fresh context)

Brief from `templates/reviewer-correctness.md`: `SPEC.md`, the diff since the last review (`git diff <last-reviewed-sha>..HEAD`), and the test command. Also run the built-in `/code-review` on the diff and `security-review` before the freeze.

Check, with file:line for each finding:
- Bugs and logic errors on the demo path; unhandled errors; race conditions; broken states (loading, empty, error)
- Security: secrets in code or the client bundle, injection (SQL, prompt), missing auth on routes, open CORS, unvalidated AI output written to the DB or rendered as HTML
- Tests: do they cover the demo path's logic? Do they actually pass? (Run them; paste the output.)
- Spec drift: anything in the spec missing, or anything built that isn't in the spec
- Each finding: `severity (critical/high/medium/low) | file:line | problem | concrete failure scenario | fix`

## Review 2: The judge (Opus, fresh context, has NOT seen Review 1)

Brief from `templates/reviewer-judge.md`: `RECON.md` (judges + weighted criteria), the score anchors from `IDEAS.md`, the deployed URL, and the pitch draft if one exists. **No code.**

**Async/online events:** the judge also gets only what real judges get: the submission page text, the README, and the video (review the video script and a frame grab every 10 seconds if the video can't be watched directly). Give it a strict 4-minute reading budget, and score what it understood in that time.

1. Open the deployed app in a fresh browser session (`webapp-testing` Playwright, or Claude in Chrome after checking it's the local browser). For platform-locked builds with no public URL, use the judge-access route in `SUBMISSION.md` (test site, install link, VM), or failing that the latest recorded run in `hack/proof/`. Follow the demo path cold. Screenshot each step. Time the whole path.
2. Then act like a curious judge: refresh mid-flow, use the back button, give empty input, give long input, try mobile width, open a second tab.
3. Score each judging criterion 1–10 using the anchors from `IDEAS.md`, as each named judge would, with a one-line reason.
4. List everything that confuses, breaks or bores, ranked by how much it costs in score.
5. The three changes that would raise the score most in the time left.

## Fix loop

1. Merge both reports into a fix list: critical → high → the top-3 judge changes → medium (only if time allows).
2. Fix through `hackathon-build` (briefed engineers, verify, commit).
3. **Re-run both reviews** on the changes (fresh subagents, give them the previous findings to confirm closure). Repeat until there are **zero open critical/high findings** and the judge scores ≥ 7 on every criterion, or the gap is logged with a reason. Cap it at **2 fix rounds per review cycle**. Critical findings are the only reason to go past the cap. The same model family wrote and judges the work, so treat a 9–10 from Review 2 with suspicion and ask it for the weakest point anyway.
4. Before saying "clean": run the tests and the smoke test, and paste the output. No claim without fresh evidence.

## Gate

Both reports exist for the final build, critical/high = 0, the judge score table is recorded, and the smoke test output is pasted. Log `GATE 6 PASSED`.
