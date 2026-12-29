# Short 11: Grandma never said "bread", false memories from word lists (Roediger & McDermott 1995). Work folder with voice.wav + tl.json:  python3 short11.py stills [times] | audio | render
import sys,os
_f=os.path.abspath(__file__); __file__=os.path.dirname(_f)+"/../010/short10.py"; exec(open(__file__).read().split("def scene(")[0]); __file__=_f
exec(fs[fs.index("def worker("):fs.index("def crowd(")])
PEACH,PLUM,CURL=hx("F6C7A2"),hx("8A4FC4"),hx("F4F1FA"); CRUST,CRUMB=hx("C9793A"),hx("F6D08C"); PAPER=hx("FFFBEF")
WORDS=(("l1","BUTTER"),("l2","JAM"),("l3","FLOUR"),("l4","MILK"),("l5","TOASTER"),("l6","DOUGH"),("l7","SANDWICH BAGS"),("l8","JELLY"))
def granny(c,x,y,s,t,dir=1,talk=0,**k):   # white curls, round glasses, plum cardigan, pearls
    hy=HY(x,t,talk); c.save(); c.translate(x,y); c.scale(s*dir,s); circ(c,-30,hy-132,66,CURL,8); [circ(c,112*math.cos(a),hy-6+112*math.sin(a),42,CURL,8) for a in [math.pi*(.88+.155*n) for n in range(9)]]; c.restore()
    person(c,x,y,s,PEACH,t,dir,talk=talk,**k); c.save(); c.translate(x,y); c.scale(s*dir,s)
    br=math.sin(t*2.6+x)*4; poly(c,[(-79,-372+br),(-60,-408+br),(60,-408+br),(79,-372+br),(68,-190),(104,-62),(-104,-62),(-68,-190)],hx('FFB3C7'),7); [circ(c,a,b,8,WH) for a,b in((-60,-100),(-20,-120),(20,-95),(62,-115),(0,-200),(4,-290))]; [poly(c,p,PLUM,6) for p in ([(-80,-380+br),(-34,-408+br),(-6,-160),(-78,-150)],[(80,-380+br),(40,-408+br),(26,-160),(70,-150)])]; [circ(c,-44+n*15,-398+br+13*math.sin(n*math.pi/6),9,WH,3) for n in range(7)]
    [circ(c,104*math.cos(a),hy+104*math.sin(a),30,CURL) for a in [math.pi*(1.1+.133*n) for n in range(7)]]
    c.set_source_rgb(*PLUM); c.set_line_width(8); c.new_path(); [(c.new_sub_path(),c.arc(e,hy-2,31,0,7)) for e in(4,68)]; c.stroke(); c.restore()
