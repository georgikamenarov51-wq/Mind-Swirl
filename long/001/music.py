import json,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt
J=json.load(open("tl.json")); sr=J["sr"]; T=J["T"]; N=int(T*sr); S={s["id"]:s for s in J["seg"]}; at=lambda i:S[i]["t"]
g=np.random.default_rng(7); q=lambda d:np.arange(int(sr*d))/sr; f=lambda m:440*2**((m-69)/12)
mus=np.zeros(N+sr*4); fx=np.zeros(N+sr*4)
def add(o,t,s,v): 
    n=int(max(0,t)*sr); s=s[:len(o)-n]; o[n:n+len(s)]+=s*v
def piano(m,d,soft=1): x=q(d+.8); F=f(m); return sum(np.sin(2*np.pi*F*h*(1+.0003*h*h)*x)*np.exp(-x*(2.2+h*1.1*soft))/h**1.5 for h in range(1,7))*np.minimum(1,x*250)*np.minimum(1,(d+.8-x)*8)
def pluck(m,d=.3): x=q(d); return (np.sin(2*np.pi*f(m)*x)+.3*np.sin(4*np.pi*f(m)*x))*np.exp(-x*13)*np.minimum(1,x*400)
def bass(m,d): x=q(d); return np.tanh(1.6*np.sin(2*np.pi*f(m)*x))*np.exp(-x*3.5)*np.minimum(1,x*150)*np.minimum(1,(d-x)*40)
def pad(m,d): x=q(d); return (np.sin(2*np.pi*f(m)*x)+np.sin(2*np.pi*f(m)*1.004*x)+.3*np.sin(4*np.pi*f(m)*x))*np.minimum(1,x/.7)*np.minimum(1,(d-x)/.7)
def noise(d,k,lo=None,hi=None):
    s=g.normal(size=int(sr*d))
    if lo: s=sosfilt(butter(2,lo,'hp',fs=sr,output='sos'),s)
    if hi: s=sosfilt(butter(2,hi,'lp',fs=sr,output='sos'),s)
    return s*np.exp(-q(d)[:len(s)]*k)
