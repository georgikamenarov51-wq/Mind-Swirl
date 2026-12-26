# run from a work folder that holds models/ ; writes voice.wav and tl.json
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
S=[("a","N","This is your last hangout. You just don't know it yet.",None,.12),
("b","K","See you tomorrow!",None,.12),
("c","Y","Hey! You forgot your walkie-talkie!",None,.45),
("d","N","But tomorrow, he's busy.",None,.1),
("d2","Y","Next week?",None,.05),("d3","K","Soon!",None,.12),("d4","Y","Soon?",None,.12),("d5","K","Soon.",None,.3),
("e","N","Seven years. No fight. Just: soon.",None,.3),
("f1","N","Researchers asked six hundred and four people about their social circle. Twice. Seven years apart.","Researchers asked 604 people about their social circle. Twice. Seven years apart.",.2),
("f2","N","Only forty-eight percent of it was still there.","Only 48% of it was still there.",.4),
("g","Y","If I text him now, he'll think I'm weird.",None,.25),
("h1","N","That's the mistake. In a series of experiments, people who reached out guessed too low.",None,.15),
("h2","N","The other person liked it more than they expected.",None,.3),
("i","Y","Okay. I still have your walkie-talkie.",None,1.35),
("j","G","I looked for that for seven years!",None,.35),
("k1","G","See you tomorrow? Over.",None,.12),("k2","Y","See you tomorrow. Over.",None,.35),
("l","N","What do you still have from an old friend?",None,.75)]
V={"N":("am_michael",1.18),"Y":("am_puck",1.1),"K":("am_echo",1.12),"G":("am_fenrir",1.08)}
t=.06;out=[];tl=[]
for i,w,s,d,g in S:
    a,sr=k.create(s,voice=V[w][0],speed=V[w][1],lang="en-us"); q=np.where(abs(a)>.012)[0]; a=a[max(0,q[0]-400):q[-1]+1800]
    a=np.clip(a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.14,-.95,.95)
    if i in("k1","k2"):   # spoken through the radio: thin band, a little grit, click at the end
        F=np.fft.rfft(a); f=np.fft.rfftfreq(len(a),1/sr); F[(f<420)|(f>3400)]=0; b=np.tanh(np.fft.irfft(F,len(a))*9)*.13; a=.75*b+.35*a
    tl.append(dict(id=i,who="K" if w=="G" else w,text=d or s,t=t,d=len(a)/sr)); out.append((t,a)); t+=len(a)/sr+g+.08
o=np.zeros(int(t*sr)+sr)
for a0,a in out: n=int(a0*sr); o[n:n+len(a)]+=a
sf.write("voice.wav",o[:int(t*sr)],sr); json.dump(dict(T=t,sr=sr,seg=tl),open("tl.json","w")); print(round(t,1)); [print(x["id"],round(x["t"],2),round(x["d"],2)) for x in tl]
