# Short 4: friends see some things in you better than you do (Vazire 2010). Run in a work folder with voice.wav + tl.json:  python3 short4.py stills | render
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); R=HERE+"/../.."; argv=sys.argv
exec(open(R+"/scripts/mind.py").read().split('CAP=[]')[0])
fs=open(R+"/long/001/film.py").read()
MAYA,LEO,HAIR=hx("FF8FA3"),hx("3FC1B0"),hx("5A2350"); ORG,PNK,VIO,SKY=hx("FF9B54"),hx("FF4F8B"),hx("7B61FF"),hx("6FC3FF"); GOLD,HOST=hx("FFD65C"),hx("E9E4F5")
exec(fs[fs.index("def rays("):fs.index("# ---- people")].replace("cx=960,cy=560","cx=540,cy=900")); exec(fs[fs.index("def hero("):fs.index("class cam:")])
SG=J["seg"]; ID={s["id"]:k for k,s in enumerate(SG)}; ST=[max(0,s["t"]-.08) for s in SG]; ST[0]=0; EN=ST[1:]+[T]; at=lambda i:SG[ID[i]]["t"]; end=lambda i:at(i)+SG[ID[i]]["d"]
def grad(c,a,b):
    g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint()
def poly(c,p,col,ol=0):
    c.new_path(); [c.line_to(*q) for q in p]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve() if ol else c.fill()
    if ol: c.set_source_rgb(*LINE); c.set_line_width(ol); c.set_line_join(1); c.stroke()
def studio(c,t,beam=1):
    grad(c,"5E0F2B","A31F3D")
    for k in range(14): x=k*84-20; box(c,x,0,40,1330,0,hx("8A1834")); box(c,x+40,0,10,1330,0,hx("4A0A20"))
    for s,x in((1,140),(-1,940)):
        a=.25*math.sin(t*1.3+s); c.move_to(x,-20); c.line_to(x+s*420+500*a-190,1400); c.line_to(x+s*420+500*a+190,1400); c.close_path(); c.set_source_rgba(1,.93,.7,.13*beam); c.fill()
    box(c,-10,1320,1100,700,0,hx("3A1030")); box(c,-10,1320,1100,12,0,GOLD)
    for k in range(5): c.save(); c.translate(540,1420+k*90); c.scale(1,.16); c.arc(0,0,300+k*150,0,7); c.restore(); c.set_source_rgba(1,.8,.5,.10); c.set_line_width(8); c.stroke()
def bulbs(c,x,y,w,h,t,n=9,m=4):
    P=[(x+w*k/n,yy) for yy in(y,y+h) for k in range(n+1)]+[(xx,y+h*k/m) for xx in(x,x+w) for k in range(1,m)]
    for k,(a,b) in enumerate(P): on=(k+int(t*6))%2; c.arc(a,b,13,0,7); c.set_source_rgb(*(WH if on else hx("C98A1E"))); c.fill()
def board(c,t,you,leo_,pop=0,who=1,y=150,title="THE QUIZ ABOUT YOU"):
    box(c,70,y-10,940,350,46,LINE); box(c,82,y+2,916,326,38,GOLD); box(c,112,y+32,856,266,24,hx("1B1238")); bulbs(c,97,y+17,886,296,t)
    text(c,title,540,y+108,74,GOLD,"Anton")
    for k,(n,v,col) in enumerate((("YOU",you,YOU),("BEST FRIEND",leo_,LEO))):
        x=330+k*420; z=1+.5*pop*(k==who); box(c,x-190,y+130,380,150,20,hx("2C2057")); text(c,n,x-170,y+225,50 if k else 70,col,"Anton",anchor=0); text(c,str(v),x+135,y+258,130,WH,"Anton",sc=z)
def podium(c,x,y,s,col,label,lit=0,n=None):
    c.save(); c.translate(x,y); c.scale(s,s)
    poly(c,[(-190,-300),(190,-300),(150,10),(-150,10)],col,12); box(c,-215,-335,430,52,20,LINE); box(c,-205,-326,410,34,14,WH)
    if n is not None: text(c,str(n),0,-125,165,WH,"Anton",ol=11)
    else: text(c,label,0,-120,84,WH,"Anton",ol=9)
    c.save(); c.translate(0,-345); c.scale(1,.7); c.arc(0,0,60,math.pi,0); c.close_path(); c.set_source_rgb(*(GRN if lit>0 else RED if lit<0 else hx("8A86A8"))); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke(); c.restore(); c.restore()
