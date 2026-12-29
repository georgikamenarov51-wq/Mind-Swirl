import pymunk, math, random, sys
from multiprocessing import Pool
R=420; HZ=240; T_OPEN=3.0; SEG=3
NAMES=['circle','triangle','square','pentagon','hexagon','star']
AREA=math.pi*56**2
def poly(n):
    r=math.sqrt(2*AREA/(n*math.sin(2*math.pi/n)))
    return [(r*math.sin(2*math.pi*i/n),-r*math.cos(2*math.pi*i/n)) for i in range(n)]
def star():
    k=.55; p=[(( 1 if i%2==0 else k)*math.sin(math.pi*i/5),-(1 if i%2==0 else k)*math.cos(math.pi*i/5)) for i in range(10)]
    a=abs(sum(p[i][0]*p[(i+1)%10][1]-p[(i+1)%10][0]*p[i][1] for i in range(10)))/2
    s=math.sqrt(AREA/a); return [(x*s,y*s) for x,y in p]
VERTS={'triangle':poly(3),'square':poly(4),'pentagon':poly(5),'hexagon':poly(6),'star':star()}
def capv(b,g,d,dt):
    pymunk.Body.update_velocity(b,g,d,dt)
    s=b.velocity.length
    if s>820: b.velocity=b.velocity*(820/s)
    elif 1<s<520: b.velocity=b.velocity*(520/s)
    if abs(b.angular_velocity)>9: b.angular_velocity=math.copysign(9,b.angular_velocity)
def gapdeg(out): return 24+5*out
def run(seed,record=False,tmax=90):
    rnd=random.Random(seed); sp=pymunk.Space(); sp.gravity=(0,0); sp.iterations=12
    ring=pymunk.Body(body_type=pymunk.Body.KINEMATIC); ring.angular_velocity=.75; sp.add(ring)
    segs={}
    for i in range(360//SEG):
        a=math.radians(i*SEG); b=math.radians((i+1)*SEG)
        s=pymunk.Segment(ring,((R+14)*math.cos(a),(R+14)*math.sin(a)),((R+14)*math.cos(b),(R+14)*math.sin(b)),14)
        s.elasticity=1.03; s.friction=.35; sp.add(s); segs[i]=s
    order=NAMES[:]; rnd.shuffle(order); B={}
    for k,n in enumerate(order):
        v=VERTS.get(n); m=1
        parts=[]
        if n=='circle': mom=pymunk.moment_for_circle(m,0,56); b=pymunk.Body(m,mom); parts=[pymunk.Circle(b,56)]
        else:
            mom=pymunk.moment_for_poly(m,v); b=pymunk.Body(m,mom)
            if n=='star':
                parts=[pymunk.Poly(b,[v[i] for i in (1,3,5,7,9)])]+[pymunk.Poly(b,[v[i-1],v[i],v[(i+1)%10]]) for i in range(0,10,2)]
            else: parts=[pymunk.Poly(b,v)]
        a=2*math.pi*k/6+rnd.uniform(-.1,.1)
        b.position=(235*math.cos(a),235*math.sin(a)); d=rnd.uniform(0,6.283); b.velocity=(420*math.cos(d),420*math.sin(d)); b.angular_velocity=rnd.uniform(-3,3)
        b.velocity_func=capv
        for s in parts: s.elasticity=1.0; s.friction=.35; s.filter=pymunk.ShapeFilter(group=k+1); s.nm=n
        sp.add(b,*parts); B[n]=(b,parts)
    out=[]; frames=[]; hits=[]; removed=set(); t=0; step=0
    if record:
        cur=[0]
        def post(arb,space,data):
            if arb.is_first_contact and arb.total_impulse.length>160:
                hits.append((cur[0],getattr(arb.shapes[0],'nm',None) or getattr(arb.shapes[1],'nm',None),getattr(arb.shapes[1],'nm',None) if getattr(arb.shapes[0],'nm',None) else None,arb.total_impulse.length))
        sp.on_collision(None,None,post_solve=post)
    def widen():
        g=gapdeg(len(out)); n=round(g/SEG); c=270//SEG
        for j in range(c-n//2,c-n//2+n):
            if j not in removed: removed.add(j); sp.remove(segs[j])
    while t<tmax and len(out)<5:
        if step==int(T_OPEN*HZ): widen()
        if record:
            cur[0]=t
            if step%8==0: frames.append((ring.angle,min(removed) if removed else None,len(removed),{n:(b.position.x,b.position.y,b.angle,b.velocity.x,b.velocity.y) for n,(b,_) in B.items()}))
        sp.step(1/HZ); step+=1; t=step/HZ
        for n in list(B):
            b,ps=B[n]
            if b.position.length>R+62:
                out.append((t,n,b.position.x,b.position.y,b.velocity.x,b.velocity.y,b.angle)); sp.remove(b,*ps); del B[n]
                if step>T_OPEN*HZ and len(out)<5: widen()
    if record:
        # let winner bounce on for the ending
        for _ in range(int(1.8*HZ)):
            if step%8==0: frames.append((ring.angle,min(removed),len(removed),{n:(b.position.x,b.position.y,b.angle,b.velocity.x,b.velocity.y) for n,(b,_) in B.items()}))
            cur[0]=t; sp.step(1/HZ); step+=1; t=step/HZ
            for n in B:   # winner is already decided; keep it inside
                b=B[n][0]
                if b.position.length>R-70:
                    u=b.position.normalized(); vn=b.velocity.dot(u)
                    if vn>0: b.velocity=b.velocity-2*vn*u
    return out,(list(B)[0] if len(B)==1 else None),frames,hits
def job(s):
    o,w,_,_=run(s); return s,[(round(x[0],2),x[1]) for x in o],w
if __name__=='__main__':
    import json,collections
    N=int(sys.argv[1])
    with Pool(2) as p: r=p.map(job,range(N),chunksize=10)
    json.dump(r,open('runs.json','w'))
    d=sorted(x[1][-1][0] for x in r if x[1]); print('dur pct',[d[int(len(d)*q)] for q in(.1,.25,.5,.75,.9)])
    print(collections.Counter(x[2] for x in r)); print('early out',sum(x[1][0][0]<3 for x in r if x[1]))
