"""Original music (new key, tempo and groove per event) + a note for every real collision. numpy only."""
import numpy as np, wave, math, subprocess
from draw import D,EV,LEN,IN,ST,IL,NAMES,PT,TOT,PTS,CHAMP
from collections import Counter
SR=48000; TOTAL=sum(LEN); L=int(TOTAL*SR); fx=np.zeros((L,2),np.float32); bed=np.zeros((L,2),np.float32); rng=np.random.default_rng(3)
def add(b,t,x,g=1,pan=0):
    i=int(t*SR)
    if i>=L or i<0: return
    x=x[:L-i]; b[i:i+len(x),0]+=x*g*math.sqrt((1-pan)/2); b[i:i+len(x),1]+=x*g*math.sqrt((1+pan)/2)
def T(d): return np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
from functools import lru_cache
@lru_cache(None)
def mar(m,d=.45): t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-9*t)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-30*t))*np.minimum(t/.002,1)*np.minimum((d-t)/.03,1)
@lru_cache(None)
def pluck(m,d=.35): t=T(d); f=hz(m); return sum(np.sin(2*np.pi*f*k*t)/k*np.exp(-(6+5*k)*t) for k in range(1,6))*np.minimum(t/.003,1)*np.minimum((d-t)/.03,1)
@lru_cache(None)
def bass(m,d): t=T(d); f=hz(m); return np.tanh(1.8*np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t))*np.exp(-2.5*t)*np.minimum(t/.005,1)*np.minimum((d-t)/.03,1)
@lru_cache(None)
def pad(ms,d): t=T(d); return sum(np.sin(2*np.pi*hz(m)*t+j)+.5*np.sin(2*np.pi*hz(m)*1.004*t) for j,m in enumerate(ms))/len(ms)*np.minimum(t/.25,1)*np.minimum((d-t)/.3,1)
t_=T(.25); KICK=np.sin(2*np.pi*(48*t_+60/28*(1-np.exp(-28*t_))))*np.exp(-14*t_)
t_=T(.05); HAT=np.diff(rng.normal(size=len(t_)),prepend=0)*np.exp(-90*t_)
t_=T(.18); SNR=(np.diff(rng.normal(size=len(t_)),prepend=0)*.5+.5*np.sin(2*np.pi*190*t_))*np.exp(-22*t_)
def sweep(d,up=True): t=T(d); n=np.convolve(rng.normal(size=len(t)),np.ones(8)/8,'same'); return n*((t/d)**2 if up else np.exp(-6*t))
def boom(g=1): t=T(1.1); n=np.convolve(rng.normal(size=len(t)),np.ones(14)/14,'same'); return n*np.exp(-5*t)*1.6+np.sin(2*np.pi*np.cumsum(120*np.exp(-6*t)+38)/SR)*np.exp(-4*t)
def pop(): t=T(.55); n=np.convolve(rng.normal(size=len(t)),np.ones(6)/6,'same'); return n*np.exp(-11*t)*.9+np.sin(2*np.pi*np.cumsum(700*np.exp(-5*t)+70)/SR)*np.exp(-6*t)
def slide(a,b,d): t=T(d); return np.sin(2*np.pi*np.cumsum(a*(b/a)**(t/d))/SR)*np.exp(-3*t/d)*np.minimum(t/.01,1)*np.minimum((d-t)/.03,1)
MAJ=[0,2,4,7,9]; MIN=[0,3,5,7,10]
# root, bpm, scale, chord roots, lead pattern (16 steps, scale degrees or None), kick steps, groove
N_=None
ST_=[dict(r=48,b=112,s=MAJ,ch=[0,9,5,7],q=[0,N_,2,N_,4,N_,3,2,N_,1,N_,2,4,N_,5,N_],k=[0,4,8,12]),
 dict(r=50,b=126,s=MAJ,ch=[0,5,9,7],q=[0,2,4,N_,2,4,5,N_,4,2,N_,1,2,N_,1,N_],k=[0,4,8,12]),
 dict(r=45,b=104,s=MIN,ch=[0,0,8,7],q=[0,N_,N_,3,N_,N_,2,N_,0,N_,N_,3,N_,4,2,N_],k=[0,3,8,11]),
 dict(r=53,b=96,s=MAJ,ch=[0,2,5,7],q=[N_,N_,4,N_,N_,2,N_,N_,N_,N_,5,N_,4,N_,2,N_],k=[0,6,8]),
 dict(r=47,b=132,s=MIN,ch=[0,8,3,10],q=[0,2,3,5,3,2,0,2,3,2,0,2,5,3,2,N_],k=[0,4,8,12]),
 dict(r=51,b=118,s=MAJ,ch=[0,9,2,7],q=[4,N_,2,4,N_,2,N_,1,0,N_,1,2,N_,4,N_,5],k=[0,5,8,13]),
 dict(r=43,b=122,s=MIN,ch=[0,1,0,10],q=[0,N_,0,2,N_,0,3,N_,0,N_,0,2,N_,1,N_,0],k=[0,4,8,10,12]),
 dict(r=45,b=140,s=MIN,ch=[0,8,5,7],q=[0,2,4,2,5,4,2,4,0,2,4,5,7,5,4,2],k=[0,4,8,12]),
 dict(r=48,b=116,s=MAJ,ch=[0,7,9,5],q=[0,N_,2,4,N_,5,N_,4,2,N_,4,N_,5,N_,7,N_],k=[0,4,8,12])]
