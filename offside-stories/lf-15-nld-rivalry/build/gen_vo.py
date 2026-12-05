"""LF-15 VO per line -> vo/pNNN.wav, then vo/act{n}.json timings (every scene cut, caption and mouth flap reads these).
Run from the work dir (/home/user/offside-stories/lf15).
VOICE SWAP: change VOICE below (or set env LF15_VOICE), then: rm -rf vo vov; python3 gen_vo.py; python3 vert_vo.py; bash run.sh
Usage: gen_vo.py [line indices to force-regenerate]"""
import json, subprocess, os, sys, soundfile as sf
from concurrent.futures import ThreadPoolExecutor
VOICE = os.environ.get("LF15_VOICE", "bm_george")   # Kokoro voice id (placeholder until the owner picks one)
SPEED = float(os.environ.get("LF15_SPEED", "1.0"))
os.environ["HYPERFRAMES_PYTHON"] = "/home/user/offside-stories/.venv/bin/python"   # Kokoro lives in this venv
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lines.py")).read())
only = set(int(x) for x in sys.argv[1:])
CLI = "/home/user/portfolio/.claude/skills/hyperframes/scripts/plugin-cli.mjs"
os.makedirs("vo", exist_ok=True)
stamp = f"{VOICE}@{SPEED}"
if os.path.exists("vo/voice.txt") and open("vo/voice.txt").read().strip() != stamp:
    raise SystemExit(f"vo/ was made with {open('vo/voice.txt').read().strip()}, not {stamp}: rm -rf vo vov first")
open("vo/voice.txt", "w").write(stamp)
def tts(i):
    a, b, show, say, gap, vis = L[i]; show = show.replace("*", ""); raw = f"vo/r{i:03d}.wav"; out = f"vo/p{i:03d}.wav"
    if os.path.exists(out) and i not in only: return
    r = subprocess.run(["node", CLI, "tts", say or show, "-v", VOICE, "-s", str(SPEED), "-o", raw], capture_output=True, text=True)
    if not os.path.exists(raw): print("TTS FAIL", i, r.stdout[-400:], r.stderr[-400:], flush=True); return
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.04", "-ar", "24000", out])
    print(i, flush=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(tts, range(len(L))))
for act in sorted({r[0] for r in L}):
    S = []; t = 0.3 if act == 0 else 0.6   # act 0: first word by ~0.3 s (claim spoken by 0.5 s)
    for i, (a, b, show, say, gap, vis) in enumerate(L):
        if a != act: continue
        d = round(sf.info(f"vo/p{i:03d}.wav").duration, 3)
        S.append(dict(i=i, beat=b, show=show.replace("*", ""), hot=show, start=round(t, 3), dur=d, gap=gap)); t += d + gap
    json.dump(S, open(f"vo/act{act}.json", "w"), indent=1, ensure_ascii=False)
    print("ACT", act, round(t, 2))
