# Short 10: two strangers laugh at the wrong moment, neural similarity and friendship (Parkinson et al. 2018; Shen et al. 2025). Work folder with voice.wav + tl.json:  python3 short10.py stills [times] | audio | render
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); R=HERE+"/../.."; argv=sys.argv
def LAUGH(b):   # new mood "laugh": squeezed eyes, wide open mouth
    b=b.replace("for e in(8,62):\n        c.save(); c.translate(e,ey)",'for e in((8,62) if mood!="laugh" else ()):\n        c.save(); c.translate(e,ey)')
    n='''    if mood=="laugh":
        for e in(6,64): c.new_path(); c.move_to(e-19,ey+9); c.line_to(e,ey-13); c.line_to(e+19,ey+9); c.set_line_width(11); c.set_line_join(1); c.stroke()
        o=.75+.25*abs(math.sin(t*11)); c.save(); c.translate(35,my-22); c.scale(1,o); c.new_path(); c.arc(0,0,38,0,math.pi); c.close_path(); c.restore(); c.fill()
        c.save(); c.translate(35,my-22+24*o); c.scale(1,.5); c.new_path(); c.arc(0,0,19,0,7); c.restore(); c.set_source_rgb(*RED); c.fill()
    elif talk:'''
    assert "    if talk: c.save(); c.translate(36,my)" in b; return b.replace("    if talk:",n,1)
