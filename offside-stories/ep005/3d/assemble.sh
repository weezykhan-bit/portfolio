#!/bin/bash
# Interleave Blender frames 1..56 (odd from chunk_a/b, even from chunk_d), slow so frame 43 (header) lands on the "Charisteas" VO, interpolate to 30 fps, upscale.
set -e; cd "$(dirname "$0")"; rm -rf fr && mkdir -p fr/a fr/b fr/d1 fr/d2
ffmpeg -v error -i chunk_a.mp4 fr/a/%03d.png; ffmpeg -v error -i chunk_b.mp4 fr/b/%03d.png; ffmpeg -v error -i chunk_d1.mp4 fr/d1/%03d.png; ffmpeg -v error -i chunk_d2.mp4 fr/d2/%03d.png
python3 - <<'PY'
import shutil,os
for i in range(1,19): shutil.copy(f'fr/a/{i:03d}.png', f'fr/{2*i-1:03d}.png')      # 1,3..35
for i in range(1,19): shutil.copy(f'fr/b/{i:03d}.png', f'fr/{2*i+35:03d}.png')     # 37..71
for i in range(1,15): shutil.copy(f'fr/d1/{i:03d}.png', f'fr/{2*i:03d}.png')       # 2..28
for i in range(1,15): shutil.copy(f'fr/d2/{i:03d}.png', f'fr/{2*i+28:03d}.png')    # 30..56
import glob
for f in glob.glob("fr/0[5-9][0-9].png"):
    if int(f[3:6])>56: os.remove(f)
print(len([f for f in os.listdir('fr') if f.endswith('.png')]))
PY
ffmpeg -v error -y -framerate 9.44 -start_number 1 -i fr/%03d.png -vf "minterpolate=fps=30:mi_mode=blend,scale=1080:1920:flags=lanczos,eq=saturation=1.1:contrast=1.05" -c:v libx264 -crf 18 -pix_fmt yuv420p -an ../assets/3d/header.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 ../assets/3d/header.mp4