def host(c,x,y,s,t,dir=1,talk=0,pose="ask",mood="happy"):
    person(c,x,y,s,HOST,t,dir,talk=talk,mood=mood,pose=pose); hy=-520+math.sin(t*2.6+x)*4-talk*abs(math.sin(t*13))*7
    c.save(); c.translate(x,y); c.scale(s*dir,s); c.set_source_rgb(*hx("E2562F")); c.move_to(-106,hy-8); c.curve_to(-130,hy-170,40,hy-230,140,hy-120); c.curve_to(90,hy-100,40,hy-72,-60,hy-66); c.curve_to(-80,hy-50,-90,hy-20,-106,hy-8); c.fill()
    for q in(-1,1): poly(c,[(8,-386),(8+q*50,-414),(8+q*50,-358)],RED)
    c.arc(8,-386,13,0,7); c.set_source_rgb(*hx("A52A2F")); c.fill(); c.restore()
def qcard(c,s,s2,u,x=540,y=760):
    c.save(); c.translate(x,y); k=back(u/.22); c.scale(k,k); c.rotate(-.03); box(c,-420,-150,840,290,44,LINE); box(c,-406,-136,812,262,34,WH); text(c,s,0,-40,74,hx("8A86A8"),"Anton"); text(c,s2,0,96,140,hx("A31F3D"),"Anton"); c.restore()
def cross(c,x,y,r,u):
    if u<=0: return
    k=back(u/.18); c.save(); c.translate(x,y); c.scale(k,k); c.set_line_cap(1)
    for w,col in((.62,LINE),(.4,RED)):
        for q in(-1,1): c.move_to(-r,-r*q); c.line_to(r,r*q); c.set_source_rgb(*col); c.set_line_width(r*w); c.stroke()
    c.restore()
def tick(c,x,y,r,u):
    if u<=0: return
    k=back(u/.18); c.save(); c.translate(x,y); c.scale(k,k); c.set_line_cap(1); c.set_line_join(1)
    for w,col in((.62,LINE),(.4,GRN)): c.move_to(-r,0); c.line_to(-r*.3,r*.7); c.line_to(r,-r*.8); c.set_source_rgb(*col); c.set_line_width(r*w); c.stroke()
    c.restore()
def confetti(c,u,n=46):
    for k in range(n):
        x=(k*197)%1080+40*math.sin(u*3+k); y=-60+((k*131)%500)+u*(500+(k*53)%400)-420*(1 if u<0 else 0)
        c.save(); c.translate(x,y); c.rotate(u*4+k); box(c,-13,-8,26,16,3,(YOU,GRN,SKY,PNK,WH)[k%5]); c.restore()
def lamp(c,x,y,s,on,t):
    """an upside-down broken umbrella on a pole, glowing"""
    c.save(); c.translate(x,y); c.scale(s,s)
    if on:
        g=C.RadialGradient(0,-560,30,0,-560,620); g.add_color_stop_rgba(0,1,.88,.45,.75); g.add_color_stop_rgba(1,1,.8,.3,0); c.set_source(g); c.arc(0,-560,620,0,7); c.fill()
    box(c,-130,-34,260,36,16,LINE); seg(c,[(0,-20),(0,-560)],26,LINE); seg(c,[(0,-20),(0,-560)],12,hx("B9703F"))
    c.arc(0,-600,52,0,7); c.set_source_rgb(*(hx("FFF3B0") if on else hx("77739A"))); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke()
    c.move_to(-270,-640); c.curve_to(-230,-900,230,-900,270,-640)      # dome with scallops, one panel torn
    for k in range(4): x1=270-135*k; c.curve_to(x1-35,-690,x1-100,-690,x1-135,-640)
    c.close_path(); c.set_source_rgb(*(hx("FF7A6B") if on else hx("9B4A55"))); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(11); c.set_line_join(1); c.stroke()
    for q in(-135,0,135): c.move_to(0,-835); c.curve_to(q*.6,-800,q,-720,q,-642); c.set_line_width(6); c.stroke()
    poly(c,[(150,-790),(190,-700),(120,-715)],hx("FFE08A") if on else hx("3B3358"),6); c.save(); c.translate(-90,-745); c.rotate(-.5); box(c,-46,-14,92,28,6,hx("CFCBE6")); c.restore()
    seg(c,[(0,-835),(0,-880)],14,LINE); c.restore()
def butterfly(c,x,y,s,t,col):
    f=.35+.65*abs(math.sin(t*9)); c.save(); c.translate(x,y); c.rotate(.3*math.sin(t*3)); c.scale(s,s)
    for q in(-1,1): c.save(); c.scale(q*f,1); c.arc(24,-14,24,0,7); c.set_source_rgb(*col); c.fill(); c.arc(19,18,17,0,7); c.fill(); c.restore()
    box(c,-4,-24,8,50,4,LINE); c.restore()
