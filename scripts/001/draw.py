import skia, math, json, sys, subprocess, random, collections, os
from sim import *
SEED=int(open('seed.txt').read())
W,H=1080,1920; CX,CY=540,950; FPS=30
INK=skia.Color(32,27,45); PAPER=skia.Color(247,236,214); INSIDE=skia.Color(255,250,238); RED=skia.Color(226,58,52)
COL=dict(circle=(242,100,48),triangle=(36,123,190),square=(240,178,20),pentagon=(46,158,107),hexagon=(140,86,190),star=(232,84,140))
C={k:skia.Color(*v) for k,v in COL.items()}
def tf(p): return skia.Typeface.MakeFromFile(p)
import glob
f=lambda q: subprocess.check_output(['fc-match','-f','%{file}',q]).decode()
AB=tf(f('Archivo Black')); PO=tf('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf')
out,win,frames,hits=run(SEED,True)
runs=json.load(open('runs.json')); N=len(runs); cnt=collections.Counter(x[2] for x in runs)
def P(c,style='f',w=0,a=255):
    p=skia.Paint(AntiAlias=True,Color=c); p.setAlpha(int(a))
    if style=='s': p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def text(c,s,x,y,size,col=INK,face=AB,align='c',a=255):
    ft=skia.Font(face,size); w=ft.measureText(s)
    if col in C.values(): c.drawString(s,x-w/2,y,ft,P(INK,'s',size*.13))
    c.drawString(s,x-(w/2 if align=='c' else w if align=='r' else 0),y,ft,P(col,a=a)); return w
def path(n):
    p=skia.Path()
    if n=='circle': p.addCircle(0,0,56)
    else: p.addPoly([skia.Point(*v) for v in VERTS[n]],True)
    return p
PATH={n:path(n) for n in NAMES}
def shape(c,n,x,y,ang,s=1,look=(0,0),mood='ok',a=255,grey=False):
    c.save(); c.translate(x,y); c.scale(s,s); c.save(); c.rotate(math.degrees(ang)+(45 if n=='square' and ang==0 else 0))
    c.drawPath(PATH[n],P(skia.Color(205,196,180) if grey else C[n],a=a)); c.drawPath(PATH[n],P(INK,'s',7,a if not grey else 90)); c.restore()
    if not grey:
        L=math.hypot(*look) or 1; k=min(L/300,1)*6; dx,dy=look[0]/L*k,look[1]/L*k
        for e in(-15,15):
            r=13 if mood!='scared' else 16
            c.drawCircle(e,-6,r,P(skia.ColorWHITE)); c.drawCircle(e,-6,r,P(INK,'s',3.5)); c.drawCircle(e+dx,-6+dy,6 if mood!='scared' else 4.5,P(INK))
        if mood=='scared': c.drawOval(skia.Rect.MakeXYWH(-6,14,12,15),P(INK))
        else:
            q=skia.Path(); q.moveTo(-10,15); q.quadTo(0,26 if mood=='ok' else 36,10,15)
            if mood=='win': q.close(); c.drawPath(q,P(INK))
            else: c.drawPath(q,P(INK,'s',4.5))
    c.restore()
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def back(x): x=max(0,min(1,x)); return 1+2.7*(x-1)**3+1.7*(x-1)**2
rnd=random.Random(5)
SH={n:[(rnd.uniform(-2.2,2.2),rnd.uniform(200,620),rnd.uniform(8,24),rnd.uniform(-9,9)) for _ in range(16)] for n in NAMES}
Tw=out[-1][0]; CARD=Tw+1.8; END=CARD+5.6
CONF=[(rnd.uniform(0,W),rnd.uniform(-700,-20),rnd.uniform(500,900),rnd.choice(NAMES),rnd.uniform(-6,6)) for _ in range(70)]
def confetti(c,dt):
    for x,y,v,n,w in CONF:
        c.save(); c.translate(x+30*math.sin(dt*3+x),y+v*dt); c.rotate(dt*w*57); c.drawRect(skia.Rect.MakeXYWH(-11,-7,22,14),P(C[n])); c.restore()
