"""Original procedural score for LF-01 cold open: tense pulse -> lift on the verdict -> silence on 'nothing' -> title swell."""
exec(open("../md01/music.py").read().split("BPM=100")[0])
CH.update({"Dm":["D2","A2","D3","F3","A3"],"Bb":["A#1","F2","A#2","D3","F3"],"F":["F2","C3","F3","A3"],"Am":["A1","E2","A2","C3","E3"]})
BPM=86; beat=60/BPM; bar=4*beat
pads=np.zeros(N); drums=np.zeros(N); bs=np.zeros(N)
prog=["Dm","Bb","F","Am"]; k=0; t=0.0; end=B["nothing"][0]
while t<end:
    ch=prog[k%4]; lift=t>=B["broke"][0]
    add(pads,pad(ch,bar+0.2,1100 if not lift else 2400),t,0.5)
    for j in range(4):
        tb=t+j*beat
        if tb>=end: break
        add(drums,kick(0.6 if not lift else 0.9),tb)
        if tb>=B["lock"][0]: add(drums,hat(.12),tb+beat/2)
        if lift and j%2==1: add(drums,clap(.3),tb)
        add(bs,bass(CH[ch][0],beat*0.9),tb,0.45)
    t+=bar; k+=1
q=B["nothing"][0]; z0=int((q-0.6)*SR); z1=int(q*SR)
for arr in (pads,drums,bs): arr[z0:z1]*=np.linspace(1,0,z1-z0)**2; arr[z1:]=0
add(pads,pad("Dm",B["title"][0]-q+0.5,600),q,0.25)            # low drone under 'nothing'
tt=B["title"][0]; k=0; t=tt
while t<TOTAL-1.5:
    add(pads,pad(["Bb","F","Dm","Am"][k%4],bar+0.2,1800),t,0.55); add(bs,bass(CH[["Bb","F","Dm","Am"][k%4]][0],bar*0.9),t,0.4); t+=bar; k+=1
add(pads,pad("Dm",4.0,3200),WD(14,"broke"),0.9); add(drums,kick(1.3),WD(14,"broke"))
mus=pads/np.abs(pads).max()*0.6+drums/max(1e-9,np.abs(drums).max())*0.45+bs/np.abs(bs).max()*0.35
a=int(1.5*SR); mus[-a:]*=np.linspace(1,0,a)
st=np.stack([mus+0.02*np.roll(pads,200),mus+0.02*np.roll(pads,-200)],1); st/=np.abs(st).max()/0.9
sf.write("assets/audio/music.wav",st[:int(TOTAL*SR)],SR); print("music",TOTAL)
