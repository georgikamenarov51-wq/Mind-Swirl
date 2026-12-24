import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("../short/kokoro-v1.0.onnx","../short/voices-v1.0.bin")
S=[("a","N","This stranger will become your best friend. In two hundred hours.","This stranger will become your best friend. In 200 hours.",.15),
("b","N","Hour one.",None,.1),("b1","L","So. Weather.",None,.25),("b2","Y","Yes. I've seen it.",None,.45),
("c","N","Hour fifty. Now you're casual friends. He even knows your name.","Hour 50. Now you're casual friends. He even knows your name.",.1),("c1","L","Hey, Steve!",None,.3),("c2","Y","It's not Steve.",None,.4),
("d","N","Hour ninety. Real friends. You have one word nobody else gets.","Hour 90. Real friends. You have one word nobody else gets.",.2),("d1","L","Banana.",None,.25),("d2","Y","Stop! Not here!",None,.4),
("e","N","A researcher asked hundreds of people. To become close friends, it took more than two hundred hours.","A researcher asked hundreds of people. To become close friends, it took more than 200 hours.",.2),
("f","N","And hours spent working side by side don't count as much. Hanging out and joking around does.",None,.35),
("g","N","So, hour two hundred. You had an awful day. You told nobody.","So, hour 200. You had an awful day. You told nobody.",.55),("g1","L","I'm outside. I brought soup.",None,.75),
("h","N","That isn't luck. That's two hundred hours somebody chose to spend with you.","That isn't luck. That's 200 hours somebody chose to spend with you.",.3),
("i","N","Send this to your two hundred. And comment the word only you two understand.","Send this to your 200. And comment the word only you two understand.",.5)]
V={"N":("am_michael",1.1),"Y":("am_puck",1.08),"L":("am_fenrir",1.05)}
t=.08;out=[];tl=[]
for i,w,s,d,g in S:
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1],lang="en-us"); q=np.where(abs(a)>.012)[0]; a=a[max(0,q[0]-500):q[-1]+1800]; a=np.clip(a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.14,-.95,.95)
    tl.append(dict(id=i,who=w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+g+.1
o=np.zeros(int(t*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(t*sr)],sr); json.dump(dict(T=t,sr=sr,seg=tl),open("tl.json","w")); print(round(t,1))
