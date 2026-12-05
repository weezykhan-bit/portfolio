import json,subprocess,os,soundfile as sf
os.environ['HYPERFRAMES_PYTHON']='/home/user/offside-stories/.venv/bin/python'
exec(open('lines.py').read())
S=[];t=0.25
for i,(ch,show,say,gap) in enumerate(L):
    raw=f'vo/r{i:03d}.wav'; out=f'vo/p{i:03d}.wav'
    txt=say or show.replace('*','')
    if not os.path.exists(out):
        subprocess.run(['node','/home/user/portfolio/.claude/skills/hyperframes/scripts/plugin-cli.mjs','tts',txt,'-v','bm_george','-s','1.26' if i==0 else '1.14','-o',raw],capture_output=True)
        subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.04','-ar','24000',out])
    d=round(sf.info(out).duration,3)
    S.append(dict(ch=ch,show=show,start=round(t,3),dur=d)); t+=d+gap
json.dump(S,open('vo/script.json','w'),indent=1,ensure_ascii=False)
print('END',round(t,2))
