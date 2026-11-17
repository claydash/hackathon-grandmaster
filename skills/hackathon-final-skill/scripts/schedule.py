#!/usr/bin/env python3
"""Build the phase schedule for a hackathon in clock time.

Usage:
  schedule.py --start "2026-11-17 09:00" --deadline "2026-11-30 23:45" [--tz-note "IST"] [--hours-per-day 6]

Picks the tier from the event length and writes a markdown table to stdout
(paste it into hack/LEDGER.md). For multi-day online events, --hours-per-day is the
working time you really have each day; budgets are in working hours with caps.
Python 3.9 compatible, no dependencies.
"""
import argparse
from datetime import datetime, timedelta

# phase, share of working hours, (min_h, max_h) caps
PHASES = [
    ("0 Intake", 0.01, (0.25, 1)),
    ("1 Recon", 0.05, (0.5, 4)),
    ("2 Research", 0.05, (0.5, 6)),
    ("3 Ideate 40>5>1", 0.05, (0.75, 6)),
    ("4 Architect + spike", 0.05, (0.75, 6)),
    ("5 Build", 0.55, (2, None)),
    ("6 Double review", 0.10, (0.75, None)),
    ("7 Demo + submit", 0.14, (1, 16)),
]


def tier(total_hours):
    if total_hours <= 12:
        return "sprint"
    if total_hours <= 72:
        return "standard"
    return "online-long"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--start", required=True, help="YYYY-MM-DD HH:MM (local)")
    p.add_argument("--deadline", required=True, help="YYYY-MM-DD HH:MM (local, converted from the event TZ)")
    p.add_argument("--hours-per-day", type=float, default=None,
                   help="working hours per day (multi-day events). Default: all hours for <=72h events, 6 otherwise")
    p.add_argument("--tz-note", default="local")
    a = p.parse_args()

    fmt = "%Y-%m-%d %H:%M"
    start, deadline = datetime.strptime(a.start, fmt), datetime.strptime(a.deadline, fmt)
    submit_target = deadline - timedelta(minutes=60)
    wall = (submit_target - start).total_seconds() / 3600
    if wall <= 0:
        raise SystemExit("deadline is less than 60 minutes after start")
    t = tier(wall)
    # defaults: sprint = continuous; standard (12-72h) = 16h/day (sleep the pitcher); online-long = 6h/day
    default_hpd = {"sprint": 24.0, "standard": 16.0, "online-long": 6.0}[t]
    hpd = a.hours_per_day if a.hours_per_day else default_hpd
    days = wall / 24
    work = wall if t == "sprint" else min(wall, max(days, 1.0) * hpd)

    # allocate with caps; spill/claw back to/from Build
    alloc = {}
    for name, share, (lo, hi) in PHASES:
        h = work * share
        h = max(lo, h)
        if hi is not None:
            h = min(hi, h)
        alloc[name] = h
    fixed = sum(v for k, v in alloc.items() if not k.startswith("5"))
    alloc["5 Build"] = max(work - fixed, work * 0.4)
    scale = work / sum(alloc.values())
    alloc = {k: v * scale for k, v in alloc.items()}

    print("Tier: **%s** | wall clock %.1fh | working hours %.1fh (%s) | TZ: %s" % (
        t, wall, work, "continuous" if t == "sprint" else "%.1fh/day" % hpd, a.tz_note))
    print()
    print("| Phase | Working hours | Ends by (wall clock) |")
    print("|---|---|---|")
    cum = 0.0
    ends = {}
    tfmt = "%a %d %b" if t == "online-long" else fmt
    for name, _, _ in PHASES:
        cum += alloc[name]
        end = start + timedelta(hours=wall * (cum / work))
        ends[name[0]] = end
        print("| %s | %.1f | %s |" % (name, alloc[name], end.strftime(tfmt)))
    print()
    print("Feature freeze: **%s** | Submit target: **%s** | Deadline: %s" % (
        ends["6"].strftime(fmt), submit_target.strftime(fmt), deadline.strftime(fmt)))
    if t == "online-long":
        skeleton = ends["4"] + (ends["5"] - ends["4"]) * 0.15
        print()
        print("Online-long milestones: deployed walking skeleton by **%s**; complete submittable v1 "
              "(demo path + rough video + README) by **%s** (end of Build); Review and Demo then run as "
              "loops (review > fix > re-record) until the submit target. Submit a draft on the platform "
              "early if it allows edits." % (skeleton.strftime(tfmt), ends["5"].strftime(tfmt)))


if __name__ == "__main__":
    main()
