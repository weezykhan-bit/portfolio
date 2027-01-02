#!/bin/bash
# Usage: ./contact.sh [video]   -> lf21-contact-sheet.png: 20 frames across the video (5 x 4), each 640x360, time burned in
V=${1:-lf21.mp4}; T=(3 12.6 23.5 37 52 76.5 94 121 144 156 170 176.5 206 223 250 275 292.3 309 325 355)
D=$(mktemp -d); n=0
for t in "${T[@]}"; do
  ffmpeg -v error -y -ss $t -i "$V" -frames:v 1 -vf "scale=640:360,drawtext=fontfile=assets/fonts/courier-700-normal.ttf:text='$(printf '%d\\:%02d' $((${t%.*}/60)) $((${t%.*}%60)))':x=10:y=10:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.7:boxborderw=6" $D/$(printf %02d $n).png; n=$((n+1))
done
ffmpeg -v error -y -framerate 1 -i $D/%02d.png -vf "tile=5x4:padding=6:margin=6:color=0x101218" -frames:v 1 lf21-contact-sheet.png
rm -r $D; ls -la lf21-contact-sheet.png
