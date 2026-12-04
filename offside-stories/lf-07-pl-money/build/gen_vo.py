"""Scratch VO (bm_george) per line -> vo/pNNN.wav, then vo/act{n}.json timings. Run from the work dir."""
import json, subprocess, os, sys, soundfile as sf
from concurrent.futures import ThreadPoolExecutor
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lines.py")).read())
only = set(int(x) for x in sys.argv[1:])
CLI = "/home/user/portfolio/.claude/skills/hyperframes/scripts/plugin-cli.mjs"
def tts(i):
    a, b, show, say, gap, vis = L[i]; show = show.replace("*", ""); raw = f"vo/r{i:03d}.wav"; out = f"vo/p{i:03d}.wav"
    if os.path.exists(out) and i not in only: return
    subprocess.run(["node", CLI, "tts", say or show, "-v", "bm_george", "-s", "1.0", "-o", raw], capture_output=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.04", "-ar", "24000", out])
    print(i, flush=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(tts, range(len(L))))
for act in (0, 1, 2, 3):
    S = []; t = 0.6
    for i, (a, b, show, say, gap, vis) in enumerate(L):
        if a != act: continue
        d = round(sf.info(f"vo/p{i:03d}.wav").duration, 3)
        S.append(dict(i=i, beat=b, show=show.replace("*", ""), hot=show, start=round(t, 3), dur=d, gap=gap)); t += d + gap
    json.dump(S, open(f"vo/act{act}.json", "w"), indent=1, ensure_ascii=False)
    print("ACT", act, round(t, 2))
