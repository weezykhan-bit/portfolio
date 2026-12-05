"""LF-15: cold open + 3 chapters (no logo sting before 1:00) + brand outro_long; loudnorm -14 LUFS; SRT + chapters.txt.
Run from the work dir (/home/user/offside-stories/lf15). Every time here comes from vo/act{n}.json + act{n}/timing.json."""
import json, subprocess, shutil
OUTRO = "/home/user/offside-stories/brand-kit/out/outro_long.mp4"
NAME = "lf15-yt"; REPO = "/home/user/portfolio/offside-stories/lf-15-nld-rivalry"
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
for a in (0,1,2,3):
    tot = json.load(open(f"act{a}/timing.json"))["total"]
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"act{a}/graphics.mp4","-i",f"act{a}/mix.wav","-map","0:v","-map","1:a","-t",str(tot),"-c:v","copy","-c:a","aac","-b:a","256k","-ar","48000",f"act{a}/act{a}.mp4"],check=True)
segs = [f"act{a}/act{a}.mp4" for a in (0,1,2,3)] + [OUTRO]
starts = []; t = 0
for s in segs: starts.append(t); t += dur(s)
inp = sum([["-i", s] for s in segs], [])
fc = "".join(f"[{k}:v]fps=30,scale=1920:1080,setsar=1,format=yuv420p[v{k}];[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo[a{k}];" for k in range(len(segs)))
fc += "".join(f"[v{k}][a{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[v][a0];[a0]loudnorm=I=-14:TP=-1.5:LRA=11[a]"
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-preset","medium","-crf","19","-c:a","aac","-b:a","256k","-movflags","+faststart",f"{NAME}.mp4"],check=True)
def ts(x): h=int(x//3600); m=int(x%3600//60); s=x%60; ms=int(round((s-int(s))*1000)); return f"{h:02d}:{m:02d}:{int(s):02d},{min(ms,999):03d}"
cues = []
for a in (0,1,2,3): cues += [(starts[a] + p["start"], p["dur"], p["show"]) for p in json.load(open(f"vo/act{a}.json"))]
def chunks(text, n=12): w = text.split(); return [" ".join(w[i:i+n]) for i in range(0, len(w), n)]
srt = []; k = 1
for st, d, text in cues:
    parts = chunks(text); tot = sum(len(p) for p in parts); t0 = st
    for p in parts:
        dd = d * len(p) / tot; srt.append(f"{k}\n{ts(t0)} --> {ts(t0+dd)}\n{p}\n"); k += 1; t0 += dd
open(f"{NAME}.srt","w").write("\n".join(srt))
B = {a: json.load(open(f"act{a}/timing.json"))["B"] for a in (1,2,3)}
ch = [(0,"Arsenal vs Tottenham: why they hate each other"),
      (starts[1],"1 · The move to Highbury (1913)"),(starts[1]+B[1]["a1obj"][0],"Tottenham object"),
      (starts[2],"2 · The 1919 vote"),(starts[2]+B[2]["a2vote"][0],"18 votes to 8"),(starts[2]+B[2]["a2why"][0],"Was it fixed? The allegations"),
      (starts[3],"3 · North London derby flashpoints"),(starts[3]+B[3]["a3_17"][0],"2017: the last derby at White Hart Lane"),
      (starts[3]+B[3]["a3num"][0],"The numbers: 199 meetings"),(starts[3]+B[3]["a3verdict"][0],"Verdict: rivalry history")]
open("chapters.txt","w").write("\n".join(f"{int(t//60)}:{int(t%60):02d} {n}" for t,n in ch) + "\n")
for f in (f"{NAME}.mp4", f"{NAME}.srt", "chapters.txt"): shutil.copy(f, REPO)
print(open("chapters.txt").read()); print("total", round(t,1), "starts", [round(x,2) for x in starts])
