#!/bin/bash
# Usage: ./mix.sh  (after build.py, the HyperFrames render to body.mp4, and mix.py)
# body.mp4 (picture only) + assets/audio/mix.wav -> lf20.mp4 (FULL mix, h264 + aac, about -14 LUFS, true peak under -1 dBTP, under 95 MB)
set -e
ffmpeg -v error -y -i assets/audio/mix.wav -af "acompressor=threshold=-18dB:ratio=3:attack=5:release=120:makeup=1,loudnorm=I=-13.7:TP=-2:LRA=9,alimiter=limit=0.79:level=disabled" -ar 48000 assets/audio/final.wav
SZ=$(stat -c %s body.mp4)
if [ "$SZ" -lt 88000000 ]; then V="-c:v copy"; else V="-c:v libx264 -b:v 2700k -maxrate 3200k -bufsize 6400k -preset medium -pix_fmt yuv420p"; fi
ffmpeg -v error -y -i body.mp4 -i assets/audio/final.wav -map 0:v -map 1:a $V -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart lf20.mp4
ls -la lf20.mp4
