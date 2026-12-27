# Short 8: one reply on the Ferris wheel, follow-up questions (Huang et al. 2017). Work folder with voice.wav + tl.json:  python3 short8.py stills [times] | audio | render
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); R=HERE+"/../.."; argv=sys.argv
_f=__file__; __file__=R+"/scripts/005/short5.py"; exec(open(__file__).read().split("def back_wall(")[0]); __file__=_f; HERE=os.path.dirname(os.path.abspath(_f))
ND=lambda x,t:0
PG,PGD,PGL,NECK=hx("8FA0C4"),hx("66759E"),hx("C5D0EA"),hx("3FB59A"); CAB,CABD=hx("FF6B6B"),hx("C93D55"); CREAM=hx("FFF1CF")
def cam(c,x,y,z): c.translate(540,900); c.scale(z,z); c.translate(-x,-y)
def ell(c,x,y,a,b,col,ol=0,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.save(); c.scale(1,b/a); c.new_path(); c.arc(0,0,a,0,7); c.restore(); c.set_source_rgb(*col); c.fill_preserve() if ol else c.fill()
    if ol: c.set_source_rgb(*LINE); c.set_line_width(ol); c.stroke()
    c.restore()
def line(c,p,w,col,a=1):
    c.new_path(); [c.line_to(*q) for q in p]; c.set_source_rgba(*col,a); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.stroke()
def pigeon(c,x,y,s,dir=1,t=0,flap=0,snack=0):   # side view, feet at x,y
    b=math.sin(t*9)*7*(not flap); c.save(); c.translate(x,y); c.scale(s*dir,s)
    for q in(-18,22): line(c,[(q,-60),(q,-6),(q+24,-4)],11,hx("FF7A5C"))
    poly(c,[(-90,-130),(-215,-92),(-205,-60),(-70,-70)],PGD,9); ell(c,0,-120,118,78,PG,9,-.12)
    c.save(); c.translate(66,-165); poly(c,[(-46,40),(-22+b*.5,-90),(38+b*.5,-90),(48,40)],NECK,9); ell(c,0,38,45,22,NECK); c.restore()
    ell(c,76+b,-268,56,52,PG,9); poly(c,[(124+b,-280),(176+b,-256),(122+b,-244)],hx("FFB45C"),8); circ(c,126+b,-284,11,WH)
    circ(c,86+b,-276,23,hx("FF9A3D"),7); circ(c,90+b,-276,9,LINE)
    if flap: ell(c,-20,-190,120,44,PGL,9,-.5+.9*math.sin(t*34))
    else: ell(c,-28,-122,80,44,PGL,8,-.1); line(c,[(-86,-116),(-20,-104)],7,PGD)
    snack and sandwich(c,196+b,-240,.42)
    c.restore()
def pigeonf(c,x,y,s,t):   # the stare, front view, centre of the chest
    c.save(); c.translate(x,y); c.scale(s,s); [ell(c,d*165,60,60,170,PGD,12,-d*.2) for d in(-1,1)]; ell(c,0,60,185,220,PG,12); ell(c,0,-70,120,70,NECK,0); ell(c,0,-200,125,130,PG,12)
    for d in(-1,1): circ(c,d*66,-215,50,hx("FF9A3D"),10); circ(c,d*(66-7),-212,17,LINE); line(c,[(d*112,-262),(d*26,-246)],17,LINE)
    poly(c,[(-26,-180),(26,-180),(0,-118)],hx("FFD27A"),9); c.restore()
def sandwich(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    poly(c,[(-150,60),(150,60),(0,-110)],hx("E9B872"),12); poly(c,[(-150,60),(150,60),(150,88),(-150,88)],hx("7CCB5B"),10); poly(c,[(-150,86),(150,86),(110,130),(70,88),(20,138),(-30,88)],hx("FFD447"),10); box(c,-156,106,312,44,14,LINE); box(c,-147,114,294,28,10,hx("E9B872")); poly(c,[(-110,44),(110,44),(0,-80)],hx("FBE3B8")); c.restore()
def spoon(c,x,y,s,rot=0,col=hx("DCE6F5")):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-15,-10,30,210,14,LINE); box(c,-8,-10,16,203,8,col); ell(c,0,-60,46,64,col,8); ell(c,-12,-72,14,26,WH); c.restore()
def wheel(c,x,y,r,a,t,n=12,mine=None,lit=1):
    for k in range(n): q=a+k*2*math.pi/n; line(c,[(x,y),(x+r*math.cos(q),y+r*math.sin(q))],max(3,r*.012),hx("7D6BD6"))
    line(c,[(x-r*.42,y+r*1.35),(x,y),(x+r*.42,y+r*1.35)],r*.05,hx("4D3FA0"))
    for q,w in((1,.022),(.86,.012)): c.new_path(); c.arc(x,y,r*q,0,7); c.set_source_rgb(*hx("9D8BF0")); c.set_line_width(r*w); c.stroke()
    for k in range(n*3): q=a+k*2*math.pi/n/3; on=lit and (k+int(t*5))%3; circ(c,x+r*math.cos(q),y+r*math.sin(q),r*.018,hx("FFE27A") if on else hx("C9688F"))
    for k in range(n):
        q=a+k*2*math.pi/n; X,Y=x+r*math.cos(q),y+r*math.sin(q); s=r/520; cc=(CAB,SKY,YOU,GRN,PNK,ORG)[k%6]
        c.save(); c.translate(X,Y); c.scale(s,s); c.new_path(); c.arc(0,34,52,math.pi,0); c.close_path(); c.set_source_rgb(*cc); c.fill(); line(c,[(-42,34),(-42,80)],7,cc); line(c,[(42,34),(42,80)],7,cc)
        if mine==k: circ(c,-18,62,17,YOU); circ(c,20,62,17,MAYA)
        c.new_path(); c.arc(0,78,52,0,math.pi); c.close_path(); c.set_source_rgb(*cc); c.fill(); c.restore()
    circ(c,x,y,r*.09,YOU,r*.015)
def night(c,t,warm=0):
    grad(c,*(("16145C","A83C8C") if not warm else ("3A2A8C","FF8A6B"))); [circ(c,(n*211+40)%1080,(n*137)%900,2+n%3*1.6*(1+.4*math.sin(t*3+n)),(1,1,.9)) for n in range(46)]
    g=C.RadialGradient(850,300,60,850,300,330); g.add_color_stop_rgba(0,1,.95,.75,.5); g.add_color_stop_rgba(1,1,.9,.7,0); c.set_source(g); c.paint(); circ(c,850,300,82,hx("FFF0B8")); circ(c,825,280,14,hx("F0DC9A")); circ(c,872,326,20,hx("F0DC9A"))
def fair(c,t,y=1500):   # small fair far below
    for n in range(12): x=-60+n*108; h=70+(n*53)%90; cc=(CAB,VIO,ORG,SKY)[n%4]; cc=tuple(v*.6 for v in cc); poly(c,[(x,y-h),(x+54,y-h-70),(x+108,y-h)],cc); box(c,x+8,y-h,92,h+20,0,tuple(v*.8 for v in cc)); circ(c,x+54,y-h-76,7,hx("FFE27A"))
    box(c,-300,y,1700,900,0,hx("2A1A56"))
    for n in range(30): circ(c,(n*97)%1100,y+30+(n*61)%360,6,((1,.88,.5),(1,.5,.7),(.5,.9,1))[(n+int(t*3))%3])
def cabin(c,x,y,s,t,H_={},M_={},rot=None,md=-1,hd=1,hx0=-205,spin=1,roof=None,sp=None):   # x,y = middle of the rim
    c.save(); c.translate(x,y-760*s); c.rotate(.022*math.sin(t*1.7) if rot is None else rot); c.translate(0,760*s); c.scale(s,s)
    line(c,[(0,-1500),(0,-700)],30,LINE); line(c,[(0,-1500),(0,-700)],16,hx("9D8BF0"))
    box(c,-420,-560,840,560,0,hx("251650"),.55)
    c.save(); c.rectangle(-600,-1300,1200,1312); c.clip(); c.new_path(); hero(c,hx0,255,1.16,t,hd,spin=spin,**H_); maya(c,205,255,1.12,t,md,**M_); c.restore()
    for q in(-425,425): line(c,[(q,-560),(q,10)],34,LINE); line(c,[(q,-560),(q,10)],18,CREAM)
    n=8; 
    for k in range(n):   # striped roof
        a0,a1=-500+k*125,-500+(k+1)*125; b0,b1=a0*.12,a1*.12; poly(c,[(b0,-745),(b1,-745),(a1,-560),(a0,-560)],CAB if k%2 else CREAM,7); c.new_path(); c.arc((a0+a1)/2,-562,62,0,math.pi); c.close_path(); c.set_source_rgb(*(CAB if k%2 else CREAM)); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke()
    circ(c,0,-760,30,YOU,8)
    c.new_path(); c.move_to(-490,0); c.line_to(490,0); c.curve_to(480,330,320,480,0,490); c.curve_to(-320,480,-480,330,-490,0); c.close_path(); c.set_source_rgb(*CAB); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(14); c.stroke()
    c.save(); c.new_path(); c.move_to(-483,0); c.line_to(483,0); c.curve_to(470,325,315,472,0,482); c.curve_to(-315,472,-470,325,-483,0); c.close_path(); c.clip(); c.new_path(); box(c,-500,330,1000,200,0,CABD); [circ(c,-420+k*140,285,20,hx("FFE27A") if (k+int(t*4))%2 else CREAM,6) for k in range(7)]; c.restore()
    box(c,-520,-32,1040,64,32,LINE); box(c,-508,-21,1016,42,21,CREAM)
    c.restore()
def card(c,x,y,s,l,ls,col,k=1,rot=0,a=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*max(.001,k),s*max(.001,k)); box(c,-450,-125,900,250,44,LINE); box(c,-436,-111,872,222,34,WH); box(c,-436,-111,200,222,34,col); text(c,l,-336,68,190,WH,"Anton",ol=10)
    for n,z in enumerate(ls): text(c,z,-205,(24 if len(ls)==1 else -18+n*84),70,LINE,anchor=0)
    if a<1: box(c,-450,-125,900,250,44,hx("1A1240"),1-a)
    c.restore()
def heart(c,x,y,s,col=RED,ol=8):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(0,52); c.curve_to(-92,-10,-56,-74,0,-28); c.curve_to(56,-74,92,-10,0,52); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(ol*2); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); c.restore()
def scene(c,i,t):
    q=SG[i]["id"]; u=t-ST[i]; d=EN[i]-ST[i]; s=SG[i]; k=1 if s["t"]<t<s["t"]+s["d"]-.06 else 0; v=lambda w:k if s["who"]==w else 0
    if q=="a":
        hit=max(0,1-t/.45); night(c,t); c.save(); cam(c,540-18*math.sin(t*50)*hit,900+30*math.cos(t*42)*hit,1.10+.05*u/d); wheel(c,540,2150,1650,.1,t,n=16); fair(c,t,1700)
        cabin(c,540,1330,1,t,dict(mood="nerv",pose="shrug" if u>1.5 else "stop"),dict(mood="n",pose="idle"),rot=.09*math.sin(t*9)*hit+.02*math.sin(t*2),spin=5); sweat(c,235,930,2.1,t); sweat(c,430,905,2.1,t,.5); c.restore()
        text(c,"YOU GET",540,205,150,WH,"Anton",ol=22); text(c,"1 REPLY",540,520,270,YOU,"Anton",ol=28,sc=1+.12*hit+.05*max(0,1-abs(u-2)*4),rot=-.04)
        if t<2: tag(c,"You",300,1432,YOU); tag(c,"Your crush",790,1432,MAYA)
    elif q in("b","i1"):
        w=q=="i1"; night(c,t,w); c.save(); cam(c,720,960,1.30+.06*u/d); wheel(c,540,2150,1650,.1,t,n=16); cabin(c,540,1330,1,t,dict(mood="nerv" if not w else "happy"),dict(mood="sad",pose="think",talk=v("M"))); c.restore()
        z=back(u/.2); c.save(); c.translate(540,330); c.scale(z,z); poly(c,[(90,150),(230,300),(230,140)],LINE); box(c,-470,-190,940,370,60,LINE); poly(c,[(110,140),(218,272),(218,130)],WH); box(c,-457,-177,914,344,50,WH); text(c,"I'M SCARED",-430,-35,120,LINE,"Anton",anchor=0); text(c,"OF PIGEONS",-430,115,120,hx("5B49C9"),"Anton",anchor=0); c.restore()
        if u>.45: c.save(); z=back((u-.45)/.2); pigeon(c,800,462,.75*z,-1,t); c.restore()
    elif q in("c1","c2"):
        w=t-ST[ID["c1"]]; W2=ST[ID["c2"]]-ST[ID["c1"]]; end_=EN[ID["c2"]]-ST[ID["c1"]]; rays(c,"6E5BFF","1C1466",t*3); hero(c,540,2010,1.55,t,1 if int(w/.55)%2 else -1,mood="nerv",pose="think",spin=5); sweat(c,390,1130,2.6,t); sweat(c,720,1130,2.6,t,.5)
        text(c,"A OR B?",540,260,210,YOU,"Anton",ol=24,sc=back(w/.2),rot=-.03)
        card(c,540,470,1,"A",["I'm scared of","NOTHING."],RED,back((w-.12)/.2) if w>.12 else .001,-.02); card(c,540,770,1,"B",["Wait. Why","pigeons?"],hx("2FA3E8"),back((w-W2)/.2) if w>W2 else .001,.02)
        box(c,90,940,900,34,17,LINE); box(c,98,948,884*(1-cl(w/end_)),18,9,GRN)
    elif q=="d1":
        rays(c,"FF8A5C","8A1F4A",t*4); hero(c,540,2010,1.55,t,1,mood="sly",pose="stop",spin=1); card(c,540,560,1.06+.06*max(0,1-u/.3),"A",["I'm scared of","NOTHING."],RED,1,-.04); card(c,540,890,.7,"B",["Wait. Why","pigeons?"],hx("2FA3E8"),1,.03,a=.45); text(c,"HE PICKS A",540,300,180,WH,"Anton",ol=22,sc=back(u/.2))
    elif q=="d2":
        night(c,t); c.save(); cam(c,380,950,1.32); wheel(c,540,2150,1650,.1,t,n=16); cabin(c,540,1330,1,t,dict(mood="happy",pose="hand",talk=v("Y")),dict(mood="n"),rot=.03*math.sin(t*9)); c.restore(); text(c,"ME?",300,300,230,YOU,"Anton",ol=24,sc=back(u/.18),rot=-.05); big(c,"NOTHING!",560,540,u-.72,230,WH,-.03)
    elif q=="d3":
        w=u-SG[i]["d"]-.1
        if w<0: night(c,t); c.save(); cam(c,600,930,1.2); wheel(c,540,2150,1650,.1,t,n=16); cabin(c,540,1330,1,t,dict(mood="happy",pose="shrug"),dict(mood="n",pose="cross",talk=v("M"))); c.restore(); bubble(c,"OH. COOL.",590,360,back(u/.2),1,WH,LINE,170)
        else:
            grad(c,"0B1238","2D4C86"); [circ(c,(n*211+40)%1080,(n*137)%900,3,(1,1,.9)) for n in range(40)]; fair(c,t,1480); c.save(); cam(c,540,900,1+.10*w); wheel(c,540,930,430,-math.pi/2,0,mine=0,lit=0); c.restore()
            for n in range(24): circ(c,(n*173+t*40)%1080,((n*211)+t*150)%1500,5,WH)
            text(c,"SILENCE",540,300,200,hx("BFE6FF"),"Anton",ol=22)
    elif q=="e":
        rays(c,"FFD15C","D9562B",t*2); hero(c,350,1760,1.22,t,1,mood="sly",pose="ask",spin=1); 
        c.save(); c.translate(735,930); c.rotate(.04*math.sin(t*3)); ell(c,0,0,215,275,hx("7B49C9"),14); ell(c,0,0,180,240,hx("BFE9FF"),8); c.save(); c.scale(1,240/180); c.new_path(); c.arc(0,0,176,0,7); c.restore(); c.clip(); c.new_path(); hero(c,0,560,.95,t,-1,mood="happy",pose="idle",spin=1); c.restore(); box(c,712,1200,46,250,10,LINE)
        z=back((u-.5)/.2) if u>.5 else .001; text(c,"ME, ME, ME",540,350,200,WH,"Anton",ol=26,sc=back(u/.2),rot=-.03); pigeon(c,890,1850,.72*z,-1,t); u>.6 and text(c,"forgotten",880,1900,46,WH,ol=9)
    elif q=="f1":
        g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*hx("9FF0DC")); g.add_color_stop_rgb(1,*hx("37A99A")); c.set_source(g); c.paint(); box(c,0,1290,W,700,0,hx("24786F")); box(c,0,1282,W,14,0,LINE)
        for n,(fn,x,di) in enumerate(((leo,225,1),(kim,855,-1))): fn(c,x,1440,1.0,t,di,mood="happy",pose="think" if n else "ask")
        box(c,505,600,70,850,8,LINE); box(c,517,612,46,830,4,hx("F6E7C8"))
        for x,di in((260,1),(820,-1)):
            box(c,x-230,1290,460,40,8,LINE); box(c,x-222,1297,444,24,6,WOOD); box(c,x-222,1330,444,400,0,WD); poly(c,[(x+di*20,1290),(x+di*180,1290),(x+di*215,1130),(x+di*55,1130)],hx("39406B"),9)
        r=s["d"]; many=u>.60*r
        N_=8 if many else 2; w=u-(.60*r if many else 0)
        for n in range(6 if many else 3):
            z=(w*.9+n/ (6 if many else 3))%1 if w*.9+n/6>1 or 1 else 0; x=lerp(330,750,z) if (many or n%2==0) else lerp(750,330,z); y=1090-430*math.sin(math.pi*z); m=min(1,8*z,8*(1-z)); c.save(); c.translate(x,y); c.scale(m,m); box(c,-62,-54,124,108,34,LINE); box(c,-52,-44,104,88,26,YOU if many else WH); text(c,"?" if many else "...",0,36 if many else 14,92 if many else 64,LINE,"Anton" if many else "Poppins"); c.restore()
        text(c,"STRANGERS CHAT" if not many else "ASK A LOT",540,270,155 if not many else 210,WH,"Anton",ol=20,sc=back(w/.2)); box(c,170,330,740,74,37,LINE); text(c,"Huang et al., 2017 · text chat, 15 min",540,381,36,WH)
    elif q=="f2":
        tw=.46*s["d"]
        if u<tw:
            grad(c,"FF9CC2","C43C7E"); text(c,"LIKED MORE",540,280,210,WH,"Anton",ol=24,sc=back(u/.2)); box(c,230,325,620,60,30,LINE); text(c,"a small but real difference",540,367,38,WH)
            for n,(x,l,h_,cc) in enumerate(((290,"FEW ?",.80,hx("8FB7FF")),(790,"MANY ?",1,YOU))):
                g=sm((u-.1)/.6); hh=560*h_*g; box(c,x-140,1250-hh-8,280,hh+16,26,LINE); box(c,x-128,1250-hh,256,hh,20,cc); heart(c,x,1160-hh+30*0,1.9+.1*math.sin(t*8+n)); text(c,l,x,1350,100,WH,"Anton",ol=14)
            text(c,"drawing, not to scale",540,1420,38,WH,ol=7)
        else:
            w=u-tw; rays(c,"5CC8FF","1C3F9E",t*2); leo(c,540,2010,1.55,t,1,mood="n",pose="shrug"); [heart(c,(140,940,190,900,120)[n],(760,700,1010,980,1260)[n]+12*math.sin(t*3+n),back((w-.1-n*.12)/.2)*1.2 if w>.1+n*.12 else .001) for n in range(5)]; text(c,"NO IDEA",540,330,260,WH,"Anton",ol=26,sc=back(w/.2),rot=-.03); text(c,"the one asking",540,430,62,YOU,ol=10)
    elif q=="g":
        grad(c,"7FE3FF","2C7DD8"); box(c,0,1400,W,700,0,hx("5BC46C")); box(c,0,1392,W,14,0,LINE); [ell(c,(n*233)%1080,1450+(n*77)%400,40,9,hx("46A95A")) for n in range(12)]
        hero(c,215,1470,1.08,t,1,mood="happy",pose="hand",spin=1); maya(c,865,1470,1.05,t,-1,mood="happy",pose="hand")
        p=(u*.85)%2; z=p if p<1 else 2-p; x=lerp(335,745,z); y=760-230*math.sin(math.pi*z); c.save(); c.translate(x,y); c.rotate(t*3); circ(c,0,0,96,WH,12); c.rotate(-t*3); pigeon(c,-6,66,.42,1 if p<1 else -1,0); c.restore()
        r=s["d"]; text(c,"FOLLOW-UP",540,290,215,YOU,"Anton",ol=26,sc=back((u-.18*r)/.2) if u>.18*r else .001); u<.18*r and text(c,"BEST KIND?",540,290,190,WH,"Anton",ol=24)
        z=back((u-.55*r)/.2) if u>.55*r else .001; 
        for l,x,t0,cc in(("I heard you.",300,.55,WH),("Tell me more.",760,.78,GRN)):
            z=back((u-t0*r)/.2) if u>t0*r else .001; c.save(); c.translate(x,430 if x<500 else 430); c.scale(z,z); box(c,-228,-56,456,104,40,LINE); box(c,-219,-47,438,86,34,cc); text(c,l,0,16,54,LINE); c.restore()
    elif q=="h":
        night(c,t,cl(u)); fair(c,t,1480); wheel(c,540,930,430,-math.pi/2-u*u*5,t,mine=0); 
        for n in range(3): X=300+n*170-((u*600)%170); poly(c,[(X+110,1180),(X,1260),(X+110,1340)],WH,12)
        for n in range(9): box(c,0,(n*233+u*1900)%1920,W,10+n%3*8,0,WH,.16)
        text(c,"TRY AGAIN",540,330,225,WH,"Anton",ol=26,sc=back(u/.2),rot=-.03)
    elif q in("i2","i4","i5"):
        night(c,t,1); c.save(); X,Z=dict(i2=(400,1.3),i4=(540,1.04),i5=(660,1.22))[q]; cam(c,X,940,Z+.04*u); wheel(c,540,2150,1650,.1,t,n=16)
        cabin(c,540,1330,1,t,dict(mood="happy",pose="ask" if q!="i5" else "idle",talk=v("Y")),dict(mood="happy",pose="idle" if q!="i5" else "wave",talk=v("M")),spin=.8); c.restore()
        if q=="i2": card(c,540,430,1.03,"B",["Wait. Why","pigeons?"],hx("2FA3E8"),back(u/.18),-.03)
        elif q=="i4": text(c,"WHAT KIND?",540,330,215,YOU,"Anton",ol=25,sc=back(u/.18),rot=-.03); sandwich(c,540,500,.72*back((u-.35)/.2) if u>.35 else .001,.1*math.sin(t*6))
        else: text(c,"CHEESE!",540,400,290,hx("FFD447"),"Anton",ol=28,sc=back(u/.18),rot=-.04); [heart(c,(130,960,240)[n],(620,560,470)[n]-60*u,.9) for n in range(3)]
    elif q=="i3":
        r=s["d"]; tw=.48*r
        if u<tw:
            grad(c,"8FE0FF","D9F6FF"); circ(c,190,560,80,hx("FFE27A")); box(c,0,1330,W,700,0,hx("7CCB6B")); box(c,0,1322,W,14,0,LINE); text(c,"STOLEN!",540,330,250,RED,"Anton",ol=26,sc=back((u-.5)/.2) if u>.5 else .001,rot=-.04)
            maya(c,240,1520,1.05,t,1,mood="sad",pose="stop"); fx_=sm(u/tw); pigeon(c,lerp(520,780,fx_),lerp(1250,850,fx_),1.35,1,t,1,1)
        else:
            w=u-tw; g=C.RadialGradient(540,800,60,540,800,1100); g.add_color_stop_rgb(0,*hx("D8344F")); g.add_color_stop_rgb(1,*hx("2A0820")); c.set_source(g); c.paint(); pigeonf(c,540,1180,1.75+.45*w,t); text(c,"IT LOOKED AT ME",540,300,150,WH,"Anton",ol=20,sc=back(w/.2))
    elif q=="j":
        night(c,t,1); fair(c,t,1480); wheel(c,540,930,430,-math.pi/2+.25*u,t,mine=0); r=s["d"]
        if u<.5*r: text(c,"NOT A LOVE SPELL",540,320,140,WH,"Anton",ol=20,sc=back(u/.2))
        else: w=u-.5*r; text(c,"FEELING HEARD",540,320,165,YOU,"Anton",ol=22,sc=back(w/.2)); [heart(c,200+n*170,(1350-w*330-n%2*90),.7,PNK) for n in range(5)]
    elif q=="k":
        w=u-SG[i]["d"]-.08; sh=20*max(0,1-w/.6) if w>0 else 0; night(c,t,1); c.save(); cam(c,540+sh*math.sin(t*70),900+sh*math.cos(t*61),1.05); wheel(c,540,2150,1650,.1,t,n=16)
        yy=lerp(-500,0,sm(u/.7)); cabin(c,540,1330,1,t,dict(mood="nerv",pose="stop" if w<0 else "wave",talk=v("Y") if w<0 else 1),dict(mood="sad",pose="idle" if w<0 else "wave",talk=0 if w<0 else 1),rot=0 if w<0 else .05*math.sin(t*22),spin=4)
        if w<0: pigeon(c,540,1306+yy,.66,1 if int(t*3)%2 else -1,t,u<.7)
        else: pigeonf(c,545,1185-20*math.sin(min(1,w/.3)*1.57),.50+.08*sm(w/.3),t)
        c.restore()
        if w>0: text(c,"AAAH!",540,430,330,YOU,"Anton",ol=30,sc=back(w/.15)*(1+.03*math.sin(t*60)),rot=-.05)
        else: text(c,"UM...",540,360,220,WH,"Anton",ol=24,sc=back(u/.2))
    else:
        rays(c,"FF8FC4","6A2BB8",t*2); r=s["d"]; hero(c,235,1700,1.22,t,1,mood="n" if u<.7*r else "happy",pose="think" if u<.72*r else "ask",spin=2); maya(c,845,1700,1.16,t,-1,mood="happy",pose="hand"); hh=845-112*1.16; spoon(c,hh,1700-690*1.16-120,1.1,.12*math.sin(t*5)); spoon(c,hh+100,1700-690*1.16-90,.8,.4,YOU)
        text(c,"YOUR TURN",540,250,210,WH,"Anton",ol=25,sc=back(u/.2))
        z=back((u-.32*r)/.2) if u>.32*r else .001; c.save(); c.translate(640,390); c.scale(z,z); box(c,-370,-70,740,140,50,LINE); box(c,-360,-60,720,120,42,WH); text(c,"I collect spoons.",0,26,76,LINE); c.restore()
        z=back((u-.74*r)/.2) if u>.74*r else .001; c.save(); c.translate(330,570); c.scale(z,z); box(c,-270,-70,540,140,50,LINE); box(c,-260,-60,520,120,42,YOU); text(c,"You: " + ("|" if int(t*4)%2 else " "),-225,26,76,LINE,anchor=0); c.restore()
        if u>.8*r: c.save(); c.translate(540,1375); z=back((u-.8*r)/.2); c.scale(z,z); box(c,-385,-50,770,100,50,LINE); box(c,-377,-42,754,84,42,RED); text(c,"SUBSCRIBE for brain tricks",0,17,50,WH); c.restore()
