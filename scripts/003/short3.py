# Short 3: the Barnum effect. Run in a work folder with voice.wav + tl.json:  python3 short3.py stills | render
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); R=HERE+"/../.."; argv=sys.argv
exec(open(R+"/scripts/mind.py").read().split('CAP=[]')[0])
fs=open(R+"/long/001/film.py").read()
MAYA,LEO,HAIR=hx("FF8FA3"),hx("3FC1B0"),hx("5A2350"); ORG,PNK,VIO,SKY=hx("FF9B54"),hx("FF4F8B"),hx("7B61FF"),hx("6FC3FF")
exec(fs[fs.index("def hero("):fs.index("class cam:")]); exec(fs[fs.index("def rays("):fs.index("# ---- people")].replace("cx=960,cy=560","cx=540,cy=900"))
PUR,GR2,LIL=hx("9B4DFF"),hx("2FBF71"),hx("D9B8FF")
SG=J["seg"]; ID={s["id"]:k for k,s in enumerate(SG)}; ST=[max(0,s["t"]-.08) for s in SG]; ST[0]=0; EN=ST[1:]+[T]; at=lambda i:SG[ID[i]]["t"]
LINES=("Wants to be liked","Too hard on yourself","Calm outside,","worried inside")
def card(c,x,y,s,col,rot=0,n=4,head="THIS IS YOU"):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-262,-222,524,444,40,LINE); box(c,-250,-210,500,420,30,WH); rr(c,-250,-210,500,420,30); c.save(); c.clip(); c.rectangle(-250,-210,500,120); c.set_source_rgb(*col); c.fill(); c.restore(); c.new_path()
    text(c,head,0,-118,82,WH,"Anton")
    for k,l in enumerate(LINES[:n]): text(c,l,0,-26+k*62,42,LINE)
    c.restore()
def arcade(c,t):
    grad(c,"12304A","1E5B6B")
    for k in range(6): x=40+k*200; box(c,x,300+(k%2)*60,120,900,20,hx("17405A")); box(c,x+18,350+(k%2)*60,84,110,10,[PNK,SKY,YOU,GRN][(k+int(t*3))%4],.55)
    for k in range(10): c.arc(50+k*110,210+26*math.sin(k*1.3),15,0,7); c.set_source_rgb(*[YOU,PNK,GRN,SKY][(k+int(t*4))%4]); c.fill()
    box(c,-10,1340,1100,700,0,hx("0F2436")); box(c,-10,1340,1100,10,0,LINE,.5)
    for k in range(7): c.arc(80+k*160,1430+(k%2)*120,16,0,7); c.set_source_rgba(1,1,1,.08); c.fill()
def grad(c,a,b):
    g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint()
def machine(c,x,y,s,t,col,lines=(),talk=0,out=0):
    """base centre at x,y; about 560 x 930 units"""
    c.save(); c.translate(x,y); c.scale(s,s); j=talk*3*math.sin(t*50); c.translate(j,0)
    box(c,-292,-942,584,950,60,LINE); box(c,-280,-930,560,926,50,hx("F2F0FF")); box(c,-250,-905,500,120,30,col); text(c,"COLOR READER",0,-820,74,WH,"Anton")
    box(c,-240,-765,480,420,30,LINE); box(c,-226,-751,452,392,22,hx("1A1440"))
    for e in(-90,90):     # eyes on the screen
        c.save(); c.translate(e,-675); c.scale(1,.12 if t%2.7<.1 else 1); c.arc(0,0,34,0,7); c.set_source_rgb(*col); c.fill(); c.restore(); c.arc(e-8,-678,11,0,7); c.set_source_rgb(*WH); c.fill()
    c.set_source_rgb(*col); c.set_line_width(12); c.set_line_cap(1); c.move_to(-60,-600)
    for k in range(13): c.line_to(-60+k*10,-600+(math.sin(t*38+k*1.7)*20*math.sin(k/12*math.pi) if talk else 0))
    c.stroke()
    for k,l in enumerate(lines): text(c,l,0,-510+k*62,46,WH)
    for k,b in enumerate((PUR,GR2,RED,SKY)): on=b==col; c.arc(-165+k*110,-270,42,0,7); c.set_source_rgb(*LINE); c.fill(); c.arc(-165+k*110,-270+(6 if on else 0),34,0,7); c.set_source_rgba(*b,1 if on else .55); c.fill()
    if out>0: c.save(); c.rectangle(-200,-158,400,400); c.clip(); card(c,0,-158-100+205*out,.62,col); c.restore()
    box(c,-190,-180,380,26,12,LINE); c.restore()
