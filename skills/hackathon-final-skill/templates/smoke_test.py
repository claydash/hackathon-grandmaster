#!/usr/bin/env python3
"""Demo-path smoke test (and draft-video recorder). Edit STEPS to match SPEC.md's demo path.

    python3 smoke_test.py https://your-app.vercel.app            # test
    python3 smoke_test.py http://localhost:3000 --record          # test + record smoke/video/*.webm (draft demo video)
    python3 smoke_test.py <url> --login                           # open a visible browser, log in by hand, save auth
    python3 smoke_test.py <url> --auth auth.json                  # reuse saved login (Forge/Atlassian, Firebase auth...)

Screenshots go to ./smoke/. Exits 1 on the first failing step. JS errors are warnings unless --strict.
Apps with no web UI (CLI, QNX/embedded, VM): don't use this; write a scripted CLI check and a
screen-recorded run instead (see hackathon-build "Platform-locked proof").
Requires: pip install playwright && python3 -m playwright install chromium
"""
import argparse, os, sys, time
from playwright.sync_api import sync_playwright

# Each step: (name, action, arg, expect_text)
# actions: goto <path> | click <selector> | fill (<selector>, <text>) | press (<selector>, <key>)
#          upload (<selector>, <file path>) | wait_text <text> | sleep <seconds>
STEPS = [
    ("open home", "goto", "/", "<text visible on landing>"),
    # ("enter input", "fill", ("textarea", "<demo input>"), None),
    # ("submit", "press", ("textarea", "Enter"), None),
    # ("upload file", "upload", ("input[type=file]", "demo/sample.pdf"), None),
    # ("run", "click", "text=<button label>", None),
    # ("see result", "wait_text", "<text in the result>", None),
]


def run_step(page, base, action, arg):
    if action == "goto":
        for attempt in range(3):  # cold-start deploys
            try:
                page.goto(base.rstrip("/") + arg, wait_until="domcontentloaded", timeout=45000)
                return
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(5)
    elif action == "click":
        page.click(arg, timeout=15000)
    elif action == "fill":
        page.fill(arg[0], arg[1], timeout=15000)
    elif action == "press":
        page.press(arg[0], arg[1], timeout=15000)
    elif action == "upload":
        page.set_input_files(arg[0], arg[1], timeout=15000)
    elif action == "wait_text":
        page.get_by_text(arg).first.wait_for(timeout=90000)
    elif action == "sleep":
        time.sleep(float(arg))
    else:
        raise ValueError("unknown action %s" % action)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base", nargs="?", default="http://localhost:3000")
    ap.add_argument("--record", action="store_true", help="record a video of the run to smoke/video/")
    ap.add_argument("--auth", help="storage-state JSON from --login")
    ap.add_argument("--login", action="store_true", help="headed browser; log in, then press Enter here")
    ap.add_argument("--strict", action="store_true", help="fail on any JS page error")
    a = ap.parse_args()
    os.makedirs("smoke", exist_ok=True)

    with sync_playwright() as p:
        if a.login:
            b = p.chromium.launch(headless=False)
            ctx = b.new_context()
            ctx.new_page().goto(a.base)
            input("Log in in the browser window, then press Enter here... ")
            ctx.storage_state(path="auth.json")
            print("Saved auth.json (add it to .gitignore)")
            b.close()
            return

        t0 = time.time()
        b = p.chromium.launch(headless=True)
        kw = {"viewport": {"width": 1440, "height": 900}}
        if a.auth:
            kw["storage_state"] = a.auth
        if a.record:
            kw["record_video_dir"] = "smoke/video"
            kw["record_video_size"] = {"width": 1440, "height": 900}
        ctx = b.new_context(**kw)
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        for i, (name, action, arg, expect) in enumerate(STEPS, 1):
            try:
                run_step(page, a.base, action, arg)
                if expect:
                    page.get_by_text(expect).first.wait_for(timeout=45000)
                page.screenshot(path="smoke/%02d-%s.png" % (i, name.replace(" ", "-")), full_page=True)
                print("PASS %02d %s (%.1fs)" % (i, name, time.time() - t0))
            except Exception as e:
                page.screenshot(path="smoke/%02d-FAIL.png" % i, full_page=True)
                print("FAIL %02d %s: %s" % (i, name, str(e).splitlines()[0]))
                ctx.close(); b.close(); sys.exit(1)
        ctx.close()  # flushes the video file
        b.close()
    if errors:
        print("JS errors during run (%s):\n- %s" % ("FAIL" if a.strict else "warning", "\n- ".join(errors[:10])))
        if a.strict:
            sys.exit(1)
    print("SMOKE PASS: %d steps in %.1fs" % (len(STEPS), time.time() - t0))
    if a.record:
        print("Draft video: smoke/video/*.webm. Convert: ffmpeg -i in.webm -c:v libx264 -crf 20 demo.mp4")


if __name__ == "__main__":
    main()