def cover(c):
    rays(c,"FF7AB8","5A1FA8",.6); hero(c,300,2200,1.85,.62,1,mood="nerv",pose="shrug",spin=1); sweat(c,105,1180,2.8,.2); pigeonf(c,800,1270,1.25,0)
    text(c,"SCARED OF",540,380,235,WH,"Anton",ol=28,rot=-.03); text(c,"PIGEONS?!",540,665,235,YOU,"Anton",ol=30,rot=-.03)
KEY={"one":YOU,"reply":YOU,"weird":PNK,"a":RED,"b":hx("6FC3FF"),"nothing":RED,"why":hx("6FC3FF"),"pigeons":hx("BFCBFF"),"him":RED,"15":YOU,"questions":YOU,"liked":PNK,"more":GRN,"follow-up":YOU,"heard":GRN,"never":RED,"spoons":YOU}; CAP=[]
for s in SG:
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(cur)>=3 or len(" ".join(cur+[w]))>16 or cur[-1][-1] in ".,?!:"): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur); wt=[sum(len(w)+1.2+(5 if w=="15" else 0) for w in x)+(3.5 if x[-1][-1] in ".,?!:" else 0) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
CC={"Y":YOU,"M":hx("FFB3C6")}
def draw(t):
    f=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(f)
    if t>=T: cover(c)
    else:
        i=max(k for k in range(len(ST)) if t>=ST[k]); c.save(); scene(c,i,t); c.restore()
        for a,b,x,wh in CAP:
            if a-.06<=t<b+.03:
                c.select_font_face("Poppins",0,1); c.set_font_size(92); ws=[c.text_extents(w+" ")[4] for w in x]; tw=sum(ws)-c.text_extents(" ")[4]; z=min(1,900/tw)*(.86+.14*back((t-a+.06)/.12)); c.save(); c.translate(540,1545); c.scale(z,z); X=-tw/2
                for w,ww in zip(x,ws): lo=w.lower().strip(".,?!:"); text(c,w,X,0,92,(KEY.get(lo,WH) if lo!="a" or w!="a" else WH) if wh=="N" else CC[wh],anchor=0,ol=13); X+=ww
                c.restore(); break
    a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4); return cv2.cvtColor(a,cv2.COLOR_BGRA2RGB)
