# Short 6: the last hangout (Mollenhorst 2009; Liu et al. 2022). Run in a work folder with voice.wav + tl.json:  python3 short6.py stills [times] | audio | render
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); R=HERE+"/../.."; argv=sys.argv
_f=__file__; __file__=R+"/scripts/005/short5.py"; exec(open(__file__).read().split("def back_wall(")[0]); __file__=_f; HERE=os.path.dirname(os.path.abspath(_f))
NIC=hx("F0565B"); CURL=hx("3A1C2E"); MINT=hx("A6F0D0"); ICE=hx("7DF3FF")
def nico(c,x,y,s,t,dir=1,talk=0,**k):   # the friend: red, big curls, cream headband
    hy=HY(x,t,talk); c.save(); c.translate(x,y); c.scale(s*dir,s)
    for n in range(9): a=math.pi*(.93+n*.135); circ(c,-6+112*math.cos(a),hy-18+100*math.sin(a),44,CURL)
    c.restore(); person(c,x,y,s,NIC,t,dir,talk=talk,**k); c.save(); c.translate(x,y); c.scale(s*dir,s)
    c.save(); c.arc(0,hy,107,0,7); c.clip(); c.new_path(); c.rectangle(-120,hy-120,240,66); c.set_source_rgb(*CURL); c.fill(); c.rectangle(-120,hy-66,240,28); c.set_source_rgb(*hx("FFF1CF")); c.fill(); c.restore()
    for n in range(6): circ(c,-84+n*34,hy-84-16*math.sin(math.pi*n/5),30,CURL)
    c.restore()
def radio(c,x,y,s,rot=0,led=1,col=GRN,wave=0,t=0,dust=0):   # walkie-talkie
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    box(c,-46,-190,24,110,10,LINE); box(c,-39,-183,10,100,5,GREY); box(c,14,-104,34,26,8,LINE)
    box(c,-64,-92,128,212,24,LINE); box(c,-54,-82,108,192,16,col); box(c,-54,-82,34,192,16,tuple(min(1,v*1.18) for v in col))
    box(c,-40,-66,80,44,8,LINE); circ(c,24,-44,10,RED if led else hx("4A2530")); led and circ(c,24,-44,18,(1,.5,.5),0) if 0 else None
    for n in range(4): box(c,-38,-6+n*18,76,9,4,LINE,.75)
    circ(c,0,86,15,YOU,5)
    if dust: box(c,-60,-96,120,26,12,hx("D9D3E6"),.85*dust); circ(c,-20,-92,16*dust+.1,hx("D9D3E6")); circ(c,28,-94,12*dust+.1,hx("D9D3E6"))
    if wave:
        for n in range(3): z=(t*2+n/3)%1; c.new_path(); c.arc(-34,-190,30+z*110,-2.6,-.5); c.set_source_rgba(1,1,1,1-z); c.set_line_width(12); c.stroke()
    c.restore()
def cam(c,x,y,z): c.translate(540,900); c.scale(z,z); c.translate(-x,-y)
def ell(c,x,y,a,b,col): c.save(); c.translate(x,y); c.scale(1,b/a); circ(c,0,0,a,col); c.restore()
def hill(c,t,day=0):
    g=C.LinearGradient(0,-200,0,1300)
    for o,k in(((0,"2A2466"),(.5,"8E4AA0"),(.8,"FF7F8E"),(1,"FFC58A")) if not day else ((0,"4FB6F2"),(.6,"BDEBFF"),(1,"FFF3C9"))): g.add_color_stop_rgb(o,*hx(k))
    c.set_source(g); c.paint(); sy=1010 if not day else 640
    r=C.RadialGradient(620,sy,60,620,sy,520); r.add_color_stop_rgba(0,1,.95,.7,.8); r.add_color_stop_rgba(1,1,.8,.5,0); c.set_source(r); c.paint(); circ(c,620,sy,120,hx("FFF0B8"))
    for n,(x,y,s) in enumerate(((160,520,1),(820,420,.8),(520,300,.6))): 
        X=(x+t*16+200)%1500-200
        for a,b,q in((-70,8,44),(0,-14,62),(72,6,46)): ell(c,X+a*s,y+b*s,q*1.5*s,q*.62*s,hx("C77BB6") if not day else WH)
    f1,f2,f3=("6B3C86","4A2C6E","2E6B5E") if not day else ("9BD3A0","6BBF7C","4DAA5E")
    ell(c,200,1330,620,300,hx(f1)); ell(c,950,1360,560,260,hx(f1))
    for n in range(9):   # the little town below
        x=40+n*125; h=60+(n*37)%70; y=1190; box(c,x,y-h,92,h+160,3,hx(f2)); poly(c,[(x-10,y-h),(x+46,y-h-46),(x+102,y-h)],hx(f2)); 
        for m in(16,54): box(c,x+m,y-h+20,22,24,2,hx("FFE27A") if not day else WH)
    ell(c,540,1940,1150,640,hx(f3)); ell(c,540,1975,1150,640,tuple(v*.88 for v in hx(f3)))
    c.save(); c.translate(985,1385); box(c,-24,-420,48,440,14,hx("3B2342") if not day else hx("8A5A3A")); lf=hx("23564F") if not day else hx("3E9A55")
    for a,b,q in((-90,-440,110),(70,-470,120),(-20,-560,130)): circ(c,a,b,q,lf)
    c.restore()
