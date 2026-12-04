"""Instagram part cuts: vov/act{n}.json = vo/act{n}.json with the chapter-card line replaced by a spoken triple-hook line (parts 2-4)."""
import json, os, subprocess, soundfile as sf
CLI = "/home/user/portfolio/.claude/skills/hyperframes/scripts/plugin-cli.mjs"
SAY = {1: "In nineteen ninety-two, five clubs split English football in two. Today, that split is worth billions.",
       2: "The Championship earns a seventh of the Premier League's money. Its clubs still lost three hundred and fifty-five million pounds chasing it.",
       3: "The Premier League took twelve points off two clubs in one season. Then the government stepped in anyway."}
SHOW = {1: "In 1992, five clubs split English football in two. Today that split is worth billions.",
        2: "The Championship earns a seventh of the Premier League's money. Its clubs still lost £355 million chasing it.",
        3: "The Premier League took 12 points off two clubs in one season. Then the government stepped in anyway."}
os.makedirs("vov", exist_ok=True)
for f in os.listdir("vo"):
    if f.startswith("p") and not os.path.exists(f"vov/{f}"): os.symlink(os.path.abspath(f"vo/{f}"), f"vov/{f}")
for act in (0, 1, 2, 3):
    S = json.load(open(f"vo/act{act}.json"))
    if act in SAY:
        i = 900 + act; raw = f"vov/r{i}.wav"; out = f"vov/p{i}.wav"
        subprocess.run(["node", CLI, "tts", SAY[act], "-v", "bm_george", "-s", "1.0", "-o", raw], capture_output=True, check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.04", "-ar", "24000", out], check=True)
        d = round(sf.info(out).duration, 3); delta = d - S[0]["dur"]
        S[0].update(i=i, show=SHOW[act], hot=SHOW[act], dur=d)
        for p in S[1:]: p["start"] = round(p["start"] + delta, 3)
        print(act, "hook", d, "shift", round(delta, 2))
    json.dump(S, open(f"vov/act{act}.json", "w"), indent=1, ensure_ascii=False)
