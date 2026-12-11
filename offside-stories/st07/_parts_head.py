"""Cartoon round 2 (35 s): Gorton, 1880. Draws every shot frame by frame (12 drawings a second, shown on twos at 24 fps)
with the jointed rigs in figures.py. Writes index.html, compositions/s01..s20.html, caps.html, paper.html, shots.json.
Facts: FACTS.md "Used". Times: vo/script.json (gen_vo.py)."""
import json, math
from figures import *

CAPY = '#F4C543'
S = json.load(open('vo/script.json'))
TOTAL = 35.0
FPS_D = 12

