"""LF-07: cold open + 3 acts (no logo sting before 1:00, per the 2 Dec audit) + outro_long; loudnorm -14; SRT + chapters. Run from the work dir."""
import json, subprocess
INTRO = "/home/user/offside-stories/brand-kit/out/intro_long.mp4"
OUTRO = "/home/user/offside-stories/brand-kit/out/outro_long.mp4"
NAME = "offside-stories-lf07-premier-league-money"
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
for a in (0,1,2,3):
    tot = json.load(open(f"act{a}/timing.json"))["total"]
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"act{a}/graphics.mp4","-i",f"act{a}/mix.wav","-map","0:v","-map","1:a","-t",str(tot),"-c:v","copy","-c:a","aac","-b:a","256k","-ar","48000",f"act{a}/act{a}.mp4"],check=True)
segs = ["act0/act0.mp4"] + [f"act{a}/act{a}.mp4" for a in (1,2,3)] + [OUTRO]
starts = []; t = 0
for s in segs: starts.append(t); t += dur(s)
inp = sum([["-i", s] for s in segs], [])
fc = "".join(f"[{k}:v]fps=30,scale=1920:1080,setsar=1,format=yuv420p[v{k}];[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo[a{k}];" for k in range(len(segs)))
fc += "".join(f"[v{k}][a{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[v][a0];[a0]loudnorm=I=-14:TP=-1.5:LRA=11[a]"
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-preset","medium","-crf","19","-c:a","aac","-b:a","256k","-movflags","+faststart",f"{NAME}.mp4"],check=True)
def ts(x): h=int(x//3600); m=int(x%3600//60); s=x%60; ms=int(round((s-int(s))*1000)); return f"{h:02d}:{m:02d}:{int(s):02d},{min(ms,999):03d}"
off = {0: starts[0], 1: starts[1], 2: starts[2], 3: starts[3]}
cues = []
for a in (0,1,2,3): cues += [(off[a] + p["start"], p["dur"], p["show"]) for p in json.load(open(f"vo/act{a}.json"))]
def chunks(text, n=12): w = text.split(); return [" ".join(w[i:i+n]) for i in range(0, len(w), n)]
srt = []; k = 1
for st, d, text in cues:
    parts = chunks(text); tot = sum(len(p) for p in parts); t0 = st
    for p in parts:
        dd = d * len(p) / tot; srt.append(f"{k}\n{ts(t0)} --> {ts(t0+dd)}\n{p}\n"); k += 1; t0 += dd
open(f"{NAME}.srt","w").write("\n".join(srt))
B = {a: json.load(open(f"act{a}/timing.json"))["B"] for a in (1,2,3)}
ch = [(0,"Cold open: £304m to £6.7bn"),(off[1],"1 · The breakaway (1992)"),(off[1]+B[1]["a1world"][0],"Overseas rights overtake the UK"),(off[1]+B[1]["a1spend"][0],"£6.8bn in, £948m lost"),
      (off[2],"2 · The cliff: the Championship"),(off[2]+B[2]["a2para"][0],"Parachute payments"),(off[2]+B[2]["a2bury"][0],"Bury, 2019"),
      (off[3],"3 · Rules and the regulator"),(off[3]+B[3]["a3verdict"][0],"Our verdict")]
open("chapters.txt","w").write("\n".join(f"{int(t//60)}:{int(t%60):02d} {n}" for t,n in ch))
print(open("chapters.txt").read()); print("total", round(t,1))
