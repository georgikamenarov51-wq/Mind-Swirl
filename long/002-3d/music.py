import json,re
m=open("/home/claude/long1/music.py").read(); m=m[:m.index("part(0,")]; exec(m)
# cuts, as in shoot.py
A=lambda i:max(0,at(i)-.18); E=lambda i:at(i)+S[i]["d"]
def strings(ms,t,d,v,lo=1400):
    x=q(d); s=np.zeros(len(x))
    for n in ms:
        for de in(-.12,0,.11): 
            ph=(f(n+de)*x)%1; s+=2*ph-1
    s=sosfilt(butter(2,lo,'lp',fs=sr,output='sos'),s); s*=np.minimum(1,x/(d*.35))*np.minimum(1,(d-x)/(d*.25)); add(mus,t,s,v/len(ms))
taiko=np.sin(2*np.pi*(52*q(.9)+6*(1-np.exp(-q(.9)*16))))*np.exp(-q(.9)*5)+noise(.9,28,None,900)*.35
def seq(a,b,bpm,prog,key=0,pn=.09,st=.05,bs=.08,dr=0,arp=0,hat=0):
    bt=60/bpm; t=a;k=0
    while t<b-.1:
        ch=[x+key for x in prog[(k//4)%len(prog)]]; e=min(1,(b-t)/1.5); 
        if k%4==0:
            d=min(bt*4+.8,b-t+.6); strings(ch[1:]+[ch[1]+12],t,d,st*e); add(mus,t,pad(ch[0]-12,d),.03*e*bs/.08); add(mus,t,piano(ch[0]-12,bt*3),bs*e)
        add(mus,t,piano(ch[(0,2,1,3)[k%4]]+(12 if k%2 else 0),bt*1.4),pn*e)
        if arp: 
            for h in range(2): add(mus,t+h*bt/2,pluck(ch[(k*2+h)%4]+12,.3),arp*e)
        if dr and k%4 in(0,3): add(mus,t+(0 if k%4==0 else bt/2),taiko,dr*e*(1 if k%4==0 else .5))
        if hat: add(mus,t+bt/2,noise(.04,110,6000),hat*e)
        t+=bt;k+=1
Am=[(57,60,64,69),(53,57,60,65),(48,55,60,64),(55,59,62,67)]; Cj=[(48,55,60,64),(55,59,62,67),(57,60,64,69),(53,57,60,65)]; Dm=[(50,57,62,65),(46,53,58,62),(53,57,60,65),(48,55,60,64)]
seq(0,A("h3"),92,Am,0,.05,.05,.09,dr=.4,arp=.03,hat=.02); seq(A("h3"),A("h4"),66,Cj,0,.08,.05); seq(A("h4"),A("a1")-.3,92,Cj,0,.09,.1,.1,dr=.55,arp=.04)
seq(A("a1")+.2,A("a4"),72,Dm,0,.07,.02,.05); seq(A("a4"),A("b1")-.3,80,Dm,0,.06,.03,.06,arp=.03); seq(A("b1"),A("b2")+4,96,Dm,-2,.03,.02,.06,arp=.05,hat=.015); seq(E("b2")+1.9,A("b5"),104,Cj,2,.05,.05,.07,arp=.05,dr=.2)
seq(A("b5"),A("c1"),66,Am,0,.09,.03); seq(A("c1"),A("c4"),70,Am,-3,.07,.03); seq(A("c4"),A("c6"),84,Cj,0,.08,.06,.08,arp=.04); seq(A("c6"),A("d1")-.2,96,Cj,2,.08,.07,.09,arp=.05,dr=.35,hat=.02)
seq(A("d1"),A("d4"),60,Am,-5,.09,.04); seq(A("d4"),A("e1")-.2,76,Am,-5,.09,.07,.08,arp=.03,dr=.2); seq(A("e1"),A("f1")-.4,104,Cj,2,.08,.08,.09,arp=.05,dr=.45,hat=.025)
seq(A("f1"),A("f2")-.1,104,Cj,4,.08,.1,.1,arp=.05,dr=.6,hat=.02); seq(A("f2"),A("f7"),60,Cj,4,.09,.02,.05); seq(E("f7")-.1,A("g2"),66,Cj,4,.13,.1,.1); seq(A("g2"),A("g4"),80,Cj,4,.07,.05,.07,arp=.03); seq(A("g4"),T,84,Cj,4,.1,.08,.09,arp=.04,dr=.3)
ir=g.normal(size=int(sr*2.2))*np.exp(-q(2.2)*2.8); ir=sosfilt(butter(1,3800,'lp',fs=sr,output='sos'),ir); ir/=np.sqrt((ir**2).sum()); mus=mus+.3*fftconvolve(mus,ir)[:len(mus)]
# effects
step=noise(.07,60,None,1600)*.9+np.sin(2*np.pi*80*q(.07))*np.exp(-q(.07)*60)*.5
def steps(a,b,sp,v=.10):
    dt=np.pi/(sp*2.6); t=a
    while t<b: add(fx,t,step,v); t+=dt
steps(0,A("h3"),3.6); steps(A("a4"),A("a4")+3,3.0); steps(A("d1"),A("d2"),2.2,.08); steps(A("d4"),A("d5"),2.8,.08); steps(A("e1"),A("e1")+2.4,4.2); steps(A("e2"),A("f1"),4.0,.08); steps(A("f1"),A("f1")+4.2,9.5/2.6,.08)
al=np.sign(np.sin(2*np.pi*880*q(.09)))*.5
for i in("a1","c6"):
    t0=A(i)+(1.1 if i=="a1" else 1.2)
    while t0<(E("a1") if i=="a1" else A(i)+2.35): [add(fx,t0+k*.13,al,.045) for k in range(3)]; t0+=.75
wh=noise(.5,0,300,4000)*np.sin(np.pi*q(.5)/.5)**2; hit=taiko
for i in("h2","h3","h4","a4","b1","b4","c1","c4","c5","d1","d4","e1","f1","g1","g2","g4"): add(fx,A(i)-.25,wh,.05)
add(fx,0,hit,.5); add(fx,A("h4")+.9,hit,.7); add(fx,A("f1"),hit,.6)
for k in range(60): add(fx,A("h4")+.3+2.2*(k/60)**.8,pluck(72+(k*5)%24,.15),.02)
for k in range(14): add(fx,A("c4")+.2+k*.33,pluck([72,74,76,79,81,84][k%6]+12,.4),.05)
for k in range(24): add(fx,A("c5")+.1+k*.3,pluck([72,74,76,79,81,84][k%6]+12,.3),.025)
cl_=np.concatenate([noise(.012,150,800,6000),np.zeros(int(sr*.01))])
for k in range(260): add(fx,A("b4")+.6+g.random()*6*(1 if k>60 else .4),cl_*(.4+g.random()),.06)
for k,n in enumerate((60,64,67,72)): add(fx,A("b4")+.6+k*.06,piano(n,.9),.12)
add(fx,A("b5")+1.35,pop:=np.sin(2*np.pi*(700*q(.18)-1500*q(.18)**2))*np.exp(-q(.18)*14),.25)
for i in("a","d"): pass
def rain(a,b): x=noise(b-a,0,700,7000); e=np.minimum(1,np.minimum(q(b-a)[:len(x)]/.8,(b-a-q(b-a)[:len(x)])/.6)); add(fx,a,x*e,.018)
rain(A("d1")-.3,A("d2")+.3); rain(A("d4")-.2,A("d5")+.3)
add(fx,A("d2")+S["d2"]["d"]*.62+.2,np.sin(2*np.pi*(300*q(.5)-220*q(.5)**2))*np.exp(-q(.5)*5),.12)
def bird(t):
    for k in range(3): x=q(.09); add(fx,t+k*.13,np.sin(2*np.pi*(2600*x+4000*x**2+60*np.sin(40*x)))*np.sin(np.pi*x/.09),.018)
for t0 in np.arange(A("e1"),A("e1")+2.2,.9): bird(t0)
for t0 in np.arange(A("f1")+1,A("g2")-1,2.3): bird(t0+.4*g.random())
for t0 in np.arange(A("g5"),T-1.5,1.9): bird(t0)
add(fx,A("g4")+2.7,piano(84,1.5),.16); add(fx,A("g4")+2.78,piano(91,1.5),.1)
v,_=sf.read("voice.wav"); v=np.pad(v,(0,max(0,N-len(v))))[:N]; env=np.sqrt(fftconvolve(v**2,np.ones(int(sr*.3))/int(sr*.3),'same').clip(0)); duck=1-.5*np.minimum(1,env/.05)
r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); on=env>.03; M=mus[:N]*duck; gain=10**((r(v[on])-19-r(M[on]))/20); print("music gain",round(gain,2)); 
o=v+M*gain+fx[:N]*.8; o[-int(sr*1.8):]*=np.linspace(1,0,int(sr*1.8)); o=np.tanh(o*1.5); sf.write("mix.wav",o/abs(o).max()*.9,sr)
quiet=~on; print("rms speech",round(r(o[on]),1),"music only",round(r(o[quiet]),1))