def walk(t): return -abs(math.sin(t*8))*16
def timer(c,left,x=540,y=430,s=1,t=0,dead=0):
    c.save(); c.translate(x,y); c.scale(s,s); w=690; box(c,-w/2-14,-140,w+28,236,44,LINE); box(c,-w/2,-126,w,208,34,hx("2B0A16")); 
    a=1 if not dead else .35+.65*(int(t*5)%2); n=max(0,left); text(c,f"0:0{int(n)}.{int(n*10)%10}",0,62,205,hx("FF4B55"),"Anton",a=a); c.restore()
def phone(c,x,y,w,h,name="NICO"):
    box(c,x-20,y-20,w+40,h+40,64,LINE); box(c,x,y,w,h,46,hx("F3F0FA")); box(c,x,y,w,120,46,hx("5B49C9")); box(c,x,y+60,w,60,0,hx("5B49C9")); circ(c,x+75,y+62,38,NIC); [circ(c,x+75+a,y+62+b,17,CURL) for a,b in((-26,-20),(-9,-33),(10,-33),(27,-20))]; [circ(c,x+75+a,y+66,5,LINE) for a in(-10,12)]; text(c,name,x+130,y+82,58,WH,"Anton",anchor=0)
def msg(c,s,x,y,u,me,size=60,bw=None):   # x = outer edge of the bubble
    if u<=0: return
    c.select_font_face("Poppins",0,1); c.set_font_size(size); ls=s.split("|"); w=max(c.text_extents(l)[4] for l in ls)+64; h=size*1.25*len(ls)+44; k=back(u/.2)
    c.save(); c.translate(x,y+h); c.scale(k,k); X=-w if me else 0; col=YOU if me else WH
    box(c,X-6,-h-6,w+12,h+12,40,LINE); box(c,X,-h,w,h,34,col)
    for n,l in enumerate(ls): text(c,l,X+32,-h+22+size*(.95+1.25*n),size,LINE,anchor=0)
    c.restore()
def dots(c,x,y,t,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-6,-6,232,122,52,LINE); box(c,0,0,220,110,46,WH); [circ(c,56+n*54,55-18*max(0,math.sin(t*9-n*.9)),17,GREY) for n in range(3)]; c.restore()
def web(c,x,y,s,k):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgba(1,1,1,.75*k); c.set_line_width(4); A=[0,.4,.8,1.2,1.57]
    for a in A: c.move_to(0,0); c.line_to(230*k*math.cos(a),230*k*math.sin(a)); c.stroke()
    for r in(70,130,190):
        for a,b in zip(A,A[1:]): m=(a+b)/2; c.move_to(r*k*math.cos(a),r*k*math.sin(a)); c.curve_to(r*k*.88*math.cos(m),r*k*.88*math.sin(m),r*k*.88*math.cos(m),r*k*.88*math.sin(m),r*k*math.cos(b),r*k*math.sin(b)); c.stroke()
    c.restore()
D0,D1=at("d"),at("e")
MS=[("d2","Next week?",1,"WEEK 1"),("d3","Soon!",0,"WEEK 2"),("d4","Soon?",1,"YEAR 2"),("d5","Soon.",0,"YEAR 5")]
def bedroom(c,t,k):   # k: 0..1, seven years pass
    P=[("2F8F8B","1C5B66"),("3C6FB0","23407F"),("5A4A9C","33286B")]; z=min(1.999,k*2); a,b=P[int(z)],P[int(z)+1]; f=sm(z-int(z)); mix=lambda p,q:tuple(lerp(u,v,f) for u,v in zip(hx(p),hx(q)))
    g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*mix(a[0],b[0])); g.add_color_stop_rgb(1,*mix(a[1],b[1])); c.set_source(g); c.paint()
    for n in range(9): 
        for m in range(8): circ(c,60+n*130+(m%2)*65,120+m*170,7,(1,1,1)); 
    c.set_source_rgba(*mix(a[0],b[0]),.72); c.paint()
    box(c,-10,1400,1100,600,0,hx("5B3A56")); box(c,-10,1386,1100,18,0,LINE)
