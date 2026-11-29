"""Original procedural derby bed for MD01 (no samples, no licensing)."""
import json, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
exec(open("build.py").read().split("BASE =")[0])
SR=48000; N=int((TOTAL+1)*SR); rng=np.random.default_rng(29)
def lp(x,f,o=4): return sosfilt(butter(o,f,"low",fs=SR,output="sos"),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,"high",fs=SR,output="sos"),x)
def t_(d): return np.arange(int(d*SR))/SR
def add(b,x,t,g=1.0):
    s=int(t*SR); e=min(len(b),s+len(x));
    if s<len(b): b[s:e]+=g*x[:e-s]
NOTE={n:440*2**((i-9)/12) for i,n in enumerate(["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"])}
def hz(n): m=re.match(r"([A-G]#?)(\d)",n); return NOTE[m.group(1)]*2**(int(m.group(2))-4)
CH={"Em":["E2","B2","E3","G3","B3"],"C":["C3","G3","C4","E4"],"G":["G2","D3","G3","B3"],"D":["D3","A3","D4","F#4"],"B":["B2","F#3","B3","D#4"]}
def pad(ch,d,br=1600):
    tt=t_(d); o=np.zeros(len(tt))
    for n in CH[ch]:
        for det in (-.004,0,.004):
            f=hz(n)*(1+det); ph=rng.uniform(0,6.28)
            for h in range(1,9): o+=np.sin(2*np.pi*f*h*tt+ph*h)/h**1.7
    o=lp(o,br); a=int(.15*SR); o[:a]*=np.linspace(0,1,a); o[-a:]*=np.linspace(1,0,a); return o
def kick(g=1): tt=t_(.4); f=42+60*np.exp(-tt*30); return g*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*8)
def hat(g=.2): return g*hp(rng.normal(0,1,int(.05*SR)),7000)*np.exp(-t_(.05)*80)
def clap(g=.4): x=hp(rng.normal(0,1,int(.18*SR)),1200)*np.exp(-t_(.18)*25); return g*x
def bass(n,d): tt=t_(d); f=hz(n)/2; x=np.tanh(2*np.sin(2*np.pi*f*tt))*np.exp(-tt*2.5); return lp(x,400)
BPM=100; beat=60/BPM; bar=4*beat
pads=np.zeros(N); drums=np.zeros(N); bs=np.zeros(N)
prog=["Em","C","G","D"]; start=0.0; end=B["brand"][0]
k=0; t=0.0
while t<end:
    ch=prog[k%4]; add(pads,pad(ch,bar+0.15,1300 if t<B["today"][0] else 2200),t,0.5)
    for j in range(4):
        tb=t+j*beat
        if tb>=end: break
        intensity = 0 if tb<B["origin"][0] else (1 if tb<B["h2h"][0] else 2)
        add(drums,kick(0.8),tb)
        if intensity>=1: add(drums,hat(),tb+beat/2)
        if intensity>=2: add(drums,clap(),tb+beat) if j%2==0 else None; add(drums,hat(.12),tb+beat*0.75)
        add(bs,bass(CH[ch][0],beat*0.9),tb,0.6 if intensity else 0.3)
    t+=bar; k+=1
# drop out just before "Blue or red?", then hit
q=P(12)-0.1; z0=int((q-0.9)*SR); z1=int(q*SR)
for arr in (pads,drums,bs): arr[z0:z1]*=np.linspace(1,0,z1-z0)**2
# brand sting: big chord
add(pads,pad("Em",4.0,3000),B["brand"][0],0.9); add(drums,kick(1.2),B["brand"][0]+0.6)
mus=pads/np.abs(pads).max()*0.55+drums/np.abs(drums).max()*0.5+bs/np.abs(bs).max()*0.35
a=int(1.0*SR); mus[-a:]*=np.linspace(1,0,a)
st=np.stack([mus+0.02*np.roll(pads,200),mus+0.02*np.roll(pads,-200)],1)
st/=np.abs(st).max()/0.9
sf.write("assets/audio/music.wav",st[:int(TOTAL*SR)],SR); print("music",TOTAL)
