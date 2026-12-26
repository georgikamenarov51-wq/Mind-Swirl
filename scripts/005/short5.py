# Short 5: nobody understood the lesson, nobody said it (Miller & McFarland 1987). Run in a work folder with voice.wav + tl.json:  python3 short5.py stills | audio | render
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); R=HERE+"/../.."; argv=sys.argv
ND=lambda x,t:0            # extra head drop (nodding), set per scene
b=open(R+"/scripts/mind.py").read().split('CAP=[]')[0]
b=b.replace("hy=-520+br-bob;","hy=-520+br-bob+ND(x,t);").replace('"wave":(','"hand":([(-66,sh),(-100,-300),(-78,-215)],[(66,sh),(122,-500),(112,-690+w*.5)]),"wave":(')
b=b.replace('    elif mood in("angry","sad"): c.arc','    elif mood=="nerv": [ (c.move_to if n==0 else c.line_to)(4+n*13,my+(7 if n%2 else -7)) for n in range(6)]; c.stroke()\n    elif mood in("angry","sad"): c.arc')
exec(b)
fs=open(R+"/long/001/film.py").read()
MAYA,LEO,HAIR=hx("FF8FA3"),hx("3FC1B0"),hx("5A2350"); ORG,PNK,VIO,SKY=hx("FF9B54"),hx("FF4F8B"),hx("7B61FF"),hx("6FC3FF")
WOOD,WD=hx("D9935A"),hx("A8653A"); BRD=hx("1F6B52"); BO,KIM,TEA=hx("8FB7FF"),hx("C79BFF"),hx("F2A66B")
exec(fs[fs.index("def rays("):fs.index("# ---- people")].replace("cx=960,cy=560","cx=540,cy=900"))
exec(fs[fs.index("def hero("):fs.index("def worker(")].replace("abs(math.sin(t*13))*7","abs(math.sin(t*13))*7+ND(x,t)")); exec(fs[fs.index("def say("):fs.index("class cam:")])
SG=J["seg"]; ID={s["id"]:k for k,s in enumerate(SG)}; ST=[max(0,s["t"]-.08) for s in SG]; ST[0]=0; EN=ST[1:]+[T]; at=lambda i:SG[ID[i]]["t"]; end=lambda i:at(i)+SG[ID[i]]["d"]
def grad(c,a,b):
    g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint()
def poly(c,p,col,ol=0):
    c.new_path(); [c.line_to(*q) for q in p]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve() if ol else c.fill()
    if ol: c.set_source_rgb(*LINE); c.set_line_width(ol); c.set_line_join(1); c.stroke()
def circ(c,x,y,r,col,ol=0):
    c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgb(*col); c.fill_preserve() if ol else c.fill()
    if ol: c.set_source_rgb(*LINE); c.set_line_width(ol); c.stroke()
HY=lambda x,t,talk=0:-520+math.sin(t*2.6+x)*4-talk*abs(math.sin(t*13))*7+ND(x,t)
def bo(c,x,y,s,t,dir=1,talk=0,**k):      # small kid with round glasses and a bowl cut
    hy=HY(x,t,talk); person(c,x,y,s,BO,t,dir,talk=talk,**k); c.save(); c.translate(x,y); c.scale(s*dir,s)
    c.save(); c.arc(0,hy,110,0,7); c.clip(); c.new_path(); c.rectangle(-120,hy-120,240,82); c.set_source_rgb(*hx("7A3E1D")); c.fill(); c.restore()
    c.set_source_rgb(*LINE); c.set_line_width(8); c.new_path()
    for e in(4,68): c.new_sub_path(); c.arc(e,hy-2,30,0,7)
    c.stroke(); c.restore()
def kim(c,x,y,s,t,dir=1,talk=0,**k):     # tall girl with two buns
    hy=HY(x,t,talk); c.save(); c.translate(x,y); c.scale(s*dir,s); [circ(c,q,hy-108,48,hx("2B2350")) for q in(-72,72)]; c.restore()
    person(c,x,y,s,KIM,t,dir,talk=talk,**k); c.save(); c.translate(x,y); c.scale(s*dir,s)
    c.save(); c.arc(0,hy,107,0,7); c.clip(); c.new_path(); c.move_to(-130,hy-20); c.curve_to(-60,hy-60,60,hy-60,130,hy-20); c.line_to(130,hy-140); c.line_to(-130,hy-140); c.close_path(); c.set_source_rgb(*hx("2B2350")); c.fill(); c.restore(); c.restore()
def teacher(c,x,y,s,t,dir=1,talk=0,**k):
    hy=HY(x,t,talk); c.save(); c.translate(x,y); c.scale(s*dir,s); circ(c,-30,hy-128,58,hx("E8E4EE")); c.restore()
    person(c,x,y,s,TEA,t,dir,talk=talk,**k); c.save(); c.translate(x,y); c.scale(s*dir,s)
    c.save(); c.arc(0,hy,108,0,7); c.clip(); c.new_path(); c.move_to(-130,hy+40); c.curve_to(-80,hy-30,0,hy-70,130,hy-44); c.line_to(130,hy-140); c.line_to(-140,hy-140); c.close_path(); c.set_source_rgb(*hx("E8E4EE")); c.fill(); c.restore()
    c.set_source_rgb(*hx("B3202F")); c.set_line_width(9); [(rr(c,e-27,hy-22,54,42,12),c.stroke()) for e in(6,66)]
    c.set_line_width(24); c.set_line_cap(1); c.set_source_rgb(*hx("B3202F")); c.move_to(-60,-398); c.curve_to(-30,-372,40,-372,62,-398); c.stroke(); c.restore()