def kids(c,x,y): pass
def shelf(c,x,y,t,k,led=1,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-190,0,380,30,8,LINE); box(c,-182,6,364,16,5,WOOD)
    for n,(w,h,cc) in enumerate(((34,130,PNK),(28,150,SKY),(38,120,VIO))): box(c,-170+n*42,-h,w,h,5,LINE); box(c,-166+n*42,-h+5,w-8,h-8,3,cc)
    radio(c,70,-116,.95,0,led and int(t*3)%2==0,dust=cl(k*1.4-.3)); c.restore()
def face(c,x,y,r,n,a=1):
    cc=(LEO,MAYA,KIM,BO,hx("7FD08A"),TEA,NIC,ORG,SKY)[n*5%9]; hc=(CURL,hx("7A3E1D"),hx("2B2350"),hx("E8C15A"),hx("1D4E57"))[n*3%5]
    if a>0:
        c.save(); c.translate(x,y); c.scale(a,a); circ(c,0,0,r,cc,7); c.save(); c.arc(0,0,r-3,0,7); c.clip(); c.new_path(); c.rectangle(-r,-r,2*r,r*(.55+.12*(n%3))); c.set_source_rgb(*hc); c.fill(); c.restore(); [circ(c,m*r*.32,r*.08,r*.1,LINE) for m in(-1,1)]; c.new_path(); c.arc(0,r*.25,r*.3,.15*math.pi,.85*math.pi); c.set_source_rgb(*LINE); c.set_line_width(6); c.stroke(); c.restore()
