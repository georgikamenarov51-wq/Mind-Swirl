import skia, math, sys, os, random, subprocess, pickle, json, collections
from sims import *
W,H=1920,1080; FPS=30
rgb=skia.Color
INK=rgb(32,27,45); PAPER=rgb(247,236,214); INSIDE=rgb(255,250,238); RED=rgb(226,58,52); GOLD=rgb(255,200,40); WHITE=skia.ColorWHITE
COL=dict(circle=(242,100,48),triangle=(36,123,190),square=(240,178,20),pentagon=(46,158,107),hexagon=(140,86,190),star=(232,84,140))
C={k:rgb(*v) for k,v in COL.items()}
f=lambda q: subprocess.check_output(['fc-match','-f','%{file}',q]).decode()
AB=skia.Typeface.MakeFromFile(f('Archivo Black')); PO=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf')
SEED=int(open('seed.txt').read()) if os.path.exists('seed.txt') else 1
def load():
    p=f'data{SEED}.pkl'
    if not os.path.exists(p): pickle.dump([e[3](SEED*10+k,True) for k,e in enumerate(EV)],open(p,'wb'))
    return pickle.load(open(p,'rb'))
D=load()
def P(c,style='f',w=0,a=255):
    p=skia.Paint(AntiAlias=True,Color=c); p.setAlpha(int(max(0,min(255,a))))
    if style=='s': p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def text(c,s,x,y,size,col=INK,face=AB,align='c',a=255,out=None):
    ft=skia.Font(face,size); w=ft.measureText(s); x0=x-(w/2 if align=='c' else w if align=='r' else 0)
    if out is None and col in C.values(): out=INK
    if out is not None: c.drawString(s,x0,y,ft,P(out,'s',size*.1,a))
    c.drawString(s,x0,y,ft,P(col,a=a)); return w
def tw(s,size,face=AB): return skia.Font(face,size).measureText(s)
def path(n):
    p=skia.Path()
    if n=='circle': p.addCircle(0,0,56)
    else: p.addPoly([skia.Point(*v) for v in VERTS[n]],True)
    return p
PATH={n:path(n) for n in NAMES}
CROWN=skia.Path(); CROWN.addPoly([skia.Point(*v) for v in((-34,0),(-40,-42),(-18,-20),(0,-52),(18,-20),(40,-42),(34,0))],True)
def crown(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); c.drawPath(CROWN,P(GOLD)); c.drawPath(CROWN,P(INK,'s',7)); c.restore()
def shape(c,n,x,y,ang=None,s=1,look=(0,0),mood='ok',a=255,grey=False,cr=False):
    icon=ang is None; ang=ang or 0
    c.save(); c.translate(x,y); c.scale(s,s); c.save(); c.rotate(math.degrees(ang)+(45 if n=='square' and icon else 0))
    c.drawPath(PATH[n],P(rgb(205,196,180) if grey else C[n],a=a)); c.drawPath(PATH[n],P(INK,'s',7,90 if grey else a)); c.restore()
    if not grey:
        L=math.hypot(*look) or 1; k=min(L/300,1)*6; dx,dy=look[0]/L*k,look[1]/L*k
        for e in(-15,15):
            r=13 if mood!='scared' else 16
            c.drawCircle(e,-6,r,P(WHITE)); c.drawCircle(e,-6,r,P(INK,'s',3.5)); c.drawCircle(e+dx,-6+dy,6 if mood!='scared' else 4.5,P(INK))
        if mood=='scared': c.drawOval(skia.Rect.MakeXYWH(-6,14,12,15),P(INK))
        else:
            q=skia.Path(); q.moveTo(-10,15); q.quadTo(0,26 if mood=='ok' else 36,10,15)
            if mood=='win': q.close(); c.drawPath(q,P(INK))
            else: c.drawPath(q,P(INK,'s',4.5))
    if cr: crown(c,0,-50,1)
    c.restore()
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def back(x): x=max(0,min(1,x)); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def box(c,x,y,w,h,col=INSIDE,r=26,lw=7,a=255):
    q=skia.Rect.MakeXYWH(x,y,w,h); c.drawRoundRect(q,r,r,P(col,a=a)); 
    if lw: c.drawRoundRect(q,r,r,P(INK,'s',lw,a))
def pop(c,x,y,z): c.translate(x,y); c.scale(z,z)
rnd=random.Random(5)
SH={n:[(rnd.uniform(-3.1,3.1),rnd.uniform(200,620),rnd.uniform(8,24),rnd.uniform(-9,9)) for _ in range(18)] for n in NAMES}
CONF=[(rnd.uniform(0,W),rnd.uniform(-900,-20),rnd.uniform(420,820),rnd.choice(NAMES),rnd.uniform(-6,6)) for _ in range(110)]
def confetti(c,dt):
    for x,y,v,n,w in CONF:
        yy=y+v*dt
        if yy<-20 or yy>H+20: continue
        c.save(); c.translate(x+30*math.sin(dt*3+x),yy); c.rotate(dt*w*57); c.drawRect(skia.Rect.MakeXYWH(-11,-7,22,14),P(C[n])); c.restore()
PL=['1st','2nd','3rd','4th','5th','6th']
CAP=str.capitalize
# ---- totals before / after each event ----
TOT=[{n:0 for n in NAMES}]
for k,r in enumerate(D): TOT.append({n:TOT[-1][n]+PTS[r['order'].index(n)]*EV[k][2] for n in NAMES})
def ranking(k):   # after k events
    o=D[k-1]['order'] if k else NAMES
    return sorted(NAMES,key=lambda n:(-TOT[k][n],o.index(n)))