PL=['','winner','2nd place','3rd place','4th place','5th place','6th place']
def draw(c,t):
    c.clear(PAPER)
    if t>=CARD: return card(c,t-CARD)
    i=min(int(round(t*FPS)),len(frames)-1); ang,g0,gn,pos=frames[i]
    recent=[o for o in out if 0<=t-o[0]<1.6]; last=recent[-1] if recent else None
    text(c,'Which shape',540,235,98); text(c,'survives the longest?',540,325,74)
    # roster
    dead=[o[1] for o in out if o[0]<=t]
    for k,n in enumerate(NAMES):
        x=165+k*150; gone=n in dead
        shape(c,n,x,425,0,.62,grey=gone)
        if gone:
            q=ease((t-[o[0] for o in out if o[1]==n][0])/.2); d=30*q
            for s in(1,-1): c.drawLine(x-d,425-d*s,x+d,425+d*s,P(RED,'s',11))
    sx=sy=0
    if last and t-last[0]<.3: k=(1-(t-last[0])/.3)*13; sx,sy=k*math.sin(t*90),k*math.cos(t*77)
    c.save(); c.translate(CX+sx,CY+sy)
    c.drawCircle(0,0,R+14,P(INSIDE))
    # ring
    rect=skia.Rect.MakeLTRB(-R-14,-R-14,R+14,R+14); a=math.degrees(ang)
    if gn:
        s=a+(g0+gn)*SEG; sw=360-gn*SEG
        c.drawArc(rect,s,sw,False,P(INK,'s',28))
        for e in(s,s+sw):
            r=math.radians(e); c.drawCircle((R+14)*math.cos(r),(R+14)*math.sin(r),21,P(RED)); c.drawCircle((R+14)*math.cos(r),(R+14)*math.sin(r),21,P(INK,'s',6))
        gm=math.radians(a+(g0+gn/2)*SEG)
    else:
        c.drawCircle(0,0,R+14,P(INK,'s',28)); gm=None
    # countdown
    if t<T_OPEN:
        u=t%1; text(c,str(3-int(t)),0,75+0,230,col=skia.Color(228,214,186))
    # trails
    for b in range(9,0,-1):
        if i-b<0: continue
        for n,p in frames[i-b][3].items():
            if n in pos: c.drawCircle(p[0],p[1],44*(1-b/11),P(C[n],a=70*(1-b/10)))
    for n,(x,y,an,vx,vy) in pos.items():
        mood='ok'
        if gm is not None and math.hypot(x-(R+14)*math.cos(gm),y-(R+14)*math.sin(gm))<235: mood='scared'
        if t>=Tw: mood='win'
        shape(c,n,x,y,an,1+(.18*back((t-Tw)/.4) if t>=Tw else 0),(vx,vy),mood)
    for o in recent:
        dt=t-o[0]; n=o[1]; base=math.atan2(o[5],o[4])
        if dt<.9:
            for da,v,s,w in SH[n]:
                d=v*(1-math.exp(-3*dt))/2.2; x=o[2]+d*math.cos(base+da); y=o[3]+d*math.sin(base+da)
                c.save(); c.translate(x,y); c.rotate(w*dt*57); z=s*(1-dt/.9)
                pp=skia.Path(); pp.addPoly([skia.Point(-z,z*.8),skia.Point(0,-z),skia.Point(z,z*.8)],True); c.drawPath(pp,P(C[n])); c.drawPath(pp,P(INK,'s',3.5)); c.restore()
            c.drawCircle(o[2],o[3],40+260*ease(dt/.5),P(C[n],'s',max(.1,16*(1-dt/.5)),255*max(0,1-dt/.5)))
    c.restore()
    y=1500
    if t<T_OPEN: text(c,'Pick yours now',540,y,66,RED)
    elif t>=Tw:
        c.save(); c.translate(540,y); z=back((t-Tw)/.35); c.scale(z,z); text(c,win.capitalize()+' wins!',0,0,96,C[win]); c.restore(); confetti(c,t-Tw)
    elif last:
        k=out.index(last); c.save(); c.translate(540,y); z=back((t-last[0])/.25); c.scale(z,z); text(c,f'{last[1].capitalize()} is out',0,-4,76,C[last[1]]); c.restore()
        text(c,PL[6-k],540,y+52,42,INK,PO)
    elif 6-len(dead)==2: text(c,'Final two',540,y,70)
    else: text(c,f'{6-len(dead)} left',540,y,60)
def card(c,u):
    if u<2: confetti(c,u+1.8)
    text(c,'Was it just luck?',540,250,92); text(c,f'We ran the same game {N:,} times',540,325,46,face=PO)
    order=sorted(NAMES,key=lambda n:-cnt[n]); mx=cnt[order[0]]/N
    for k,n in enumerate(order):
        y=470+k*165; q=ease((u-.35-.12*k)/.8); f=cnt[n]/N
        shape(c,n,150,y,0,.95,mood='win' if k==0 and u>1.6 else 'ok')
        c.drawRoundRect(skia.Rect.MakeXYWH(240,y-40,max(20,490*q*f/mx),80),16,16,P(C[n])); c.drawRoundRect(skia.Rect.MakeXYWH(240,y-40,max(20,490*q*f/mx),80),16,16,P(INK,'s',6))
        text(c,f'{100*f*q:.1f}%',240+490*q*f/mx+24,y+20,52,align='l')
    text(c,'share of rounds won',240,1395,36,face=PO,align='l')
    if u>2: 
        c.save(); c.translate(540,1515); z=back((u-2)/.35); c.scale(z,z); text(c,'Did yours win?',0,0,78,RED); c.restore()
if __name__=='__main__':
    sf=skia.Surface(W,H); cv=sf.getCanvas()
    if sys.argv[1]=='stills':
        ts=[1.2]+[out[0][0]+.12,out[2][0]+.3,Tw-.25,Tw+.7,CARD+3.5]; ims=[]
        sheet=skia.Surface(540*3,960*2); sc=sheet.getCanvas()
        for k,t in enumerate(ts):
            draw(cv,t); sc.save(); sc.translate(540*(k%3),960*(k//3)); sc.scale(.5,.5); sc.drawImage(sf.makeImageSnapshot(),0,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); sc.restore()
        sheet.makeImageSnapshot().save('stills.png'); print(SEED,win,[(round(o[0],2),o[1]) for o in out],END,len(hits)); 
    else:
        n=int(END*FPS)
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','v.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(n):
            draw(cv,i/FPS); p.stdin.write(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename('v.tmp.mp4','v.mp4'); print(n)
