# run from a work folder that holds models/ ; writes voice.wav and tl.json
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
S=[("a","N","Your crush says one weird sentence. You get one reply.",None,.12),
("b","M","I'm scared of pigeons.",None,.2),
("c1","N","Do you say A: I'm scared of nothing?","Do you say A: I'm scared of nothing?",.06),("c2","N","Or B: Wait. Why pigeons?",None,.5),
("d1","N","He picks A.",None,.1),("d2","Y","Me? I'm scared of nothing!",None,.12),("d3","M","Oh. Cool.",None,.9),
("e","N","A made it about him.",None,.3),
("f1","N","In one experiment, strangers chatted online for fifteen minutes. Some were told to ask lots of questions.","In one experiment, strangers chatted online for 15 minutes. Some were told to ask lots of questions.",.15),
("f2","N","Their partners liked them more. And the askers never saw it coming.",None,.3),
("g","N","The best kind? The follow-up. It says: I heard you. Tell me more.",None,.35),
("h","N","So, one more try.",None,.12),
("i1","M","I'm scared of pigeons.",None,.08),("i2","Y","Wait. Why pigeons?",None,.12),("i3","M","One stole my sandwich. It looked me in the eyes!",None,.12),("i4","Y","What kind of sandwich?",None,.12),("i5","M","Cheese!",None,.3),
("j","N","It won't make anyone fall for you. But people like being heard.",None,.25),
("k","Y","Um, is that a pigeon?","Um... is that a pigeon?",.75),
("l","N","Your turn. Your crush says: I collect spoons. What do you ask?",None,.6)]
V={"N":("am_michael",1.22,"en-us"),"Y":("am_puck",1.1,"en-us"),"M":("af_heart",1.08,"en-us")}
t=.06;out=[];tl=[]
for i,w,s,d,g in S:
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1],lang=V[w][2]); q=np.where(abs(a)>.012)[0]; a=a[max(0,q[0]-400):q[-1]+1800]
    a=np.clip(a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.14,-.95,.95)
    tl.append(dict(id=i,who=w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+g+.08
o=np.zeros(int(t*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(t*sr)],sr); json.dump(dict(T=t,sr=sr,seg=tl),open("tl.json","w")); print(round(t,1)); [print(x["id"],round(x["t"],2),round(x["d"],2)) for x in tl]
