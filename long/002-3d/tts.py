import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("../short/kokoro-v1.0.onnx","../short/voices-v1.0.bin")
S=[("h1","N","For three hundred and sixty-five days, he kept a secret.","For 365 days, he kept a secret.",.35),
("h2","N","No posts. No photos. Not one word to anyone.",None,.4),
("h3","N","And on the very last day, he found out that somebody knew.",None,.6),
("h4","N","This is what one secret year could do to you.",None,1.0),
("a1","N","Day one. The alarm rings. And his bed makes a very good argument.",None,.35),
("a2","Y","Five more minutes.",None,.45),
("a3","N","But today he has a rule. Don't win the day. Just put on the shoes.",None,.6),
("a4","N","Day one is terrible. He runs to the corner. And stops.",None,.3),
("a5","Y","Okay. That's far enough.",None,.6),
("a6","N","So he does what we all do. He takes out his phone. New me. Day one.",None,.35),
("a7","N","His thumb is right above the button. And here, psychology gets strange.",None,.7),
("b1","N","In two thousand nine, researchers looked at law students with big plans. For some, another person had read those plans. For the others, nobody had.","In 2009, researchers looked at law students with big plans. For some, another person had read those plans. For the others, nobody had.",.35),
("b2","N","Then both groups got time to work. So, who worked longer?",None,1.9),
("b3","N","The ones nobody had noticed.",None,.5),
("b4","N","One explanation is that the applause comes too early. People clap, and a part of you feels like you're already there.",None,.5),
("b5","N","So he deletes the post. And he tells no one.",None,.9),
("c1","N","Week three. Nothing has changed. And nobody says a word.",None,.25),
("c2","L","Dude. You look tired.",None,.5),
("c3","N","This is where it gets hard. Because there's no proof that it's working.",None,.4),
("c4","N","But every morning, somewhere inside him, one more small light goes on.",None,.7),
("c5","N","In one study, a new daily habit needed sixty-six days on average to feel automatic. For some people, only eighteen. For others, far more.","In one study, a new daily habit needed 66 days on average to feel automatic. For some people, only 18. For others, far more.",.5),
("c6","N","Day sixty-six. The alarm rings. And this time, nobody argues.","Day 66. The alarm rings. And this time, nobody argues.",.9),
("d1","N","Then comes the rain. The dark. And a really bad cold.",None,.4),
("d2","N","Day one hundred and twelve. He stays in bed. And one light stays off.","Day 112. He stays in bed. And one light stays off.",.5),
("d3","Y","That's it. I ruined everything.",None,.6),
("d4","N","No, he didn't. The same study found that missing one day made no real difference.",None,.35),
("d5","N","Resting isn't quitting. One dark light doesn't turn off the wall.",None,.8),
("e1","N","By spring, something is different. He sleeps better. He worries less. He keeps small promises, because he has practiced on himself.",None,.4),
("e2","N","And the strange part? He doesn't even want to post it anymore. It's already his.",None,1.0),
("f1","N","Day three hundred and sixty-five. The hill he could never finish.","Day 365. The hill he could never finish.",1.4),
("f2","N","And somebody is already there.",None,.7),
("f3","L","Took you long enough.",None,.5),
("f4","Y","Wait. You knew?",None,.4),
("f5","L","Since day nine. Your shoes were wet every single morning.",None,.6),
("f6","Y","Why didn't you say anything?",None,.6),
("f7","L","You looked like you were building something.",None,1.6),
("g1","N","So, should you tell no one? Not exactly.",None,.3),
("g2","N","Newer studies found that people were more committed when they shared a goal with someone whose opinion really mattered to them.",None,.4),
("g3","N","So don't tell everyone. Tell the right one.",None,.8),
("g4","N","And you don't need a whole year. You need one small light. Tomorrow.",None,.8),
("g5","N","What would you do for one year, if nobody clapped? Tell us below. Or don't.",None,.6),
("g6","N","And subscribe. Quietly.",None,2.6)]
V={"N":("am_michael",.98),"Y":("am_puck",1.03),"L":("am_fenrir",1.0)}
t=.35;out=[];tl=[]
for i,w,s,d,g in S:
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1],lang="en-us"); q=np.where(abs(a)>.012)[0]; a=a[max(0,q[0]-500):q[-1]+2000]; a=np.clip(a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.13,-.95,.95)
    tl.append(dict(id=i,who=w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+g+.12
o=np.zeros(int(t*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(t*sr)],sr); json.dump(dict(T=t,sr=sr,seg=tl),open("tl.json","w")); print(round(t,1)); print([(x["id"],round(x["d"],1)) for x in tl])
