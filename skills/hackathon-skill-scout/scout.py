#!/usr/bin/env python3
"""Find the best existing agent skill for a need, ranked by installs and GitHub stars.

Usage: scout.py "<query>" ["<query 2>" ...] [--top 8]
1. skills.sh registry (npx skills find): ranked by installs
2. GitHub stars of each source repo (gh api)
3. Fallback: GitHub topic search (claude-skills / agent-skills) sorted by stars
Prints a ranked table with a vetting verdict. Read-only: installs nothing.
"""
import json, re, subprocess, sys

OFFICIAL = {"anthropics", "vercel-labs", "microsoft", "google", "firebase", "atlassian", "remotion-dev",
            "supabase", "stripe", "cloudflare", "github", "aws", "awslabs", "openai", "obra", "googleapis"}
ANSI = re.compile(r"\x1b\[[0-9;]*[a-zA-Z]")


def sh(cmd, timeout=120):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL).stdout
    except Exception:
        return ""


def installs(s):
    m = re.match(r"([\d.]+)\s*([KM]?)", s)
    if not m:
        return 0
    return int(float(m.group(1)) * {"": 1, "K": 1e3, "M": 1e6}[m.group(2)])


stars_cache = {}


def stars(repo):
    if repo not in stars_cache:
        out = sh(["gh", "api", "repos/" + repo, "--jq", ".stargazers_count,.pushed_at,.archived"], 30).split()
        stars_cache[repo] = (int(out[0]), out[1][:10], out[2] == "true") if len(out) == 3 else (None, "?", False)
    return stars_cache[repo]


def verdict(owner, inst, st, archived):
    if archived:
        return "AVOID (archived)"
    if owner in OFFICIAL:
        return "OK (official)"
    if inst >= 1000 or (st or 0) >= 500:
        return "OK (popular; read before use)"
    if inst >= 100 or (st or 0) >= 100:
        return "MAYBE (read fully, check scripts)"
    return "WEAK (prefer building or another option)"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    top = int(sys.argv[sys.argv.index("--top") + 1]) if "--top" in sys.argv else 8
    if "--top" in sys.argv:
        args = [a for a in args if a != str(top)]
    if not args:
        raise SystemExit(__doc__)
    for q in args:
        words = [w.lower() for w in re.split(r"\W+", q) if len(w) > 2]
        out = ANSI.sub("", sh(["npx", "-y", "skills", "find", q], 180))
        rows, seen = [], set()
        for m in re.finditer(r"([\w.-]+)/([\w.-]+)@([\w.:-]+)\s+([\d.]+[KM]?)\s+installs?", out):
            owner, repo, skill, inst = m.group(1), m.group(2), m.group(3), installs(m.group(4))
            if (owner, repo, skill) in seen:
                continue
            seen.add((owner, repo, skill))
            hay = (owner + " " + repo + " " + skill).lower()
            rel = sum(w in hay for w in words)
            rows.append([rel, owner, repo, skill, inst])
        rows.sort(key=lambda r: (-r[0], -r[4]))
        print("\n### %s" % q)
        print("| Skill | Relevant | Installs | Repo stars | Last push | Verdict | Install |")
        print("|---|---|---|---|---|---|---|")
        for rel, owner, repo, skill, inst in rows[:top]:
            st, pushed, arch = stars(owner + "/" + repo)
            v = verdict(owner, inst, st, arch)
            if st is not None and st < 50 and owner not in OFFICIAL and inst >= 1000:
                v += "; low stars vs installs, check it"
            print("| %s/%s@%s | %s | %s | %s | %s | %s | `npx skills add %s/%s@%s -g -y` |" % (
                owner, repo, skill, "yes" if rel else "no", inst, st if st is not None else "?", pushed, v,
                owner, repo, skill))
        if not rows:
            print("| (no registry hits) | | | | | | |")
    # GitHub fallback
    print("\nGitHub topic fallback (top by stars, for: %s):" % ", ".join(args))
    for q in args:
        out = sh(["gh", "search", "repos", q, "--topic", "claude-skills", "--sort", "stars", "--limit", "3",
                  "--json", "fullName,stargazersCount,updatedAt"], 60)
        try:
            for r in json.loads(out or "[]"):
                print("- %s ★%s (updated %s)" % (r["fullName"], r["stargazersCount"], r["updatedAt"][:10]))
        except ValueError:
            pass


if __name__ == "__main__":
    main()
