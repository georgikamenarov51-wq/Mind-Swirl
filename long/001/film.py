import os,sys,json
src=open("/home/claude/mind-swirl/scripts/mind.py").read().split('CAP=[]')[0]; exec(src)
W,H=1920,1080; FPS=30; F=905
J=json.load(open("tl.json")); SG=J["seg"]; T=J["T"]; ID={s["id"]:k for k,s in enumerate(SG)}
ST=[max(0,s["t"]-.1) for s in SG]; ST[0]=0; EN=ST[1:]+[T]
MAYA,LEO,HAIR=hx("FF8FA3"),hx("3FC1B0"),hx("5A2350"); ORG,PNK,VIO,SKY=hx("FF9B54"),hx("FF4F8B"),hx("7B61FF"),hx("6FC3FF")
cache={}
def still(c,name,fn):
    if name not in cache:
        s=C.ImageSurface(C.FORMAT_RGB24,W,H); fn(C.Context(s)); cache[name]=s
    c.set_source_surface(cache[name]); c.paint()
def grad(c,a,b,y1=H):
    g=C.LinearGradient(0,0,0,y1); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint()
def floor(c,col,y=850): box(c,-10,y,W+20,400,0,hx(col)); box(c,-10,y,W+20,8,0,LINE,.6)
def hall(c):
    grad(c,"F6C98B","EFA96A")
    for k in range(13):
        x=k*160-40; col=hx(("4C7FD9","4574CC")[k%2]); box(c,x,230,146,612,8,col); box(c,x,230,146,612,8,LINE,.06)
        for j in range(4): box(c,x+35,275+j*22,76,8,4,LINE,.35)
        box(c,x+112,520,14,50,7,hx("DDE6F5"))
    box(c,0,150,W,30,0,hx("C97B3F")); floor(c,"B9825A")
    for k in range(8): box(c,k*260-40,900,170,6,3,hx("CF9C76"))
def cafe(c):
    grad(c,"8ED9C6","5DBBA6")
    for k in range(4): box(c,120+k*460,140,320,270,16,hx("EAFBF6")); box(c,140+k*460,160,280,230,8,hx("9FD8F5")); box(c,274+k*460,160,12,230,0,hx("EAFBF6"))
    floor(c,"E8D6B3"); 
    for k in range(10): box(c,k*200,858,100,230,0,hx("DCC59B"),.6)
def classroom(c):
    grad(c,"F3E2C0","E8CD9C"); box(c,480,110,960,360,14,hx("7A4B2E")); box(c,500,130,920,320,6,hx("2F6B55")); floor(c,"A9744A")
def lab(c):
    grad(c,"2B3A67","1D2747"); 
    for k in range(20): box(c,k*100,0,2,850,0,WH,.05)
    for k in range(9): box(c,0,k*100,W,2,0,WH,.05)
    floor(c,"141C36")
