#!/bin/bash
# Build + render + mix the given acts (default 0 1 2 3). VERT=1 for the 9:16 part dirs.
set -e
CLI=/home/user/portfolio/.claude/skills/hyperframes/scripts/plugin-cli.mjs
B=/home/user/portfolio/offside-stories/lf-15-nld-rivalry/build
cd /home/user/offside-stories/lf15
ACTS="${@:-0 1 2 3}"
for a in $ACTS; do
  python3 $B/scenes.py $a
  D=act$a; [ "$VERT" = "1" ] && D=act${a}v
  (cd $D && node $CLI render -o graphics.mp4 > render.log 2>&1)
  python3 $B/audio.py $a
  echo "act $a done $(date +%T)"
done