def hands39(c,t,y0,paper,k0=1,same=False):
    for k in range(39):
        r,q=divmod(k,8); n=8 if r<4 else 7; x=540+(q-(n-1)/2)*118; y=y0+r*165; e=back((k0-k*.012)/.2)
        if e<.01: continue
        c.save(); c.translate(x,y); c.scale(e,e); cc=[LEO,MAYA,SKY,ORG,hx("A8B4E8")][k*7%5]
        if not same: c.arc(0,-26,25,0,7); c.set_source_rgb(*cc); c.fill(); c.arc(0,48,38,math.pi,2*math.pi); c.fill()
        if paper: z=1.45 if same else 1; c.scale(z,z); yy=-32 if same else 14; box(c,-28,yy-3,56,70,6,LINE); box(c,-24,yy,48,63,4,WH); box(c,-24,yy,48,15,4,PUR if same else hx("B9C6FF")); [box(c,-17,yy+23+m*10,34-(m==2)*12,5,2,hx("8A86A8")) for m in range(4)]
        c.restore()
def scale(c,y,t,sel=None,size=1):
    for k in range(6):
        x=130+k*164; on=sel is not None and k==sel; r=(84 if on else 66)*size; c.arc(x,y,r+9,0,7); c.set_source_rgb(*LINE); c.fill(); c.arc(x,y,r,0,7); c.set_source_rgb(*(YOU if on else WH)); c.fill(); text(c,str(k),x,y+r*.42,r*1.15,LINE,"Anton")