GONE=[1,2,4,5,8,9,11,14,15,17,20,22,23]   # 13 of 25 leave, 12 of 25 stay = 48%
def grid(c,t,u,lost):
    for n in range(25):
        x,y=196+(n%5)*172,600+(n//5)*172; z=back((u-.1-n*.03)/.2) if u>.1+n*.03 else 0
        if n in GONE and lost is not None:
            v=cl((lost-GONE.index(n)*.07)/.25)
            if v>0: c.new_path(); c.set_dash([14,12]); c.arc(x,y,66,0,7); c.set_source_rgba(1,1,1,.55*v); c.set_line_width(6); c.stroke(); c.set_dash([])
            if v<1: face(c,x,y-60*v,68,n,1-v)
        elif z>0: face(c,x,y,68,n,z)
def env(c,x,y,s,rot):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-100,-66,200,132,14,LINE); box(c,-91,-57,182,114,8,WH); c.set_source_rgb(*LINE); c.set_line_width(8); c.set_line_join(1); c.move_to(-88,-52); c.line_to(0,16); c.line_to(88,-52); c.stroke(); circ(c,0,14,20,RED); c.restore()
def heart(c,x,y,s,col,ol=8):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(0,62); c.curve_to(-120,-10,-62,-96,0,-38); c.curve_to(62,-96,120,-10,0,62); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(ol); c.set_line_join(1); c.stroke(); c.restore()
def scene(c,i,t):
    global ND
    ND=lambda x,t:0
    q=SG[i]["id"]; u=t-ST[i]; d=EN[i]-ST[i]; s=SG[i]; k=1 if s["t"]<t<s["t"]+s["d"]-.06 else 0; v=lambda w:k if s["who"]==w else 0; hit=max(0,1-t/.25)
    if q in("a","b","c"):
        E=at("d")-.75; left=(E-t); g=at("c")
        z=1.32-.10*sm(t/2.5) if q=="a" else lerp(1.22,1.0,sm(u/.6)) if q=="b" else 1.0
        c.save(); cam(c,540+16*math.sin(t*70)*hit,lerp(1000,900,cl((1.32-z)/.32)),z); hill(c,t)
        n0=at("b")+.55
        if t<n0: nico(c,770,1440,1.12,t,-1,mood="happy",talk=v("K"),pose="wave" if q=="b" or u>1.3 else "hand")
        else:
            w=t-n0; p=cl(w/(E-n0)); X=lerp(770,905,sm(p*1.5)); sc=lerp(1.12,.34,p**.7); Y=lerp(1440,1340,p**.7); fade=1
            nico(c,X,Y+walk(t)*sc,sc,t,1,mood="happy",talk=v("K"),pose="idle" if p>.12 else "wave")
        if q!="c": hero(c,335,1470,1.2,t,1,mood="happy",pose="ask" if q=="a" else "wave",spin=1); 
        else: hero(c,330,1470,1.2,t,1,mood="sad",pose="wave",talk=v("Y"),spin=3)
        if q!="b": w_=math.sin(t*7)*10; yy=1470+1.2*(-385+w_ if q=="a" else -560); radio(c,335+1.2*178 if q=="a" else 330+1.2*(150+w_*3),yy-40,.95,.12+.1*math.sin(t*7),int(t*4)%2,wave=q=="c",t=t)
        else: radio(c,215,1440,.8,-.5,int(t*4)%2)
        if t<1.6: tag(c,"You",325,1175,YOU)
        if t>=E: c.identity_matrix(); c.set_source_rgba(.05,.02,.10,.55*sm((t-E)/.2)); c.paint()
        c.restore()
        text(c,"LAST HANGOUT",540,250,165,WH,"Anton",ol=20,sc=1+.12*hit,rot=0); timer(c,left,540,440,.86*(1+.12*hit+(.08*max(0,1-(t-E)/.3) if t>=E else 0)),t=t,dead=t>=E)
        if q=="b": bubble(c,"SEE YOU TOMORROW!",640,612,back(u/.18),1,WH,LINE,84)
    elif q in("d","d2","d3","d4","d5"):
        n=("d","d2","d3","d4","d5").index(q); kk=(0,.1,.3,.6,1)[n]; pk=(0,0,.1,.3,.6)[n]; f=lerp(pk,kk,sm(u/.4)); bedroom(c,t,f)
        shelf(c,250,620,t,f); web(c,70,412,1,cl(f*1.5-.35)) if f>.25 else None
        h=lerp(.92,1.3,f); hero(c,225,1500,h,t,1,mood=("happy","n","nerv","sad","sad")[n] if q!="d" else "happy",pose="idle" if n in(0,2,4) else "ask",talk=v("Y"),spin=(1,1,1,.7,.4)[n])
        phone(c,470,440,540,900)
        if q=="d": text(c,"TOMORROW...",540,250,170,WH,"Anton",ol=18,sc=back(u/.2)); msg(c,"can't today!|busy :(",500,590,u-.75,0,56)
        else:
            ys=(800,925,1050,1175); msg(c,"can't today!|busy :(",500,590,9,0,56)
            for m,(a,tx,me,lb) in enumerate(MS):
                if m<=n-1: msg(c,tx,985 if me else 500,ys[m]+(0 if m else 0),t-ST[ID[a]]+.02,me,62)
            lb=MS[n-1][3]; text(c,lb,540,260,210,(WH,WH,YOU,hx("FF9B9B"))[n-1],"Anton",ol=20,sc=back(u/.16),rot=(-.03,.03)[n%2])
    elif q=="e":
        grad(c,"3B3178","15102F"); c.save(); cam(c,540,900,1+.10*sm(u/d)); box(c,-100,1310,1300,60,0,LINE); box(c,-100,1322,1300,36,0,WOOD); box(c,-100,1370,1300,900,0,hx("241C4E"))
        radio(c,540,1085,1.85,.0,1 if u<.9 and int(t*8)%3 else 0,dust=1); web(c,-60,-10,2.3,1)
        sy=lerp(-50,760,sm(u/1.2)); c.set_source_rgba(1,1,1,.8); c.set_line_width(5); c.move_to(880,-300); c.line_to(880,sy); c.stroke()
        for m in(-1,1):
            for r in range(3): c.move_to(880,sy+20); c.curve_to(880+m*50,sy-20+r*20,880+m*70,sy+r*22,880+m*(72+6*math.sin(t*9+r)),sy+48+r*18); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
        circ(c,880,sy+24,38,LINE); [circ(c,880+m*13,sy+20,10,WH) for m in(-1,1)]; [circ(c,880+m*13-3,sy+22,4,LINE) for m in(-1,1)]; c.restore()
        big(c,"7 YEARS",540,300,u,230,YOU,-.02); big(c,"0 FIGHTS",540,520,u-.72,190,WH,.02)
        if u>1.35: bubble(c,"SOON",540,700,back((u-1.35)/.2),-1,NIC,WH,110)
    elif q in("f1","f2"):
        grad(c,"13806F","07423F"); r=SG[ID["f1"]]; w=t-ST[ID["f1"]]; two_=.62*r["d"]
        grid(c,t,w,None if q=="f1" else u-.25)
        if q=="f1":
            text(c,"604 PEOPLE",540,290,190,WH,"Anton",ol=18,sc=back(u/.2)); text(c,"Mollenhorst, 2009 · personal networks",540,370,40,MINT)
            if u>two_: text(c,"ASKED TWICE",540,1450-2,96,YOU,"Anton",ol=12,sc=back((u-two_)/.2)) if 0 else None
            lab="FIRST TIME" if u<.80*r["d"] else "7 YEARS LATER"; w2=(u if u<.8*r["d"] else u-.8*r["d"]); c.save(); c.translate(540,455); z=back(w2/.2); c.scale(z,z); box(c,-250,-46,500,82,41,LINE); text(c,lab,0,19,58,YOU,"Anton"); c.restore()
        else:
            p=sm((u-.25)/1.1); text(c,f"{round(lerp(100,48,p))}%",540,340,290,YOU,"Anton",ol=24,sc=1+.12*max(0,1-abs(u-1.35)*6)); text(c,"STILL THERE",540,470,96,WH,"Anton",ol=13)
    elif q=="g":
        grad(c,"1B1F52","080A1F"); g=C.RadialGradient(540,1000,60,540,1000,900); g.add_color_stop_rgba(0,.55,.6,1,.6); g.add_color_stop_rgba(1,.3,.3,.9,0); c.set_source(g); c.paint()
        hero(c,540,2130,2.0,t,1,mood="nerv",pose="think",talk=k,spin=5); sweat(c,352,1010,2,t); sweat(c,742,1010,1.8,t,.5)
        box(c,70,190,940,430,60,LINE); box(c,90,210,900,390,46,hx("F3F0FA")); full="hey, it's me"; n=int(len(full)*cl(u/.75)) if u<1.15 else int(len(full)*(1-cl((u-1.15)/.5))); text(c,"To: NICO",140,300,52,hx("5B49C9"),anchor=0); box(c,130,360,820,190,95,LINE); box(c,140,370,800,170,85,WH); ww=text(c,full[:n],200,480,76,LINE,anchor=0); int(t*4)%2 and box(c,206+ww,415,8,84,2,RED)
        if u>1.2: text(c,"WEIRD?!",540,790,200,RED,"Anton",ol=20,sc=back((u-1.2)/.2),rot=-.05)
    elif q in("h1","h2"):
        T0=t-ST[ID["h1"]]; c.save(); c.rectangle(0,0,540,H); c.clip(); c.new_path(); grad(c,"8FA6E8","4C5FB8"); c.restore(); c.save(); c.rectangle(540,0,540,H); c.clip(); c.new_path(); grad(c,"FF9EC0","D94F86"); c.restore(); box(c,530,0,20,H,0,LINE)
        hero(c,270,1470,1.0,t,1,mood="nerv" if q=="h1" else "happy",pose="think" if q=="h1" else "shrug",spin=3); nico(c,810,1470,1.0,t,-1,mood="n" if q=="h1" else "happy",pose="idle" if q=="h1" else "hand")
        text(c,"YOU GUESS",270,690,82,WH,"Anton",ol=12); text(c,"THEY FEEL",810,690,82,WH,"Anton",ol=12)
        def meter(x,p,col):
            for n in range(5):
                heart(c,x-168+n*84,775,.45,col if p*5>n+.5 else hx("3A3560"),14)
        g1=sm((T0-.62*SG[ID["h1"]]["d"])/.5); meter(270,.6*g1,YOU); meter(810,0 if q=="h1" else .8*sm((u-.2)/.8),RED)
        text(c,"5,900+ PEOPLE",540,280,175,WH,"Anton",ol=18,sc=back(T0/.2)); box(c,70,314,940,62,31,LINE); text(c,"Liu et al., 2022 · drawing, not exact data",540,358,38,WH)
        if q=="h1":
            z=cl((T0-.9)/1.3); 
            if 0<z: x=lerp(300,790,sm(z)); y=lerp(1010,1170,z)-430*math.sin(math.pi*sm(z))*.55; env(c,x,y+60,.85,.25*math.sin(t*6))
        else:
            env(c,705,1235,.8,-.2); [heart(c,810+170*math.sin(n*2.4+t),1080-((t*250+n*70)%230),.42,(RED,WH,PNK)[n%3],12) for n in range(5)]; big(c,"MORE!",540,565,u-.9,185,YOU,-.03)
    elif q=="i":
        sd=s["t"]+s["d"]+.02-ST[i]; grad(c,"2C5FA8","132A5E"); shk=0
        z=1+.06*sm(u/d); c.save(); cam(c,540,900,z); phone(c,130,240,820,830); 
        full="I still have your|walkie-talkie."; n=int(len(full)*cl(u/(sd-.1))); 
        msg(c,"Soon.",190,390,1,0,64)
        if u<sd: box(c,170,850,740,190,60,LINE); box(c,178,858,724,174,52,WH); [text(c,l,215,928+72*m,58,LINE,anchor=0) for m,l in enumerate(full[:n].split("|"))]
        else: msg(c,full,910,540,u-sd,1,68)
        if u>sd+.32: dots(c,190,800,t,1.05)
        c.restore(); hero(c,270,1990,1.35,t,1,mood="nerv",pose="think" if u<sd else "idle",talk=k,spin=4 if u<sd else 0.02); sweat(c,150,1230,1.6,t); radio(c,880,1330,1.0,.2+(.05*math.sin(t*40) if u>sd else 0),int(t*6)%2 if u>sd else 0,dust=.6 if u<sd else 0)
    elif q=="j":
        rays(c,"FFE88A","FF6FA0",t*4); ND=lambda x,t2:-22*abs(math.sin(t2*10)); jy=-90*abs(math.sin(u*7)); nico(c,470,1840+jy,1.65,t,1,mood="happy",pose="hand",talk=k); radio(c,470+112*1.65,1840+jy-690*1.65-50,1.25,.15+.2*math.sin(t*12),1,col=SKY,wave=1,t=t)
        for n in range(24): x=(n*197)%1080; y=((n*131)%1700+t*520)%1900; c.save(); c.translate(x,y); c.rotate(t*4+n); box(c,-16,-11,32,22,3,(WH,YOU,SKY,GRN)[n%4]); c.restore()
        text(c,"SEVEN YEARS!",540,270,190,WH,"Anton",ol=22,sc=back(u/.18),rot=-.03)
    elif q in("k1","k2"):
        me=q=="k2"; c.save(); cam(c,540,960,1.12); hill(c,t,1); 
        hero(c,330,1480,1.3,t,1,mood="happy",pose="think",talk=v("Y")); nico(c,775,1480,1.36,t,-1,mood="happy",pose="think",talk=v("K"))
        radio(c,330+1.3*80,1480-1.3*445,.62,.15,me,wave=me,t=t); radio(c,775-1.36*80,1480-1.36*445,.62,-.15,not me,col=SKY,wave=not me,t=t); c.restore()
        bubble(c,"SEE YOU TOMORROW?" if not me else "SEE YOU TOMORROW.",540,330,back(u/.18),1 if not me else -1,WH,LINE,118)
    else:
        rays(c,"4FC3F7","1E5AA8",t*1.5); hero(c,540,1850,1.6,t,1,mood="happy",pose="hand",talk=0,spin=1); radio(c,540+112*1.6,1850-690*1.6-55,1.15,.15+.1*math.sin(t*6),1,wave=1,t=t)
        text(c,"WHAT DO YOU",430,330,140,WH,"Anton",ol=16,sc=back(u/.2)); big(c,"STILL HAVE?",430,520,u-.4,165,YOU,-.02)
        if u>1.35: z=back((u-1.35)/.2); c.save(); c.translate(540,135); c.scale(z,z); box(c,-440,-52,880,104,52,RED); text(c,"SUBSCRIBE before \"soon\"",0,17,52,WH); c.restore()
