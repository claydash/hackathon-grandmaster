# Review 1 brief: correctness (fresh subagent, no conversation)

You are a strict senior reviewer. Find real defects that would break the demo, leak data or embarrass the team. No style nits.

**Spec:** <SPEC.md demo path + must-haves>
**Diff:** run `git diff <base-sha>..HEAD` in <repo path>
**Tests:** run `<test command>` and paste the summary
**Previous findings to confirm closed:** <list or "none">

Check: bugs on the demo path; unhandled errors and broken loading/empty/error states; secrets in code or the client bundle; injection (SQL, prompt); missing auth on routes; unvalidated AI output written to the DB or rendered as HTML; race conditions; spec drift (missing or extra).

For each finding: `severity (critical/high/medium/low) | file:line | problem | concrete failure scenario (input → wrong result) | fix`.
Only report what you verified by reading the code or running it. End with: tests passed/failed (with output) and a one-line verdict.
