# run from a work folder that holds models/ ; writes voice.wav and tl.json
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
S=[("a","N","You're losing a quiz about yourself. To your best friend.",None,.2),
("b1","H","Question two. Is he smart?",None,.12),("b2","Y","Um. Average?",None,.4),("b3","L","Smarter than he thinks.",None,.4),
("c1","H","Question three. Is he creative?",None,.12),("c2","Y","Me? No.",None,.45),("c3","L","He turned a broken umbrella into a lamp.",None,.55),
("d","Y","How does he know me better than me?",None,.2),
("e","N","In a real study, a hundred sixty five people rated themselves, got rated by friends, and took real tests.","In a real study, 165 people rated themselves, got rated by friends, and took real tests.",.12),
("f","N","On smart and creative, friends were closer to the truth.",None,.25),
("g","N","It's hard to judge yourself when the answer matters.",None,.2),
("h1","H","Last question! What makes him nervous?",None,.12),("h2","L","Uh. Spiders?",None,.45),("h3","Y","All these people watching me.",None,.6),
("i","N","Nerves hide inside. That one, you know best.",None,.2),
("j","N","So let your friends tell you what you're good at. And tell them when you're not okay.",None,.35),
("k","N","Ask one today: what am I good at, that I don't see?",None,.6)]
V={"N":("am_michael",1.12),"Y":("am_puck",1.1),"L":("am_fenrir",1.06),"H":("bm_lewis",1.12)}
t=.06;out=[];tl=[]
for i,w,s,d,g in S:
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1],lang="en-gb" if w=="H" else "en-us"); q=np.where(abs(a)>.012)[0]; a=a[max(0,q[0]-400):q[-1]+1800]
    a=np.clip(a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.14,-.95,.95)
    tl.append(dict(id=i,who=w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+g+.08
o=np.zeros(int(t*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(t*sr)],sr); json.dump(dict(T=t,sr=sr,seg=tl),open("tl.json","w")); print(round(t,1)); [print(x["id"],round(x["t"],2),round(x["d"],2)) for x in tl]