def scene(c,i,t):
    q=SG[i]["id"]; u=t-ST[i]; d=EN[i]-ST[i]; s=SG[i]; k=1 if s["t"]<t<s["t"]+s["d"]-.06 else 0; v=lambda w:k if s["who"]==w else 0; e=t-(s["t"]+s["d"])
    if q=="a":
        hit=max(0,1-u/.25); studio(c,t); sh=20*math.sin(u*70)*hit; z=1.0+.06*u/d; c.translate(540+sh,900); c.scale(z,z); c.translate(-540,-900)
        h=u>1.95      # the best friend slides in
        hero(c,300 if h else lerp(420,300,sm((u-1.75)/.2)),1500,1.55,t,1,spin=5,mood="sad",pose="shrug"); podium(c,300 if h else lerp(420,300,sm((u-1.75)/.2)),1560,1.12,hx("E09A1B"),"YOU",-1,0)
        x=lerp(1500,800,back((u-1.75)/.3)) if u>1.75 else 1500; leo(c,x,1500,1.45,t,-1,mood="happy",pose="wave"); podium(c,x,1560,1.05,hx("23867A"),"",1,1); tag(c,"You",300,480,YOU) if h else None
        if not h: text(c,"LOSING",540,310,250,WH,"Anton",ol=20,sc=1+.15*hit,rot=-.03); text(c,"A QUIZ ABOUT YOU",540,470,120,YOU,"Anton",ol=15,sc=back((u-.55)/.2) if u>.55 else .001,rot=-.03)
        else: text(c,"0 : 1",540,350,250,WH,"Anton",ol=20,sc=back((u-1.95)/.2))
    elif q in("b1","c1","h1"):
        n={"b1":1,"c1":2,"h1":3}[q]; studio(c,t); board(c,t,0,n,title=("QUESTION 2","QUESTION 3","LAST QUESTION")[n-1])
        qcard(c,("IS HE","IS HE","WHAT MAKES HIM")[n-1],("SMART?","CREATIVE?","NERVOUS?")[n-1],u-.35,540,662); host(c,(300,780,540)[n-1],1500,.88,t,(1,-1,1)[n-1],v("H"),pose=("ask","ask","shrug")[n-1])
        if n==1: c.save(); c.translate(790,1420); c.rotate(.06*math.sin(t*4)); text(c,"?",0,0,430,GOLD,"Anton",ol=20); c.restore()
        if n==2: c.save(); c.translate(290,1400); c.rotate(-.06*math.sin(t*4)); text(c,"?",0,0,430,GOLD,"Anton",ol=20); c.restore()
    elif q in("b2","c2"):
        rays(c,"FFB347","C2410C",t); c.save(); hero(c,540,1800,1.95,t,1,spin=3,mood="sad",talk=v("Y"),pose="think" if q=="b2" else "stop"); c.restore(); podium(c,540,1830,1.25,hx("E09A1B"),"YOU",-1 if e>0 else 0)
        bubble(c,"AVERAGE?" if q=="b2" else "NOPE.",540,350,back((u-(.35 if q=="b2" else .05))/.2),-1,WH,LINE,170)
        cross(c,850,1050,130,e-.02)
    elif q=="b3":
        rays(c,"4FD8C4","0F5F63",t); leo(c,540,1800,1.95,t,-1,mood="happy",talk=v("L"),pose="ask"); podium(c,540,1830,1.25,hx("23867A"),"BEST FRIEND",1 if e>0 else 0)
        bubble(c,"SMARTER!",560,350,back((u-.1)/.2),1,WH,LINE,170); tick(c,850,1080,130,e-.02)
    elif q=="c3":
        if e<.08:   # flashback: his room at night
            grad(c,"141B3F","2B2A5E"); on=u>1.45; box(c,640,300,300,330,18,hx("0B0F2A")); box(c,656,316,268,298,10,hx("25356F")); c.arc(850,400,34,0,7); c.set_source_rgb(*WH); c.fill(); [c.arc(690+n*47,350+(n*83)%200,4,0,7) or c.fill() for n in range(4)]; box(c,782,316,14,298,0,hx("0B0F2A"))
            box(c,-10,1360,1100,700,0,hx("1C1840")); box(c,-10,1360,1100,10,0,LINE)
            for n in range(3): x=60+n*150; box(c,x,470,130,20,4,hx("6B4A3A")); [box(c,x+8+m*28,470-(70+(m*n*17)%30),22,70+(m*n*17)%30,3,(RED,SKY,GRN,ORG)[(m+n)%4]) for m in range(4)]
            lamp(c,560,1420,1.0,on and (u>1.62 or int(u*30)%4<2),t); hero(c,215,1440,1.12,t,1,mood="happy",pose="ask" if u<1.5 else "wave"); leo(c,905,1440,1.12,t,-1,mood="happy",talk=0,pose="shrug" if not on else "wave")
            text(c,"LAST SUMMER",540,215,90,WH,"Anton",ol=12)
        else: studio(c,t); board(c,t,0,3,max(0,1-e/.35)); hero(c,280,1500,1.15,t,1,spin=6,mood="n"); podium(c,280,1560,.95,hx("E09A1B"),"YOU"); leo(c,790,1500,1.15,t,-1,mood="happy",pose="wave"); podium(c,790,1560,.95,hx("23867A"),"",1,3); tick(c,540,640,100,e-.1)
    elif q=="d":
        rays(c,"FF7AC6","6B1E8A",t*3); hero(c,540,1980,2.15,t,1,mood="n",talk=v("Y"),pose="shrug")
        for n,(x,y,z,r) in enumerate(((190,520,300,-.2),(880,480,340,.2),(540,400,240,0))): text(c,"?",x,y,z,WH,"Anton",ol=16,rot=r+.15*math.sin(t*6+n),sc=back((u-n*.12)/.2) if u>n*.12 else .001)
    elif q=="e":
        grad(c,"DDF5EC","9FDCC9"); text(c,"165 PEOPLE",540,270,170,hx("14463E"),"Anton",sc=back((u-.7)/.2) if u>.7 else .001); text(c,"Vazire, 2010",540,345,50,hx("2F7A6C"))
        for n in range(165):
            o=back((u-.25-n*.004)/.2) if u>.25+n*.004 else .001; x,y=78+(n%15)*66,455+(n//15)*96; cc=(LEO,PNK,SKY,ORG,VIO)[(n*7)%5]; c.save(); c.translate(x,y+5*math.sin(t*6+n)); c.scale(o,o); c.arc(0,-16,17,0,7); c.set_source_rgb(*cc); c.fill(); c.arc(0,34,25,math.pi,2*math.pi); c.fill(); c.restore()
        if u>at("e")+.38*s["d"]-ST[i]: c.set_source_rgba(.75,.93,.87,.8*cl((u-(at("e")+.38*s["d"]-ST[i]))*5)); c.rectangle(0,380,W,1600); c.fill()
        w=[at("e")+f*s["d"]-ST[i] for f in(.38,.60,.82)]
        for n,(a,l,col) in enumerate(zip(w,("THEY RATE THEMSELVES","FRIENDS RATE THEM","REAL TESTS"),(YOU,LEO,PNK))):
            if u<a: continue
            y=400+n*360; o=back((u-a)/.22); c.save(); c.translate(540+(1-o)*700*(1 if n%2 else -1),y); box(c,-450,0,900,330,40,LINE); box(c,-438,12,876,306,32,WH); rr(c,-438,12,876,306,32); c.clip(); c.new_path()
            sd=-1 if n%2 else 1; text(c,l,sd*130,105,(64,78,100)[n],LINE,"Anton")
            if n<2:
                for m in range(5): f=u-a-.15-m*.07>0 and m<(2,4)[n]; star(c,sd*130-150+m*76,190,32,col if f else hx("D5D2E6"))
                text(c,"smart     creative",sd*130,280,44,hx("6D6990"))
                (hero if n==0 else leo)(c,-sd*(-330) if 0 else -330*sd,560,.78,t,sd,mood="n" if n==0 else "happy")
            else:
                for m,l2 in enumerate(("puzzles","group task","a speech")): tick(c,-160,172+m*58,17,u-a-.15-m*.1); text(c,l2,-120,190+m*58,46,hx("4B4770"),anchor=0)
                c.save(); c.translate(-315,165); c.rotate(-.08); box(c,-80,-110,160,220,12,LINE); box(c,-71,-101,142,202,8,hx("FFF1F6")); [box(c,-50,-70+m*36,100-(m%2)*28,12,5,PNK) for m in range(5)]; c.restore()
            c.restore()
    elif q=="f":
        grad(c,"2D7D46","14522B"); [box(c,-10,1320+m*70,1100,35,0,hx("1B6236")) for m in range(9)]; X,Y=540,800
        for r,col in((390,WH),(300,SKY),(205,RED),(105,YOU)): c.arc(X,Y,r+(12 if r==390 else 0),0,7); c.set_source_rgb(*(LINE if r==390 else col)); c.fill(); c.arc(X,Y,r,0,7); c.set_source_rgb(*col); c.fill()
        text(c,"TEST",X,Y-2,64,LINE,"Anton"); text(c,"RESULT",X,Y+58,56,LINE,"Anton"); text(c,"SMART + CREATIVE",540,300,140,WH,"Anton",ol=15)
        for a,x,y,col,l,x0 in((.55,300,610,YOU,"YOU",-200),(1.45,618,752,LEO,"FRIEND",1300)):
            z=cl((u-a)/.18)
            if z>0:
                x1,y1=lerp(x0,x,z),lerp(1500,y,z); D=1 if x0>x else -1; D2=-1 if D>0 else 1; wob=.12*math.sin(u*50)*max(0,1-(u-a-.18)/.4)*(z>=1); c.save(); c.translate(x1,y1); c.rotate(wob); c.scale(1,D2); seg(c,[(0,0),(D*170,110)],24,LINE); seg(c,[(0,0),(D*170,110)],11,col); poly(c,[(D*150,97),(D*250,110),(D*225,150),(D*165,165)],col,9); c.restore()
                if z>=1: tag(c,l,x1+D*150,y1-190 if D>0 else y1+235,col)
        hero(c,175,1480,.85,t,1,spin=2,mood="sad",pose="shrug"); leo(c,905,1480,.85,t,-1,mood="happy",pose="wave")
    elif q=="g":
        grad(c,"F7C6E4","B77BE0"); box(c,-10,1360,1100,700,0,hx("7A46A8")); h=u>1.55
        c.save(); c.translate(735,930); c.rotate(.02*math.sin(t*2)); c.scale(1,1.55); c.arc(0,0,282,0,7); c.restore(); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke()
        c.save(); c.translate(735,930); c.scale(1,1.55); c.arc(0,0,248,0,7); c.restore(); c.set_source_rgb(*hx("CDEBFF")); c.fill_preserve(); c.save(); c.clip(); c.new_path()
        w=1+.05*math.sin(t*6)
        if not h: hero(c,735,1240,.62*w,t,-1,mood="sad",pose="shrug")
        else: crown(c,735,1650-1.4*624*w-52,1.25); hero(c,735,1650,1.4*w,t,-1,mood="sly",pose="cross")
        for m in(-1,1): poly(c,[(735+m*120-60,400),(735+m*120-10,400),(735+m*120-210,1460),(735+m*120-300,1460)],WH) if 0 else None
        c.restore(); hero(c,240,1470,1.2,t,1,spin=2,mood="n",pose="think")
        text(c,"TOO LOW?" if not h else "TOO HIGH?",540,330,210,WH,"Anton",ol=18,sc=back(u/.2) if not h else back((u-1.55)/.2),rot=-.03)
    elif q=="h2":
        rays(c,"4FD8C4","0F5F63",t); leo(c,540,1800,1.95,t,-1,mood="n" if e<0 else "sad",talk=v("L"),pose="shrug"); podium(c,540,1830,1.25,hx("23867A"),"BEST FRIEND",-1 if e>0 else 0); bubble(c,"SPIDERS?",560,350,back((u-.25)/.2),1,WH,LINE,170); cross(c,850,1080,130,e-.02)
        z=cl(u/.8); y=lerp(-50,700,z)+12*math.sin(t*5); c.move_to(110,0); c.line_to(110,y); c.set_source_rgb(*WH); c.set_line_width(5); c.stroke(); [seg(c,[(110,y),(110+m*62,y-30+n*20),(110+m*80,y+20+n*24)],9,LINE) for m in(-1,1) for n in range(3)]; c.arc(110,y,44,0,7); c.set_source_rgb(*LINE); c.fill(); [(c.arc(95+m*30,y+5,10,0,7),c.set_source_rgb(*WH),c.fill()) for m in(0,1)]
    elif q=="h3":
        if e<.02:
            plain(c,hx("1A0B22")); z=1-.0*u
            for r in range(6):
                for m in range(7):
                    x=90+m*150+(r%2)*75-40; y=330+r*150; o=back((u-(r*7+m)%11*.03)/.15); bl=.1 if (t+m*.7+r*1.3)%2.4<.1 else 1
                    if o>.05:
                        for q2 in(-24,24): c.save(); c.translate(x+q2,y); c.scale(o,o*bl); c.arc(0,0,21,0,7); c.set_source_rgb(*WH); c.fill(); dx=540-x; dy=1200-y; n2=math.hypot(dx,dy); c.arc(9*dx/n2,9*dy/n2,10,0,7); c.set_source_rgb(*LINE); c.fill(); c.restore()
            c.save(); c.translate(540,1440); g=C.RadialGradient(0,0,20,0,-100,620); g.add_color_stop_rgba(0,1,.9,.6,.55); g.add_color_stop_rgba(1,1,.9,.6,0); c.set_source(g); c.arc(0,-100,620,0,7); c.fill(); c.restore()
            hero(c,540+5*math.sin(t*55),1480,.95,t,1,mood="sad",talk=v("Y"),pose="idle")
        else:
            studio(c,t); board(c,t,1,3,max(0,1-(e-.02)/.35),0); hero(c,280,1500,1.15,t,1,mood="happy",pose="wave"); podium(c,280,1560,.95,hx("E09A1B"),"YOU",1,1); leo(c,790,1500,1.15,t,-1,mood="happy",pose="wave"); podium(c,790,1560,.95,hx("23867A"),"",0,3); tick(c,540,640,100,e-.1); confetti(c,e)
    elif q=="i":
        rays(c,"6FC3FF","1C3E8F",t); hero(c,540,1720,1.75,t,1,spin=1,mood="happy")
        o=back((u-.45)/.25) if u>.45 else .001; X,Y=540,1255; c.save(); c.translate(X,Y); c.scale(o,o); c.arc(0,0,172,0,7); c.set_source_rgb(*hx("2A1F6B")); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(14); c.stroke(); c.arc(0,0,160,0,7); c.clip(); c.new_path()
        for n in range(8): butterfly(c,(0 if n==0 else 98*math.cos(n*.9))+22*math.sin(t*7+n*2),(0 if n==0 else 98*math.sin(n*.9))+22*math.cos(t*5.3+n),1.05,t+n*.3,(PNK,YOU,SKY,GRN)[n%4])
        c.restore(); h=u>1.5
        text(c,"OUTSIDE: FINE" if not h else "YOU KNOW BEST",540,360,150,WH,"Anton",ol=16,sc=back(u/.2) if not h else back((u-1.5)/.2),rot=-.02)
    elif q=="j":
        grad(c,"241B4F","E07A5F"); 
        for n in range(26): c.arc((n*211)%1080,120+(n*97)%560,3+n%3,0,7); c.set_source_rgba(1,1,1,.5+.4*math.sin(t*3+n)); c.fill()
        for n,(x,w,h) in enumerate(((0,170,430),(170,130,600),(300,190,360),(490,150,520),(640,200,400),(840,120,640),(960,140,460))): box(c,x,1330-h,w,h+20,0,hx("3A2352")); [box(c,x+24+(m%2)*56,1330-h+40+(m//2)*80,26,34,4,GOLD if (m*7+n*3)%5<2 else hx("52346B")) for m in range(8)]
        box(c,-10,1330,1100,700,0,hx("2B1A3F")); box(c,-10,1330,1100,14,0,LINE); h=u>2.15
        hero(c,300,1460,1.2,t,1,mood="happy" if not h else "sad",pose="idle" if not h else "ask"); leo(c,780,1460,1.2,t,-1,mood="happy" if not h else "n",pose="ask" if not h else "stop",talk=0)
        trophy(c,540,1000+8*math.sin(t*4),.95) if not h else None
        if not h: bubble(c,"YOU'RE SMART.",600,400,back((u-.5)/.2) if u>.5 else .001,1,LEO,LINE,130); 
        else: bubble(c,"I'M NOT OKAY.",470,340,back((u-2.15)/.2),-1,YOU,LINE,130); bubble(c,"TELL ME.",700,610,back((u-3.0)/.2) if u>3.0 else .001,1,LEO,LINE,110)
    else:
        rays(c,"FF6B7A","8F1236",t); hero(c,310,1790,1.5,t,1,spin=2,mood="happy",pose="ask"); leo(c,800,1790,1.42,t,-1,mood="sly",pose="think")
        text(c,"WHAT AM I",540,300,150,WH,"Anton",ol=16,sc=back((u-.7)/.2) if u>.7 else .001,rot=-.02); text(c,"GOOD AT?",540,520,230,YOU,"Anton",ol=20,sc=back((u-1.0)/.2) if u>1 else .001,rot=-.02)
        if u>2.0: c.save(); c.translate(540,640); z=back((u-2.0)/.2); c.scale(z,z); box(c,-370,-50,740,96,48,LINE); text(c,"ask your best friend",0,16,56,WH); c.restore()
def star(c,x,y,r,col):
    poly(c,[(x+(r if n%2==0 else r*.45)*math.sin(n*math.pi/5),y-(r if n%2==0 else r*.45)*math.cos(n*math.pi/5)) for n in range(10)],col,5)
def crown(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-80,60),(-95,-30),(-45,10),(0,-60),(45,10),(95,-30),(80,60)],GOLD,9); c.restore()
def trophy(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-1,1): c.save(); c.translate(q*78,-60); c.arc(0,0,42,0,7); c.restore(); c.set_source_rgb(*LINE); c.set_line_width(30); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(14); c.stroke()
    box(c,-64,100,128,40,8,LINE); box(c,-14,30,28,80,4,LINE); c.move_to(-85,-120); c.line_to(85,-120); c.curve_to(80,20,40,50,0,50); c.curve_to(-40,50,-80,20,-85,-120); c.close_path(); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(11); c.set_line_join(1); c.stroke(); star(c,0,-45,36,WH); c.restore()
def cover(c):
    studio(c,.5); g=C.RadialGradient(400,1100,60,400,1100,900); g.add_color_stop_rgba(0,1,.75,.35,.75); g.add_color_stop_rgba(1,1,.5,.3,0); c.set_source(g); c.paint()
    leo(c,845,1620,1.35,1.2,-1,mood="happy",pose="idle"); podium(c,850,1720,1.0,hx("23867A"),"",1,3)
    hero(c,345,1900,1.8,1.1,1,mood="sad",pose="shrug"); podium(c,330,1960,1.35,hx("E09A1B"),"",-1,1)
    text(c,"HE KNOWS",540,370,200,WH,"Anton",ol=24,rot=-.03); text(c,"ME BETTER?!",540,590,195,YOU,"Anton",ol=24,rot=-.03)
KEY={"losing":RED,"quiz":YOU,"best":LEO,"smart":YOU,"smart?":YOU,"creative":YOU,"smarter":GRN,"lamp":YOU,"165":YOU,"closer":GRN,"friends":LEO,"tests":PNK,"nervous":YOU,"inside":PNK,"matters":YOU,"good":YOU,"okay":PNK,"hard":RED}; CAP=[]
for s in SG:
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(cur)>=3 or len(" ".join(cur+[w]))>16 or cur[-1][-1] in ".,?!:"): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur); wt=[sum(len(w)+1.2+(16 if w=="165" else 0) for w in x)+(3.5 if x[-1][-1] in ".,?!:" else 0) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
def draw(t):
    f=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(f)
    if t>=T: cover(c)
    else:
        i=max(k for k in range(len(ST)) if t>=ST[k]); c.save(); scene(c,i,t); c.restore()
        for a,b,x,wh in CAP:
            if a-.06<=t<b+.03:
                c.select_font_face("Poppins",0,1); c.set_font_size(92); ws=[c.text_extents(w+" ")[4] for w in x]; tw=sum(ws)-c.text_extents(" ")[4]; z=min(1,900/tw)*(.86+.14*back((t-a+.06)/.12)); c.save(); c.translate(540,1545); c.scale(z,z); X=-tw/2
                for w,ww in zip(x,ws): text(c,w,X,0,92,KEY.get(w.lower().strip(".,?!:"),WH) if wh=="N" else {"Y":YOU,"L":hx("7FF0DE"),"H":hx("FFD9C9")}[wh],anchor=0,ol=13); X+=ww
                c.restore(); break
    a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4); return cv2.cvtColor(a,cv2.COLOR_BGRA2RGB)
