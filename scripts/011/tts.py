# run from a work folder that holds models/ ; writes voice.wav and tl.json
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
# id, who (N narrator, Y You, G Grandma), text, caption, gap after. The word "bread" must NOT be said before c4.
S=[("a","N","Your brain is about to trick you. Remember Grandma's list.",None,.15),
("l1","G","Butter.",None,.03),("l2","G","Jam.",None,.03),("l3","G","Flour.",None,.03),("l4","G","Milk.",None,.03),("l5","G","A toaster.",None,.03),("l6","G","Dough.",None,.03),("l7","G","Sandwich bags.",None,.03),("l8","G","And jelly.",None,.22),
("q1","N","Quick! Which of these did she say?",None,.08),("q2","N","Milk?",None,.12),("q3","N","Pizza?",None,.12),("q4","N","Bread?",None,.75),
("c1","Y","Here's your bread, Grandma!",None,.3),("c2","G","I never said bread.",None,.45),("c3","Y","You did! I heard you!",None,.2),
("d","N","Did you hear it too? Play it again. It isn't there.",None,.25),
("e1","N","In one 1995 test, students heard lists like this.",None,.08),
("e2","N","They wrote down the missing word 55 percent of the time.","They wrote down the missing word 55% of the time.",.1),
("e3","N","And many felt sure they remembered it.",None,.25),
("f","N","Why? Every word pointed to bread, so the brain filled the gap.",None,.25),
("g","N","So if a friend remembers it differently, maybe nobody is lying.",None,.3),
("h1","G","And you promised to wash my car.",None,.4),("h2","Y","Did I?","...Did I?",.35),
("i","N","Be honest. Did you hear bread?",None,.8)]
V={"N":("am_michael",1.27,"en-us"),"Y":("am_puck",1.08,"en-us"),"G":("bf_isabella",.98,"en-gb")}
t=.06;out=[];tl=[]
for i,w,s,d,g in S:
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1],lang=V[w][2]); q=np.where(abs(a)>.012)[0]; a=a[max(0,q[0]-400):q[-1]+1800]
    if w=="G": a=np.interp(np.arange(0,len(a)-1,1.05),np.arange(len(a)),a)
    a=np.clip(a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.14,-.95,.95)
    tl.append(dict(id=i,who=w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+g+.08
o=np.zeros(int(t*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(t*sr)],sr); json.dump(dict(T=t,sr=sr,seg=tl),open("tl.json","w")); print(round(t,1)); [print(x["id"],round(x["t"],2),round(x["d"],2)) for x in tl]