def deg(s,d): return s[d%5]+12*(d//5)
at=0
for s,LN in enumerate(LEN):
    m=ST_[s]; st=60/m['b']/4; k=0; ev=1<=s<=7
    r=D[s-1] if ev else None; T0=at+IN if ev else at; Tend=T0+r['T'] if ev else at+LN
    outs=[e['t'] for e in r['ev'] if e['kind']=='out'] if ev else []
    while k*st<LN-.05:
        t=at+k*st; bar=k//16; q=k%16; root=m['r']+m['ch'][bar%4]; root-=12*(root>=52); pre=ev and t<T0; done=ev and t>=Tend
        hot=ev and (len([o for o in outs if T0+o<=t])>=4 or (s==5 and t>T0+PT-10) or (s==1 or s==4) and t>T0+.65*r['T']) and not done
        quiet=s==7 and not pre and not done and t<T0+6
        drums=not pre and not quiet and not(done and t>Tend+2.6)
        if q in m['k'] and (drums or q==0): add(bed,t,KICK,.6)
        if drums and q in(4,12): add(bed,t,SNR,.3)
        if drums and (k%2==0 or hot): add(bed,t,HAT,.1 if k%4 else .06,.3)
        if q in(0,6,10) : add(bed,t,bass(root-12 if root>43 else root,st*3.6),.34)
        if q==0:
            third=4 if (m['ch'][bar%4] in(0,5,7) and m['s'] is MAJ) or (m['s'] is MIN and m['ch'][bar%4] in(8,3,10,1)) else 3
            add(bed,t,pad((root+12,root+12+third,root+19),st*16),.13)
        d=m['q'][(k+(3 if bar%4==3 else 0))%16]
        if d is not None and not pre and not(bar%8<1 and ev): add(bed,t,(pluck if s in(0,2,4,7,8) else mar)(m['r']+24+deg(m['s'],d)-(12 if m['r']>50 else 0)),.17,-.3)
        if hot and k%2: add(bed,t,mar(m['r']+36+m['s'][k%5],.2),.12,.4)
        k+=1
    if s: add(fx,at-.35,sweep(.4),.5)
    root=m['r']+24
    if ev:
        for j in range(3): add(fx,at+.1+j*.09,mar(root+deg(m['s'],j*2)),.4)
        NOTE={n:root+deg(m['s'],j) for j,n in enumerate(NAMES)}; lt=-1
        for t,n,imp,ct in r['hits']:
            if t-lt<.04 or n is None or t>r['T']+.3: continue
            lt=t; g=min(.42,.08+imp/3800); add(fx,T0+t,mar(NOTE[n]+(12 if ct==3 else 0)),g,rng.uniform(-.4,.4))
            if ct==3: add(fx,T0+t,slide(260,620,.22),.22)
        for e in r['ev']:
            t=T0+e['t']; q=e['kind']
            if q=='go': add(fx,t,mar(root+12,.6),.6)
            elif q=='out':
                add(fx,t,boom() if s==6 else pop(),.85 if s==6 else .55)
                i=int(t*SR); d=int(.5*SR); bed[i:i+d]*=np.linspace(.2,1,len(bed[i:i+d]))[:,None]
            elif q=='shot': add(fx,t,boom(),.75); add(fx,t+.05,slide(900,300,.9),.1)
            elif q=='fin': [add(fx,t+j*.06,mar(root+deg(m['s'],j+3)),.38) for j in range(3)]
            elif q=='boost': add(fx,t,slide(300,900,.3),.2)
            elif q in('big','item'): [add(fx,t+j*.05,mar(root+12+deg(m['s'],j)),.3) for j in range(4 if q=='big' else 2)]
            elif q=='pass': add(fx,t,slide(500,760,.12),.28)
            elif q=='hop': add(fx,t,slide(280,430,.09),.05,rng.uniform(-.5,.5))
            elif q=='dash': add(fx,t,sweep(.14,False),.14)
            elif q=='crack': add(fx,t,sweep(.2,False),.15)
        if s==6:   # fuse ticks, faster and faster (from the real fuse)
            nx=0
            for i,(p,ex) in enumerate(r['frames']):
                if ex[0] and i/30>=nx: add(fx,T0+i/30,mar(96,.06),.2); nx=i/30+.12+.42*ex[1]
        if s==5:
            for j in range(3): add(fx,T0+PT-3+j,mar(root+12,.3),.55)
        for j,x in enumerate([0,2,3,5]): add(fx,Tend+.35+j*.09,mar(root+deg(m['s'],x)+0,1.2),.42)
        for j in range(6): add(fx,Tend+.6+.08*j,mar(root+12+deg(m['s'],5-j),.3),.2)
        b=T0+len(r['frames'])/30; [add(fx,b+.5+.1*j,mar(root+deg(m['s'],j),.2),.2) for j in range(8)]; add(fx,b+1.5,sweep(.6,False),.25)
    elif s==0:
        add(fx,0,boom(),.6); [add(fx,3.55+.16*j,mar(72+deg(MAJ,j),.5),.42) for j in range(6)]; [add(fx,8.5+.17*j,mar(60+deg(MAJ,j),.4),.4) for j in range(7)]; add(fx,8.4+1.8,mar(91,.9),.45); add(fx,12.2,sweep(.4,False),.4)
    else:
        for j in(2,1,0): add(fx,at+.2+.45*(2-j),mar(60+4*(2-j),.6),.5)
        [add(fx,at+1.6+.09*j,mar(72+deg(MAJ,j),1.2),.42) for j in range(6)]; [add(fx,at+6.9+.15*j,mar(72+deg(MAJ,5-j),.4),.35) for j in range(6)]; [add(fx,at+14.3+.25*j,mar(67+deg(MAJ,j),.5),.38) for j in range(7)]; [add(fx,at+20.5+.1*j,mar(72+deg(MAJ,j),.8),.38) for j in range(6)]
    at+=LN
at=0
for s,LN in enumerate(LEN):   # short music fades at every cut
    a,b=int(at*SR),min(L,int((at+LN)*SR)); n=int(.12*SR); bed[a:a+n]*=np.linspace(0,1,n)[:,None] if s else 1; bed[b-n:b]*=np.linspace(1,0,n)[:,None]; at+=LN
x=np.tanh((fx*.62+bed*.95)*.8); n=int(1.5*SR); x[-n:]*=np.linspace(1,0,n)[:,None]; x*=.85/abs(x).max()
w=wave.open('a.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close(); print(TOTAL)
