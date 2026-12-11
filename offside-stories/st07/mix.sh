#!/bin/bash
# Usage: ./mix.sh — from body.mp4 (VO + SFX) make (runbook §3j/§3l; §0: limited at -2 dBTP):
#   st07-ig.mp4          original underscore (assets/audio/bed.wav, from make_bed.py) ducked under the VO, no outro (loops)
#   st07-ig-nomusic.mp4  VO + SFX only, no outro (owner adds a trending sound in-app)
#   st07-yt.mp4          underscore + brand-kit/outro_s2.mp4
#   st07-yt-nomusic.mp4  VO + SFX + outro
set -e; ID=st07; O=../brand-kit/outro_s2.mp4
ffmpeg -v error -y -i body.mp4 -i assets/audio/bed.wav -filter_complex "[0:a]aformat=channel_layouts=stereo,aresample=48000,asplit[v][sc];[1:a]volume=0.32[m0];[m0][sc]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[m];[v][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-2,aresample=192000,alimiter=limit=0.69:attack=1:release=60:level=false,aresample=48000[a]" -map 0:v -map "[a]" -c:v libx264 -crf 22 -maxrate 6500k -bufsize 13000k -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart $ID-ig.mp4
ffmpeg -v error -y -i body.mp4 -af "aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-2,aresample=192000,alimiter=limit=0.69:attack=1:release=60:level=false,aresample=48000" -c:v libx264 -crf 22 -maxrate 6500k -bufsize 13000k -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart $ID-ig-nomusic.mp4
for v in "" "-nomusic"; do
  ffmpeg -v error -y -i $ID-ig$v.mp4 -i $O -filter_complex "[0:v]fps=30,scale=1080:1920,setsar=1[v0];[1:v]fps=30,scale=1080:1920,setsar=1[v1];[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][ac];[ac]aresample=192000,alimiter=limit=0.69:attack=1:release=60:level=false,aresample=48000[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 22 -maxrate 6500k -bufsize 13000k -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart $ID-yt$v.mp4
done
