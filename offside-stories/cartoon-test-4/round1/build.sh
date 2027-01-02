#!/bin/bash
# One command: ./build.sh   (CPU only; about 25 min on 4 cores)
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
.venv/bin/python shots.py --check | tail -2
.venv/bin/python shots.py --part 0/2 --threads 2 > work/render0.log 2>&1 &
.venv/bin/python shots.py --part 1/2 --threads 2 > work/render1.log 2>&1 &
wait
.venv/bin/python turnaround.py
.venv/bin/python build_audio.py
.venv/bin/python compose.py
.venv/bin/python sheets.py