LEAD=[None]+[ranking(k)[0] for k in range(1,8)]
CHAMP=LEAD[7]
# ---- live ranks ----
def liverank(k,i):
    r=D[k]; i=min(i,len(r['frames'])-1); pos,ex=r['frames'][i]; t=i/30+1e-4; val={}
    if t>=r['T']-1e-6: base=r['order']
    else: base=None
    if k in(0,3):
        fin=[e['n'] for e in r['ev'] if e['kind']=='fin' and e['t']<=t]; ax,L=(0,FIN) if k==0 else(1,DF)
        o=fin+sorted([n for n in NAMES if n not in fin],key=lambda n:-pos[n][ax])
        for n in NAMES: val[n]='done' if n in fin else f'{max(0,min(99,int(100*pos[n][ax]/L)))}%'
    elif k in(1,5):
        dead=[e['n'] for e in r['ev'] if e['kind']=='out' and e['t']<=t]; o=[n for n in ranking(k) if n not in dead]+dead[::-1]
        for n in NAMES: val[n]='out' if n in dead else 'in'
    elif k==2:
        o=sorted(NAMES,key=lambda n:-(pos[n][0] if n in pos else -99-r['fo'].index(n)))
        for n in NAMES: val[n]=f'{pos[n][0]/100:.1f} m' if n in pos else 'waits'
    elif k==4:
        cn=ex[2]; o=sorted(NAMES,key=lambda n:-cn[NAMES.index(n)]); g=PW*PH/CELL**2
        for n in NAMES: val[n]=f'{100*cn[NAMES.index(n)]/g:.1f}%'
    else:
        dead=[e['n'] for e in r['ev'] if e['kind']=='out' and e['t']<=t]; o=sorted([n for n in NAMES if n not in dead],key=lambda n:pos[n][1])+dead[::-1]
        for n in NAMES: val[n]='out' if n in dead else f'{max(0,-pos[n][1]/100):.0f} m'
    return base or o,val
RK=[[liverank(k,i)[0] for i in range(len(D[k]['frames']))] for k in range(7)]
# ---- captions ----
def captions(k):
    r=D[k]; L=[]; n0=lambda n:CAP(n)
    for e in r['ev']:
        q=e['kind']; n=e['n']; t=e['t']
        if q=='go': L.append((t,'Go!',RED,1.2,3))
        if q=='fin': L.append((t,f"{n0(n)} is {PL[e['pl']-1]}",C[n],1.5,3))
        if q=='out': L.append((t,f"{n0(n)} "+{1:'falls off',5:'goes boom',6:'melts'}[k],C[n],1.7,3))
        if q=='big': L.append((t,f"{n0(n)} grabs the big brush",C[n],1.8,3))
        if q=='bomb': L.append((t,f"{n0(n)} gets the bomb",C[n],1.4,2))
        if q=='shot': L.append((t-.7,f"{n0(n)} is loaded",C[n],1.2,2))
    if k==0:
        for j,(mx,_) in enumerate(MILL):
            for i,(p,_) in enumerate(r['frames']):
                if max(v[0] for v in p.values())>mx-700: L.append((i/30,'Windmill ahead',INK,1.6,2)); break
    if k==1: L+= [(1.0,'Push the others off',INK,1.8,1),(7,'The plate is shrinking',RED,2.2,2)]
    if k==2:
        fo=r['fo']; ts=[s[0] for s in r['shots']]
        for j,(t,n,_) in enumerate(r['shots']):
            t2=(ts[j+1]-.75 if j<5 else r['T']-.4)-.95; p=r['frames'][min(len(r['frames'])-1,int((t2+.6)*30))][0][n][0]/100
            L.append((t2,f'{n0(n)}: {p:.1f} m',C[n],1.4,3))
    if k==4: L+= [(1,'Touch it, own it',INK,1.8,1),(PT-10,'10 seconds left',RED,1.8,3)]+[(PT-3+j,str(3-j),RED,.9,4) for j in range(3)]
    if k==6: L+= [(1.2,'Jump! The lava is rising',RED,2,3),(15,'The lava gets faster and faster',RED,2.2,2)]
    if k in(0,3,4,6):   # lead changes that last
        hold=None; last=-9
        for i in range(60,int(r['T']*30)-15):
            a=RK[k][i][0]
            if hold and a!=hold and all(RK[k][min(i+j,len(RK[k])-1)][0]==a for j in range(18)):
                if i/30-last>3.2 and not(k in(0,3) and any(e['kind']=='fin' and e['t']<i/30 for e in r['ev'])): L.append((i/30,f'{n0(a)} takes the lead',C[a],1.6,1)); last=i/30
                hold=a
            hold=hold or a
    if k in(1,5,6):
        t=[e['t'] for e in r['ev'] if e['kind']=='out'][3]; L.append((t+1.75,'Final two',RED,1.6,3))
    return [x for x in L if x[0]<r['T']-.3 or x[4]==3 and 'is' in x[1]]
CP=[captions(k) for k in range(7)]
def caption(c,k,t,cx):
    a=[x for x in CP[k] if x[0]<=t<x[0]+x[3]]
    if not a: return
    x=max(a,key=lambda x:(x[4],x[0])); dt=t-x[0]; z=back(dt/.22)*(1-ease((dt-x[3]+.15)/.15)*.999); s=66; w=tw(x[1],s)+90
    c.save(); pop(c,cx,975,max(z,.01)); box(c,-w/2,-58,w,112,r=56); text(c,x[1],0,20,s,x[2]); c.restore()
