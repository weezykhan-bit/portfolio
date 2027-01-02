#!/bin/bash
# One command: ./build.sh   (CPU only; about 40 min on 4 idle cores). Builds ROUND 3: cartoon-test-4-v3.mp4 and the v3 sheets.
# Round 1's scripts are kept in round1/, round 2's in round2/ (copy them back over the root scripts to rebuild that round);
# their outputs (cartoon-test-4.mp4, cartoon-test-4-v2.mp4, contact-sheet*.png, ...) are not touched.
# Steps: venv -> CC0 assets -> voice (Kokoro) -> 3D render on twos (two processes) -> sound -> composite -> sheets
set -e
cd "$(dirname "$0")"
[ -d .venv ] || { python3 -m venv .venv; .venv/bin/pip install -q bpy numpy pillow soundfile scipy; }
./fetch_assets.sh
mkdir -p vo work
if [ ! -f vo/l3.wav ]; then
  export HYPERFRAMES_PYTHON=../.venv/bin/python
  CLI=../../.claude/skills/hyperframes/scripts/plugin-cli.mjs
  node $CLI tts "So, Roy Keane gets fined five grand for a tackle on Erling Haaland's dad." -v am_michael -s 1.06 -o vo/l1.wav
  node $CLI tts "Then he goes and writes about it in his book. That cost him a hundred and fifty thousand." -v am_michael -s 1.06 -o vo/l2.wav
  node $CLI tts "Two thousand and one, Manchester derby. Keane goes in on Haaland's right knee. Straight red." -v am_michael -s 1.06 -o vo/l3.wav
fi
# vo/times.json (shot cuts timed to the voice) is kept in the repo; edit it if the voice lines change.
.venv/bin/python shots.py --bake-crowd | tail -1     # instanced crowd -> one tile per tier (see NOTES.md, round 3)
.venv/bin/python shots.py --check | tail -8
.venv/bin/python shots.py --part 0/2 --threads 2 > work/render3_0.log 2>&1 &
.venv/bin/python shots.py --part 1/2 --threads 2 > work/render3_1.log 2>&1 &
wait
.venv/bin/python turnaround.py
.venv/bin/python build_audio.py
.venv/bin/python compose.py
.venv/bin/python sheets.py
