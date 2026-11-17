# Playbooks by event type

Recon names the event type(s). Apply each matching playbook on top of the default pipeline. Where a playbook conflicts with a skill default, the playbook wins for that event. Claims marked *(check)* vary by event; confirm them on the rules page.

## 1. Platform-locked sponsor events
*Examples: Atlassian Codegeist (Forge), Firebase hackathons, QNX, Kiro/Kiroween, cloud-vendor AI challenges.*

- **The platform is the stack.** Ignore the default stack in `hackathon-architect` wherever the platform supplies a part (runtime, hosting, storage, AI). Judges are usually platform staff, and "how deeply and correctly did they use our platform" is often a criterion in its own right.
- **Day-1 hello world on the platform**, deployed. Platform sign-up, CLI install, licences, SDK/VM images and app approval can take hours or days. Start them in `hackathon-prep`.
- Use the platform's **newest** features (check its changelog for the last 3 months). Sponsors want their new launch showcased.
- Find out what **proof of platform use** the submission needs *(check)*: config folders committed, an app/listing ID, screenshots, or a "How we used X" section. Put it in `SUBMISSION.md` on day 1.
- Read the platform's official sample apps and design guidelines. Judges notice native-looking UI.
- Marketplace or listing bonus prizes: check whether publishing the app earns extra points *(check)*.

## 2. Multi-week online events (Devpost-style, judged asynchronously)
- **The video and the submission page are the product the judges see.** Judges often spend only a few minutes per entry, and many run a first pass/fail round on requirements *(check)*. Missing one required item is a silent loss.
- Run `scripts/schedule.py` with honest `--hours-per-day`. Hit the milestones: deployed skeleton early, a complete **submittable v1 with a rough video by the end of Build**, then review → fix → re-record loops.
- If the platform allows editing before the deadline, **submit a draft early** and update it.
- Write the description with one heading per judging criterion, in the criterion's own words.
- Each working day: start a session with `hackathon resume`, run one plan → build → deploy → ledger cycle, and end with the ledger updated. Context resets between days are expected.
- Read the event's **Updates and Discussion** tabs weekly. Rule clarifications land there.

## 3. In-person 24–48h events
- Visit sponsor booths in the first hour: ask what they hope to see, which API feature is new, and what the last winners did. Log it in `RECON.md`.
- Sleep plan: the pitcher sleeps before judging. Freeze on time.
- Expo judging: a 30-second version of the pitch, the demo running on a loop, a QR code to the live URL.
- Mentors are free senior engineers. Bring them blockers past the 20-minute rule.

## 4. AI / agent tracks
- Show the agent doing a **real task end to end**, with a visible trace of its reasoning or tool calls (judges want to see it's not scripted).
- Write a 10-case **eval set** for the core AI behaviour and show the pass rate. Judges in 2026 ask "how do you know it works?"
- Control latency (streaming, caching demo inputs) and cost (per-run cap).
- Show a before/after: the task done by hand vs by the agent, with time saved.
- Avoid a plain chat UI unless chat is the point. Prefer the agent acting inside the user's real tool.

## 5. Web3 (ETHGlobal-style)
- Deploy to the required testnet early. Verify contracts on the block explorer. Link the addresses in the README.
- Partner prizes stack, but there is usually a cap on how many you can select *(check)*. Pick the stack that maximises expected value from `RECON.md`.
- Wallet onboarding kills demos. Pre-fund demo wallets and use account abstraction or embedded wallets if a sponsor offers them.

## 6. ML / data science
- Build a baseline first (the simplest model) and report the metric, then improve. Keep a hold-out set and check for data leakage.
- Demo through an interactive app (Streamlit, Gradio or a web page), not a notebook.
- Show error analysis: where the model fails and why.

## 7. Hardware / embedded / automotive (e.g. QNX)
- Simulator or VM first; real hardware later. Shipping, flashing and driver issues eat days.
- Record the physical demo on video in good light as soon as it works once. Hardware fails at demo time.
- Show the system's constraints honestly (real-time, safety, resource limits). Embedded judges care about them.

## 8. Mobile
- Expo plus a QR code to Expo Go for judges. App-store or TestFlight review takes too long for most deadlines.
- Record on a real device, with touches shown.

## 9. Social-good / impact tracks
- One real stakeholder quote or conversation beats ten statistics. Get it in the first 20% of the time.
- Name the measurable outcome and who pays or deploys it.

## 10. Team shape
- **Solo:** one wow moment, not three. Agents are the team; the user owns the pitch, the voice-over and the final calls. Cut the idea count to 30 if time is short.
- **With human teammates:** assign humans to what agents do worst: user interviews, recording, design taste, pitching. Put their tasks in `PLAN.md` with owners. Hold a 10-minute sync at each gate. One person owns the submission.
- **Team-required events:** if the event needs a team of N and you don't have one, find teammates during intake (event Discord or teammate-finder). It is a hard filter.