_f=__file__; __file__=R+"/scripts/005/short5.py"; src=open(__file__).read().split("def back_wall(")[0]; assert "\nexec(b)\n" in src; exec(src.replace("\nexec(b)\n","\nb=LAUGH(b)\nexec(b)\n")); __file__=_f; HERE=os.path.dirname(os.path.abspath(_f))
ND=lambda x,t:0
JU,GIN,GIND=hx("A6EBD0"),hx("E8642C"),hx("B84417"); GOLD=hx("FFC83D"); SEAT,SEATD=hx("C2304A"),hx("7E1A35"); CREAM=hx("FFF1CF"); BEAK=hx("FF9A3D"); GW=hx("FFFDF6"); GS=hx("D5DDEE"); KING=hx("C9A98F")
def cam(c,x,y,z): c.translate(540,900); c.scale(z,z); c.translate(-x,-y)
def ell(c,x,y,a,b,col,ol=0,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.save(); c.scale(1,b/a); c.new_path(); c.arc(0,0,a,0,7); c.restore(); c.set_source_rgb(*col); c.fill_preserve() if ol else c.fill()
    if ol: c.set_source_rgb(*LINE); c.set_line_width(ol); c.set_line_join(1); c.stroke()
    c.restore()
def line(c,p,w,col,a=1):
    c.new_path(); [c.line_to(*q) for q in p]; c.set_source_rgba(*col,a); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.stroke()
def rbox(c,x,y,w,h,r,col,ol=8): box(c,x-ol,y-ol,w+2*ol,h+2*ol,r+ol,LINE); box(c,x,y,w,h,r,col)
def pill(c,s,x,y,size,col=WH,tc=LINE,sc=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc); c.select_font_face("Poppins",0,1); c.set_font_size(size); w=c.text_extents(s)[4]; h=size*1.5; rbox(c,-w/2-size*.6,-h/2,w+size*1.2,h,h/2,col,7); text(c,s,0,size*.35,size,tc); c.restore()
def crown(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); poly(c,[(-70,0),(-84,-84),(-38,-46),(0,-104),(38,-46),(84,-84),(70,0)],GOLD,10); box(c,-75,-14,150,30,9,LINE); box(c,-67,-7,134,17,5,hx("E8962C")); [circ(c,a,b,13,cc,6) for a,b,cc in((-84,-88,RED),(0,-108,SKY),(84,-88,RED))]; c.restore()
def cone(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); poly(c,[(-62,0),(-16,-150),(16,-150),(62,0)],hx("FF7A2E"),10); poly(c,[(-46,-50),(-32,-94),(32,-94),(46,-50)],WH); rbox(c,-90,-8,180,22,8,hx("FF7A2E")); c.restore()
def goose(c,x,y,s,dir,t,hat=None,walk=1,honk=0,mean=1):   # side view, feet at x,y, about 560 high
    q=math.sin(t*10)*walk; b=abs(q)*10; c.save(); c.translate(x,y); c.scale(s*dir,s); c.rotate(.05*q)
    for k,z in((-34,q),(26,-q)): line(c,[(k,-120),(k+30*z,-14)],17,BEAK); poly(c,[(k+30*z-14,-16),(k+30*z+50,0),(k+30*z-20,2)],BEAK,7)
    c.translate(0,-b); poly(c,[(-120,-220),(-225,-275),(-190,-170),(-110,-130)],GW,10); ell(c,0,-190,165,105,GW,10,-.08)
    hx_,hy_=150+8*q,-480
    for w,cc in((84,LINE),(64,GW)): c.new_path(); c.move_to(100,-215); c.curve_to(190,-300,70,-380,hx_-6,hy_+4); c.set_source_rgb(*cc); c.set_line_width(w); c.set_line_cap(1); c.stroke()
    ell(c,60,-205,86,72,GW); ell(c,-30,-190,104,58,GS,9,.12); line(c,[(-100,-170),(-20,-158)],8,LINE,.5)
    o=.32*honk; 
    for r,p in((o,[(-4,2),(92,10),(-4,30)]),(-o*.6,[(-4,-26),(100,4),(-4,12)])): c.save(); c.translate(hx_+44,hy_); c.rotate(r); poly(c,p,BEAK,8); c.restore()
    ell(c,hx_,hy_,60,54,GW,10); ell(c,hx_-14,hy_+22,34,22,GW); circ(c,hx_+18,hy_-10,10,LINE)
    if mean: line(c,[(hx_-6,hy_-36),(hx_+40,hy_-22)],9,LINE)
    if hat=="crown": crown(c,hx_-6,hy_-50,.72,-.12)
    if hat=="cone": cone(c,hx_-6,hy_-52,.95,-.1)
    c.restore()
def juno(c,x,y,s,t,dir=1,talk=0,**k):   # mint girl, ginger braids, freckles, green clip
    hy=HY(x,t,talk); c.save(); c.translate(x,y); c.scale(s*dir,s); sw=7*math.sin(t*5+x)
    for d in(-1,1): 
        for n in range(4): circ(c,d*(112+n*6)+sw*n*.3-(6 if d>0 else 0),hy+26+n*46,31-n*3,GIN,7)
        circ(c,d*128+sw,hy+26+186,13,SKY,5)
    circ(c,0,hy-4,116,GIN,0); c.restore()
    person(c,x,y,s,JU,t,dir,talk=talk,**k); c.save(); c.translate(x,y); c.scale(s*dir,s)
    c.save(); c.new_path(); c.arc(0,hy,108,0,7); c.clip(); c.new_path(); c.move_to(-130,hy+14); c.curve_to(-90,hy-40,-10,hy-46,6,hy-96); c.curve_to(30,hy-46,90,hy-44,130,hy-6); c.line_to(130,hy-140); c.line_to(-140,hy-140); c.close_path(); c.set_source_rgb(*GIN); c.fill(); c.restore()
    [circ(c,a,hy+b,5,GIND) for a,b in((-22,22),(-8,32),(-30,36),(84,24),(92,34))]; c.restore()
def king(c,x,y,s,t,dir=1,talk=0,cr=1,mood="sad"):
    hy=HY(x,t,talk); c.save(); c.translate(x,y); c.scale(s*dir,s); poly(c,[(-90,-400),(90,-400),(170,-6),(-190,-6)],hx("8E2A5B"),10); rbox(c,-190,-34,360,30,14,CREAM); c.restore()
    c.save(); c.rectangle(x-400*s,y-2000,800*s,2000-150*s); c.clip(); c.new_path(); person(c,x,y,s,KING,t,dir,talk=talk,mood=mood); c.restore(); c.save(); c.translate(x,y); c.scale(s*dir,s); poly(c,[(-92,-396),(92,-396),(120,-150),(-130,-150)],hx("8E2A5B")); [circ(c,-92+n*31,-392+8*math.sin(n*1.1),27,CREAM) for n in range(7)]
    c.new_path(); c.move_to(-60,hy+54); c.curve_to(-50,hy+160,60,hy+190,96,hy+40); c.curve_to(80,hy+84,-20,hy+88,-60,hy+54); c.set_source_rgb(*WH); c.fill(); cr and crown(c,0,hy-88,.95); c.restore()
def tears(c,x,y,s,t,dir=1,n=5):   # cartoon fountains
    y+=HY(x,t)*s
    for sd in(-1,1):
        for k in range(n):
            z=(t*1.25+k/n+(sd>0)*.09)%1; X=x+dir*35*s+sd*(34+150*z)*s; Y=y+(10-190*z+330*z*z)*s; r=(15-5*z)*s; circ(c,X,Y,r+3*s,hx("3C8FD0")); circ(c,X,Y,r,hx("BDEBFF"))
def curtain(c,x,w,h,t,dir=1):
    n=5
    for k in range(n): v=.72+.28*((k%2)); box(c,x+k*w/n+4*math.sin(t+k),0,w/n+8,h,0,tuple(z*v for z in SEAT))
def hall(c,t):
    grad(c,"2A1048","5A1B4E"); [box(c,-10+k*180,0,90,1300,0,WH,.025) for k in range(7)]
    fl=.16+.05*math.sin(t*9)+.03*math.sin(t*23); g=C.RadialGradient(540,1500,100,540,1300,1500); g.add_color_stop_rgba(0,.6,.8,1,fl*1.6); g.add_color_stop_rgba(1,.3,.4,1,0); c.set_source(g); c.paint()
    poly(c,[(500,-20),(580,-20),(1500,1900),(-420,1900)],LINE) if 0 else None
def row(c,y,s,L,t,n):   # people behind a padded rail
    c.save(); c.rectangle(-900,-900,3000,900+y+4); c.clip(); c.new_path()
    for k in L: x=k[1]; rbox(c,x-125*s,y-300*s,250*s,420*s,60*s,SEATD,8*s)
    for k in L:
        w,x,m,p,d=k[:5]; fy=y+215*s; tk=dict(mood=m,pose=p)
        if w=="hero": hero(c,x,fy,s,t,d,spin=3,**tk)
        else: PPL[w](c,x,fy,s,t,d,**tk)
        if m=="sad": tears(c,x,fy,s,t+x*.01,d)
    c.restore(); box(c,-20,y-10,1120,2000,0,LINE); box(c,-20,y,1120,2000,0,n); box(c,-20,y,1120,26*s,0,hx("E0A24B")); box(c,-20,y+26*s,1120,8,0,LINE)
PPL=dict(zed=zed,leo=leo,maya=maya,bo=bo,kim=kim,teacher=teacher,juno=juno)
def audience(c,t,back_="sad",me="laugh",ju="laugh",mp="shrug",jp="shrug",dirs=None,hd=1,jd=-1,bp="idle"):
    hall(c,t); D=lambda x:dirs if dirs else (1 if int(x)%2 else -1)
    row(c,720,.62,[(w,x,back_,bp,D(x)) for w,x in(("leo",120),("kim",331),("zed",540),("maya",751),("bo",960))],t,hx("4A1740")); row(c,1040,.8,[(w,x,back_,bp,D(x)) for w,x in(("teacher",190),("bo",420),("maya",661),("zed",890))],t,hx("5C1C48"))
    row(c,1460,1.16,[("hero",265,me,mp,hd),("juno",815,ju,jp,jd)],t,hx("742253"))
def popcorn(c,x,y,s,t,jump=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    for n in range(9): z=(t*1.6+n*.13)%1; circ(c,-60+n%5*30+jump*(n%3-1)*60*z,-70-(n%2)*22-jump*(260*z-280*z*z),20,CREAM,6)
    poly(c,[(-90,-70),(90,-70),(66,100),(-66,100)],WH,10); [poly(c,[(-90+k*51.5,-65),(-90+k*51.5+26,-65),(-66+k*37.7+19,95),(-66+k*37.7,95)],RED) for k in range(4)]; c.restore()
def movie(c,t):   # own invented film: sunset hill, castle
    grad(c,"FF9E5E","B03A6E"); circ(c,760,640,190,hx("FFE3A0")); circ(c,760,640,150,hx("FFF3CC"))
    poly(c,[(-50,1130),(-50,880),(200,760),(420,900),(640,800),(900,940),(1130,820),(1130,1130)],hx("8E3A72"))
    for x,h in((150,190),(230,270),(310,190)): box(c,x-34,850-h,68,h+60,0,hx("5E2560")); poly(c,[(x-46,850-h),(x+46,850-h),(x,770-h)],hx("5E2560"))
    c.save(); c.translate(540,1420); c.scale(1,.3); c.new_path(); c.arc(0,0,1150,0,7); c.restore(); c.set_source_rgb(*hx("4B8A5A")); c.fill()
def theatre(c,t,X):   # movie seen from the seats
    c.save(); c.rectangle(0,300,1080,1040); c.clip(); c.new_path(); movie(c,t); X(); c.restore()
    box(c,0,0,1080,300,0,hx("1B0A30")); box(c,0,292,1080,16,0,LINE); box(c,0,1330,1080,700,0,hx("1B0A30")); 
    for x in(-60,980): curtain(c,x,160,1345,t)
    g=C.LinearGradient(0,1330,0,1700); g.add_color_stop_rgba(0,1,.6,.45,.35); g.add_color_stop_rgba(1,1,.6,.45,0); c.set_source(g); c.rectangle(0,1330,1080,600); c.fill()
    DK=hx("0F0620")
    for k in range(6): x=70+k*190; circ(c,x,1400,62,DK); box(c,x-88,1445,176,500,60,DK)
def headback(c,x,y,r,t):   # You from behind, watching
    c.save(); c.translate(x,y); c.scale(r/104,r/104); circ(c,0,0,104,YOU); c.save(); c.new_path(); c.arc(0,0,104,0,7); c.clip(); c.new_path(); c.rectangle(-110,-110,220,92); c.clip(); c.set_source_rgb(*WH); c.paint()
    for q,cc in((0,hx("7B61FF")),(math.pi,hx("FF7AC6"))):
        for k in range(161): a=k/160*5.2*math.pi+q+t*2; z=165*k/160; (c.move_to if k==0 else c.line_to)(z*math.cos(a),-58+z*math.sin(a))
        c.set_source_rgb(*cc); c.set_line_width(16); c.stroke()
    c.restore(); line(c,[(-101,-18),(101,-18)],9,LINE); c.new_path(); c.arc(0,0,104,0,7); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke(); c.restore()
def wave(c,x0,x1,y,amp,t,ph,col,w=11):
    f=lambda z:.55*math.sin(z*.021+t*5+ph)+.3*math.sin(z*.047-t*3+ph*2.3)+.25*math.sin(z*.011+t*2+ph*3.1); P=[(x,y+amp*f(x)) for x in range(int(x0),int(x1),7)]; line(c,P,w+9,LINE); line(c,P,w,col)
def scanner(c,x,y,s,t,col,feet=0):   # the big ring machine, someone's legs sticking out
    c.save(); c.translate(x,y); c.scale(s,s); rbox(c,-260,-560,520,560,120,hx("EAF1FB"),12); circ(c,0,-300,190,hx("9FB3D6"),12); circ(c,0,-300,150,hx("26335E"),10)
    for k in range(12): a=k*math.pi/6; circ(c,170*math.cos(a),-300+170*math.sin(a),9,(1,1,1) if (k+int(t*9))%12<3 else hx("6E84B0"))
    circ(c,0,-255,74,col,9); 
    for d in(-1,1): w=6*math.sin(t*6+d); rbox(c,d*46-34+w,-262,68,128,30,col,8)
    rbox(c,-150,-190,300,56,20,WH,9); rbox(c,-190,-26,380,40,14,hx("9FB3D6"),9); c.restore()
def tv(c,x,y,s,t):   # "the same videos": goose, ball, note, flask
    c.save(); c.translate(x,y); c.scale(s,s); rbox(c,-250,-165,500,320,36,hx("26335E"),14); n=int(t/.55)%4; box(c,-228,-143,456,276,20,hx(("FFB36B","7CD6FF","9BE38B","FF9CC8")[n]))
    if n==0: goose(c,-20,120,.45,1,t)
    elif n==1: ell(c,0,0,95,95,WH,10); poly(c,[(0,-36),(34,-10),(21,30),(-21,30),(-34,-10)],LINE); [line(c,[(36*math.cos(a),36*math.sin(a)),(92*math.cos(a),92*math.sin(a))],8,LINE) for a in(-1.57,-.31,.94,2.2,3.45)]
    elif n==2: line(c,[(-50,70),(-50,-80),(60,-100),(60,50)],16,LINE); ell(c,-76,72,38,28,LINE,0,-.3); ell(c,34,52,38,28,LINE,0,-.3)
    else: poly(c,[(-28,-100),(28,-100),(28,-30),(100,90),(-100,90),(-28,-30)],WH,10); poly(c,[(-56,16),(56,16),(88,82),(-88,82)],VIO); circ(c,-20,50,12,WH); circ(c,24,30,9,WH)
    c.restore()
def face(c,x,y,r,col,mood=1):
    circ(c,x,y,r,col,r*.14); [circ(c,x+d*r*.34,y-r*.1,r*.12,LINE) for d in(-1,1)]; c.new_path(); c.arc(x,y+r*.12,r*.38,.15*math.pi,.85*math.pi); c.set_source_rgb(*LINE); c.set_line_width(r*.12); c.set_line_cap(1); c.stroke()
def swirlface(c,x,y,r,t): headback(c,x,y,r,t); [ (circ(c,x+d*r*.34+r*.1,y+r*.17,r*.2,WH,r*.08),circ(c,x+d*r*.34+r*.16,y+r*.18,r*.09,LINE)) for d in(-1,1)]; c.new_path(); c.arc(x+r*.1,y+r*.42,r*.25,.1*math.pi,.9*math.pi); c.set_source_rgb(*LINE); c.set_line_width(r*.1); c.stroke()
def lights(c,x,y,t,col): 
    for k in range(3): a=-1.57+(k-1)*.5; line(c,[(x+150*math.cos(a),y+150*math.sin(a)),(x+(205+14*math.sin(t*12+k))*math.cos(a),y+(205+14*math.sin(t*12+k))*math.sin(a))],16,col)
def park(c,t):
    grad(c,"8FE3FF","E9FBD8"); circ(c,880,470,95,hx("FFE27A")); [ell(c,(x+t*18)%1400-150,y,120,42,WH) for x,y in((100,560),(700,650),(1100,520))]
    for x in(60,330,800,1040): box(c,x-18,900,36,300,8,hx("9A6A45")); circ(c,x,870,120,hx("58B86B")); circ(c,x+60,930,80,hx("4AA65F"))
    box(c,-10,1130,1100,900,0,hx("86D46F")); box(c,-10,1122,1100,12,0,LINE); [ell(c,(n*233)%1080,1190+(n*97)%560,34,8,hx("6CBF5C")) for n in range(16)]
    c.save(); c.translate(540,1500); c.scale(1,.12); c.new_path(); c.arc(0,0,900,0,7); c.restore(); c.set_source_rgb(*hx("F1DCA4")); c.fill()
def bench(c,x,y,w): [rbox(c,x-w/2,y-250+k*74,w,48,14,WOOD,8) for k in range(2)]; [rbox(c,x+d*w*.4-16,y-90,32,170,8,hx("4B4566"),7) for d in(-1,1)]; rbox(c,x-w/2-10,y-104,w+20,44,14,WD,8)
def scene(c,i,t):
    q=SG[i]["id"]; u=t-ST[i]; d=EN[i]-ST[i]; s=SG[i]; r=s["d"]; k=1 if s["t"]<t<s["t"]+s["d"]-.06 else 0; pop=lambda w:back(w/.2) if w>0 else .001
    if q=="a":
        hit=max(0,1-t/.4); f=sm((u-1.75)/.4); c.save(); cam(c,540+16*math.sin(t*50)*hit,lerp(900,1080,f),lerp(1,1.22,f)+.06*hit); audience(c,t); popcorn(c,540,1395,1.0,t,1); 
        tag(c,"You",250,1435,YOU); tag(c,"Stranger",838,1435,JU); c.restore()
        if f<.5: text(c,"EVERYONE CRIES",540,235,146,hx("BDEBFF"),"Anton",ol=26,sc=1+.12*hit,rot=-.02)
        else: text(c,"2 PEOPLE LAUGH",540,270,155,YOU,"Anton",ol=26,sc=pop(u-1.95),rot=-.02)
    elif q=="b1":
        theatre(c,t,lambda:(cam(c,560,965,1.08+.05*u/d),rbox(c,700,1160,180,70,16,hx("8A6BB8"),8),box(c,690,1140,200,34,16,PNK),king(c,390,1260,1.0,t,1,talk=k,cr=0),crown(c,790,1140,.85),tears(c,390,1260,1.0,t*.5,1,2)) )
        headback(c,450,1418,84,t); text(c,"FAREWELL...",540,210,170,CREAM,"Anton",ol=24,sc=pop(u+.1))
    elif q=="b2":
        gx=lerp(1330,790,sm(u/.75)) if u<1.0 else lerp(790,835,sm((u-1.55)/1.2)); got=u>1.12; dr=-1 if u<1.5 else 1
        def X(): cam(c,585,975,1.12); rbox(c,650,1160,180,70,16,hx("8A6BB8"),8); box(c,640,1140,200,34,16,PNK); king(c,390,1260,1.0,t,-1,cr=0); got or crown(c,740,1140,.85); goose(c,gx if not got or u>1.5 else 790,1270,1.0,dr,t,"crown" if got else None,walk=u<.75 or u>1.55,honk=1 if .95<u<1.4 else 0)
        theatre(c,t,X); headback(c,450,1418,84,t*2); text(c,"UM... GOOSE?" if not got else "CROWN: GONE",540,210,160,YOU if got else WH,"Anton",ol=24,sc=pop(u-(1.12 if got else .3)),rot=-.02)
    elif q=="c":
        for a,b,fn,x,dd in((0,"FFB02E",lambda:hero(c,270,1960,1.75,t,1,spin=5,mood="laugh",pose="ask"),0,1),(1,"22A38B",lambda:juno(c,810,1960,1.75,t,-1,mood="laugh",pose="ask"),540,-1)):
            c.save(); c.rectangle(x,0,540,H); c.clip(); c.new_path(); rays(c,"FF7E3D" if a==0 else "4FE0C0","A81F4F" if a==0 else "12506B",t*5,cx=270+540*a); fn(); c.restore()
        box(c,528,0,24,H,0,WH); box(c,520,0,8,H,0,LINE); box(c,552,0,8,H,0,LINE); z=1+.05*math.sin(t*26); text(c,"THE GOOSE!",540,480,225,WH,"Anton",ol=34,sc=pop(u+.05)*z,rot=-.04); pill(c,"same second",540,630,58,YOU,sc=pop(u-.3))
    elif q=="d1":
        c.save(); cam(c,540,900,1.02); audience(c,t,"angry","nerv","nerv","idle","idle",hd=-1,jd=1,bp="stop"); c.restore(); sweat(c,150,1010,2,t); sweat(c,930,1010,2,t,.5); text(c,"SHHH!!",540,330,270+0,RED,"Anton",ol=32,sc=pop(u+.03)*(1+.02*math.sin(t*50)),rot=-.04)
    elif q=="d2":
        z=sm(u/.5); c.save(); cam(c,540,lerp(900,1130,z),lerp(1,1.38,z)); audience(c,t,"angry","happy" if u>.75 else "n","happy" if u>.75 else "n","idle","idle",hd=1,jd=-1); popcorn(c,540,1395,1.0,t); c.restore(); box(c,0,0,W,H,0,hx("12062A"),.0)
        u>.35 and [ (c.save(),c.set_dash([34,26],-t*120),line(c,[(400,1015),(690,1015)],12,YOU),c.set_dash([]),c.restore()) ]; text(c,"WAIT...",540,330,230,WH,"Anton",ol=28,sc=pop(u)); 
    elif q=="e1":
        rays(c,"4A7BE8","14205C",t); box(c,0,1290,W,700,0,hx("0E1746")); box(c,0,1282,W,14,0,LINE); tv(c,540,640,.98*pop(u),t); scanner(c,265,1400,.82,t,YOU); scanner(c,815,1400,.82,t+.4,KIM)
        [line(c,[(540+d*150,815),(540+d*230,905)],14,WH) for d in(-1,1)]; text(c,"SAME VIDEOS",540,270,190,WH,"Anton",ol=26,sc=pop(u)); pill(c,"Parkinson et al., 2018 · 42 students scanned",540,360,36,LINE,WH)
    elif q=="e2":
        for y,b1,l,A,B,p1,p2 in((0,"1E8A63","FRIENDS",YOU,PNK,0,.22),(960,"5B2A6E","NOT SO CLOSE",YOU,SKY,0,2.4)):
            box(c,0,y,W,960,0,hx(b1))
        box(c,0,948,W,24,0,LINE); pill(c,"Parkinson et al., 2018 · drawing, not real data",540,105,36,LINE,WH)
        text(c,"FRIENDS",540,345,170,WH,"Anton",ol=24,sc=pop(u)); face(c,120,610,80,LEO); face(c,960,610,80,MAYA); wave(c,225,855,590,150,t,0,LEO); wave(c,225,855,604,150,t,.16,MAYA)
        text(c,"MORE ALIKE",540,880,110,GRN,"Anton",ol=20,sc=pop(u-.75)); text(c,"NOT SO CLOSE",540,1130,150,WH,"Anton",ol=24,sc=pop(u-.15)); face(c,120,1310,72,BO); face(c,960,1310,72,TEA); wave(c,225,855,1310,95,t,0,BO); wave(c,225,855,1310,95,t*1.3,2.4,TEA)
    elif q=="g":
        rays(c,"FFDE73","F0802F",t*2); w=u-.46*r; ch=w>0
        box(c,0,1330,W,700,0,hx("B9531E")); box(c,0,1322,W,14,0,LINE); goose(c,300,1400,1.15,1,t,"crown",walk=.25,honk=1 if ch and w<.4 else 0); c.save(); c.translate(810,1395); c.rotate(.13*math.sin(t*7)); c.new_path(); c.move_to(0,-330); c.curve_to(150,-320,190,0,0,0); c.curve_to(-190,0,-150,-320,0,-330); c.close_path(); c.set_source_rgb(*CREAM); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke(); [ell(c,a,b,14,11,hx("E8C79A")) for a,b in((-50,-120),(40,-200),(10,-70),(-20,-250),(66,-110))]; c.restore()
        text(c,"WHICH CAME FIRST?",540,270,138,WH,"Anton",ol=24,sc=pop(u)); 
        for n,(a,b,y,cc) in enumerate((("friends","alike",430,SKY),("alike","friends",590,GRN))):
            z=pop(u-(.08 if n==0 else .5*r)); c.save(); c.translate(540,y); c.scale(z,z); rbox(c,-400,-62,800,124,62,cc,9); text(c,a,-225,25,70,LINE); text(c,b,235,25,70,LINE); line(c,[(-50,0),(40,0)],16,LINE); poly(c,[(34,-32),(78,0),(34,32)],LINE); c.restore()
    elif q=="h1":
        rays(c,"8C6BFF","2A1470",t); box(c,0,1290,W,700,0,hx("1C0D52")); box(c,0,1282,W,14,0,LINE)
        for n,(x,cc) in enumerate(((190,LEO),(540,KIM),(890,TEA))): scanner(c,x,1390,.60*pop(u-.1*n),t+n*.3,cc)
        text(c,"SCANNED FIRST",540,280,180,WH,"Anton",ol=26,sc=pop(u)); pill(c,"Shen et al., 2025 · Nature Human Behaviour",540,370,36,LINE,WH)
        z=pop(u-.55*r); c.save(); c.translate(540,730); c.rotate(-.05); c.scale(z,z); rbox(c,-330,-150,660,290,36,WH,12); box(c,-330,-150,660,90,30,RED); text(c,"DAY 0",0,-78,78,WH,"Anton"); text(c,"never met",0,64,100,LINE,"Anton"); c.restore()
    elif q=="h2":
        grad(c,"2F1A7A","0F1440"); f=sm((u-.6)/1.9); cs=(PNK,GRN,SKY); mo=round(8*f)
        text(c,f"{mo} MONTHS LATER" if mo!=1 else "1 MONTH LATER",540,280,148,WH,"Anton",ol=26); pill(c,"same color = brains reacted alike · drawing, not real data",540,370,31,LINE,WH)
        A=((240,560),(560,1190),(880,640),(300,1240),(540,560),(860,980),(880,1290),(200,900),(560,880)); B=((255,590),(265,810),(440,690),(700,700),(880,850),(680,905),(430,1190),(640,1290),(300,1330))
        G=(0,0,0,1,1,1,2,2,2); P=[(lerp(a[0],b[0],f)+8*math.sin(t*3+n),lerp(a[1],b[1],f)+8*math.cos(t*2.6+n*2)) for n,(a,b) in enumerate(zip(A,B))]
        for a,b in((0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(6,7),(7,8),(6,8),(2,3),(5,7)): f>.55 and line(c,[P[a],P[b]],14 if G[a]==G[b] else 5,cs[G[a]] if G[a]==G[b] else WH,(f-.55)/.45*(1 if G[a]==G[b] else .45))
        for n,(x,y) in enumerate(P): face(c,x,y,74,cs[G[n]])
    elif q=="i":
        rays(c,"FF8FB0","8A2A6E",t*2); w=u-.3*r; box(c,0,1290,W,700,0,hx("5E1B52")); box(c,0,1282,W,14,0,LINE); hero(c,300,1470,1.12,t,1,mood="laugh" if w>0 else "n",pose="shrug",spin=2); maya(c,800,1470,1.08,t,-1,mood="n" if w<0 else "sly",pose="cross")
        text(c,"NOT A RULE",540,300,210,WH,"Anton",ol=28,sc=pop(u),rot=-.02); 
        if w>0: pill(c,"GOOSE 2!",300,560,80,YOU,sc=pop(w),rot=-.04); pill(c,"Again?!",790,600,74,WH,sc=pop(w-.45),rot=.04); z=pop(u-.72*r); c.save(); c.translate(550,850+8*math.sin(t*5)); c.scale(z*1.5,z*1.5); c.new_path(); c.move_to(0,52); c.curve_to(-92,-10,-56,-74,0,-28); c.curve_to(56,-74,92,-10,0,52); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(16); c.stroke_preserve(); c.set_source_rgb(*RED); c.fill(); c.restore()
    elif q in("j1","j2"):
        w=t-ST[ID["j1"]]; g2=q=="j2"; c.save(); f=sm(u/.25) if g2 else 0; cam(c,540,lerp(900,930,f),lerp(1,1.08,f)); park(c,t); bench(c,540,1290,760)
        c.save(); hero(c,330,1400,1.0,t,1,spin=1 if not g2 else 4,mood="n" if not g2 else "laugh",pose="idle" if not g2 else "ask"); juno(c,740,1400,1.0,t,-1 if not g2 else 1,mood="n" if not g2 else "laugh",pose="idle" if not g2 else "ask"); c.restore(); tag(c,"You",330,725,YOU); tag(c,"Friend",740,725,JU)
        gx=lerp(-160,1300,cl((w-.35)/3.0)); goose(c,gx,1790 if 0 else 1690,.95,1,t,"cone"); c.restore()
        if g2: text(c,"THE GOOSE!",540,480,222,YOU,"Anton",ol=32,sc=pop(u)*(1+.04*math.sin(t*26)),rot=-.04)
        pill(c,"8 months later",540,170,66,WH,sc=pop(w))
    else:
        rays(c,"FFC24A","E0356B",t*3); jy=-26*abs(math.sin(t*9)); juno(c,790,1800-26*abs(math.sin(t*9+1)),1.35,t,-1,mood="laugh",pose="think"); hero(c,300,1800+jy,1.4,t,1,spin=2,mood="laugh",pose="shrug")
        text(c,"WHO LAUGHS",540,300,205,WH,"Anton",ol=28,sc=pop(u)); text(c,"WITH YOU?",540,530,225,YOU,"Anton",ol=30,sc=pop(u-.45),rot=-.02); u>.6*r and pill(c,"SUBSCRIBE for brain tricks",540,690,48,RED,WH,sc=pop(u-.6*r))
def cover(c):
    c.save(); hall(c,1); c.restore(); rays(c,"7A3BD6","1E0B4A",.6); goose(c,775,1640,1.38,-1,.3,"crown",walk=.3,honk=1); hero(c,250,2060,1.75,.62,1,mood="laugh",pose="ask",spin=1); box(c,0,1700,W,300,0,LINE); box(c,0,1712,W,300,0,hx("742253")); box(c,0,1712,W,34,0,hx("E0A24B"))
    text(c,"WRONG",540,350,250,WH,"Anton",ol=30,rot=-.03); text(c,"MOMENT",540,600,240,YOU,"Anton",ol=30,rot=-.03)
KEY={"crying":hx("8FD8FF"),"two":YOU,"strangers":hx("A6EBD0"),"goose":YOU,"steals":RED,"angry":RED,"too":GRN,"same":YOU,"friends'":PNK,"alike":GRN,"friends":PNK,"before":YOU,"eight":YOU,"months":YOU,"closer":GRN,"rule":RED,"love":PNK,"worst":RED,"laughs":YOU,"brains":SKY}; CAP=[]
for s in SG:
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(cur)>=3 or len(" ".join(cur+[w]))>16 or cur[-1][-1] in ".,?!:"): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur); wt=[sum(len(w)+1.2 for w in x)+(3.5 if x[-1][-1] in ".,?!:" else 0) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
CC={"B":YOU,"K":hx("E9B8FF")}
def draw(t):
    f=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(f)
    if t>=T: cover(c)
    else:
        i=max(k for k in range(len(ST)) if t>=ST[k]); c.save(); scene(c,i,t); c.restore()
        for a,b,x,wh in CAP:
            if a-.06<=t<b+.03 and wh!="B":
                c.select_font_face("Poppins",0,1); c.set_font_size(92); ws=[c.text_extents(w+" ")[4] for w in x]; tw=sum(ws)-c.text_extents(" ")[4]; z=min(1,900/tw)*(.86+.14*back((t-a+.06)/.12)); c.save(); c.translate(540,1545); c.scale(z,z); X=-tw/2
                for w,ww in zip(x,ws): text(c,w,X,0,92,KEY.get(w.lower().strip(".,?!:"),WH) if wh=="N" else CC[wh],anchor=0,ol=13); X+=ww
                c.restore(); break
    a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4); return cv2.cvtColor(a,cv2.COLOR_BGRA2RGB)
def audio():
    m=open(R+"/long/001/music.py").read(); m=m[:m.index("part(0,")]; e={}; exec(m,e); e["g"]=np.random.default_rng(1010)
    add,mus,fx,q,sr,piano,bass,pad,noise,pluck,kick=[e[k] for k in("add","mus","fx","q","sr","piano","bass","pad","noise","pluck","kick")]; A=at; Dn=lambda i:SG[ID[i]]["d"]
    # original: a much too tragic film theme in E minor, interrupted by a waddling goose march; G major strum when the two find each other
    EM=[(40,(59,64,67)),(36,(60,64,67)),(45,(57,60,64)),(47,(59,63,66))]; GM=[(43,(59,62,67)),(50,(57,62,66)),(40,(59,64,67)),(48,(60,64,67))]
    def strings(m,d): x=q(d); F=440*2**((m-69)/12); vb=.006*np.sin(2*np.pi*5.2*x)*np.minimum(1,x*2); ph=2*np.pi*F*(x+np.cumsum(vb)/sr); return sum(np.sin(h*ph)/h**1.3 for h in range(1,6))*np.minimum(1,x/.12)*np.minimum(1,(d-x)/.15)
    def tragic(a,b,v=1):
        t=a;k=0;bt=60/76
        for_=((71,1),(79,2),(78,.5),(76,.5),(76,1),(74,.5),(72,2.5),(69,1),(76,2),(74,.5),(72,.5),(71,3))
        while t<b-.05: bs,ch=EM[k%4]; L=min(bt*4,b-t+.1); [add(mus,t,strings(x,L),.018*v) for x in(bs+12,)+ch]; add(mus,t,piano(bs,min(2.5,L)),.09*v); t+=bt*4; k+=1
        t=a
        for n,l in for_:
            if t>b-.1: break
            add(mus,t,strings(n,min(l*bt*1.03,b-t+.05)),.05*v); t+=l*bt
    def march(a,b,P=EM,bpm=132,v=1):   # tuba and bassoon waddle
        h=30/bpm; t=a;k=0; mel=(64,None,67,66,64,None,59,None,60,None,64,63,59,None,None,None)
        while t<b-.05:
            bs,ch=P[(k//8)%4]; w=v*min(1,(b-t)/.25)
            if k%2==0: add(mus,t,bass(bs+(7 if k%4==2 else 0)-(0),h*1.5),.15*w)
            else: [add(mus,t,pluck(x,.12),.045*w) for x in ch]
            x=mel[k%16]
            if x: y=q(h*.8); F=440*2**((x-69)/12); add(mus,t,np.tanh(2*np.sin(2*np.pi*F*y)+np.sin(4*np.pi*F*y))*np.exp(-y*9)*np.minimum(1,y*200),.05*w)
            t+=h;k+=1
    def strum(a,b,bpm,v=1,mel=1,dr=1,soft=0):
        h=30/bpm; t=a;k=0; ML=(83,None,86,83,None,79,81,None,81,None,78,81,None,74,None,None,79,None,83,79,None,76,78,79,76,None,79,84,83,None,81,None)
        while t<b-.05:
            bs,ch=GM[(k//8)%4]; w=v*min(1,(b-t)/.3)
            if k%8 in(0,3,6): add(mus,t,bass(bs,h*2),.10*w)
            if k%8 in(0,2,3,5,6,7): [add(mus,t+n*.012,pluck(x+(0 if k%2 else 12),.3),.034*w) for n,x in enumerate(ch)]
            if soft and k%8==0: [add(mus,t,pad(x,h*8+.3),.011*w) for x in ch]
            if dr and k%4==2: add(mus,t,noise(.08,45,1400,7000),.035*w*dr)
            if dr and k%8==0: add(mus,t,kick,.13*w*dr)
            x=ML[k%32]
            if x and mel: add(mus,t,pluck(x,.35),.075*w*mel)
            t+=h;k+=1
    tragic(-.0,A("a")+1.78,1.25); march(A("a")+1.85,A("b1")-.12,v=1); tragic(A("b1")-.08,A("b2")+.2,1.2); march(A("b2")+.3,A("c")-.1,v=1.1); march(A("c"),A("d1")-.1,GM,150,1)
    strum(A("d2")+.1,A("e1")-.1,92,.8,1,0,1); strum(A("e1")-.05,A("g")-.12,112,.85,.7,.8); march(A("g")-.05,A("h1")-.12,EM,120,.85); strum(A("h1")-.05,A("h2")-.05,104,.8,0,.6,1); strum(A("h2")-.05,A("i")-.1,104,1,.9,.8,1); strum(A("i")-.05,A("j1")-.15,112,.9,.8,.8); march(A("j1")-.02,A("j2")-.1,GM,132,.9); strum(A("j2"),T+.3,126,1.15,1,1.1,1)
    ir=e["g"].normal(size=int(sr*1.4))*np.exp(-q(1.4)*4); ir/=np.sqrt((ir**2).sum()); MU=mus+.24*e["fftconvolve"](mus,ir)[:len(mus)]
    wh=noise(.3,0,500,5000)*np.sin(np.pi*q(.3)/.3)**2; pop=np.sin(2*np.pi*(380*q(.1)+2600*q(.1)**2))*np.exp(-q(.1)*24); thud=np.sin(2*np.pi*(44*q(.5)+5*(1-np.exp(-q(.5)*22))))*np.exp(-q(.5)*8)
    def honk(t,v=.09,f0=310):
        for a,d in((0,.15),(.2,.26)): x=q(d); F=f0*(1+.25*np.exp(-x*30)-.12*x/d); p=2*np.pi*np.cumsum(F)/sr; s=sum(np.sin(h*p)*np.exp(-((h*f0-1050)/600)**2) for h in range(1,11)); add(fx,t+a,s*np.sin(np.pi*x/d)**.4,v)
    def slide(t,a,b,d,v): x=q(d); add(fx,t,np.sin(2*np.pi*np.cumsum(a*(b/a)**(x/d))/sr)*np.minimum(1,x*60)*np.minimum(1,(d-x)*20),v)
    def sob(t,f0,v): x=q(.42); F=f0*(1.15-.35*x/.42)*(1+.04*np.sin(2*np.pi*8*x)); p=2*np.pi*np.cumsum(F)/sr; add(fx,t,(np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3*p))*np.sin(np.pi*x/.42)**.7,v)
    def steps(a,b): 
        t=a
        while t<b: add(fx,t,noise(.05,70,300,1800),.09); t+=math.pi/10
    add(fx,0,thud,1.0); add(fx,0,noise(.25,16,300,3500),.2); [sob(.05+n*.24,(520,400,610,330,470,560)[n%6],.035) for n in range(7)]; add(fx,1.9,pop,.2)
    for i in("b1","d2","e1","e2","g","h1","h2","i","j1","k"): add(fx,A(i)-.15,wh,.07)
    steps(A("b2"),A("b2")+.75); honk(A("b2")+.9); add(fx,A("b2")+1.05,pop,.2); steps(A("b2")+1.5,A("c")-.1); add(fx,A("c")-.05,thud,.9); [add(fx,A("c")-.05+n*.06,piano(x,.5),.07) for n,x in enumerate((79,83,86))]
    sh=noise(.55,0,3000,9000); add(fx,A("d1")-.1,sh*np.sin(np.pi*q(.55)/.55)**.5,.16); add(fx,A("d1")-.05,thud,.6); [add(fx,A("d2")+.7+n*.09,piano(x,.7),.06) for n,x in enumerate((83,86,91))]
    [add(fx,A("e1")+n*.55,noise(.06,40,200,900),.12) for n in range(6)]; [add(fx,A("e1")+n*.275,np.sin(2*np.pi*880*q(.05))*np.minimum(1,(.05-q(.05))*90),.018) for n in range(12)]; add(fx,A("e2")+.68,pop,.17)
    add(fx,A("g"),pop,.14); add(fx,A("g")+.5*Dn("g")-.05,pop,.17); honk(A("g")+.46*Dn("g")-.05,.05,340); add(fx,A("h1")+.55*Dn("h1")-.05,thud,.5); [add(fx,A("h2")+.55+n*.23,pluck(67+(0,2,4,7,9,12,14,16)[n],.3),.07) for n in range(8)]
    add(fx,A("i")-.05,thud,.4); add(fx,A("i")+.3*Dn("i")-.05,pop,.17); add(fx,A("i")+.3*Dn("i")+.4,pop,.14); add(fx,A("i")+.72*Dn("i")-.05,pop,.14); steps(A("j1")+.3,A("j2")+1.1); honk(A("j1")+Dn("j1")+.05,.09); add(fx,A("j2")-.05,thud,.9); [add(fx,A("j2")-.05+n*.06,piano(x,.5),.07) for n,x in enumerate((79,83,86,91))]
    add(fx,A("k")+.4,pop,.16); add(fx,A("k")+.6*Dn("k"),pop,.14); honk(T-.62,.06,360)
    v,_=sf.read("voice.wav"); n=int((T+.45)*sr); v=np.pad(v,(0,max(0,n-len(v))))[:n]; env_=np.sqrt(e["fftconvolve"](v**2,np.ones(int(sr*.25))/int(sr*.25),'same').clip(0)); bed=np.pad(MU,(0,n))[:n]*(1-.5*np.minimum(1,env_/.05))*float(os.environ.get("BED",.6))
    r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); on=env_>.03; print("voice over music dB",round(r(v[on])-r(bed[on]),1))
    for s in SG: a,b=int(s["t"]*sr),int((s["t"]+s["d"])*sr); print(s["id"],round(r(v[a:b])-r(bed[a:b]),1),end=" ")
    o=v+bed+np.pad(fx,(0,n))[:n]*.8; o[-int(sr*.4):]*=np.linspace(1,0,int(sr*.4)); o=np.tanh(o*1.5); sf.write("mix.wav",o/abs(o).max()*.89,sr)
if __name__=="__main__":
    if argv[1]=="stills":
        ts=[float(x) for x in argv[2:]] or [0,.5,1,2.0,2.8]+[ST[k]+(EN[k]-ST[k])*z for k in range(1,len(ST)) for z in(.35,.9)]+[T]; im=[cv2.resize(draw(x),(330,587),interpolation=cv2.INTER_AREA) for x in ts]
        while len(im)%6: im.append(np.zeros_like(im[0]))
        for p in range(0,len(im),12): cv2.imwrite(f"s{p//12}.jpg",cv2.cvtColor(np.vstack([np.hstack(im[k:k+6]) for k in range(p,min(p+12,len(im)),6)]),cv2.COLOR_RGB2BGR))
    elif argv[1]=="audio": audio()
    else:
        audio(); out="wrong-moment.mp4"
        p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i mix.wav -af loudnorm=I=-15:TP=-1.5 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest tmp.mp4".split(),stdin=subprocess.PIPE)
        for n in range(int(T*30)+14): p.stdin.write(draw(n/30 if n<int(T*30) else T).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename("tmp.mp4",out)
