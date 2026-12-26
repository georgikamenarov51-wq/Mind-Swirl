# Long video 3: Do the worst students get the richest?  Run from a work folder holding tl.json (made by tts.py)
import os,sys
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../..")
m=open(R+"/scripts/mind.py").read().split('CAP=[]')[0].replace('"wave":([','"hold":([(-66,sh),(-30,-262),(86,-300)],[(66,sh),(128,-272),(120,-312)]),"up":([(-66,sh),(-140,-440),(-120,-590+w)],[(66,sh),(140,-440),(120,-590-w)]),"wave":([')
exec(m)
f1=open(R+"/long/001/film.py").read(); exec("W,H=1920,1080"+f1.split("W,H=1920,1080",1)[1].split("WC=(")[0])   # shared helpers
NC,RC,TC,BC=hx("6FA8FF"),hx("FF7A4D"),hx("C9B3F0"),hx("9FB0C8"); GOLD,DK=hx("FFC21A"),hx("241A3A"); SEP=hx("C9A878")
def hy_(x,t,talk): return -520+math.sin(t*2.6+x)*4-talk*abs(math.sin(t*13))*7
def glasses(c,ey,r=25,col=LINE):
    c.set_source_rgb(*col); c.set_line_width(7)
    for e in(8,64): c.arc(e,ey,r,0,7); c.stroke()
    c.move_to(-17,ey-4); c.line_to(-92,ey-14); c.stroke()
def nora(c,x,y,s,t,dir=1,talk=0,col=NC,**k):
    hy=hy_(x,t,talk); c.save(); c.translate(x,y); c.scale(s*dir,s); c.set_source_rgb(*hx("4A2430")); c.arc(-34,hy-124,50,0,7); c.fill(); c.arc(-14,hy-4,118,0,7); c.fill(); c.restore()
    person(c,x,y,s,col,t,dir,talk=talk,**k)
    c.save(); c.translate(x,y); c.scale(s*dir,s); c.save(); c.arc(0,hy,107,0,7); c.clip(); c.set_source_rgb(*hx("4A2430")); c.move_to(-130,hy+20); c.curve_to(-80,hy-30,10,hy-64,120,hy-40); c.line_to(130,hy-160); c.line_to(-140,hy-160); c.close_path(); c.fill(); c.restore(); glasses(c,hy-2); c.restore()
def rico(c,x,y,s,t,dir=1,talk=0,col=RC,**k):
    hy=hy_(x,t,talk); person(c,x,y,s,col,t,dir,talk=talk,**k); c.save(); c.translate(x,y); c.scale(s*dir,s); c.set_source_rgb(*hx("2A1A2E")); c.move_to(-104,hy+6); c.curve_to(-120,hy-90,-60,hy-130,0,hy-128); c.curve_to(60,hy-190,150,hy-150,128,hy-84); c.curve_to(120,hy-110,90,hy-96,84,hy-62); c.curve_to(30,hy-78,-50,hy-70,-76,hy-20); c.close_path(); c.fill()
    c.save(); c.translate(-38,hy+34); c.rotate(-.4); box(c,-22,-8,44,16,7,hx("FFE3C4")); c.restore(); c.restore()
def finch(c,x,y,s,t,dir=1,talk=0,**k):
    hy=hy_(x,t,talk); c.save(); c.translate(x,y); c.scale(s*dir,s); c.set_source_rgb(*hx("E8E4F2")); c.arc(-6,hy-138,44,0,7); c.fill(); c.arc(-10,hy-8,116,0,7); c.fill(); c.restore()
    person(c,x,y,s,TC,t,dir,talk=talk,**k); c.save(); c.translate(x,y); c.scale(s*dir,s); c.save(); c.arc(0,hy,107,0,7); c.clip(); c.set_source_rgb(*hx("E8E4F2")); c.rectangle(-120,hy-120,240,66); c.fill(); c.restore(); glasses(c,hy+2,22,hx("8A4F7D"))
    for q in range(7): a=.5+q*.36; c.arc(62*math.cos(a),-398+42*math.sin(a),8,0,7); c.set_source_rgb(*WH); c.fill()
    c.restore()
def boss(c,x,y,s,t,dir=1,talk=0,**k):
    hy=hy_(x,t,talk); person(c,x,y,s,BC,t,dir,talk=talk,tie=True,**k); c.save(); c.translate(x,y); c.scale(s*dir,s); c.set_source_rgb(*hx("5A6478")); c.move_to(-6,hy+30); c.curve_to(10,hy+10,28,hy+12,36,hy+22); c.curve_to(44,hy+12,62,hy+10,78,hy+30); c.curve_to(56,hy+36,16,hy+36,-6,hy+30); c.fill(); c.restore()
def kid(c,x,y,s,col,t,dir=1,**k): person(c,x,y,s,col,t,dir,tall=.86,**k)
def cake(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-105,-8,210,16,8,hx("DDE6F5")); box(c,-84,-84,168,78,16,hx("FFB3C9")); box(c,-84,-50,168,16,0,hx("FFF3DC")); box(c,-88,-96,176,30,15,hx("FFF3DC"))
    for k in range(5): c.arc(-64+k*32,-66,13,0,math.pi); c.set_source_rgb(*hx("FFF3DC")); c.fill()
    for k in range(3): c.arc(-46+k*46,-106,13,0,7); c.set_source_rgb(*hx("E8344E")); c.fill()
    c.restore()
def baker(c,x,y,s,t,dir=1,**k):   # the hero carrying his cake
    hero(c,x,y,s,t,dir,pose="hold",**k); cake(c,x+dir*118*s,y-318*s+math.sin(t*2.6+x)*3*s,s*.95)
