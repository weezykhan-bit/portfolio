"""Concat cold open (+intro sting) + 3 acts + outro_long; loudnorm -14; SRT + chapters."""
import json, subprocess, re
CO = "/home/user/offside-stories/lf01bos/offside-stories-lf01-bosman-coldopen-sample.mp4"
OUT = "/home/user/offside-stories/brand-kit/out/outro_long.mp4"
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
segs = [CO] + [f"act{a}/act{a}.mp4" for a in (1,2,3)] + [OUT]
for a in (1,2,3):
    tot = json.load(open(f"act{a}/timing.json"))["total"]
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"act{a}/graphics.mp4","-i",f"act{a}/mix.wav","-map","0:v","-map","1:a","-t",str(tot),"-c:v","copy","-c:a","aac","-b:a","256k","-ar","48000",f"act{a}/act{a}.mp4"],check=True)
starts = []; t = 0
for s in segs: starts.append(t); t += dur(s)
inp = sum([["-i", s] for s in segs], [])
fc = "".join(f"[{k}:v]fps=30,scale=1920:1080,setsar=1,format=yuv420p[v{k}];[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo[a{k}];" for k in range(len(segs)))
fc += "".join(f"[v{k}][a{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[v][a0];[a0]loudnorm=I=-14:TP=-1.5:LRA=11[a]"
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-preset","medium","-crf","19","-c:a","aac","-b:a","256k","-movflags","+faststart","offside-stories-lf01-bosman-full.mp4"],check=True)
# SRT
def ts(x): h=int(x//3600); m=int(x%3600//60); s=x%60; return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s-int(s))*1000)):03d}"
cues = [(p["start"], p["dur"], p["show"]) for p in json.load(open("/home/user/offside-stories/lf01bos/vo/script.json"))]
for a in (1,2,3):
    cues += [(starts[a] + p["start"], p["dur"], p["show"]) for p in json.load(open(f"vo/act{a}.json"))]
def chunks(text, n=12):
    w = text.split(); return [" ".join(w[i:i+n]) for i in range(0, len(w), n)]
srt = []; k = 1
for st, d, text in cues:
    parts = chunks(text); tot = sum(len(p) for p in parts); t0 = st
    for p in parts:
        dd = d * len(p) / tot; srt.append(f"{k}\n{ts(t0)} --> {ts(t0+dd)}\n{p}\n"); k += 1; t0 += dd
open("offside-stories-lf01-bosman.srt","w").write("\n".join(srt))
B3 = json.load(open("act3/timing.json"))["B"]
ch = [(0,"Cold open: the free transfer"),(starts[1],"1 · The contract that wouldn't end"),(starts[2],"2 · 15 December 1995: the verdict"),(starts[2]+json.load(open("act2/timing.json"))["B"]["a2ajax"][0],"Ajax, Davids and the first Bosmans"),
      (starts[2]+json.load(open("act2/timing.json"))["B"]["a2agent"][0],"Why agents got powerful"),(starts[3],"3 · Who won, who lost"),(starts[3]+B3["a3last"][0],"What happened to Bosman"),(starts[3]+B3["o_nap"][0],"Next: Napoli")]
open("chapters.txt","w").write("\n".join(f"{int(t//60)}:{int(t%60):02d} {n}" for t,n in ch))
print(open("chapters.txt").read()); print("total", t)