# ---- cameras (smoothed once) ----
def cams(k):
    r=D[k]; out=[]; cur=None; shot=None
    for i,(p,ex) in enumerate(r['frames']):
        t=i/30; g=.09
        if k==0:
            fin=[e['n'] for e in r['ev'] if e['kind']=='fin' and e['t']<=t]; xs=sorted((v[0] for n,v in p.items()),reverse=True)
            lead=xs[len(fin)] if 0<len(fin)<6 else xs[0]; lead=xs[min(1,5)]*.5+lead*.5 if not fin else lead
            sp=xs[0]-xs[3]; z=max(.6,min(.92,1150/(sp+750))); x=min(lead-180,FIN+100); tg=(x,hy(x)-60,z)
        elif k==3:
            fin=[e['n'] for e in r['ev'] if e['kind']=='fin' and e['t']<=t]; ys=sorted((v[1] for v in p.values()),reverse=True)
            y=ys[0]*.6+ys[2]*.4 if not fin else DF-150; tg=(0,max(280,min(DF-150,y+40)),.76)
        elif k==6:
            ys=sorted(v[1] for v in p.values()); top=ys[0]; low=min(ex[0]+90,ys[-1]+520); z=max(.64,min(.8,980/(low-top+300))); vh=1080/z; tg=(0,min(-230,max((top+low)/2-40,low-vh*.5)),z)
        elif k==2:
            n,a,j,fl=ex
            if fl and t<r['T']: shot=n
            x=max(700,p[n][0]) if fl else 700; z=.62 if fl else .8
            if fl and p[n][1]>-150 and p[n][0]>1200: z=.8
            if t>=r['T']-.3: xs=[v[0] for v in p.values()]; x=(max(xs)+min(xs))/2; z=min(.7,1350/(max(xs)-min(xs)+300))
            tg=(x,0,z); g=.13
        else: tg=(0,0,1)
        cur=tg if cur is None else tuple(a+(b-a)*(g if j<2 else .05) for j,(a,b) in enumerate(zip(cur,tg))); out.append(cur)
    return out
CAM=[cams(k) for k in range(7)]
BG=[rgb(196,228,240),rgb(74,62,118),rgb(252,216,184),rgb(26,78,92),PAPER,rgb(126,40,52),rgb(52,34,56)]
CX,CY=830,560
hp=skia.Path(); hp.moveTo(-3500,HP[0][1])
for x,y in HP: hp.lineTo(x,y)
hp.lineTo(HP[-1][0]+2000,HP[-1][1]-600); hp.lineTo(HP[-1][0]+2000,9500); hp.lineTo(-3500,9500); hp.close()
hl=skia.Path(); hl.moveTo(*HP[0]); [hl.lineTo(*q) for q in HP[1:]]
TRE=[(x,rnd.uniform(.7,1.3)) for x in range(-600,14000,430)]
def checker(c,x,y,w,h,sz=30):
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,w,h)); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),P(WHITE))
    for a in range(int(w/sz)+1):
        for b in range(int(h/sz)+1):
            if (a+b)%2: c.drawRect(skia.Rect.MakeXYWH(x+a*sz,y+b*sz,sz,sz),P(INK))
    c.restore()
def bar(c,x,y,ang,L,arms,r,col=RED):
    c.save(); c.translate(x,y); c.rotate(math.degrees(ang))
    for k in range(arms):
        c.save(); c.rotate(180*k/arms); c.drawLine(-L,0,L,0,P(INK,'s',2*r+12)); c.drawLine(-L,0,L,0,P(col,'s',2*r)); c.restore()
    c.drawCircle(0,0,r+10,P(PAPER)); c.drawCircle(0,0,r+10,P(INK,'s',6)); c.restore()
def ink_line(c,a,b,w,col): c.drawLine(*a,*b,P(INK,'s',w+12)); c.drawLine(*a,*b,P(col,'s',w))
PS=skia.Surface(PW,PH); pst=[-1]
def paint_to(i):
    c=PS.getCanvas()
    if i<pst[0]: pst[0]=-1
    if pst[0]<0: c.clear(INSIDE); 
    for j in range(pst[0]+1,i+1):
        pos,ex=D[4]['frames'][j]
        for n in NAMES:
            r=ex[0][n]
            if r: c.drawCircle(pos[n][0]+PW/2,pos[n][1]+PH/2,r,P(rgb(*[int(v+(255-v)*.28) for v in COL[n]])))
    pst[0]=i
def grid_bg(c,k,cx,cy,z):
    # slow parallax dots so that camera motion can be felt
    col={0:rgb(214,238,246),1:rgb(88,75,136),2:rgb(255,228,204),3:rgb(34,92,107),4:rgb(238,224,196),5:rgb(142,50,62),6:rgb(66,44,68)}[k]
    s=150; ox=(-cx*.35*z)%s; oy=(-cy*.35*z)%s
    for a in range(-1,14):
        for b in range(-1,9): c.drawCircle(ox+a*s+(75 if b%2 else 0),oy+b*s,16,P(col))
