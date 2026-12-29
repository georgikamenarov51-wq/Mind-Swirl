"""The Shape Games: 7 events, all real physics (pymunk). Same area, weight and strength for every shape.
Nothing is steered towards a result. ev(seed,rec) -> dict(order,T,...)"""
import pymunk, math, random
from pymunk import Vec2d
NAMES=['circle','triangle','square','pentagon','hexagon','star']
AREA=math.pi*56**2; DT=1/30; SUB=4
def poly(n):
    r=math.sqrt(2*AREA/(n*math.sin(2*math.pi/n)))
    return [(r*math.sin(2*math.pi*i/n),-r*math.cos(2*math.pi*i/n)) for i in range(n)]
def star():
    k=.55; p=[((1 if i%2==0 else k)*math.sin(math.pi*i/5),-(1 if i%2==0 else k)*math.cos(math.pi*i/5)) for i in range(10)]
    a=abs(sum(p[i][0]*p[(i+1)%10][1]-p[(i+1)%10][0]*p[i][1] for i in range(10)))/2
    s=math.sqrt(AREA/a); return [(x*s,y*s) for x,y in p]
VERTS={'triangle':poly(3),'square':poly(4),'pentagon':poly(5),'hexagon':poly(6),'star':star()}
def mk(sp,n,s,pos,el=.5,fr=.55,a=0,add=True):
    v=[(x*s,y*s) for x,y in VERTS.get(n,[])]
    if n=='circle': b=pymunk.Body(1,pymunk.moment_for_circle(1,0,56*s)); ps=[pymunk.Circle(b,56*s)]
    else:
        b=pymunk.Body(1,pymunk.moment_for_poly(1,v))
        ps=[pymunk.Poly(b,[v[i] for i in(1,3,5,7,9)])]+[pymunk.Poly(b,[v[i-1],v[i],v[(i+1)%10]]) for i in range(0,10,2)] if n=='star' else [pymunk.Poly(b,v)]
    b.position=pos; b.angle=a; b.nm=n; b.ps=ps
    for q in ps: q.elasticity=el; q.friction=fr; q.collision_type=1; q.filter=pymunk.ShapeFilter(group=NAMES.index(n)+1); q.nm=n
    if add: sp.add(b,*ps)
    return b
def wall(sp,a,b,r=10,el=.6,fr=.55,body=None,ct=2):
    s=pymunk.Segment(body or sp.static_body,a,b,r); s.elasticity=el; s.friction=fr; s.collision_type=ct; sp.add(s); return s
def peg(sp,p,r,el=.6,ct=2):
    s=pymunk.Circle(sp.static_body,r,p); s.elasticity=el; s.friction=.4; s.collision_type=ct; sp.add(s); return s
def spin(sp,p,w,L,arms=2,r=12,el=.5):
    b=pymunk.Body(body_type=pymunk.Body.KINEMATIC); b.position=p; b.angular_velocity=w; sp.add(b)
    for k in range(arms):
        a=math.pi*k/arms; wall(sp,(-L*math.cos(a),-L*math.sin(a)),(L*math.cos(a),L*math.sin(a)),r,el,.4,b)
    return b
class G:
    def __init__(s,seed,rec,grav=1000,damp=1):
        s.rnd=random.Random(seed); s.sp=pymunk.Space(); s.sp.gravity=(0,grav); s.sp.damping=damp; s.sp.iterations=10
        s.rec=rec; s.t=0; s.frames=[]; s.hits=[]; s.ev=[]; s.B={}; s.out=[]
        if rec:
            def post(arb,space,data):
                L=arb.total_impulse.length
                if arb.is_first_contact and L>90: s.hits.append((s.t,getattr(arb.shapes[0],'nm',None) or getattr(arb.shapes[1],'nm',None),L,arb.shapes[1].collision_type if arb.shapes[0].collision_type==1 else arb.shapes[0].collision_type))
            s.sp.on_collision(None,None,post_solve=post)
    def step(s,extra=None):
        if s.rec: s.frames.append(({n:(b.position.x,b.position.y,b.angle,b.velocity.x,b.velocity.y) for n,b in s.B.items()},extra))
        for _ in range(SUB): s.sp.step(DT/SUB)
        s.t+=DT
    def say(s,kind,n,**k): s.ev.append(dict(t=s.t,kind=kind,n=n,**k))
    def kill(s,n,kind='out',**k):
        b=s.B.pop(n); s.sp.remove(b,*b.ps); s.out.append(n); s.say(kind,n,x=b.position.x,y=b.position.y,vx=b.velocity.x,vy=b.velocity.y,a=b.angle,**k)
    def cap(s,m,w=14):
        for b in s.B.values():
            v=b.velocity.length
            if v>m: b.velocity=b.velocity*(m/v)
            if abs(b.angular_velocity)>w: b.angular_velocity=math.copysign(w,b.angular_velocity)
    def unstick(s,lim=1.3):
        for n,b in s.B.items():
            b.st=0 if b.velocity.length>45 else getattr(b,'st',0)+DT
            if b.st>lim: b.st=0; b.velocity=(s.rnd.uniform(-260,260),-s.rnd.uniform(300,430)); b.angular_velocity=s.rnd.uniform(-6,6)
    def res(s,order,T,**k): return dict(order=order,T=T,frames=s.frames,hits=s.hits,ev=s.ev,**k)
