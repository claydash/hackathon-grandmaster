#!/usr/bin/env python3
"""Plan hours across several hackathons. Deterministic; inputs are estimates you can edit.

Usage: portfolio.py events.csv --start "2026-11-17 09:00" --hours-per-week 30 [--include id,id] [--exclude id]
Columns: id,name,deadline_ist,reachable_usd,p_win,hours_needed,status,blocker,notes
  reachable_usd  prizes this build could realistically take together (respect stacking rules)
  p_win          chance of taking them with a strong entry (refine after recon; start low)
  hours_needed   working hours for a strong entry, prep to submit
Picks the set with the best expected value that fits before each deadline (earliest-deadline-first),
then prints a week-by-week plan. Blocked events (blocker set) are flagged and excluded unless --include names them.
"""
import argparse, csv
from datetime import datetime, timedelta
from itertools import combinations

FMT = "%Y-%m-%d %H:%M"


def feasible(events, start, hpw):
    """EDF: cumulative hours needed by each deadline must fit available hours by then."""
    need = 0.0
    for e in sorted(events, key=lambda e: e["dl"]):
        need += e["h"]
        avail = max(0.0, (e["dl"] - timedelta(hours=1) - start).total_seconds() / 3600 / 168 * hpw)
        if need > avail + 1e-9:
            return False, e
    return True, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--start", required=True)
    ap.add_argument("--hours-per-week", type=float, required=True)
    ap.add_argument("--include", default="")
    ap.add_argument("--exclude", default="")
    a = ap.parse_args()
    start = datetime.strptime(a.start, FMT)
    inc = set(x for x in a.include.split(",") if x)
    exc = set(x for x in a.exclude.split(",") if x)

    evs = []
    for r in csv.DictReader(open(a.csv)):
        dl = datetime.strptime(r["deadline_ist"], FMT)
        e = dict(id=r["id"], name=r["name"], dl=dl, ev=float(r["reachable_usd"]) * float(r["p_win"]),
                 h=float(r["hours_needed"]), blocker=r.get("blocker", "").strip(), notes=r.get("notes", ""))
        e["evh"] = e["ev"] / e["h"]
        if dl <= start or e["id"] in exc:
            continue
        if e["blocker"] and e["id"] not in inc:
            e["skip"] = "blocked: " + e["blocker"]
        evs.append(e)

    print("Inputs are estimates: refine p_win and hours_needed after each event's recon.\n")
    print("| Event | Deadline (IST) | Exp. value | Hours | $/hour | Status |")
    print("|---|---|---|---|---|---|")
    for e in sorted(evs, key=lambda e: -e["evh"]):
        print("| %s | %s | $%.0f | %.0f | $%.0f | %s |" % (e["name"], e["dl"].strftime("%d %b %H:%M"), e["ev"], e["h"],
                                                          e["evh"], e.get("skip", "ok")))
    cand = [e for e in evs if "skip" not in e]
    best, best_ev = [], -1
    for k in range(len(cand), 0, -1):
        for combo in combinations(cand, k):
            ok, _ = feasible(combo, start, a.hours_per_week)
            v = sum(e["ev"] for e in combo)
            if ok and v > best_ev:
                best, best_ev = list(combo), v
    print("\n**Best feasible set at %.0f h/week:** %s (expected value $%.0f, %.0f h)" % (
        a.hours_per_week, ", ".join(e["name"] for e in sorted(best, key=lambda e: e["dl"])) or "none",
        max(best_ev, 0), sum(e["h"] for e in best)))
    dropped = [e for e in cand if e not in best]
    if dropped:
        print("Dropped (doesn't fit, or lower value per hour): " + ", ".join(e["name"] for e in dropped))
    ok, fail = feasible(cand, start, a.hours_per_week)
    if not ok:
        print("Doing all unblocked events would miss **%s**. Needs more hours/week or fewer events." % fail["name"])

    # week-by-week: EDF fill
    print("\n| Week of | Hours | Work on |")
    print("|---|---|---|")
    remaining = {e["id"]: e["h"] for e in best}
    order = sorted(best, key=lambda e: e["dl"])
    wk = start
    while any(v > 0.01 for v in remaining.values()) and wk < max(e["dl"] for e in best):
        budget, parts = a.hours_per_week, []
        for e in order:
            if remaining[e["id"]] <= 0.01 or e["dl"] <= wk:
                continue
            t = min(budget, remaining[e["id"]])
            if t > 0:
                parts.append("%s %.0fh" % (e["name"], t))
                remaining[e["id"]] -= t
                budget -= t
            if budget <= 0:
                break
        print("| %s | %.0f | %s |" % (wk.strftime("%d %b"), a.hours_per_week - budget, ", ".join(parts) or "slack"))
        wk += timedelta(days=7)


if __name__ == "__main__":
    main()
