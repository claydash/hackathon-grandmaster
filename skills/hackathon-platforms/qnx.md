# QNX 8.0 (QNX Global Hackathon)

**Event:** https://qnx.devpost.com/ · deadline **15 Dec 2026, 14:00 ET = 16 Dec 00:30 IST** · $50k: Grand $10k (+ podcast + coffee chat with the QNX CEO); 5 category winners $4k + 5 runners-up $2k (Robotics & Medical, Automotive & Mobility, Low-level Software, Developer Tooling & Host Tools, Open-Source Contribution & Ports); 3 honourable mentions $1k; **Best Codelab/Tutorial $3.5k; Best use of QNX-specific tech $3.5k**; Community Choice (swag) · stacking: one Overall + one Bonus + one Community Choice · judges are 9 QNX staff · Stage 1 pass/fail; 4 equal criteria: Technological Implementation, Design, Potential Impact, Innovation & AI Creativity.
**Must:** runs on or targets **QNX 8.0** (free via QNX Everywhere; QEMU or Raspberry Pi 5 is fine); build and run instructions stating the QNX version, target and toolchain; **identify the QNX-specific files, code or demo** (not just a README mention); public repo with an OSI licence in About; video < 3 min, public YouTube. New work from 2 Nov, or significantly updated. Ports need a new repo (no forks) plus the upstream/PR URL.

## Setup (start today: big downloads)
- myQNX account → qnx.com/products/everywhere → accept the non-commercial terms → licence issued (described as near-instant [U]) → QNX Software Center → SDP 8.0 (`~/qnx800`).
- **Host:** SDP host tools are Linux-first; macOS host support [U]. On this Mac, plan an **Ubuntu 22.04/24.04 VM or cloud box**. Apple-silicon nested QEMU is a risk, so test it in prep.
- QEMU target: install `com.qnx.qnx800.quickstart.qemu`, then `source qnxsdp-env.sh` (in **every** shell) → `mkqnximage --run` (`--getip`, `--stop`). It needs the `virbr0` bridge config. Pi 5: `com.qnx.qnx800.quickstart.rpi5` image (Developer Desktop and audio since Jan 2026).
- Hello world: about 1–2 h the first time (mostly downloads). `qcc hello.c -o hello` → `scp` to the VM → run.

## What to show QNX judges
Real-time and safety: **measured** deterministic latency or jitter (put the chart in the video); microkernel message passing (`MsgSend/MsgReceive/MsgReply`) or a user-space resource manager; the hypervisor; Screen graphics; Pi 5 camera + ROS 2 + AI. The **Codelab/Tutorial** and **QNX-specific tech** bonuses are winnable by a solo builder alongside a category entry.

## Gotchas
1. Forgetting `source qnxsdp-env.sh` → `qcc` not found.
2. Error 2 (ENOENT) in a custom image: wrong binary path. Check with `dumpifs` and use `/proc/boot/...`.
3. Error 83 (ELIBACC): missing shared libs. Check with `readelf -d bin | grep NEED`; the loader `ldqnx-64.so.2` needs a symlink.
4. x86_64 vs aarch64le mismatch between image and toolchain.
5. 4 GB VM RAM can be too little; the default QEMU image has no Vulkan.
6. Python, Rust and Go support on QNX 8.0 is unverified [U]. Plan for C/C++.

## Proof (judges have no hardware)
A screen recording with the QNX shell visible (`uname -a`, `pidin`, `slog2info`, `showmem`); the repo holds the `qcc` build, image build files, and **one command that reproduces it on QEMU**; the README lists QNX-specific files.
