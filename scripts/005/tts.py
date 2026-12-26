# run from a work folder that holds models/ ; writes voice.wav and tl.json
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
S=[("a","N","Everyone in this class is hiding the same secret.",None,.15),
("b","T","So, fish times triangle is always seven. Any questions?",None,.35),
("c","N","Nobody asks. Everybody nods.",None,.25),
("d","Y","Oh no. They all get it. I'm the only one who's lost.",None,.2),
("e","N","But look inside their heads.",None,.2),
("f1","M","What fish?",None,.2),("f2","L","Is it lunch yet?",None,.2),("f3","B","Just keep nodding.",None,.3),
("g","N","In a nineteen eighty-seven experiment, students read a text made to be confusing. They could ask for help.","In a 1987 experiment, students read a text made to be confusing. They could ask for help.",.15),
("h1","N","They guessed thirty-seven percent of the others would ask.","They guessed 37% of the others would ask.",.3),("h2","N","The real number? Zero.",None,.5),
("i","N","Your own silence? Fear. Their silence? You think they get it.",None,.35),
("j","Y","Um. Sorry. What's the fish?",None,.45),
("k1","M","Oh, thank you!",None,.05),("k2","L","I was so lost!",None,.3),
("l","T","Wait. Who drew a fish?",None,.6),
("m","N","If you're lost, you're probably not the only one. What did you never dare to ask?",None,.6)]
V={"N":("am_michael",1.12),"Y":("am_puck",1.1),"L":("am_fenrir",1.06),"M":("bf_emma",1.08),"T":("bf_isabella",1.1),"B":("am_echo",1.05)}
t=.06;out=[];tl=[]
for i,w,s,d,g in S:
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1],lang="en-gb" if w in "TM" else "en-us"); q=np.where(abs(a)>.012)[0]; a=a[max(0,q[0]-400):q[-1]+1800]
    a=np.clip(a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.14,-.95,.95)
    if i in("f1","f2","f3"):   # a thought: soft room echo
        b=np.zeros(len(a)+int(.3*sr)); b[:len(a)]+=a
        for n,v in((.09,.35),(.18,.18)): z=int(n*sr); b[z:z+len(a)]+=a*v
        a=b
    tl.append(dict(id=i,who=w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+g+.08
o=np.zeros(int(t*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(t*sr)],sr); json.dump(dict(T=t,sr=sr,seg=tl),open("tl.json","w")); print(round(t,1)); [print(x["id"],round(x["t"],2),round(x["d"],2)) for x in tl]
