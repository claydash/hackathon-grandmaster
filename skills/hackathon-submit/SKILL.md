---
name: hackathon-submit
description: Phase 7b of hackathon-final-skill. Final submission check for a hackathon, covering every required field, video length, repo visibility, licence, deployed link, track and prize opt-ins, team members, rule compliance and time zone, then a confirmed submission at least 60 minutes before the deadline. Use when asked to "submit", "check the submission", "Devpost write-up", or "are we ready to submit".
---

# Hackathon Submit

Output: `hack/SUBMISSION.md`, a checklist where every row is ✅ with evidence.

## Checklist

| Item | Check |
|---|---|
| Deadline | Restate it in the user's local time zone. Submission target = deadline − 60 min |
| Required fields | Each field from the official form, filled. Text pasted from `README.md`, tuned to the judging criteria |
| Tracks and prizes | Opted into **every** prize the build qualifies for (from `RECON.md` stacking list). Sponsor-specific questions answered |
| Video | Uploaded, public/unlisted as required, plays in an incognito window, under the length limit, link correct |
| Repo | Correct visibility, README complete, licence present, no secrets in history (`git log -p` scan for keys), builds from a clean clone |
| Demo link | Opens in incognito and on a phone; seed data loaded; no auth wall for judges (or test credentials provided) |
| Team | All members added on the platform with correct emails |
| Rules | Built-during-event statement true; AI-use disclosure if required; pre-existing code disclosed |
| Screenshots/thumbnail | Uploaded; the thumbnail shows the product, not a logo |
| Platform proof | Whatever the event requires to prove platform use (e.g. `.kiro` folder committed, Forge app ID + install link, QNX image or video). Check the rules line by line |
| Licence visibility | OSI-approved licence file at repo root and shown in the GitHub About section, if the event requires open source |
| Built-with tags | Every sponsor technology listed |
| Private files | `hack/`, `auth.json`, `.env` are not in the public repo |

## Submit

Submitting is outward-facing: **confirm with the user before pressing submit** unless they said to go ahead.

Platform forms can fail silently. On Devpost, checkboxes have needed coordinate clicks in browser automation, and a first submit once failed without an error (see `LEARNINGS.md`). So **never trust the button**: after submitting, reload the public project page in a fresh tab, check every field and prize opt-in is there, and screenshot it as proof. Log `SUBMITTED <time> <url>` and `GATE 7b PASSED` in `LEDGER.md`.

If the platform allows edits before the deadline, submit a complete draft early and keep it updated.

## After submitting

Keep the deployment up through judging; don't push breaking changes. Keep improving only on a branch. Run `reset` before each judging slot. Then run `hackathon-afterglow` and `hackathon-self-improve`, and set the event's status in `hackathon-portfolio/events.csv`.
