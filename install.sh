#!/usr/bin/env bash
# Link the pack into Claude Code and install what it depends on. Safe to re-run.
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/.claude/skills"
mkdir -p "$DEST"
for d in "$REPO"/skills/*/; do
  name="$(basename "$d")"
  if [ -e "$DEST/$name" ] && [ ! -L "$DEST/$name" ]; then
    echo "skip $name: a real folder already exists at $DEST/$name (move it first)"; continue
  fi
  ln -sfn "$REPO/skills/$name" "$DEST/$name"
done
echo "Linked $(ls -d "$REPO"/skills/*/ | wc -l | tr -d ' ') skills into $DEST"

# Official vendor skills the pack uses (see skills/hackathon-skill-scout/REGISTRY.md)
for r in firebase/agent-skills atlassian/forge-skills remotion-dev/skills; do
  npx -y skills add "$r" -g -y </dev/null >/dev/null 2>&1 && echo "installed $r" || echo "could not install $r (run: npx skills add $r -g -y)"
done

python3 -m pip install --user -q playwright imageio-ffmpeg && python3 -m playwright install chromium-headless-shell >/dev/null 2>&1 || echo "install playwright/imageio-ffmpeg manually"
python3 "$DEST/hackathon-final-skill/scripts/check_pack.py"