POST=2.6
# ---------- 1 hill race ----------
def hill():
    P=[(-700,-420),(-300,-230)]; x=-300; y=-230; M=[]
    def go(L,sl,wob=0,wl=1,st=50):
        nonlocal x,y
        y0=y; x0=x
        for i in range(1,int(L/st)+1):
            u=i*st; P.append((x0+u,y0+sl*u+wob*(1-math.cos(2*math.pi*u/wl))/2*-1))
        x,y=P[-1]
    go(900,.52); go(1500,.50,32,300); M.append(('boost',x+100,300)); go(700,.52)
    go(200,-.10); y+=200; x+=60; P.append((x,y)); go(1000,.55)
    M.append(('mill',x+300)); go(900,.5); go(1500,.52,55,500)
    M.append(('boost',x+100,300)); go(700,.52); go(200,-.12); y+=260; x+=70; P.append((x,y)); go(1100,.6)
    M.append(('mill',x+300)); go(800,.5); go(1400,.5,20,200); M.append(('boost',x+100,300)); go(900,.55)
    M.append(('fin',x)); go(700,.12); go(500,-.1); go(200,-1.2)
    return P,M
HP,HM=hill(); FIN=[m[1] for m in HM if m[0]=='fin'][0]
def hy(x):
    for a,b in zip(HP,HP[1:]):
        if a[0]<=x<=b[0]: return a[1]+(b[1]-a[1])*(x-a[0])/max(1e-6,b[0]-a[0])
    return HP[-1][1]
