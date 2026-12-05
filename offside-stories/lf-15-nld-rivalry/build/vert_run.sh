# 9:16 part cuts of LF-15 (VERT=1). Run from /home/user/offside-stories/lf15 after gen_vo.py + vert_vo.py.
set -e
CLI=/home/user/portfolio/.claude/skills/hyperframes/scripts/plugin-cli.mjs
B=/home/user/portfolio/offside-stories/lf-15-nld-rivalry/build
OUT=/home/user/portfolio/offside-stories/lf-15-nld-rivalry/parts
cd /home/user/offside-stories/lf15; mkdir -p $OUT
ACTS="${@:-0 1 2 3}"
for a in $ACTS; do
  VERT=1 python3 $B/scenes.py $a
  (cd act${a}v && node $CLI render -o graphics.mp4 > render.log 2>&1)
  VERT=1 python3 $B/audio.py $a
  T=$(python3 -c "import json;print(json.load(open('act${a}v/timing.json'))['total'])")
  ffmpeg -v error -y -i act${a}v/graphics.mp4 -i act${a}v/mix.wav -map 0:v -map 1:a -t $T -vf "fps=30,scale=1080:1920,format=yuv420p" -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 256k -ar 48000 -movflags +faststart $OUT/lf15-p$((a+1)).mp4
  echo "part $((a+1)) done $(date +%T)"
done