kick=np.sin(2*np.pi*(46*q(.3)+4*(1-np.exp(-q(.3)*28))))*np.exp(-q(.3)*11)
def part(a,b,bpm,prog,style,key=0,v=1):
    bt=60/bpm; t=a; k=0
    while t<b-.05:
        ch=[m+key for m in prog[(k//4)%len(prog)]]; left=b-t; e=v*min(1,left/1.2)
        if k%4==0:
            if style in("warm","soft"): [add(mus,t,pad(m,min(bt*4+.6,left+.6)),.011*e) for m in ch]
        if style=="warm":
            add(mus,t,piano(ch[(0,2,1,3)[k%4]]+(12 if k%4 in(1,3) else 0),bt*1.5),.085*e); 
            if k%8 in(2,5,7): add(mus,t+bt/2,piano(ch[(k//2)%4]+12,bt),.06*e)
            if k%4==0: add(mus,t,piano(ch[0]-12,bt*3),.09*e)
        elif style=="soft":
            add(mus,t,pluck(ch[k%4]+12,.4),.06*e); add(mus,t+bt/2,pluck(ch[(k+2)%4]+12,.4),.045*e)
            if k%2==0: add(mus,t,bass(ch[0]-12,bt*1.6),.07*e)
            if k%2: add(mus,t,noise(.05,90,5000),.02*e)
        elif style=="fun":
            if k%4 in(0,2): add(mus,t,kick,.17*e)
            if k%2: add(mus,t,noise(.12,30,1500),.028*e); [add(mus,t,pluck(m+12,.18),.035*e) for m in ch[1:]]
            add(mus,t,bass(ch[0]-12+(7 if k%4==2 else 0),bt*.8),.10*e); add(mus,t+bt/2,noise(.03,130,6000),.018*e)
            if k%8 in(0,3,5,6): add(mus,t+(bt/2 if k%2 else 0),pluck(ch[(k*3)%4]+24,.25),.045*e)
        elif style=="tense":
            add(mus,t,kick,.15*e); add(mus,t+bt/2,noise(.03,130,6000),.02*e)
            for h in range(2): add(mus,t+h*bt/2,bass(ch[0]-12,bt*.4),.075*e)
            if k%4==3: add(mus,t,pluck(ch[3]+12,.3),.05*e)
        t+=bt;k+=1
Am=[(57,60,64,67),(53,57,60,64),(48,55,60,64),(55,59,62,67)]; Cj=[(48,55,60,64),(57,60,64,69),(53,57,60,65),(55,59,62,67)]; Dq=[(50,57,60,65),(55,59,62,65),(48,55,59,64),(57,61,64,67)]
part(0,at("o3")+.1,126,Am,"tense"); part(at("o5"),at("b1")-.2,112,Am,"fun")
part(at("b1"),at("c1")-.1,120,Dq,"fun",2); part(at("c1"),at("c3")-.1,132,Cj,"fun"); part(at("c4"),at("t1")-.2,100,Dq,"soft",-1)
part(at("t1"),at("k6")-.1,116,Cj,"fun",3); part(at("k9"),at("h2")-.2,84,Am,"soft"); part(at("h2"),at("g1")-.2,104,Cj,"soft",2)
part(at("g1"),at("m1")-.2,76,Cj,"warm",-2); part(at("m1"),at("r1")-.2,108,Dq,"fun"); part(at("r1"),at("z1")-.2,72,Cj,"warm")
part(at("z1"),at("z3")-.1,66,Am,"warm"); part(at("z3"),at("z6")-.05,72,Cj,"warm",2); part(at("z6")+.3,at("x1")-.1,120,Cj,"fun",2,.9); part(at("x1"),T,116,Cj,"fun",0)
ir=g.normal(size=int(sr*1.4))*np.exp(-q(1.4)*4.2); ir=sosfilt(butter(1,3500,'lp',fs=sr,output='sos'),ir); ir/=np.sqrt((ir**2).sum()); mus=mus+.22*fftconvolve(mus,ir)[:len(mus)]
wh=noise(.35,0,500,5000)*np.sin(np.pi*q(.35)/.35)**2; pop=np.sin(2*np.pi*(380*q(.1)+2600*q(.1)**2))*np.exp(-q(.1)*24)
thud=np.sin(2*np.pi*(44*q(.6)+5*(1-np.exp(-q(.6)*22))))*np.exp(-q(.6)*7)
def bell(ms,t,v=.08):
    for k,m in enumerate(ms): add(fx,t+k*.08,piano(m,.7),v)
def slide(a,b,d): x=q(d); return np.sin(2*np.pi*np.cumsum(a+(b-a)*x/d)/sr)*np.minimum(1,x*60)*np.minimum(1,(d-x)*20)
buzz=np.sign(np.sin(2*np.pi*140*q(.45)))*np.minimum(1,(.45-q(.45))*12)
add(fx,0,thud,.5); add(fx,0,slide(300,900,.25),.08)
for i in ("o5","o6","o8","b1","b7","b8","c1","c4","e4","e5","e8","t1","k1","k5","k7","k8","h1","h2","h3","h5","h7","h9","g1","g4","g5","g6","m1","m2","m4","m5","m6","r1","r3","r5","r8","z1","z3","z7","z8","x1"): add(fx,at(i)-.2,wh,.05)
for i in ("o2","b2","b3","b4","c3","e6","e7","t2","g2","g3","z4"): add(fx,at(i)-.05,pop,.12)
add(fx,at("o3")+.75,slide(900,120,.9),.09); add(fx,at("o3")+.1,thud,.35); add(fx,at("o5")+2.6,pop,.15)
for k in range(4): add(fx,at("c2")+k*1.05,pop,.12)
add(fx,at("c2")+3.15,buzz,.03)
for i in("q1","q2"):
    for k in range(3): add(fx,at(i)+k,pluck(72,.3),.16); add(fx,at(i)+k+.5,pluck(67,.2),.06)
bell((76,79,84),at("e3")-.05); bell((76,79,84),at("t3")-.05); add(fx,at("e5")+1.2,thud,.4); bell((72,76,79),at("e9")+4)
# record scratch when the friend shouts, then silence
add(fx,at("k6")-.15,noise(.25,6,800,4000)*np.sin(2*np.pi*14*q(.25)),.35); add(fx,at("k6")+1.35,thud,.45)
for k in range(4): add(fx,at("k8")+k*.45,slide(880,620,.4),.05)
for k in range(3): add(fx,at("h4")+.2+k*1.3,pop,.13)
add(fx,at("h4")+4.3,slide(500,180,.5),.08); add(fx,at("h8")+1.5,buzz,.04)
for k in range(5): add(fx,at("m3")+.1+k*.25,buzz[:int(sr*.12)],.035)
bell((74,78,81),at("m4")+4.1); add(fx,at("k3"),pop,.12); add(fx,at("m7")+.2,thud,.3)
bell((72,76,79,84,88),at("z6")+.3,.1); bell((79,84),at("z9")+.6)
ra=noise(at("z7")-at("r1"),0,900,7000); e=np.minimum(1,np.minimum(q(at("z7")-at("r1"))[:len(ra)]/1.5,1)); add(fx,at("r1")-.1,ra*e,.012); a2=at("x1")-at("z8"); ra=noise(a2,0,900,7000); add(fx,at("z8")-.1,ra,.012)
a,b=int((at("r3")-.1)*sr),int((at("r5")-.2)*sr); 
v,_=sf.read("voice.wav"); v=np.pad(v,(0,max(0,N-len(v))))[:N]; env=np.sqrt(fftconvolve(v**2,np.ones(int(sr*.25))/int(sr*.25),'same').clip(0)); duck=1-.45*np.minimum(1,env/.05)
m=v*1.0+mus[:N]*duck*.8+fx[:N]; m[-int(sr*1.2):]*=np.linspace(1,0,int(sr*1.2)); m=np.tanh(m*1.5)
sf.write("mix.wav",m/abs(m).max()*.9,sr)
r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); on=env>.03; print("voice/music dB in speech",round(r(v[on])-r((mus[:N]*duck*.8)[on]),1))
