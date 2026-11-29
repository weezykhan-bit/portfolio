"""Offside Stories sonic logo: riser -> impact + low boom + bright major chord (original, procedural)."""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR=48000; rng=np.random.default_rng(90)
def t_(d): return np.arange(int(d*SR))/SR
def lp(x,f): return sosfilt(butter(4,f,"low",fs=SR,output="sos"),x)
def hp(x,f): return sosfilt(butter(2,f,"high",fs=SR,output="sos"),x)
def chord(freqs,d,br):
    tt=t_(d); o=np.zeros(len(tt))
    for f0 in freqs:
        for det in (-.003,0,.003):
            f=f0*(1+det)
            for h in range(1,9): o+=np.sin(2*np.pi*f*h*tt+h)/h**1.6
    return lp(o,br)*np.exp(-tt*0.9)
def make(total, hit):
    out=np.zeros(int(total*SR))
    # riser into the hit
    r=t_(hit); noise=hp(rng.normal(0,1,len(r)),800)*(r/hit)**2*0.5
    sweep=np.sin(2*np.pi*np.cumsum(200+1800*(r/hit)**2)/SR)*(r/hit)**3*0.3
    out[:len(r)]+=noise+sweep
    s=int(hit*SR); tt=t_(total-hit)
    boom=np.sin(2*np.pi*np.cumsum(32+70*np.exp(-tt*10))/SR)*np.exp(-tt*1.8)
    crack=hp(rng.normal(0,1,len(tt)),2000)*np.exp(-tt*30)*0.6
    E=[164.81,207.65,246.94,329.63,415.30]  # E major: triumphant
    ch=chord(E,total-hit,3200)
    out[s:]+=boom*1.0+crack+ch/np.abs(ch).max()*0.55
    out/=np.abs(out).max()/0.95
    a=int(0.4*SR); out[-a:]*=np.linspace(1,0,a)
    return np.stack([out,out],1)
sf.write("assets/audio/sting_short.wav",make(4.0,0.9),SR)
sf.write("assets/audio/sting_long.wav",make(6.0,1.2),SR)
sf.write("assets/audio/sting_intro.wav",make(2.6,0.8),SR)
print("ok")
