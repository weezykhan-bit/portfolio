#!/bin/bash
# Usage: ./mix.sh  (after build.py, the HyperFrames render to body.mp4, and mix.py)
#   pmlc-ig.mp4       FULL mix (voice + SFX + original code-made bed), no outro
#   pmlc-nomusic.mp4  voice + SFX only, no outro (for an in-app sound)
#   pmlc-yt.mp4       FULL mix + ../brand-kit/outro_s2.mp4
# Audio: about -14 LUFS integrated, true peak under -1 dBTP.
set -e; ID=pmlc; O=../brand-kit/outro_s2.mp4
AF="acompressor=threshold=-18dB:ratio=3:attack=5:release=120:makeup=1,loudnorm=I=-13.7:TP=-2:LRA=9,alimiter=limit=0.79:level=disabled"
for p in "mix ig" "nomusic nomusic"; do set -- $p
  ffmpeg -v error -y -i assets/audio/$1.wav -af "$AF" -ar 48000 assets/audio/final_$1.wav
  ffmpeg -v error -y -i body.mp4 -i assets/audio/final_$1.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart $ID-$2.mp4
done
ffmpeg -v error -y -i $ID-ig.mp4 -i $O -filter_complex "[0:v]fps=30,scale=1080:1920,setsar=1[v0];[1:v]fps=30,scale=1080:1920,setsar=1[v1];[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][ac];[ac]alimiter=limit=0.75:level=disabled[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart $ID-yt.mp4
ls -la $ID-ig.mp4 $ID-nomusic.mp4 $ID-yt.mp4
