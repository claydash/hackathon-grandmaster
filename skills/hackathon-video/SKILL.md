---
name: hackathon-video
description: Produces the hackathon demo video, the main thing judges see in online events. Covers the script and shot list from the pitch, screen footage (scripted Playwright recording of the demo path or macOS screen capture), the voice-over (the user's own voice, or macOS say for a scratch track), editing with the official Remotion skills (titles, zooms, captions) or ffmpeg, captions, the thumbnail, length checks against the event limit, and the upload checklist (public YouTube, English). Use at the end of Build (rough v1) and at 7a (final cut), or when the user asks for a "demo video", "submission video", "record the demo" or "make the video".
---

# Hackathon Video

Online judges may watch only the first 2–3 minutes, often of dozens of entries. The video is the product. The **pitch** comes from `hackathon-demo`; this skill turns it into a file.

## Limits for the user's events
Cognizant **< 2 min** (you must narrate it yourself, not AI) · Firebase, Kiroween, QNX, HETIC **≤ 3 min** · Codegeist **< 5 min** · Deck the Pixels optional ≤ 3 min. Aim 10 s under the limit. Public YouTube, in English (or with English subtitles).

## 1. Script (from `hackathon-demo`)
`DEMO.md` shot list: `timestamp | on screen | voice-over line`. The product is on screen in the **first 10 s**, the hook is spoken over it, the wow moment comes before 0:45, and the sponsor tech is named and visible. Read the script aloud with a timer.

## 2. Footage
- **Web app:** `python3 smoke_test.py <url> --record` writes a clean, repeatable `smoke/video/*.webm` of the scripted demo path. Add `("pause", "sleep", 2, None)` steps where the voice-over needs time.
- **Desktop, VM, CLI or a Jira/Chrome UI:** `screencapture -v demo.mov` (Ctrl-C to stop) or QuickTime (File → New Screen Recording). Use 1080p, a large font and zoom, and a clean desktop.
- Hardware: record on a phone in good light, plus a screen capture of the logs.

## 3. Voice
The **user's own voice** is best (judges trust it; Cognizant requires it). QuickTime → New Audio Recording, in a quiet room, one take per scene. Scratch track for timing: `say -v Samantha -r 175 -f script.txt -o vo.aiff` (macOS). Replace it before submitting unless TTS is allowed and the user chooses it.

## 4. Edit
- **Polished (recommended):** load `remotion-best-practices` (router), then `remotion-create` for a composition that sequences the clips, title cards, zoom-ins on key actions and the voice-over; `remotion-captions` for captions; `remotion-render` to export MP4. Remotion is free for individuals; check `remotion-license` if a company is involved.
- **Quick:** the ffmpeg bundled with Python (no install needed):
  `FF=$(python3 -c "import imageio_ffmpeg as f; print(f.get_ffmpeg_exe())")`
  - Convert: `$FF -i in.webm -c:v libx264 -crf 20 -pix_fmt yuv420p clip.mp4`
  - Join: list files in `list.txt` (`file 'a.mp4'`), then `$FF -f concat -safe 0 -i list.txt -c copy joined.mp4`
  - Add the voice: `$FF -i joined.mp4 -i vo.m4a -map 0:v -map 1:a -c:v copy -shortest out.mp4`
  - Burn in captions: `$FF -i out.mp4 -vf subtitles=demo.srt final.mp4`
  - Check the length: `$FF -i final.mp4 2>&1 | grep Duration`
  (The path on this Mac: `/Users/claydash/Library/Python/3.9/lib/python/site-packages/imageio_ffmpeg/binaries/ffmpeg-macos-aarch64-v7.1`.)

## 5. Thumbnail and upload
- Thumbnail: a frame of the wow moment plus 3–5 words of large text, 1280×720. It shows the product, not a logo.
- YouTube: **public** (not unlisted, where the event says public), a title naming the project and sponsor tech, the description linking the repo and demo, no copyrighted music, and English captions uploaded as `.srt`.
- Watch it once in an incognito window, all the way through, before pasting the link.

## Gate
The length is under the limit (Duration line pasted), the product appears in the first 10 s, sponsor tech is visible, the voice is the user's (or an allowed choice), and the link plays in incognito.