def zed(c,x,y,s,t,dir=1,talk=0,**k):     # boy with a red beanie
    hy=HY(x,t,talk); person(c,x,y,s,hx("7FD08A"),t,dir,talk=talk,**k); c.save(); c.translate(x,y); c.scale(s*dir,s); c.new_path(); c.arc(0,hy-34,108,math.pi,2*math.pi); c.close_path(); c.set_source_rgb(*RED); c.fill(); box(c,-116,hy-56,232,40,18,hx("C93A45")); circ(c,0,hy-146,24,WH); c.restore()
WHO=dict(zed=zed,leo=leo,maya=maya,bo=bo,kim=kim,hero=hero)
def sweat(c,x,y,s,t,ph=0):
    z=(t*1.5+ph)%1; c.save(); c.translate(x,y+z*70*s); c.scale(s,s); c.new_path(); c.move_to(0,-26); c.curve_to(20,4,18,20,0,20); c.curve_to(-18,20,-20,4,0,-26); c.close_path(); c.set_source_rgba(*hx("A8E6FF"),1-z**3); c.fill(); c.restore()
def fish(c,x,y,s,col=WH,wink=0,w=9):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(70,-52); c.curve_to(10,70,-80,70,-120,0); c.curve_to(-80,-70,10,-70,70,52); c.close_path() if 0 else c.line_to(70,-52); c.stroke()
    if wink: c.move_to(-92,-12); c.line_to(-66,-12); c.stroke()
    else: c.arc(-78,-12,8,0,7); c.fill()
    c.move_to(-112,18); c.curve_to(-100,24,-92,24,-84,16); c.stroke()
    for k in(-32,-6): c.arc(k,0,18,-.9,.9); c.stroke()
    c.restore()
def formula(c,x,y,s,wink=0):
    c.save(); c.translate(x,y); c.scale(s,s); fish(c,-250,0,1.05,wink=wink); text(c,"×",-105,38,120,WH); c.set_source_rgb(*WH); c.set_line_width(10); c.set_line_join(1); c.move_to(10,-62); c.line_to(80,52); c.line_to(-60,52); c.close_path(); c.stroke(); text(c,"=",150,36,120,WH); text(c,"7",275,56,170,YOU,"Anton"); c.restore()
def blackboard(c,x,y,w,h):
    box(c,x-22,y-22,w+44,h+44,18,LINE); box(c,x-14,y-14,w+28,h+28,14,WOOD); box(c,x,y,w,h,6,BRD)
    c.save(); c.rectangle(x,y,w,h); c.clip(); c.new_path(); c.set_source_rgba(1,1,1,.05); c.set_line_width(46)
    for k in range(4): c.move_to(x+60+k*w*.24,y+h); c.curve_to(x+90+k*w*.24,y+h*.5,x+160+k*w*.24,y+h*.4,x+210+k*w*.24,y); c.stroke()
    c.restore(); box(c,x+w*.3,y+h+8,w*.4,20,6,WD); box(c,x+w*.4,y+h-2,50,12,4,WH); box(c,x+w*.5,y+h-2,34,12,4,PNK)
def back_wall(c,t):   # the back of the class: what the teacher sees
    grad(c,"FFE9B8","FFD08A"); 
    for k in range(2):  # windows with a school yard
        x=60+k*700; box(c,x,250,260,360,14,LINE); box(c,x+12,262,236,336,8,hx("8FDBFF")); c.save(); c.rectangle(x+12,262,236,336); c.clip(); c.new_path(); circ(c,x+60+((t*14)%320),340,34,WH); circ(c,x+100+((t*14)%320),332,44,WH); circ(c,x+120,640,130,hx("66C46B")); c.restore(); box(c,x+123,262,14,336,0,LINE)
    box(c,390,260,300,250,10,LINE); box(c,400,270,280,230,6,hx("C98B52"))
    for k,(a,b,cc) in enumerate(((425,290,PNK),(520,300,SKY),(600,285,GRN),(440,395,WH),(560,400,YOU))): c.save(); c.translate(a+30,b+38); c.rotate((k%3-1)*.09); box(c,-32,-38,64,76,4,cc); [box(c,-22,-22+m*18,44-(m*7),7,3,LINE,.45) for m in range(3)]; c.restore()
    box(c,-10,1010,1100,1000,0,hx("C98B52")); box(c,-10,1000,1100,16,0,WD); [box(c,-10,1016+k*120,1100,5,0,hx("B0743F")) for k in range(8)]
def desk(c,x,y,s,stuff=0):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-150,30,28,190,6,hx("4B4566")); box(c,122,30,28,190,6,hx("4B4566")); box(c,-196,-20,392,62,18,LINE); box(c,-186,-12,372,44,12,WOOD); box(c,-186,16,372,16,8,WD)
    if stuff%2==0: poly(c,[(-90,-14),(-70,-44),(40,-44),(30,-14)],WH,6); 
    else: poly(c,[(-20,-14),(-10,-40),(100,-40),(110,-14)],SKY,6)
    c.save(); c.translate(120 if stuff%2==0 else -110,-24); c.rotate(-.25); box(c,-40,-6,80,12,5,(RED,VIO,GRN)[stuff%3]); c.restore(); c.restore()
def seat(c,who,x,y,s,t,dir,n=0,**k):  # desk edge at y, body hidden behind it
    c.save(); c.rectangle(-900,-900,3000,900+y+4); c.clip(); c.new_path(); WHO[who](c,x,y+215*s,s,t,dir,**k); c.restore(); desk(c,x,y,s,n)
