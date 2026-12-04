# Instagram/Facebook part cuts of LF-07 (9:16). Run from /home/user/offside-stories/lf07
set -e
CLI=/home/user/portfolio/.claude/skills/hyperframes/scripts/plugin-cli.mjs
B=/home/user/portfolio/offside-stories/lf-07-pl-money/build
mkdir -p parts
for a in 0 1 2 3; do
  VERT=1 python3 $B/scenes2.py $a
  (cd act${a}v && node $CLI render -o graphics.mp4 > render.log 2>&1)
  VERT=1 python3 $B/audio2.py $a
  T=$(python3 -c "import json;print(json.load(open('act${a}v/timing.json'))['total'])")
  ffmpeg -v error -y -i act${a}v/graphics.mp4 -i act${a}v/mix.wav -map 0:v -map 1:a -t $T -vf "fps=30,scale=1080:1920,format=yuv420p" -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 256k -ar 48000 -movflags +faststart parts/lf07-part$((a+1)).mp4
  echo "part $((a+1)) done $(date +%T)"
done
