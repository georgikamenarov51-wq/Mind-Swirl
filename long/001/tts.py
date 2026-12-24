import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import L
k=Kokoro("kokoro-v1.0.onnx","voices-v1.0.bin")
V={"N":("am_michael",1.08),"Y":("am_puck",1.08),"M":("af_heart",1.05),"L":("am_fenrir",1.1),"W":("am_echo",1.18),"V":("af_nicole",1.1)}
t=.1; out=[]; tl=[]
for i,w,s,d,g in L:
    if w is None: tl.append(dict(id=i,who=None,text="",t=t,d=s)); t+=s; continue
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1],lang="en-us")
    q=np.where(abs(a)>.012)[0]; a=a[max(0,q[0]-500):q[-1]+1800]; a=a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.13; a=np.clip(a,-.95,.95)
    tl.append(dict(id=i,who=w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+g+.12
T=t; o=np.zeros(int(T*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(T*sr)],sr); json.dump(dict(T=T,sr=sr,seg=tl),open("tl.json","w")); print("total",round(T/60,2),"min")
for x in tl: print(x["id"],round(x["t"],1),round(x["d"],1),end=" | ")