MILL=[(m[1],hy(m[1])-215) for m in HM if m[0]=='mill']; BOOST=[(m[1],m[2]) for m in HM if m[0]=='boost']
def e_hill(seed,rec=False):
    g=G(seed,rec,1000); 
    for a,b in zip(HP,HP[1:]): wall(g.sp,a,b,8,.45,.6)
    wall(g.sp,(-700,-1400),(-700,-300))
    gate=wall(g.sp,(180,-900),(180,60)); mills=[spin(g.sp,p,-2.1,125,2) for p in MILL]
    od=NAMES[:]; g.rnd.shuffle(od)
    for k,n in enumerate(od): g.B[n]=mk(g.sp,n,.72,(-330+(k%3)*140,-430-(k//3)*130+(k%3)*30),.45,.55,g.rnd.uniform(0,6.28))
    for _ in range(45): g.step([0,0]); 
    t0=g.t; g.sp.remove(gate); fin=[]; lead=None; bo=set()
    g.say('go',None)
    while True:
        g.step([m.angle for m in mills]); g.cap(1000); g.unstick(1.0)
        for n,b in g.B.items():
            for i,(bx,bl) in enumerate(BOOST):
                if bx<b.position.x<bx+bl and (n,i) not in bo and b.position.y>hy(b.position.x)-90: bo.add((n,i)); b.velocity=b.velocity+Vec2d(420,60); g.say('boost',n)
            if n not in fin and b.position.x>FIN: fin.append(n); tf=g.t if len(fin)==1 else tf; g.say('fin',n,pl=len(fin))
        if len(fin)>=5 or (fin and g.t>tf+9) or g.t>75: break
    order=fin+sorted([n for n in NAMES if n not in fin],key=lambda n:-g.B[n].position.x); T=g.t
    if rec:
        while g.t<T+POST: g.step([m.angle for m in mills]); g.cap(1000)
    return g.res(order,T,t0=t0)
# ---------- 2 push ring ----------
def ring_r(t): return 450 if t<7 else max(60,450-9*(t-7))
def e_sumo(seed,rec=False):
    g=G(seed,rec,0,.22); od=NAMES[:]; g.rnd.shuffle(od)
    for k,n in enumerate(od):
        a=math.pi*k/3; b=g.B[n]=mk(g.sp,n,.92,(300*math.cos(a),300*math.sin(a)),.9,.5,g.rnd.uniform(0,6.28)); b.nx=.9+g.rnd.uniform(0,.5)
    while len(g.B)>1:
        R=ring_r(g.t); g.step(R)
        for n in sorted(g.B,key=lambda n:-g.B[n].position.length):
            if g.B[n].position.length>R+6 and len(g.B)>1: g.kill(n)
        for n,b in g.B.items():
            if g.t>=b.nx:
                b.nx=g.t+g.rnd.uniform(.45,1.0); p=b.position
                if p.length>R*.72 and g.rnd.random()<.75: d=-p
                else: q=min((o for m,o in g.B.items() if m!=n),key=lambda o:(o.position-p).length,default=None); d=(q.position-p) if q else -p
                d=d.normalized().rotated(g.rnd.gauss(0,.22)); b.velocity=b.velocity+d*g.rnd.uniform(330,640); b.angular_velocity+=g.rnd.uniform(-5,5); g.say('dash',n)
    T=g.t; R=ring_r(T)
    if rec:
        for b in g.B.values(): b.velocity=-b.position*1.1
        while g.t<T+POST: g.step(R)
    return g.res(list(g.B)+g.out[::-1],T)
# ---------- 3 cannon ----------
PADS=[(1900,2120),(3050,3270)]; SAND=(2450,2750)
def e_cannon(seed,rec=False):
    g=G(seed,rec,1000); sp=g.sp
    xs=sorted([-900,9000]+[v for p in PADS+[SAND] for v in p])
    for a,b in zip(xs,xs[1:]):
        pad=(a,b) in PADS; sd=(a,b)==SAND
        wall(sp,(a,20),(b,20),20,1.25 if pad else .05 if sd else .62,.3 if pad else 1.4 if sd else .8,ct=3 if pad else 4 if sd else 2)
    od=NAMES[:]; g.rnd.shuffle(od); shots=[]; sh=None
    def ctl():
        for b in g.B.values():
            if b.position.y>-95: b.angular_velocity*=.975; b.velocity=(b.velocity.x*.993,b.velocity.y)
            if SAND[0]<b.position.x<SAND[1] and b.position.y>-62: b.velocity=(b.velocity.x*.9,b.velocity.y); b.angular_velocity*=.9
        g.cap(2200,16)
    for k,n in enumerate(od):
        ang=math.radians(g.rnd.uniform(37,53)); pw=g.rnd.uniform(1420,1680); t1=g.t+.75; 
        while g.t<t1: g.step((n,ang,k,False)); ctl()
        b=mk(sp,n,.8,(150*math.cos(ang),-90-150*math.sin(ang)),.62,.7,g.rnd.uniform(0,6.28)); g.B[n]=b
        b.velocity=(pw*math.cos(ang),-pw*math.sin(ang)); b.angular_velocity=g.rnd.uniform(-9,9); g.say('shot',n); shots.append((g.t,n,ang)); ts=g.t
        while g.t-ts<4.6 and not(g.t-ts>2 and b.velocity.length<35): g.step((n,ang,k,True)); ctl()
    ts=g.t
    while g.t-ts<4 and max(b.velocity.length for b in g.B.values())>25: g.step((n,ang,5,True)); ctl()
    T=g.t; order=sorted(NAMES,key=lambda n:-g.B[n].position.x); dist={n:g.B[n].position.x/100 for n in NAMES}
    if rec:
        for b in g.B.values(): b.velocity=(0,b.velocity.y); b.angular_velocity=0
        while g.t<T+POST: g.step((n,ang,5,True)); ctl()
    return g.res(order,T,dist=dist,shots=shots,fo=od)
# ---------- 4 the drop ----------
DW=640; DF=8700
def drop_map():
    pegs=[];sp=[];ramps=[];bump=[]
    for r in range(8):
        for k in range(-3,4): 
            x=k*190+(95 if r%2 else 0)
            if abs(x)<DW-30: pegs.append((x,380+r*165,17))
    for r in range(3):
        for k in((-400,0,400) if r%2==0 else(-210,210)): sp.append((k,1980+r*330,2.2*(1 if (k>0)^(r%2>0) else -1),145))
    for r in range(4):
        y=2900+r*430; s=1 if r%2 else -1; ramps.append(((s*DW,y),(-s*(DW-280),y+270)) )
    for r in range(5):
        for k in((-420,0,420) if r%2==0 else(-210,210)): bump.append((k,4850+r*270,62))
    ramps+=[((-DW,6200),(-130,6620)),((DW,6200),(130,6620))]; sp.append((0,6840,3.0,170))
    for r in range(6):
        for k in range(-3,4):
            x=k*190+(95 if r%2 else 0)
            if abs(x)<DW-30 and not(r in(2,3) and abs(x)<200): pegs.append((x,7180+r*175,17))
    sp.append((0,7620,-2.4,150))
    return pegs,sp,ramps,bump
DM=drop_map()
def e_drop(seed,rec=False):
    g=G(seed,rec,900); s=g.sp; pegs,sps,ramps,bump=DM
    for x in(-DW-20,DW+20): wall(s,(x,-900),(x,DF+500),20,.5,.2)
    for x,y,r in pegs: peg(s,(x,y),r,.55)
    for x,y,r in bump: peg(s,(x,y),r,1.25,ct=3)
    for a,b in ramps: wall(s,a,b,11,.35,.3)
    S=[spin(s,(x,y),w,L) for x,y,w,L in sps]; wall(s,(-DW,DF+330),(DW,DF+330),20,.4,.8)
    gate=wall(s,(-DW,200),(DW,200),11,.3)
    od=NAMES[:]; g.rnd.shuffle(od)
    for k,n in enumerate(od): g.B[n]=mk(s,n,.72,(-500+200*k,60),.45,.4,g.rnd.uniform(0,6.28))
    for _ in range(36): g.step([0]*len(S))
    s.remove(gate); g.say('go',None); fin=[]; tf=0
    while True:
        g.step([b.angle for b in S]); g.cap(1000); g.unstick(.9)
        for n,b in g.B.items():
            if n not in fin and b.position.y>DF: fin.append(n); tf=tf or g.t; g.say('fin',n,pl=len(fin))
        if len(fin)>=5 or (fin and g.t>tf+9) or g.t>75: break
    order=fin+sorted([n for n in NAMES if n not in fin],key=lambda n:-g.B[n].position.y); T=g.t
    if rec:
        while g.t<T+POST: g.step([b.angle for b in S]); g.cap(1000)
    return g.res(order,T,t0=1.2)
# ---------- 5 paint war ----------
PW,PH=1480,800; CELL=10; PWALL=[((-370,-400),(-370,-120)),((370,120),(370,400)),((-120,0),(120,0))]; PT=33
import numpy as np
YY,XX=np.mgrid[0:PH//CELL,0:PW//CELL]; XX=XX*CELL-PW/2+CELL/2; YY=YY*CELL-PH/2+CELL/2
def hold(g,v0,v1):
    for b in g.B.values():
        v=b.velocity.length
        if v<1: b.velocity=(v0,0)
        elif v<v0: b.velocity=b.velocity*(v0/v)
        elif v>v1: b.velocity=b.velocity*(v1/v)
        if abs(b.angular_velocity)>8: b.angular_velocity=math.copysign(8,b.angular_velocity)
def room(sp,w,h,el=1):
    for a,b in(((-w/2-20,-h/2-20),(w/2+20,-h/2-20)),((w/2+20,-h/2-20),(w/2+20,h/2+20)),((w/2+20,h/2+20),(-w/2-20,h/2+20)),((-w/2-20,h/2+20),(-w/2-20,-h/2-20))): wall(sp,a,b,20,el,.4)
def e_paint(seed,rec=False):
    g=G(seed,rec,0); room(g.sp,PW,PH); 
    for a,b in PWALL: wall(g.sp,a,b,14,1,.4)
    od=NAMES[:]; g.rnd.shuffle(od); grid=np.full(XX.shape,-1,np.int8); big={}; item=None; ni=5.; cnt=[0]*6
    for k,n in enumerate(od):
        d=g.rnd.uniform(0,6.28); b=g.B[n]=mk(g.sp,n,.72,(-560+(k%3)*560,-230+(k//3)*460),1,.4,g.rnd.uniform(0,6.28)); b.velocity=(520*math.cos(d),520*math.sin(d)); b.angular_velocity=g.rnd.uniform(-4,4)
    while g.t<PT:
        sizes={n:(100 if big.get(n,-1)>g.t else 50) for n in NAMES}
        g.step((sizes,item,cnt)); hold(g,540,700)
        ks=list(g.B); g.rnd.shuffle(ks)
        for n in ks:
            p=g.B[n].position; r=sizes[n]; grid[(XX-p.x)**2+(YY-p.y)**2<r*r]=NAMES.index(n)
        cnt=np.bincount(grid.ravel()+1,minlength=7)[1:].tolist()
        if item is None and g.t>=ni and g.t<PT-4: item=(g.rnd.uniform(-650,650),g.rnd.uniform(-330,330)); g.say('item',None)
        if item:
            n=min(g.B,key=lambda n:(g.B[n].position-item).length)
            if (g.B[n].position-item).length<88: big[n]=g.t+5; item=None; ni=g.t+3.5; g.say('big',n)
    order=sorted(NAMES,key=lambda n:-cnt[NAMES.index(n)]); T=g.t
    if rec:
        while g.t<T+POST:
            for b in g.B.values(): b.velocity*=.8; b.angular_velocity*=.8
            g.step(({n:0 for n in NAMES},None,cnt))
    return g.res(order,T,share={n:cnt[NAMES.index(n)]/grid.size for n in NAMES})
# ---------- 6 hot bomb ----------
BW,BH=1380,780; BUMP=[(-420,0,58),(420,0,58)]
def e_bomb(seed,rec=False):
    g=G(seed,rec,0); room(g.sp,BW,BH); bar=spin(g.sp,(0,0),1.3,190,1,16,1)
    for x,y,r in BUMP: peg(g.sp,(x,y),r,1.15,3)
    od=NAMES[:]; g.rnd.shuffle(od); st=dict(h=None,cd=0,fuse=0,f0=1)
    for k,n in enumerate(od):
        d=g.rnd.uniform(0,6.28); b=g.B[n]=mk(g.sp,n,.88,(-520+(k%3)*520,-260+(k//3)*520),1,.4,g.rnd.uniform(0,6.28)); b.velocity=(500*math.cos(d),500*math.sin(d)); b.angular_velocity=g.rnd.uniform(-4,4)
    def beg(arb,sp,data):
        a,b=arb.shapes[0].nm,arb.shapes[1].nm
        if st['h'] in(a,b) and g.t>st['cd']: st['h']=b if st['h']==a else a; st['cd']=g.t+.35; g.say('pass',st['h'])
    g.sp.on_collision(1,1,begin=beg); nb=1.5; k=0
    while len(g.B)>1:
        if st['h'] is None and g.t>=nb: st['h']=g.rnd.choice(sorted(g.B)); st['f0']=g.rnd.uniform(4.6,7.2); st['fuse']=st['f0']; st['cd']=g.t+.3; g.say('bomb',st['h'])
        g.step((st['h'],st['fuse']/st['f0'],bar.angle)); hold(g,600+35*k,800+35*k)
        if st['h']:
            st['fuse']-=DT
            if st['fuse']<=0:
                p=g.B[st['h']].position; g.kill(st['h']); st['h']=None; nb=g.t+1.0; k+=1
                for b in g.B.values():
                    d=b.position-p; b.velocity=b.velocity+d.normalized()*(120000/max(150,d.length))
    T=g.t
    if rec:
        while g.t<T+POST: g.step((None,1,bar.angle)); hold(g,300,500)
    return g.res(list(g.B)+g.out[::-1],T)
# ---------- 7 lava tower ----------
def tower():
    r=random.Random(77); L=[]
    for k in range(120):
        y=-k*150; m=r.choice([2,3,3]) if k else 1
        if k==0: L.append((0,y,1500,0)); continue
        for i in range(m):
            w=r.uniform(170,300)*(1 if k<40 else .85); c=-750+1500*(i+.5)/m+r.uniform(-90,90); L.append((c,y,w,1 if k>5 and r.random()<.3 else 0))
    return L
TW=tower()
def lava(t): return 1000-150*t-2.3*t*t
def e_lava(seed,rec=False):
    g=G(seed,rec,1500); sp=g.sp; pl={}
    for x in(-790,790): wall(sp,(x,900),(x,-18500),30,.6,.2)
    for i,(x,y,w,c) in enumerate(TW):
        q=wall(sp,(x-w/2+9,y+9),(x+w/2-9,y+9),9,.05,.9,ct=7); q.i=i; pl[i]=q
    crack={}; gone=set()
    def pre(arb,space,data):
        a,b=arb.shapes; 
        if a.collision_type==7: a,b=b,a
        bd=a.body; y=TW[b.i][1]
        if bd.velocity.y<-20 or max(q.bb.top for q in bd.ps)>y+22: arb.process_collision=False; return
        bd.gr=g.t; bd.on=b.i
        if TW[b.i][3] and b.i not in crack: crack[b.i]=g.t+1.1
    sp.on_collision(1,7,pre_solve=pre)
    od=NAMES[:]; g.rnd.shuffle(od)
    for k,n in enumerate(od): b=g.B[n]=mk(sp,n,.92,(-600+240*k,-70),.25,.8,0); b.gr=-9; b.nx=1.2+g.rnd.uniform(0,.3); b.on=0
    while len(g.B)>1:
        ly=lava(g.t); g.step((ly,frozenset(gone),{i:v for i,v in crack.items() if i not in gone} if rec else None)); g.cap(1500,9)
        for n in sorted(g.B,key=lambda n:-g.B[n].position.y):
            if g.B[n].position.y>ly and len(g.B)>1: g.kill(n)
        for i,t in crack.items():
            if g.t>t and i not in gone: gone.add(i); sp.remove(pl[i]); g.say('crack',None,x=TW[i][0],y=TW[i][1])
        for n,b in g.B.items():
            if g.t-b.gr<.08 and g.t>=b.nx:
                p=b.position; by=TW[b.on][1]; best=None; bs=-1e9
                for i in range(max(0,b.on-6),min(len(TW),b.on+14)):
                    x,y,w,c=TW[i]; dy=by-y
                    if i in gone or not 100<dy<330: continue
                    tx=min(max(p.x,x-w*.3),x+w*.3); 
                    if abs(tx-p.x)>620: continue
                    q=dy-.25*abs(tx-p.x)+g.rnd.uniform(0,220)
                    if q>bs: bs=q; best=(tx,dy)
                if best:
                    tx,dy=best; h=dy+75; vy=math.sqrt(2*1500*h); tf=vy/1500+math.sqrt(2*75/1500); vx=(tx-p.x)/tf
                    b.velocity=(vx*g.rnd.gauss(1,.09)+g.rnd.gauss(0,35),-vy*g.rnd.gauss(1,.02)); b.angular_velocity=g.rnd.uniform(-4,4); b.nx=g.t+.35+g.rnd.uniform(.25,.7); g.say('hop',n)
    T=g.t; ly=lava(T)
    if rec:
        for b in g.B.values(): b.velocity=(0,min(0,b.velocity.y))
        w=g.B[next(iter(g.B))]
        while g.t<T+POST:
            g.step((ly,frozenset(gone),{}))   # lava stops; the result is already decided
            if w.position.y>ly-70: w.velocity=(0,-350)
    return g.res(list(g.B)+g.out[::-1],T)
EV=[('Hill race','First over the line',1,e_hill),('Push ring','Last one on the plate',1,e_sumo),('Cannon','Land the furthest',1,e_cannon),('The drop','First to the bottom',2,e_drop),('Paint war','Cover the most floor',2,e_paint),('Hot bomb','Do not hold it',2,e_bomb),('Lava tower','Climb or melt',3,e_lava)]
PTS=[5,4,3,2,1,0]
def games(seed):
    tot={n:0 for n in NAMES}; hist=[]; Ts=[]; fin=None
    for k,(a,b,m,f) in enumerate(EV):
        r=f(seed*10+k); Ts.append(round(r['T'],1)); hist.append(r['order']); fin=r['order']
        for i,n in enumerate(r['order']): tot[n]+=PTS[i]*m
    rank=sorted(NAMES,key=lambda n:(-tot[n],fin.index(n)))   # a tie goes to the better place in the final
    return dict(seed=seed,orders=hist,T=Ts,tot=tot,rank=rank)
