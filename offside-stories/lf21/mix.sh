#!/bin/bash
# Usage: ./mix.sh  (after build.py, the HyperFrames render to body.mp4, and mix.py)
# body.mp4 (picture only) + assets/audio/mix.wav -> lf21.mp4 (FULL mix, h264 + aac, about -14 LUFS, true peak under -1 dBTP, under 95 MB)
set -e
ffmpeg -v error -y -i assets/audio/mix.wav -af "acompressor=threshold=-18dB:ratio=3:attack=5:release=120:makeup=1,loudnorm=I=-13.7:TP=-2:LRA=9,alimiter=limit=0.79:level=disabled" -ar 48000 assets/audio/final.wav
SZ=$(stat -c %s body.mp4)
# 358 s must stay under 95 MB: above 88 MB the picture is re-encoded in two passes at 1800 kb/s (about 86 MB with the sound)
if [ "$SZ" -lt 88000000 ]; then V="-c:v copy"; else
  ffmpeg -v error -y -i body.mp4 -an -c:v libx264 -b:v 1800k -preset slow -pix_fmt yuv420p -pass 1 -passlogfile vo/x264pass -f null /dev/null
  V="-c:v libx264 -b:v 1800k -maxrate 3000k -bufsize 6000k -preset slow -pix_fmt yuv420p -pass 2 -passlogfile vo/x264pass"; fi
ffmpeg -v error -y -i body.mp4 -i assets/audio/final.wav -map 0:v -map 1:a $V -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart lf21.mp4
ls -la lf21.mp4
