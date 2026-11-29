exec(open("../md01/music.py").read().replace('exec(open("build.py").read().split("BASE =")[0])','exec(open("build.py").read().split("BASE =")[0])').split("BPM=100")[0])
BPM=104; beat=60/BPM; bar=4*beat
pads=np.zeros(N); drums=np.zeros(N); bs=np.zeros(N)
prog=["Em","C","G","D"]; end=TOTAL-0.3; k=0; t=0.0
while t<end:
    ch=prog[k%4]; add(pads,pad(ch,bar+0.15,1400 if t<B["final"][0] else 2600),t,0.5)
    for j in range(4):
        tb=t+j*beat
        if tb>=end: break
        lvl=0 if tb<B["odds"][0] else (1 if tb<B["final"][0] else 2)
        add(drums,kick(0.8),tb)
        if lvl>=1: add(drums,hat(),tb+beat/2)
        if lvl>=2 and j%2==0: add(drums,clap(),tb+beat)
        add(bs,bass(CH[ch][0],beat*0.9),tb,0.6 if lvl else 0.3)
    t+=bar; k+=1
q=B["payoff"][0]; z0=int((q-0.7)*SR); z1=int(q*SR)
for arr in (pads,drums,bs): arr[z0:z1]*=np.linspace(1,0,z1-z0)**2
add(pads,pad("Em",3.0,3200),q,0.9); add(drums,kick(1.2),q)
mus=pads/np.abs(pads).max()*0.55+drums/np.abs(drums).max()*0.5+bs/np.abs(bs).max()*0.35
a=int(1.0*SR); mus[-a:]*=np.linspace(1,0,a)
st=np.stack([mus,mus],1); st/=np.abs(st).max()/0.9
sf.write("assets/audio/music.wav",st[:int(TOTAL*SR)],SR); print("music",TOTAL)
