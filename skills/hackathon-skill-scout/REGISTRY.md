# Skill Registry (vetted)

Re-vet anything older than 3 months. Overlays are fixes or extra notes the pack applies on top of a vendor skill.

| Skill / set | Source | Signal | Use for | Phase | Overlay notes | Vetted |
|---|---|---|---|---|---|---|
| `firebase-*` (13 skills, incl. `firebase-ai-logic-basics`) | firebase/agent-skills (official) | ~187K installs | Firebase setup, AI Logic incl. hybrid inference, Hosting/App Hosting, Firestore, Auth, rules audit | 4–6 | See `hackathon-platforms/firebase.md`: #BuildHybridAI needs AI Logic **called at runtime**, App Check, Chrome 139+ flag for on-device; log which path (device/cloud) ran | 2026-11-17 |
| `remotion-*` (13 skills) | remotion-dev/skills (official) | ~840K installs | Programmatic demo videos: create, captions, render, studio | 7 | Wrapped by `hackathon-video`. **Licence:** free for individuals and small teams; companies above the size limit need a paid licence (see `remotion-license`) | 2026-11-17 |
| `forge-*` (7 skills) | atlassian/forge-skills (official) | ~550 installs/skill, official | Forge build, debug, pre-release review, security review (pinned, checksum-verified scanners), cost, Teamwork Graph connector | 4–6 | See `hackathon-platforms/forge.md`: Codegeist bonus prizes (Rovo, MCP, Teamwork Graph, Marketplace); test the **production** install link judges will use | 2026-11-17 |
| `karpathy-guidelines` | forrestchang/andrej-karpathy-skills | high stars | Engineer discipline | 5 | none | 2026-11-16 |
| `webapp-testing` | anthropics/skills (official) | official | Playwright testing | 5–6 | Pack uses `templates/smoke_test.py` for the demo path | 2026-11-16 |
| `superpowers` (plugin) | obra/superpowers | most-recommended pack | Optional build boost | 5 | Not installed (plugin install needs the user: `/plugin install superpowers@claude-plugins-official`) | 2026-11-16 |

## Looked at and not used
| Skill | Why not | Date |
|---|---|---|
| feiskyer/claude-code-settings@kiro-skill, jasonkneen/kiro@spec-driven-development | Third-party imitations of Kiro's spec flow; Kiroween needs *real* Kiro use, so the official docs-based guide in `hackathon-platforms/kiro.md` is used instead | 2026-11-17 |
| QNX skills (1–5 installs) | Too weak; guide built from QNX docs | 2026-11-17 |
| samber/dev-event-organizer-skills, champion-kit `hackathon` | For organising hack days, not winning external ones | 2026-11-17 |
| Devpost writer skills (1–4 installs) | Too weak; `hackathon-demo` + `hackathon-submit` cover it | 2026-11-17 |
| `xcode-project-setup`, `firebase-analytics`, `firebase-crashlytics`, `firebase-remote-config-basics`, `remotion-maps` | Installed with their vendor sets; harmless, rarely needed for hackathons | 2026-11-17 |