ROWS=((("kim",200,900,.72,1),("bo",540,900,.72,-1),("leo",880,900,.72,-1)),(("maya",215,1210,.9,1),("hero",540,1210,.9,1),("kim",880,1210,.9,-1)))
def klass(c,t,mood="nerv",hm="nerv",pose="idle",hp="idle",spin=2,hd=1,talk=0):
    for r in ROWS:
        for n,(w,x,y,s,d) in enumerate(r):
            if w=="kim" and x==880: w="bo2"
            if w=="hero": seat(c,"hero",x,y,s,t,hd,n,mood=hm,pose=hp,spin=spin,talk=talk)
            elif w=="bo2": c.save(); seat(c,"leo",x,y,s,t,d,n,mood=mood,pose=pose); c.restore()
            elif w=="leo": seat(c,"zed",x,y,s,t+.4,d,n,mood=mood,pose=pose)
            else: seat(c,w,x,y,s,t,d,n,mood=mood,pose=pose)
def cloud(c,x,y,s,u,col=WH,tail=1):
    if u<=0: return
    k=back(u/.22)*s; c.save(); c.translate(x,y); c.scale(k,k)
    P=((-120,0,70),(-60,-55,78),(30,-66,86),(115,-14,74),(60,45,76),(-50,48,74),(0,0,100)); T_=((tail*40,150,26),(tail*62,196,15))
    for o,cc in((10,LINE),(0,col)): [circ(c,a,b,r+o,cc) for a,b,r in P+T_]
    c.restore()