def car(c,x,y,s,t=0,roll=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.save(); c.scale(1,.1); c.arc(0,0,390,0,7); c.set_source_rgba(0,0,0,.4); c.fill(); c.restore()
    c.move_to(-370,-60); c.curve_to(-385,-150,-330,-172,-220,-182); c.curve_to(-150,-280,-90,-296,20,-296); c.curve_to(120,-296,170,-240,215,-184); c.curve_to(330,-176,380,-150,375,-60); c.close_path()
    g=C.LinearGradient(0,-300,0,-40); g.add_color_stop_rgb(0,1,.97,.78); g.add_color_stop_rgb(.38,.93,.72,.22); g.add_color_stop_rgb(.6,.80,.54,.10); g.add_color_stop_rgb(.68,1,.88,.5); g.add_color_stop_rgb(1,.55,.33,.05); c.set_source(g); c.fill()
    c.move_to(-180,-186); c.curve_to(-130,-256,-90,-270,-20,-270); c.line_to(-20,-186); c.close_path(); c.move_to(4,-186); c.line_to(4,-270); c.curve_to(100,-272,130,-240,168,-186); c.close_path(); c.set_source_rgb(*hx("26365E")); c.fill()
    box(c,-60,-158,46,12,6,hx("8A5A0A")); c.arc(350,-122,24,0,7); c.set_source_rgb(1,1,.85); c.fill(); box(c,-378,-138,22,36,8,RED)
    for wx in(-220,230):
        c.arc(wx,-52,62,0,7); c.set_source_rgb(*LINE); c.fill(); c.arc(wx,-52,34,0,7); c.set_source_rgb(*hx("FFE9A8")); c.fill(); c.set_source_rgb(*LINE); c.set_line_width(7)
        for q in range(3): a=roll+q*math.pi/3; c.move_to(wx-30*math.cos(a),-52-30*math.sin(a)); c.line_to(wx+30*math.cos(a),-52+30*math.sin(a)); c.stroke()
    for q,(sx,sy) in enumerate(((-120,-240),(300,-160),(-320,-150),(90,-290))):
        z=max(0,math.sin(t*3+q*1.7))**4*30
        if z>1: c.move_to(sx,sy-z); c.line_to(sx+z*.22,sy-z*.22); c.line_to(sx+z,sy); c.line_to(sx+z*.22,sy+z*.22); c.line_to(sx,sy+z); c.line_to(sx-z*.22,sy+z*.22); c.line_to(sx-z,sy); c.line_to(sx-z*.22,sy-z*.22); c.close_path(); c.set_source_rgb(1,1,1); c.fill()
    c.restore()
# ---- places
def night(c):
    grad(c,"1B1F56","5A3E8E"); 
    for k in range(70): c.arc((k*271)%1920,(k*137)%420,1.5+(k%3),0,7); c.set_source_rgba(1,1,.9,.7); c.fill()
    c.arc(1690,170,70,0,7); c.set_source_rgb(*hx("FFF1C4")); c.fill()
    box(c,90,250,1180,620,10,hx("A8543F")); box(c,60,220,1240,50,8,hx("7A3528"))
    for k in range(5):
        if k==2: continue
        for r in range(2): box(c,140+k*230,330+r*240,160,170,8,hx("5E2A22")); box(c,152+k*230,342+r*240,136,146,4,hx("FFD877")); box(c,214+k*230,342+r*240,12,146,0,hx("5E2A22"))
    box(c,570,470,230,400,8,hx("5E2A22")); box(c,586,486,198,384,4,hx("FFE9A8")); box(c,390,285,590,110,14,hx("FFF3DC")); text(c,"CLASS REUNION",685,364,76,hx("C43B5A"),"Anton")
    floor(c,"3A3560",862); box(c,-10,905,W+20,200,0,hx("2C284D"))
    for k in range(9): box(c,k*240-30,990,130,12,5,hx("6A639A"))
def gymbg(c):
    grad(c,"3C2A7A","6A3D9A"); 
    for k in range(6): box(c,k*340-20,0,20,860,0,WH,.05)
    box(c,1500,170,240,170,10,WH); box(c,1570,240,100,70,4,hx("FF6A3D")); box(c,1578,248,84,54,2,WH); box(c,1560,330,120,12,6,hx("FF6A3D"))
    c.set_source_rgba(1,1,1,.7); c.set_line_width(4)
    for q in range(6): c.move_to(1566+q*21,342); c.line_to(1590+q*11,420); c.stroke()
    floor(c,"C98B4E"); 
    for k in range(6): box(c,-10,880+k*38,W+20,4,0,hx("A86E38"))
def gym(c,t,ban=False):
    still(c,"gym",gymbg)
    for k in range(26):
        a=t*.35+k*1.7; x=960+math.cos(a)*(300+k*32); y=430+math.sin(a*1.3)*300; c.save(); c.translate(x,y); c.scale(1,.6); c.arc(0,0,22,0,7); c.restore(); c.set_source_rgba(*[PNK,YOU,SKY,GRN][k%4],.35); c.fill()
    for n in range(2):
        for k in range(17): x=k*125-20; y=30+60*math.sin((k%8)/8*math.pi)+n*0; c.move_to(x,y); c.line_to(x+70,y); c.line_to(x+35,y+62+4*math.sin(t*3+k)); c.close_path(); c.set_source_rgb(*[RED,YOU,SKY,GRN,PNK][k%5]); c.fill()
    if ban: box(c,560,70,800,130,18,hx("FFC83D")); text(c,"20 YEARS LATER",960,168,96,DK,"Anton")
def table(c,x,y=760,w=330,col="F3E9FF"): box(c,x-w/2,y,w,150,10,hx(col)); box(c,x-w/2-12,y-12,w+24,26,12,WH)
def stage(c):
    grad(c,"0E0B1E","1B1538"); box(c,-10,850,W+20,300,0,hx("33204E"))
    for x,d in((0,1),(1920,-1)):
        for k in range(4): c.move_to(x,0); c.line_to(x+d*(300-k*70),0); c.curve_to(x+d*(260-k*70),400,x+d*(200-k*60),700,x+d*(230-k*60),860); c.line_to(x,860); c.close_path(); c.set_source_rgb(*hx(("8E1F3B","A62A49")[k%2])); c.fill()
def spot(c,x,w=250,a=.35): c.move_to(x-40,0); c.line_to(x+40,0); c.line_to(x+w,880); c.line_to(x-w,880); c.close_path(); c.set_source_rgba(1,.95,.7,a); c.fill(); c.save(); c.translate(x,880); c.scale(1,.18); c.arc(0,0,w,0,7); c.restore(); c.set_source_rgba(1,.95,.7,a); c.fill()
def oldclass(c):
    grad(c,"E3CDA0","CDAE78"); box(c,560,120,800,330,12,hx("6B4A2B")); box(c,580,140,760,290,6,hx("3F5146")); floor(c,"8D6A45")
    box(c,120,170,260,300,8,hx("F6EBCB")); box(c,240,170,14,300,0,hx("B8945F")); box(c,120,310,260,14,0,hx("B8945F")); box(c,1560,190,210,270,8,hx("F1E2B8")); text(c,"A B C",1665,300,60,hx("8D6A45"),"Anton"); text(c,"1 2 3",1665,400,60,hx("8D6A45"),"Anton")
def archive(c):
    grad(c,"2C2440","191426")
    for r in range(4):
        box(c,60,150+r*190,1800,18,3,hx("6B4A2B"))
        for k in range(13): h=100+(k*37+r*53)%50; box(c,80+k*136,150+r*190-h if r else 150-h,116,h,6,hx(("A9803F","8E6A35","B58D50","7C6A8A")[(k+r)%4])); box(c,105+k*136,150+r*190-h+30,66,28,3,hx("EADFC2"))
    floor(c,"221A30",870)
def office(c):
    grad(c,"BFE3F2","9CCBE0"); box(c,140,130,760,420,10,WH); box(c,158,148,724,384,4,hx("7FB8F0"))
    for k,h in enumerate((160,260,200,320,150,280,220)): box(c,175+k*100,532-h,84,h,2,hx(("5A7FB8","6C92CC")[k%2]))
    box(c,1650,170,240,180,8,WH); text(c,"BEST BOSS",1770,250,44,DK,"Anton"); text(c,"(I bought it)",1770,305,28,DK); floor(c,"6B7FA8")
def plant(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    for n in range(7): c.save(); c.rotate(-math.pi/2+(n-3)*.36+.03*math.sin(t*2+n)); c.move_to(0,0); c.curve_to(60,-34,120,-26,170,0); c.curve_to(120,26,60,34,0,0); c.set_source_rgb(*hx(("2E8B57","3BA86B")[n%2])); c.fill(); c.restore()
    box(c,-52,-14,104,90,12,hx("C96A3B")); c.restore()
def garage(c):
    grad(c,"F0B27A","D98850"); box(c,100,140,560,460,8,hx("8A5A3A"))
    for k in range(6): box(c,116,156+k*73,528,62,4,hx("B07A50"))
    box(c,1240,170,520,300,10,hx("6B4A2B"))
    for k in range(6): x=1290+k*80; box(c,x,210,16,130,6,hx("C8CDD8")); box(c,x-16,330,48,40+(k%3)*24,8,[RED,SKY,YOU][k%3])
    floor(c,"7A5A48")
def chair(c,x,y,s,col=RED,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.set_source_rgb(*hx("C8CDD8")); c.set_line_width(14); c.set_line_cap(1)
    for a,b,d,e in((-60,-110,-74,0),(60,-110,74,0),(-60,-110,-66,-270)): c.move_to(a,b); c.line_to(d,e); c.stroke()
    box(c,-80,-126,160,26,13,col); box(c,-84,-285,30,130,13,col); c.restore()
def bakery(c):
    grad(c,"FFE3C4","F7C08E"); box(c,480,90,960,110,18,hx("C43B5A")); text(c,"SWIRL BAKERY",960,176,90,WH,"Anton")
    for r in range(2):
        box(c,200,400+r*180,1520,20,4,hx("9A6236"))
        for k in range(9):
            x=280+k*170; y=400+r*180
            if (k+r)%3==0: cake(c,x,y-4,.62)
            elif (k+r)%3==1:
                for j in range(3): c.arc(x-46+j*46,y-24,28,math.pi,0); c.close_path(); c.set_source_rgb(*hx("D99243")); c.fill(); box(c,x-74+j*46,y-26,56,24,8,hx("C67B32"))
            else: box(c,x-70,y-56,140,54,26,hx("D99243")); [box(c,x-44+j*34,y-52,8,30,4,hx("F5CF95")) for j in range(3)]
    floor(c,"B9825A")
def desk(c,x,y,s,col="B9703F"): c.save(); c.translate(x,y); c.scale(s,s); box(c,-130,-190,260,30,8,hx(col)); box(c,-112,-160,18,160,4,hx("7A4B2E")); box(c,94,-160,18,160,4,hx("7A4B2E")); c.restore()
def src(c,s): text(c,s,1890,50,34,WH,anchor=1,ol=6,a=.92)
def dots(name,lit,on="FFC83D",off="4A4470"):   # 80 x 35 = 2,800 children, 745 answered in 2008
    def f(c):
        c.set_source_rgb(*hx("17162B")); c.paint(); g=np.random.default_rng(5); pick=set(g.choice(2800,745,replace=False).tolist())
        for k in range(2800): c.arc(170+(k%80)*20,190+(k//80)*20,6.5,0,7); c.set_source_rgb(*hx(on if lit and k in pick else off if lit else "E9DFFF")); c.fill()
    return f
def bulb(c,x,y,r,a): g=C.RadialGradient(x,y,5,x,y,r); g.add_color_stop_rgba(0,1,.9,.5,a); g.add_color_stop_rgba(1,1,.9,.5,0); c.set_source(g); c.paint()
def paper(c,x,y,s,rot,t):  # child's drawing: three friends and a cake
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-330,-250,660,500,8,hx("FFFBEF")); text(c,"WHEN I'M BIG",0,-165,66,hx("5B5985"),"Poppins")
    for n,(xx,cc) in enumerate(((-200,NC),(200,RC),(0,YOU))):
        c.set_source_rgb(*tuple(v*.85 for v in cc)); c.set_line_width(12); c.set_line_cap(1); c.arc(xx,-60,40,0,7); c.stroke(); c.move_to(xx,-20); c.line_to(xx,90); c.line_to(xx-30,160); c.move_to(xx,90); c.line_to(xx+30,160); c.move_to(xx-46,40-(20 if n<2 else 0)); c.line_to(xx,12); c.line_to(xx+46,40-(20 if n<2 else 0)); c.stroke()
        c.arc(xx-14,-66,4,0,7); c.fill(); c.arc(xx+14,-66,4,0,7); c.fill(); c.set_line_width(6); c.arc(xx,-58,18,.2,2.9); c.stroke()
    cake(c,100,170,.5); c.restore()
KC=("8C93B8","A3A9C9","D9A98B","A2C98B","C58BD9","E0C070")
def scene(c,i,t):
    s=SG[i]; q=s["id"]; u=t-ST[i]; d=EN[i]-ST[i]; w=s["who"]; k=1 if s["t"]<t<s["t"]+s["d"]-.06 else 0; p=u/d; v=lambda n:k if w==n else 0
    if q=="o1":
        sh=14*math.sin(t*60)*max(0,1-u/.4)
        with cam(c,1.12,900+sh,560): still(c,"night",night); car(c,1330,985,1.12,t); baker(c,560,1000,1.15,t,1,spin=5,talk=k,mood="sad")
        big(c,"WHO GOT RICH?!",1250,235,u+.35,170,YOU)
    elif q=="o2":
        with cam(c,1.35,760,520): still(c,"night",night); car(c,1330,985,1.0,t); finch(c,830,930,.86,t,-1,talk=k,mood="happy",pose="ask"); baker(c,430,985,.95,t,1,mood="n")
    elif q=="o3":
        with cam(c,lerp(1.5,2.1,sm(u/.5)),600,480): still(c,"night",night); baker(c,560,1000,1.1,t if u<.9 else ST[i]+.9,1,spin=6,talk=k,mood="sad")
        big(c,"MY CLASS?!",1480,330,u-.35,150,RED)
    elif q=="o4":
        still(c,"oldc",oldclass); text(c,"20 YEARS AGO",960,310,100,hx("DCE8D8"),"Anton")
        z1,z2=u>1.9,u>4.0
        for n,x in enumerate((380,960,1540)):
            if n==0: nora(c,x,F,.78,t,1,mood="happy",pose="up" if z1 and not z2 else "idle",tall=.86)
            elif n==1: hero(c,x,F,.78,t,1,mood="n",tall=.86)
            else: rico(c,x,F,.78,t,-1,mood="sly",pose="shrug" if z2 else "idle",tall=.86)
            desk(c,x,F+50,1.0)
        if z1: big(c,"BEST GRADES",380,250,u-1.9,84,SKY)
        if z2: big(c,"MOST DETENTIONS",1540,250,u-4.0,76,hx("FFA07A"))
        text(c,"You",960,420+20,44,YOU,ol=8)
    elif q=="o5":
        if u<2.1: 
            with cam(c,1.3+.12*u,1330,760): still(c,"night",night); car(c,1330,985,1.12,t)
            big(c,"WHOSE?",600,430,u-.5,220,YOU)
        else:
            z=u-2.1; slow=max(0,z-1.3); rays(c,"FF6B8A","4A1038",t); hero(c,760,1130,1.35,t,1,spin=.05 if slow else 4,mood="sad",pose="hold" if z<1.3 else "shrug"); cake(c,920+slow*90,700+slow*slow*170-(60*slow),1.35,slow*.9 if slow else 0)
            big(c,"NOOO",1500,320,z-1.5,190,WH)
    elif q=="o6":
        rays(c,"FFD23D","C9530E",t); nora(c,330,1130,1.25,t,1,mood="happy"); rico(c,1590,1130,1.25,t,-1,mood="sly",pose="cross"); big(c,"WORST STUDENT",960,330,u-1.6,130,WH); big(c,"= RICHEST?",960,540,u-2.3,190,YOU); 
        if u<1.6: big(c,"THE REAL ANSWER",960,430,u,120,WH)
    elif q=="a1":
        with cam(c,1.1,880,540): gym(c,t); baker(c,620,F,1.05,t,1,talk=k,mood="sly"); rico(c,1330,F,1.05,t,-1,mood="happy",pose="wave"); table(c,1640)
        big(c,"MOVIE LOGIC",960,150,u-1.0,120,YOU)
    elif q in("a2","a3"):
        with cam(c,1.12,820 if q=="a2" else 1120,560):
            still(c,"brain",brainroom)
            def scr():
                rays(c,"4FC3F7","0F3A5C",t)
                n=int(u/.75) if q=="a3" else -1
                if n<0: text(c,"SEARCHING...",960,640,190,WH,"Anton",a=.6+.4*math.sin(t*9))
                else:
                    for j in range(min(3,n+1)): person(c,460+j*500,1010,1.1,hx(("8FA3C8","C8A38F","A3C88F")[j]),t+j,1,mood="happy",tie=True); text(c,("RICH","RICH","YACHT")[j],460+j*500,330,120,YOU,"Anton",ol=10)
            screen(c,t,scr); worker(c,560,980,.75,t,1,talk=v("W"),mood="angry",pose="stop" if v("W") else "idle"); worker(c,1330,980,.7,t,-1,hx("BFF0E0"),talk=v("V"),mood="happy",pose="ask" if v("V") else "idle"); worker(c,1620+50*math.sin(t*3),985,.6,t,-1,hx("FFD0E0"),mood="sad")
    elif q=="a4":
        grad(c,"7FE0FF","2FA8E0"); c.arc(1600,190,90,0,7); c.set_source_rgb(*hx("FFF1A8")); c.fill(); box(c,-10,720,W+20,400,0,hx("1F7FC0"))
        for n in range(12): c.arc(n*180+40*math.sin(t+n),735,46,math.pi,0); c.set_source_rgb(*hx("49B4EA")); c.fill()
        c.save(); c.translate(960,860); c.scale(1,.3); c.arc(0,0,560,0,7); c.restore(); c.set_source_rgb(*hx("FFE0A0")); c.fill()
        c.set_source_rgb(*hx("9A6236")); c.set_line_width(40); c.move_to(1290,850); c.curve_to(1320,650,1260,520,1230,440); c.stroke()
        for n in range(6): c.save(); c.translate(1230,440); c.rotate(-2.9+n*.55+.04*math.sin(t*2)); c.move_to(0,0); c.curve_to(80,-60,170,-50,240,20); c.curve_to(160,10,80,20,0,0); c.set_source_rgb(*hx("2E9B57")); c.fill(); c.restore()
        person(c,900,900,1.0,hx("8FA3C8"),t,1,mood="happy",pose="up" if u>3.4 else "idle",tie=True)
        for n,(a,t0) in enumerate((("BAD GRADES",.9 if 0 else 1.5),("LEFT SCHOOL",2.3),("OWNS AN ISLAND",3.6))): big(c,a,440,230+n*140,u-t0,104,(RED,ORG,YOU)[n],-.03)
    elif q in("a5","a6","a7"):
        on=1 if q=="a7" else sm((u-2.4)/.8) if q=="a6" else 0
        still(c,"stage",stage)
        if on>0:
            for r in range(4):
                for n in range(13): x=120+n*142+(r%2)*66; y=560+r*105; person(c,x,y+(0 if r else 0),.42+r*.03,hx(KC[(n*3+r)%6]),t+n+r,1 if n<7 else -1,mood="sad" if (n+r)%3 else "n")
            c.set_source_rgba(.05,.04,.12,.92-.75*on); c.paint() if on<1 else None
        spot(c,960,230,.30)
        person(c,900,900,.98,hx("8FA3C8"),t,1,talk=1 if q!="a7" and u>.3 else 0,mood="happy",tie=True,pose="idle"); box(c,1008,560,10,340,4,hx("8890A8")); c.arc(1013,545,26,0,7); c.set_source_rgb(*hx("3A3F55")); c.fill()
        if q=="a5": big(c,"THE WINNER",960,190,u-.5,130,YOU)
        if q=="a6" and u>2.6: big(c,"THE OTHERS",960,190,u-2.6,140,WH)
        if q=="a7": hero(c,430,1010,.95,t,1,talk=k,mood="sad",spin=.5)
    elif q=="a8":
        rays(c,"6A4BFF","1C0E55",t); big(c,"SURVIVORSHIP",960,300,u-.6,190,YOU); big(c,"BIAS",960,520,u-.95,230,WH)
        for n in range(9): 
            up=n==4; person(c,200+n*190,905-(120*sm((u-2)/.6) if up else 0),.42,YOU if 0 else hx("FFE08A" if up else "4A3A8C"),t+n,1,mood="happy" if up else "n")
        if u>2: box(c,890,800,140,110,8,GRN)
    elif q=="a9":
        still(c,"lab",lab); n_=int(11745*sm((u-1.0)/2.6)); big(c,f"{n_:,}",960,240,u-.2,230,YOU,0); text(c,"powerful Americans",960,325,58,WH)
        for n,(a,t0) in enumerate((("BILLIONAIRES",4.5),("BOSSES",5.5),("JUDGES",6.2),("SENATORS",6.9))):
            if u>t0-.2: x=300+n*440; person(c,x,905,.68,hx(KC[n]),t+n,1 if n<2 else -1,tie=True,mood="happy"); box(c,x-190,905-515-0,380,66,16,LINE); text(c,a,x,905-515+50,50,YOU,"Anton")
        src(c,"Wai & Rindermann")
    elif q=="a10":
        still(c,"lab",lab); f=sm((u-1.9)/1.0); big(c,"HOW MANY WENT TO COLLEGE?",960,120,u,96,WH,0)
        for n in range(100):
            x=140+(n%20)*50; y=270+(n//20)*130; on=n<94*f; c.arc(x,y-18,15,0,7); c.set_source_rgb(*(GRN if on else hx("4A5680"))); c.fill(); c.arc(x,y+32,23,math.pi,0); c.fill()
        if u>1.9: big(c,f"{round(94*f)}%",1500,560,u-1.9,330,GRN,0); text(c,"about 94 in 100",1500,680,52,WH)
        src(c,"Wai & Rindermann")
    elif q=="a11":
        still(c,"lab",lab); big(c,"PAY PER WEEK",560,130,u,100,WH,0); text(c,"USA 2025, full-time workers, median",560,190,36,hx("A9B6DD")); mx=1578
        for n,(a,val,t0,col) in enumerate((("no high school diploma",770,1.8,RED),("bachelor's degree",1578,4.8,GRN))):
            g=sm((u-t0)/.8); x=900+n*560; h=val/mx*620*g; box(c,x-150,870-h,300,h+2,18,col); text(c,f"${val:,}",x,850-h,100,WH,"Anton",a=cl(g*4-3)); text(c,a,x,925,44,WH,ol=4)
        baker(c,320,F+30,.8,t,1,mood="n"); src(c,"US Bureau of Labor Statistics")
    elif q=="a12":
        with cam(c,1.2,860,500): gym(c,t); baker(c,560,F,1.05,t,1,talk=k,mood="happy"); nora(c,1180,F,1.0,t,-1,mood="n",pose="shrug")
        big(c,"TEAM NORA",960,150,u-.3,140,SKY)
    elif q=="g1":
        rays(c,"4FC3F7","123B66",t); nora(c,430,1130,1.35,t,1,mood="happy",pose="ask"); c.save(); c.translate(1270,520); c.rotate(.04); e=back(u/.3); c.scale(e,e); box(c,-280,-330,560,640,18,WH); text(c,"REPORT CARD",0,-240,72,DK,"Anton")
        for n,a in enumerate(("Math","English","Science","Sports")): text(c,a,-230,-130+n*100,54,DK,anchor=0); text(c,("A+","A+","A+","B")[n],200,-126+n*100,72,(GRN if n<3 else ORG),"Anton")
        c.restore(); big(c,"10,000+ STUDENTS",1270,930,u-3.6,90,YOU,0); src(c,"French et al., 2015")
    elif q=="g2":
        still(c,"lab",lab); src(c,"French et al., 2015")
        if u<3.0: 
            for n,(g,x,col) in enumerate((("B",560,ORG),("A",1360,GRN))):
                if u>1.6*n*.8+.4: big(c,g,x,700,u-.4-n*1.3,480,col,0)
            big(c,"+1 GRADE POINT",960,160,u-.2,110,WH,0); 
            if u>1.2: seg(c,[(800,560),(800+280*sm((u-1.2)/.4),560)],30,YOU)
        else:
            big(c,"PAY LATER IN LIFE",960,140,u-3.0,100,WH,0)
            for n,(a,vv,t0,col) in enumerate((("men",12,4.2,SKY),("women",14,6.6,PNK))):
                x=600+n*640; e=sm((u-t0)/.6); box(c,x-130,870-480,260,482,14,hx("51619A")); box(c,x-130,390-vv*4.8*e,260,vv*4.8*e+4,8,col); text(c,a,x,925,50,WH); 
                if e>0: big(c,f"+{vv}%",x+240,410,u-t0-.3,130,col,0)
            
    elif q=="g3":
        still(c,"stage",stage); spot(c,960,280); nora(c,900,900,1.1,t,1,talk=k,mood="happy",pose="hold"); 
        for n in range(7): c.save(); c.translate(1030,560); c.rotate(-.5+n*.14); box(c,-46,-150,92,130,8,(WH,hx("DDE9FF"))[n%2]); text(c,"7x8",0,-75,36,DK,"Anton"); c.restore()
        big(c,"BEST STUDENT",960,170,u,120,SKY)
    elif q=="g4":
        with cam(c,1.05+.35*p,960,620):
            still(c,"arch",archive); o=sm((u-2.6)/.7); bulb(c,960,640,700,.25+.3*o); box(c,700,640,520,280,12,hx("B58D50")); box(c,820,730,280,100,8,hx("F1E2B8")); text(c,"1968",960,806,80,hx("6B4A2B"),"Anton"); c.save(); c.translate(700,640); c.rotate(-.9*o); box(c,-16,-50,552,56,8,hx("8E6A35")); c.restore()
            for n in range(30): a=(n*.618)%1; y=640-((u-2.6)*160+n*31)%420 if u>2.6 else 2000; c.arc(720+a*480+20*math.sin(t+n),y,3+n%4,0,7); c.set_source_rgba(1,.95,.7,.6); c.fill()
        if u<1.3: big(c,"CASE CLOSED?",960,300,u,190,WH)
    elif q in("l1","l2"):
        still(c,"oldc",oldclass); text(c,"LUXEMBOURG 1968" if q=="l1" else "",960,310,84,hx("DCE8D8"),"Anton")
        if q=="l2":
            for n,(a,t0) in enumerate((("Do you work hard?",.1),("Do you feel responsible?",1.4),("Do you break rules?",2.9))):
                if u>t0: text(c,a,960,222+n*82,54,(WH,WH,YOU)[n],"Poppins",a=cl((u-t0)*5))
        for r in range(2):
            for n in range(6):
                x=260+n*280+(r*0); y=830+r*140
                kid(c,x,y,.52+r*.08,tuple(lerp(a,b,.45) for a,b in zip(hx(KC[(n+r*2)%6]),SEP)),t+n*2+r,1 if n<3 else -1,mood="sly" if n==4 and r==1 and q=="l2" and u>2.9 else "n",pose="think" if (n+r)%2 and q=="l1" else "idle"); desk(c,x,y+30,.62)
        c.set_source_rgba(.6,.42,.18,.13); c.paint(); 
        if q=="l2" and u>3.2: c.save(); a=(u-3.2); c.translate(1380-a*420,640-math.sin(a*2)*170); c.rotate(-.2); c.move_to(60,0); c.line_to(-50,-34); c.line_to(-26,0); c.line_to(-50,26); c.close_path(); c.set_source_rgb(*WH); c.fill(); c.restore()
        src(c,"Spengler et al., 2015")
    elif q=="l3":
        z=u<1.7; still(c,"dA" if z else "dB",dots("a",0) if z else dots("b",1)); big(c,"1968: ALMOST 3,000 CHILDREN" if z else "2008: 745 PEOPLE",960,130,u if z else u-1.7,90,WH if z else YOU,0); src(c,"Spengler et al., 2015")
        if u>4.7:
            for n in range(3): person(c,560+n*400,975,.85,hx(KC[n+1]),t+n,1 if n<2 else -1,mood="happy",pose="wave" if n==1 else "idle"); 
            big(c,"AGE 52",960,560 if 0 else 330,u-4.8,150,WH)
    elif q=="l4":
        rays(c,"2ED6A1","0B4B4F",t); person(c,960,1000,1.15,hx("A2C98B"),t,1,mood="happy",pose="shrug" if u>2 else "idle",tie=True); big(c,"BETTER JOBS",960,200,u-.3,140,WH); big(c,"HARD-WORKING",430,520,u-1.5,120,YOU); big(c,"RESPONSIBLE",1500,520,u-1.9,120,YOU); src(c,"Spengler et al., 2015")
    elif q=="l5":
        rays(c,"3FC1B0","0D3A4A",t); big(c,"NOW THE MONEY",960,180,u,140,GRN)
        if u<2: bill(c,960,580,2.4*back((u-.3)/.3) if u>.3 else .001,"$$$",.05*math.sin(t*5))
        for n,(a,t0) in enumerate((("SAME IQ",2.0),("SAME KIND OF FAMILY",3.1),("SAME SCHOOLING",4.4))):
            e=back((u-t0)/.25) if u>t0 else 0
            if e: c.save(); c.translate(960,400+n*170); c.scale(e,e); box(c,-420,-66,840,132,30,LINE,.85); c.arc(-350,0,42,0,7); c.set_source_rgb(*GRN); c.fill(); c.set_source_rgb(*LINE); c.set_line_width(12); c.set_line_cap(1); c.move_to(-370,0); c.line_to(-355,16); c.line_to(-328,-18); c.stroke(); text(c,a,-280,26,74,WH,"Anton",0); c.restore()
    elif q in("l6","q1","l7"):
        uu=u if q=="l6" else 99; rays(c,"8A5BFF","2A1470",t); win=q=="l7"
        for n,(a,t0,col,x) in enumerate((("RESPONSIBLE",1.6,"A2C98B",390),("HARD-WORKING",2.6,"C58BD9",960),("RULE BREAKER",3.9,"FFB05A",1530))):
            up=60*back(u/.3) if win and n==2 else 0; dim=win and n!=2
            box(c,x-230,800-up,460,150+up,16,hx("FFC83D") if win and n==2 else hx("4B35A0")); kid(c,x,800-up,.92,hx(col) if not dim else hx("6A5E9A"),t+n,1 if n<2 else -1,mood="sly" if n==2 else "happy" if not dim else "sad",pose=("idle","think","cross")[n] if not(win and n==2) else "up")
            big(c,("A  ","B  ","C  ")[n]+a,x,885-up*.5,uu-t0,70,DK if win and n==2 else WH,0) if not(win and n==2) else text(c,a,x,880-up*.4,76,DK,"Anton")
        big(c,"WHO EARNS MORE LATER?" if not win else "THIS ONE",960 if not win else 1530,120 if not win else 190,uu if not win else u,100,YOU if not win else GRN,0)
        if q=="q1": countdown(c,u,675,330,100)
        if win:
            for n in range(40): box(c,(n*197+31)%W,(n*331+t*520)%900,16,24,4,[RED,GRN,YOU,SKY,PNK][n%5])
        src(c,"Spengler et al., 2015") if win else None
    elif q=="l8":
        still(c,"stage",stage); spot(c,960,280); rico(c,900,900,1.1,t,1,talk=k,mood="sly",pose="shrug"); box(c,1048,540,10,360,4,hx("8890A8")); c.arc(1053,525,26,0,7); c.set_source_rgb(*hx("3A3F55")); c.fill(); big(c,"THANKS, NOBODY",960,170,u-.8,120,hx("FFA07A"))
    elif q in("l9","l10"):
        with cam(c,1.3 if q=="l9" else 1.75,800,470): gym(c,t); baker(c,680,F,1.05,t if q=="l9" else ST[i],1,talk=k if q=="l9" else 0,mood="happy" if q=="l9" else "n")
        if q=="l10": big(c,"NOT SO FAST",1300,320,u,150,RED)
    elif q=="w1":
        still(c,"lab",lab); src(c,"a link, not a cause"); 
        big(c,"TROUBLE",430,430,u-.9,150,hx("FFA07A"),0); big(c,"RICH",1490,430,u-1.5,190,GRN,0)
        if u>1.2: seg(c,[(680,380),(1240,380)],24,GREY)
        if u>1.9: big(c,"?",960,450,u-1.9,260,YOU,0)
        for n,(a,t0) in enumerate((("1 STUDY",2.6),("1 SMALL COUNTRY",3.6),("REASON UNKNOWN",5.0))):
            if u>t0: e=back((u-t0)/.25); c.save(); c.translate(380+n*580,720); c.rotate(-.05+.05*n); c.scale(e,e); box(c,-260,-65,520,130,16,WH); text(c,a,0,28,70,DK,"Anton"); c.restore()
    elif q=="w2":
        still(c,"off",office); big(c,"JOB INTERVIEW 1",560,330,u-1.6,96,WH) if u<2.9 else big(c,"JOB INTERVIEW 2",560,330,u-2.9,96,YOU)
        boss(c,1400,F,1.0,t,-1,mood="n"); box(c,1080,700,560,40,10,hx("8A4F2A")); box(c,1110,740,500,190,6,hx("6B3B1E")); chair(c,560,F+20,1.1,SKY)
    elif q in("w3","w4","w5","w6","w7","w8"):
        z={"w4":(1.25,760),"w6":(1.7,640),"w8":(1.35,760),"w7":(1.3,1160)}.get(q,(1.0,960)); R_=q in("w5","w6","w7","w8")
        with cam(c,z[0],z[1],500):
            still(c,"off",office); boss(c,1400,F,1.0,t,-1,talk=v("B"),mood="sad" if q in("w7","w8") else "n",pose="cross" if q=="w7" else "idle"); box(c,1080,700,560,40,10,hx("8A4F2A")); box(c,1110,740,500,190,6,hx("6B3B1E"))
            if q!="w8": plant(c,1560,690-60,.8,t)
            if R_: rico(c,600,F,1.05,t,1,talk=v("R"),mood="sly",pose="hold" if q=="w8" else "cross" if q!="w6" else "ask")
            else: nora(c,600+(6*math.sin(t*20) if q=="w4" else 0),F,1.02,t,1,talk=v("A"),mood="happy",pose="shrug" if q=="w4" and 1<u else "idle")
            if q=="w8": plant(c,730,560,.8,t)
        if q in("w3","w5"): say(c,"$3,000",1330,190,u-.6,1,size=120)
        if q=="w4": big(c,"DEAL",1450,250,u-.2,160,SKY)
        if q=="w6": say(c,"$4,000",1330,270,u,-1,YOU,LINE,150)
        if q=="w7": say(c,"$3,800",1450,190,u-.3,1,GRN,LINE,130)
        if q=="w8": big(c,"+ PLANT",1480,260,u-.1,170,GRN)
    elif q=="w9":
        c.save(); rays(c,"FFB347","7A2E12",t); g=sm((u-1.2)/1.2); 
        rico(c,520,1000,lerp(.55,1.2,g),t,1,talk=1 if u<4 else 0,mood="sly",pose="ask",tall=lerp(.86,1,g)); say(c,"But WHY?" if g<.5 else "Can I have more?",1190,330,u-.2 if g<.5 else u-1.9,-1,size=100); c.restore()
        big(c,"A GUESS, NOT A FACT",1160,740,u-3.7,120,WH)
    elif q=="w10":
        still(c,"lab",lab); src(c,"Papageorge, Ronda & Zheng")
        big(c,"DISRUPTIVE KIDS",960,140,u-1.2,110,hx("FFA07A"),0); rico(c,960,F,.8,t,1,mood="n",tall=.86,pose="shrug")
        up=sm((u-3.0)/.6); dn=sm((u-6.0)/.6)
        for x,a,e,col,sg in((420,"PAY LATER",up,GRN,1),(1500,"BOYS' EDUCATION",dn,RED,-1)):
            if e>0:
                c.save(); c.translate(x,520); c.scale(e,e*sg); c.move_to(0,-190); c.line_to(150,-20); c.line_to(66,-20); c.line_to(66,170); c.line_to(-66,170); c.line_to(-66,-20); c.line_to(-150,-20); c.close_path(); c.set_source_rgb(*col); c.fill(); c.restore(); text(c,a,x,810,64,WH,"Anton",a=e)
    elif q=="w11":
        for n,(a,b,x) in enumerate((("6FA8FF","1E3F8A",0),("FF9B6A","8A2E12",960))): c.save(); c.rectangle(x,0,960,H); c.clip(); g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint(); c.restore()
        nora(c,480,1110,1.25,t,1,mood="happy",pose="wave" if u<1.6 else "idle"); rico(c,1440,1110,1.25,t,-1,mood="sly",pose="wave" if 1.6<u<3 else "cross"); big(c,"NORA",480,220,u-.6,180); big(c,"RICO",1440,190,u-1.4,180)
        if u>3.2: e=back((u-3.2)/.3); c.save(); c.translate(960,560); c.scale(e,e); box(c,-250,-70,500,140,26,RED); text(c,"SUBSCRIBE",0,42,104,WH,"Anton"); c.restore()
        else: big(c,"OR",960,560,u-1,150,YOU)
    elif q in("t1","t2","q2"):
        rays(c,"2ED6A1","0A3F3A",t); uu=u if q=="t1" else 99; big(c,"YOUR TURN",960,130,uu,120,YOU,0)
        for n,(x,t0,a,b) in enumerate(((500,1.6,"$1","TODAY"),(1420,3.4,"$2","IN ONE WEEK"))):
            if uu>t0: e=back((uu-t0)/.3); wob=.04*math.sin(t*3+n); bill(c,x,430,1.7*e,"$1",wob,GRN); 
            if uu>t0 and n: bill(c,x+36,500,1.7*e,"$1",-.06+wob,hx("A6F2B6"))
            big(c,("A  ","B  ")[n]+b,x,800,uu-t0-.3,100,WH,0)
        if q!="t1": countdown(c,u if q=="q2" else 0,960,500,120) if q=="q2" else big(c,"?",960,570,u,260,WH,0)
    elif q=="t3":
        still(c,"class",classroom); text(c,"$1 NOW  or  $2 NEXT WEEK",960,235,76,hx("CFEBDD"),"Anton"); src(c,"Duckworth & Seligman, 2005")
        for n in range(5): x=280+n*340; g=n==1 and u>2.6; kid(c,x,F,.88,hx(KC[n]),t+n,1 if n<3 else -1,mood="happy" if g else "n",pose="up" if g else "think" if u>2.6 else "idle"); (bill(c,x,405,.6,"$1",.1) if g else None)
        big(c,"1 IN 5",620,560 if 0 else 220,u-2.7,110,YOU) if 0 else None
    elif q in("t4","t5"):
        still(c,"lab",lab); src(c,"Duckworth & Seligman, 2005"); g=sm((u-2.6)/.6) if q=="t5" else 0
        big(c,"WHAT EXPLAINS GRADES?",760,130,u if q=="t4" else 99,96,WH,0)
        for n,(a,h,col,t0) in enumerate((("SELF-DISCIPLINE",560,YOU,.6),("IQ",250,SKY,2.9))):
            x=620+n*680; hh=lerp(120,h,g); 
            if q=="t5" or u>t0: box(c,x-160,860-hh,320,hh,18,col); text(c,a,x,925,58,WH,"Anton"); text(c,"?" if g<.1 else ("more than 2x" if n==0 else ""),x,860-hh+88 if n==0 else 845-0,50 if g>.1 else 90,DK,"Anton")
        if g>.1: text(c,"(simple drawing)",1700,860,30,hx("A9B6DD"))
        if q=="t4": nora(c,960,870,.55,t,-1,mood="n",pose="think")
        if q=="t5": nora(c,960,870,.55,t,-1,mood="happy",pose="up" if g>.5 else "idle")
    elif q=="t6":
        still(c,"brain",brainroom); screen(c,t,lambda:(rays(c,"FFD23D","C9530E",t),text(c,"GRADES",960,480,230,WH,"Anton",ol=14),text(c,"= brains + effort + ...",960,740,120,DK,"Anton")))
        for n,x in enumerate((430,960,1490)): worker(c,x,985,.74,t,1 if n<2 else -1,hx(("D9CCFF","FFD0E0","BFF0E0")[n]),mood="happy",pose=("think","shrug","ask")[n])
    elif q=="t7":
        still(c,"lab",lab); big(c,"A",960,640,99 if u>0 else 0,620,GRN,0); big(c,"\"I'M SMART\"",430,330,u-1.3,110,WH); big(c,"\"I DID THE",1480,330,u-3.0,110,YOU); big(c,"BORING THING\"",1480,460,u-3.2,110,YOU)
        for n in range(8): box(c,250,850-n*34,300+(n*37)%60,30,6,[RED,SKY,ORG,GRN,PNK][n%5])
        nora(c,1480,F+20,.62,t,-1,mood="n",pose="think")
    elif q in("t8","t9"):
        with cam(c,1.25,760 if q=="t8" else 1120,490):
            gym(c,t); nora(c,640,F,1.0,t,1,talk=v("A"),mood="sad" if q=="t8" else "angry",pose="shrug" if q=="t8" else "idle"); rico(c,1190,F,1.02,t,-1,talk=v("R"),mood="sly",pose="hold" if q=="t9" else "idle")
            if q=="t9": c.save(); c.translate(1050,560); c.rotate(-.1); box(c,-80,-110,160,200,8,hx("2E6BB0")); box(c,-70,-100,14,180,2,hx("1D4A80")); text(c,"FROGS",10,-20,46,YOU,"Anton"); c.restore()
        if q=="t9": big(c,"20 YEARS LATE",700,260,u-.7,130,RED)
    elif q in("d1","d2","d3","d4","d5"):
        hz=q in("d3","d4","d5"); 
        if q=="d5":
            plain(c,hx("17162B")); spot(c,960,220,.16); hero(c,960,900,lerp(1.05,.85,p),t,1,spin=0.02,mood="sad"); big(c,"JUST THERE",960,220,u-1.4,130,GREY,0); return
        with cam(c,{"d3":1.0,"d4":1.9}.get(q,1.1),{"d1":820,"d2":1000,"d3":960,"d4":1420}[q],{"d4":470}.get(q,530)):
            gym(c,t,q!="d4"); box(c,240,800,900,110,8,hx("7A3528")); finch(c,400,800,.8,t,1,talk=v("T"),mood="happy",pose="ask"); nora(c,700,800,.78,t,1,mood="happy",pose="up" if q!="d3" and u>1.4 or q=="d2" else "idle"); rico(c,980,800,.8,t,-1,mood="sly",pose="up" if q=="d2" else "idle")
            baker(c,1480,F+20,1.0,t if q!="d4" else ST[i],-1,talk=v("Y"),mood="happy" if not hz else "sad",spin=.02 if hz else 1)
            if q!="d1" or u>1.6: c.save(); c.translate(790 if q=="d1" else 700,540); c.restore()
        if q=="d1": big(c,"BEST GRADES",1480,200,u-1.7,110,SKY)
        if q=="d2": big(c,"MOST DETENTIONS",1570,210,u-.1,80,hx("FFA07A"))
        if q=="d3": big(c,"...",1480,260,u-.8,180,WH,0)
    elif q=="mm":   # 17 s without words
        if u<4.2:
            with cam(c,1.05,960,540): still(c,"hall",hall); c.set_source_rgba(.05,.05,.25,.62); c.paint(); x=lerp(150,1500,u/4.2); 
            for n in range(3): c.move_to(300+n*600,0); c.line_to(480+n*600,0); c.line_to(300+n*600,1080); c.line_to(60+n*600,1080); c.close_path(); c.set_source_rgba(.6,.7,1,.10); c.fill()
            baker(c,x,F+20-abs(math.sin(t*4.5))*10,1.0,t,1,spin=.15,mood="sad")
        elif u<8.2:
            z=u-4.2
            with cam(c,1.0+.05*z,960,600):
                still(c,"class",classroom); c.set_source_rgba(.05,.05,.28,.60); c.paint(); c.move_to(0,100); c.line_to(300,60); c.line_to(1250,1080); c.line_to(500,1080); c.close_path(); c.set_source_rgba(.65,.75,1,.16); c.fill()
                for x in(420,1500): desk(c,x,F+20,1.0,"6B5580")
                hero(c,lerp(560,800,sm(z/1.4)),F+10,1.0,t,1,spin=.15,mood="sad",pose="think" if z>2.2 else "idle"); desk(c,1080,F+30,1.1,"8A6A90"); cake(c,1030,F+30-210,.7)
                e=sm((z-1.8)/.6); 
                if e: c.save(); c.translate(1150,F-180-40*e); c.rotate(-.1); box(c,-45,-34,90,68,4,hx("FFFBEF"),e); c.restore()
        elif u<13.4:
            z=u-8.2; grad(c,"5A3E63","2A1C40"); bulb(c,960,520,900,.35*sm(z)); paper(c,960,lerp(1300,520,sm(z/.8)),1.35+.03*z,-.03+.01*math.sin(t),t)
        else:
            z=u-13.4; w_=sm(z/1.2)
            with cam(c,1.5,900,480): still(c,"class",classroom); c.set_source_rgba(*(lerp(.05,1,w_),lerp(.05,.7,w_),.28),.5-.28*w_); c.paint(); hero(c,820,F+10,1.05,t*1.0,1,mood="happy" if z>.6 else "sad",pose="idle"); desk(c,1140,F+30,1.1,"8A6A90"); cake(c,1140,F+30-210,.8)
    elif q=="m1":
        still(c,"stage",stage); c.set_source_rgba(0,0,0,.35); c.paint()
        for n in range(13): person(c,120+n*142,880,.5,hx("2C2650"),t+n,1,mood="n")
        hero(c,960,1040,.95,t,1,spin=.6,mood="n",pose="think")
        big(c,"THE OTHERS",960,250,u-1.0,130,WH)
    elif q in("m2","m3"):
        still(c,"dB",dots("b",1)); src(c,"Spengler et al., 2015")
        if q=="m2": big(c,"745 ANSWERED",960,130,u-3.6,110,YOU,0) if u>3.6 else big(c,"ALMOST 3,000 CHILDREN",960,130,u-1.0,96,WH,0)
        else:
            c.set_source_rgba(.05,.04,.12,.55); c.paint(); big(c,"WHERE ARE THE OTHERS?",960,130,u,100,WH,0)
            if u>1.4: 
                for n in range(5): person(c,320+n*320,930,.85,hx("3A3560"),t+n,1 if n<3 else -1); big(c,"?",320+n*320,520,u-1.5-n*.2,110,YOU,0)
    elif q=="m4":
        rays(c,"FF6B6B","4A0F1E",t); rico(c,480,1120,1.3,t,1,mood="sad",pose="shrug"); 
        for n in range(3):
            e=back((u-.3-n*.2)/.25) if u>.3+n*.2 else 0
            if e: c.save(); c.translate(1000+n*280,520); c.scale(e,e); box(c,-125,-160,250,320,24,WH); text(c,("7","7",":(")[n],0,70,200,(RED,RED,DK)[n],"Anton"); c.restore()
        big(c,"DON'T BET YOUR LIFE",1280,830,u-1.0,110,YOU)
    elif q=="m5":
        gd=u; still(c,"gar",garage); nora(c,lerp(-200,330,sm(u/1.6)),F+10,1.05,t,1,mood="n"); rico(c,lerp(2120,1590,sm(u/1.6)),F+10,1.05,t,-1,mood="n"); big(c,"ONE ROOM",960,300,u-2.3,150,WH)
    elif q in("c1","c2","c3"):
        still(c,"gar",garage); na=q!="c1"; ra=q=="c3"; nora(c,330,F+10,1.0,t,1,mood="happy" if na else "n",pose="up" if q=="c2" and u>1.8 else "idle"); rico(c,1590,F+10,1.0,t,-1,mood="sly",pose="up" if q=="c3" and u>1.5 else "cross")
        box(c,700,520,520,300,20,LINE); text(c,"NORA    RICO",960,600,64,WH,"Anton"); text(c,"1" if na and (q=="c3" or u>2.4) else "0",830,770,170,SKY,"Anton"); text(c,"1" if ra and u>1.7 else "0",1090,770,170,hx("FFA07A"),"Anton")
        if q=="c1": big(c,"COMPANY OWNERS",960,300,u-1.0,120,WH); (big(c,"...as teenagers?",960,440,u-4.0,80,YOU,0) if u>4 else None)
        if q=="c2": big(c,"BETTER TEST SCORES",960,310,u-1.0,110,SKY)
        if q=="c3": big(c,"MORE BROKEN RULES",960,310,u-.5,110,hx("FFA07A"))
        src(c,"Levine & Rubinstein, 2017")
    elif q=="c4":
        rays(c,"FFD23D","B0430E",t); x=lerp(300,130,sm((u-.8)/.4)); nora(c,960-x-110,1010,1.15,t,1,mood="happy",pose="ask" if u>1.2 else "idle"); rico(c,960+x+110,1010,1.15,t,-1,mood="happy",pose="ask" if u>1.2 else "idle"); big(c,"THE MIX",960,220,u-.5,200,WH); src(c,"Levine & Rubinstein, 2017")
    elif q=="c5":
        still(c,"gar",garage); src(c,"Levine & Rubinstein, 2017")
        if u<2.3: rico(c,960,F+10,1.05,t,1,mood="sad",pose="shrug"); big(c,"RULES ALONE: NO",960,190,u-.3,140,RED)
        else:
            z=u-2.3; person(c,520,F+10,.9,hx("A2C98B"),t,1,mood="happy",pose="up"); person(c,1400,F+10,.9,hx("C58BD9"),t,-1,mood="n"); big(c,"A HEAD START",960,190,z-.2,140,YOU)
            for n in range(6): 
                if z>.3+n*.12: box(c,430,F-0-20-n*0,0.1,0.1,0,YOU); c.save(); c.translate(520,0); c.restore()
            for n in range(5): 
                e=sm((z-.4-n*.15)/.25)
                if e>0: bill(c,250,F-40-n*70,.75*e,"$$",.05*(n%2*2-1))
            bill(c,1640,F-40,.6*cl(z),"$",.05)
    elif q in("p1","p2","p3","p4"):
        with cam(c,{"p2":1.4,"p3":1.45,"p4":1.4}.get(q,1.0),{"p2":640,"p3":1300,"p4":960}.get(q,960),570):
            still(c,"oldc",oldclass); text(c,"GROUP PROJECT",960,310,100,hx("DCE8D8"),"Anton")
            nora(c,440,F,.86,t,1,talk=v("A"),mood="angry" if q=="p2" else "n",pose="stop" if q=="p2" else "idle",tall=.86); rico(c,1480,F,.86,t,-1,talk=v("R"),mood="sly",pose="cross",tall=.86); hero(c,1130 if q!="p4" else 1100,F-30,.84,t,-1 if q!="p4" else 1,talk=v("Y"),mood="happy",tall=.86,pose="hold" if q=="p4" else "idle")
            if q=="p4": cake(c,1200,F-300,.6)
            box(c,620,740,760,34,10,hx("B9703F")); box(c,650,774,24,170,4,hx("7A4B2E")); box(c,1326,774,24,170,4,hx("7A4B2E"))
            c.move_to(700,742); c.line_to(800,560); c.line_to(860,560); c.line_to(960,742); c.close_path(); c.set_source_rgb(*hx("8A5A3A")); c.fill()
            for n in range(12): a=(t*1.1+n/12)%1; c.arc(830+math.sin(n*2.4)*110*a,560-190*a+230*a*a,9,0,7); c.set_source_rgb(*(RED if n%2 else ORG)); c.fill()
        if q=="p1": big(c,"NOT ON ANY REPORT CARD",960,150,u-1.0,100,YOU,0)
    elif q=="p5":
        still(c,"lab",lab); big(c,"JOBS WITH LOTS OF PEOPLE SKILLS",960,130,u,86,WH,0); src(c,"Deming, 2017"); g=sm((u-1.2)/3)
        c.save(); c.rectangle(0,0,260+1400*g,1080); c.clip(); c.move_to(260,720); c.curve_to(700,650,1100,500,1660,330); c.set_source_rgb(*GRN); c.set_line_width(26); c.set_line_cap(1); c.stroke(); c.restore()
        text(c,"1980",260,880,60,WH,"Anton"); text(c,"2012",1660,880,60,WH,"Anton"); box(c,220,810,1480,8,4,WH); 
        if u>4: big(c,"ALMOST +12 POINTS",820,360,u-4,100,YOU,0); text(c,"share of all US jobs",820,430,44,WH)
        for n in range(3): person(c,900+n*260,800,.4+.04*n,hx(KC[n]),t+n,1 if n<2 else -1,talk=int(t*1.6+n)%2,mood="happy") if u>1.5+n*.8 else None
    elif q=="p6":
        rays(c,"FF7FA8","521338",t); person(c,960,1100,1.3,hx("E0C070"),t,1,mood="happy",pose="shrug"); 
        for x,a,t0,col in((440,"NUMBERS",2.6,SKY),(1480,"PEOPLE",4.0,YOU)):
            if u>t0: e=back((u-t0)/.3); c.arc(x,520,210*e,0,7); c.set_source_rgba(*LINE,.55); c.fill(); text(c,a,x,560,110,col,"Anton",sc=e)
        big(c,"BOTH",960,210,u-1.0,190,WH); src(c,"Deming, 2017")
    elif q in("r1","r2","r3","r4"):
        z,fx={"r1":(1.35,620),"r2":(1.5,1080),"r3":(1.5,1400),"r4":(1.0,960)}[q]
        with cam(c,z,fx,500):
            gym(c,t); nora(c,1130,F,1.0,t,-1,talk=v("A"),mood="happy",pose="wave" if q=="r2" else "idle"); rico(c,1460,F,1.02,t,-1,talk=v("R"),mood="sly",pose="wave" if q=="r3" else "idle")
            f=max(0,u-1.1) if q=="r4" else 0
            hero(c,560,F,1.05,t if q!="r4" else ST[i],1,talk=v("Y"),mood="sad",pose="hold" if not f else "shrug"); cake(c,560+124+f*40,min(F-10,F-334+f*f*1500),1.0,min(f*1.1,.35))
            if f>.47:
                for n in range(14): a=n*.24; r=min(1,(f-.47)*4); c.arc(700+math.cos(-a)*170*r,F-10-math.sin(a)*90*r,11,0,7); c.set_source_rgb(*(hx("FFB3C9") if n%2 else hx("FFF3DC"))); c.fill()
        if q=="r2": big(c,"MINE",560,230,u,190,SKY)
        if q=="r3": big(c,"MINE",1600,230,u,190,hx("FFA07A"))
        if q=="r4": 
            if u<1.5: big(c,"OURS",960,230,u-.1,260,YOU)
            else: big(c,"SPLAT",255,700,u-1.55,160,PNK)
    elif q in("r5","r6"):
        still(c,"gar",garage); 
        if q=="r5": nora(c,640,F+10,1.05,t,1,talk=k,mood="happy",pose="hold"); box(c,700,480,170,220,6,WH); [box(c,718,505+n*28,120-(n%3)*20,10,4,GREY) for n in range(6)]; rico(c,1330,F+10,1.05,t,-1,mood="happy",pose="up"); bulb(c,1330,200,240,.8); big(c,"WILD IDEA",1330,190,u-.6,120,YOU); big(c,"CONTRACT",560,190,u-1.6,120,SKY)
        else:
            for n in range(4): chair(c,1000+n*220,F+30,.95,[RED,SKY,YOU,GRN][n])
            fall=sm((u-2.3)/.35); c.save(); c.translate(480+330*fall,F+10); c.rotate(-1.25*fall); rico(c,0,0,1.0,t,1,talk=k,mood="happy" if not fall else "sad",pose="up" if fall else "ask"); c.restore(); big(c,"NO SQUEAK",1330,330,u-.8,140,WH) if u<2.3 else big(c,"OUCH",900,330,u-2.4,170,RED)
    elif q in("r7","r8"):
        with cam(c,1.15,960,560): still(c,"night",night); car(c,1300,985,1.05,t); (hero(c,520,990,1.0,t,1,talk=k,mood="n",pose="ask") if q=="r7" else nora(c,620,990,1.0,t,1,talk=k,mood="sly",pose="cross"))
        if q=="r8": e=back((u-.1)/.25); c.save(); c.translate(1340,760); c.rotate(-.12); c.scale(e,e); box(c,-240,-80,480,160,18,RED); text(c,"RENTED",0,50,130,WH,"Anton"); c.restore()
    elif q in("r9","r10","r11","r12"):
        with cam(c,1.2 if q!="r12" else 1.35,940,620):
            gym(c,t); cake(c,960,F+30,1.35,.12); eat=q in("r11","r12"); nora(c,1260,F+20,1.0,t,-1,talk=v("A"),mood="happy",pose="hold" if eat else "think"); rico(c,650,F+20 ,1.02,t,1,talk=v("R"),mood="happy",pose="ask" if q=="r9" else "hold")
            hero(c,330,F,1.0,t,1,spin=1,mood="sad" if q in("r9","r10") else "happy")
            if eat: cake(c,1130,F-300,.5)
            if q!="r9": cake(c,780,F-300,.5)
        if q=="r9": big(c,"5",990,330,u,260,YOU)
        if q=="r10": big(c,"4.8 SECONDS",980,150,u-.5,140,SKY)
        if q=="r12": big(c,"THE BEST THING",960,140,u-.2,140,GRN)
    elif q=="e1":
        rays(c,"6A4BFF","1C0E55",t); hero(c,960,1130,1.3,t,1,mood="happy",pose="shrug" if u<2.6 else "ask"); big(c,"ON AVERAGE:",960,200,u-2.2,110,WH,0); big(c,"NO",380,560,u-3.0,330,RED); big(c,"GRADES HELP",1500,560,u-3.9,140,GRN)
    elif q=="e2":
        rays(c,"FF9B54","6A1E3A",t); 
        for n,(a,t0,col) in enumerate((("TO ASK",1.9,YOU),("TO TRY",3.0,GRN),("TOGETHER",4.4,SKY))):
            x=350+n*610; (nora,rico,hero)[(1,0,2)[n]](c,x,1050,.95,t,1 if n<2 else -1,mood="happy",pose=("ask","up","wave")[n]); big(c,a,x,330,u-t0,130,col)
        big(c,"NOT ON THE REPORT CARD",960,130,u-.4,90,WH,0)
    elif q=="e3":
        rays(c,"2ED6A1","0B4B4F",t); a=u<3.4; hero(c,960,1130,1.35,t,1,mood="happy",pose="think" if a else "ask")
        nora(c,330,1050,.95,t,1,mood="happy",pose="up" if a and u>1.4 else "idle"); rico(c,1590,1050,.95,t,-1,mood="sly",pose="up" if not a else "idle"); big(c,"1. DO THE BORING THING" if a else "2. THEN ASK FOR MORE",960,210,u-1.4 if a else u-3.4,130,SKY if a else hx("FFC3A0"))
    elif q=="e4":
        still(c,"bak",bakery); hero(c,960,F+20,1.05,t,1,mood="happy",pose="wave" if u<3 else "hold"); 
        if u>3.3: nora(c,lerp(-200,560,sm((u-3.3)/.7)),F+20,1.0,t,1,mood="happy",pose="up"); rico(c,lerp(2120,1370,sm((u-3.3)/.7)),F+20,1.0,t,-1,mood="happy",pose="up")
        if u>3: cake(c,1084,F+20-334,.95)
    elif q=="e5":
        with cam(c,1.4,1000,480): gym(c,t); rico(c,680,F,1.0,t,1,mood="n"); nora(c,1130,F,1.05,t,-1,talk=k,mood="angry",pose="stop"); c.arc(1000,300,0.1,0,7); c.fill()
        big(c,"10:00",1500,300,u,190,RED,0)
    elif q=="e6":
        still(c,"night",night); g=max(0,u-.3); x=1300+g*g*330; car(c,x,985,1.05,t,g*g*9)
        for n,(fn,x0) in enumerate(((rico,980),(nora,760),(hero,520))): fn(c,x0+g*430,990-abs(math.sin(t*13+n))*34,.95,t,1,mood="sad" if n!=0 else "happy",pose="up")
        big(c,"RUN!",430,200,u,200,YOU)
    elif q=="x1":
        rays(c,"3FC1B0","0D3A4A",t); hero(c,430,1130,1.4,t,1,mood="happy" if u<1 else "sad",pose="up" if u>3.8 else "shrug")
        big(c,"NEXT TIME",430,190,u-.05,120,WH,0)
        e=back((u-1.0)/.3) if u>1 else 0
        if e: c.save(); c.translate(1310,500); c.scale(e,e); box(c,-440,-260,880,520,30,LINE); box(c,-422,-242,844,484,20,hx("7B2D8C")); text(c,"I SAY YES",0,-40,150,GRN,"Anton"); text(c,"I MEAN NO",0,140,150,RED,"Anton"); c.restore()
    else: raise Exception(q)
VC={"N":WH,"Y":YOU,"A":hx("A9CBFF"),"R":hx("FFB08F"),"T":hx("DDCBFF"),"B":hx("D5DEEC"),"W":hx("D9CCFF"),"V":hx("BFF0E0")}
CAP=[]
for s in SG:
    if not s["who"]: continue
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(" ".join(cur+[w]))>40 or (cur[-1][-1] in ".?!" and len(" ".join(cur))>14)): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur)
    if len(g)>1 and len(g[-1])==1 and len(" ".join(g[-2]+g[-1]))<46: q_=g.pop(); g[-1]+=q_
    wt=[sum(len(w)+1.3+4*sum(w.count(z) for z in ".?!")+2*w.count(",")+(14 if w.strip(",.") in("1968","1980","2012","745") else 6 if "%" in w or w.strip(",.") in("3,000","94","100") else 0) for w in x) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
def draw(t):
    f=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(f); i=max(k for k in range(len(ST)) if t>=ST[k]); c.save(); scene(c,i,t); c.restore()
    for a,b,x,wh in CAP:
        if a-.03<=t<b+.02:
            s=" ".join(x); c.select_font_face("Poppins",0,1); c.set_font_size(54); w=c.text_extents(s)[4]; box(c,960-w/2-28,990,w+56,78,20,LINE,.82); text(c,s,960,1047,54,VC[wh]); break
    a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4); return cv2.cvtColor(a,cv2.COLOR_BGRA2RGB)
if __name__=="__main__":
    if sys.argv[1]=="stills":   # stills out.jpg cols time time ...
        n=int(sys.argv[3]); im=[cv2.resize(draw(float(x)),(1920//n,1080//n),interpolation=cv2.INTER_AREA) for x in sys.argv[4:]]
        while len(im)%n: im.append(np.zeros_like(im[0]))
        cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(im[k:k+n]) for k in range(0,len(im),n)]),cv2.COLOR_RGB2BGR))
    else:                       # render first_frame last_frame out.mp4
        n0,n1,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 21 -preset veryfast -pix_fmt yuv420p -threads 1 {out}.part.mp4".split(),stdin=subprocess.PIPE)
        for n in range(n0,n1): p.stdin.write(draw(n/FPS).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename(out+".part.mp4",out)
