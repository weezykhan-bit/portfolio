#!/bin/bash
# Usage: ./mix.sh — from body.mp4 make h2h01-ig.mp4 (original underscore, ducked under VO) and h2h01-ig-nomusic.mp4, both ending on brand-kit/outro_s2.mp4, plus the cover still.
set -e; ID=h2h01; O=../brand-kit/outro_s2.mp4
ffmpeg -v error -y -i body.mp4 -i assets/audio/bed.wav -filter_complex "[0:a]aformat=channel_layouts=stereo,aresample=48000,asplit[v][sc];[1:a]volume=0.32[m0];[m0][sc]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[m];[v][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5,aresample=48000[a]" -map 0:v -map "[a]" -c:v copy -c:a pcm_s16le tmp_music.mkv
ffmpeg -v error -y -i body.mp4 -af "aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.5,aresample=48000" -map 0:v -map 0:a -c:v copy -c:a pcm_s16le tmp_nomusic.mkv
for v in music nomusic; do
  out=$ID-ig.mp4; [ $v = nomusic ] && out=$ID-ig-nomusic.mp4
  ffmpeg -v error -y -i tmp_$v.mkv -i $O -filter_complex "[0:v]fps=30,scale=1080:1920,setsar=1[v0];[1:v]fps=30,scale=1080:1920,setsar=1[v1];[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];[0:a]aformat=channel_layouts=stereo[a0];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart $out
done
rm -f tmp_music.mkv tmp_nomusic.mkv