def street(c):
    grad(c,"3B4A7A","7A86B5"); 
    for k,h in enumerate((420,560,360,620,480,540,400,580)):
        x=k*250-40; box(c,x,850-h,220,h,0,hx("2C3763"))
        for a in range(4):
            for b in range(h//90):
                if (a*3+b*5+k)%4: box(c,x+22+a*48,850-h+25+b*88,28,42,3,hx("FFD98A"),.75)
    floor(c,"4B527A"); box(c,-10,960,W+20,200,0,hx("343A5C"))
def shelter(c):
    for x in(520,1390): box(c,x,360,22,500,0,hx("20264A"))
    box(c,470,310,1000,58,14,hx("FF5A5F")); box(c,540,380,850,430,6,WH,.13); box(c,620,740,660,26,8,hx("C98B4E")); 
    box(c,1540,420,14,440,0,hx("20264A")); c.arc(1547,400,54,0,7); c.set_source_rgb(*hx("FFC83D")); c.fill(); text(c,"BUS",1547,416,44,LINE,"Anton")
def brainroom(c):
    grad(c,"5B2A8C","35155E"); 
    for k in range(9): c.arc(120+k*215,60+(k%2)*50,130,0,7); c.set_source_rgb(*hx("7A3DB0")); c.fill()
    box(c,480,120,960,470,26,LINE); box(c,502,142,916,426,14,hx("FBE3C2")); floor(c,"2A0F4D")
    box(c,240,730,1440,150,24,hx("8A5BFF")); box(c,240,730,1440,26,13,hx("A987FF"))
    for k in range(17): c.arc(320+k*80,800,17,0,7); c.set_source_rgb(*[RED,GRN,YOU,SKY,PNK][k%5]); c.fill()
def rays(c,a,b,t,cx=960,cy=560,n=14):
    g=C.RadialGradient(cx,cy,40,cx,cy,1250); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint()
    for k in range(n):
        q=k*2*math.pi/n+t*.12; c.move_to(cx,cy); c.line_to(cx+2000*math.cos(q),cy+2000*math.sin(q)); c.line_to(cx+2000*math.cos(q+.2),cy+2000*math.sin(q+.2)); c.close_path(); c.set_source_rgba(1,1,1,.06); c.fill()
# ---- people
def hero(c,x,y,s,t,dir=1,spin=1,**k): person(c,x,y,s,YOU,t*spin if spin!=1 and not k.get("talk") else t,dir,cap=True,**k)
def maya(c,x,y,s,t,dir=-1,talk=0,**k):
    hy=-520+math.sin(t*2.6+x)*4-talk*abs(math.sin(t*13))*7
    c.save(); c.translate(x,y); c.scale(s*dir,s); c.set_source_rgb(*HAIR); c.arc(-20,hy+6,122,0,7); c.fill(); rr(c,-140,hy,120,190,55); c.fill(); c.restore()
    person(c,x,y,s,MAYA,t,dir,talk=talk,**k)
    c.save(); c.translate(x,y); c.scale(s*dir,s); c.save(); c.arc(0,hy,107,0,7); c.clip(); c.set_source_rgb(*HAIR); c.move_to(-130,hy+30); c.curve_to(-70,hy-10,-20,hy-60,120,hy-52); c.line_to(130,hy-160); c.line_to(-140,hy-160); c.close_path(); c.fill(); c.restore()
    c.arc(-66,hy-88,24,0,7); c.set_source_rgb(*YOU if False else hx("7FE0FF")); c.fill(); c.restore()
def leo(c,x,y,s,t,dir=-1,**k):
    hy=-520+math.sin(t*2.6+x)*4-k.get("talk",0)*abs(math.sin(t*13))*7
    person(c,x,y,s,LEO,t,dir,**k); c.save(); c.translate(x,y); c.scale(s*dir,s); c.set_source_rgb(*hx("1D4E57")); c.move_to(-104,hy-20)
    for a,b in((-110,-95),(-70,-84),(-60,-140),(-22,-100),(6,-152),(34,-100),(76,-128),(84,-70),(100,-28)): c.line_to(a,hy+b)
    c.curve_to(50,hy-62,-50,hy-62,-104,hy-20); c.fill(); c.restore()
def worker(c,x,y,s,t,dir=1,col=hx("D9CCFF"),**k):
    person(c,x,y,s,col,t,dir,**k); hy=-520+math.sin(t*2.6+x)*4-k.get("talk",0)*abs(math.sin(t*13))*7
    c.save(); c.translate(x,y); c.scale(s*dir,s); c.arc(0,hy-28,106,math.pi,2*math.pi); c.close_path(); c.set_source_rgb(*ORG); c.fill(); box(c,-120,hy-40,250,22,11,ORG); c.restore()
def crowd(c,xs,y,s,t,cols=("8C93B8","A3A9C9","7C83A8")):
    for i,x in enumerate(xs): person(c,x,y,s,hx(cols[i%3]),t+i,1 if i%2 else -1)
def say(c,s,x,y,u,tail=-1,col=WH,tc=LINE,size=76): bubble(c,s,x,y,back(u/.22),tail,col,tc,size)
def big(c,s,x,y,u,size=170,col=WH,rot=-.04): 
    if u>0: text(c,s,x,y,size,col,"Anton",ol=16,sc=back(u/.22),rot=rot)
class cam:
    def __init__(s,c,z,x=960,y=560): s.c=c;s.a=(z,max(960/z,min(1920-960/z,x)),max(540/z,min(1080-540/z,y)))
    def __enter__(s): z,x,y=s.a; s.c.save(); s.c.translate(960,540); s.c.scale(z,z); s.c.translate(-x,-y)
    def __exit__(s,*a): s.c.restore()
def chapter(c,t,u,n,s,a="6A4BFF",b="26126B"):
    rays(c,a,b,t); big(c,n,960,430,u,110,YOU,0); big(c,s,960,640,u-.15,190,WH,-.03)
def cat(c,x,y,s,col="9AA0B5",sad=0):
    c.save(); c.translate(x,y); c.scale(s,s); K=hx(col); c.set_source_rgb(*K); c.arc(0,-40,46,0,7); c.fill(); c.arc(0,-108,40,0,7); c.fill()
    for d in(-1,1): c.move_to(d*36,-125); c.line_to(d*34,-172); c.line_to(d*6,-142); c.close_path(); c.fill()
    c.set_source_rgb(*LINE)
    for d in(-1,1): c.arc(d*15,-110,5,0,7); c.fill()
    c.set_line_width(4); c.arc(0,-84 if sad else -100,9,(1.1 if sad else .1)*math.pi,(1.9 if sad else .9)*math.pi); c.stroke(); c.restore()
def rain(c,t):
    c.set_source_rgba(.8,.9,1,.35); c.set_line_width(3)
    for k in range(110):
        x=(k*173+t*-160)%2100-60; y=(k*271+t*1500)%1150-40
        if 470<x<1480 and y>310 and y<900: continue
        c.move_to(x,y); c.line_to(x-8,y+38)
    c.stroke()
def screen(c,t,fn):
    c.save(); rr(c,502,142,916,426,14); c.clip(); c.translate(502,142); c.scale(.477,.477); c.translate(0,-60); fn(); c.restore()
def replay(c,t): still(c,"hall",hall); hero(c,700,F,1,t,mood="n",pose="idle"); maya(c,1230,F,.97,t,-1,mood="n")
def countdown(c,u,x=960,y=560,r=120):
    n=3-int(min(2.99,u)); c.arc(x,y,r,0,7); c.set_source_rgb(*LINE); c.fill(); c.set_source_rgb(*YOU); c.set_line_width(20); c.set_line_cap(0); c.arc(x,y,r-14,-math.pi/2,-math.pi/2+2*math.pi*(1-u%1)); c.stroke(); text(c,str(n),x,y+52,150,WH,"Anton",sc=1+.25*max(0,1-(u%1)/.2))
def pic(c,x,y,s,rot,fn,k=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*k,s*k); box(c,-130,-160,260,320,10,WH); c.save(); c.rectangle(-112,-142,224,230); c.clip(); c.set_source_rgb(*hx("CFE3FF")); c.paint(); fn(); c.restore(); c.restore()
WC=("C58BD9","8BB6D9","D9A98B","A2C98B")
def scene(c,i,t):
    s=SG[i]; q=s["id"]; u=t-ST[i]; d=EN[i]-ST[i]; w=s["who"]; k=1 if s["t"]<t<s["t"]+s["d"]-.06 else 0; p=u/d; v=lambda n:k if w==n else 0
    st=lambda n:t-SG[ID[n]]["t"]   # time since line n began
    if q=="o1":
        with cam(c,1.25+.25*p,760+40*p,430):
            still(c,"hall",hall); hero(c,640,F,1.05,t,spin=4,talk=k,mood="sad",pose="shrug"); x=lerp(1800,1180,sm(p)); maya(c,x,F-abs(math.sin(t*9))*14,.97,t,-1,mood="happy",pose="wave" if u>1.2 else "idle")
        if u<1.9: big(c,"4 SECONDS",1290,230,u+.3,150,YOU)
    elif q in("o2","o3","o4"):
        z=1.12 if q!="o3" else lerp(1.2,1.9,sm(u/.35)); fx=960 if q!="o3" else lerp(930,720,sm(u/.35))
        fr=ST[i]+.75 if q=="o3" and u>.75 else t
        with cam(c,z,fx,500 if q!="o3" else 440):
            still(c,"hall",hall); hero(c,700,F,1.05,fr,talk=v("Y"),mood={"o2":"n","o3":"happy","o4":"sad"}[q],pose="idle" if q!="o3" else "ask"); maya(c,1220,F,.97,t,-1,talk=v("M"),mood="happy" if q=="o2" else "n",pose="ask" if q=="o2" else "idle")
            if q=="o2": say(c,"How was your weekend?",1190,205,u,1,size=62)
        if q=="o3": big(c,"YOU TOO?!",1500,300,u-.1,170,RED)
        if q=="o4": big(c,"...",1000,300,u,200,WH,0)
    elif q=="o5":
        with cam(c,lerp(1.9,2.3,p),715,400): still(c,"hall",hall); hero(c,700,F,1.05,t,spin=.2,mood="sad")
        if u>2.6: say(c,"You too.",1530,330,u-2.6,-1,YOU,LINE,130)
    elif q=="o6":
        n=int(min(2.99,u/1.45)); rays(c,("FF9B54","4FC3F7","FF6FA5")[n],("8A3B12","0F4C75","7A1B4B")[n],t)
        if n==0: hero(c,960,1130,1.35,t,mood="happy",pose="ask"); 
        elif n==1: hero(c,960,1130,1.35,t,spin=5,mood="sad",pose="shrug")
        else: maya(c,1200,1130,1.3,t,-1,talk=1,mood="happy"); hero(c,720,1130,1.3,t,mood="happy")
        big(c,("TRY 2","TRY 3","???")[n],330 if n<2 else 960,330 if n<2 else 200,u-n*1.45,170,WH)
    elif q=="o7": rays(c,"6A4BFF","1C0E55",t); hero(c,960,1190,1.55,t,mood="sly",pose="think"); big(c,"?",400,560,u-.3,420,YOU,-.1); big(c,"?",1500,600,u-.6,420,PNK,.1)
    elif q=="o8":
        rays(c,"FF6FA5","5A1550",t); hero(c,430,1130,1.35,t,mood="happy",pose="wave"); maya(c,1560,1130,1.28,t,-1,mood="happy"); big(c,"MAKE YOUR CRUSH",970,300,u,130,WH,-.03); big(c,"LIKE YOU",970,520,u-.25,220,YOU,-.03)
        if u>2.6: big(c,"what really works",970,660,u-2.6,80,WH,0)
    elif q[0]=="b":
        pan=q in("b2","b3","b4"); 
        if q=="b8": 
            with cam(c,1.7,700,430): still(c,"hall",hall); hero(c,700,F,1.05,t,talk=k,mood="sly",pose="think")
            return
        if q=="b7":
            rays(c,"2ED6A1","0B4B4F",t); hero(c,480,1130,1.4,t,mood="happy",pose="think"); big(c,"IMPRESSIVE",1330,400,u-.9,150,WH,0); 
            z=cl((u-1.6)/.25)
            if z: c.set_source_rgb(*RED); c.set_line_width(22); c.set_line_cap(1); c.move_to(1040,350); c.line_to(1040+590*z,350); c.stroke()
            big(c,"INTERESTED",1330,640,u-2.1,180,YOU); return
        with cam(c,1.35 if pan else 1.0+.05*p,{"b2":700,"b3":1250,"b4":700}.get(q,960),640 if pan else 540):
            still(c,"brain",brainroom); rt=(t*.4)%2.2
            screen(c,t,lambda:(replay(c,t),say(c,"YOU TOO!",930,250,rt,-1,RED,WH,110) if rt>.5 else None))
            text(c,"REPLAY",590,195,40,RED,"Anton") if int(t*2)%2 else None
            al=.5+.5*math.sin(t*9)
            if q in("b1","b2","b3","b4"): c.set_source_rgba(1,.1,.2,.16*al); c.paint()
            worker(c,620,980,.72,t,1,talk=v("W"),mood="angry" if q!="b6" else "n",pose="stop" if v("W") else "idle"); worker(c,1290,980,.68,t,-1,hx("BFF0E0"),talk=v("V"),mood="sad",pose="shrug" if v("V") or q=="b4" else "idle")
            worker(c,300+60*math.sin(t*3),985,.6,t,1 if math.cos(t*3)>0 else -1,hx("FFD0E0"),mood="sad"); worker(c,1640+50*math.sin(t*2.6),985,.6,t,-1,hx("CFE0FF"),mood="sad")
            if q=="b4": 
                box(c,1100,640-0,180,130,10,WH); text(c,"BIRTHDAY",1190,690,32,LINE,"Anton"); text(c,"REPLIES",1190,735,32,LINE,"Anton")
        if q=="b6": big(c,"QUESTIONS WE ASKED: 0",960,100,u-.6,84,YOU,0)
    elif q in("c1","c2","c3"):
        with cam(c,1.05 if q!="c3" else 1.5,960 if q!="c3" else 1180,540 if q!="c3" else 440):
            still(c,"cafe",cafe); lean=8*math.sin(t*40)*v("Y")*.4
            hero(c,700+lean,F+20,1.05,t,spin=5 if q=="c2" else 1,talk=v("Y"),mood="happy",pose="ask"); maya(c,1230,F+20,.97,t,-1,talk=v("M"),mood="n",pose="idle" if q!="c3" else "shrug")
            box(c,590,770,760,30,12,hx("B9703F")); box(c,940,800,60,170,6,hx("8A4F2A")); box(c,1130,735,130,36,10,RED); c.arc(1180,728,22,0,7); c.set_source_rgb(*GRN); c.fill()
        if q=="c1": big(c,"TRY 2",330,220,u-.1,150,YOU)
        if q=="c2":
            for n,(a,x,y) in enumerate((("Favorite color?",420,170),("A dog?",1010,130),("Your dad's height?",300,360),("PORTUGAL?!",1480,240))):
                if u>n*1.05: say(c,a,x,y,u-n*1.05,1 if x<700 else -1,(WH,SKY,YOU,RED)[n],LINE if n<3 else WH,(58,64,58,84)[n])
        if q=="c3": say(c,"Is this a quiz?",1050,190,u,1,size=80)
    elif q=="c4":
        rays(c,"5D7BFF","16205C",t); hero(c,480,1130,1.35,t,mood="sad",pose="shrug")
        for n in range(9): a=t*.7+n*.7; text(c,"?",1330+320*math.cos(a),500+230*math.sin(a),150,[YOU,PNK,GRN][n%3],"Anton",ol=10)
        big(c,"WHY?",1330,560,u-2.6,230)
    elif q in("e1","e2","q1","e3"):
        still(c,"lab",lab); win=q=="e3"
        for n,(x,col,num,lab_) in enumerate(((480,"FFB199",9,"MANY QUESTIONS"),(1440,"A9C7FF",2,"FEW QUESTIONS"))):
            up=sm(u/.4)*40 if win and n==0 else 0; dim=win and n==1
            box(c,x-380,210,760,690,30,hx("33457A") if not(win and n==0) else hx("2E8B6B")); text(c,lab_,x,290,62,YOU if n==0 else SKY,"Anton")
            person(c,x-170,880-up*.3,.8,hx(col),t,1,talk=1 if int(t*1.3+n)%2 else 0,mood="happy"); person(c,x+170,880-up*.3,.8,hx("8C93B8"),t+1,-1,mood="happy" if n==0 or not win else "n")
            m=num if q!="e1" else int(num*cl((u-2)/2.5))
            for a in range(m): text(c,"?",x-300+a*75,390,70,WH,"Anton")
        if q=="e2": big(c,"WHO WAS LIKED MORE?",960,150,u,110,WH,0)
        if q=="q1": big(c,"WHO WAS LIKED MORE?",960,150,9,110,WH,0); countdown(c,u)
        if win: big(c,"THESE!",480,160,u-.15,150,GRN)
    elif q=="e4":
        rays(c,"FF7FA8","521338",t); 
        for n in range(4):
            x=300+n*440; box(c,x-120,700,240,22,10,hx("B9703F")); box(c,x-12,720,24,190,4,hx("8A4F2A")); person(c,x-110,905,.62,hx(WC[n]),t+n,1,talk=int(t*1.5+n)%2,mood="happy"); person(c,x+110,905,.62,hx(WC[3-n]),t+n*2,-1,mood="happy")
            if u>4.6+n*.2 and n!=2: 
                e=back((u-4.6-n*.2)/.3); c.save(); c.translate(x,420); c.scale(e,e); box(c,-80,-55,160,110,30,GRN); text(c,"YES",0,26,72,LINE,"Anton"); c.restore()
        big(c,"REAL SPEED DATES",960,200,u-.2,120)
    elif q=="e5":
        rays(c,"FFD23D","C9530E",t); big(c,"FOLLOW-UP",960,480,u-1.3,300,WH); big(c,"QUESTIONS",960,700,u-1.55,180,LINE if False else YOU)
        if u<1.3: big(c,"THE SECRET WORD...",960,560,u,150)
    elif q in("e6","e7"):
        g=q=="e7"; still(c,"lab",lab); c.set_source_rgba(*(GRN if g else RED),.18); c.paint()
        person(c,560,F,1,hx("C58BD9"),t,1,talk=1 if 1.2<u<2.4 else 0,mood="happy" if g or u<2.6 else "n",pose="wave" if u<2.4 else "idle"); person(c,1360,F,1,hx("8BB6D9"),t,-1,talk=1 if u>2.5 else 0,mood="happy",pose="ask" if u>2.4 else "idle")
        big(c,"FOLLOW-UP" if g else "SWITCH",960,115,u,100,GRN if g else RED,0)
        if u>1.1: say(c,"I love climbing!",560,215,u-1.1,-1,size=66)
        if u>2.5: say(c,"Your scariest climb?" if g else "Favorite soup?",1330,215,u-2.5,1,GRN if g else RED,LINE if g else WH,66)
        if not g and u>3.3: c.arc(960,700,70,0,math.pi); c.close_path(); c.set_source_rgb(*WH); c.fill(); box(c,880,690,160,16,8,ORG)
        if g and u>3.2:
            c.move_to(800,800); c.line_to(960,520); c.line_to(1040,650); c.line_to(1080,590); c.line_to(1180,800); c.close_path(); c.set_source_rgb(*hx("C9D6F2")); c.fill()
    elif q=="e8": rays(c,"2ED6A1","0B4B4F",t); maya(c,960,1200,1.5,t,-1,mood="happy"); big(c,"\"I HEARD YOU\"",960,260,u-2.0,200,YOU)
    elif q=="e9":
        rays(c,"8A5BFF","2A1470",t); hero(c,960,1130,1.35,t,mood="happy" if u<4 else "sly",pose="shrug" if u<4 else "think")
        for n,(a,x,y,t0) in enumerate((("FUNNY",380,400,1.6),("COOL",1540,400,2.4))): 
            big(c,a,x,y,u-t0,170,WH if u<4 else GREY)
        big(c,"LISTENING",960,230,u-4.0,230,YOU)
        if u>4.6: z=back((u-4.6)/.3); c.save(); c.translate(1500,850); c.scale(z,z); box(c,-230,-60,460,120,24,RED); text(c,"SUBSCRIBE",0,36,92,WH,"Anton"); c.restore()
    elif q in("t1","t2","q2","t3"):
        rays(c,"FF9B54","7A2E12",t); maya(c,400,1110,1.25,t,1,talk=1 if q=="t1" and u>1.4 and k else 0,mood="sad" if q!="t3" else "happy"); big(c,"YOUR TURN",1240,150,9 if q!="t1" else u,120,YOU,0)
        say(c,"My cat had kittens last night!",1240,290,9 if q!="t1" else u-2.4,-1,size=64) if q!="t1" or u>2.4 else None
        if q!="t1":
            for n,(a,t0,y) in enumerate((("A   I'm more of a dog person",.9,500),("B   No way! How many?",2.7,680))):
                uu=9 if q!="t2" else u-t0
                if uu>0:
                    e=back(uu/.25); right=q=="t3" and n==1; c.save(); c.translate(1240,y); z=e*(1+.07*math.sin(u*9)*max(0,1-u) if right else 1); c.scale(z,z); box(c,-470,-70,940,140,34,GRN if right else (GREY if q=="t3" else WH)); text(c,a,-435,22,56,LINE,"Poppins",0); c.restore()
        if q=="q2": countdown(c,u,1240,850,85)
        if q=="t3":
            for n in range(5): cat(c,900+n*170,1000-abs(math.sin(t*6+n))*30*cl(u),.95,("9AA0B5","F2A65A","FFFFFF","6B6E85","E8C39E")[n],n==3)
    elif q[0]=="k" and q in("k1","k2","k3","k4","k5"):
        if q=="k5":
            still(c,"brain",brainroom); screen(c,t,lambda:(still(c,"hall",hall),hero(c,700,F,1,t,mood="happy"),maya(c,1230,F,.97,t,-1,mood="happy")))
            for n,x in enumerate((420,800,1180,1540)): worker(c,x,990,.7,.5,1 if n<2 else -1,(hx("D9CCFF"),hx("FFD0E0"),hx("BFF0E0"),hx("CFE0FF"))[n],talk=v("W") if n==1 else 0,pose="stop" if n==1 else "idle",mood="n")
            big(c,"DON'T MOVE",960,102,u-.1,90,YOU,0); return
        with cam(c,{"k1":1.3,"k2":1.45,"k3":1.45}.get(q,1.08),{"k1":1060,"k2":800,"k3":1120}.get(q,960),470 if q!="k4" else 540):
            still(c,"hall",hall); hero(c,700,F,1.05,t,talk=v("Y"),mood="happy",pose="ask" if q=="k2" else "idle"); maya(c,1230,F,.97,t,-1,talk=v("M"),mood="happy",pose="ask" if v("M") else "idle")
            if q=="k3": pic(c,975,330,1,-.05,lambda:cat(c,0,80,1.35,"6B6E85",1),back(u/.25))
        if q=="k4": big(c,"IT'S WORKING?!",960,190,u-.4,140,GRN)
    elif q=="k6":
        with cam(c,1.0,960,540): still(c,"hall",hall); crowd(c,(90,250,1010,1130),F-10,.8,t); hero(c,1330,F,1.05,t if u<1.4 else ST[i]+1.4,-1,mood="happy" if u<1.0 else "sad"); maya(c,1700,F,.97,t,-1,mood="n"); leo(c,560,F+15,1.08,t,1,talk=v("L"),mood="happy",pose="wave")
        big(c,"HEY!",560,220,u,170,YOU); 
        if u>1.3: big(c,"...",1330,200,u-1.3,200,WH,0)
    elif q=="k7":
        with cam(c,1.15,960,520): still(c,"hall",hall); crowd(c,(120,330,540,1330,1540,1760),F-10,.85,t); hero(c,940,F,1.05,t,spin=.1,mood="sad")
        big(c,"EVERYONE",960,200,u-.3,190,RED)
    elif q=="k8":
        x=18*math.sin(t*45)
        with cam(c,1.06,960+x,540):
            still(c,"brain",brainroom); c.set_source_rgba(1,.05,.1,.25+.2*math.sin(t*14)); c.paint()
            for n,xx in enumerate((400,780,1180,1560)): worker(c,xx+90*math.sin(t*6+n*2),990,.72,t*1.5,1 if math.cos(t*6+n*2)>0 else -1,hx(("D9CCFF","FFD0E0","BFF0E0","CFE0FF")[n]),talk=v("W") if n==1 else 0,mood="sad",pose="shrug")
        big(c,"ERROR",960,420,u,260,RED)
    elif q=="k9":
        with cam(c,1.6,700,430): still(c,"hall",hall); hero(c,700,F,1.05,t,spin=3,talk=k,mood="sad")
        c.save(); c.translate(1480,700); e=back((u-.3)/.3) if u>.3 else .001; c.scale(e,e); box(c,-190,-110,380,260,26,hx("B9703F")); box(c,-60,-150,120,50,16,hx("7A4B2E")); box(c,-190,-10,380,26,0,hx("7A4B2E")); text(c,"BYE",0,110,90,WH,"Anton"); c.restore()
    elif q=="h1":
        if u<2.4: chapter(c,t,u,"MISTAKE NUMBER TWO","HIDING","FF6B6B","5C1220")
        elif u<4.6: still(c,"hall",hall); x=lerp(-150,2050,(u-2.4)/2.2); hero(c,x,F-abs(math.sin(t*12))*22,1,t,spin=4,mood="sad"); big(c,"THE LONG WAY",960,190,u-2.4,120)
        else:
            still(c,"cafe",cafe); sway=math.sin(t*2)*6; hero(c,960,F+10,1.05,t,mood="sad"); 
            for n in range(13): a=-math.pi/2+(n-6)*.24; L=430; c.save(); c.translate(960+sway*.4,840); c.rotate(a); c.move_to(0,0); c.curve_to(L*.4,-70,L*.8,-50,L,0); c.curve_to(L*.8,50,L*.4,70,0,0); c.set_source_rgba(*hx(("2E8B57","3BA86B")[n%2]),1 if abs(n-6)>1 else .0); c.fill(); c.restore()
            box(c,850,820,220,130,20,hx("C96A3B"))
    elif q=="h2":
        rays(c,"4FC3F7","0F3A5C",t)
        for n in range(4): person(c,390+n*380,1010,.95,hx(WC[n]),t+n,1 if n<2 else -1,mood="happy",pose="idle",) if u>1.3+n*.2 else None
        big(c,"4 WOMEN",960,230,u-1.3,190)
    elif q in("h3","h4"):
        still(c,"class",classroom); text(c,"PSYCHOLOGY",960,310,120,hx("CFEBDD"),"Anton")
        for r in range(2):
            for n in range(7): person(c,170+n*265+r*60,1010+r*90,.62,hx(("8C93B8","A3A9C9","7C83A8")[(n+r)%3]),t+n+r,1 if n<3 else -1)
        for n in range(4):
            x=520+n*300; seen=[0,5,10,15][n]; on=q=="h3" or n>0; 
            if on: person(c,x,860,.66,hx(WC[n]),t+n,1 if n<2 else -1,mood="n")
            if q=="h4":
                t0=[4.4,.3,1.6,2.9][n]
                if u>t0: big(c,f"{seen}x",x,410 if on else 640,u-t0,120,YOU if n else RED,0)
    elif q in("h5","h6"):
        still(c,"lab",lab); big(c,"HOW MUCH STUDENTS LIKED HER",960,130,9 if q=="h6" else u,84,WH,0); vals=(3.62,3.88,4.25,4.38); g=1 if q=="h6" else sm((u-2.6)/1.8)
        for n,vv in enumerate(vals):
            x=420+n*360; h=vv/7*760*g; box(c,x-95,860-h,190,h,14,hx(WC[n])); text(c,f"{vv:.2f}",x,860-h-20,74,WH,"Anton",a=cl((g-.8)*5)); text(c,f"{(0,5,10,15)[n]} visits",x,925,44,WH)
        text(c,"rating out of 7",1700,215,36,hx("A9B6DD")); 
        if q=="h6" and u<2.4: big(c,"\"WHO IS SHE?\"",960,330,u-.2,130,YOU)
    elif q=="h7": rays(c,"FFB347","8A3B12",t); big(c,"MERE EXPOSURE",960,250,u-.7,190); [maya(c,340+n*620,1090,.7+n*.28,t,-1,mood="n" if n<2 else "happy") for n in range(3)]
    elif q=="h8":
        still(c,"street",street); left=u<1.6
        maya(c,1350,F+20,.97,t,1,mood="n" if not left else "happy")
        if left: hero(c,700,F+20,1.05,t,mood="happy",pose="wave"); big(c,"DON'T HIDE",960,190,u,140,GRN)
        else: hero(c,1080-60*sm((u-1.6)),F+20,1.05,t,mood="sly"); box(c,880,560,150,400,30,hx("20264A")); big(c,"NEVER FOLLOW",960,190,u-1.6,150,RED)
    elif q=="h9":
        n=int(min(2.99,max(0,u-1.7)/1.2)); still(c,("cafe","street","hall")[n],(cafe,street,hall)[n]); 
        if n==1: shelter(c)
        hero(c,700,F+(20 if n==1 else 0),1.05,t,mood="happy",pose="wave" if n==2 else "idle"); maya(c,1230,F+(20 if n==1 else 0),.97,t,-1,mood="happy",pose="wave" if n==2 else "idle")
        big(c,("SAME CLUB","SAME BUS STOP","SAME HELLO")[n] if u>1.7 else "NORMAL LIFE",960,190,u-(1.7+n*1.2) if u>1.7 else u,140,YOU)
    elif q in("g1","g2","g3"):
        for n in(0,1):
            c.save(); c.rectangle(n*960,0,960,H); c.clip(); g=C.LinearGradient(0,0,0,H); a,b=(("3A3F75","171A3A"),("FFC1CF","E0708F"))[n]; g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint()
            (hero(c,480,1130,1.3,t,spin=4,talk=0,mood="sad",pose="think") if n==0 else maya(c,1440,1130,1.25,t,-1,mood="happy",pose="think")); c.restore()
        box(c,954,0,12,H,0,LINE)
        if q!="g1": say(c,"She thinks I'm weird.",480,190,9 if q=="g3" else u,-1,size=70)
        if q=="g3": say(c,"He asked about my cat!",1440,190,u,1,size=70)
    elif q=="g4":
        still(c,"lab",lab); big(c,"HOW MUCH DO THEY LIKE ME?",960,140,u,92,WH,0)
        for n,(lb,h,t0,col) in enumerate((("what people guess",300,2.6,RED),("what is true",480,5.6,GRN))):
            g=back((u-t0)/.5) if u>t0 else 0; x=720+n*480; box(c,x-130,860-h*g,260,h*g+2,18,col); text(c,lb,x,925,46,WH)
        text(c,"(drawing, not exact numbers)",1620,230,30,hx("A9B6DD")); 
        if u>6: big(c,"TOO LOW",330,500,u-6,130,YOU)
    elif q=="g5":
        rays(c,"6A4BFF","1C0E55",t); big(c,"THE LIKING GAP",960,330,u-.6,220,YOU)
        for n,a in enumerate(("SEP","OCT","NOV","DEC","JAN","FEB")):
            if u>2.7+n*.28: box(c,330+n*220,560,180,190,20,WH); box(c,330+n*220,560,180,55,20,RED); text(c,a,420+n*220,700,76,LINE,"Anton")
        if u>2.7: text(c,"for months",960,860,64,WH)
    elif q in("g6","g7"):
        still(c,"brain",brainroom); screen(c,t,lambda:(still(c,"hall",hall),hero(c,960,F,1.2,t,mood="sad")))
        for n,(x,cc) in enumerate(((420,"D9CCFF"),(960,"FFD0E0"),(1500,"BFF0E0"))): worker(c,x,990,.76,t,1 if n<2 else -1,hx(cc),talk=(1 if q=="g6" and 1<u<3.6 else 0) if q=="g6" else (v("W") if n==1 else 0),mood="angry" if q=="g6" else "n",pose="stop" if q=="g6" else "shrug")
        if q=="g6":
            for n,(a,x,y) in enumerate((("WEIRD!",400,430),("TOO MUCH SOUP!",980,680),("AWKWARD!",1530,430))):
                if 1+n*.7<u<4.4: say(c,a,x,y,u-1-n*.7,-1,RED,WH,64)
    elif q=="m1":
        with cam(c,1.12,960,520): still(c,"hall",hall); hero(c,1230,F,1.05,t,-1,mood="n"); leo(c,720,F,1.08,t,1,talk=k,mood="sly",pose="ask")
        big(c,"IGNORE HER",960,180,u-.4,150,RED)
    elif q in("m2","m3"):
        still(c,"lab",lab); big(c,"PLAYING HARD TO GET",960,170,9 if q=="m3" else u,130,YOU,0)
        for n in range(6):
            t0=3.6+n*.35; x=310+n*260; uu=9 if q=="m3" else u-t0
            if uu>0:
                e=back(uu/.25); c.save(); c.translate(x,560); c.scale(e,e); box(c,-110,-150,220,300,26,WH); text(c,str(n+1),0,-30,130,LINE,"Anton")
                if q=="m3" and n<5 and u>.2+n*.25: c.set_source_rgb(*RED); c.set_line_width(22); c.set_line_cap(1); c.move_to(-45,40);c.line_to(45,120);c.move_to(45,40);c.line_to(-45,120);c.stroke()
                if q=="m3" and n==5: text(c,"?",0,120,110,VIO,"Anton")
                c.restore()
        if q=="m2" and u>3: text(c,"1973",960,300,80,WH,"Anton")
        if q=="m3": big(c,"DIDN'T WORK",960,870,u-2,150,RED)
    elif q=="m4":
        rays(c,"2ED6A1","0B4B4F",t); person(c,960,1010,1.1,hx("C58BD9"),t,1 if u>2.6 else -1,mood="n" if u<3.6 else "happy",pose="stop" if u<3.4 else "ask")
        for n in range(3): person(c,170+n*200,1000,.75,hx("8C93B8"),t+n,1,mood="sad" if u>2.8 else "n")
        hero(c,1520,1010,1.05,t,-1,mood="happy" if u>3.6 else "n")
        big(c,"PICKY",330,300,u-3.0,150,RED); big(c,"WARM",1520,280,u-4.2,170,YOU)
    elif q=="m5":
        rays(c,"FF7FA8","521338",t); hero(c,640,1130,1.3,t,mood="happy",pose="ask"); maya(c,1300,1130,1.25,t,-1,mood="happy"); big(c,"IT'S ABOUT THEM",960,220,u-2.2,170)
    elif q in("m6","m7"):
        with cam(c,1.4,760 if q=="m6" else 960,450): still(c,"hall",hall); leo(c,720,F,1.08,t,1,talk=v("L"),mood="n",pose="shrug" if q=="m6" else "think"); hero(c,1230,F,1.05,t,-1,mood="sly")
        if q=="m7": big(c,"SHOCKING.",960,165,u-.3,140,YOU)
    elif q in("r1","r2","r5","r6","r7","z3","z4","z5","z6","z8","z9","z10"):
        z,fx={"r5":(1.3,1080),"r6":(1.45,860),"r7":(1.4,1080),"z3":(1.35,860),"z4":(1.45,1130),"z5":(1.45,820),"z6":(1.5+.2*p,1120),"z8":(1.05,960),"z9":(1.4,830),"z10":(1.15+.1*p,860)}.get(q,(1.05,960))
        with cam(c,z,fx,520 if z<1.2 else 500):
            still(c,"street",street); shelter(c); bus=q in("z8","z9","z10")
            if bus:
                bx=lerp(2700,1480,sm(u/1.2)) if q=="z8" else 1480
                if q=="z10": bx=1480+max(0,u-.2)**2*500
                box(c,bx,440,900,440,40,hx("FFB020")); [box(c,bx+60+n*200,500,160,140,14,hx("CDEBFF")) for n in range(4)]; box(c,bx,740,900,26,0,hx("C97B0E"))
                for wx in(180,700): c.arc(bx+wx,880,62,0,7); c.set_source_rgb(*LINE); c.fill(); c.arc(bx+wx,880,26,0,7); c.set_source_rgb(*GREY); c.fill()
            mx=1200; mm="happy" if q not in("r1","r2") else "n"
            if q!="z10": maya(c,mx+(120*sm(u/1.4) if q=="z8" else 120 if q=="z9" else 0),F+20,.97,t,-1 ,talk=v("M"),mood=mm,pose="wave" if q in("z8","z9") else "ask" if q=="r5" else "idle")
            hero(c,760,F+20,1.05,t,spin=3 if q in("r1","z3") else 1,talk=v("Y"),mood={"r1":"sad","r2":"n","r6":"sad","z3":"n","z4":"sad","z5":"sly"}.get(q,"happy"),pose={"z3":"ask","r6":"shrug","z8":"wave","z9":"wave","z10":"wave"}.get(q,"idle"))
            rain(c,t)
        if q=="r1": big(c,"LAST TRY",360,200,u-.1,150,YOU)
        if q=="r2": big(c,"ASKED: 27",430,210,u-.4,110,GRN,0); big(c,"SHARED: 0",1480,210,u-2.2,110,RED,0)
        if q=="z4": say(c,"Is this a quiz?",960,180,u,1,size=80)
        if q=="z6":
            for n in range(14): a=n*.45; r=u*420; e=max(0,1-u/1.4); c.save(); c.translate(960+math.cos(a)*r*1.6,430+math.sin(a)*r); c.scale(38*e+.01,38*e+.01); c.move_to(0,.35); c.curve_to(-1.1,-.35,-.55,-1.05,0,-.45); c.curve_to(.55,-1.05,1.1,-.35,0,.35); c.restore(); c.set_source_rgb(*PNK); c.fill()
            big(c,"YES",960,230,u-.35,240,GRN)
        if q=="z9": big(c,"YOU TOO!",1330,185,u,160,GRN)
        if q=="z10": text(c,"THE END",1130,190,120,WH,"Anton",ol=12,a=cl((u-1)/.4))
    elif q in("r3","r4"):
        still(c,"lab",lab)
        for n,(x,a,col) in enumerate(((480,"SMALL TALK",SKY),(1440,"SLOWLY MORE PERSONAL",YOU))):
            cl_=sm((u-.4)/2)*70 if q=="r4" and n else 0; box(c,x-400,200,800,700,30,hx("33457A") if not cl_ else hx("2E6B7B")); text(c,a,x,285,60,col,"Anton"); person(c,x-200+cl_,880,.7,hx(WC[n]),t,1,talk=int(t*1.2)%2,mood="n" if n==0 else "happy"); person(c,x+200-cl_,880,.7,hx(WC[3-n]),t+2,-1,talk=1-int(t*1.2)%2,mood="n" if n==0 else "happy")
        if q=="r3": big(c,"45 MINUTES",960,140,u-2.2,110,WH,0); say(c,"Nice weather.",480,360,u-4.6,-1,size=54) if u>4.6 else None; say(c,"What makes you proud?",1440,360,u-7,-1,YOU,LINE,54) if u>7 else None
        else: big(c,"CLOSER",1440,150,u-.8,130,GRN); big(c,"SLOWLY",620,560,u-2.6,190); big(c,"TAKE TURNS",1230,720,u-3.6,190,YOU)
    elif q=="r8": rays(c,"FFB347","A03A5C",t); hero(c,700,1215,1.25,t,mood="happy"); maya(c,1230,1215,1.2,t,-1,mood="happy"); big(c,"BE CURIOUS",960,190,u-2.4,150); big(c,"+ A BIT HONEST",960,340,u-3.6,130,YOU)
    elif q=="z1": plain(c,hx("17162B")); spiral(c,960,560,t*.4,.22,R=1900); hero(c,960,1160,1.45,t,mood="n"); big(c,"THE TRUTH",960,210,u-.3,190,WH,0)
    elif q=="z2": rays(c,"4FC3F7","123B66",t); hero(c,500,1130,1.3,t,mood="happy" if u<3.4 else "n",pose="wave" if u>4.6 else "idle"); big(c,"A FAIR CHANCE",1270,400,u-1.0,150); big(c,"NO MEANS NO",1270,600,u-3.3,150,YOU); big(c,"STAY KIND",1270,790,u-5.1,150,GRN)
    elif q=="z7":
        still(c,"brain",brainroom); screen(c,t,lambda:(rays(c,"FF7FA8","521338",t),text(c,"YES!",960,640,460,WH,"Anton")))
        for n,xx in enumerate((400,780,1180,1560)): worker(c,xx,990-abs(math.sin(t*8+n))*90,.72,t,1 if n<2 else -1,hx(("D9CCFF","FFD0E0","BFF0E0","CFE0FF")[n]),talk=1,mood="happy",pose="shrug" if n%2 else "wave")
        for n in range(60): box(c,(n*197)%W,(n*331+t*500)%H,18,26,4,[RED,GRN,YOU,SKY,PNK][n%5])
    elif q=="x1":
        rays(c,"6A4BFF","1C0E55",t); hero(c,430,1130,1.4,t,mood="happy" if u<5 else "sly",pose="wave" if u<2.6 else "think")
        big(c,"SUBSCRIBE",1310 if u<2.7 else 700,300 if u<2.7 else 170,u-.05,190 if u<2.7 else 120,YOU)
        if u>2.7:
            e=back((u-2.7)/.3); c.save(); c.translate(1350,520); c.scale(e,e); box(c,-430,-250,860,500,30,LINE); box(c,-412,-232,824,464,20,hx("2E8B6B")); text(c,"WORST STUDENTS",0,-60,105,WH,"Anton"); text(c,"= RICHEST?",0,90,150,YOU,"Anton"); c.restore(); text(c,"next video",1350,850,56,WH)
    else: raise Exception(q)
KEY={"follow-up":YOU,"listening":YOU,"interested":YOU,"slowly":YOU,"no":RED,"yes":GRN,"kind":GRN}
VC={"N":WH,"Y":YOU,"M":hx("FFB3C1"),"L":hx("7FE3D5"),"W":hx("D9CCFF"),"V":hx("BFF0E0")}
CAP=[]
for s in SG:
    if not s["who"]: continue
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(" ".join(cur+[w]))>40 or (cur[-1][-1] in ".?!" and len(" ".join(cur))>14)): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur)
    if len(g)>1 and len(g[-1])==1 and len(" ".join(g[-2]+g[-1]))<46: q_=g.pop(); g[-1]+=q_
    wt=[sum(len(w)+1.3+(4*w.count(".")+4*w.count("?")+4*w.count("!")+2*w.count(",")) +(14 if w.strip(",.") in("1973","1997") else 0) for w in x) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
def draw(t):
    f=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(f); i=max(k for k in range(len(ST)) if t>=ST[k]); c.save(); scene(c,i,t); c.restore()
    for a,b,x,wh in CAP:
        if a-.03<=t<b+.02:
            s=" ".join(x); c.select_font_face("Poppins",0,1); c.set_font_size(54); w=c.text_extents(s)[4]; box(c,960-w/2-28,990,w+56,78,20,LINE,.82); text(c,s,960,1047,54,VC[wh]); break
    a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4); return cv2.cvtColor(a,cv2.COLOR_BGRA2RGB)
if __name__=="__main__":
    if sys.argv[1]=="stills":
        a,b=int(sys.argv[2]),int(sys.argv[3]); im=[]
        for k in range(a,min(b,len(SG))):
            im.append(cv2.resize(draw(ST[k]+(EN[k]-ST[k])*float(sys.argv[4])),(480,270),interpolation=cv2.INTER_AREA))
        while len(im)%4: im.append(np.zeros_like(im[0]))
        cv2.imwrite(sys.argv[5],cv2.cvtColor(np.vstack([np.hstack(im[k:k+4]) for k in range(0,len(im),4)]),cv2.COLOR_RGB2BGR))
    else:
        n0,n1,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 21 -preset veryfast -pix_fmt yuv420p -threads 1 {out}.part.mp4".split(),stdin=subprocess.PIPE)
        for n in range(n0,n1): p.stdin.write(draw(n/FPS).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename(out+".part.mp4",out)
