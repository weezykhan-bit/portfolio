#!/bin/bash
# Usage: ./mix.sh — from body.mp4 (VO + synthesized SFX, rendered by HyperFrames at 24 fps) make:
#   cartoon2-ig.mp4          own underscore (assets/audio/bed.wav, from make_bed.py) ducked under the VO
#   cartoon2-ig-nomusic.mp4  VO + drums only
# Same filter chain as o04/mix.sh (no outro: this is a test scene).
set -e; ID=cartoon2-ig
ffmpeg -v error -y -i body.mp4 -i assets/audio/bed.wav -filter_complex "[0:a]aformat=channel_layouts=stereo,aresample=48000,asplit[v][sc];[1:a]volume=0.32[m0];[m0][sc]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[m];[v][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5,aresample=48000[a]" -map 0:v -map "[a]" -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart $ID.mp4
ffmpeg -v error -y -i body.mp4 -af "aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.5,aresample=48000" -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart $ID-nomusic.mp4
