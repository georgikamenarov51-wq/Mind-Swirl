# run from a work folder that holds models/ ; writes voice.wav and tl.json
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
# id, who, spoken, shown, gap, pitch (monster only: big = low, small = high)
S=[("a","N","You're not lazy. You're hiding from this.",None,.25,1),
("b1","N","Seven p.m. One essay.","7 p.m. One essay.",.12,1),
("b2","M","It's going to be bad.",None,.15,.80),
("b3","Y","I'll just clean my room first!",None,.12,1),
("c1","N","Eight p.m. He sorts his socks by mood.","8 p.m. He sorts his socks by mood.",.12,1),
("c2","N","Nine p.m.","9 p.m.",.05,1),("c3","Y","Do penguins have knees?",None,.25,1),
("d1","N","Every escape feels great. For a minute.",None,.15,1),
("d2","M","Hello again.",None,.35,.74),
("e1","N","In one study, students carried pagers for five days before a deadline.","In one study, students carried pagers for 5 days before a deadline.",.12,1),
("e2","N","When the work got hard, they switched to something nicer. Then came the guilt.",None,.25,1),
("f","N","So often, you're not running from the work. You're running from a feeling.",None,.3,1),
("g1","Y","Okay. What are you?",None,.35,1),
("g2","M","I'm scared it won't be good enough.",None,.55,1.0),
("h1","N","So name the feeling. Then make the first step tiny.",None,.15,1),
("h2","Y","One bad sentence. That's all.",None,.45,1),
("h3","M","Wow. That is bad.",None,.12,1.3),("h4","Y","I know! Next one.",None,.3,1),
("i","N","So, what are you hiding from right now?",None,.55,1)]
V={"N":("am_michael",1.2),"Y":("am_puck",1.12),"M":("am_onyx",1.05)}
t=.06;out=[];tl=[]
for i,w,s,d,g,p in S:
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1]/p,lang="en-us"); q=np.where(abs(a)>.012)[0]; a=a[max(0,q[0]-400):q[-1]+1800]
    if p!=1: a=np.interp(np.arange(0,len(a)-1,p),np.arange(len(a)),a)
    a=np.clip(a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.14,-.95,.95)
    tl.append(dict(id=i,who=w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+g+.08
o=np.zeros(int(t*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(t*sr)],sr); json.dump(dict(T=t,sr=sr,seg=tl),open("tl.json","w")); print(round(t,1)); [print(x["id"],round(x["t"],2),round(x["d"],2)) for x in tl]
