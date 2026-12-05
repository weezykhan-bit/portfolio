"""LF-15 vertical part cuts: vov/act{n}.json = vo/act{n}.json with
 - parts 2-4: the chapter-card line swapped for a spoken triple-hook line (i = 900+act, crests on frame 0)
 - part 4: the Bosman 'watch next' line dropped (long-form only)
 - every part: a tail line (i = 950+act) = one-word question + "Send this to a Spurs/Arsenal fan".
Uses the same VOICE/SPEED as gen_vo.py (env LF15_VOICE / LF15_SPEED). Run from the work dir after gen_vo.py."""
import json, os, subprocess, soundfile as sf
VOICE = os.environ.get("LF15_VOICE", "bm_george"); SPEED = os.environ.get("LF15_SPEED", "1.0")
os.environ["HYPERFRAMES_PYTHON"] = "/home/user/offside-stories/.venv/bin/python"
CLI = "/home/user/portfolio/.claude/skills/hyperframes/scripts/plugin-cli.mjs"
HOOK = {1: ("Arsenal moved *four miles* from Spurs. And Tottenham tried to *stop* it.", None),
        2: ("In *1919*, Arsenal were voted up and Spurs were voted down. *18* votes to *8*.",
            "In nineteen nineteen, Arsenal were voted up and Spurs were voted down. Eighteen votes to eight."),
        3: ("Arsenal won the league at Spurs' ground. *Twice*.", None)}
TAIL = {0: ("Was it *fixed*? Send this to a Spurs fan.", ("stamp", "FIXED?", "#F2C200", None)),
        1: ("Was it *fair*? Send this to an Arsenal fan.", ("stamp", "FAIR?", "#F2C200", None)),
        2: ("*Deserved*? Send this to a Spurs fan.", ("stamp", "DESERVED?", "#F2C200", None)),
        3: ("Who started it? Send this to an Arsenal fan.", ("stamp", "SPURS or ARSENAL?", "#F2C200", None))}
os.makedirs("vov", exist_ok=True)
for f in os.listdir("vo"):
    if f.startswith("p") and f.endswith(".wav") and not os.path.exists(f"vov/{f}"): os.symlink(os.path.abspath(f"vo/{f}"), f"vov/{f}")
def tts(i, text):
    raw, out = f"vov/r{i}.wav", f"vov/p{i}.wav"
    subprocess.run(["node", CLI, "tts", text, "-v", VOICE, "-s", SPEED, "-o", raw], capture_output=True, check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.04", "-ar", "24000", out], check=True)
    return round(sf.info(out).duration, 3)
for act in (0, 1, 2, 3):
    S = json.load(open(f"vo/act{act}.json"))
    if act == 3 and S[-1]["beat"] == "a3cta" and "Bosman" in S[-1]["show"]: S = S[:-1]
    if act in HOOK:
        show, say = HOOK[act]; i = 900 + act; d = tts(i, say or show.replace("*", ""))
        delta = d - S[0]["dur"] + (0.3 - S[0]["start"])   # hook spoken from 0.3 s
        S[0].update(i=i, show=show.replace("*", ""), hot=show, dur=d, start=0.3, gap=0.3)
        for p in S[1:]: p["start"] = round(p["start"] + delta, 3)
        print(act, "hook", d, "shift", round(delta, 2))
    show, vis = TAIL[act]; i = 950 + act; d = tts(i, show.replace("*", ""))
    last = S[-1]; st = round(last["start"] + last["dur"] + max(0.4, last["gap"] if last["gap"] < 0.6 else 0.4), 3)
    last["gap"] = round(st - last["start"] - last["dur"], 3)
    S.append(dict(i=i, beat="p_tail", show=show.replace("*", ""), hot=show, start=st, dur=d, gap=1.6, vis=list(vis)))
    print(act, "tail", d, "end", round(st + d + 1.6, 2))
    json.dump(S, open(f"vov/act{act}.json", "w"), indent=1, ensure_ascii=False)
