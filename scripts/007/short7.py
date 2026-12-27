# Short 7: anchoring, the used phone (Klein et al. 2014 "Many Labs"; Galinsky & Mussweiler 2001). Work folder with voice.wav + tl.json:  python3 short7.py stills [times] | audio | render
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); R=HERE+"/../.."; argv=sys.argv
_f=__file__; __file__=R+"/scripts/005/short5.py"; exec(open(__file__).read().split("def back_wall(")[0]); __file__=_f; HERE=os.path.dirname(os.path.abspath(_f))
VIC=hx("B9DE4B"); STRAW=hx("FFE3A0"); INK=hx("2B2350"); PAPER=hx("FFF8E3")
def vic(c,x,y,s,t,dir=-1,talk=0,**k):    # the seller: lime green, straw hat, curly moustache, waistcoat
    hy=HY(x,t,talk); person(c,x,y,s,VIC,t,dir,talk=talk,**k); c.save(); c.translate(x,y); c.scale(s*dir,s)
    box(c,-150,hy-84,300,30,15,LINE); box(c,-142,hy-79,284,20,10,STRAW); box(c,-88,hy-168,176,92,16,LINE); box(c,-80,hy-160,160,80,10,STRAW); box(c,-80,hy-112,160,28,0,RED)
    c.set_source_rgb(*hx("4A2A1A")); m=math.sin(t*13)*4*talk
    for d in(-1,1):
        c.save(); c.translate(36,hy+24+m); c.scale(d,1); c.new_path(); c.move_to(0,-8); c.curve_to(24,-22,48,8,70,-20); c.curve_to(66,22,20,26,0,8); c.close_path(); c.fill(); c.restore()
    c.restore()
def cam(c,x,y,z): c.translate(540,900); c.scale(z,z); c.translate(-x,-y)
def ell(c,x,y,a,b,col): c.save(); c.translate(x,y); c.scale(1,b/a); circ(c,0,0,a,col); c.restore()
def tagp(c,x,y,s,v,rot=0,col=RED,string=0,tc=WH):    # price tag, centre x,y
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if string: c.move_to(0,-205); c.line_to(0,-205-string); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke()
    poly(c,[(-250,170),(-250,-90),(-130,-240),(130,-240),(250,-90),(250,170)],col,20); circ(c,0,-178,26,LINE); circ(c,0,-178,13,WH); text(c,v,0,120,230,tc,"Anton",ol=12); c.restore()
def cell(c,x,y,s,rot=0,crack=1,happy=0):    # the used phone
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-80,-145,160,290,28,LINE); box(c,-68,-130,136,260,16,hx("52C7E8")); box(c,-68,-130,136,110,16,hx("7FDDF5")); circ(c,0,-117,6,LINE)
    for d in(-1,1): circ(c,d*28,-10,11,LINE)
    c.new_path(); c.set_source_rgb(*LINE); c.set_line_width(8); c.set_line_cap(1); c.arc(0,30 if happy else 62,22,(0 if happy else math.pi),(math.pi if happy else 2*math.pi)); c.stroke()
    if crack:
        c.set_line_width(5); c.set_source_rgb(*WH)
        for p in(((68,-120),(30,-80),(46,-50),(8,-30)),((30,-80),(-10,-95),(-30,-70)),((46,-50),(66,-30))): c.move_to(*p[0]); [c.line_to(*z) for z in p[1:]]; c.stroke()
    c.restore()
def market(c,t,eve=0):
    a,b=("5CC8FF","E8FAFF") if not eve else ("5B3FA8","FF9E6B"); grad(c,a,b)
    circ(c,900,250,95,hx("FFF3B0" if not eve else "FFD58A"))
    for n,(x,y,s) in enumerate(((120,300,1),(700,180,.8))):
        X=(x+t*22+200)%1500-200
        for p,q,r in((-70,8,44),(0,-14,62),(72,6,46)): ell(c,X+p*s,y+q*s,r*1.5*s,r*.62*s,WH if not eve else hx("FFB8A8"))
    for n in range(9):   # far stalls
        x=-245+n*185; cc=(PNK,SKY,ORG,VIO)[n%4]; box(c,x,800,160,330,4,hx("E9C9A0") if not eve else hx("8E5A86")); 
        for m in range(4): box(c,x-10+m*45,760,45,70,8,cc if m%2 else WH)
    c.new_path(); c.set_line_width(5); c.set_source_rgb(*LINE); c.move_to(-200,440); c.curve_to(200,760,880,760,1280,440); c.stroke()
    for n in range(10): x=20+n*116; y=562+118*(1-((x-540)/540)**2); poly(c,[(x-28,y),(x+28,y),(x,y+52+5*math.sin(t*4+n))],(RED,YOU,GRN,PNK,VIO)[n%5])
    box(c,-300,1120,1700,900,0,hx("E2B67E") if not eve else hx("7A4A6E"))
    for n in range(14): ell(c,(n*233)%1080,1180+(n*97)%700,26,8,hx("CC9C64") if not eve else hx("64395C"))
