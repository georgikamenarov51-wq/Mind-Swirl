# run from a work folder that holds models/ ; writes voice.wav and tl.json
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
S=[("a","N","This number is about to cost you forty dollars.","This number is about to cost you $40.",.12),
("b","V","For you, my friend? Two hundred.","For you, my friend? $200.",.1),
("b2","Y","But it's cracked!",None,.2),
("c","N","Your plan was to pay eighty.","Your plan was to pay $80.",.25),
("d1","Y","Um, one hundred?","Um... $100?",.08),("d2","V","One fifty.","$150.",.08),("d3","Y","One twenty!","$120!",.08),("d4","V","Deal!",None,.2),
("e","Y","Yes! I saved eighty dollars!","Yes! I saved $80!",.3),
("f","N","No. You paid forty extra.","No. You paid $40 extra.",.3),
("g","N","That first number is an anchor. And your brain gets tied to it.",None,.3),
("h1","N","In a big study, people guessed how tall Mount Everest is. Half saw a tiny number first. Half, a giant one.",None,.12),
("h2","N","Their guesses followed it. In all thirty-six groups.","Their guesses followed it. In all 36 groups.",.35),
("j","N","So before you hear the price, write down your own.",None,.35),
("k1","V","Two hundred.","$200.",.1),("k2","Y","Eighty.","$80.",.1),("k3","V","Never!",None,.1),("k4","Y","Okay. Bye!",None,.4),("k5","V","Wait! Eighty!","Wait! $80!",.35),
("l","N","What's the worst price you ever paid?",None,.8)]
V={"N":("am_michael",1.16,"en-us"),"Y":("am_puck",1.12,"en-us"),"V":("bm_george",1.08,"en-gb")}
t=.06;out=[];tl=[]
for i,w,s,d,g in S:
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1],lang=V[w][2]); q=np.where(abs(a)>.012)[0]; a=a[max(0,q[0]-400):q[-1]+1800]
    a=np.clip(a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.14,-.95,.95)
    tl.append(dict(id=i,who=w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+g+.08
o=np.zeros(int(t*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(t*sr)],sr); json.dump(dict(T=t,sr=sr,seg=tl),open("tl.json","w")); print(round(t,1)); [print(x["id"],round(x["t"],2),round(x["d"],2)) for x in tl]
