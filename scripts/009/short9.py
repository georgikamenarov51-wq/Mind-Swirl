# Short 9: the homework monster, procrastination as escaping a feeling (Pychyl et al. 2000; Sirois & Pychyl 2013; Eckert et al. 2016). Work folder with voice.wav + tl.json:  python3 short9.py stills [times] | audio | render
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); R=HERE+"/../.."; argv=sys.argv
_f=__file__; __file__=R+"/scripts/008/short8.py"; exec(open(__file__).read().split("def cabin(")[0]); __file__=_f; HERE=os.path.dirname(os.path.abspath(_f))
FUR,FURD,FURL=hx("7A55F0"),hx("4B2FB0"),hx("B39CFF"); INK=hx("2B2350"); TEALN,TEALD=hx("12505C"),hx("0A2E3A")
def rbox(c,x,y,w,h,r,col,ol=8): box(c,x-ol,y-ol,w+2*ol,h+2*ol,r+ol,LINE); box(c,x,y,w,h,r,col)
def mon(c,x,y,s,t,mood="scary",talk=0,look=0,arms="up",sticker=None,cut=None):    # the feeling: furry, pencil horns, odd eyes. bottom centre x,y; about 760 high at s=1
    br=math.sin(t*2.2)*8; c.save(); c.translate(x,y); c.scale(s,s)
    if cut is not None: c.rectangle(-3000,-3000,6000,3000+cut); c.clip(); c.new_path()
    def arm(d):
        P=dict(up=[(d*270,-330),(d*430,-420),(d*400,-640+14*math.sin(t*6))],down=[(d*280,-330),(d*380,-200),(d*330,-90)],hug=[(d*280,-330),(d*330,-190),(d*70,-180)],wave=[(d*270,-330),(d*420,-400),(d*(430+20*math.sin(t*9)),-600)])[arms]
        line(c,P,96,LINE); line(c,P,74,FURD if arms!="hug" else FURL)
        if arms in("up","wave"):
            for k in(-1,0,1): poly(c,[(P[2][0]+k*32-15,P[2][1]-34),(P[2][0]+k*32+15,P[2][1]-34),(P[2][0]+k*40,P[2][1]-92)],WH,7)
    if arms!="hug": arm(-1); arm(1)
    for d in(-1,1):   # pencil horns
        c.save(); c.translate(d*165,-650+br); c.rotate(d*.32); rbox(c,-32,-150,64,190,4,hx("FFB02E"),9); box(c,-10,-150,20,190,0,hx("FFD27A")); poly(c,[(-41,-150),(41,-150),(0,-245)],hx("FBE0B8"),9); poly(c,[(-15,-212),(15,-212),(0,-245)],LINE); c.restore()
    n=46; pts=[]
    for k in range(n*2):
        a=k/n*math.pi; r=1+(.055 if k%2 else -.012)*(1+.35*math.sin(t*5+k*1.3)); X=330*math.copysign(abs(math.cos(a))**.8,math.cos(a))*r; Y=-350+br*.5+(350+br*.5)*math.copysign(abs(math.sin(a))**.8,math.sin(a))*r; pts.append((X,min(Y,14)))
    poly(c,pts,FUR,13); ell(c,0,-190,215,165,FURL)
    for k in range(9): a=.5+k*.27; X=-240+k*60; line(c,[(X,-430+30*math.sin(k*2)),(X+9,-404+30*math.sin(k*2))],9,FURD) if k not in(3,4,5) else 0
    ey=-520+br; bl=.1 if (t+1)%3.3<.1 else 1
    for ex,r in((-105,92),(110,70)):
        c.save(); c.translate(ex,ey); c.scale(1,bl); circ(c,0,0,r,WH,11); rr_=.40 if mood=="scary" else .56; circ(c,look*r*.36,(6 if mood!="sad" else 16),r*rr_,LINE); circ(c,look*r*.36-r*.14,-r*.16,r*.13,WH); c.restore()
    if mood=="scary": line(c,[(-215,ey-120),(-40,ey-62)],30,LINE); line(c,[(200,ey-104),(52,ey-56)],30,LINE)
    if mood=="sad": line(c,[(-205,ey-82),(-80,ey-128)],24,LINE); line(c,[(190,ey-66),(90,ey-108)],24,LINE); sweat(c,-150,ey+100,2.2,t*.7)
    my=-335+br; op=.35+.65*abs(math.sin(t*15)) if talk else (.75 if mood=="scary" else 0)
    if op:
        c.save(); c.translate(0,my); w=170 if mood=="scary" else 90; h=92*op if mood=="scary" else 60*op; c.new_path(); c.move_to(-w,-30); c.curve_to(-w*.5,-10,w*.5,-10,w,-30); c.curve_to(w*.8,h*1.5,-w*.8,h*1.5,-w,-30); c.close_path(); c.set_source_rgb(*hx("2A0F3E")); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke()
        if mood=="scary": [poly(c,[(a-24,-19),(a+24,-19),(a,24)],WH,5) for a in(-105,-40,40,105)]
        c.restore()
    else:
        c.new_path(); c.set_source_rgb(*LINE); c.set_line_width(16); c.set_line_cap(1); c.arc(0,my+(30 if mood=="sad" else -30),58,(1.2 if mood=="sad" else .15)*math.pi,(1.8 if mood=="sad" else .85)*math.pi); c.stroke()
    if arms=="hug": arm(-1); arm(1)
    if sticker: z=back(sticker); c.save(); c.translate(60,-150); c.rotate(-.08); c.scale(z,z); rbox(c,-190,-105,380,220,22,WH,10); box(c,-190,-105,380,82,22,RED); text(c,"HELLO, I'M",0,-42,58,WH); text(c,"SCARED",0,86,112,LINE,"Anton"); c.restore()
    c.restore()
