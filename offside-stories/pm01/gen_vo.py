# VO for PM-00 through the hyperframes tts command (Kokoro). Synthetic voice: say so in every caption/description.
import json, subprocess, os, soundfile as sf
VOICE = 'bm_george'   # the one place the voice is set
os.environ['HYPERFRAMES_PYTHON'] = '/home/user/offside-stories/.venv/bin/python'
exec(open('lines.py').read())
os.makedirs('vo', exist_ok=True)
S = []; t = 0.08
for i, (ch, show, say, gap) in enumerate(L):
    raw = f'vo/r{i:03d}.wav'; out = f'vo/p{i:03d}.wav'
    txt = say or show.replace('*', '')
    if not os.path.exists(out):
        subprocess.run(['node', '/home/user/portfolio/.claude/skills/hyperframes/scripts/plugin-cli.mjs', 'tts', txt, '-v', VOICE, '-s', '1.3' if i == 0 else '1.22', '-o', raw], capture_output=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.04', '-ar', '24000', out])
    d = round(sf.info(out).duration, 3)
    S.append(dict(ch=ch, show=show, start=round(t, 3), dur=d)); t += d + gap
json.dump(S, open('vo/script.json', 'w'), indent=1, ensure_ascii=False)
print('END', round(t, 2)); [print(x['ch'], x['start'], x['dur']) for x in S]
