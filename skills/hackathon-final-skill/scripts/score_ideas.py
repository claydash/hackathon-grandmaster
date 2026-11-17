#!/usr/bin/env python3
"""Rank hackathon ideas from hack/ideas.csv. Deterministic: no model arithmetic.

CSV columns (header row required):
  id,name,f_demoable,f_rules,f_required_tech,f_not_clone,f_wow30,<criteria...>,<internal...>
  - f_* columns: 1 = pass, 0 = fail (any 0 removes the idea)
  - every other numeric column is a score 1-10. For two blind scorers, use suffixes
    _a and _b (e.g. impact_a, impact_b); they are averaged and gaps >= 3 are flagged.

Weights: --weights "impact=0.25,technical=0.25,creativity=0.25,design=0.25,demo_wow=0.3,feasibility=0.3,prize_stack=0.1,judge_fit=0.1,unfair_adv=0.1"
Official criteria weights sum to 1 (as published); internal factors (demo_wow, feasibility,
prize_stack, judge_fit, unfair_adv, platform_depth) should total about 1 so the event's own criteria
carry about half. The weighted total is normalised to 0-10.

Usage: score_ideas.py hack/ideas.csv --weights "..." [--top 5]
"""
import argparse
import csv
from collections import OrderedDict


def parse_weights(s):
    """Column names must be snake_case (use innovation_creativity, not "Innovation, Creativity")."""
    w = OrderedDict()
    for part in s.split(","):
        part = part.strip()
        if not part:
            continue
        if part.count("=") != 1:
            raise SystemExit("bad weight '%s': use name=number, names in snake_case" % part)
        k, v = part.split("=")
        w[k.strip()] = float(v)
    return w


def num(r, col):
    v = str(r.get(col, "")).strip()
    if v == "":
        raise SystemExit("idea %s: blank cell '%s' (fill it and re-run)" % (r.get("id"), col))
    try:
        return float(v)
    except ValueError:
        raise SystemExit("idea %s: '%s' is not a number in '%s'" % (r.get("id"), v, col))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("csv")
    p.add_argument("--weights", required=True)
    p.add_argument("--top", type=int, default=5)
    a = p.parse_args()
    weights = parse_weights(a.weights)
    total_w = sum(weights.values())
    INTERNAL = {"demo_wow", "feasibility", "prize_stack", "judge_fit", "unfair_adv", "platform_depth"}
    iw = sum(v for k, v in weights.items() if k in INTERNAL)
    ow = total_w - iw
    if iw > ow * 1.25:
        print("WARNING: internal factors (%.2f) outweigh the official judging criteria (%.2f). "
              "Judges score on their criteria; rebalance unless you mean it.\n" % (iw, ow))

    rows = list(csv.DictReader(open(a.csv, newline="")))
    if not rows:
        raise SystemExit("no rows")
    header = set(rows[0].keys())
    missing = [k for k in weights if k not in header and not (k + "_a" in header and k + "_b" in header)]
    if missing:
        raise SystemExit("weights with no CSV column (need <name> or <name>_a + <name>_b): %s" % ", ".join(missing))
    filters = [c for c in rows[0].keys() if c.startswith("f_")]
    survivors, cut, flags = [], [], []
    for r in rows:
        failed = [f for f in filters if str(r.get(f, "")).strip().lower() not in ("1", "y", "yes", "true", "pass")]
        if failed:
            cut.append((r["id"], r["name"], failed))
            continue
        score = 0.0
        for k, w in weights.items():
            if k in r:
                v = num(r, k)
            elif (k + "_a") in r and (k + "_b") in r:
                va, vb = num(r, k + "_a"), num(r, k + "_b")
                if abs(va - vb) >= 3:
                    flags.append("%s %s: %s %g vs %g" % (r["id"], r["name"], k, va, vb))
                v = (va + vb) / 2
            if not 1 <= v <= 10:
                raise SystemExit("idea %s score %s=%g out of 1-10" % (r["id"], k, v))
            score += v * w
        survivors.append((score / total_w, r))

    survivors.sort(key=lambda x: -x[0])
    print("Ideas: %d | cut by filters: %d | survivors: %d\n" % (len(rows), len(cut), len(survivors)))
    print("| Rank | ID | Idea | Score /10 |")
    print("|---|---|---|---|")
    for i, (s, r) in enumerate(survivors, 1):
        mark = " **TOP %d**" % a.top if i <= a.top else ""
        print("| %d | %s | %s%s | %.2f |" % (i, r["id"], r["name"], mark, s))
    if len(survivors) > a.top:
        gap = survivors[a.top - 1][0] - survivors[a.top][0]
        if gap < 0.2:
            print("\nWARNING: #%d and #%d are within %.2f: tie-break in the council." % (a.top, a.top + 1, gap))
    if flags:
        print("\nScorer disagreements (>=3 points), settle with a written reason:")
        for f in flags:
            print("- " + f)
    if cut:
        print("\nCut:")
        for i, n, f in cut:
            print("- %s %s: failed %s" % (i, n, ", ".join(f)))


if __name__ == "__main__":
    main()
