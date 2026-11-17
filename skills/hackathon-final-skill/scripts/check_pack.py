#!/usr/bin/env python3
"""Consistency check for the hackathon skill pack. Run after every edit (hackathon-self-improve does).

Checks: each skill folder has SKILL.md with name == folder and a description; every skill named in
backticks exists (or is a known plugin/built-in); phase budgets agree across schedule.py, SKILL.md
and PROMPT.md and sum to 100; SKILL.md version == top CHANGELOG entry; scripts compile.
Exit code 1 on any failure.
"""
import os, re, sys, glob

ROOT = os.path.expanduser("~/.claude/skills")
MAIN = os.path.join(ROOT, "hackathon-final-skill")
EXTERNAL = {"superpowers", "claude-api", "code-review", "security-review", "dataviz", "main", "reset",
            "council", "skill-creator"}
errors = []


def read(p):
    with open(p) as f:
        return f.read()


pack = sorted(d for d in os.listdir(ROOT) if d.startswith("hackathon-"))
for d in pack:
    p = os.path.join(ROOT, d, "SKILL.md")
    if not os.path.exists(p):
        errors.append("%s: no SKILL.md" % d); continue
    s = read(p)
    m = re.search(r"^name:\s*(\S+)", s, re.M)
    if not m or m.group(1) != d:
        errors.append("%s: frontmatter name mismatch" % d)
    if not re.search(r"^description:\s*\S", s, re.M):
        errors.append("%s: missing description" % d)
    for ref in set(re.findall(r"`([a-z0-9][a-z0-9-]+(?::[a-z0-9-]+)?)`", s)):
        if ":" in ref or ref in EXTERNAL or "." in ref:
            continue
        if re.fullmatch(r"[a-z]+-[a-z0-9-]+", ref) and not os.path.isdir(os.path.join(ROOT, ref)):
            if ref.startswith("hackathon-") or ref in ("karpathy-guidelines", "webapp-testing", "frontend-design",
                                                       "impeccable", "taste-skill", "21st-ui", "web-quality-audit",
                                                       "best-practices", "human-text"):
                errors.append("%s: references missing skill `%s`" % (d, ref))

# budgets
sched = read(os.path.join(MAIN, "scripts", "schedule.py"))
sp = [int(round(float(x) * 100)) for x in re.findall(r'\("\d [^"]*", ([0-9.]+),', sched)]
main = read(os.path.join(MAIN, "SKILL.md"))
mp = [int(x) for x in re.findall(r"^\| \d+ \|[^\n]*?\| (\d+)% ?[^|]*\|", main, re.M)]
prompt = read(os.path.join(MAIN, "PROMPT.md"))
pp = [int(x) for x in re.findall(r"^## Phase \d[^\n]*\(about (\d+)%", prompt, re.M)]
if sum(sp) != 100:
    errors.append("schedule.py budgets sum to %d, not 100" % sum(sp))
if mp and mp != sp:
    errors.append("SKILL.md budgets %s != schedule.py %s" % (mp, sp))
if pp and pp != sp[1:len(pp) + 1]:
    errors.append("PROMPT.md budgets %s != schedule.py %s" % (pp, sp[1:len(pp) + 1]))

led = read(os.path.join(MAIN, "templates", "LEDGER.md"))
lp = [int(x) for x in re.findall(r"^\| -?\d[^|]*\| (\d+)% \|", led, re.M)]
if lp and lp != sp:
    errors.append("templates/LEDGER.md budgets %s != schedule.py %s" % (lp, sp))

# version
v = re.search(r"^version:\s*(\S+)", main, re.M)
c = re.search(r"^## v(\S+)", read(os.path.join(MAIN, "CHANGELOG.md")), re.M)
if not v or not c or v.group(1) != c.group(1):
    errors.append("version mismatch: SKILL.md %s vs CHANGELOG %s" % (v and v.group(1), c and c.group(1)))

for f in glob.glob(os.path.join(MAIN, "scripts", "*.py")) + glob.glob(os.path.join(MAIN, "templates", "*.py")):
    try:
        compile(read(f), f, "exec")
    except SyntaxError as e:
        errors.append("compile: %s: %s" % (f, e))

print("pack: %d skills | budgets %s (sum %d)" % (len(pack), sp, sum(sp)))
if errors:
    print("FAIL"); [print(" - " + e) for e in errors]; sys.exit(1)
print("PASS")
