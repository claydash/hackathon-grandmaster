---
name: hackathon-demo
description: Phase 7a of hackathon-final-skill. Hardens the hackathon demo (seed data, labelled caches for flaky APIs, a reset script, a recorded backup video, a deployed URL) and writes the pitch (hook, live wow moment, how it works, impact), a 2–3 minute video script with a shot list, slides, and a README mapped to the judging criteria. Use at feature freeze, at the end of Build in online-long events (v1 rough mode), or when asked for a "demo", "pitch", "video script", "slides" or "README" for a hackathon.
---

# Hackathon Demo and Pitch

Judges remember one moment and one sentence. Build both on purpose. Opus writes the copy. Output: `hack/DEMO.md` plus assets.

## 1. Harden the demo (before writing a word)

- **Seed data** that tells a story (a realistic named user and realistic inputs), loaded by a `reset` script that returns the app to its demo start state in one command.
- **Flaky or slow APIs:** cache the demo inputs' responses, behind a visible "cached demo data" note or a disclosure in the README. Keep the live path working too.
- **Backup video** of a perfect run, recorded before any live pitch. If the live demo fails, switch to it without apologising.
- Deployed public URL, tested from a phone and from an incognito window. Shorten the URL and add a QR code to the last slide.
- Close every other tab and notification; set a large font and zoom on the demo machine.

## 2. Pitch structure (fit to the official time; rehearse out loud and time it)

Built on two named frameworks: Andy Raskin's strategic narrative (name the shift in the world that makes this problem urgent now) and Nancy Duarte's *Resonate* (contrast "what is" with "what could be", and end on the new bliss).

1. **Hook (≤15s):** the pain, in the user's words or as one hard number from `RESEARCH.md`, **spoken over the product already on screen** (in a video, the product appears within the first 10 seconds). Never open with "Hi, we're team X".
2. **Wow moment (≤45s):** show the single most impressive thing working, live. Show, don't describe.
3. **How it works (≤30s):** the architecture in one diagram; name the sponsor tech used (sponsor judges listen for it).
4. **Proof (≤20s):** a real result, a test with a user, a metric, a before/after.
5. **What's next + ask (≤15s):** one line on where it goes, and the closing line judges repeat.
Cut anything that doesn't serve a judging criterion. Write in plain spoken English: short sentences, no buzzwords ("revolutionary", "seamless", "leverage"), and numbers instead of adjectives. Read every line aloud; if it sounds like AI wrote it, rewrite it. Prepare answers to the 5 hardest likely judge questions (from `REVIEW-2.md` and the Critic in the council).

## 3. Video (if required; in online events this is the main thing judges see)

Produce it with `hackathon-video`, which covers footage, voice, editing (Remotion or the bundled ffmpeg), captions, thumbnail and upload. Notes below are the summary.

**v1 rough mode (end of Build, online-long):** record the demo path, add a scratch voice-over, and upload it unlisted. Ugly is fine; missing isn't. The final cut replaces it at 7a.

**Making the footage without a human camera operator:**
- Web UI: `python3 smoke_test.py <url> --record` writes a clean `.webm` of the scripted demo path to `smoke/video/`; convert it with the bundled ffmpeg (see `hackathon-video`; there's no system ffmpeg on this Mac).
- Desktop/VM/CLI: macOS `screencapture -v demo.mov` (Ctrl-C to stop), or QuickTime/OBS.
- Assemble: ffmpeg concat for clips, then burn captions from an `.srt` (`ffmpeg -i demo.mp4 -vf subtitles=demo.srt out.mp4`), or edit in any simple editor.
- The voice-over is the user's own voice when possible (judges trust a human voice); TTS only if they choose it and the rules allow it.

- Shot list in `DEMO.md`: timestamp | on screen | voiceover line. The first 10 seconds must show the product, not a title card.
- Stay under the length limit by ≥5 seconds. Add captions. Use a clean screen recording at 1080p+, with zoom on key actions.
- Voice: recorded by the user, or TTS if allowed. Music low or none.

## 4. Slides (only if the format uses them; ≤6 slides)

Problem → demo (live or GIF) → how it works → proof → team/next. Use the Slides artifact type or `anthropic-skills:pptx`, and `dataviz` for any chart.

## 5. README (the async judges read this)

Sections in the order of the judging criteria, then: one-liner, GIF/screenshots, demo link + video link, how it works (Mermaid diagram from `SPEC.md`), sponsor tech used (with exact APIs), **what's real vs mocked**, setup in ≤5 commands, team, built-during-hackathon statement, and licence.

## Gate

Reset script works, backup video recorded, pitch timed out loud ≤ limit, Q&A sheet written, README complete. Log `GATE 7a PASSED`.