def shock(c,x,y,s,t,**k): hero(c,x,y,s,.55,k.pop("dir",1),**k)
def scene(c,i,t):
    q=SG[i]["id"]; u=t-ST[i]; d=EN[i]-ST[i]; s=SG[i]; k=1 if s["t"]<t<s["t"]+s["d"]-.06 else 0; v=lambda w:k if s["who"]==w else 0
    if q=="a":
        hit=cl(1-abs(u-.12)/.1); rays(c,"C77BFF","4A12A8",t*3)
        for n in range(3): z=(u*.9+n/3)%1; c.arc(800,1120,180+900*z,0,7); c.set_source_rgba(1,1,1,.30*(1-z)); c.set_line_width(16); c.stroke()
        box(c,680,1150,240,800,30,LINE); box(c,694,1164,212,800,24,hx("F2F0FF")); c.save(); c.translate(800,1130+18*hit); c.scale(1,.72); c.arc(0,0,196,0,7); c.set_source_rgb(*LINE); c.fill(); c.arc(0,-28+20*hit,178,0,7); c.set_source_rgb(*PUR); c.fill(); c.arc(-50,-80+20*hit,46,0,7); c.set_source_rgba(1,1,1,.35); c.fill(); c.restore()
        hero(c,330,1790,1.62,t,1,spin=3,mood="sad" if u<1.6 else "happy",pose="ask"); tag(c,"You",330,745,YOU)
        if u<1.62: text(c,"PURPLE?",540,430,270,WH,"Anton",ol=20,sc=1+.12*max(0,1-u/.2),rot=-.04)
        else: text(c,"THIS IS",540,330,190,WH,"Anton",ol=18,sc=back((u-1.62)/.18),rot=-.03); text(c,"YOU",540,635,290,YOU,"Anton",ol=20,sc=back((u-1.85)/.18) if u>1.85 else .001,rot=-.03)
    elif q=="b":
        arcade(c,t); h=u>1.45; z=1+.05*u/d; c.translate(540,900); c.scale(z,z); c.translate(-540,-900); machine(c,740,1365,1.04,t,PUR,("You want people","to like you") if not h else ("Too hard","on yourself"),v("M")); hero(c,225,1400,1.08,t,1,spin=2,mood="n" if not h else "sad",pose="idle" if not h else "think"); tag(c,"You",225,700,YOU)
    elif q=="c":
        rays(c,"FF7AC6","8A1E6B",t); shock(c,500,1880,1.95,t,mood="n",talk=v("Y"),pose="shrug"); [text(c,"?",x,y,sz,WH,"Anton",ol=14,rot=.25*math.sin(t*5+x),sc=back((u-a)/.2) if u>a else .001) for x,y,sz,a in((170,560,260,0),(910,520,320,.2),(560,420,220,.4))]
    elif q=="d":
        h=u>1.28   # calm outside / the workers inside his swirl
        if not h: grad(c,"8FD8FF","DFF6FF"); box(c,-10,1340,1100,700,0,hx("6FCB6B")); hero(c,540,1420,1.3,t*.5,1,mood="happy"); big(c,"OUTSIDE",540,400,u,190,WH,-.03)
        else:
            w=u-1.28; plain(c,hx("FFF4FB")); 
            for a0,cc in((0,VIO),(math.pi,PNK)):
                for n in range(200): a=n/199*5.4*math.pi+a0-t*5; r=1250*n/199; (c.move_to if n==0 else c.line_to)(540+r*math.cos(a),900+r*math.sin(a))
                c.set_source_rgb(*cc); c.set_line_width(120); c.set_line_join(1); c.stroke()
            for n,(x,sp) in enumerate(((190,9),(540,11),(880,10))): worker(c,x+50*math.sin(t*sp),1400-abs(math.sin(t*sp))*50,.95,t+n,1 if math.cos(t*sp)>0 else -1,mood="sad",talk=1,pose="shrug" if n%2 else "wave")
            big(c,"INSIDE!",540,420,w,220,YOU,.05*math.sin(t*30))
    elif q=="e":
        arcade(c,t); sq=abs(math.sin(t*9))*14; machine(c,640,1365,1.04,t,PUR,("I know :)",),0,sm(u/.6)); hero(c,300,1400-sq,1.12,t,1,spin=3,mood="happy",talk=v("Y"),pose="ask")
        for n in range(4): z=(u*.8+n*.27)%1; heart(c,240+n*170+30*math.sin(t*3+n),760-420*z,54,PNK,1-z*.6)
    elif q=="f":
        rays(c,"FFD25E","E8622C",t); card(c,540,420,1.05,PUR,.02*math.sin(t*3),4); scale(c,840,t,int(u*5)%6 if u<d-.3 else None); hero(c,540,1870,1.35,t,1,mood="sly",pose="stop"); 
        box(c,130,960,820,34,17,LINE); box(c,138,968,max(18,804*(1-cl((u-.2)/(d-.3)))),18,9,WH)
    elif q in("g","h","i"):
        arcade(c,t); on=t>at("g")+1.15; machine(c,735,1365,1.04,t,GR2 if on else PUR,() if q=="g" else ("You want people","to like you") if t<at("h")+1.35 or 0 else ("Too hard","on yourself"),v("M"))
        if q=="i": hero(c,170,1420,1.12,t,1,spin=6,mood="angry",talk=v("Y"),pose="stop"); maya(c,455,1420,1.0,t,-1,mood="n",pose="shrug"); bubble(c,"HEY!",250,600,back(u/.18),-1,YOU,LINE,150)
        else:
            maya(c,430,1420,1.0,t,1,mood="happy",talk=v("G"),pose="ask"); shock(c,130,1430,1.05,t,mood="happy" if q=="g" else "n") if q=="h" and u>.4 else hero(c,130,1430,1.05,t,1,mood="happy" if q=="g" else "n"); tag(c,"Mia",430,770,MAYA)
            if q=="h" and u>.8: text(c,"!?",130,690,200,YOU,"Anton",ol=14,sc=back((u-.8)/.2))
    elif q=="j":
        cs=((RED,"8E1F33",.02),(SKY,"1E4E8C",.52),(ORG,"A34A12",1.02)); n=sum(u>=a for *_,a in cs)-1; n=max(0,n)
        if u<1.6:
            col,b,a=cs[n]; plain(c,hx(b)); spiral(c,540,900,t,.25,col); card(c,540,760,1.75*back((u-a+.1)/.2),col,(-.05,.05,-.03)[n])
        else:
            w=u-1.6; plain(c,hx("231A4D")); 
            for m,(col,x,y,r) in enumerate(((PUR,290,420,-.04),(GR2,790,420,.04),(RED,290,870,.03),(SKY,790,870,-.03))): card(c,x,y,.94*back((w+.25-m*.1)/.2) if w+.25>m*.1 else .001,col,r)
            shock(c,540,1960,1.35,t,mood="sad",pose="shrug"); 
    elif q=="k":
        grad(c,"F6E3B8","E9C98B"); f=sm((u-(s["d"]-2.05))/1.3); hands39(c,t,640,True,u*2)
        box(c,90,170,900,330,40,LINE); text(c,"HOW WELL DOES IT FIT YOU?",540,250,58,WH,"Anton"); box(c,140,390,800,70,35,hx("39336B")); box(c,140,390,max(70,800*f*4.3/5),70,35,GRN); text(c,f"{4.3*f:.1f} / 5" if f>0 else "? / 5",540,365,98,YOU,"Anton",sc=1+.12*max(0,1-abs(f-.95)*14)*(f>0)); text(c,"Forer, 1949",540,556,44,hx("6B5426"))
    elif q=="l":
        grad(c,"4A12A8","1D0B4F"); hands39(c,t,560,True,1.2+u,True); w=u-(s["d"]-.75)
        if w>0: c.set_source_rgba(.05,.03,.15,.45*cl(w*5)); c.paint(); sh=14*math.sin(w*80)*max(0,1-w/.3); text(c,"39 PEOPLE",540+sh,780,200,WH,"Anton",ol=18,sc=back(w/.18),rot=-.05); text(c,"SAME TEXT",540-sh,1030,220,YOU,"Anton",ol=18,sc=back((w-.12)/.18) if w>.12 else .001,rot=-.05)
        else: text(c,"39 REPORTS",540,360,150,WH,"Anton",ol=14)
    elif q=="m":
        rays(c,"FF8A6B","9C2B4E",t); h=u>1.55; b=lambda n:-abs(math.sin(t*5+n))*12
        leo(c,150,1450+b(0),1.1,t,1,mood="happy",talk=1 if u>4.1 else 0); maya(c,405,1450+b(1),1.05,t,1,mood="happy",talk=1 if u>4.1 else 0); hero(c,665,1450+b(2),1.1,t,1,mood="happy",talk=1 if u>4.1 else 0); person(c,925,1450+b(3),1.05,SKY,t,-1,mood="happy",talk=1 if u>4.1 else 0)
        c.move_to(20,1050); c.curve_to(300,985,780,985,1060,1050); c.line_to(1045,1330); c.curve_to(780,1375,300,1375,35,1330); c.close_path(); c.set_source_rgb(*PUR); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(10); c.stroke()
        for n in range(24): box(c,50+n*41,1290,16,46,6,hx("7A2FE0"))
        text(c,"FITS EVERYONE",540,1215,130,WH,"Anton")
        if not h: text(c,"BARNUM",540,360,230,YOU,"Anton",ol=18,sc=back((u-.25)/.2) if u>.25 else .001,rot=-.03); text(c,"EFFECT",540,570,190,WH,"Anton",ol=16,sc=back((u-.75)/.2) if u>.75 else .001,rot=-.03)
        elif u>4.0:
            for n,(x,y) in enumerate(((210,440),(540,300),(860,440))): bubble(c,"ONLY ME!",x,y,back((u-4.0-n*.12)/.2) if u>4+n*.12 else .001,(-1,1,1)[n],WH,LINE,84)
        else: text(c,"WORDS THAT FIT",540,340,130,WH,"Anton",ol=14,sc=back((u-1.55)/.2)); text(c,"ALMOST EVERYONE",540,510,130,YOU,"Anton",ol=14,sc=back((u-2.1)/.2) if u>2.1 else .001)
    elif q=="n":
        rays(c,"4DA3FF","12306E",t); hero(c,250,1830,1.5,t,1,mood="sly",pose="ask"); card(c,640,620,1.35,PUR,.03)
        if u<1.7: g=sm(u/1.7); mx,my=lerp(480,800,.5+.5*math.sin(u*4)),lerp(560,790,g)
        else: mx,my=lerp(740,850,sm((u-1.7)/.3)),lerp(790,1090,sm((u-1.7)/.3))
        seg(c,[(mx-90,my+90),(517,1250)],40,LINE); c.arc(mx,my,150,0,7); c.set_source_rgba(.8,.93,1,.35); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(30); c.stroke(); c.arc(mx,my,150,0,7); c.set_source_rgb(*YOU); c.set_line_width(12); c.stroke()
        if u>1.75: text(c,"WHO WOULD THIS",540,220,110,WH,"Anton",ol=14,sc=back((u-1.75)/.2)); 
        if u>2.35: c.save(); c.translate(640,620); c.rotate(-.12); box(c,-330,-120,660,230,34,LINE); box(c,-316,-106,632,202,26,RED); text(c,"NOT FIT?",0,62,185,WH,"Anton",sc=back((u-2.35)/.2)); c.restore()
    else:
        rays(c,"C77BFF","4A12A8",t); scale(c,760,t,int(t*5)%6); text(c,"YOUR SCORE?",540,370,190,WH,"Anton",ol=18,sc=back(u/.2),rot=-.03); text(c,"0 = NOT ME    5 = SO ME",540,590,74,YOU,"Anton",ol=10,sc=back((u-.5)/.2) if u>.5 else .001)
        hero(c,320,1710,1.2,t,1,spin=2,mood="happy",pose="stop"); maya(c,770,1710,1.12,t,-1,mood="happy",pose="wave")