def world(c,k,i,cam=None,alpha=1,popin=None,hud=True,crowns=True):
    r=D[k]; i=max(0,min(i,len(r['frames'])-1)); pos,ex=r['frames'][i]; t=i/30+1e-4; T=r['T']; x0,y0,z=cam or CAM[k][i]
    c.clear(BG[k]); grid_bg(c,k,x0,y0,z)
    sx=sy=0
    if k==5:
        for e in r['ev']:
            if e['kind']=='out' and 0<=t-e['t']<.45: q=(1-(t-e['t'])/.45)*22; sx,sy=q*math.sin(t*90),q*math.cos(t*77)
    c.save(); c.translate(CX+sx,CY+sy); c.scale(z,z)
    if k==2: c.translate(-x0,300/z)
    else: c.translate(-x0,-y0)
    lo,hi=x0-1500/z,x0+1500/z; s=[.72,.92,.8,.72,.72,.88,.92][k]; mood={}
    if k==0:
        for x,q in TRE:
            if lo<x<hi and x>200:
                y=hy(x)+10; c.drawRect(skia.Rect.MakeXYWH(x-10,y-110*q,20,110*q),P(rgb(150,110,80),a=150)); c.drawCircle(x,y-170*q,80*q,P(rgb(150,200,160),a=170))
        c.drawPath(hp,P(rgb(122,184,112))); c.drawPath(hl,P(INK,'s',26)); c.drawPath(hl,P(rgb(88,150,86),'s',14))
        for bx,L in BOOST:
            if lo<bx<hi:
                for q in range(6):
                    x=bx+q*L/6+20; a=math.degrees(math.atan2(hy(x+20)-hy(x),20)); c.save(); c.translate(x,hy(x)-6); c.rotate(a); pp=skia.Path(); pp.addPoly([skia.Point(-14,-20),skia.Point(20,0),skia.Point(-14,20)],True)
                    c.drawPath(pp,P(GOLD if (i//4+q)%3 else WHITE)); c.drawPath(pp,P(INK,'s',5)); c.restore()
        for j,(x,y) in enumerate(MILL): c.drawLine(x,y,x,hy(x),P(rgb(110,80,60),'s',22)) if lo<x<hi else 0; bar(c,x,y,ex[j],125,2,12)
        y=hy(FIN); checker(c,FIN-15,y-420,30,420,15); c.drawRect(skia.Rect.MakeXYWH(FIN-15,y-420,30,420),P(INK,'s',6)); box(c,FIN-150,y-520,300,110,RED); text(c,'FINISH',FIN,y-442,64,WHITE)
        if t<r['t0']: ink_line(c,(180,-300),(180,hy(180)),16,RED)
    elif k==1:
        R=ex; c.drawCircle(0,26,R+8,P(INK,a=110)); c.drawCircle(0,0,R+10,P(INSIDE)); c.drawCircle(0,0,R+4,P(RED if t>6.5 and int(t*4)%2 else rgb(230,214,180),'s',18)); c.drawCircle(0,0,R+14,P(INK,'s',7))
        for q in(.33,.66): c.drawCircle(0,0,R*q,P(rgb(236,222,192),'s',6))
        for e in r['ev']:
            if e['kind']=='out' and 0<=t-e['t']<.8:
                q=(t-e['t'])/.8; shape(c,e['n'],e['x']+e['vx']*.35*q,e['y']+e['vy']*.35*q,e['a']+q*5,s*(1-q)+.01,mood='scared')
    elif k==2:
        c.drawRect(skia.Rect.MakeLTRB(lo-600,0,hi+600,1400),P(rgb(222,160,96))); c.drawRect(skia.Rect.MakeLTRB(SAND[0],0,SAND[1],60),P(rgb(250,222,150))); c.drawLine(lo-600,0,hi+600,0,P(INK,'s',9))
        for m in range(max(0,int(lo//500)*5),int(hi//100)+5,5):
            if m: c.drawLine(m*100,0,m*100,26,P(INK,'s',7)); text(c,f'{m} m',m*100,92,56,PAPER,out=INK)
        for a,b in PADS: ink_line(c,(a+12,2),(b-12,2),26,RED); text(c,'BOUNCE',(a+b)/2,170,44,INK)
        text(c,'SAND',sum(SAND)/2,170,44,INK)
        for tt,n,_ in r['shots']:   # flags on resting places
            if n in pos and (n!=ex[0] or t>=T-.6): x=pos[n][0]; y=pos[n][1]-58; c.drawLine(x,y,x,y-92,P(INK,'s',7)); q=skia.Path(); q.addPoly([skia.Point(x,y-92),skia.Point(x+58,y-72),skia.Point(x,y-50)],True); c.drawPath(q,P(C[n])); c.drawPath(q,P(INK,'s',6))
        n,an,j,fl=ex; last=[a for a in r['shots'] if a[0]<=t]; rec=max(0,1-(t-last[-1][0])/.25)*40 if last else 0
        for q,m in enumerate(r['fo'][j+(1 if fl else 0):][1 if not fl else 0:]): shape(c,m,-160-q*105,-52,None,.72,look=(300,0))
        c.save(); c.translate(0,-90); c.rotate(-math.degrees(an)); box(c,-90-rec,-62,250,124,rgb(70,64,90),30,9); box(c,130-rec,-72,44,144,RED,12,9); c.restore()
        if not fl: shape(c,n,150*math.cos(an),-90-150*math.sin(an),None,.8*ease(t%99 if j==0 else 1),mood='scared')
        c.drawCircle(-20,-40,56,P(rgb(150,110,80))); c.drawCircle(-20,-40,56,P(INK,'s',9)); c.drawCircle(-20,-40,14,P(INK))
        if last and t-last[-1][0]<.5:
            q=(t-last[-1][0])/.5; a=last[-1][2]
            for w in range(7): d=170+q*(140+30*w); b=-a+(w-3)*.13; c.drawCircle(d*math.cos(b),-90+d*math.sin(b),46*(1-q)+4,P(WHITE,a=230*(1-q)))
    elif k==3:
        c.drawRect(skia.Rect.MakeLTRB(-DW,-900,DW,DF+350),P(rgb(40,104,120)))
        for x in(-DW-20,DW+20): ink_line(c,(x,max(-900,y0-1200)),(x,min(DF+500,y0+1200)),40,rgb(230,200,140))
        yl,yh=y0-900,y0+900; pegs,sps,ramps,bump=DM
        checker(c,-DW,DF,2*DW,60); 
        c.drawRect(skia.Rect.MakeLTRB(-DW,DF+310,DW,DF+900),P(rgb(230,200,140))); c.drawLine(-DW,DF+310,DW,DF+310,P(INK,'s',9))
        for x,y,q in pegs:
            if yl<y<yh: c.drawCircle(x,y,q,P(PAPER)); c.drawCircle(x,y,q,P(INK,'s',6))
        for j,(x,y,q) in enumerate(bump):
            if yl<y<yh:
                hit=any(0<=t-h[0]<.15 and h[3]==3 and h[1] in pos and math.hypot(pos[h[1]][0]-x,pos[h[1]][1]-y)<150 for h in r['hits']); c.drawCircle(x,y,q+(8 if hit else 0),P(GOLD if hit else rgb(236,130,96))); c.drawCircle(x,y,q+(8 if hit else 0),P(INK,'s',9)); c.drawCircle(x,y,q*.45,P(PAPER))
        for a,b in ramps:
            if yl<a[1]<yh: ink_line(c,a,b,22,rgb(230,200,140))
        for j,(x,y,w,L) in enumerate(sps):
            if yl-200<y<yh+200: bar(c,x,y,ex[j],L,2,12)
        if t<r['t0']: ink_line(c,(-DW,200),(DW,200),18,RED)
    elif k==4:
        paint_to(i); q=skia.Rect.MakeXYWH(-PW/2,-PH/2,PW,PH); c.drawImage(PS.makeImageSnapshot(),-PW/2,-PH/2); c.drawRect(skia.Rect.MakeXYWH(-PW/2-9,-PH/2-9,PW+18,PH+18),P(INK,'s',18))
        for a,b in PWALL: ink_line(c,a,b,20,PAPER)
        if ex[1]:
            q=1+.12*math.sin(t*9); c.save(); pop(c,*ex[1],q); c.drawCircle(0,0,44,P(GOLD)); c.drawCircle(0,0,44,P(INK,'s',8)); c.rotate(35); box(c,-8,-34,16,36,rgb(150,110,80),5,5); box(c,-15,0,30,28,RED,5,5); c.restore()
    elif k==5:
        c.drawRoundRect(skia.Rect.MakeXYWH(-BW/2-10,-BH/2-10,BW+20,BH+20),14,14,P(INSIDE)); c.drawRoundRect(skia.Rect.MakeXYWH(-BW/2-10,-BH/2-10,BW+20,BH+20),14,14,P(INK,'s',20))
        for a in range(-600,601,150): c.drawLine(a,-BH/2+8,a,BH/2-8,P(rgb(240,228,204),'s',5))
        for x,y,q in BUMP: c.drawCircle(x,y,q,P(GOLD)); c.drawCircle(x,y,q,P(INK,'s',10)); c.drawCircle(x,y,q*.45,P(PAPER))
        bar(c,0,0,ex[2],190,1,16,rgb(36,123,190))
    else:
        ly,gone,crk=ex
        for x in(-790,790): ink_line(c,(x,y0-1200/z),(x,y0+1200/z),60,rgb(96,72,92))
        for j,(x,y,w,cr) in enumerate(TW):
            if j in gone or not y0-900/z<y<y0+900/z: continue
            q=crk.get(j) if crk else None; dx=4*math.sin(t*60) if q else 0
            box(c,x-w/2+dx,y,w,30 if j else 60,rgb(214,186,150) if not cr else rgb(232,120,90) if q else rgb(236,196,120),10,7)
            if cr: 
                for m in(-.25,.1,.3): c.drawLine(x+w*m+dx,y+3,x+w*m+12+dx,y+26,P(INK,'s',4))
        q=skia.Path(); q.moveTo(-1700,ly+3000); 
        for x in range(-1700,1701,40): q.lineTo(x,ly+14*math.sin(x/90+t*4)+8*math.sin(x/37-t*3))
        q.lineTo(1700,ly+3000); q.close(); c.save(); c.clipRect(skia.Rect.MakeLTRB(-760,-30000,760,30000)); c.drawPath(q,P(rgb(255,112,30))); c.drawPath(q,P(rgb(255,214,70),'s',16))
        for j in range(14): u=(t*.35+j*.31)%1; c.drawCircle(-700+(j*271)%1400,ly+520-500*u,10+10*(j%3),P(rgb(255,170,50)))
        c.restore()
    # trails
    if cam is None or popin is None:
        for b in range(9,0,-1):
            if i-b>=0:
                for n,p in r['frames'][i-b][0].items():
                    if n in pos: c.drawCircle(p[0],p[1],46*s*(1-b/11),P(C[n],a=60*(1-b/10)))
    lead=LEAD[k] if crowns else None
    for kk,(n,(x,y,an,vx,vy)) in enumerate(pos.items()):
        m='ok'; q=1
        if t>=T and n==r['order'][0]: m='win'; q=1+.2*back((t-T)/.4)
        elif k==1 and math.hypot(x,y)>ex-95 or k==5 and ex[0]==n or k==6 and y>ex[0]-330 or k==3 and vy>750 or k==2 and y<-300 or k==0 and any(abs(x-a[0]+120)<200 for a in MILL): m='scared'
        if popin is not None: q=max(.01,back((popin-.12*kk)/.35))
        if k==4 and popin is None and ex[0][n]>60: c.drawCircle(x,y,100,P(GOLD,'s',10,160+90*math.sin(t*12)))
        shape(c,n,x,y,an,s*q,(vx,vy),m,cr=n==lead)
        if k==5 and ex[0]==n:
            fl=ex[1]; w=1+.12*math.sin(t*(8+30*(1-fl))); c.save(); c.translate(x+52,y-52); c.scale(w,w); c.drawCircle(0,0,34,P(RED if fl<.3 and int(t*10)%2 else INK)); c.drawCircle(0,0,34,P(PAPER,'s',5)); c.drawLine(16,-28,30,-28-26*fl,P(rgb(150,110,80),'s',8)); c.drawCircle(30,-28-26*fl,9+4*math.sin(t*50),P(GOLD)); c.restore()
    for tt,n,L,ct in r['hits']:
        if 0<=t-tt<.22 and L>380 and n in pos: c.drawCircle(pos[n][0],pos[n][1],56*s+70*(t-tt)/.22,P(WHITE,'s',max(.1,9*(1-(t-tt)/.22)),200))
    for e in r['ev']:
        if e['kind']=='out' and k!=1 and 0<=t-e['t']<.9:
            dt=t-e['t']; n=e['n']; base=-1.57 if k==6 else 0; big=1.7 if k==5 else 1
            for da,v,sz,w in SH[n]:
                if k==6: da*=.4
                d=v*big*(1-math.exp(-3*dt))/2.2; c.save(); c.translate(e['x']+d*math.cos(base+da),e['y']+d*math.sin(base+da)); c.rotate(w*dt*57); q=sz*(1-dt/.9); pp=skia.Path(); pp.addPoly([skia.Point(-q,q*.8),skia.Point(0,-q),skia.Point(q,q*.8)],True); c.drawPath(pp,P(C[n])); c.drawPath(pp,P(INK,'s',3.5)); c.restore()
            c.drawCircle(e['x'],e['y'],40+300*big*ease(dt/.5),P(GOLD if k==5 else C[n],'s',max(.1,22*(1-dt/.5)),255*max(0,1-dt/.5)))
    c.restore()
    # markers for shapes off screen
    if hud and k in(0,3,6):
        for q,n in enumerate(NAMES):
            if n not in pos: continue
            X=CX+(pos[n][0]-x0)*z; Y=CY+(pos[n][1]-y0)*z
            if X<-20: box(c,14,240+q*92,130,80,PAPER,40,5); shape(c,n,96,280+q*92,None,.5); text(c,'<',44,297+q*92,48,RED)
            elif Y<-20: x=min(max(X,600),1500); box(c,x-40,14,80,118,PAPER,40,5); shape(c,n,x,88,None,.5); text(c,'^',x,64,52,RED)
            elif Y>H+20: x=min(max(X,600),1500); box(c,x-40,H-132,80,118,PAPER,40,5); shape(c,n,x,H-90,None,.5); text(c,'v',x,H-26,44,RED)
            elif X>1640 and k==0: pass
def hud(c,k,i,a=1):
    nm,rule,m,_=EV[k]; w=tw(nm,46)+250; off=(1-ease(a))*-420
    c.save(); c.translate(off,0); box(c,30,28,w,84,r=42); text(c,f'{k+1}/7',62,86,44,RED,align='l'); text(c,nm,150,86,46,align='l')
    c.drawCircle(w-14,70,34,P(GOLD if m>1 else rgb(230,214,180))); c.drawCircle(w-14,70,34,P(INK,'s',5)); text(c,f'×{m}',w-14,84,38); c.restore()
    c.save(); c.translate(-off,0); X=1612; box(c,X,28,284,6*104+34,r=34); i=min(i,len(RK[k])-1); o,val=liverank(k,i)
    for n in o[::-1]:
        y=sum(RK[k][max(0,i-j)].index(n) for j in range(9))/9; yy=90+y*104; dead=val[n]=='out'
        shape(c,n,X+104,yy+(6 if n==LEAD[k] else 0),None,.56,grey=dead,cr=n==LEAD[k] and not dead); text(c,val[n],X+152,yy+13,30,RED if dead else INK,PO,'l')
    for j in range(6): text(c,str(j+1),X+36,106+j*104,38,INK if j else RED)
    if k==6: box(c,X,722,284,150,rgb(255,112,30),34); text(c,'Lava',X+142,786,54,WHITE,out=INK); text(c,f"{max(0,-D[6]['frames'][i][1][0]/100):.0f} m high",X+142,842,38,WHITE,out=INK)
    c.restore()
def result(c,k,u):
    r=D[k]; n=r['order'][0]; m=EV[k][2]; z=back(u/.3)
    c.save(); pop(c,CX,900,max(.01,z)); box(c,-650,-190,1300,320,r=44); text(c,f'{CAP(n)} wins {nm_low(k)}',0,-98,74,C[n])
    for j,n in enumerate(r['order']):
        q=back((u-.25-.08*j)/.3); x=-520+j*208
        if q>.01: shape(c,n,x-40,30,None,.8*q,mood='win' if j==0 else 'ok'); text(c,f'+{PTS[j]*m}',x+16,48,44 if m>1 else 50,align='l'); 
    c.restore()
def nm_low(k): return ['the hill race','the push ring','the cannon','the drop','the paint war','the hot bomb','the lava tower'][k]
IN,ST=3.4,3.8
def seg_event(c,k,t):
    r=D[k]; L=len(r['frames'])/30
    if t<IN:
        nm,rule,m,_=EV[k]; u=t/IN; e=sm(u*1.08); c0=CAM[k][0]
        far={0:(FIN-700,hy(FIN-700),.6),1:(0,0,1.5),2:(3300,0,.62),3:(0,DF-500,.6),4:(0,0,1.35),5:(0,0,1.4),6:(0,-3200,.5)}[k]
        cam=tuple(a+(b-a)*e for a,b in zip(far,c0)); world(c,k,0,cam,popin=t-(1.6 if k in(0,3,6,2) else .3),hud=False)
        q=back(t/.35)*(1-ease((t-IN+.3)/.3)*.999); w=max(tw(nm,150),tw(rule,60,PO),760)+160
        c.save(); pop(c,W/2,540,max(.01,q)); box(c,-w/2,-250,w,470,r=60,lw=10); text(c,f'Event {k+1} of 7',0,-160,60,RED); text(c,nm,0,-10,150); text(c,rule,0,76,60,face=PO)
        s={1:'Winner gets 5 points',2:'Double points: winner gets 10',3:'Triple points: winner gets 15'}[m]; ww=tw(s,46)+70; box(c,-ww/2,112,ww,76,GOLD if m>1 else rgb(230,214,180),38,6); text(c,s,0,167,46); c.restore(); return
    t-=IN
    if t<L:
        i=int(t*30+.001); world(c,k,i); hud(c,k,i,t/.4); 
        if t<r['T']+.35: caption(c,k,t,CX)
        else: result(c,k,t-r['T']-.35); 
        if t>r['T']: confetti(c,(t-r['T'])*1.4)
        return
    stand(c,k+1,t-L)
def stand(c,k,u):
    c.clear(PAPER); [c.drawCircle(((a*150+u*30)%2100)-90,b*150+(75 if a%2 else 0),16,P(rgb(238,224,196))) for a in range(14) for b in range(8)]
    text(c,f'After {k} of 7 events' if k<7 else 'The final score',W/2,120,84); A,B=ranking(k-1) if k>1 else NAMES,ranking(k); q=sm((u-.5)/.8); mv=sm((u-1.5)/.7); mx=max(TOT[k].values())
    for n in NAMES:
        r=A.index(n)+(B.index(n)-A.index(n))*mv; y=225+r*118; v=TOT[k-1][n]+(TOT[k][n]-TOT[k-1][n])*q; L=1050*v/max(20,mx); ld=n==(B[0] if mv>.5 else(A[0] if k>1 else None))
        shape(c,n,330,y+(8 if ld else 0),None,.78,mood='win' if ld else 'ok',cr=ld)
        if L>8: box(c,420,y-36,L+20,72,C[n],18,6)
        text(c,str(round(v)),420+L+50,y+22,60,align='l'); g=TOT[k][n]-TOT[k-1][n]
        if u>.3 and g: text(c,f'+{g}',420+L+60+tw(str(round(v)),60)+20,y+18,42,RED,align='l',a=255*sm((u-.3)/.2)*(1-sm((u-2.4)/.3)))
    if k<7:
        nm,_,m,_=EV[k]; s=f'Next: {nm}'+{1:'',2:', double points',3:', triple points'}[m]; w=tw(s,56)+100; z=back((u-1.9)/.3)
        if z>.01: c.save(); pop(c,W/2,985,z); box(c,-w/2,-55,w,100,GOLD if m>1 else INSIDE,50); text(c,s,0,16,56); c.restore()
IL=15.0
def seg_intro(c,t):
    if t<3.4:   # a real moment from the last event, long before it is decided
        fo=[e['t'] for e in D[6]['ev'] if e['kind']=='out'][0]; i0=int(4.2*30); assert fo>8; i=i0+int(t*30); a=CAM[6][i]; ys=[v[1] for v in D[6]['frames'][i][0].values()]; world(c,6,i,(-130/.8,sum(ys)/6-30,.8),hud=False,crowns=False); q=back(t/.3) if t>0 else 0; q=max(q,.6)
        c.save(); pop(c,W/2,200,q); w=tw('Who wins the Shape Games?',100)+110; box(c,-w/2,-105,w,170,r=70,lw=10); text(c,'Who wins the Shape Games?',0,16,100); c.restore()
        s='6 shapes. 7 events. 1 crown.'; z=back((t-.9)/.3)
        if z>.01: w=tw(s,64)+90; c.save(); pop(c,W/2,955,z); box(c,-w/2,-62,w,116,RED,58); text(c,s,0,20,64,WHITE); c.restore()
    elif t<8.4:
        u=t-3.4; c.clear(PAPER); [c.drawCircle(((a*150+u*30)%2100)-90,b*150+(75 if a%2 else 0),16,P(rgb(238,224,196))) for a in range(14) for b in range(8)]
        text(c,'Pick your favourite',W/2,190,120,RED)
        for j,n in enumerate(NAMES):
            z=back((u-.15-.16*j)/.35); x=235+j*290
            if z>.01: y=500-abs(math.sin(u*4+j*.9))*46; c.drawOval(skia.Rect.MakeXYWH(x-70,585,140,26),P(INK,a=40)); shape(c,n,x,y,None,1.75*z,look=(300*math.sin(u*2+j),0),mood='win' if int(u*2)%6==j else 'ok'); text(c,CAP(n),x,690,46)
        z=back((u-1.7)/.3)
        if z>.01: s='Same weight. Same strength. Only the shape is different.'; w=tw(s,46,PO)+90; c.save(); pop(c,W/2,880,z); box(c,-w/2,-55,w,96,r=48); text(c,s,0,10,46,face=PO); c.restore()
    elif t<12.2:
        u=t-8.4; c.clear(rgb(74,62,118)); [c.drawCircle(((a*150+u*30)%2100)-90,b*150+(75 if a%2 else 0),16,P(rgb(88,75,136))) for a in range(14) for b in range(8)]
        text(c,'Late events are worth more',W/2,170,96,WHITE)
        for j,(nm,_,m,_) in enumerate(EV):
            z=back((u-.1-.17*j)/.3); x=200+j*253; h=[0,190,330,560][m]
            if z>.01: box(c,x-95,860-h*z,190,h*z,[0,rgb(230,214,180),GOLD,RED][m],24,8); text(c,f'×{m}',x,860-h*z+92,76,WHITE if m==3 else INK); a,b=(nm.split(' ')+[''])[:2]; text(c,a,x,925,44,WHITE); text(c,b,x,975,44,WHITE)
        z=back((u-1.8)/.4)
        if z>.01: crown(c,200+6*253,275,1.5*z)
    else:
        u=t-12.2; tb=[e['t'] for e in D[5]['ev'] if e['kind']=='bomb'][0]; world(c,5,int((tb+.3+u)*30),hud=False,crowns=False); s='Coming up: do not hold the bomb'; w=tw(s,80)+100; z=back((u-.1)/.3)
        if z>.01: c.save(); pop(c,W/2,960,z); box(c,-w/2,-72,w,132,r=66); text(c,s,0,20,80,RED); c.restore()
OL=25.0
def stats():
    R=json.load(open('runs.json')); N=len(R); w=collections.Counter(r['rank'][0] for r in R); ew=[collections.Counter(r['orders'][k][0] for r in R) for k in range(7)]; return N,w,ew,R
def seg_outro(c,t):
    N,w,ew,R=STAT
    if t<6.5:
        c.clear(rgb(74,62,118)); a=t*12
        for j in range(12):
            q=skia.Path(); q.moveTo(960,560); 
            for s in(0,15): b=math.radians(a+j*30+s); q.lineTo(960+1500*math.cos(b),560+1500*math.sin(b))
            q.close(); c.drawPath(q,P(rgb(88,75,136)))
        B=ranking(7)
        for j,x,h in((2,1370,150),(1,550,240),(0,960,360)):
            z=ease((t-.2-.45*(2-j))/.4); n=B[j]; y=1080-h*z
            box(c,x-190,y,380,h+60,[GOLD,rgb(214,214,224),rgb(222,160,96)][j],20,9); 
            if z>.01: text(c,PL[j],x,y+88,72); text(c,f'{TOT[7][n]} points',x,y+136,38,face=PO); bob=abs(math.sin(t*5+j))*(30 if j==0 else 12); shape(c,n,x,y-105*(1.5 if j==0 else 1.0)*.95-bob,None,2.2 if j==0 else 1.5,mood='win' if j==0 else 'ok',cr=j==0 and t>1.6)
        z=back((t-1.6)/.35)
        if z>.01: s=f'{CAP(CHAMP)} is the champion!'; ww=tw(s,96)+110; c.save(); pop(c,W/2,130,z); box(c,-ww/2,-90,ww,160,r=80,lw=10); text(c,s,0,24,96,C[CHAMP]); c.restore(); confetti(c,t-1.4)
    elif t<14:
        u=t-6.5; c.clear(PAPER); [c.drawCircle(((a*150+u*30)%2100)-90,b*150+(75 if a%2 else 0),16,P(rgb(238,224,196))) for a in range(14) for b in range(8)]; text(c,'Was it just luck?',W/2,130,96); text(c,f'We played the whole Games {N:,} times',W/2,200,50,face=PO)
        O=sorted(NAMES,key=lambda n:-w[n]); mx=w[O[0]]/N
        for j,n in enumerate(O):
            y=300+j*112; q=ease((u-.4-.15*j)/.8); L=1050*q*w[n]/N/mx; shape(c,n,330,y-abs(math.sin(u*4+j*.8))*(16 if j==0 else 9),None,.76,mood='win' if j==0 and u>1.8 else 'ok',look=(300*math.sin(u*2+j),0)); box(c,420,y-36,max(20,L),72,C[n],18,6); text(c,f'{100*q*w[n]/N:.1f}%',420+L+28,y+20,54,align='l')
        text(c,'Share of championships won. Pure luck would be 16.7% each.',W/2,1010,42,face=PO)
    elif t<20.5:
        u=t-14; c.clear(rgb(26,78,92)); [c.drawCircle(((a*150+u*30)%2100)-90,b*150+(75 if a%2 else 0),16,P(rgb(34,92,107))) for a in range(14) for b in range(8)]; text(c,'Who is the best at what?',W/2,140,92,WHITE); text(c,f'Most wins in {N:,} tries',W/2,205,46,WHITE,PO)
        for j in range(7):
            n,v=ew[j].most_common(1)[0]; x=330+(j%4)*420+(210 if j>3 else 0); y=440+(j//4)*370; z=back((u-.3-.25*j)/.35)
            if z>.01:
                c.save(); pop(c,x,y,z); box(c,-185,-150,370,320,r=34); text(c,EV[j][0],0,-92,46); 
                if v>N/6+2.8*math.sqrt(N*5/36): shape(c,n,0,20-abs(math.sin(u*4+j))*12,None,.95,mood='win',look=(300*math.sin(u*3+j),0)); text(c,f'{CAP(n)} {100*v/N:.0f}%',0,134,42,C[n])
                else:   # no shape is clearly better than chance here
                    for a,q in enumerate(NAMES): shape(c,q,-100+100*(a%3),-30+82*(a//3),None,.5)
                    text(c,'Pure luck',0,134,42,RED)
                c.restore()
    else:
        u=t-20.5; c.clear(PAPER); [c.drawCircle(((a*150+u*30)%2100)-90,b*150+(75 if a%2 else 0),16,P(rgb(238,224,196))) for a in range(14) for b in range(8)]
        text(c,'Did yours win?',W/2,210,150,RED)
        for j,n in enumerate(ranking(7)):
            z=back((u-.1*j)/.3); x=235+j*290
            if z>.01: shape(c,n,x,560-abs(math.sin(u*4+j*.9))*40,None,1.6*z,mood='win' if j==0 else 'ok',cr=j==0); text(c,PL[j],x,740,60); text(c,f'{TOT[7][n]} points',x,790,38,face=PO)
        text(c,'Every hit, fall and jump was a real simulation',W/2,960,48,face=PO)
STAT=stats() if os.path.exists('runs.json') else None
LEN=[IL]+[round((IN+ST)*30+len(r['frames']))/30 for r in D]+[OL]
def seg(c,s,t): seg_intro(c,t) if s==0 else seg_outro(c,t) if s==8 else seg_event(c,s-1,t)
SF=skia.Surface(W,H); CV=SF.getCanvas()
def stills(name,ts,cols=3):
    w,h=960,540; sh=skia.Surface(w*cols,h*((len(ts)+cols-1)//cols)); sc=sh.getCanvas()
    for j,(s,t) in enumerate(ts):
        CV.resetMatrix(); seg(CV,s,t); sc.drawImageRect(SF.makeImageSnapshot(),skia.Rect.MakeXYWH((j%cols)*w,(j//cols)*h,w,h),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
    sh.makeImageSnapshot().save(name)
if __name__=='__main__':
    if sys.argv[1]=='len': print(LEN,sum(LEN),TOT[-1],LEAD)
    else:
        for s in map(int,sys.argv[1:]):
            n=round(LEN[s]*30); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','15360',f'seg{s}.tmp.mp4'],stdin=subprocess.PIPE)
            for i in range(n): seg(CV,s,i/30); p.stdin.write(SF.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
            p.stdin.close(); assert p.wait()==0; os.rename(f'seg{s}.tmp.mp4',f'seg{s}.mp4'); print(s,n,flush=True)
