# run from a work folder that holds models/ ; writes voice.wav and tl.json
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
S=[("a","N","If purple is your favorite color, this is you.",None,.1),
("b","M","You want people to like you. But you are too hard on yourself.",None,.15),
("c","Y","Wait. How does it know?",None,.15),
("d","M","You look calm outside. Inside, you worry.",None,.2),
("e","Y","This machine gets me!",None,.2),
("f","N","And you? Give it a score. Zero to five.","And you? Give it a score. 0 to 5.",.75),
("g","G","My turn! Mine's green.",None,.15),
("h","M","You want people to like you. But you are...",None,.05),
("i","Y","Hey! That's my soul!",None,.3),
("j","N","Red. Blue. Orange. Everybody gets the same card.",None,.25),
("k","N","In a famous study, thirty nine students scored their personality report. On average, four point three out of five.","In a famous study, 39 students scored their personality report. On average, 4.3 out of 5.",.3),
("l","N","All thirty nine reports were identical.","All 39 reports were identical.",.35),
("m","N","It's the Barnum effect. Words that fit almost everyone feel like they're only about you.",None,.25),
("n","N","So when a quiz knows you too well, ask: who would this NOT fit?",None,.3),
("o","N","Be honest. What score did you give it?",None,.45)]
V={"N":("am_michael",1.12),"Y":("am_puck",1.1),"M":("bf_emma",1.05),"G":("af_bella",1.1)}
t=.06;out=[];tl=[]
for i,w,s,d,g in S:
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1],lang="en-gb" if w=="M" else "en-us"); q=np.where(abs(a)>.012)[0]; a=a[max(0,q[0]-400):q[-1]+1800]
    if w=="M":   # a light robot colour for the machine
        n=np.arange(len(a))/sr; a=.6*a+.4*a*np.sign(np.sin(2*np.pi*70*n))*.8; e=np.zeros_like(a); z=int(.012*sr); e[z:]=a[:-z]; a=a+.45*e
    a=np.clip(a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.14,-.95,.95)
    tl.append(dict(id=i,who=w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+g+.08
o=np.zeros(int(t*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(t*sr)],sr); json.dump(dict(T=t,sr=sr,seg=tl),open("tl.json","w")); print(round(t,1)); [print(x["id"],round(x["t"],2),round(x["d"],2)) for x in tl]
