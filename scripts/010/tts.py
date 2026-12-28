# run from a work folder that holds models/ ; writes voice.wav and tl.json
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
# id, who (N narrator, K king in the movie, B = You and Juno at the same time), text, caption, gap after
S=[("a","N","The whole cinema is crying. Except two strangers.",None,.35),
("b1","K","Farewell, my people.",None,.12),
("b2","N","And right behind the king, a goose steals his crown.",None,.12),
("c","B","The goose!","THE GOOSE!",.4),
("d1","N","Everyone gets angry.",None,.35),("d2","N","But wait. She saw it too?",None,.3),
("e1","N","Scientists scanned students' brains while they watched the same videos.",None,.12),
("e2","N","Friends' brains reacted more alike.",None,.3),
("g","N","But do friends grow alike? Or do alike people become friends?",None,.25),
("h1","N","So a new study scanned strangers, before they met.",None,.12),
("h2","N","Eight months later, people who had reacted alike tended to be closer.",None,.3),
("i","N","It's not a rule. You can love a friend who hates your movies.",None,.25),
("j1","N","And those two?",None,.45),("j2","B","The goose!","THE GOOSE!",.5),
("k","N","Who laughs with you at the worst moment?",None,.9)]
V={"N":("am_michael",1.2,"en-us"),"Y":("am_puck",1.05,"en-us"),"J":("af_bella",1.05,"en-us"),"K":("bm_george",.88,"en-gb")}
def say(w,s):
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1],lang=V[w][2]); q=np.where(abs(a)>.012)[0]; a=a[max(0,q[0]-400):q[-1]+1800]
    return np.clip(a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.14,-.95,.95),sr
t=.06;out=[];tl=[]
for i,w,s,d,g in S:
    if w=="B":
        (x,sr),(y,_)=say("Y",s),say("J",s); n=max(len(x),len(y)); a=np.pad(x,(0,n-len(x)))*.85+np.pad(y,(0,n-len(y)))*.85
    else: a,sr=say(w,s)
    tl.append(dict(id=i,who=w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+g+.08
o=np.zeros(int(t*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(t*sr)],sr); json.dump(dict(T=t,sr=sr,seg=tl),open("tl.json","w")); print(round(t,1)); [print(x["id"],round(x["t"],2),round(x["d"],2)) for x in tl]