def cover(c):
    global ND
    ND=lambda x,t:0; t=.62; hill(c,t); nico(c,905,1370,.62,t,1,mood="n"); hero(c,350,2130,1.9,t,1,mood="sad",pose="ask"); radio(c,350+338,2130-745,1.5,.12,1)
    text(c,"LAST",540,470,330,WH,"Anton",ol=28,rot=-.03); text(c,"TIME?",540,820,330,YOU,"Anton",ol=26,rot=-.03)
KEY={"last":RED,"busy":NIC,"seven":YOU,"soon":hx("FF9B9B"),"604":YOU,"48%":YOU,"twice":YOU,"mistake":RED,"low":RED,"more":GRN,"still":YOU,"fight":GRN}; CAP=[]
for s in SG:
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(cur)>=3 or len(" ".join(cur+[w]))>16 or cur[-1][-1] in ".,?!:"): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur); wt=[sum(len(w)+1.2+(18 if w=="604" else 11 if w=="48%" else 0) for w in x)+(3.5 if x[-1][-1] in ".,?!:" else 0) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
CC={"Y":YOU,"K":hx("FFA9AB")}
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
    m=open(R+"/long/001/music.py").read(); m=m[:m.index("part(0,")]; e={}; exec(m,e); e["g"]=np.random.default_rng(66)
    add,mus,fx,q,sr,piano,bass,pad,noise=[e[k] for k in("add","mus","fx","q","sr","piano","bass","pad","noise")]
    F=lambda m:440*2**((m-69)/12)
    def mbox(m,d=1.3): x=q(d); return (np.sin(2*np.pi*F(m)*x)+.45*np.sin(2*np.pi*F(m)*3.01*x)*np.exp(-x*7)+.2*np.sin(2*np.pi*F(m)*5.4*x)*np.exp(-x*16))*np.exp(-x*3.2)*np.minimum(1,x*500)*np.minimum(1,(d-x)*10)
    # original waltz in A flat (3/4): music box over soft piano; F minor when the friend is gone; bright lift when he answers
    AF=[((56,60,63),44),((53,56,60),41),((49,53,56),49),((51,55,58),39)]; FM=[((53,56,60),41),((49,53,56),37),((56,60,63),44),((51,55,58),39)]
    M1=(80,None,84,87,None,84,85,None,84,80,None,77,77,None,80,85,None,82,79,None,82,75,None,None); M2=(77,None,None,80,None,79,77,None,None,73,None,None,75,None,None,80,None,79,75,None,None,None,None,None)
    def run(P,ML,a,b,bpm,v=1,mel=1,pn=1,hi=0):
        h=60/bpm/2; t=a; k=0; tot=(b-a)
        while t<b-.05:
            br=k//6; ch,bs=P[br%4]; e_=v*min(1,(b-t)/.6)
            if k%6==0: add(mus,t,piano(bs,h*5),.085*e_*pn); [add(mus,t,pad(n,min(h*6+.5,b-t+.5)),.010*e_) for n in ch]
            if k%6 in(2,4): [add(mus,t+n*.01,piano(x,h*1.6),.032*e_*pn) for n,x in enumerate(ch)]
            x=ML[(k)%24]
            if mel and x: add(mus,t,mbox(x),.07*e_*mel); hi and add(mus,t+h/2 if 0 else t,mbox(x+12,.8),.022*e_)
            t+=h; k+=1
    A=at; E=A("d")-.75
    run(AF,M1,0,E,124,1.05); run(FM,M2,A("d")-.1,A("e")-.1,112,.95,.9)
    run(FM,M2,A("e"),A("f1")-.1,84,.8,.8,.6); run(FM,M1[12:]+M1[:12],A("f1"),A("g")-.2,112,.85,.7); 
    run(FM,M2,A("g"),A("h1")-.1,96,.7,.6); run(AF,M2,A("h1"),A("i")-.1,116,.9,.8); [add(mus,A("i"),pad(n,A("j")-A("i")),.012) for n in(56,63,70)]
    run(AF,M1,A("j")-.05,T+.3,138,1.25,1,1,1)
    ir=e["g"].normal(size=int(sr*1.6))*np.exp(-q(1.6)*3.6); ir/=np.sqrt((ir**2).sum()); M=mus+.28*e["fftconvolve"](mus,ir)[:len(mus)]
    wh=noise(.3,0,500,5000)*np.sin(np.pi*q(.3)/.3)**2; pop=np.sin(2*np.pi*(380*q(.1)+2600*q(.1)**2))*np.exp(-q(.1)*24); thud=np.sin(2*np.pi*(44*q(.5)+5*(1-np.exp(-q(.5)*22))))*np.exp(-q(.5)*8)
    ksh=lambda d=.18:noise(d,4,1200,5200)*np.minimum(1,(d-q(d))*60); bip=lambda f0,d=.09:np.sin(2*np.pi*f0*q(d))*np.minimum(1,q(d)*300)*np.minimum(1,(d-q(d))*200)
    tick=lambda:noise(.03,140,2500)
    add(fx,0,thud,.85); add(fx,0,bip(980,.12),.10)
    for n in np.arange(.5,E,.5): add(fx,n,bip(980 if n<E-1.5 else 1250,.05),.035); add(fx,n,tick(),.05)
    add(fx,E,thud,.9); add(fx,E,bip(420,.45),.09); add(fx,A("b")-.05,pop,.13); add(fx,A("c")-.12,ksh(),.05)
    for i in("d","e","f1","g","h1","i","k1","l"): add(fx,A(i)-.15,wh,.07)
    for i in("d2","d3","d4","d5"): add(fx,A(i)-.1,pop,.16); add(fx,A(i)-.12,wh,.05)
    add(fx,A("d")+.7,pop,.14); add(fx,A("e")+.64,thud,.45); add(fx,A("e")+1.0,ksh(.35),.03); add(fx,A("e")+1.28,pop,.14)
    for n in range(25): add(fx,A("f1")+.05+n*.03,pop,.025)
    for n in range(13): x=q(.12); add(fx,A("f2")+.2+n*.07,np.sin(2*np.pi*np.cumsum(620-380*x/.12)/sr)*np.exp(-x*16),.06)
    add(fx,A("f2")+1.3,thud,.7)
    for n in range(11): add(fx,A("g")+.04+n*.065,tick(),.09)
    for n in range(10): add(fx,A("g")+1.1+n*.05,tick(),.07)
    add(fx,A("g")+1.15,thud,.5); add(fx,A("h1")+.85,wh,.10); add(fx,A("h1")+2.1,pop,.12); [add(fx,A("h2")+.2+n*.16,piano(75+n*2,.4),.05) for n in range(5)]
    z=A("i")+SG[ID["i"]]["d"]
    for n in range(26): n*.065<z-A("i")-.1 and add(fx,A("i")+n*.065,tick(),.07)
    add(fx,z-.03,wh,.12); add(fx,z+.02,pop,.2); [add(fx,z+.36+n*.36,thud,.5) for n in range(3)]; [add(fx,z+.36+n*.23,tick(),.05) for n in range(4)]
    add(fx,A("j")-.08,thud,.5); [add(fx,A("j")-.06+n*.06,piano(m,.7),.10) for n,m in enumerate((80,84,87,92))]
    for i in("k1","k2"): add(fx,A(i)-.14,ksh(.12),.05); add(fx,end(i)-.02,bip(1180,.08),.05); add(fx,end(i)+.05,ksh(.08),.04)
    add(fx,A("l")+.35,pop,.14); add(fx,A("l")+1.3,pop,.16); [add(fx,T-.65+n*.08,piano(m,.7),.06) for n,m in enumerate((80,87,92))]
    v,_=sf.read("voice.wav"); n=int((T+.45)*sr); v=np.pad(v,(0,max(0,n-len(v))))[:n]; env_=np.sqrt(e["fftconvolve"](v**2,np.ones(int(sr*.25))/int(sr*.25),'same').clip(0)); bed=M[:n]*(1-.5*np.minimum(1,env_/.05))*float(os.environ.get("BED",.66))
    r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); on=env_>.03; print("voice over music dB",round(r(v[on])-r(bed[on]),1))
    o=v+bed+fx[:n]*.8; o[-int(sr*.4):]*=np.linspace(1,0,int(sr*.4)); o=np.tanh(o*1.5); sf.write("mix.wav",o/abs(o).max()*.89,sr)
if __name__=="__main__":
    if argv[1]=="stills":
        ts=[float(x) for x in argv[2:]] or [0,.5,1,2.0]+[ST[k]+(EN[k]-ST[k])*z for k in range(1,len(ST)) for z in(.4,.92)]+[T]; im=[cv2.resize(draw(x),(300,533),interpolation=cv2.INTER_AREA) for x in ts]
        while len(im)%6: im.append(np.zeros_like(im[0]))
        for p in range(0,len(im),12): cv2.imwrite(f"s{p//12}.jpg",cv2.cvtColor(np.vstack([np.hstack(im[k:k+6]) for k in range(p,min(p+12,len(im)),6)]),cv2.COLOR_RGB2BGR))
    elif argv[1]=="audio": audio()
    else:
        audio(); out="last-hangout.mp4"
        p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i mix.wav -af loudnorm=I=-15:TP=-1.5 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest tmp.mp4".split(),stdin=subprocess.PIPE)
        for n in range(int(T*30)+14): p.stdin.write(draw(n/30 if n<int(T*30) else T).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename("tmp.mp4",out)