def awning(c,x,y,w,t):
    for d in(0,w-26): box(c,x+d,y+60,26,900,4,LINE); box(c,x+d+6,y+60,14,900,3,WOOD)
    n=7; ww=w/n+8
    for k in range(n):
        X=x-28+k*ww; c.new_path(); c.move_to(X,y); c.line_to(X+ww,y); c.line_to(X+ww,y+150); c.arc(X+ww/2,y+150,ww/2,0,math.pi); c.close_path(); c.set_source_rgb(*(hx("2FBF8F") if k%2==0 else WH)); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
def table(c,x,y,w,t,ph=1):
    box(c,x-8,y-8,w+16,60,12,LINE); box(c,x,y,w,44,8,WOOD); box(c,x+8,y+50,w-16,560,0,LINE); box(c,x+18,y+50,w-36,550,0,hx("7B4BB8"))
    for n in range(int(w//110)): circ(c,x+75+n*110,y+150,24,hx("9B6BDB"))
    # goods: lamp, radio, books
    box(c,x+34,y-86,70,80,6,LINE); box(c,x+40,y-80,58,68,4,ORG); circ(c,x+69,y-46,18,LINE); circ(c,x+69,y-46,9,WH)
    for n in range(3): box(c,x+w-150,y-32-n*28,118-n*10,28,4,LINE); box(c,x+w-146,y-28-n*28,110-n*10,20,3,(RED,SKY,YOU)[n])
    ph and cell(c,x+w*.42,y-100,.72)
def stall(c,t,eve=0,ph=1,**k): market(c,t,eve); awning(c,430,430,640,t); vic(c,790,1420,1.08,t,-1,**k); table(c,480,1160,600,t,ph)
def note(c,x,y,s,v,rot=0,k=1,head="MY PRICE"):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-210,-190,420,380,16,LINE); box(c,-198,-178,396,356,8,PAPER); box(c,-198,-178,396,62,8,GRN); text(c,head,0,-128,52,LINE,"Anton")
    for n in range(3): box(c,-180,-20+n*70,360,4,0,hx("C8D6EE"))
    c.save(); c.rectangle(-200,-120,400*k,300); c.clip(); c.new_path(); text(c,v,0,120,220,INK,"Anton"); c.restore(); c.restore()
def mount(c,x,y,h,w,col="6C7FB8",snow=1):
    poly(c,[(x-w,y),(x-w*.45,y-h*.55),(x-w*.3,y-h*.5),(x,y-h),(x+w*.28,y-h*.6),(x+w*.42,y-h*.66),(x+w,y)],hx(col),9)
    poly(c,[(x-w*.17,y-h*.72),(x,y-h),(x+w*.17,y-h*.76),(x+w*.07,y-h*.70),(x,y-h*.78),(x-w*.07,y-h*.69)],WH)
def deal(c,t,u,val,col,who):   # price rope: 80 on the left, 200 on the right
    X=lambda v:lerp(150,930,(v-80)/120); box(c,130,470,820,34,17,LINE); box(c,140,478,800,18,9,WH)
    for v,l in((80,"MY PLAN"),(200,"HIS PRICE")): x=X(v); box(c,x-7,440,14,94,5,LINE); text(c,f"${v}",x,425,80,GRN if v==80 else RED,"Anton",ol=11); text(c,l,x,342,42,WH,ol=9)
    x=X(val); z=back(u/.2); poly(c,[(x,512),(x-40,580),(x+40,580)],col,9); c.save(); c.translate(x,665); c.scale(z,z); box(c,-140,-90,280,170,40,LINE); box(c,-130,-80,260,150,32,col); text(c,f"${val}",0,45,125,LINE,"Anton"); c.restore()
def scene(c,i,t):
    global ND
    ND=lambda x,t:0
    q=SG[i]["id"]; u=t-ST[i]; d=EN[i]-ST[i]; s=SG[i]; k=1 if s["t"]<t<s["t"]+s["d"]-.06 else 0; v=lambda w:k if s["who"]==w else 0; hit=max(0,1-t/.3)
    if q=="a":
        c.save(); cam(c,540+22*math.sin(t*75)*hit,900+14*math.cos(t*63)*hit,1.12+.05*u/d); market(c,t)
        sq=1-.16*max(0,1-t/.35)*abs(math.cos(t*16)); c.save(); c.translate(540,1950); c.scale(1.12-.12*sq+0,sq); hero(c,0,0,1.55,t+.4,1,mood="nerv",pose="shrug" if u>1 else "stop",spin=5); c.restore()
        for n in range(9):
            a=-math.pi*(n+.5)/9; r0,r1=330+260*t,420+420*t
            if t<.5: c.move_to(540+r0*math.cos(a),1010+r0*math.sin(a)); c.line_to(540+r1*math.cos(a),1010+r1*math.sin(a)); c.set_source_rgba(1,1,1,1-t*2); c.set_line_width(22); c.set_line_cap(1); c.stroke()
        sweat(c,345,1130,2.2,t); sweat(c,745,1100,2.2,t,.5)
        tagp(c,540,790+8*math.sin(t*5),1.22,"$200",.10*math.sin(t*4+.6),RED,string=900); c.restore()
        text(c,"THIS COSTS YOU",540,195,125,WH,"Anton",ol=18)
        z=back((u-1.45)/.2) if u>1.45 else .001; text(c,"$40",540,430,225,YOU,"Anton",ol=22,sc=z,rot=-.04)
        if u<1.45: text(c,"HOW MUCH?",540,370,140,YOU,"Anton",ol=18,rot=-.02)
        if t<1.9: tag(c,"You",235,1330,YOU)
    elif q in("b","b2"):
        c.save(); z=1.0+.12*sm(u/d) if q=="b" else 1.28; cam(c,540 if q=="b" else 470,900 if q=="b" else 900,z); stall(c,t,0,q=="b",mood="sly",pose="ask" if q=="b" else "cross",talk=v("V"))
        hero(c,225,1500,1.12,t,1,mood="happy" if q=="b" else "angry",pose="idle" if q=="b" else "ask",talk=v("Y"),spin=1); q=="b2" and cell(c,470,1010,1.35,.12*math.sin(t*14)); c.restore()
        if q=="b":
            tag(c,"Vic",800,1120 if 0 else 640,VIC)
            if u>1.15: z=back((u-1.15)/.18); text(c,"$200",540,330,300,RED,"Anton",ol=26,sc=z*(1+.1*max(0,1-(u-1.3)/.3)),rot=-.04)
        else: big(c,"CRACKED!",540,330,u,220,WH,-.04)
    elif q=="c":
        grad(c,"26306E","0F1436"); [circ(c,(n*211)%1080,(n*137)%800,4+n%3*2,(1,1,.85)) for n in range(26)]
        box(c,610,420,330,330,20,LINE); box(c,626,436,298,298,10,hx("4058B0")); circ(c,810,540,62,hx("FFF0B8")); circ(c,785,525,56,hx("4058B0")); box(c,768,436,14,298,0,LINE)
        g=C.RadialGradient(300,1050,30,300,1050,800); g.add_color_stop_rgba(0,1,.85,.45,.55); g.add_color_stop_rgba(1,1,.8,.4,0); c.set_source(g); c.paint()
        hero(c,300,1560,1.2,t,1,mood="happy",pose="hand",spin=1); box(c,-20,1330,1120,60,0,LINE); box(c,-20,1340,1120,44,0,WOOD); box(c,-20,1384,1120,700,0,hx("4A2E4F"))
        text(c,"LAST NIGHT",540,270,170,WH,"Anton",ol=18,sc=back(u/.2)); note(c,730,1020,1.25,"$80",.05,sm((u-.5)/.5),"THE PLAN")
    elif q in("d1","d2","d3","d4"):
        n=int(q[1]); val=(100,150,120,120)[n-1]; me=n in(1,3); rays(c,*(("FFB25E","E2502F") if me else ("9AD94A","2E7F4F")) if n<4 else ("FFE27A","36A36B"),t*3)
        sh=0 if n<4 else 14*math.sin(u*60)*max(0,1-u/.35)
        hero(c,235+(40 if me else -10)+(40 if n==4 else 0),1800,1.35,t,1,mood="nerv" if n<3 else "happy",pose="ask",talk=v("Y"),spin=3); vic(c,845-(0 if me else 40)-(20 if n==4 else 0),1800+sh,1.35,t,-1,mood="sly" if n<4 else "happy",pose="cross" if me else "ask",talk=v("V"))
        deal(c,t,u,val,YOU if me else VIC if n<4 else GRN,q)
        text(c,("DEAL TIME","NOPE","PLEASE?","DEAL!")[n-1],540,260,170 if n<4 else 210,WH,"Anton",ol=20,sc=back(u/.18),rot=(-.03,.03)[n%2])
    elif q=="e":
        rays(c,"FFF08A","FF7A3D",t*5); jy=-110*abs(math.sin(u*7)); hero(c,540,1880+jy,1.6,t,1,mood="happy",pose="hand",talk=k); cell(c,540+112*1.6,1880+jy-690*1.6-120,1.15,.15*math.sin(t*12),1,1)
        for n in range(30): x=(n*197)%1080; y=((n*131)%1900+t*620)%1950; c.save(); c.translate(x,y); c.rotate(t*4+n); box(c,-18,-12,36,24,3,(WH,PNK,SKY,GRN)[n%4]); c.restore()
        text(c,"SAVED $80!",540,310,205,WH,"Anton",ol=24,sc=back(u/.18),rot=-.04)
    elif q=="f":
        grad(c,"4B2A78","1A0F33"); hero(c,190,1840,1.3,t,1,mood="sad" if u>.7 else "nerv",pose="think",spin=.02); sweat(c,60,1090,2,t)
        yy=lerp(-900,0,back(u/.25)); c.save(); c.translate(728,840+yy); c.rotate(.03); poly(c,[(-300,-470)]+[(300,-470)]+[(300-n*50,440+(26 if n%2 else 0)) for n in range(13)],PAPER,12)
        text(c,"RECEIPT",0,-370,96,LINE,"Anton"); text(c,"1 cracked phone",0,-310,44,GREY)
        for n,(a,b,cc,t0) in enumerate((("Your plan","$80",hx("1F9A55"),.25),("You paid","$120",LINE,.45))):
            if u>t0: text(c,a,-255,-190+n*120,56,LINE,anchor=0); text(c,b,255,-180+n*120,100,cc,"Anton",anchor=1)
        box(c,-255,-15,510,8,0,LINE); 
        if u>.7: text(c,"EXTRA",0,85,80,LINE,"Anton"); text(c,"+$40",0,330,250,RED,"Anton",ol=14,sc=back((u-.7)/.2))
        c.restore(); text(c,"WAIT...",300,300,150,YOU,"Anton",ol=18,sc=back(u/.2),rot=-.05) if u<.0 else None
    elif q=="g":
        grad(c,"1FB5D6","06224F")
        for n in range(5): c.new_path(); x=120+n*220+30*math.sin(t+n); c.move_to(x,-20); c.line_to(x+90,-20); c.line_to(x+10+130,1500); c.line_to(x-160,1500); c.close_path(); c.set_source_rgba(1,1,1,.07); c.fill()
        ell(c,540,1960,900,330,hx("D9B978")); [ell(c,90+n*180,1720+(n*53)%90,40,14,hx("B99556")) for n in range(6)]
        for n in(0,1,2,3): 
            x=70+n*315; c.new_path(); c.set_source_rgb(*hx("1D8A63")); c.set_line_width(26); c.set_line_cap(1); c.move_to(x,1780); c.curve_to(x+40,1650,x-50+20*math.sin(t*2+n),1560,x+30*math.sin(t*2+n),1440); c.stroke()
        pull=math.sin(u*3.4); hxp=400+90*pull; hyb=1290-50*abs(pull)+16*math.sin(t*2)
        # tag anchor on the sea floor, dropping in
        ay=lerp(200,1330,sm(u/.55)); c.new_path(); 
        n0=(hxp+30,hyb-150); n1=(800,ay-240)
        if u>.55:
            for m in range(15):
                z=m/14; x=lerp(n0[0],n1[0],z); y=lerp(n0[1],n1[1],z)+60*math.sin(math.pi*z); c.save(); c.translate(x,y); c.rotate(.6 if m%2 else -.5); rr(c,-22,-13,44,26,13); c.set_source_rgb(*LINE); c.set_line_width(18); c.stroke_preserve(); c.set_source_rgb(*hx("C9D3E8")); c.set_line_width(8); c.stroke(); c.restore()
        c.save(); c.translate(800,ay); c.scale(.86,.86); c.set_line_cap(1)
        for w,cc in((74,LINE),(50,hx("8E99B8"))):
            c.set_source_rgb(*cc); c.set_line_width(w); c.new_path(); c.move_to(0,-190); c.line_to(0,230); c.move_to(-120,-110); c.line_to(120,-110); c.stroke(); c.new_path(); c.arc(0,20,215,.12*math.pi,.88*math.pi); c.stroke(); c.new_path(); c.arc(0,-232,42,0,7); c.set_line_width(w*.55); c.stroke()
        c.restore(); tagp(c,800,ay+30,.58,"$200",.06*math.sin(t*3))
        c.save(); c.translate(hxp,hyb); c.rotate(-.35+.1*pull); hero(c,0,130,1.02,t,1 if u<9 else 1,mood="nerv",pose="shrug",spin=4)
        c.restore(); 
        for n in range(12): z=(t*.5+n*.13)%1; c.new_path(); c.arc(hxp+(n*67)%260-130,hyb-420-z*700,10+n%4*7,0,7); c.set_source_rgba(1,1,1,.7*(1-z)); c.set_line_width(6); c.stroke()
        text(c,"THE FIRST NUMBER",540,250,130,WH,"Anton",ol=17,sc=back(u/.2)); r=s["d"]; big(c,"= ANCHOR",540,490,u-.62*r*.62,215,YOU,-.03)
    elif q=="h1":
        for x,a,b in((0,"FFD9A8","E9855A"),(540,"A8E0FF","4A78D0")): c.save(); c.rectangle(x,0,540,H); c.clip(); c.new_path(); grad(c,a,b); c.restore()
        r=s["d"]; ta,tb=.60*r,.84*r
        if u<ta-.25:
            grad(c,"BFE6FF","5B86D8"); c.save(); cam(c,540,900,1+.06*u/ta); mount(c,170,1330,520,420,"8FA5DA"); mount(c,930,1330,460,400,"8FA5DA"); mount(c,540,1360,900,560,"5E73B5"); box(c,-100,1330,1300,900,0,hx("DDEBFF"))
            for n in range(20): c.new_path(); circ(c,(n*173+t*90)%1080,((n*211)+t*260)%1900,7,WH)
            hero(c,250,1500,.62,t,1,mood="n",pose="think",spin=2); person(c,820,1500,.62,BO,t,-1,pose="think"); c.restore(); text(c,"HOW TALL?",540,300,230,WH,"Anton",ol=24,sc=back(u/.2),rot=-.03); text(c,"Many Labs study, Klein et al., 2014",540,375,42,WH,ol=8)
        else:
            box(c,530,0,20,H,0,LINE); w=u-ta+.25
            for n,(x,l,vv,t0) in enumerate(((270,"GROUP 1","2,000 ft",0),(810,"GROUP 2","45,500 ft",tb-ta))):
                text(c,l,x,290,110,WH,"Anton",ol=14)
                fn=(bo,kim)[n]; fn(c,x,1500,.95,t,1 if n==0 else -1,mood="n",pose="think")
                if w>t0+.1: z=back((w-t0-.1)/.2); c.save(); c.translate(x,560); c.scale(z,z); c.rotate(.03*math.sin(t*4+n)); box(c,-235,-140,470,280,30,LINE); box(c,-222,-127,444,254,20,PAPER); text(c,"First number:",0,-62,46,GREY); text(c,vv,0,66,106,(hx("D9552B"),hx("2F55C0"))[n],"Anton"); c.restore()
    elif q=="h2":
        r=s["d"]; tw=.50*r
        if u<tw:
            for x,a,b in((0,"FFD9A8","E9855A"),(540,"A8E0FF","4A78D0")): c.save(); c.rectangle(x,0,540,H); c.clip(); c.new_path(); grad(c,a,b); c.restore()
            g=sm(u/.7); mount(c,270,1420,60+300*g,150+60*g,"B5573A"); mount(c,810,1420,60+760*g,150+90*g,"3F5CAE"); box(c,0,1410,W,600,0,hx("F0F4FF")); box(c,530,0,20,H,0,LINE)
            text(c,"LOW GUESS",270,290 if 0 else 960,92,WH,"Anton",ol=13,sc=back((u-.35)/.2) if u>.35 else .001); text(c,"HIGH GUESS",810,560,92,WH,"Anton",ol=13,sc=back((u-.5)/.2) if u>.5 else .001)
            text(c,"SAME MOUNTAIN",540,300,165,WH,"Anton",ol=20,sc=back(u/.2)); box(c,130,340,820,62,31,LINE); text(c,"averages, drawing not to scale",540,384,40,WH)
        else:
            grad(c,"17324F","081626"); w=u-tw; n_=min(36,int(36*cl((w)/.75)))
            for n in range(36):
                x,y=165+(n%6)*150,640+(n//6)*142; on=n<n_; box(c,x-62,y-58,124,122,18,hx("28507A") if on else hx("122A44")); 
                if on: poly(c,[(x-54,y+52),(x-28,y+12),(x-2,y+52)],ORG); poly(c,[(x-6,y+52),(x+26,y-46),(x+56,y+52)],SKY)
            text(c,f"{n_} / 36",540,390,290,YOU,"Anton",ol=24,sc=1+.12*max(0,1-abs(w-.75)*6)); text(c,"GROUPS: HIGH NUMBER, HIGH GUESS",540,510,62,WH,"Anton",ol=9)
    elif q=="j":
        rays(c,"4BE0A8","0B6B62",t*2); hero(c,250,1900,1.45,t,1,mood="sly",pose="ask",spin=1); note(c,705,985,1.35,"$80",-.05,sm((u-1.15)/.6))
        px=lerp(470,930,sm((u-1.15)/.6)); py=1130+30*math.sin(u*26) if 1.15<u<1.75 else 1210; c.save(); c.translate(px,py); c.rotate(.7); box(c,-24,-250,48,220,8,LINE); box(c,-16,-244,32,206,5,YOU); poly(c,[(-22,-34),(22,-34),(0,10)],hx("F4D3A0"),7); c.restore()
        text(c,"YOUR NUMBER",540,300,180,WH,"Anton",ol=22,sc=back(u/.2)); big(c,"FIRST",540,590,u-.9,235,YOU,-.04)
    elif q in("k1","k2","k3","k4","k5"):
        n=int(q[1]); c.save(); z=(1,1.12,1.3,1,1)[n-1]; cam(c,(540,440,600,540,540)[n-1],900,z)
        stall(c,t,1,n<5,mood=("sly","sly","angry","nerv","nerv")[n-1],pose=("ask","idle","cross","idle","stop")[n-1],talk=v("V"))
        w=t-ST[ID["k4"]]; X=225 if n<4 else lerp(225,60,sm(w/.9)) if n==4 else 60
        if n<4: hero(c,X,1500,1.12,t,1,mood="sly",pose="hand" if n==2 else "idle" if n==1 else "cross",talk=v("Y"),spin=.6)
        else: hero(c,X+30,1500-abs(math.sin(t*9))*14*(n==4),1.12,t,-1 if n==4 else 1,mood="happy",pose="wave" if n==4 else "idle",talk=v("Y"),spin=.6)
        if n==2: note(c,225+125,1500-1.12*690-60,.62,"$80",.04)
        if n==5: vv=sm(u/.35); sweat(c,690,820,2,t); sweat(c,900,800,2,t,.5); cell(c,lerp(690,420,vv),lerp(1060,930,vv),.95,-.1,1,1)
        c.restore()
        if n==1: text(c,"$200",540,330,280,RED,"Anton",ol=24,sc=back(u/.18),rot=-.04)
        elif n==2: text(c,"$80",540,330,300,GRN,"Anton",ol=24,sc=back(u/.18),rot=.03)
        elif n==3: text(c,"NEVER!",540,330,260,WH,"Anton",ol=24,sc=back(u/.18),rot=-.03)
        elif n==4: text(c,"BYE!",330,360,240,WH,"Anton",ol=22,sc=back(u/.18),rot=-.04)
        else: text(c,"$80!!!",540,340,320,GRN,"Anton",ol=26,sc=back((u-.4)/.18) if u>.4 else .001,rot=-.03)
    else:
        rays(c,"FF9A6B","C42E6B",t*2); hero(c,540,1900,1.5,t,1,mood="happy",pose="ask",spin=1); cell(c,540+178*1.5+20,1900-385*1.5-120,1.05,.1*math.sin(t*5),1,1)
        text(c,"WORST PRICE",540,430,195,WH,"Anton",ol=22,sc=back(u/.2)); big(c,"YOU EVER PAID?",540,630,u-.45,150,YOU,-.02)
        if u>1.2: z=back((u-1.2)/.2); c.save(); c.translate(540,150); c.scale(z,z); box(c,-400,-54,800,108,54,RED); text(c,"SUBSCRIBE: it costs $0",0,19,56,WH); c.restore()
def cover(c):
    rays(c,"FFD84A","F0641E",.6); hero(c,330,2130,1.85,.62,1,mood="nerv",pose="stop",spin=1); sweat(c,130,1100,2.6,.2)
    c.new_path(); c.set_source_rgb(*LINE); c.set_line_width(14); c.move_to(770,-20); c.line_to(770,700); c.stroke(); tagp(c,775,935,1.08,"$200",.10)
    text(c,"IT'S A",400,330,220,WH,"Anton",ol=26,rot=-.03); text(c,"TRAP!",400,625,280,RED,"Anton",ol=28,rot=-.03)
KEY={"number":YOU,"$40":RED,"$80":GRN,"$200":RED,"extra":RED,"anchor":YOU,"tied":YOU,"tiny":ORG,"giant":SKY,"followed":YOU,"36":YOU,"own":GRN,"worst":RED,"everest":YOU}; CAP=[]
for s in SG:
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(cur)>=3 or len(" ".join(cur+[w]))>16 or cur[-1][-1] in ".,?!:"): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur); wt=[sum(len(w)+1.2+(5 if w[0]=="$" else 8 if w=="36" else 0) for w in x)+(3.5 if x[-1][-1] in ".,?!:" else 0) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
CC={"Y":YOU,"V":VIC}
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
    m=open(R+"/long/001/music.py").read(); m=m[:m.index("part(0,")]; e={}; exec(m,e); e["g"]=np.random.default_rng(77)
    add,mus,fx,q,sr,piano,bass,pad,noise,pluck,kick=[e[k] for k in("add","mus","fx","q","sr","piano","bass","pad","noise","pluck","kick")]; A=at
    # original market tune in E minor (swung oom-pah, plucked strings); half-speed low version under water; E major when he wins
    EM=[((52,55,59),40),((57,60,64),45),((59,63,66),47),((52,55,59),40)]; EJ=[((52,56,59),40),((57,61,64),45),((59,63,66),47),((52,56,59),40)]
    M=(76,None,75,76,79,None,78,76, 81,None,79,78,76,None,72,None, 78,None,75,71,75,78,81,None, 79,78,76,75,76,None,None,None)
    MJ=(76,None,80,83,80,None,76,None, 81,80,78,76,73,None,76,None, 78,None,75,71,75,78,81,83, 80,None,76,83,88,None,None,None)
    def run(P,ML,a,b,bpm,v=1,mel=1,dr=1,tr=0):
        h=60/bpm/2; t=a; k=0
        while t<b-.05:
            sw=h*.16 if k%2 else 0; ch,bs=P[(k//8)%4]; w=v*min(1,(b-t)/.35)
            if k%4==0: add(mus,t,bass(bs+(7 if k%8==4 else 0),h*1.7),.12*w)
            if k%4==2: [add(mus,t+n*.008,pluck(x+12,.2),.045*w) for n,x in enumerate(ch)]; dr and add(mus,t,noise(.09,40,1800),.03*w*dr)
            if dr and k%4==0: add(mus,t,kick,.12*w*dr)
            if dr and k%2: add(mus,t+sw,noise(.03,130,6000),.018*w*dr)
            x=ML[k%32]
            if x and mel: add(mus,t+sw,pluck(x+tr,.36),.075*w*mel); add(mus,t+sw,piano(x+tr,h*.8),.028*w*mel)
            t+=h; k+=1
    run(EM,M,0,A("c")-.1,132,1); run(EM,M[8:]+M[:8],A("c"),A("d1")-.1,100,.7,.8,0); run(EM,M,A("d1")-.05,A("e")-.1,150,1.05)
    run(EJ,MJ,A("e")-.05,A("f")-.25,150,1.2)
    [add(mus,A("g")+n*1.9,pad(x,2.6),.022) for n in range(2) for x in((40,52,55,59),(36,48,55,64))[n%2]]; [add(mus,A("g")+.3+n*.45,piano((76,79,83,88)[n%4],.9),.035) for n in range(int((A("h1")-A("g")-.6)/.45))]
    run(EM,M[16:]+M[:16],A("h1"),A("j")-.15,112,.8,.6,.8); run(EJ,MJ,A("j")-.05,A("k1")-.1,116,.8,.8,.7); run(EM,M,A("k1")-.05,A("k5")-.3,132,1); run(EJ,MJ,A("k5")-.05,T+.3,144,1.15)
    ir=e["g"].normal(size=int(sr*1.0))*np.exp(-q(1.0)*5.5); ir/=np.sqrt((ir**2).sum()); MU=mus+.18*e["fftconvolve"](mus,ir)[:len(mus)]
    wh=noise(.3,0,500,5000)*np.sin(np.pi*q(.3)/.3)**2; pop=np.sin(2*np.pi*(380*q(.1)+2600*q(.1)**2))*np.exp(-q(.1)*24); thud=np.sin(2*np.pi*(44*q(.5)+5*(1-np.exp(-q(.5)*22))))*np.exp(-q(.5)*8)
    tick=lambda:noise(.03,140,2500)
    def ching(t,v=.1): add(fx,t,tick(),v*1.5); [add(fx,t+.05+n*.07,np.sin(2*np.pi*f0*q(.6))*np.exp(-q(.6)*7),v) for n,f0 in enumerate((2093,2794))]
    add(fx,0,thud,1.0); add(fx,0,noise(.2,22,300,4000),.22); add(fx,1.45,pop,.2); ching(1.5,.05)
    for i in("b","c","e","f","g","h1","j","k1","l"): add(fx,A(i)-.15,wh,.07)
    add(fx,A("b")+1.12,thud,.7); add(fx,A("b2")-.05,noise(.12,30,2500),.08); add(fx,A("k1")-.04,thud,.5)
    for i in("d1","d2","d3","k2","k3","k4"): add(fx,A(i)-.06,pop,.17)
    ching(A("d4")+.05,.07); add(fx,A("d4"),thud,.5); [add(fx,A("e")+n*.07,piano(x,.6),.09) for n,x in enumerate((76,80,83,88))]
    add(fx,A("f")-.05,noise(.35,5,2000),.05); [add(fx,A("f")+z,tick(),.12) for z in(.25,.45)]; add(fx,A("f")+.64,thud,.9)
    add(fx,A("g")+.45,thud,1.0); [add(fx,A("g")+.5+n*.31,np.sin(2*np.pi*(300+n%3*80+900*q(.09))*q(.09))*np.exp(-q(.09)*20),.06) for n in range(9)]; [add(fx,A("g")+.55+n*.05,tick(),.08) for n in range(6)]
    r=SG[ID["h1"]]["d"]; [add(fx,A("h1")+z*r-.1,pop,.17) for z in(.60,.84)]
    r=SG[ID["h2"]]["d"]; x=q(.7); add(fx,A("h2"),np.sin(2*np.pi*np.cumsum(260+500*x/.7)/sr)*np.minimum(1,(.7-x)*8),.03); [add(fx,A("h2")+.5*r+n*.03,tick(),.07) for n in range(25)]; add(fx,A("h2")+.5*r+.72,thud,.7)
    [add(fx,A("j")+1.1+n*.09,noise(.07,25,1500,6000),.05) for n in range(7)]; add(fx,A("k5")+.32,thud,.5); ching(A("k5")+.38,.08); add(fx,A("l")+.4,pop,.14); ching(A("l")+1.15,.06)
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
        audio(); out="used-phone.mp4"
        p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i mix.wav -af loudnorm=I=-15:TP=-1.5 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest tmp.mp4".split(),stdin=subprocess.PIPE)
        for n in range(int(T*30)+14): p.stdin.write(draw(n/30 if n<int(T*30) else T).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename("tmp.mp4",out)