def audio():
    m=open(R+"/long/001/music.py").read(); m=m[:m.index("part(0,")]; e={}; exec(m,e); e["g"]=np.random.default_rng(88)
    add,mus,fx,q,sr,piano,bass,pad,noise,pluck,kick=[e[k] for k in("add","mus","fx","q","sr","piano","bass","pad","noise","pluck","kick")]; A=at
    # original fairground waltz in F: music box melody, oom-pah-pah
    P=[(41,(57,60,65)),(38,(57,62,65)),(46,(58,62,65)),(48,(58,60,64)),(41,(57,60,65)),(45,(55,60,64)),(46,(58,62,65)),(48,(55,58,64))]
    D=[(38,(57,62,65)),(46,(58,62,65)),(43,(58,62,67)),(45,(57,61,64))]
    M=((84,None,81),(77,79,81),(82,None,86),(84,82,79),(81,None,84),(88,86,84),(86,82,79),(76,None,None)); M2=((89,None,None),(86,84,81),(82,86,89),(88,None,84),(89,88,84),(79,None,84),(82,81,79),(77,None,None))
    MD=((81,None,77),(74,None,None),(79,77,74),(73,None,76))
    def box_(n,d=.9): x=q(d); F=440*2**((n-69)/12); return (np.sin(2*np.pi*F*x)+.35*np.sin(2*np.pi*F*3.01*x)*np.exp(-x*9)+.12*np.sin(2*np.pi*F*5.4*x)*np.exp(-x*20))*np.exp(-x*5)*np.minimum(1,x*500)
    def run(a,b,bpm,P,M,v=1,mel=1,oom=1,start=0):
        h=60/bpm; t=a; n=start*3
        while t<b-.05:
            ba,ch=P[(n//3)%len(P)]; w=v*min(1,(b-t)/.35); mm=M[(n//3)%len(M)]
            if n%3==0: add(mus,t,bass(ba,h*1.6),.11*w*oom); add(mus,t,pad(ch[0],h*3),.010*w); add(mus,t,pad(ch[2],h*3),.010*w)
            elif oom: [add(mus,t+j*.006,pluck(x,.22),.05*w*oom) for j,x in enumerate(ch)]; add(mus,t,noise(.05,80,5000),.014*w*oom)
            x=mm[n%3]
            if x and mel: add(mus,t,box_(x),.07*w*mel)
            t+=h; n+=1
    run(0,A("c1")-.1,176,P,M); run(A("c1")-.05,A("d1")-.1,200,D,MD,.9,.8); run(A("d1")-.05,A("d3")-.1,176,P,M2,1.05)
    run(A("e")-.05,A("f1")-.15,150,D,MD,.8); run(A("f1"),A("g")-.2,140,P,M,.75,.6,.7); run(A("g")-.05,A("h")-.15,164,P,M2,1)
    run(A("i1")-.1,A("j")-.1,168,P,M,.95,.9); run(A("j")-.05,A("k")-.1,132,P,M2,.95,.9,.6); run(A("l")-.05,T+.3,176,P,M+M2,1.05)
    [add(mus,A("k")+n*.2,bass(38+n%2,.18),.10) for n in range(6)]
    ir=e["g"].normal(size=int(sr*1.4))*np.exp(-q(1.4)*4); ir/=np.sqrt((ir**2).sum()); MU=mus+.24*e["fftconvolve"](mus,ir)[:len(mus)]
    wh=noise(.3,0,500,5000)*np.sin(np.pi*q(.3)/.3)**2; pop=np.sin(2*np.pi*(380*q(.1)+2600*q(.1)**2))*np.exp(-q(.1)*24); thud=np.sin(2*np.pi*(44*q(.5)+5*(1-np.exp(-q(.5)*22))))*np.exp(-q(.5)*8)
    tick=lambda:noise(.03,140,2500)
    def sweep(t,f0,f1,d,v): x=q(d); fr=f0*(f1/f0)**(x/d); add(fx,t,np.sin(2*np.pi*np.cumsum(fr)/sr)*np.minimum(1,x*60)*np.minimum(1,(d-x)*20),v)
    def coo(t,v=.09): 
        for a,d,f in((0,.13,300),(.17,.3,360)): x=q(d); add(fx,t+a,np.sin(2*np.pi*(f*x+3*np.sin(2*np.pi*22*x)/22*4))*np.sin(np.pi*x/d)**.6,v)
    add(fx,0,thud,1.0); add(fx,0,noise(.3,14,300,3000),.2); sweep(.02,900,620,.25,.04); add(fx,1.9,pop,.15)
    for i in("b","c1","d1","e","f1","g","j","l"): add(fx,A(i)-.15,wh,.07)
    coo(A("b")+.45); [add(fx,A("c1")+n*.33,tick(),.12) for n in range(int((A("d1")-A("c1"))/.33))]; add(fx,A("c1")+.1,pop,.17); add(fx,A("c2")-.05,pop,.17); add(fx,A("d1"),thud,.6); add(fx,A("d2")+.66,thud,.5)
    t0=A("d3")+SG[ID["d3"]]["d"]+.1
    [add(fx,t0+.08+n*.36+j*.035,np.sin(2*np.pi*4300*q(.028))*np.sin(np.pi*q(.028)/.028),.045) for n in range(2) for j in range(4)]   # crickets
    coo(A("e")+.62,.08); r=SG[ID["f1"]]["d"]; [add(fx,A("f1")+.3+n*.21,tick(),.06) for n in range(int((r-.4)/.21))]; add(fx,A("f1")+.6*r,pop,.17)
    [add(fx,A("f2")+.1+n*.08,box_(77+n*4),.05) for n in range(4)]; add(fx,A("f2")+.46*SG[ID["f2"]]["d"],pop,.17)
    [add(fx,A("g")+n/.85,pop,.09) for n in range(1,4)]; add(fx,A("g")+.18*SG[ID["g"]]["d"],thud,.4); sweep(A("h"),300,1500,.9,.03); add(fx,A("h"),noise(.9,1,1500,6000),.03)
    add(fx,A("i2")-.05,pop,.17); [add(fx,A("i3")+n*.09,noise(.07,30,400,2500),.12) for n in range(12)]; add(fx,A("i3")+.48*SG[ID["i3"]]["d"],thud,1.0); [add(fx,A("i5")+n*.06,box_(x),.06) for n,x in enumerate((77,81,84,89))]
    [add(fx,A("k")+n*.09-.05,noise(.07,30,400,2500),.12) for n in range(7)]; t1=A("k")+SG[ID["k"]]["d"]+.08; coo(t1-.45,.1); add(fx,t1,thud,1.1); add(fx,t1,noise(.35,9,600,5000),.14); sweep(t1,500,1500,.18,.06); sweep(t1+.18,1500,420,.5,.06)
    r=SG[ID["l"]]["d"]; add(fx,A("l")+.32*r,pop,.15); add(fx,A("l")+.74*r,pop,.15); [add(fx,A("l")+.8*r+n*.07,box_(x),.05) for n,x in enumerate((81,84,89))]
    v,_=sf.read("voice.wav"); n=int((T+.45)*sr); v=np.pad(v,(0,max(0,n-len(v))))[:n]; env_=np.sqrt(e["fftconvolve"](v**2,np.ones(int(sr*.25))/int(sr*.25),'same').clip(0)); bed=np.pad(MU,(0,n))[:n]*(1-.5*np.minimum(1,env_/.05))*float(os.environ.get("BED",.6))
    r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); on=env_>.03; print("voice over music dB",round(r(v[on])-r(bed[on]),1))
    o=v+bed+np.pad(fx,(0,n))[:n]*.8; o[-int(sr*.4):]*=np.linspace(1,0,int(sr*.4)); o=np.tanh(o*1.5); sf.write("mix.wav",o/abs(o).max()*.89,sr)
if __name__=="__main__":
    if argv[1]=="stills":
        ts=[float(x) for x in argv[2:]] or [0,.5,1,2.0]+[ST[k]+(EN[k]-ST[k])*z for k in range(1,len(ST)) for z in(.4,.92)]+[T]; im=[cv2.resize(draw(x),(300,533),interpolation=cv2.INTER_AREA) for x in ts]
        while len(im)%6: im.append(np.zeros_like(im[0]))
        for p in range(0,len(im),12): cv2.imwrite(f"s{p//12}.jpg",cv2.cvtColor(np.vstack([np.hstack(im[k:k+6]) for k in range(p,min(p+12,len(im)),6)]),cv2.COLOR_RGB2BGR))
    elif argv[1]=="audio": audio()
    else:
        audio(); out="one-reply.mp4"
        p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i mix.wav -af loudnorm=I=-15:TP=-1.5 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest tmp.mp4".split(),stdin=subprocess.PIPE)
        for n in range(int(T*30)+14): p.stdin.write(draw(n/30 if n<int(T*30) else T).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename("tmp.mp4",out)
