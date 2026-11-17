# Firebase AI Logic hybrid inference (#BuildHybridAI 2026)

**Event:** https://firebasehybridaihackathon.devpost.com/ · deadline **30 Nov 2026, 14:00 PT = 1 Dec 03:30 IST** · $30k: Grand $10k (+ interview + Firebase blog), runners-up $7k/$4k, Best iOS / Android / Web-Chrome $3k each · **multi-platform apps get "strong consideration" for the Grand Prize** · Stage 1 pass/fail, then 4 equal criteria scored 1–5: Technological Implementation, Design, Potential Impact, Quality of the Idea · "automated AI-driven analysis" may be used.
**Must:** a Gen AI app using **Firebase AI Logic hybrid inference** (Web/Chrome Gemini Nano, Android Gemini Nano, or iOS Apple Foundation Models), **imported and actually called at runtime**, not just named in the README. App Check is required (debug tokens accepted). A public GitHub/GitLab repo with an open-source licence shown in About (Apache preferred). Video ≤ 3 min, public YouTube, English, showing the app running. Free to test; hosted demo strongly encouraged. Existing apps only if significantly updated after 11 Nov (disclose it).
**Allowed:** AI coding assistants (named explicitly).
**Load:** `firebase-ai-logic-basics` (covers hybrid), `firebase-basics`, `firebase-hosting-basics` or `firebase-app-hosting-basics`, `firebase-auth-basics`, `firebase-firestore`, `firebase-security-rules-auditor`.

## What "hybrid" means
On-device model when available, cloud Gemini as fallback (or the reverse). Modes: `PREFER_ON_DEVICE`, `ONLY_ON_DEVICE`, `PREFER_IN_CLOUD`, `ONLY_IN_CLOUD`. The default cloud fallback is `gemini-3.5-flash-lite`.

## Setup
- Firebase project → console AI Logic guided setup with the **Gemini Developer API** (free start; the Agent Platform/Vertex backend needs Blaze billing). The SDK must be `firebase` ≥ 12.5.0.
- Web on-device: **Chrome Desktop 139+**, enable `chrome://flags/#prompt-api-for-gemini-nano-multimodal-input`, then check `await LanguageModel.availability()`. The model download takes minutes. Call `initializeDeviceModel` after a user gesture.
- App Check is enforced automatically since July 2026. Localhost needs `self.FIREBASE_APPCHECK_DEBUG_TOKEN = true` and the token registered. Never ship the debug token.
- Hello world: cloud-only 30–60 min, plus 15–30 min for on-device.

## Limits that shape the idea
On-device: **single-turn text, plus JPEG/PNG image input, structured JSON/enum output, max 9,216 tokens.** No chat, tools, grounding, audio, video or PDF on device. Those fall back to cloud in `PREFER_*` modes and throw in `ONLY_ON_DEVICE`. Hybrid doesn't support the Live API or server prompt templates. Quota: 100 requests/min/user/region by default, and 429s on the Developer API.
**Idea shape that fits:** a privacy-first or offline-first first pass on device (classify, extract, redact, quick suggestions), with cloud for the hard cases. Show both paths and *why* each runs where it does.

## Gotchas
1. Silent fallback to cloud: **log and show on screen which path ran** (device or cloud). It's also great demo evidence.
2. Judges' browsers may lack the flag. The app must work fully in cloud mode, with on-device shown in the video.
3. App Check 403s on localhost without a debug token.
4. Older tutorials say "Vertex AI"; it's now "Agent Platform Gemini API".
5. Optional Google quota/account sprints close 18 Nov and 25 Nov (10:00 PT).

## Proof
Code that imports and calls AI Logic; a description of how hybrid is used; the video shows the platform running and the device/cloud indicator. Multi-platform (Web + Android) is a stated Grand Prize edge.
**Winner pattern:** Google's Gemini winners skew toward accessibility and real-world multimodal use (`CASES.md` #19–24).