def audio():
    m=open(R+"/long/001/music.py").read(); m=m[:m.index("part(0,")]; e={}; exec(m,e); e["g"]=np.random.default_rng(44)
    add,mus,fx,q,sr,pluck,piano,bass,pad,noise,kick=[e[k] for k in("add","mus","fx","q","sr","pluck","piano","bass","pad","noise","kick")]
    F=lambda m:440*2**((m-69)/12)
    def vib(m,d=.8): x=q(d); return (np.sin(2*np.pi*F(m)*x)*(1+.25*np.sin(2*np.pi*5.5*x))+.22*np.sin(2*np.pi*F(m)*4*x)*np.exp(-x*14))*np.exp(-x*4)*np.minimum(1,x*300)
    def brass(m,d=.22): x=q(d); return sum(np.sin(2*np.pi*F(m)*h*x)/h for h in range(1,6))*np.minimum(1,x*50)*np.minimum(1,(d-x)*14)*np.exp(-x*3)
    # original swing tune in B flat: walking bass, off-beat brass, vibraphone melody
    P=[((58,62,65,67),(46,50,53,55),(74,None,77,79,None,77,74,None)),((55,58,62,65),(43,46,50,52),(None,70,74,None,77,None,76,75)),((60,63,67,70),(48,51,55,57),(74,75,None,79,None,82,None,79)),((57,60,63,65),(41,45,48,45),(77,None,75,None,72,69,70,None))]
    def swing(a,b,bpm,v=1,mel=True,key=0):
        bt=60/bpm; t=a; k=0
        while t<b-.05:
            ch,wb,ml=P[(k//4)%4]; n=k%4; add(mus,t,bass(wb[n]+key,bt*.95),.085*v); add(mus,t,noise(.09,40,6000),.02*v); 
            if n%2: add(mus,t+bt*.66,noise(.04,90,6000),.02*v); add(mus,t,noise(.1,35,1500),.02*v)
            if n in(1,3): [add(mus,t+(bt*.66 if n==1 else 0),brass(m+key),.011*v) for m in ch]
            if mel:
                for h in(0,1):
                    x=ml[(n*2+h)]; x and add(mus,t+h*bt*.66,vib(x+key),.05*v)
            t+=bt;k+=1
    def clock(a,b,v=1):
        t=a;n=0
        while t<b-.05: add(mus,t,pluck((82,77)[n%2],.1),.07*v); add(mus,t,bass(34+(n//4%2),.24),.05*v); t+=.25; n+=1
    def warm(a,b,bpm=84):
        Q=[(51,58,62,67),(50,57,60,65),(48,55,58,63),(53,57,60,63),(46,53,58,62)]; M=(74,None,77,75,None,74,72,None,74,70,None,72,75,None,74,72,70,None,None,74); bt=60/bpm; t=a;k=0
        while t<b-.05:
            ch=Q[(k//4)%5]
            if k%4==0: [add(mus,t,pad(m,min(bt*4+.5,b-t+.6)),.010) for m in ch]; add(mus,t,piano(ch[0]-12,bt*3),.08)
            add(mus,t,piano(ch[1+k%3],bt),.045); M[k%20] and add(mus,t,piano(M[k%20],bt*1.4),.085); t+=bt;k+=1
    swing(0,at("b1")-.1,148,1.1); clock(at("b1"),at("b2")); swing(end("b3")+.05,at("c1")-.05,148,1); clock(at("c1"),at("c2")); warm(at("c3"),end("c3"),104); 
    swing(at("e"),at("g")-.1,132,.75); swing(at("g"),at("h1")-.15,132,.7,True,-2); clock(at("h1"),at("h2")); clock(at("h2"),end("h2"),1.1); swing(end("h3")+.05,at("i")-.1,148,1.1); warm(at("i"),at("k")-.15); swing(at("k"),T+.35,148,1.05)
    ir=e["g"].normal(size=int(sr*1.3))*np.exp(-q(1.3)*4.5); ir/=np.sqrt((ir**2).sum()); M=mus+.18*e["fftconvolve"](mus,ir)[:len(mus)]
    wh=noise(.3,0,500,5000)*np.sin(np.pi*q(.3)/.3)**2; pop=np.sin(2*np.pi*(380*q(.1)+2600*q(.1)**2))*np.exp(-q(.1)*24); thud=np.sin(2*np.pi*(44*q(.5)+5*(1-np.exp(-q(.5)*22))))*np.exp(-q(.5)*8)
    bz=lambda d:(np.sign(np.sin(2*np.pi*116*q(d)))+np.sign(np.sin(2*np.pi*123*q(d))))*np.minimum(1,(d-q(d))*20)*np.minimum(1,q(d)*200)
    ding=lambda t,ms=(82,86,89),v=.1:[add(fx,t+n*.07,vib(m,1),v) for n,m in enumerate(ms)]
    clap=lambda t,d,v:[add(fx,t+x,noise(.03,130,1200,7000),v*(1-x/d)) for x in np.random.default_rng(3).uniform(0,d,int(d*70))]
    add(fx,0,thud,.7); add(fx,0,bz(.22),.045); add(fx,.55,pop,.15); add(fx,1.75,wh,.15); add(fx,1.95,thud,.4)
    for i in("b1","b2","b3","c1","c2","c3","d","e","f","g","h1","h2","h3","i","j","k"): add(fx,at(i)-.15,wh,.06)
    for i in("b1","c1","h1"): add(fx,at(i)+.3,pop,.15)
    for i in("b2","c2","h2"): add(fx,end(i)+.02,bz(.32),.045)
    ding(end("b3")+.02); ding(end("c3")+.1); ding(end("h3")+.05,(82,86,89,94)); clap(end("b3"),.45,.05); clap(end("c3")+.1,.5,.06); clap(end("h3"),1.1,.08); add(fx,at("c3")+1.37,pop,.25)
    add(fx,at("d"),thud,.5); a=SG[ID["e"]]
    for f in(.38,.60,.82): add(fx,a["t"]+f*a["d"]-.05,pop,.18)
    add(fx,at("f")+.6,thud,.5); add(fx,at("f")+1.5,thud,.6); ding(at("f")+1.6,(86,89),.06); add(fx,at("g")+1.45,pop,.2)
    for n in range(4): add(fx,at("h3")+n*.42,thud,.55); add(fx,at("h3")+n*.42+.14,thud,.35)
    add(fx,at("i")+.4,pop,.15); add(fx,at("j")+.45,pop,.12); add(fx,at("j")+2.1,pop,.12); add(fx,at("j")+2.95,pop,.12); ding(at("k")+.95,(82,86,89,94),.07)
    v,_=sf.read("voice.wav"); n=int((T+.45)*sr); v=np.pad(v,(0,max(0,n-len(v))))[:n]; env=np.sqrt(e["fftconvolve"](v**2,np.ones(int(sr*.25))/int(sr*.25),'same').clip(0)); bed=M[:n]*(1-.5*np.minimum(1,env/.05))*.8
    r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); on=env>.03; print("voice over music dB",round(r(v[on])-r(bed[on]),1))
    o=v+bed+fx[:n]*.8; o[-int(sr*.4):]*=np.linspace(1,0,int(sr*.4)); o=np.tanh(o*1.5); sf.write("mix.wav",o/abs(o).max()*.89,sr)
if __name__=="__main__":
    if argv[1]=="stills":
        ts=[float(x) for x in argv[2:]] or [0,.5,1,2.2]+[ST[k]+(EN[k]-ST[k])*z for k in range(1,len(ST)) for z in(.35,.9)]+[T]; im=[cv2.resize(draw(x),(300,533),interpolation=cv2.INTER_AREA) for x in ts]
        while len(im)%6: im.append(np.zeros_like(im[0]))
        for p in range(0,len(im),12): cv2.imwrite(f"s{p//12}.jpg",cv2.cvtColor(np.vstack([np.hstack(im[k:k+6]) for k in range(p,min(p+12,len(im)),6)]),cv2.COLOR_RGB2BGR))
    elif argv[1]=="audio": audio()
    else:
        audio(); out="friend-quiz.mp4"
        p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i mix.wav -af loudnorm=I=-15:TP=-1.5 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest tmp.mp4".split(),stdin=subprocess.PIPE)
        for n in range(int(T*30)+14): p.stdin.write(draw(n/30 if n<int(T*30) else T).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename("tmp.mp4",out)
