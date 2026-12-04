#!/bin/bash
# Usage: ./mix.sh <id>  — from a rendered body.mp4 make <id>-ig, -ig-nomusic, -yt, -yt-nomusic and cover (runbook §3l)
set -e; ID=$1; O=../brand-kit/out/outro_s2.mp4
ffmpeg -v error -y -i body.mp4 -stream_loop -1 -i ../m01/loop.wav -filter_complex "[0:a]asplit[v][sc];[1:a]volume=0.30[m0];[m0][sc]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[m];[v][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5[a]" -map 0:v -map "[a]" -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart $ID-ig.mp4
ffmpeg -v error -y -i body.mp4 -af loudnorm=I=-14:TP=-1.5 -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart $ID-ig-nomusic.mp4
for v in "" "-nomusic"; do ffmpeg -v error -y -i $ID-ig$v.mp4 -i $O -filter_complex "[0:v]fps=30,scale=1080:1920,setsar=1[v0];[1:v]fps=30,scale=1080:1920,setsar=1[v1];[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];[0:a]aformat=channel_layouts=stereo[a0];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $ID-yt$v.mp4; done
ffmpeg -v error -y -ss 1.0 -i body.mp4 -frames:v 1 -q:v 2 $ID-cover.jpg