def heart(c,x,y,s,col,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(0,.7); c.curve_to(-1.5,-.3,-.75,-1.2,0,-.45); c.curve_to(.75,-1.2,1.5,-.3,0,.7); c.restore(); c.set_source_rgba(*col,a); c.fill()
def cover(c):
    rays(c,"FFB3DC","FF2F87",.4); hero(c,330,2215,2.35,1.1,1,mood="n",talk=1,pose="shrug")
    text(c,"IT KNOWS",540,420,250,WH,"Anton",ol=24,rot=-.03); text(c,"ME?!",400,680,280,YOU,"Anton",ol=24,rot=-.03)
    c.save(); c.translate(800,1180); c.rotate(.09); box(c,-232,-312,464,624,50,LINE); box(c,-216,-296,432,592,38,PUR)
    c.save(); c.scale(1,.62); c.arc(0,-40,165,0,7); c.set_source_rgb(*WH); c.fill(); c.restore(); c.arc(-24,-22,74,0,7); c.set_source_rgb(*LINE); c.fill(); c.arc(-46,-44,22,0,7); c.set_source_rgb(*WH); c.fill(); text(c,"PURPLE",0,232,120,WH,"Anton"); c.restore()
KEY={"purple":LIL,"you.":YOU,"green.":GRN,"red":RED,"blue":SKY,"orange":ORG,"same":YOU,"39":YOU,"4.3":GRN,"identical":YOU,"barnum":YOU,"not":RED,"score":YOU,"0":YOU,"5":YOU}; CAP=[]
for s in SG:
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(cur)>=3 or len(" ".join(cur+[w]))>16 or cur[-1][-1] in ".,?!:"): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur); wt=[sum(len(w)+1.2+(7 if w.strip(".,") in("39","4.3") else 0) for w in x)+(3.5 if x[-1][-1] in ".,?!:" else 0) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
def draw(t):
    f=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(f)
    if t>=T: cover(c)
    else:
        i=max(k for k in range(len(ST)) if t>=ST[k]); c.save(); scene(c,i,t); c.restore()
        for a,b,x,wh in CAP:
            if a-.06<=t<b+.03:
                c.select_font_face("Poppins",0,1); c.set_font_size(92); ws=[c.text_extents(w+" ")[4] for w in x]; tw=sum(ws)-c.text_extents(" ")[4]; z=min(1,900/tw)*(.86+.14*back((t-a+.06)/.12)); c.save(); c.translate(540,1545); c.scale(z,z); X=-tw/2
                for w,ww in zip(x,ws): text(c,w,X,0,92,KEY.get(w.lower().strip(".,?!:"),{"N":WH,"Y":YOU,"M":LIL,"G":MAYA}[wh]),anchor=0,ol=13); X+=ww
                c.restore(); break
    a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4); return cv2.cvtColor(a,cv2.COLOR_BGRA2RGB)