def lock(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.new_path(); c.arc(0,-22,36,math.pi,0); c.line_to(36,10); c.move_to(-36,-22); c.line_to(-36,10); c.set_source_rgb(*LINE); c.set_line_width(20); c.stroke(); box(c,-60,-4,120,92,16,LINE); box(c,-51,5,102,74,10,RED); circ(c,0,34,12,LINE); box(c,-5,34,10,28,3,LINE); c.restore()
def cam(c,x,y,z): c.translate(540,900); c.scale(z,z); c.translate(-x,-y)
def desk_paper(c,x,y,w,h,t,k=1):   # the confusing text: letters that will not stay still
    box(c,x-10,y-10,w+20,h+20,20,LINE); box(c,x,y,w,h,12,WH); al="aeoujzqxkwrnmth"
    text(c,"PLEASE READ",x+w/2,y+100,76,LINE,"Anton"); 
    for r in range(8):
        n=0; xx=x+60
        while xx<x+w-200:
            L=3+((r*7+n*5)%5); wd="".join(al[(r*3+n*7+m*4)%15] for m in range(L)); a=k*.16*math.sin(t*3+r*2+n*1.7); q=k*14*math.sin(t*4+r+n*2.1); xx+=text(c,wd,xx,y+190+r*78+q,50,hx(("3B3760","8A2F55","2F5E8A")[(r+n)%3]),anchor=0,rot=a)+24; n+=1
def door(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-210,-760,420,770,14,LINE); box(c,-196,-746,392,756,8,hx("FFE9A8")); box(c,-196,-160,392,170,0,hx("D9B36A")); c.restore()
    teacher2(c,x,y-20*s,s*1.02,t); c.save(); c.translate(x,y); c.scale(s,s); box(c,-250,-900,500,120,22,LINE); box(c,-240,-890,480,100,16,GRN); text(c,"ASK FOR HELP",0,-812,78,LINE,"Anton"); c.restore()
def teacher2(c,x,y,s,t,mood="happy"):
    person(c,x,y,s,hx("E9E4F5"),t,-1,mood=mood,pose="idle"); hy=HY(x,t); c.save(); c.translate(x,y); c.scale(-s,s); c.save(); c.arc(0,hy,108,0,7); c.clip(); c.new_path(); c.move_to(-130,hy+50); c.curve_to(-70,hy-20,0,hy-60,130,hy-50); c.line_to(130,hy-140); c.line_to(-140,hy-140); c.close_path(); c.set_source_rgb(*hx("3A4A7A")); c.fill(); c.restore(); box(c,-44,-330,74,90,8,LINE); box(c,-37,-323,60,76,5,WH); [box(c,-28,-308+m*18,42-m*8,7,3,GREY) for m in range(3)]; c.restore()
def ghost(c,x,y,s,a):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.arc(0,-300,78,0,7); c.new_sub_path(); c.move_to(-90,0); c.curve_to(-100,-190,-60,-205,0,-205); c.curve_to(60,-205,100,-190,90,0); c.close_path(); c.set_source_rgba(1,1,1,.30*a); c.fill_preserve(); c.set_dash([22,16]); c.set_source_rgba(1,1,1,.95*a); c.set_line_width(9); c.stroke(); c.set_dash([]); c.restore()
def xray(c,who,t,u,s,k):
    grad(c,"04223A","0A4A63"); [box(c,-10,y,1100,3,0,hx("1C7391"),.5) for y in range(0,1920,60)]
    WHO[who](c,540,1980,2.1,t,{"maya":1,"leo":-1,"bo":1}[who],mood="nerv",pose="idle"); y=1980+2.1*HY(540,t)
    X,Y,r=540,560,275*back(u/.2); 
    pass
    circ(c,X,Y,r+16,LINE); circ(c,X,Y,r,hx("7DF3FF")); circ(c,X,Y,max(1,r-14),hx("073349")); c.save(); c.arc(X,Y,max(1,r-14),0,7); c.clip(); c.new_path()
    if who=="maya":
        fish(c,X+20,Y+10,1.25,YOU,w=11)
        for n in range(6): a=n*1.05+t*1.4; text(c,"?",X+195*math.cos(a),Y+40+185*math.sin(a),110,(PNK,WH,SKY)[n%3],"Anton",rot=.3*math.sin(t*5+n))
    elif who=="leo":
        yy=Y+10+10*math.sin(t*6); 
        for a,b,w,h,cc,o in((-170,-120,340,96,hx("E8A853"),48),(-185,-30,370,30,GRN,14),(-172,-6,344,34,RED,12),(-180,24,360,26,YOU,10),(-170,46,340,74,hx("E8A853"),26)): box(c,X+a-7,yy+b-7,w+14,h+14,o+5,LINE); box(c,X+a,yy+b,w,h,o,cc)
        [c.save() or c.translate(X-110+m*55,yy-90+(m%2)*18) or c.rotate(.5) or box(c,-9,-5,18,10,5,WH) or c.restore() for m in range(5)]
        for m in(-1,0,1): c.move_to(X+m*80,yy-150); c.curve_to(X+m*80+26*math.sin(t*5+m),yy-180,X+m*80-26*math.sin(t*5+m),yy-205,X+m*80,yy-235); c.set_source_rgba(1,1,1,.6); c.set_line_width(10); c.stroke()
    else:
        for n in range(12): a=n*math.pi/6; z=((int(t*14)-n)%12)/12; c.move_to(X+75*math.cos(a),Y-45+75*math.sin(a)); c.line_to(X+125*math.cos(a),Y-45+125*math.sin(a)); c.set_source_rgba(1,1,1,1-.85*z); c.set_line_width(20); c.set_line_cap(1); c.stroke()
        text(c,"LOADING...",X,Y+155,84,WH,"Anton")
    c.restore(); z=(u*1.7)%2; yy=lerp(120,1500,z if z<1 else 2-z); box(c,0,yy,1080,8,0,hx("7DF3FF"),.8); box(c,0,yy-40,1080,90,0,hx("7DF3FF"),.10)
def scene(c,i,t):
    global ND
    ND=lambda x,t:0
    q=SG[i]["id"]; u=t-ST[i]; d=EN[i]-ST[i]; s=SG[i]; k=1 if s["t"]<t<s["t"]+s["d"]-.06 else 0; v=lambda w:k if s["who"]==w else 0; e=t-(s["t"]+s["d"])
    if q=="a":
        hit=max(0,1-u/.25); c.save(); cam(c,540+14*math.sin(u*70)*hit,lerp(930,900,sm(u/2)),1.5-.12*sm(u/2.6)); back_wall(c,t); klass(c,t,hm="nerv",hd=1 if int(u/.55)%2==0 else -1,spin=5); c.restore()
        for n,(x,y,a) in enumerate(((170,640,-1),(905,640,-.8),(150,330,.55),(930,330,.9))): cloud(c,x,y,.78,u-a,tail=1 if x<540 else -1); u>a and lock(c,x,y-22,1.0*back((u-a)/.22),.12*math.sin(t*9+n))
        sweat(c,440,760,1.6,t); sweat(c,650,790,1.3,t,.5)
        text(c,"THE SAME",540,190,125,WH,"Anton",ol=18,sc=1+.12*hit,rot=-.03); text(c,"SECRET",540,405,195,YOU,"Anton",ol=20,sc=1+.12*hit,rot=-.03); tag(c,"You",540,1215,YOU)
    elif q=="b":
        f=sm((u-1.55)/.45); c.save(); cam(c,lerp(300,540,f),lerp(610,900,f),lerp(1.75,1,f)); grad(c,"FFE9B8","FFD08A"); box(c,-400,1330,1900,900,0,hx("C98B52")); box(c,-400,1320,1900,16,0,WD)
        blackboard(c,90,330,900,560); text(c,"TODAY: EASY STUFF!",540,440,72,hx("BFF0D8"),"Anton"); formula(c,540,640,1.12); box(c,150,800,700*cl(u/1.5),8,4,WH,.8)
        teacher(c,840,1500,1.12,t,-1,talk=v("T"),mood="happy",pose="hand" if u<2 else "shrug")
        for n,x in enumerate((130,360,590)): (maya,hero,leo)[n](c,x,2320,1.02,t,1,mood="n")
        c.restore()
        if u>2.35: bubble(c,"ANY QUESTIONS?",390,1110,back((u-2.35)/.2),1,WH,LINE,100)
    elif q=="c":
        nod=u>1.05; ND=(lambda x,t2:0) if not nod else (lambda x,t2:34*abs(math.sin((t2-at("c")-1.05)*6.5)) if not(x==540 and u<1.6) else 0)
        c.save(); cam(c,540,900,lerp(1.0,1.12,sm(u/d))); back_wall(c,t if nod else at("c")); klass(c,t if nod else at("c")+.9,mood="nerv" if not nod else "happy",hm="n" if u<1.6 else "nerv",hd=1 if int(u/.4)%2==0 else -1,spin=3); c.restore()
        if not nod:   # tumbleweed crosses the silence
            x=lerp(-120,1250,u/1.1); y=1480-90*abs(math.sin(u*8)); c.save(); c.translate(x,y); c.rotate(u*9); [(c.arc(14*math.cos(n*1.3),14*math.sin(n*1.3),70-n*5,n,n+4.6),c.set_source_rgb(*hx("8A5A2B")),c.set_line_width(9),c.stroke()) for n in range(8)]; c.restore(); [(circ(c,440+n*100,190,34,LINE),circ(c,440+n*100,190,24,WH)) for n in range(3)]
        else: big(c,"YES. SURE. OF COURSE.",540,240,u-1.05,115,WH,-.02)
    elif q=="d":
        ND=lambda x,t2:0 if x==540 else 30*abs(math.sin(t2*6.5)); rays(c,"3E7BD6","0C1B4D",t*4); 
        for n,(w,x,y,sc,dr) in enumerate((("leo",175,1180,1.05,1),("maya",905,1180,1.05,-1),("kim",140,1560,1.0,1),("bo",940,1560,1.0,-1))):
            WHO[w](c,x,y,sc,t,dr,mood="happy",pose="idle"); hh=y+sc*HY(x,t)-88*sc; poly(c,[(x-120,hh),(x,hh-52),(x+120,hh),(x,hh+48)],hx("232048"),8); circ(c,x,hh,10,YOU); c.move_to(x,hh); c.line_to(x+82,hh+14); c.line_to(x+84,hh+66); c.set_source_rgb(*YOU); c.set_line_width(8); c.stroke()
        hero(c,540+4*math.sin(t*50),1820,1.55,t,1,spin=6,mood="sad",talk=v("Y"),pose="shrug"); sweat(c,425,1010,1.7,t); sweat(c,665,1000,1.7,t,.5)
        text(c,"THEY ALL",540,250,140,WH,"Anton",ol=16,sc=back((u-.4)/.2) if u>.4 else .001,rot=-.03); text(c,"GET IT?!",540,440,200,YOU,"Anton",ol=20,sc=back((u-.7)/.2) if u>.7 else .001,rot=-.03)
    elif q=="e":
        ND=lambda x,t2:0; z=sm(u/.9); c.save(); cam(c,540,900,1.12); back_wall(c,t); klass(c,t,mood="happy",hm="nerv",spin=3); c.restore()
        X=lerp(-120,1080,z); c.save(); c.rectangle(0,0,X,H); c.clip(); c.new_path(); c.set_source_rgba(*hx("04304A"),.86); c.paint(); cam(c,540,900,1.12)
        for r in ROWS:
            for w,x,y,sc,_ in r: hy=y+215*sc-520*sc; c.new_path(); c.arc(x,hy,104*sc,0,7); c.set_source_rgba(*hx("7DF3FF"),.22); c.fill_preserve(); c.set_source_rgb(*hx("7DF3FF")); c.set_line_width(7); c.stroke(); text(c,"?",x,hy+44*sc,125*sc,hx("7DF3FF") if w!="hero" else YOU,"Anton",rot=.2*math.sin(t*6+x))
        c.restore(); box(c,X-10,0,20,H,0,hx("C8FBFF")); box(c,X-60,0,120,H,0,hx("7DF3FF"),.25)
        big(c,"BRAIN SCAN",540,260,u-.1,160,hx("7DF3FF"))
    elif q in("f1","f2","f3"): xray(c,{"f1":"maya","f2":"leo","f3":"bo"}[q],t,u,1,k); text(c,{"f1":"MAYA","f2":"LEO","f3":"BO"}[q],540,215,110,WH,"Anton",ol=12)
    elif q=="g":
        m=at("g")+.60*s["d"]+.05-ST[i]
        if u<m:
            grad(c,"F4B6C9","D9708F"); z=sm(u/.4); c.save(); c.translate(540,860+(1-z)*900); c.rotate(-.04+.01*math.sin(t*2)); desk_paper(c,-400,-420,800,830,t); c.restore(); text(c,"1987 EXPERIMENT",540,270,130,WH,"Anton",ol=16,sc=back(u/.2)); text(c,"Miller & McFarland",540,350,52,WH,ol=8)
            hero(c,870,1900,1.1,t,-1,spin=5,mood="sad",pose="think")
        else:
            w=u-m; grad(c,"6C5BB5","3B2F7A"); box(c,-10,1380,1100,700,0,hx("2B2260")); door(c,700,1420,1.0,t); hero(c,240,1440,1.12,t,1,spin=4,mood="nerv",pose="think"); sweat(c,160,830,1.3,t); text(c,"JUST ASK...",540,300,170,WH,"Anton",ol=18,sc=back(w/.2),rot=-.02)
    elif q=="h1":
        grad(c,"6C5BB5","3B2F7A"); box(c,-10,1380,1100,700,0,hx("2B2260")); door(c,800,1420,.95,t)
        for n in range(5): a=cl((u-.35-n*.12)/.2); a and ghost(c,520-n*135,1420+6*math.sin(t*4+n),(.95+.1*(n%3))*1.15,a)
        text(c,"THEY GUESSED",540,230,100,WH,"Anton",ol=14); text(c,f"{round(37*sm((u-.3)/.7))}%",330,490,270,YOU,"Anton",ol=22,sc=back(u/.2))
    elif q=="h2":
        r=at("h2")+.62*s["d"]-ST[i]; w=u-r; grad(c,"6C5BB5","3B2F7A") if w<0 else grad(c,"E5484D","7D1530"); box(c,-10,1380,1100,700,0,hx("2B2260") if w<0 else hx("4A0D22")); door(c,800,1420,.95,t) if w<0 else None
        for n in range(6):
            a=1-cl((u-.1-n*.11)/.13); a>0 and ghost(c,520-n*135,1420-60*(1-a),(.95+.1*(n%3))*1.15,a)
        if w<0: text(c,"REALLY ASKED",540,230,100,WH,"Anton",ol=14)
        else: door(c,800,1420,.95,t); text(c,"0",300,1130,820,WH,"Anton",ol=34,sc=back(w/.2)+.02*math.sin(t*5)); text(c,"REALLY ASKED",540,300,140,YOU,"Anton",ol=16,rot=-.02); 
    elif q=="i":
        h=at("i")+.44*s["d"]-ST[i]
        c.save(); c.rectangle(0,0,W,900); c.clip(); c.new_path(); grad(c,"FFB05C","E2622B"); hero(c,300,1290,1.35,t,1,spin=5,mood="nerv",pose="idle"); sweat(c,190,480,1.5,t); sweat(c,400,470,1.4,t,.5); text(c,"YOUR SILENCE",760,360,86,WH,"Anton",ol=13); big(c,"FEAR",760,590,u-.85,220,YOU); c.restore()
        c.save(); c.rectangle(0,900,W,1020); c.clip(); c.new_path(); c.translate(0,900); grad(c,"3FA7D6","1D4E89") 
        if u>h-.1:
            kim(c,790,1240 if 0 else 1130,1.3,t,-1,mood="nerv",pose="idle"); text(c,"THEIR SILENCE",330,230,86,WH,"Anton",ol=13)
            u<h+1.55 and big(c,"GETS IT",330,440,u-h-.75,180,GRN); u>h+1.55 and big(c,"NOPE!",330,480,u-h-1.55,230,RED,-.12)
        c.restore(); box(c,0,890,W,20,0,LINE)
    elif q=="j":
        grad(c,"162447","0B1026"); g=C.RadialGradient(540,900,60,540,900,900); g.add_color_stop_rgba(0,1,.92,.6,.75); g.add_color_stop_rgba(1,1,.9,.5,0); c.set_source(g); c.paint()
        for n in range(14):   # everyone turns to look
            x,y=(75+n%2*110+(n//2%2)*730,420+(n//4)*230+(n%2)*60); bl=.1 if (t+n*.6)%2.3<.1 else 1
            for m in(-32,32): c.save(); c.translate(x+m,y); c.scale(1,bl); circ(c,0,0,27,WH); circ(c,(9 if x<540 else -9),4,12,LINE); c.restore()
        seat(c,"hero",540+3*math.sin(t*50),1400,1.35,t,1,0,mood="nerv",pose="hand",spin=5,talk=v("Y")); sweat(c,430,1010,1.7,t); sweat(c,650,1040,1.5,t,.5)
    elif q in("k1","k2"):
        rays(c,"FFE27A","FF9F43",t*2); t2=t; ND=lambda x,t2:-26*abs(math.sin(t2*9+x))
        w,x,dr,ln,cc=("maya",540,1,"THANK YOU!",MAYA) if q=="k1" else ("leo",540,-1,"I WAS SO LOST!",LEO)
        for n,(a,b_,z,ww) in enumerate(((150,1330,1.0,"kim"),(935,1330,1.0,"bo"))): WHO[ww](c,a,b_+200,z,t,1 if a<540 else -1,mood="happy",pose="hand")
        WHO[w](c,540,1760,1.6,t,dr,mood="happy",pose="hand",talk=k); 
        for n in range(26): x=(n*197)%1080; y=((n*131)%1700+t*500)%1900; c.save(); c.translate(x,y); c.rotate(t*4+n); box(c,-16,-11,32,22,3,WH); c.restore()
        bubble(c,ln,540,330,back(u/.18),-dr,WH,LINE,150)
    elif q=="l":
        f=sm((u-.95)/.25); c.save(); cam(c,lerp(540,330,f),lerp(900,690,f),lerp(1,1.5,f)); grad(c,"FFE9B8","FFD08A"); box(c,-400,1330,1900,900,0,hx("C98B52")); box(c,-400,1320,1900,16,0,WD); blackboard(c,90,330,900,560); text(c,"TODAY: EASY STUFF!",540,440,72,hx("BFF0D8"),"Anton"); formula(c,540,640,1.12,wink=u>1.45)
        teacher(c,760,1500,1.12,t,-1,talk=v("T"),mood="n",pose="think"); bo(c,190,1500,.86,t,1,mood="sly",pose="hand"); c.save(); c.translate(190+112*.86,1500-690*.86); c.rotate(-.5); box(c,-14,-46,28,78,9,LINE); box(c,-8,-40,16,66,6,WH); c.restore(); c.restore()
    else:
        h=at("m")+.56*s["d"]-ST[i]
        if u<h:
            ND=lambda x,t2:0; c.save(); cam(c,540,900,lerp(1.25,1.0,sm(u/1.5))); back_wall(c,t); klass(c,t,mood="happy",hm="happy",pose="hand",hp="hand",spin=1); c.restore(); big(c,"NOT ONLY YOU",540,235,u-.9,165,YOU,-.02)
        else:
            w=u-h; rays(c,"46D3A0","0E5C4A",t); hero(c,540,1830,1.6,t,1,spin=2,mood="happy",pose="ask"); box(c,90,210,900,560,70,LINE); box(c,106,226,868,528,58,WH); poly(c,[(470,748),(640,748),(560,850)],WH)
            text(c,"WHAT DID YOU",540,400,130,LINE,"Anton",sc=back(w/.2)); text(c,"NEVER ASK?",540,630,185,RED,"Anton",sc=back((w-.5)/.2) if w>.5 else .001)
            if w>1.3: z=back((w-1.3)/.2); c.save(); c.translate(540,125); c.scale(z,z); box(c,-440,-52,880,104,52,RED); text(c,"SUBSCRIBE: what nobody says",0,17,48,WH); c.restore()
def cover(c):
    global ND
    ND=lambda x,t:0; t=.62; rays(c,"FFD65C","F0592A",t); leo(c,170,1500,1.25,t,1,mood="nerv",pose="idle"); maya(c,920,1500,1.25,t,-1,mood="nerv",pose="idle"); hero(c,540,1930,2.0,t,1,mood="nerv",pose="shrug"); sweat(c,395,860,2.2,.2); sweat(c,700,870,2.2,.3)
    text(c,"NOBODY",540,390,250,WH,"Anton",ol=26,rot=-.03); text(c,"GETS IT",540,640,250,hx("7DF3FF"),"Anton",ol=26,rot=-.03)
KEY={"secret":YOU,"asks":RED,"nods":GRN,"inside":hx("7DF3FF"),"confusing":PNK,"37%":YOU,"zero":RED,"fear":RED,"silence":YOU,"get":GRN,"only":YOU,"never":YOU,"lost":PNK,"1987":YOU,"heads":hx("7DF3FF")}; CAP=[]
for s in SG:
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(cur)>=3 or len(" ".join(cur+[w]))>16 or cur[-1][-1] in ".,?!:"): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur); wt=[sum(len(w)+1.2+(16 if w=="1987" else 11 if w=="37%" else 0) for w in x)+(3.5 if x[-1][-1] in ".,?!:" else 0) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
CC={"Y":YOU,"L":hx("7FF0DE"),"M":hx("FFC2CD"),"T":hx("FFD2A8"),"B":hx("BCD4FF")}
def draw(t):
    f=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(f)
    if t>=T: cover(c)
    else:
        i=max(k for k in range(len(ST)) if t>=ST[k]); c.save(); scene(c,i,t); c.restore()
        for a,b,x,wh in CAP:
            if a-.06<=t<b+.03:
                c.select_font_face("Poppins",0,1); c.set_font_size(92); ws=[c.text_extents(w+" ")[4] for w in x]; tw=sum(ws)-c.text_extents(" ")[4]; z=min(1,900/tw)*(.86+.14*back((t-a+.06)/.12)); c.save(); c.translate(540,1545); c.scale(z,z); X=-tw/2
                for w,ww in zip(x,ws): text(c,w,X,0,92,KEY.get(w.lower().strip(".,?!:"),WH) if wh=="N" else CC[wh],anchor=0,ol=13); X+=ww
                c.restore(); break
    a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4); return cv2.cvtColor(a,cv2.COLOR_BGRA2RGB)
def audio():
    m=open(R+"/long/001/music.py").read(); m=m[:m.index("part(0,")]; e={}; exec(m,e); e["g"]=np.random.default_rng(55)
    add,mus,fx,q,sr,pluck,piano,bass,pad,noise,kick=[e[k] for k in("add","mus","fx","q","sr","pluck","piano","bass","pad","noise","kick")]
    F=lambda m:440*2**((m-69)/12)
    def pizz(m,d=.35): x=q(d); return sum(np.sin(2*np.pi*F(m)*h*x)*np.exp(-x*(9+5*h))/h for h in(1,2,3,4))*np.minimum(1,x*350)
    def clar(m,d): x=q(d); vb=.004*np.sin(2*np.pi*5*x)*np.minimum(1,x*4); return sum(np.sin(2*np.pi*F(m)*h*x+vb*40*h)/h**1.6 for h in(1,3,5))*np.minimum(1,x*22)*np.minimum(1,(d-x)*18)
    # original sneaking tune in E minor (plucked strings, clock, low clarinet); turns to G major when the hand goes up
    SN=[((52,59,64,67),(40,47)),((52,60,64,69),(45,40)),((54,57,63,66),(47,42)),((52,59,64,67),(40,43))]; SM=(76,None,75,76,79,None,78,None,72,None,71,72,76,None,74,None,71,None,70,71,78,None,75,None,76,None,None,71,67,None,64,None)
    MJ=[((55,59,62,67),(43,50)),((52,59,64,67),(40,47)),((48,55,60,64),(48,43)),((54,57,62,66),(50,45))]; MM=(74,None,79,78,79,None,83,None,76,79,None,78,76,None,74,None,72,None,76,79,84,None,83,79,81,None,78,None,74,76,78,None)
    def run(P,ML,a,b,bpm,v=1,mel=1,tick=1,lead=None):
        h=30/bpm; t=a; k=0
        while t<b-.05:
            ch,bs=P[(k//8)%4]; 
            if k%4==0: add(mus,t,bass(bs[(k//4)%2],h*2.4),.085*v)
            if k%4==2: [add(mus,t+n*.012,pizz(x),.03*v) for n,x in enumerate(ch[1:])]
            if tick: add(mus,t,noise(.03,140,(6000,3800)[k%2]),.022*v*tick)
            x=ML[k%32]
            if mel and x: add(mus,t,pizz(x,.4),.075*v); lead and add(mus,t,clar(x-12,h*1.8),.022*v)
            t+=h;k+=1
    def hum(a,b,ns,v=1): [add(mus,a,pad(n,b-a+.4),.016*v) for n in ns]
    run(SN,SM,0,at("b")-.1,116,1.1,1,1,1); run(SN,SM,at("b"),at("c")-.1,116,.8,1,.6); run(SN,SM,at("c")+1.05,at("d")-.1,116,1.1,1,1,1)
    hum(at("d"),at("e")-.2,(40,47,52,58)); run(SN,SM,at("d"),at("e")-.2,152,.8,0,1.3); run(SN,SM,at("e"),at("g")-.15,104,.9,1,.7,1); run(SN,SM[16:]+SM[:16],at("g"),at("h2")+.3,116,.8,1,1)
    run(SN,SM,at("i"),at("j")-.25,100,.8,1,.8,1); hum(at("j"),at("k1")-.1,(43,50,57)); run(MJ,MM,at("k1"),at("l")-.12,132,1.25,1,1,1); run(MJ,MM,at("m")-.1,T+.3,112,1.0,1,.8,1)
    ir=e["g"].normal(size=int(sr*1.1))*np.exp(-q(1.1)*5); ir/=np.sqrt((ir**2).sum()); M=mus+.2*e["fftconvolve"](mus,ir)[:len(mus)]
    wh=noise(.3,0,500,5000)*np.sin(np.pi*q(.3)/.3)**2; pop=np.sin(2*np.pi*(380*q(.1)+2600*q(.1)**2))*np.exp(-q(.1)*24); thud=np.sin(2*np.pi*(44*q(.5)+5*(1-np.exp(-q(.5)*22))))*np.exp(-q(.5)*8)
    sw=lambda a,b,d:np.sin(2*np.pi*np.cumsum(a+(b-a)*q(d)/d)/sr)*np.minimum(1,q(d)*60)*np.minimum(1,(d-q(d))*20)
    chirp=lambda:np.sin(2*np.pi*4300*q(.24))*(np.sin(2*np.pi*27*q(.24)).clip(0))*np.minimum(1,(.24-q(.24))*20)
    ding=lambda t,ms,v=.09:[add(fx,t+n*.07,piano(m,.7),v) for n,m in enumerate(ms)]
    add(fx,0,thud,.75); add(fx,0,pizz(76,.5),.15); add(fx,.55,pop,.16); add(fx,.9,pop,.16)
    for i in("b","c","d","e","f1","f2","f3","g","h1","i","j","l","m"): add(fx,at(i)-.15,wh,.06)
    add(fx,at("b")+2.3,pop,.15); add(fx,at("c")+.1,chirp(),.03); add(fx,at("c")+.62,chirp(),.03)
    add(fx,at("d"),thud,.45); add(fx,at("e"),sw(300,1500,.9),.035)
    for i in("f1","f2","f3"): add(fx,at(i)-.05,sw(900,1400,.12),.06); add(fx,at(i)+.08,pop,.1)
    a=SG[ID["g"]]; add(fx,a["t"]+.6*a["d"]-.1,wh,.08)
    for n in range(6): add(fx,at("h1")+.27+n*.12,pop,.07); add(fx,at("h2")+.03+n*.11,sw(700,250,.09),.05)
    z=at("h2")+.62*SG[ID["h2"]]["d"]-.08; add(fx,z,thud,.95); add(fx,z,noise(.15,35,300,4000),.12)
    add(fx,at("i")+.77,thud,.4); h=at("i")+.44*SG[ID["i"]]["d"]-.08; add(fx,h+.75,pop,.15); add(fx,h+1.55,thud,.6)
    for n in range(3): add(fx,at("j")-.05+n*.48,thud,.6); add(fx,at("j")+.1+n*.48,thud,.38)
    ding(at("k1")-.08,(79,83,86,91),.1); ding(at("l")+1.38,(86,93),.07); h=at("m")+.56*SG[ID["m"]]["d"]-.08; add(fx,h,wh,.08); add(fx,h+.5,pop,.15); ding(T-.7,(79,83,86),.06)
    v,_=sf.read("voice.wav"); n=int((T+.45)*sr); v=np.pad(v,(0,max(0,n-len(v))))[:n]; env=np.sqrt(e["fftconvolve"](v**2,np.ones(int(sr*.25))/int(sr*.25),'same').clip(0)); bed=M[:n]*(1-.5*np.minimum(1,env/.05))*float(os.environ.get("BED",.8))
    r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); on=env>.03; print("voice over music dB",round(r(v[on])-r(bed[on]),1))
    o=v+bed+fx[:n]*.8; o[-int(sr*.4):]*=np.linspace(1,0,int(sr*.4)); o=np.tanh(o*1.5); sf.write("mix.wav",o/abs(o).max()*.89,sr)
if __name__=="__main__":
    if argv[1]=="stills":
        ts=[float(x) for x in argv[2:]] or [0,.5,1,2.0]+[ST[k]+(EN[k]-ST[k])*z for k in range(1,len(ST)) for z in(.4,.92)]+[T]; im=[cv2.resize(draw(x),(300,533),interpolation=cv2.INTER_AREA) for x in ts]
        while len(im)%6: im.append(np.zeros_like(im[0]))
        for p in range(0,len(im),12): cv2.imwrite(f"s{p//12}.jpg",cv2.cvtColor(np.vstack([np.hstack(im[k:k+6]) for k in range(p,min(p+12,len(im)),6)]),cv2.COLOR_RGB2BGR))
    elif argv[1]=="audio": audio()
    else:
        audio(); out="nobody-gets-it.mp4"
        p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i mix.wav -af loudnorm=I=-15:TP=-1.5 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest tmp.mp4".split(),stdin=subprocess.PIPE)
        for n in range(int(T*30)+14): p.stdin.write(draw(n/30 if n<int(T*30) else T).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename("tmp.mp4",out)
