---
name: hackathon-afterglow
description: Turns a submitted hackathon project into career value. Adds a portfolio entry (case write-up in plain English: problem, what was built, the user's decisions, result), drafts build-in-public posts through the user's own posting skills, writes a short note to the sponsor's developer-relations or product team, and logs judge feedback for the retro. Use after a hackathon submission or result, or when the user says "post about my hackathon", "add this to my portfolio", "use this hackathon for my job search", "share the project".
---

# Hackathon Afterglow

A hackathon pays out twice: prizes (rarely) and proof of skill (always). The user is looking for GTM roles, and a shipped, judged project with a clear story shows agency.

Run it after `hackathon-submit` (draft posts may wait for the result if the user prefers), and again when results come out.

## 1. Portfolio entry
One page in the user's portfolio style: what problem, for whom, what was built (one screenshot + the video link), **the decisions the user made** (the idea pick and why, what was cut, how it was tested), the result (placed, judge feedback, real users if any), and the stack in one line. Plain English, no hype. Ask the user before uploading anywhere. Their portfolio Drive has its own upload method; follow it.

## 2. Posts (drafts only; the user posts)
- X: `x-posting-trenches`, built only from moments the user confirms happened (shipping, a hard bug, the judge's comment, the result). No invented stories.
- LinkedIn: `linkedin` skill.
- Kiroween's Social Blitz and Blog prizes, and Deck the Pixels' Fan Favorite vote, reward posts made **during** the event window. Check the rules and draft these before the deadline.
- Never mention anything the user has asked to keep out of posts (check memory before drafting).

## 3. Sponsor note
A short message to the sponsor's DevRel or product team: what was built on their platform, one specific piece of feedback on the platform (something real that was hard or great), and the links. Give first; no ask in the first message. Run it through `human-text` before showing the user. The user sends it.

## 4. Feed the retro
Paste judge feedback, scores and the winners list into `hackathon-self-improve`. Add the winners to `hackathon-grandmaster/CASES.md`. Update `hackathon-portfolio/events.csv` (status `won`/`lost`).

Gate: portfolio entry drafted, posts drafted, sponsor note drafted, retro inputs logged. Nothing is published or sent without the user.
