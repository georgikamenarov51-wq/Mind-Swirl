# Score and effects of long video 3. Run from the work folder with tl.json and voice.wav. All notes written here; instruments shared with long/001.
import os
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../001/music.py"); src=open(R).read(); exec(src.split("Am=[")[0])
def sax(m,d): x=q(d); F=f(m)*(1+.004*np.sin(2*np.pi*5*x)); return np.tanh(2*np.sin(2*np.pi*np.cumsum(F)/sr))*np.minimum(1,x/.05)*np.minimum(1,(d-x)/.08)*.6
def mbox(m,d): x=q(d+1.2); F=f(m); return (np.sin(2*np.pi*F*x)+.35*np.sin(2*np.pi*F*3.01*x)*np.exp(-x*5))*np.exp(-x*2.6)*np.minimum(1,x*400)*np.minimum(1,(d+1.2-x)*8)
snap=noise(.09,60,1800,7000)
def sneaky(a,b,bpm,prog,v=1):
    bt=60/bpm; t=a; k=0
    while t<b-.05:
        ch=prog[(k//4)%len(prog)]; e=v*min(1,(b-t)/1.2); w=[ch[0],ch[1],ch[2],ch[1]-1][k%4]
        add(mus,t,bass(w-12,bt*.7),.11*e); (add(mus,t,snap,.06*e) if k%2 else None)
        add(mus,t+bt*.66,pluck(ch[2]+12,.16),.045*e); add(mus,t+bt*.66,pluck(ch[3]+12,.16),.04*e); t+=bt; k+=1
def mel(a,b,bpm,notes,ins,v):    # notes: (midi or None, beats), looped
    bt=60/bpm; t=a; i=0
    while t<b-.2:
        m,d=notes[i%len(notes)]; d_=min(d*bt,b-t)
        if m and d_>.12: add(mus,t,ins(m,d_*.95),v*min(1,(b-t)/1.2))
        t+=d*bt; i+=1
Em=[(52,55,59,62),(48,52,55,59),(57,60,64,67),(47,51,54,57)]; Fj=[(53,57,60,64),(50,53,57,60),(46,50,53,57),(48,52,55,58)]
Gm=[(55,58,62,65),(51,55,58,62),(48,51,55,58),(50,54,57,60)]; Ds=[(50,54,57,61),(47,50,54,57),(55,59,62,66),(57,61,64,67)]; Ab=[(56,60,63,67),(53,56,60,63),(49,53,56,60),(51,55,58,61)]
m1=[(71,1.5),(74,.5),(76,1),(None,1),(74,.5),(71,.5),(67,1),(None,2)]; m2=[(69,.5),(72,.5),(77,1),(76,.5),(72,.5),(74,1),(None,1),(70,.5),(74,.5),(72,2)]
m3=[(74,1),(70,1),(67,2),(None,1),(72,.5),(70,.5),(69,2)]; m4=[(78,1),(76,.5),(74,1.5),(None,1),(73,.5),(74,.5),(69,1),(71,2)]
sneaky(0,at("o4")-.1,118,Em); mel(.5,at("o4")-.3,118,m1,pluck,.07)
part(at("o4"),at("a1")-.2,104,Em,"tense",0,.8); part(at("a1"),at("a4")-.1,128,Fj,"fun"); part(at("a4"),at("a5")-.2,96,Fj,"fun",0,.9); mel(at("a4"),at("a5")-.3,96,m2,pluck,.05)
part(at("a6")+2.2,at("a9")-.2,72,Gm,"warm",0,.8); part(at("a9"),at("a12")-.1,112,Gm,"soft"); part(at("a12"),at("g4")-.1,124,Fj,"fun",2)
sneaky(at("g4")+1.2,at("l1")-.1,92,Gm); part(at("l1"),at("l5")-.2,84,Gm,"soft",-2); mel(at("l1"),at("l5")-.4,84,m3,mbox,.035); part(at("l5"),at("l7")-.15,120,Em,"tense")
part(at("l7"),at("l9")-.05,132,Ds,"fun"); part(at("w1"),at("w2")-.1,92,Gm,"soft"); sneaky(at("w2"),at("w9")-.2,104,Fj); mel(at("w2")+.4,at("w9")-.3,104,m2,sax,.012)
part(at("w9"),at("t1")-.2,110,Ds,"soft"); part(at("t1"),at("t3")-.1,122,Em,"tense",3); part(at("t3"),at("t8")-.1,100,Ab,"soft"); sneaky(at("t8"),at("d1")-.2,108,Fj)
part(at("d1"),at("d3")-.05,136,Ds,"fun")
a0=at("d5"); part(a0,at("mm"),66,Ab,"warm",0,.6)
# the silent walk: a slow music box tune over soft piano
song=[(75,1),(72,1),(70,2),(68,1),(70,1),(72,2),(75,1),(77,1),(80,2),(79,1),(75,1),(77,3),(None,1)]
M=at("mm"); part(M,M+17,72,Ab,"warm",0,1.15); mel(M+.3,M+17.2,72,song,mbox,.10)
part(at("m1"),at("m5")-.2,70,Gm,"warm",-2,.9); part(at("m5"),at("c4")-.1,112,Em,"soft",3); part(at("c4"),at("p1")-.2,112,Ds,"soft"); mel(at("c4"),at("p1")-.4,112,m4,piano,.05)
part(at("p1"),at("p5")-.1,126,Fj,"fun",0,.9); part(at("p5"),at("r1")-.2,104,Ds,"soft",-2)
sneaky(at("r1"),at("r4")-.1,100,Em); part(at("r5"),at("r7")-.1,120,Fj,"fun"); sneaky(at("r7"),at("r9")-.1,108,Fj); part(at("r9")+.0,at("r11")-.1,140,Em,"tense"); part(at("r11"),at("e1")-.1,76,Ab,"warm"); mel(at("r11"),at("e1")-.3,76,song,mbox,.05)
part(at("e1"),at("e4")-.1,96,Ds,"soft"); mel(at("e1"),at("e4")-.3,96,m4,piano,.045); part(at("e4"),at("e5")-.1,80,Ab,"warm",0,1.1); mel(at("e4"),at("e5")-.2,80,song,mbox,.05)
part(at("e5"),at("x1")-.05,150,Ds,"fun"); part(at("x1"),T,118,Ds,"fun",-2); mel(at("x1")+3.8,T-.5,118,m4,pluck,.07)
ir=g.normal(size=int(sr*1.4))*np.exp(-q(1.4)*4.2); ir=sosfilt(butter(1,3500,'lp',fs=sr,output='sos'),ir); ir/=np.sqrt((ir**2).sum()); mus=mus+.24*fftconvolve(mus,ir)[:len(mus)]
wh=noise(.35,0,500,5000)*np.sin(np.pi*q(.35)/.35)**2; pop=np.sin(2*np.pi*(380*q(.1)+2600*q(.1)**2))*np.exp(-q(.1)*24); thud=np.sin(2*np.pi*(44*q(.6)+5*(1-np.exp(-q(.6)*22))))*np.exp(-q(.6)*7)
def bell(ms,t,v=.08):
    for k,m in enumerate(ms): add(fx,t+k*.08,piano(m,.7),v)
def slide(a,b,d): x=q(d); return np.sin(2*np.pi*np.cumsum(a+(b-a)*x/d)/sr)*np.minimum(1,x*60)*np.minimum(1,(d-x)*20)
buzz=np.sign(np.sin(2*np.pi*140*q(.45)))*np.minimum(1,(.45-q(.45))*12); splat=noise(.4,11,150,2200)
def horn(t,v=.05): [add(fx,t,np.sign(np.sin(2*np.pi*h*q(.28)))*np.minimum(1,q(.28)*80)*np.minimum(1,(.28-q(.28))*30),v) for h in(392,494)]
def clap(t,d,v):
    for _ in range(int(d*42)): add(fx,t+g.random()*d,noise(.05,70,900,5000),v*g.random())
add(fx,0,thud,.6); horn(0,.03); horn(.32,.022); add(fx,at("o3")+.35,thud,.35)
for i in "o4 o6 a1 a2 a4 a5 a8 a9 a10 a11 a12 g1 g2 g4 l1 l3 l4 l5 l6 w1 w2 w5 w9 w10 w11 t1 t3 t4 t6 t7 t8 d1 d5 m1 m2 m4 m5 c1 c4 c5 p1 p5 p6 r1 r5 r6 r7 e1 e2 e3 e4 e5 x1".split(): add(fx,at(i)-.2,wh,.05)
for i in "o2 a3 w3 w6 w7 w8 t9 d2 p2 p3 p4 r2 r3 r8 r10 r11".split(): add(fx,at(i)-.05,pop,.11)
add(fx,at("o5")+3.4,slide(900,160,1.1),.07)
for k in(.0,.75,1.5): add(fx,at("a3")+k,pop,.12)
add(fx,at("a5")+.1,thud,.3); add(fx,at("a6")+2.4,thud,.45)     # the lights show everybody else
bell((72,76,79),at("a10")+2.8); clap(at("g3")+1.7,.7,.05); add(fx,at("g4")+2.6,slide(90,160,.6),.06)
for k in range(3): add(fx,at("l5")+2+k*1.2,pop,.13)
for i in("q1","q2"):
    for k in range(3): add(fx,at(i)+k,pluck(70,.3),.16); add(fx,at(i)+k+.5,pluck(65,.2),.06)
add(fx,at("l7")-.1,thud,.5); bell((74,78,81,86),at("l7")-.05,.09); add(fx,at("l10")-.02,noise(.25,6,800,4000)*np.sin(2*np.pi*14*q(.25)),.3)
add(fx,at("w10")+3.0,slide(300,700,.4),.05); add(fx,at("w10")+6.0,slide(700,250,.5),.05); bell((79,84),at("w11")+3.2)
clap(at("d1")+2.5,.8,.06); clap(at("d2")+1.4,.5,.05)
for k in range(9): x=q(.03); add(fx,at("d3")+1.35+k*.09,np.sin(2*np.pi*(4300+60*np.sin(k))*x)*np.sin(np.pi*x/.03)**2,.018)   # a lonely cricket
for k in range(8): add(fx,M+.25+k*.5,noise(.06,60,0,700),.10)            # steps in the hallway
add(fx,M+8.2,noise(.3,10,1500,8000),.05); bell((80,84,87),M+14,.06)
add(fx,at("c2")+2.3,pop,.14); add(fx,at("c3")+1.7,pop,.14); bell((74,78),at("c4")+1)
add(fx,at("r4")+1.05,slide(900,300,.42),.07); add(fx,at("r4")+1.58,splat,.55); add(fx,at("r4")+1.58,thud,.5)
add(fx,at("r6")+2.6,thud,.4); add(fx,at("r8")+.1,thud,.35); add(fx,at("r9")+.05,pluck(84,.3),.12); bell((72,75,79),at("r12"))
add(fx,at("e1")+3.0,thud,.4); bell((81,86),at("e4")+3.3,.06); horn(at("e6")+.5,.04); horn(at("e6")+.8,.04); add(fx,at("e6")+.4,noise(1.3,2,80,600),.08)
v,_=sf.read("voice.wav"); v=np.pad(v,(0,max(0,N-len(v))))[:N]; env=np.sqrt(fftconvolve(v**2,np.ones(int(sr*.25))/int(sr*.25),'same').clip(0)); duck=1-.5*np.minimum(1,env/.05)
bed=mus[:N]*duck*.8; m=v+bed+fx[:N]; m[-int(sr*1.2):]*=np.linspace(1,0,int(sr*1.2)); m=np.tanh(m*1.5); sf.write("mix.wav",m/abs(m).max()*.9,sr)
r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); on=env>.03; print("voice over music dB",round(r(v[on])-r(bed[on]),1)); a_,b_=int(M*sr),int((M+17)*sr); print("silent walk vs voice dB",round(r(m[a_:b_])-r(m[on]),1))
for n in range(0,int(T),30): print(n,round(r(bed[n*sr:(n+30)*sr]),1),end=" ")