def audio():
    m=open(R+"/long/001/music.py").read(); m=m[:m.index("part(0,")]; e={}; exec(m,e); e["g"]=np.random.default_rng(33)
    add,mus,fx,q,sr,pluck,piano,bass,pad,noise,kick=[e[k] for k in("add","mus","fx","q","sr","pluck","piano","bass","pad","noise","kick")]
    def cel(m,d=1.1): x=q(d); F=440*2**((m-69)/12); return (np.sin(2*np.pi*F*x)+.35*np.sin(2*np.pi*F*3.98*x)*np.exp(-x*9)+.12*np.sin(2*np.pi*F*2*x))*np.exp(-x*4.5)*np.minimum(1,x*300)
    # original waltz-like arcade tune in F# minor, then a brighter A major for the ending; 3 beats a bar
    A=[((54,61,66,69),(81,None,80,78,None,73)),((50,57,62,66),(78,None,81,85,None,81)),((52,59,64,68),(80,78,76,None,71,None)),((49,56,61,65),(77,None,80,None,73,None))]
    B=[((57,61,64,69),(76,None,81,None,80,81)),((54,57,61,66),(78,None,73,None,76,None)),((50,54,57,62),(74,76,78,None,81,None)),((52,56,59,64),(83,None,80,None,76,None))]
    def tune(a,b,bpm,P,v=1,oct=0,beat=True):
        bt=60/bpm; t=a; k=0
        while t<b-.05:
            ch,ml=P[(k//6)%4]; n=k%6
            if n==0: add(mus,t,bass(ch[0]-12,bt*2.4),.085*v); [add(mus,t,pad(m,min(3*bt+.5,b-t+.5)),.008*v) for m in ch]; beat and add(mus,t,kick,.13*v)
            if n in(2,4): [add(mus,t,pluck(m,.22),.028*v) for m in ch[1:]]; beat and add(mus,t,noise(.05,80,5000),.018*v)
            if ml[n]: add(mus,t,cel(ml[n]+oct),.05*v)
            t+=bt/2; k+=1
    tune(0,at("c")-.15,150,A); tune(at("d"),at("e")-.05,176,A,1,12); tune(at("e"),at("f")-.1,150,B)
    tune(at("g"),at("i")-.05,150,A,.9); tune(at("j")+1.6,at("k")-.15,150,A,.7,0,False); tune(at("k"),at("l")-.1,132,A,.9); tune(at("m"),at("n")-.1,150,B); tune(at("n"),at("n")+1.75,150,A,.8); tune(at("o"),T+.35,150,B,1.15)
    ir=e["g"].normal(size=int(sr*1.6))*np.exp(-q(1.6)*3.8); ir/=np.sqrt((ir**2).sum()); M=mus+.2*e["fftconvolve"](mus,ir)[:len(mus)]
    wh=noise(.3,0,500,5000)*np.sin(np.pi*q(.3)/.3)**2; pop=np.sin(2*np.pi*(380*q(.1)+2600*q(.1)**2))*np.exp(-q(.1)*24); thud=np.sin(2*np.pi*(44*q(.5)+5*(1-np.exp(-q(.5)*22))))*np.exp(-q(.5)*8)
    ding=lambda t,ms,v=.08:[add(fx,t+n*.07,cel(m),v) for n,m in enumerate(ms)]
    add(fx,0,thud,.6); add(fx,.02,noise(.12,40,1500),.2); ding(.05,(78,85,90),.09); add(fx,1.62,pop,.2); add(fx,1.85,thud,.4)
    for i in "bcdefgijkmno": add(fx,at(i)-.15,wh,.06)
    add(fx,at("c"),thud,.35); add(fx,at("d")+1.2,noise(.35,5,900,5000),.16)
    for n in range(5): add(fx,at("d")+1.25+n*.23,pluck(90-(n%2)*5,.2),.09)
    for n in range(12): add(fx,at("e")+n*.045,noise(.03,90,2500),.07)
    ding(at("e")+.6,(81,85,88))
    n=0
    while at("f")+n*.4<at("g")-.3: add(fx,at("f")+n*.4,pluck((88,83)[n%2],.09),.09); n+=1
    ding(at("g")+1.1,(76,83)); add(fx,at("i")-.05,noise(.2,8,800,4000),.22); add(fx,at("i"),thud,.3)
    for n in range(3): add(fx,at("j")-.06+n*.5,thud,.4); add(fx,at("j")-.06+n*.5,pop,.22)
    for n in range(4): add(fx,at("j")+1.45+n*.1,pop,.12)
    for n in range(20): add(fx,at("k")+SG[ID["k"]]["d"]-2.1+n*.062,pluck(70+n,.06),.05)
    ding(at("k")+SG[ID["k"]]["d"]-.8,(81,85,90)); x=at("l")+SG[ID["l"]]["d"]-.83; add(fx,x,thud,.75); add(fx,x+.12,thud,.5); add(fx,x,noise(.15,35),.12)
    add(fx,at("m")+.2,pop,.16); add(fx,at("m")+.7,pop,.16); [add(fx,at("m")+3.95+n*.12,pop,.13) for n in range(3)]; add(fx,at("n")+2.3,thud,.5); ding(at("o")+.4,(81,85,88,93))
    v,_=sf.read("voice.wav"); n=int((T+.45)*sr); v=np.pad(v,(0,max(0,n-len(v))))[:n]; env=np.sqrt(e["fftconvolve"](v**2,np.ones(int(sr*.25))/int(sr*.25),'same').clip(0)); bed=M[:n]*(1-.5*np.minimum(1,env/.05))*.8
    r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); on=env>.03; print("voice over music dB",round(r(v[on])-r(bed[on]),1))
    o=v+bed+fx[:n]*.8; o[-int(sr*.4):]*=np.linspace(1,0,int(sr*.4)); o=np.tanh(o*1.5); sf.write("mix.wav",o/abs(o).max()*.89,sr)
if __name__=="__main__":
    if argv[1]=="stills":
        ts=[float(x) for x in argv[2:]] or [0,.5,1,2]+[ST[k]+(EN[k]-ST[k])*z for k in range(1,len(ST)) for z in(.3,.85)]+[at("j")+.1,at("j")+.65,at("k")+5,T]; im=[cv2.resize(draw(x),(270,480),interpolation=cv2.INTER_AREA) for x in ts]
        while len(im)%6: im.append(np.zeros_like(im[0]))
        for p in range(0,len(im),18): cv2.imwrite(f"s{p//18}.jpg",cv2.cvtColor(np.vstack([np.hstack(im[k:k+6]) for k in range(p,min(p+18,len(im)),6)]),cv2.COLOR_RGB2BGR))
    elif argv[1]=="audio": audio()
    else:
        audio(); out="barnum.mp4"
        p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i mix.wav -af loudnorm=I=-15:TP=-1.5 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest tmp.mp4".split(),stdin=subprocess.PIPE)
        for n in range(int(T*30)+14): p.stdin.write(draw(n/30 if n<int(T*30) else T).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename("tmp.mp4",out)
