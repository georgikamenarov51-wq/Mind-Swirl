import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("../short/kokoro-v1.0.onnx","../short/voices-v1.0.bin")
S=[("N","This trick makes people say yes, even when they want to say no.",None),
("N","Let's say you want twenty dollars from your dad.","Let's say you want $20 from your dad."),
("Y","Dad, can I have twenty dollars?","Dad, can I have $20?"),("D","No.",None),
("N","You asked for the wrong thing first.",None),("N","Next time, start with something way too big.",None),
("Y","Dad, can I have a hundred dollars?","Dad, can I have $100?"),("D","A hundred? No way!","$100? No way!"),
("N","Perfect. That's exactly the answer you want.",None),("N","Because now, you back down.",None),
("Y","Okay. What about just twenty?","Okay. What about just $20?"),("D","Hmm. Fine.",None),
("N","Next to a hundred, twenty feels tiny. And because you gave something up, he feels like he should too.","Next to $100, $20 feels tiny. And because you gave something up, he feels like he should too."),
("N","It's called the door in the face technique.",None),
("N","In a famous experiment from nineteen seventy-five, only seventeen percent of people agreed to a favor.","In a famous experiment from 1975, only 17% of people agreed to a favor."),
("N","But when they heard a huge request first, fifty percent said yes.","But when they heard a huge request first, 50% said yes."),
("N","And if someone tries this on you? Forget the first number. Only judge the second.",None),
("N","Follow for the next mind trick.",None)]
V={"N":("am_michael",1.1),"Y":("am_puck",1.08),"D":("bm_george",1.0)}
t=.15; out=[]; tl=[]
for w,s,d in S:
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1],lang="en-gb" if w=="D" else "en-us")
    i=np.where(abs(a)>.012)[0]; a=a[max(0,i[0]-600):i[-1]+1800]; a=a/abs(a).max()*.85
    gap=.28 if w!="N" else .2
    tl.append(dict(who=w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+gap
T=t+.5; o=np.zeros(int(T*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(T*sr)],sr); json.dump(dict(T=T,sr=sr,seg=tl),open("tl.json","w"))
print(round(T,2)); [print(i,x["who"],round(x["t"],2),round(x["d"],2),x["text"][:40]) for i,x in enumerate(tl)]