def clock(c,x,y,s,h,u=9): 
    z=back(u/.2); c.save(); c.translate(x,y); c.scale(s*z,s*z); rbox(c,-190,-82,380,164,34,hx("241B3F"),12); text(c,h,0,42,106,hx("6EFFC0"),"Anton"); c.restore()
def paper(c,x,y,s,rot=0,lines=(),ph=0,blank=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rbox(c,-230,-290,460,580,10,hx("FFFDF4"),11); text(c,"ESSAY",0,-200,84,INK,"Anton"); [box(c,-190,-120+k*78,380,5,0,hx("BFD0EA")) for k in range(5)]; [text(c,l,-185,-132+k*78,42,hx("3B49C9"),anchor=0) for k,l in enumerate(lines)]; c.restore()
def night_room(c,t,snow=1):
    grad(c,"1A6B78","0C3542")
    for n in range(7): box(c,n*170-30,0,85,1290,0,WH,.035)
    rbox(c,90,520,300,360,12,hx("16245A"),14); circ(c,310,610,40,hx("FFF0B8"))
    c.save(); c.rectangle(90,520,300,360); c.clip(); c.new_path(); [circ(c,90+(n*67+math.sin(t+n)*14)%300,520+(n*91+t*(50+n%3*18))%360,6,WH) for n in range(18)]; c.restore(); box(c,234,520,12,360,0,LINE); box(c,90,694,300,12,0,LINE); box(c,70,876,340,30,8,WOOD)
    rbox(c,700,640,290,24,6,WOOD,8); [rbox(c,716+n*44,640-h-8,30,h,4,cc,6) for n,(h,cc) in enumerate(((130,RED),(110,YOU),(140,GRN),(100,PNK),(125,SKY)))]
    box(c,0,1290,W,700,0,hx("5A3550")); box(c,0,1280,W,16,0,LINE); [box(c,0,1400+n*120,W,5,0,hx("472843")) for n in range(5)]
def table_(c,y,x=60,w=960):
    for q in(x+50,x+w-90): rbox(c,q,y+40,40,700,4,WD,8)
    rbox(c,x,y,w,56,14,WOOD,11); box(c,x+8,y+34,w-16,18,6,WD)
def lamp(c,x,y,on=1):
    if on: c.save(); g=C.RadialGradient(x-90,y-250,20,x-90,y-230,430); g.add_color_stop_rgba(0,1,.85,.5,.6); g.add_color_stop_rgba(1,1,.8,.4,0); c.set_source(g); c.paint(); c.restore()
    line(c,[(x,y),(x+50,y-180),(x-50,y-300)],26,LINE); line(c,[(x,y),(x+50,y-180),(x-50,y-300)],12,ORG); rbox(c,x-60,y-22,120,22,10,ORG,8); poly(c,[(x-30,y-350),(x-120,y-300),(x-150,y-200),(x+10,y-250)],ORG,10)
def behind(c,y,f): c.save(); c.rectangle(-900,-900,3000,900+y); c.clip(); c.new_path(); f(); c.restore()
def sock(c,x,y,s,col,face,t):
    c.save(); c.translate(x,y); c.rotate(.09*math.sin(t*3+x)); c.scale(s,s)
    c.new_path(); c.move_to(-60,0); c.line_to(60,0); c.line_to(60,210); c.curve_to(60,240,150,240,160,290); c.curve_to(165,350,40,350,-20,320); c.curve_to(-70,290,-60,240,-60,0); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(11); c.stroke(); box(c,-54,6,108,38,0,WH); box(c,-12,-34,24,62,6,LINE); box(c,-6,-28,12,50,3,WOOD)
    for e in(-22,28): circ(c,e,120,11,LINE) if face!="z" else line(c,[(e-13,120),(e+13,120)],8,LINE)
    c.new_path(); c.set_line_width(8); c.set_source_rgb(*LINE)
    if face in("s","a"): c.arc(3,178,22,1.15*math.pi,1.85*math.pi)
    elif face=="h": c.arc(3,145,26,.1*math.pi,.9*math.pi)
    else: c.arc(3,160,12,0,7)
    c.stroke()
    if face=="a": line(c,[(-42,88),(-10,104)],9,LINE); line(c,[(48,88),(18,104)],9,LINE)
    c.restore()
def penguin(c,x,y,s,t,xr=0):
    c.save(); c.translate(x,y); c.scale(s,s); K=hx("2A3350")
    for d in(-1,1): ell(c,d*62,0,58,22,ORG,9); ell(c,d*175,-250,38,130,K,9,d*(.35+.12*math.sin(t*6)))
    ell(c,0,-230,175,235,K,11); ell(c,0,-190,125,185,WH); circ(c,0,-440,115,K,11); ell(c,-42,-430,48,58,WH); ell(c,42,-430,48,58,WH); circ(c,-30,-430,13,LINE); circ(c,30,-430,13,LINE); poly(c,[(-28,-404),(28,-404),(0,-368)],ORG,8)
    if xr:
        for d in(-1,1): p=[(d*40,-165),(d*105,-110),(d*62,-20)]; line(c,p,30,LINE); line(c,p,16,hx("7DF3FF")); circ(c,d*105,-110,24+3*math.sin(t*9),hx("FF5A9E"),7)
    c.restore()
def student(c,who,x,y,s,t,dir,**k): (leo if who=="leo" else kim if who=="kim" else zed)(c,x,y,s,t,dir,**k)
def pager(c,x,y,s,l,t,ring=1,l2="HOW DO YOU FEEL?"):
    w=.05*math.sin(t*46)*ring; c.save(); c.translate(x,y); c.rotate(w); c.scale(s,s)
    if ring: 
        for d in(-1,1):
            for r in(330,390): c.new_path(); a0=0 if d>0 else math.pi; c.arc(0,0,r,a0-.38,a0+.38); c.set_source_rgb(*YOU); c.set_line_width(18); c.set_line_cap(1); c.stroke()
    rbox(c,-270,-165,540,330,46,hx("33385C"),13); rbox(c,-220,-120,440,160,14,hx("BFE88B"),8); text(c,l,0,-22,92,hx("1E3A1C"),"Anton"); text(c,l2,0,24,36,hx("1E3A1C")); [circ(c,-130+n*130,100,32,(RED,GREY,GRN)[n],8) for n in range(3)]; c.restore()
def scene(c,i,t):
    global ND
    ND=lambda x,t:0
    q=SG[i]["id"]; u=t-ST[i]; d=EN[i]-ST[i]; s=SG[i]; k=1 if s["t"]<t<s["t"]+s["d"]-.06 else 0; v=lambda w:k if s["who"]==w else 0; r=s["d"]
    if q=="a":
        hit=max(0,1-t/.4); night_room(c,t); c.save(); cam(c,540+20*math.sin(t*55)*hit,900+16*math.cos(t*47)*hit,1.06+.07*u/d)
        z=.93+.07*back((t+.1)/.3)+.02*u; behind(c,1130,lambda:mon(c,540,1190,1.02*z,t,"scary",look=.1,talk=1 if t<.9 else 0)); table_(c,1120); paper(c,790,1118,.36,-.2)
        hero(c,540,1950,1.22,t,1 if int(t/.8)%2==0 else -1,mood="nerv",pose="think",spin=5); sweat(c,400,1270,2.2,t); sweat(c,690,1270,2.2,t,.5); tag(c,"You",300,1330,YOU); c.restore()
        text(c,"NOT LAZY.",540,235,200,WH,"Anton",ol=26,sc=1+.1*hit,rot=-.03); u>.95 and text(c,"HIDING.",540,455,230,YOU,"Anton",ol=28,sc=back((u-.95)/.18),rot=-.03)
    elif q in("b1","b2"):
        w=t-ST[ID["b1"]]; night_room(c,t); c.save(); m2=q=="b2"; cam(c,lerp(540,600,cl(u/.2)) if m2 else 540,1000,1.05+.06*w if not m2 else 1.28); 
        behind(c,1130,lambda:hero(c,330,1560,1.15,t,1,mood="n" if not m2 else "nerv",pose="think" if not m2 else "stop",spin=1 if not m2 else 4))
        g=0 if not m2 else sm(u/.25); 
        if m2: behind(c,1125,lambda:mon(c,760,1180,.12+.60*back(u/.28),t,"scary",look=-.8,talk=v("M"),arms="wave"))
        table_(c,1120); lamp(c,140,1118)
        if not m2:   # blank paper, eyes open on it
            paper(c,700,900,.75,.03*math.sin(t*3)); e=sm((w-1.15)/.15)
            if e: [ell(c,x,935,34,34*e,WH,8) or circ(c,x-8,937,14*e+.1,LINE) for x in(655,745)]
        c.restore(); 
        if not m2: clock(c,540,300,1.25,"7:00 PM",u+.1)
        else: text(c,"IT'LL BE BAD",540,330,205,FURL,"Anton",ol=26,sc=back(u/.2),rot=-.03)
    elif q=="b3":
        rays(c,"9BE86B","1E8A5A",t*4); [box(c,0,(n*257+int(t*30)*83)%1500,W,9,0,WH,.25) for n in range(8)]; x=lerp(330,560,sm(u/d)); c.save(); c.translate(x,1480); c.rotate(.10+.05*math.sin(t*18)); hero(c,0,30*abs(math.sin(t*12))*-1,1.35,t,1,mood="happy",pose="ask",talk=v("Y"),spin=2)
        c.translate(245,-505); c.rotate(.18*math.sin(t*16)); line(c,[(0,-330),(0,400)],34,LINE); line(c,[(0,-330),(0,400)],18,WOOD); poly(c,[(-60,390),(60,390),(110,540),(-110,540)],YOU,11); [line(c,[(a*.6,420),(a,530)],6,hx("B8860B")) for a in(-60,-20,20,60)]; c.restore()
        text(c,"CLEAN ROOM",540,290,190,WH,"Anton",ol=24,sc=back(u/.18),rot=-.03); u>.5 and text(c,"FIRST!",540,480,190,YOU,"Anton",ol=24,sc=back((u-.5)/.18),rot=-.03)
        mon(c,935,1480,.22,t,"scary",look=-1,arms="down")
    elif q=="c1":
        grad(c,"FFB3D1","E0608F"); box(c,0,1390,W,600,0,hx("A83B69")); box(c,0,1382,W,14,0,LINE); clock(c,540,190,1.1,"8:00 PM",u+.05)
        c.new_path(); c.move_to(-20,470); c.curve_to(300,520,780,520,1100,470); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke()
        for n,(x,cc,f,l) in enumerate(((140,GRN,"h","happy"),(390,SKY,"s","sad"),(640,RED,"a","angry"),(890,WH,"z","sleepy"))):
            w=u-.25-n*.45
            if w>0: c.save(); c.translate(0,-120*(1-back(w/.2))); sock(c,x,512,.92,cc,f,t); text(c,l,x+30,915,62,WH,ol=11); c.restore()
        hero(c,540,1640,1.12,t,1 if int(u/.45)%2 else -1,mood="happy",pose="think",spin=1)
        mon(c,170,1480,.30,t,"scary",look=.8,arms="down")
    elif q in("c2","c3"):
        grad(c,"11173F","2B2F7A"); w=t-ST[ID["c2"]]; c3=q=="c3"
        g=C.RadialGradient(540,780,60,540,800,760); g.add_color_stop_rgba(0,.5,.95,1,.55); g.add_color_stop_rgba(1,.4,.8,1,0); c.set_source(g); c.paint()
        if not c3:
            box(c,0,1330,W,600,0,hx("6A3FA0")); box(c,0,1322,W,14,0,LINE); rbox(c,180,900,720,200,70,WH,12); hero(c,540,1700,1.25,t,1,mood="nerv",pose="idle",spin=1); rbox(c,330,1200,420,280,26,hx("20264A"),12); box(c,352,1222,376,236,12,hx("BFF6FF")); mon(c,930,1330,.42,t,"scary",look=-.9,arms="down"); clock(c,540,300,1.25,"9:00 PM",u+.05)
        else:
            rbox(c,90,440,900,860,50,hx("20264A"),14); box(c,125,475,830,790,26,hx("C9F4FF")); box(c,125,1080,830,185,26,WH); penguin(c,540,1165,1.02,t,1 if u>.6 else 0); 
            if u>.75: c.save(); c.translate(800,900); c.rotate(.12); z=back((u-.75)/.2); c.scale(z,z); text(c,"YES.",0,0,150,hx("FF5A9E"),"Anton",ol=18); c.restore()
            text(c,"KNEES?",540,340,230,WH,"Anton",ol=26,sc=back(u/.18),rot=-.03); hero(c,540,2250,1.35,t,1,mood="n",pose="idle",spin=1) if 0 else None
            mon(c,540,2090,.60,t,"scary",look=0,arms="up")
    elif q=="d1":
        dn=.5*r; back_=u>.62*r; grad(c,*(("7FE7E0","FFE9A8") if not back_ else ("355C7D","6C5B7B"))); circ(c,860,520,100,hx("FFF3B0") if not back_ else hx("8C86A8")); box(c,0,1180,W,800,0,hx("F6CF8B") if not back_ else hx("8A7278")); ell(c,540,1180,900,40,hx("35B7D6") if not back_ else hx("3B5F80"))
        text(c,"PHEW." if not back_ else "...FOR A MINUTE",540,330,270 if not back_ else 150,WH,"Anton",ol=26,sc=back((u if not back_ else u-.62*r)/.2),rot=-.03)
        gr=lerp(.42,.13,sm(u/.8)) if not back_ else lerp(.13,.75,sm((u-.62*r)/.9)); mon(c,lerp(840,800,cl(gr)),1400,gr,t,"scary",look=-1,arms="up")
        c.save(); c.translate(330,1500); c.rotate(-.12); hero(c,0,0,1.15,t,-1 if not back_ else 1,mood="happy" if not back_ else "nerv",pose="wave" if not back_ else "stop",spin=.6 if not back_ else 4); c.restore()
        if not back_: hh=1500-520*1.15; c.save(); c.translate(229,935); rbox(c,-112,-32,92,54,20,LINE,2); rbox(c,-4,-32,92,54,20,LINE,2); line(c,[(-30,-12),(8,-12)],12,LINE); line(c,[(-92,-18),(-70,-18)],8,WH); line(c,[(14,-18),(36,-18)],8,WH); c.restore()
    elif q=="d2":
        g=C.RadialGradient(540,800,60,540,800,1200); g.add_color_stop_rgb(0,*hx("F0457E")); g.add_color_stop_rgb(1,*hx("2A0A33")); c.set_source(g); c.paint(); sh=14*max(0,1-u/.4); mon(c,540+sh*math.sin(t*60),1560,1.32+.10*u,t,"scary",look=0,talk=v("M"),arms="up"); text(c,"I GREW.",540,330,250,WH,"Anton",ol=28,sc=back(u/.16),rot=-.03)
    elif q=="e1":
        grad(c,"FFE08A","FF9B54"); box(c,0,1330,W,700,0,hx("6FBF5F")); box(c,0,1322,W,14,0,LINE)
        rbox(c,60,900,960,430,6,hx("F3E3C5"),10); poly(c,[(20,900),(1060,900),(540,720)],hx("C95B4B"),12); [rbox(c,120+n*160,980,70,300,34,hx("9CC9E8"),7) for n in range(6)]
        for n,(w_,x) in enumerate((("kim",200),("leo",540),("zed",880))): student(c,w_,x,1500,.86,t,1 if n<2 else -1,mood="n" if n!=1 else "nerv",pose="think"); c.save(); c.translate(x+(58 if n<2 else -58),1500-.86*300); pager(c,0,0,.16,"",t+n,0,""); c.restore()
        day=1+min(4,int(u/(r/5.3))); pager(c,540,590,1.02,f"DAY {day} OF 5",t,1 if (u%(r/5.3))<.45 else 0); text(c,"45 STUDENTS",540,240,175,WH,"Anton",ol=24,sc=back(u/.2)); box(c,265,280,550,66,33,LINE); text(c,"Pychyl et al., 2000",540,327,44,WH)
    elif q=="e2":
        g_=u>.66*r; nice=u>.36*r
        if not g_:
            grad(c,"FF8D7A","B5304A"); box(c,540,0,540,H,0,hx("FFC96B") if nice else hx("5A2036")); box(c,532,0,16,H,0,LINE); text(c,"HARD",270,330,190,WH,"Anton",ol=24,sc=back(u/.2))
            for n in range(6): rbox(c,95+(n%2)*26,1230-n*92,330,76,8,(SKY,YOU,VIO,GRN,ORG,PNK)[n],9); box(c,115+(n%2)*26,1244-n*92,40,48,0,WH)
            text(c,"?!",270,690,170,WH,"Anton",ol=20); nice or text(c,"OR...",810,850,170,hx("C48A9C"),"Anton")
            if nice:
                w=u-.36*r; text(c,"NICER",810,330,190,WH,"Anton",ol=24,sc=back(w/.2)); z=back(w/.25); c.save(); c.translate(870,640); c.scale(z,z); poly(c,[(-75,20),(75,20),(0,210)],WOOD,10); [circ(c,a,b,66,cc,10) for a,b,cc in((-46,-10,PNK),(46,-10,WH),(0,-86,hx("8A4B2A")))]; circ(c,0,-160,24,RED,8); c.restore()
            x=lerp(270,800,sm((u-.36*r)/.35)); y=1480-160*math.sin(math.pi*sm((u-.36*r)/.35)); leo(c,x,y,.98,t,1,mood="nerv" if not nice else "happy",pose="think" if not nice else "wave")
        else:
            w=u-.66*r; grad(c,"5A6E86","27313F"); [line(c,[((n*131)%1080,(n*211+t*1300)%1900),((n*131)%1080-14,(n*211+t*1300)%1900+70)],6,hx("A9D3F2"),.6) for n in range(26)]; leo(c,540,1500,1.15,t,1,mood="sad",pose="cross"); [ell(c,540+a,b,rr0,rr0*.7,hx("33394F"),0) for a,b,rr0 in((-170,700,150),(0,650,200),(170,700,150))]; text(c,"GUILT",540,330,300,hx("BFD9F2"),"Anton",ol=30,sc=back(w/.18),rot=-.03)
    elif q=="f":
        tw=.52*r; rev=u>tw; w=u-tw; grad(c,*(("8FD6FF","E8F6FF") if not rev else ("24104A","7A2E8F"))); off=(t*900)%270
        [circ(c,(n*270-off*.4)%1350-120,1290,150+n%3*50,hx("7CCB6B") if not rev else hx("3A1C63")) for n in range(6)]; box(c,0,1290,W,700,0,hx("4B5270") if not rev else hx("1B1033")); box(c,0,1282,W,14,0,LINE); [box(c,n*270-off,1420,150,22,8,WH) for n in range(6)]
        if not rev: paper(c,215,980+14*math.sin(t*4),.62,-.06); [circ(c,x,990+14*math.sin(t*4),13,LINE) for x in(190,240)]; text(c,"THE WORK?",540,330,220,WH,"Anton",ol=26,sc=back(u/.2)); z=sm((u-.6*tw)/.2); z and line(c,[(150,270),(150+780*z,270-0*z)],28,RED)
        else: mon(c,265,1330,.98+.04*math.sin(t*10),t,"scary",look=1,arms="up"); text(c,"A FEELING",540,330,230,YOU,"Anton",ol=28,sc=back(w/.18),rot=-.03)
        c.save(); c.translate(790,1480-46*abs(math.sin(t*11))); c.rotate(.16+.06*math.sin(t*11)); hero(c,0,0,1.0,t,1,mood="nerv",pose="shrug",spin=5); c.restore(); sweat(c,690,960,2,t)
    elif q in("g1","g2"):
        w=t-ST[ID["g2"]]; g2=q=="g2"; g=C.RadialGradient(540,1000,80,540,1000,1000); a,b=(("4A7FB5","0B1530") if not g2 else ("FFB59A","5B3A8C")); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint(); ell(c,540,1450,520,90,hx("FFF0C8")); 
        z=1.05 if not g2 else lerp(1.05,.56,sm(w/1.0)); mon(c,720 if not g2 else lerp(720,740,cl(w)),1450,z,t,"scary" if not g2 else "sad",look=-.8,talk=v("M"),arms="down" if not g2 else "hug")
        hero(c,265,1460,1.12,t,1,mood="n" if not g2 else ("nerv" if w<.5 else "n"),pose="ask",talk=v("Y"),spin=1)
        if not g2: text(c,"WHAT ARE",540,270,210,WH,"Anton",ol=26,sc=back(u/.2)); u>.35 and text(c,"YOU?",540,500,240,YOU,"Anton",ol=28,sc=back((u-.35)/.2))
        else: text(c,"I'M SCARED",540,330,225,FURL,"Anton",ol=26,sc=back((w-.05)/.25) if w>.05 else .001); w>.75 and text(c,"it won't be good enough",540,430,66,WH,ol=12)
    elif q=="h1":
        two=u>.50*r; w=u-.50*r; rays(c,*(("FFB45C","D94F6B") if not two else ("6FE3C4","127A8C")),t*2)
        if not two: mon(c,610,1500,1.0,t,"sad" if u<.9 else "happy",look=-.3,arms="down",sticker=cl((u-.45)/.2)+.001 if u>.45 else None); hero(c,170,1500,.95,t,1,mood="happy",pose="ask",spin=1); text(c,"1. NAME IT",540,330,240,WH,"Anton",ol=28,sc=back(u/.2),rot=-.02)
        else:
            text(c,"2. TINY STEP",540,330,215,WH,"Anton",ol=28,sc=back(w/.2),rot=-.02)
            for n in range(4): hh=(45,420,650,860)[n] if n else 45; x=(430,620,790,950)[n]; rbox(c,x,1420-hh,(180,165,155,200)[n],hh+20,6,YOU if n==0 else hx("2B94A3"),10)
            box(c,0,1430,W,600,0,hx("0D5563")); box(c,0,1422,W,14,0,LINE); j=sm((w-.45)/.3); hero(c,lerp(230,520,j),1440-45*j-110*math.sin(math.pi*j),.92,t,1,mood="n" if j<1 else "happy",pose="think" if j<1 else "wave",spin=1); mon(c,130,1440,.24,t,"happy",look=1,arms="down")
        text(c,"training to handle bad feelings helped: Eckert et al., 2016",540,420,34,WH,ol=8)
    elif q in("h2","h3","h4"):
        L=["The moon is very","moon."]; w=t-ST[ID["h2"]]; night_room(c,t); c.save()
        if q=="h2": cam(c,560,960,1.12)
        elif q=="h3": cam(c,700,990,1.42)
        else: cam(c,540,960,1.08)
        lamp(c,150,1118); behind(c,1130,lambda:hero(c,330,1560,1.15,t,1,mood="happy",pose="ask" if q!="h3" else "idle",talk=v("Y"),spin=.8)); table_(c,1120)
        n=int(cl((w-.35)/1.3)*len(" ".join(L))); a=L[0][:n]; b=L[1][:max(0,n-len(L[0])-1)]
        ex=["It is also far.","Cows like it."][: (0 if q!="h4" else 1+(u>.6))]
        paper(c,745,860 if q!="h3" else 860,.86,.02,[x for x in(a,b,*ex) if x]); 
        if q=="h2": e=min(1,(w-.35)/1.3); c.select_font_face("Poppins",0,1); c.set_font_size(42); xx=590+.86*c.text_extents(b or a)[4]; yy=742+(67 if b else 0); c.save(); c.translate(xx,yy); c.rotate(.6+.1*math.sin(t*30)); rbox(c,-14,-190,28,150,3,YOU,7); poly(c,[(-19,-42),(19,-42),(0,0)],hx("FBE0B8"),7); c.restore()
        mon(c,935 if q!="h3" else 925,1122,.20 if q=="h2" else .24,t,"happy" if q!="h3" else "n",look=-.9,talk=v("M"),arms="down" if q!="h4" else "wave"); c.restore()
        if q=="h2": text(c,"ONE BAD",540,240,190,WH,"Anton",ol=26,sc=back(u/.2)); u>.4 and text(c,"SENTENCE",540,430,190,YOU,"Anton",ol=26,sc=back((u-.4)/.2))
        elif q=="h3": text(c,"WOW. THAT IS BAD.",540,330,138,FURL,"Anton",ol=22,sc=back(u/.18))
        else: text(c,"I KNOW!",540,330,270,YOU,"Anton",ol=28,sc=back(u/.18),rot=-.03)
    else:
        rays(c,"C8F56B","2F9A4E",t*2); hero(c,460,1760,1.5,t,1,mood="sly" if u<1 else "happy",pose="ask",spin=1); mon(c,890,1420,.40,t,"happy",look=-.2,arms="wave")
        text(c,"WHAT ARE YOU",540,240,180,WH,"Anton",ol=25,sc=back(u/.2)); u>.45 and text(c,"HIDING FROM?",540,430,172,YOU,"Anton",ol=27,sc=back((u-.45)/.2),rot=-.02)
        if u>1.15: c.save(); c.translate(540,600); z=back((u-1.15)/.2); c.scale(z,z); box(c,-385,-50,770,100,50,LINE); box(c,-377,-42,754,84,42,RED); text(c,"SUBSCRIBE for brain tricks",0,17,50,WH); c.restore()
def cover(c):
    rays(c,"D6FF7A","1F9A5C",.6); mon(c,690,1960,1.42,.9,"scary",look=-.6,arms="up"); hero(c,260,2200,1.5,.62,1,mood="nerv",pose="think",spin=1); sweat(c,95,1350,2.6,.2)
    text(c,"IT'S NOT",540,350,250,WH,"Anton",ol=30,rot=-.03); text(c,"LAZINESS",540,620,250,YOU,"Anton",ol=32,rot=-.03)
KEY={"lazy":RED,"hiding":YOU,"essay":YOU,"socks":PNK,"mood":PNK,"minute":RED,"great":GRN,"pagers":YOU,"45":YOU,"5":YOU,"hard":RED,"nicer":GRN,"guilt":hx("BFD9F2"),"work":SKY,"feeling":YOU,"name":YOU,"tiny":GRN}; CAP=[]
for s in SG:
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(cur)>=3 or len(" ".join(cur+[w]))>16 or cur[-1][-1] in ".,?!:"): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur); wt=[sum(len(w)+1.2+(4 if w in("p.m.","7","8","9") else 0) for w in x)+(3.5 if x[-1][-1] in ".,?!:" else 0) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
CC={"Y":YOU,"M":FURL}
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
    m=open(R+"/long/001/music.py").read(); m=m[:m.index("part(0,")]; e={}; exec(m,e); e["g"]=np.random.default_rng(99)
    add,mus,fx,q,sr,piano,bass,pad,noise,pluck,kick=[e[k] for k in("add","mus","fx","q","sr","piano","bass","pad","noise","pluck","kick")]; A=at
    # original: sneaky tiptoe pizzicato in C minor, a warm E flat turn when the monster admits it is scared, then a bouncy E flat version
    CM=[(36,(60,63,67)),(36,(60,63,68)),(41,(60,65,68)),(43,(59,62,67))]; EB=[(39,(58,63,67)),(44,(60,63,68)),(46,(58,62,65)),(39,(58,63,67))]; WM=[(39,(58,63,67)),(36,(58,60,63)),(44,(60,63,67)),(46,(58,62,65))]
    M=(72,None,75,None,74,72,None,67, 72,None,75,None,80,79,None,None, 77,None,80,None,79,77,None,72, 71,None,74,None,79,None,None,None)
    MJ=(79,None,82,79,75,None,77,79, 80,None,84,80,79,None,75,None, 77,None,82,77,74,77,82,None, 87,None,82,79,75,None,None,None)
    MW=((79,82),(75,79),(80,84),(77,74))
    def run(P,ML,a,b,bpm,v=1,mel=1,dr=1,off=0):
        h=30/bpm; t=a; k=off
        while t<b-.05:
            bs,ch=P[(k//8)%4]; w=v*min(1,(b-t)/.3)
            if k%4==0: add(mus,t,bass(bs+(7 if k%8==4 else 0),h*1.5),.12*w)
            if k%4==2: [add(mus,t+n*.006,pluck(x,.16),.05*w) for n,x in enumerate(ch)]
            if dr and k%2: add(mus,t,noise(.03,130,6500),.016*w*dr)
            if dr and k%8==4: add(mus,t,noise(.07,50,1500,7000),.03*w*dr)
            x=ML[k%32]
            if x and mel: add(mus,t,pluck(x,.26),.08*w*mel); add(mus,t,pluck(x-12,.2),.04*w*mel)
            t+=h; k+=1
    run(CM,M,0,A("b1")-.15,122,1.1); run(CM,M,A("b1")-.05,A("b3")-.1,104,.85,.8,.5); run(CM,M,A("b3")-.05,A("d1")-.1,138,1,1,1.1)
    run(EB,MJ,A("d1")-.05,A("d1")+1.3,122,1); run(CM,M,A("e1")-.05,A("f")-.15,112,.75,.6,.8); run(CM,M,A("f")-.05,A("g1")-.3,150,1,1,1.2)
    [add(mus,A("d2")-.1,pad(x,1.6),.03) for x in(36,42,48)]
    t=A("g2")-.05; k=0; bt=60/72
    while t<A("h1")-.2:
        bs,ch=WM[k%4]; [add(mus,t,pad(x,bt*2+.6),.016) for x in(bs+12,)+ch]; add(mus,t,piano(bs+12,bt*2),.07); [add(mus,t+n*bt,piano(x,bt),.085) for n,x in enumerate(MW[k%4])]; t+=bt*2; k+=1
    run(EB,MJ,A("h1")-.05,A("h3")-.12,116,.85,.8,.7); run(EB,MJ,A("h4")-.05,T+.3,132,1.1)
    ir=e["g"].normal(size=int(sr*1.2))*np.exp(-q(1.2)*4.8); ir/=np.sqrt((ir**2).sum()); MU=mus+.2*e["fftconvolve"](mus,ir)[:len(mus)]
    wh=noise(.3,0,500,5000)*np.sin(np.pi*q(.3)/.3)**2; pop=np.sin(2*np.pi*(380*q(.1)+2600*q(.1)**2))*np.exp(-q(.1)*24); thud=np.sin(2*np.pi*(44*q(.5)+5*(1-np.exp(-q(.5)*22))))*np.exp(-q(.5)*8)
    tick=lambda:noise(.03,140,2500)
    def growl(t,d,v,f0=62): x=q(d); add(fx,t,np.tanh(2.5*np.sin(2*np.pi*f0*x+4*np.sin(2*np.pi*23*x)))*np.sin(np.pi*x/d)**.5+.25*noise(d,1,200,1200)[:len(x)],v)
    def beep(t,v=.05): [add(fx,t+n*.11,np.sin(2*np.pi*2350*q(.07))*np.minimum(1,(.07-q(.07))*80),v) for n in range(3)]
    def slide(t,a,b,d,v): x=q(d); add(fx,t,np.sin(2*np.pi*np.cumsum(a*(b/a)**(x/d))/sr)*np.minimum(1,x*60)*np.minimum(1,(d-x)*20),v)
    add(fx,0,thud,1.0); add(fx,0,noise(.25,16,300,3500),.2); growl(.0,.7,.07); add(fx,.95,thud,.6)
    for i in("b1","b3","c1","c2","d1","e1","f","h1","h2","i"): add(fx,A(i)-.15,wh,.07)
    add(fx,A("b1")+1.1,pop,.12); slide(A("b2")-.1,180,700,.25,.05); growl(A("b2")-.05,.5,.05,70); [add(fx,A("b3")+n*.17,noise(.12,14,1500,6000),.05) for n in range(8)]
    [add(fx,A("c1")+.17+n*.45,pop,.13) for n in range(4)]; add(fx,A("c3")-.05,pop,.15); [add(fx,A("c3")+.7+n*.07,piano(x,.4),.06) for n,x in enumerate((84,88))]
    slide(A("d1"),900,300,.7,.035); slide(A("d1")+.62*2.17,120,420,.8,.06); add(fx,A("d2")-.08,thud,1.1); growl(A("d2")-.08,1.2,.05,48)
    r=SG[ID["e1"]]["d"]; [beep(A("e1")-.08+n*r/5.3) for n in range(5)]; r=SG[ID["e2"]]["d"]; add(fx,A("e2")+.36*r-.08,pop,.17); add(fx,A("e2")+.66*r-.08,thud,.8); add(fx,A("e2")+.66*r,noise(1.2,1.2,1500,7000),.035)
    r=SG[ID["f"]]["d"]; [add(fx,A("f")+n*.285,noise(.05,60,200,1200),.10) for n in range(12)]; add(fx,A("f")+.52*r-.08,thud,.9); growl(A("f")+.52*r-.08,.7,.05)
    slide(A("g2"),420,200,.9,.03); add(fx,A("h1")+.4,thud,.4); add(fx,A("h1")+.5*SG[ID["h1"]]["d"]-.08,pop,.17); add(fx,A("h1")+.5*SG[ID["h1"]]["d"]+.62,pop,.14)
    [add(fx,A("h2")+.3+n*.12,noise(.06,35,2500,8000),.05) for n in range(11)]; add(fx,A("h3")-.05,pop,.12); [add(fx,A("h4")+n*.07,piano(x,.5),.07) for n,x in enumerate((75,79,82,87))]; add(fx,A("i")+.45,pop,.15); add(fx,A("i")+1.1,pop,.14)
    v,_=sf.read("voice.wav"); n=int((T+.45)*sr); v=np.pad(v,(0,max(0,n-len(v))))[:n]; env_=np.sqrt(e["fftconvolve"](v**2,np.ones(int(sr*.25))/int(sr*.25),'same').clip(0)); bed=np.pad(MU,(0,n))[:n]*(1-.5*np.minimum(1,env_/.05))*float(os.environ.get("BED",.6))
    r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); on=env_>.03; print("voice over music dB",round(r(v[on])-r(bed[on]),1))
    o=v+bed+np.pad(fx,(0,n))[:n]*.8; o[-int(sr*.4):]*=np.linspace(1,0,int(sr*.4)); o=np.tanh(o*1.5); sf.write("mix.wav",o/abs(o).max()*.89,sr)
if __name__=="__main__":
    if argv[1]=="stills":
        ts=[float(x) for x in argv[2:]] or [0,.5,1,2.0]+[ST[k]+(EN[k]-ST[k])*z for k in range(1,len(ST)) for z in(.3,.92)]+[T]; im=[cv2.resize(draw(x),(300,533),interpolation=cv2.INTER_AREA) for x in ts]
        while len(im)%6: im.append(np.zeros_like(im[0]))
        for p in range(0,len(im),12): cv2.imwrite(f"s{p//12}.jpg",cv2.cvtColor(np.vstack([np.hstack(im[k:k+6]) for k in range(p,min(p+12,len(im)),6)]),cv2.COLOR_RGB2BGR))
    elif argv[1]=="audio": audio()
    else:
        audio(); out="homework-monster.mp4"
        p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i mix.wav -af loudnorm=I=-15:TP=-1.5 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest tmp.mp4".split(),stdin=subprocess.PIPE)
        for n in range(int(T*30)+14): p.stdin.write(draw(n/30 if n<int(T*30) else T).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename("tmp.mp4",out)