def loaf(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.new_path(); c.move_to(-150,70); c.line_to(-150,-10); c.curve_to(-190,-90,-90,-110,0,-104); c.curve_to(90,-110,190,-90,150,-10); c.line_to(150,70); c.close_path(); c.set_source_rgb(*CRUST); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(12); c.set_line_join(1); c.stroke()
    [line(c,[(k-22,-62),(k+18,-8)],15,CRUMB) for k in(-80,0,80)]; c.restore()
def cat(c,x,y,s,t,dir=1,up=0):
    c.save(); c.translate(x,y); c.scale(s*dir,s); G,D=hx("FF9B54"),hx("D9712E"); w=14*math.sin(t*3); c.new_path(); c.move_to(-90,-20); c.curve_to(-170,-20,-170,-120,-130-w,-130); 
    c.set_source_rgb(*LINE); c.set_line_width(38); c.set_line_cap(1); c.stroke_preserve(); c.set_source_rgb(*G); c.set_line_width(24); c.stroke(); ell(c,-10,-56,100,58,G,9)
    [line(c,[(k,-104),(k+6,-72)],11,D) for k in(-50,-20,10)]; [poly(c,p,G,8) for p in([(40,-140),(46,-192),(82,-156)],[(98,-156),(134,-192),(140,-140)])]; circ(c,90,-112,56,G,9)
    if up: [(circ(c,e,-118,15,WH,5),circ(c,e+3,-117,6,LINE)) for e in(70,112)]
    else: [line(c,[(e-12,-116),(e,-108),(e+12,-116)],7,LINE) for e in(70,112)]
    poly(c,[(84,-98),(98,-98),(91,-90)],PNK); c.restore()
def cart(c,x,y,s,t,full=1,rot=0):   # front of the cart looks right
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if full: [rbox(c,a,-420-h,w,h+120,12,hx(cc),8) for a,w,h,cc in((-105,80,70,"6FC3FF"),(-15,70,120,"FF8FA3"),(65,85,50,"6EE58A"))]
    P=[(-150,-380),(190,-380),(150,-150),(-110,-150)]; poly(c,P,hx("DDE6FF")); 
    for z in(0,.2,.4,.6,.8,1): line(c,[(lerp(-150,190,z),-380),(lerp(-110,150,z),-150)],9,LINE)
    for z in(0,.33,.66,1): line(c,[(lerp(-150,-110,z),lerp(-380,-150,z)),(lerp(190,150,z),lerp(-380,-150,z))],9,LINE)
    line(c,[(-150,-380),(-215,-430)],16,LINE); line(c,[(-245,-430),(-200,-430)],28,RED); line(c,[(-110,-150),(-125,-62),(160,-62)],13,LINE)
    for a in(-105,140):
        circ(c,a,-30,30,LINE); circ(c,a,-30,12,WH); line(c,[(a,-30),(a+24*math.cos(t*14),-30+24*math.sin(t*14))],6,WH)
    c.restore()
PCOL=("FF8FA3","6FC3FF","6EE58A","C79BFF","FF9B54","3FC1B0","FFE27A")
def aisle(c,t,v=900):
    grad(c,"E9F7FF","9ED9F2"); o=t*v
    for r,y in enumerate((560,800,1040,1270)):
        box(c,-10,y-206,1100,220,0,hx("5E86C9")); k0=int(o//130)
        for k in range(k0-1,k0+10):
            x=k*130-o; h=(k*37+r*53)%5; cc=hx(PCOL[(k*3+r*2)%7])
            if (k+r)%3==0: circ(c,x+50,y-62,50,cc,7); rbox(c,x+26,y-136,48,28,8,WH,6)
            else: rbox(c,x+8,y-120-h*12,92,118+h*12,10,cc,7); box(c,x+22,y-92-h*6,64,34,8,WH,.85)
        box(c,-10,y,1100,30,0,LINE); box(c,-10,y+5,1100,20,0,WH)
        for k in range(k0-1,k0+10): 
            if (k+r)%2==0: box(c,k*130-o+30,y+3,46,26,5,YOU)
    box(c,-10,1300,1100,700,0,hx("F7E9D0")); box(c,-10,1300,1100,12,0,LINE)
    for k in range(-1,9): x=k*170-(o*1.15)%170; poly(c,[(x,1312),(x+85,1312),(x+20,1920),(x-110,1920)],hx("F0D9B4"))
def kitchen(c,t):
    grad(c,"BFEBD2","8FD1B8"); [box(c,x*120-10,0,56,1310,0,WH,.13) for x in range(-4,14)]
    rbox(c,90,470,330,330,18,hx("8FD8FF"),14); circ(c,330,560,46,hx("FFE27A")); ell(c,190,650,80,30,WH); box(c,246,470,16,330,0,WH); box(c,90,626,330,16,0,WH); poly(c,[(70,450),(250,450),(90,640)],hx("FF8FA3"),8); poly(c,[(440,450),(260,450),(420,640)],hx("FF8FA3"),8)
    rbox(c,560,640,450,28,8,WOOD,8); [(rbox(c,x,640-h-8,80,h,16,hx(cc),7),box(c,x-6,618-h,92,22,8,LINE)) for x,h,cc in((600,96,"FF9B54"),(715,130,"6FC3FF"),(830,84,"C79BFF"))]
    box(c,-500,1300,2100,700,0,hx("E7A66E")); box(c,-500,1300,2100,14,0,LINE); [box(c,-500,1420+n*130,2100,7,0,hx("C98650")) for n in range(5)]
def phone(c,x,y,w,h,t,fn):
    rbox(c,x-w/2-18,y-h/2-18,w+36,h+36,56,hx("2B2952"),10); c.save(); rr(c,x-w/2,y-h/2,w,h,40); c.clip(); c.new_path(); fn(); c.restore(); box(c,x-60,y-h/2+14,120,22,11,LINE)
def sheet(c,x,y,s,on,k=1):
    c.save(); c.translate(x,y); c.scale(s,s); rbox(c,-70,-88,140,176,12,PAPER if on<.5 else hx("FFD6DA"),8); [line(c,[(-46,yy),(20+(yy*7)%30,yy)],9,hx("AEB6D6")) for yy in(-56,-28,0)]
    if on>0: c.scale(back(on),back(on)); loaf(c,0,44,.33)
    c.restore()
def headphones(c,x,y,s,t):
    hy=HY(x,t); c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.arc(0,hy-6,124,math.pi,2*math.pi); c.set_source_rgb(*LINE); c.set_line_width(26); c.stroke(); [rbox(c,d*118-26,hy-46,52,96,24,RED,8) for d in(-1,1)]; c.restore()
def swirlbg(c,t):
    grad(c,"3A1F8F","160A42"); spiral(c,540,850,t*.55,.55,hx("7B61FF"),1300); spiral(c,540,850,t*.55+1.5,.35,hx("FF7AC6"),1300)
def scene(c,i,t):
    q=SG[i]["id"]; u=t-ST[i]; d=EN[i]-ST[i]; s=SG[i]; r=s["d"]; k=1 if s["t"]<t<s["t"]+s["d"]-.06 else 0; pop=lambda w:back(w/.2) if w>0 else .001; A=at
    if q=="a":
        hit=max(0,1-t/.4); two=u>1.62; aisle(c,t,1100); c.save(); c.translate(14*math.sin(t*55)*hit,0); w=.05*math.sin(t*9)
        c.save(); c.translate(400,1760); c.rotate(-.09+w); hero(c,-110,-40,1.25,t,1,spin=5,mood="nerv",pose="ask"); c.restore(); cart(c,720,1770,1.32,t,1,-.10+w)
        for n in range(4): z=(t*.9+n*.25)%1; c.save(); c.translate(760-420*z+n*40,1080-560*z+760*z*z); c.rotate(t*6+n); rbox(c,-34,-44,68,88,12,hx(PCOL[n]),8); c.restore()
        [line(c,[(20+n*30,1000+n*170),(150+n*24,1000+n*170)],10,WH) for n in range(3)]; tag(c,"You",250,835,YOU); c.restore()
        if not two: text(c,"YOUR BRAIN",540,250,205,WH,"Anton",ol=30,sc=1+.12*hit,rot=-.03); text(c,"WILL TRICK YOU",540,435,148,YOU,"Anton",ol=28,sc=1+.12*hit,rot=-.03)
        else: text(c,"REMEMBER",540,250,205,WH,"Anton",ol=30,sc=pop(u-1.62),rot=.02); text(c,"THIS LIST",540,450,205,GRN,"Anton",ol=30,sc=pop(u-1.8),rot=.02)
    elif q[0]=="l":
        n=int(q[1])-1; cols=(("FFD25E","F08A2C"),("FF7FA8","A82460"),("8FA6FF","3B3FA8"),("6FD3FF","1E6FB0"),("FF8A5C","B1332F"),("B98CFF","55289A"),("63DDAE","137A63"),("FF7AC6","8A2A8E"))[n]
        rays(c,*cols,t*3,cy=760); box(c,0,1640,W,400,0,hx(cols[1])); box(c,0,1632,W,12,0,LINE); z=1+.035*max(0,1-u/.18)
        c.save(); c.translate(540,850); c.scale(z,z); c.translate(-540,-850); phone(c,540,850,620,690,t,lambda:(grad(c,"BFEBD2","8FD1B8"),granny(c,540,1560,1.28,t,1 if n%2 else -1,talk=k,mood="happy",pose="ask"))); c.restore(); tag(c,"Grandma",540,1180,CURL)
        hero(c,230,1830,.86,t,1,spin=2+n*.6,mood="happy" if n<4 else "nerv",pose="think"); cart(c,700,1790,.98,0,1); 
        wd=WORDS[n][1]; text(c,wd,540,425,262 if len(wd)<8 else 158,WH,"Anton",ol=34,sc=pop(u+.04),rot=(-.03 if n%2 else .03))
        for m in range(8): circ(c,540+(m-3.5)*62,92,17,GRN if m<=n else hx("FFFFFF"),7)
    elif q[0]=="q":
        rays(c,"6A48E8","1B0B52",t*4); box(c,0,1390,W,600,0,hx("120638")); box(c,0,1382,W,14,0,LINE); hero(c,540,1850,1.12,t,1,spin=6,mood="nerv",pose="think"); sweat(c,690,1230,2,t)
        text(c,"WHICH ONES",540,270,180,WH,"Anton",ol=28,sc=pop(t-A("q1")+.1)); text(c,"DID SHE SAY?",540,450,180,YOU,"Anton",ol=28,sc=pop(t-A("q1")-.5))
        for n,(j,wd,cc) in enumerate((("q2","MILK",SKY),("q3","PIZZA",ORG),("q4","BREAD",hx("FFE27A")))):
            z=t-A(j)+.05
            if z>0: c.save(); c.translate(205+335*n,720+8*math.sin(t*4+n)); c.rotate((-.05,.03,-.03)[n]); c.scale(pop(z),pop(z)); rbox(c,-148,-150,296,300,38,cc,12); text(c,wd,0,30,112,LINE,"Anton"); text(c,"?",0,122,86,LINE,"Anton"); c.restore()
        z=(t-A("q4")-.3)/1.0
        if z>0: rbox(c,190,945,700,34,17,LINE,8); box(c,190,945,max(34,700*(1-cl(z))),34,17,GRN if z<.6 else RED)
    elif q in("c1","c2","h1","h2"):
        z=sm(u/.18) if q in("c2","h2") else 0; fx=760 if q=="c2" else 330; ca=q=="h1" or q=="h2"
        c.save(); cam(c,lerp(540,fx,z),lerp(900,960,z),lerp(1,1.4,z)); kitchen(c,t)
        me=dict(mood="happy",pose="wave",spin=2,talk=k) if q=="c1" else dict(mood="nerv",pose="idle",spin=0) if q=="c2" else dict(mood="n" if u<.9 else "nerv",pose="idle",spin=2) if q=="h1" else dict(mood="nerv",pose="think",spin=9,talk=k)
        hero(c,300,1560,1.1,t,1,**me); granny(c,780,1560,1.06,t,-1,talk=k if q in("c2","h1") else 0,mood="n" if q!="h1" and q!="h2" else "sly",pose="idle" if q=="c1" else "idle" if q=="c2" else "ask" if q=="h1" else "idle")
        q=="c1" and loaf(c,505,848+10*math.sin(t*9),.82,-.1+.06*math.sin(t*9)); tag(c,"You",250,795 if 0 else 820,YOU); tag(c,"Grandma",820,790,CURL)
        rbox(c,-500,1690,2100,60,16,WOOD,10); box(c,-500,1756,2100,300,0,WD); cat(c,560,1684,1.0,t,1,up=q=="c2" or q=="h2"); 
        if q!="c1": loaf(c,190,1622,.75)
        c.restore()
        if q=="c1": text(c,"TA-DA!",540,330,250,YOU,"Anton",ol=32,sc=pop(u),rot=-.04)
        elif q=="c2": text(c,"I NEVER",540,250,200,WH,"Anton",ol=30,sc=pop(u-.02)); text(c,"SAID BREAD",540,455,200,RED,"Anton",ol=30,sc=pop(u-.5))
        elif q=="h1": text(c,"AND YOU PROMISED",540,240,142,WH,"Anton",ol=26,sc=pop(u)); text(c,"TO WASH MY CAR",540,410,155,YOU,"Anton",ol=26,sc=pop(u-.7))
        else: text(c,"...DID I?",540,370,250,WH,"Anton",ol=32,sc=pop(u),rot=-.03)
    elif q=="c3":
        rays(c,"FFB02E","C22F2F",t*6); hero(c,520+10*math.sin(t*40),2130,2.05,t,1,talk=k,mood="angry",pose="stop"); f=pop(u); text(c,"YOU DID!",540,330,270,WH,"Anton",ol=34,sc=f*(1+.03*math.sin(t*30)),rot=-.04); text(c,"I HEARD YOU!",540,560,190,YOU,"Anton",ol=30,sc=pop(u-.4),rot=-.04)
    elif q=="d":
        rays(c,"4FD6C8","0E5F74",-t*4); z=back(u/.3); hero(c,880,1880,1.12,t,-1,spin=-5,mood="nerv",pose="think"); c.save(); c.translate(400,lerp(-900,0,cl(z))); c.rotate(-.025); 
        poly(c,[(-310,350)]+[(-310+n*31,335+(18 if n%2 else 0)) for n in range(21)]+[(310,1385)]+[(310-n*31,1400-(18 if n%2 else 0)) for n in range(21)],PAPER,11); text(c,"GRANDMA'S LIST",0,430,76,hx("7A3BD6"),"Anton")
        for n,(j,wd) in enumerate(WORDS):
            text(c,wd.title(),-262,525+n*88,55,LINE,anchor=0); hl=cl((u-.35-n*.16)/.12)
            if hl>0: line(c,[(218,500+n*88),(238,522+n*88),(lerp(238,281,hl),lerp(522,478,hl)+n*88)],13,hx("22A35A"))
        v=pop(u-1.65); c.save(); c.translate(0,1275); c.scale(v,v); rbox(c,-270,-62,540,120,26,RED,9); text(c,"NO BREAD!",0,38,100,WH,"Anton"); c.restore(); c.restore()
        text(c,"PLAY IT AGAIN" if u<9 else "",540,240,175,WH,"Anton",ol=28,sc=pop(u)); 
        for n in range(3): x=830+n*75; poly(c,[(x+34,560),(x-36,610),(x+34,660)],YOU if int(t*8)%3==2-n else WH,9)
    elif q=="e1":
        rays(c,"FFCF6B","C25A2A",t); box(c,0,1300,W,700,0,hx("7C3A2A")); box(c,0,1292,W,14,0,LINE)
        for f,x,dd,ph in((bo,190,1,0),(kim,540,-1,1),(leo,890,-1,2)): f(c,x,1500,.9,t+ph*.3,dd,mood="n",pose="think" if ph else "idle"); headphones(c,x,1500,.9,t+ph*.3); rbox(c,x-150,1270,300,40,10,WOOD,8); rbox(c,x-134,1318,268,240,8,WD,8)
        c.save(); c.translate(540,680); c.scale(pop(u),pop(u)); rbox(c,-260,-130,520,260,36,hx("26335E"),13); rbox(c,-200,-84,400,120,20,WH,8)
        for a in(-100,100): 
            circ(c,a,-24,46,hx("4A5BC7"),8); [line(c,[(a,-24),(a+38*math.cos(t*5+m*2.09),-24+38*math.sin(t*5+m*2.09))],9,WH) for m in range(3)]
        [rbox(c,-170+m*90,66,64,36,8,(RED,GRN,YOU,SKY)[m],6) for m in range(4)]; c.restore(); 
        for m in range(3): z=(t*.7+m/3)%1; c.new_path(); c.arc(540,680,300+170*z,-.5,.5); c.set_source_rgba(1,1,1,1-z); c.set_line_width(12); c.stroke(); c.new_path(); c.arc(540,680,300+170*z,math.pi-.5,math.pi+.5); c.stroke()
        text(c,"THE 1995 TEST",540,290,180,WH,"Anton",ol=28,sc=pop(u)); pill(c,"Roediger & McDermott, 1995",540,385,40,LINE,WH)
    elif q=="e2":
        rays(c,"E8567C","5A1450",t); f=sm((u-.5)/1.5); m=round(11*f); ordr=[(n*7+3)%20 for n in range(20)]
        text(c,f"{m*5}%",540,340,300,YOU,"Anton",ol=34,sc=1+.12*max(0,1-abs(f-1)*10)*(f>0)); pill(c,"wrote a word nobody said",540,425,52,WH)
        for n in range(20): kk=ordr.index(n); x=172+(n%5)*184; y=620+(n//5)*212; sheet(c,x,y,.98*pop(u-n*.012),cl((u-.5-kk*.125)/.18) if kk<11 and u>.5+kk*.125 else 0)
        pill(c,"30 students · experiment 2 · 1 sheet = 5%",540,1395,38,LINE,WH)
    elif q=="e3":
        rays(c,"8FE07A","1C7A5A",t*2); box(c,0,1390,W,600,0,hx("125443")); box(c,0,1382,W,14,0,LINE); kim(c,540,1720,1.45,t,1,mood="happy",pose="wave"); text(c,"I HEARD IT!",540,350,225,WH,"Anton",ol=30,sc=pop(u),rot=-.03); pill(c,"(nobody said it)",540,520,62,RED,WH,sc=pop(u-.75),rot=.02)
    elif q=="f":
        swirlbg(c,t); w=u-.55*r; L=("BUTTER","JAM","FLOUR","MILK","TOASTER","DOUGH","BAGS","JELLY"); cx,cy=540,840
        for n,wd in enumerate(L):
            a=n*math.pi/4-1.57+.08*math.sin(t*1.5); x,y=cx+385*math.cos(a),cy+370*math.sin(a); v=cl((u-.25-n*.13)/.2)
            if v>0: line(c,[(x,y),(lerp(x,cx,.62*v),lerp(y,cy,.62*v))],15,YOU,.95); a2=math.atan2(cy-y,cx-x); X,Y=lerp(x,cx,.62*v),lerp(y,cy,.62*v); poly(c,[(X+30*math.cos(a2),Y+30*math.sin(a2)),(X+28*math.cos(a2+1.7),Y+28*math.sin(a2+1.7)),(X+28*math.cos(a2-1.7),Y+28*math.sin(a2-1.7))],YOU)
            pill(c,wd,x,y,46,WH,sc=pop(u+.05-n*.03))
        c.save(); c.translate(cx,cy); 
        if w<0: c.set_dash([24,18],t*60); circ(c,0,0,112,hx("2A1470")); c.new_path(); c.arc(0,0,112,0,7); c.set_source_rgb(*WH); c.set_line_width(9); c.stroke(); c.set_dash([]); text(c,"?",0,62,170,WH,"Anton")
        else: z=pop(w); c.scale(z,z); circ(c,0,0,150,YOU,12); loaf(c,0,-18,.68); text(c,"BREAD",0,104,74,LINE,"Anton")
        c.restore(); worker(c,150,1800,.72,t,1,mood="happy",pose="ask" if w<0 else "hand"); worker(c,930,1800,.72,t+1,-1,col=hx("FFC9E6"),mood="happy",pose="ask" if w<0 else "hand")
        text(c,"INSIDE HIS HEAD" if w<0 else "GAP FILLED!",540,270,165,WH if w<0 else YOU,"Anton",ol=28,sc=pop(u if w<0 else w),rot=-.02)
    elif q=="g":
        w=u-.56*r; grad(c,"4B5F8F","8FA3C4"); [rbox(c,x,1300-h,150,h+20,6,hx("3B4A75"),0) for x,h in((-20,520),(150,390),(790,460),(950,600))]; [box(c,x+dx,1300-h+40+n*90,34,46,4,hx("FFE27A"),.8) for x,h in((-20,520),(150,390),(790,460),(950,600)) for dx in(28,88) for n in range(3)]
        for n in range(46): x=(n*137+t*-120)%1150-30; y=(n*211+t*1500)%1500; line(c,[(x,y),(x-10,y+52)],5,hx("DCEBFF"),.6)
        box(c,-10,1300,1100,700,0,hx("39415F")); box(c,-10,1300,1100,12,0,LINE); rbox(c,150,690,780,44,14,RED,10); [rbox(c,x,734,22,790,6,hx("C9D3EA"),7) for x in(180,878)]; box(c,202,744,676,560,0,hx("BFE3FF"),.28); 
        zx=780; hero(c,310,1560,1.02,t,1,spin=4 if w<0 else 1.5,mood="angry" if w<0 else "happy",pose="ask" if w<0 else "shrug"); zed(c,770,1560,1.02,t,-1,mood="angry" if w<0 else "happy",pose="ask" if w<0 else "shrug"); ell(c,540,1640,300,26,hx("56628A"))
        if w<0: bubble(c,"YOU SAID 7!",320,320,pop(u-.1),-1,YOU,LINE,96); bubble(c,"I SAID 8!",770,530,pop(u-.6),1,hx("A9E8B0"),LINE,96)
        else: text(c,"MAYBE NOBODY",540,320,170,WH,"Anton",ol=28,sc=pop(w)); text(c,"IS LYING",540,530,215,GRN,"Anton",ol=30,sc=pop(w-.35))
    else:
        rays(c,"FFD65C","EE5A2E",t*3); granny(c,800,1790,1.25,t,-1,mood="laugh",pose="idle"); hero(c,300,1830,1.35,t,1,spin=3,mood="nerv",pose="shrug"); loaf(c,545,850+16*math.sin(t*5),.9,.08*math.sin(t*4))
        text(c,"DID YOU",540,270,205,WH,"Anton",ol=28,sc=pop(u-.35)); text(c,"HEAR BREAD?",540,480,188,RED,"Anton",ol=30,sc=pop(u-.65),rot=-.02); pill(c,"SUBSCRIBE for brain tricks",540,650,48,LINE,WH,sc=pop(u-1.2))
def cover(c):
    rays(c,"46E0C2","0B5E7A",.6); granny(c,820,2010,1.6,1.0,-1,mood="sly",pose="idle"); hero(c,270,2060,1.75,.62,1,mood="nerv",pose="think",spin=1); loaf(c,560,850,1.12,-.12)
    text(c,"SHE NEVER",540,400,232,WH,"Anton",ol=32,rot=-.03); text(c,"SAID IT",540,650,270,YOU,"Anton",ol=34,rot=-.03)
KEY={"brain":YOU,"trick":RED,"list":GRN,"milk":SKY,"pizza":ORG,"bread":YOU,"never":RED,"isn't":RED,"again":YOU,"1995":YOU,"55%":YOU,"missing":RED,"sure":GRN,"filled":GRN,"gap":RED,"nobody":GRN,"lying":RED,"honest":GRN,"students":SKY}; CAP=[]
for s in SG:
    if s["id"][0]=="l": continue   # the list words are shown big instead
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(cur)>=3 or len(" ".join(cur+[w]))>16 or cur[-1][-1] in ".,?!:"): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur); wt=[sum(len(w)+1.2+(12 if "1995" in w or "55%" in w else 0) for w in x)+(3.5 if x[-1][-1] in ".,?!:" else 0) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
CC={"Y":YOU,"G":hx("E3C6FF")}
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
    m=open(R+"/long/001/music.py").read(); m=m[:m.index("part(0,")]; e={}; exec(m,e); e["g"]=np.random.default_rng(1111)
    add,mus,fx,q,sr,piano,bass,pad,noise,pluck,kick=[e[k] for k in("add","mus","fx","q","sr","piano","bass","pad","noise","pluck","kick")]; A=at; Dn=lambda i:SG[ID[i]]["d"]
    # original: supermarket bossa in B flat, a ticking quiz, full stop on "I never said bread", warm waltz-like close
    BF=[(46,(62,65,69)),(43,(62,65,70)),(48,(63,67,70)),(41,(63,65,69))]; GM_=[(43,(58,62,65)),(39,(58,62,67)),(48,(60,63,67)),(50,(57,60,66))]
    def vibes(m,d): x=q(d); F=440*2**((m-69)/12); return (np.sin(2*np.pi*F*x)+.35*np.sin(8*np.pi*F*x)*np.exp(-x*9))*(1+.18*np.sin(2*np.pi*5.5*x))*np.exp(-x*3.2)*np.minimum(1,x*250)*np.minimum(1,(d-x)*30)
    def bossa(a,b,P=BF,bpm=138,v=1,mel=1,dr=1):
        h=30/bpm; t=a;k=0; ML=(77,None,None,74,None,72,74,None,70,None,74,None,None,77,None,None,79,None,None,75,None,74,75,None,72,None,69,None,None,72,None,None)
        while t<b-.05:
            bs,ch=P[(k//8)%4]; w=v*min(1,(b-t)/.25)
            if k%8 in(0,3,4,7): add(mus,t,bass(bs+(7 if k%8 in(3,4) else 0),h*1.6),.11*w)
            if k%16 in(0,3,6,10,13): [add(mus,t+n*.008,pluck(x,.28),.042*w) for n,x in enumerate(ch)]
            if dr: add(mus,t,noise(.04,95,6000),(.022 if k%2 else .034)*w*dr); 
            if dr and k%16 in(0,3,6,10,13): add(mus,t,np.sin(2*np.pi*1750*q(.05))*np.exp(-q(.05)*110),.05*w)
            x=ML[k%32]
            if x and mel: add(mus,t,vibes(x,.7),.055*w*mel)
            t+=h;k+=1
    def quiz(a,b):
        t=a;k=0
        while t<b-.05: add(mus,t,np.sin(2*np.pi*(1500 if k%2 else 1100)*q(.05))*np.exp(-q(.05)*90),.11); add(mus,t,bass((43,43,46,44)[(k//2)%4],.22),.13); k%4==3 and [add(mus,t,pluck(x,.3),.05) for x in(67,70,73)]; t+=.25;k+=1
    def warm(a,b,v=1):
        t=a;k=0;bt=60/84
        while t<b-.05:
            bs,ch=BF[k%4]; L=min(bt*2,b-t+.1); [add(mus,t,pad(x,L+.3),.013*v) for x in ch]; add(mus,t,piano(bs,L),.10*v)
            for n in range(4): 
                if t+n*bt/2<b-.1: add(mus,t+n*bt/2,piano((ch[0],ch[2],ch[1]+12,ch[2])[n]+0,bt*.8),.07*v)
            t+=bt*2;k+=1
    bossa(0,A("l1")-.1,v=1.1); bossa(A("l1")-.05,A("q1")-.1,v=.75,mel=.6); quiz(A("q1"),A("c1")-.12); bossa(A("c1")-.05,A("c2")-.1,v=1.1)
    bossa(A("c3"),A("d")-.05,GM_,160,1,0,1.3); bossa(A("d"),A("e1")-.1,GM_,138,.8,.6); bossa(A("e1"),A("f")-.1,GM_,120,.85,.7,.8); bossa(A("f"),A("g")-.1,GM_,150,.85,.5,1); warm(A("g"),A("h1")-.05,1.1); bossa(A("h1"),A("h2")-.12,v=.9); bossa(A("i")-.05,T+.3,v=1.15)
    ir=e["g"].normal(size=int(sr*1.2))*np.exp(-q(1.2)*5); ir/=np.sqrt((ir**2).sum()); MU=mus+.2*e["fftconvolve"](mus,ir)[:len(mus)]
    wh=noise(.3,0,500,5000)*np.sin(np.pi*q(.3)/.3)**2; pop=np.sin(2*np.pi*(380*q(.1)+2600*q(.1)**2))*np.exp(-q(.1)*24); thud=np.sin(2*np.pi*(44*q(.5)+5*(1-np.exp(-q(.5)*22))))*np.exp(-q(.5)*8)
    def slide(t,a,b,d,v): x=q(d); add(fx,t,np.sin(2*np.pi*np.cumsum(a*(b/a)**(x/d))/sr)*np.minimum(1,x*60)*np.minimum(1,(d-x)*20),v)
    def beep(t,v=.05): x=q(.09); add(fx,t,np.sin(2*np.pi*1320*x)*np.minimum(1,x*400)*np.minimum(1,(.09-x)*200),v)
    add(fx,0,thud,1.0); add(fx,0,noise(.35,9,900,4500),.22); slide(.0,900,500,.3,.05); add(fx,1.6,pop,.2); add(fx,1.78,pop,.17)
    [beep(A(j)-.09,.055) for j,_ in WORDS]
    for i in("q1","c1","d","e1","e2","e3","f","g","h1","i"): add(fx,A(i)-.15,wh,.07)
    [add(fx,A(i)-.05,pop,.2) for i in("q2","q3","q4")]; [add(fx,A("c1")+n*.07,piano(x,.6),.07) for n,x in enumerate((70,74,77,82))]
    x=q(.4); scr=np.sin(2*np.pi*np.cumsum(500+2400*np.abs(np.sin(2*np.pi*4*x)))/sr)*.4+noise(.4,2,1200,5000); add(fx,A("c2")-.32,scr*np.sin(np.pi*x/.4),.13); add(fx,A("c2")+.42,thud,.9)
    add(fx,A("c3")-.05,thud,.8); [slide(A("d")-.1+n*.09,500+n*160,900+n*160,.08,.04) for n in range(5)]; [beep(A("d")+.4+n*.16,.022) for n in range(8)]; add(fx,A("d")+1.57,thud,.7)
    [add(fx,A("e2")+.42+n*.125,pluck(65+n,.25),.07) for n in range(11)]; add(fx,A("e2")+1.95,pop,.17); add(fx,A("e3")+.7,pop,.15)
    [add(fx,A("f")+.2+n*.13,pluck(58+(0,2,4,5,7,9,11,12)[n],.25),.07) for n in range(8)]; add(fx,A("f")+.55*Dn("f")-.08,thud,.8); add(fx,A("f")+.55*Dn("f")-.08,pop,.2)
    L=A("h1")-A("g"); y=e["g"].normal(size=int(sr*L)); y=np.convolve(y,np.ones(6)/6,"same"); add(fx,A("g"),y*np.minimum(1,q(L)[:len(y)]*4)*np.minimum(1,(L-q(L)[:len(y)])*4),.022); add(fx,A("g")+.5,pop,.14); [add(fx,A("g")+.56*Dn("g")+n*.08,piano(x,.8),.06) for n,x in enumerate((70,74,77))]
    add(fx,A("h2")-.35,pop,.12); slide(A("h2")+.5,520,300,.3,.05); add(fx,A("i")+.3,pop,.17); add(fx,A("i")+.6,thud,.5); add(fx,A("i")+1.15,pop,.15)
    v,_=sf.read("voice.wav"); n=int((T+.45)*sr); v=np.pad(v,(0,max(0,n-len(v))))[:n]; env_=np.sqrt(e["fftconvolve"](v**2,np.ones(int(sr*.25))/int(sr*.25),'same').clip(0)); bed=np.pad(MU,(0,n))[:n]*(1-.5*np.minimum(1,env_/.05))*float(os.environ.get("BED",.6))
    r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); on=env_>.03; print("voice over music dB",round(r(v[on])-r(bed[on]),1))
    o=v+bed+np.pad(fx,(0,n))[:n]*.8; o[-int(sr*.4):]*=np.linspace(1,0,int(sr*.4)); o=np.tanh(o*1.5); sf.write("mix.wav",o/abs(o).max()*.89,sr)
if __name__=="__main__":
    if argv[1]=="stills":
        ts=[float(x) for x in argv[2:]] or [0,.5,1,2.0]+[ST[k]+(EN[k]-ST[k])*z for k in range(1,len(ST)) for z in((.6,) if SG[k]["id"][0]=="l" else (.35,.92))]+[T]; im=[cv2.resize(draw(x),(330,587),interpolation=cv2.INTER_AREA) for x in ts]
        while len(im)%6: im.append(np.zeros_like(im[0]))
        for p in range(0,len(im),12): cv2.imwrite(f"s{p//12}.jpg",cv2.cvtColor(np.vstack([np.hstack(im[k:k+6]) for k in range(p,min(p+12,len(im)),6)]),cv2.COLOR_RGB2BGR))
    elif argv[1]=="audio": audio()
    else:
        audio(); out="grandmas-list.mp4"
        p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i mix.wav -af loudnorm=I=-15:TP=-1.5 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest tmp.mp4".split(),stdin=subprocess.PIPE)
        for n in range(int(T*30)+14): p.stdin.write(draw(n/30 if n<int(T*30) else T).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename("tmp.mp4",out)
