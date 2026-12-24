import cairocffi as C,numpy as np,cv2,math,sys,subprocess,json,os,soundfile as sf
W,H,FPS=1080,1920,30
J=json.load(open("tl.json")); SEG=J["seg"]; T=J["T"]; ST=[s["t"]-.12 for s in SEG]; ST[0]=0; EN=ST[1:]+[T]
hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
BG,BG2,LINE=hx("17162B"),hx("26244A"),hx("0D0C1A"); YOU,DAD=hx("FFC83D"),hx("3FC1B0"); WH=(1,.98,.93); RED,GRN=hx("FF5A5F"),hx("6EE58A"); GREY=hx("5B5985")
cl=lambda x:max(0.,min(1.,x)); lerp=lambda a,b,k:a+(b-a)*k; sm=lambda x:cl(x)**2*(3-2*cl(x))
def back(x): x=cl(x); return max(.001,1+2.7*(x-1)**3+1.7*(x-1)**2)
def text(c,s,x,y,size,col=WH,font="Poppins",anchor=.5,ol=0,sc=1,rot=0,a=1):
    c.select_font_face(font,0,1 if font=="Poppins" else 0); c.set_font_size(size); w=c.text_extents(s)[4]
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc); c.move_to(-w*anchor,0); c.text_path(s)
    if ol: c.set_source_rgba(*LINE,a); c.set_line_width(ol*2); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgba(*col,a); c.fill(); c.restore(); return w
def rr(c,x,y,w,h,r): 
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def box(c,x,y,w,h,r,col,a=1): rr(c,x,y,w,h,r); c.set_source_rgba(*col,a); c.fill()
def seg(c,p,w,col):
    c.set_line_cap(1); c.set_line_join(1); c.move_to(*p[0])
    if len(p)==3: c.curve_to(*[lerp(p[0][i],p[1][i],.75) for i in(0,1)],*[lerp(p[2][i],p[1][i],.75) for i in(0,1)],*p[2])
    else: c.line_to(*p[1])
    c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
def person(c,x,y,s,col,t,dir=1,talk=0,mood="n",pose="idle",tall=1,tie=False,cap=False):
    """feet at x,y. dir is the way they look."""
    dk=tuple(v*.72 for v in col); br=math.sin(t*2.6+x)*4; bob=talk*abs(math.sin(t*13))*7
    c.save(); c.translate(x,y); c.scale(s*dir,s); c.scale(1,tall)
    c.save(); c.scale(1,.18); c.arc(0,0,120,0,7); c.set_source_rgba(0,0,0,.35); c.fill(); c.restore()
    seg(c,[(-34,-190),(-38,-14)],50,dk); seg(c,[(32,-190),(38,-14)],50,col); seg(c,[(-38,-12),(-16,-12)],36,dk); seg(c,[(38,-12),(62,-12)],36,col)
    sh=-388+br; w=math.sin(t*7)*10
    A={"idle":([(-66,sh),(-100,-300),(-78,-215)],[(66,sh),(100,-300),(84,-215)]),
       "ask":([(-66,sh),(-100,-300),(-78,-215)],[(66,sh),(125,-320),(178,-385+w)]),
       "cross":([(-66,sh),(-95,-280),(30,-292)],[(66,sh),(98,-268),(-34,-262)]),
       "stop":([(-66,sh),(-100,-300),(-78,-215)],[(66,sh),(130,-370),(168,-465+w*.6)]),
       "shrug":([(-66,sh),(-140,-300),(-172,-400+w)],[(66,sh),(140,-300),(172,-400+w)]),
       "think":([(-66,sh),(-95,-285),(20,-300)],[(66,sh),(118,-300),(34,-452)]),
       "wave":([(-66,sh),(-100,-300),(-78,-215)],[(66,sh),(140,-420),(150+w*3,-560)])}[pose]
    seg(c,A[0],42,dk)
    c.move_to(-76,sh+8); c.curve_to(-72,sh-46,72,sh-46,76,sh+8); c.curve_to(82,-290,66,-190,58,-168); c.line_to(-58,-168); c.curve_to(-66,-190,-82,-290,-76,sh+8); c.close_path(); c.set_source_rgb(*col); c.fill()
    if tie: c.move_to(0,sh-16); c.line_to(18,sh+8);c.line_to(24,-260);c.line_to(4,-232);c.line_to(-14,-260);c.line_to(-14,sh+8); c.close_path(); c.set_source_rgb(*BG2); c.fill()
    seg(c,A[1],42,tuple(min(1,v*1.1) for v in col))
    hy=-520+br-bob; c.arc(0,hy,104,0,7); c.set_source_rgb(*col); c.fill()
    c.arc(-34,hy-40,30,0,7); c.set_source_rgba(1,1,1,.18); c.fill()
    if cap:  # the Mind Swirl guy: his brain is a swirl (cap=True marks the hero)
        c.save(); c.arc(0,hy,104,0,7); c.clip(); c.rectangle(-110,hy-110,220,92); c.clip(); c.set_source_rgb(*WH); c.paint()
        for q,cc in((0,hx("7B61FF")),(math.pi,hx("FF7AC6"))):
            for k in range(161):
                a=k/160*5.2*math.pi+q+t*1.2; r=165*k/160; (c.move_to if k==0 else c.line_to)(r*math.cos(a),hy-58+r*math.sin(a))
            c.set_source_rgb(*cc); c.set_line_width(16); c.set_line_cap(1); c.set_line_join(1); c.stroke()
        c.restore(); c.set_source_rgb(*LINE); c.set_line_width(9); c.set_line_cap(1); c.move_to(-101,hy-18); c.line_to(101,hy-18); c.stroke()
        c.arc(0,hy,104,0,7); c.stroke()
    c.set_source_rgb(*LINE); ey=hy+(16 if cap else -2); bl=.12 if (t+x*.01)%3.1<.12 else 1
    for e in(8,62):
        c.save(); c.translate(e,ey); c.scale(1,bl)
        if cap: c.arc(0,0,20,0,7); c.set_source_rgb(*WH); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke(); c.arc(6,1,10,0,7); c.fill()
        else: c.arc(0,0,12,0,7); c.fill()
        c.restore()
    c.set_line_width(9); c.set_line_cap(1)
    if mood=="angry": c.move_to(-14,ey-38);c.line_to(22,ey-24);c.move_to(84,ey-38);c.line_to(48,ey-24);c.stroke()
    if mood=="sad": c.move_to(-10,ey-24);c.line_to(20,ey-36);c.move_to(80,ey-24);c.line_to(50,ey-36);c.stroke()
    if mood=="sly": c.move_to(-10,ey-22);c.line_to(24,ey-22);c.move_to(46,ey-40);c.line_to(80,ey-34);c.stroke()
    my=hy+(62 if cap else 42)
    if talk: c.save(); c.translate(36,my); c.scale(1,.35+.65*abs(math.sin(t*15))); c.arc(0,0,19,0,7); c.restore(); c.fill()
    elif mood in("angry","sad"): c.arc(36,my+16,20,1.15*math.pi,1.85*math.pi); c.stroke()
    elif mood in("happy","sly"): c.arc(36,my-14,26,.12*math.pi,.88*math.pi); c.stroke()
    else: c.move_to(20,my); c.line_to(52,my); c.stroke()
    c.restore()
def tag(c,s,x,y,col): 
    c.select_font_face("Poppins",0,1); c.set_font_size(42); w=c.text_extents(s)[4]; box(c,x-w/2-24,y-46,w+48,66,16,LINE); text(c,s,x,y,42,col)
def bubble(c,s,x,y,k,tail,col=WH,tc=LINE,size=110):
    c.save(); c.translate(x,y); c.scale(k,k); c.select_font_face("Anton",0,0); c.set_font_size(size); w=max(150,c.text_extents(s)[4])+80; h=size*1.55
    c.move_to(tail*w*.12,h/2-8); c.line_to(tail*w*.12+tail*46,h/2+62); c.line_to(tail*w*.12+tail*76,h/2-8); c.close_path(); c.set_source_rgb(*col); c.fill()
    box(c,-w/2,-h/2,w,h,46,col); text(c,s,0,size*.4,size,tc,"Anton"); c.restore()
def bill(c,x,y,s,v,rot=0,col=GRN):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-150,-75,300,150,18,col); rr(c,-134,-59,268,118,10); c.set_source_rgba(*LINE,.45); c.set_line_width(6); c.stroke(); text(c,v,0,33,92,LINE,"Anton"); c.restore()
def room(c,t):
    c.set_source_rgb(*BG2); c.paint(); 
    for k in range(9): box(c,k*130-10,0,58,1300,0,hx("2B2952"))
    g=C.RadialGradient(540,560,60,540,700,900); g.add_color_stop_rgba(0,1,.75,.4,.30); g.add_color_stop_rgba(1,0,0,0,.35); c.set_source(g); c.paint()
    box(c,90,330,250,300,14,LINE); box(c,106,346,218,268,8,hx("4A5BC7")); c.arc(255,420,34,0,7); c.set_source_rgb(*WH); c.fill(); box(c,209,346,12,268,0,LINE); box(c,106,474,218,12,0,LINE)
    box(c,760,410,200,150,12,LINE); box(c,776,426,168,118,6,hx("C9587A")); c.move_to(790,540);c.line_to(850,460);c.line_to(890,510);c.line_to(910,490);c.line_to(934,540); c.close_path(); c.set_source_rgb(*hx("FFD9A0")); c.fill()
    box(c,-20,1290,1120,700,0,hx("3A2F4F")); box(c,-20,1290,1120,14,0,LINE)
    c.save(); c.translate(540,1420); c.scale(1,.2); c.arc(0,0,470,0,7); c.set_source_rgb(*hx("54406B")); c.fill(); c.restore()
def spiral(c,x,y,t,a=.5,col=hx("6A5BE0"),R=1300):
    c.save(); c.push_group(); c.translate(x,y); c.rotate(t*1.5)
    for q in(0,math.pi):
        n=550; pts=[(R*(k/n)**1.3*math.cos(k*.038+q),R*(k/n)**1.3*math.sin(k*.038+q)) for k in range(n)]
        for k in range(n-1): c.move_to(*pts[k]); c.line_to(*pts[k+1]); c.set_source_rgb(*col); c.set_line_width(6+k*.15); c.set_line_cap(1); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
def plain(c,col=BG): c.set_source_rgb(*col); c.paint()
def talk(i,t): s=SEG[i]; return 1 if s["t"]<t<s["t"]+s["d"]-.08 else 0
def two(c,i,t,u,you,dad,zoom=1,fx=540,fy=900):
    c.save(); c.translate(540,900); c.scale(zoom,zoom); c.translate(-fx,-fy); room(c,t)
    person(c,300,1420,1.05,YOU,t,1,cap=True,**you); person(c,785,1420,1.18,DAD,t,-1,tie=True,**dad)
    tag(c,"You",300,665,YOU); tag(c,"Dad",785,585,DAD); c.restore()
def scene(c,i,t):
    u=t-ST[i]; d=EN[i]-ST[i]; p=back(u/.25)
    if i==0:
        plain(c); spiral(c,540,880,t); yes=t>2.0
        person(c,540,1560,1.65,DAD,t,-1,tie=True,mood="angry" if not yes else "happy",pose="cross" if not yes else "shrug")
        # NO flips into YES as the line says it
        a=.12*math.sin(t*5)
        text(c,"NO" if not yes else "YES",540,420,300,RED if not yes else GRN,"Anton",ol=16,sc=back((t+.35)/.3) if not yes else back((t-2)/.25),rot=a*.5)
    elif i==1: two(c,i,t,u,dict(mood="sly",pose="think"),dict(pose="idle"),1+.05*u/d); bill(c,300,440,.95*p,"$20",.05*math.sin(t*4))
    elif i==2: two(c,i,t,u,dict(talk=talk(i,t),pose="ask",mood="happy"),dict(),1.12,470,900); bubble(c,"$20?",330,420,p,-1)
    elif i==3: two(c,i,t,u,dict(mood="sad"),dict(talk=talk(i,t),mood="angry",pose="cross"),1.32,680,870); bubble(c,"NO.",560,300,p,1,RED,WH,150)
    elif i==4: two(c,i,t,u,dict(mood="sad",pose="shrug"),dict(mood="angry",pose="cross")); bill(c,400,440,1.1,"$20",-.05); k=cl((u-.55)/.2); c.set_source_rgb(*RED); c.set_line_width(30); c.set_line_cap(1); c.move_to(220,330); c.line_to(220+360*k,330+220*k); c.stroke()
    elif i==5:
        two(c,i,t,u,dict(mood="sly",pose="think"),dict()); k=lerp(.6,2.6,sm((u-.4)/1.4)); bill(c,540,440,k,"$100",.03*math.sin(t*14)*k)
    elif i==6: two(c,i,t,u,dict(talk=talk(i,t),pose="ask",mood="happy"),dict(),1.12,470,900); bubble(c,"$100?!",370,400,p,-1,size=150)
    elif i==7: sh=8*math.sin(t*60)*max(0,1-u/.5); two(c,i,t,u,dict(mood="sly"),dict(talk=talk(i,t),mood="angry",pose="stop"),1.32,690+sh,870); bubble(c,"NO WAY!",540,300,p,1,RED,WH,140)
    elif i==8: two(c,i,t,u,dict(mood="sly",pose="think"),dict(mood="angry",pose="cross"),lerp(1,1.6,sm(u/.7)),lerp(540,390,sm(u/.7)),lerp(900,860,sm(u/.7))); text(c,"PERFECT.",540,380,170,YOU,"Anton",ol=12,sc=p)
    elif i==9:
        two(c,i,t,u,dict(mood="sad",pose="shrug"),dict(mood="n",pose="cross")); k=sm((u-.3)/.7); bill(c,540,440,lerp(1.9,.8,k),"$100" if k<.5 else "$20")
    elif i==10: two(c,i,t,u,dict(talk=talk(i,t),pose="ask",mood="sad"),dict(pose="think"),1.12,470,900); bubble(c,"JUST $20?",400,420,p,-1)
    elif i==11: two(c,i,t,u,dict(mood="happy",pose="wave" if u>.6 else "idle"),dict(talk=talk(i,t),mood="n",pose="ask" if u>.5 else "think"),1.18,600,880); bubble(c,"FINE.",560,310,back((u-.4)/.25) if u>.4 else .001,1,GRN,LINE,150)
    elif i==12:
        m=2.35
        if u<m:
            plain(c,hx("1D2A4A")); box(c,0,1300,W,700,0,hx("142038")); box(c,130,1300-820*sm(u/.5),440,820*sm(u/.5)+2,24,RED); text(c,"$100",350,900,170,WH,"Anton",a=cl((u-.3)/.2))
            k=back((u-.95)/.3) if u>.95 else .001; box(c,770-85*k,1300-164*k,170*k,166*k,20,GRN); text(c,"$20",770,1245,74,LINE,"Anton",sc=k)
            if u>1.4: text(c,"tiny",770,1085,80,GRN,sc=back((u-1.4)/.25),rot=-.08)
        else:
            v=u-m; plain(c,hx("2A1F45")); spiral(c,540,700,-t*.4,.16); person(c,270,1360,1.0,YOU,t,1,cap=True,mood="sad" if v<1.4 else "happy",pose="ask"); person(c,810,1360,1.12,DAD,t,-1,tie=True,pose="idle" if v<1.5 else "ask",mood="n")
            for t0,x0,x1,y,s,col in((.2,330,750,480,"I gave in",YOU),(1.6,750,330,620,"your turn",DAD)):
                k=sm((v-t0)/.6)
                if k>0:
                    xx=lerp(x0,x1,k); q=1 if x1>x0 else -1; seg(c,[(x0,y),(xx,y)],20,col); c.move_to(xx+q*52,y);c.line_to(xx,y-38);c.line_to(xx,y+38);c.close_path();c.set_source_rgb(*col);c.fill(); text(c,s,540,y-40,60,col,a=k)
    elif i==13:
        plain(c,hx("2A1F45")); ang=1-sm((u-.75)/.18); sh=0 if u<.93 else 18*math.sin(u*80)*max(0,1-(u-.93)/.35); c.save(); c.translate(sh,0)
        person(c,540,1420,1.15,DAD,t,-1,tie=True,mood="angry",pose="stop") if ang>0.02 else None
        box(c,0,1400,W,600,0,hx("1B1430")); 
        for x,y,w,h in((230,440,40,970),(810,440,40,970),(230,420,620,40)): box(c,x,y,w,h,6,hx("7A4B2E"))
        w=lerp(540,70,ang); box(c,270,460,w,945,4,hx("B9703F")); 
        if ang<.5: 
            for yy in(520,960): box(c,330,yy,w-120,360,14,hx("A05E33"))
            c.arc(270+w-45,930,22,0,7); c.set_source_rgb(*YOU); c.fill()
        c.restore()
        if u>.93: text(c,"DOOR IN",540,780,190,WH,"Anton",ol=14,sc=back((u-.93)/.2),rot=-.05); text(c,"THE FACE",540,990,190,RED,"Anton",ol=14,sc=back((u-1.03)/.2) if u>1.03 else .001,rot=-.05)
    elif i in(14,15):
        plain(c,hx("142A33")); n0=17; f=sm((u-(3.3 if i==14 else 1.9))/1.0); n=round(n0*f) if i==14 else round(lerp(17,50,f)); col=YOU if i==14 else GRN
        text(c,"1975 EXPERIMENT",540,270,64,GREY if 0 else hx("8FC7C9")); text(c,"Normal favor" if i==14 else "After a huge request",540,350,56,WH)
        for k in range(100):
            x=195+(k%10)*76.6; y=475+(k//10)*82; on=(k*37)%100<n; e=1 if i==15 else back((u-.2-k*.006)/.25) if u>.2+k*.006 else .001
            c.save(); c.translate(x,y); c.scale(e,e); c.arc(0,-14,14,0,7); c.set_source_rgb(*(col if on else hx("31525C"))); c.fill(); c.arc(0,30,23,math.pi,2*math.pi); c.fill(); c.restore()
        text(c,f"{n}% said yes",540,1405,120,col,"Anton",sc=1+.1*max(0,1-abs(f-1)*12)*(f>0))
    elif i==16:
        plain(c,hx("3A1830")); spiral(c,540,1000,t*.5,.14,RED); person(c,540,1420,1.15,YOU,t,1,cap=True,mood="angry" if u<1.6 else "sly",pose="stop" if u<3 else "think"); tag(c,"You",540,650,YOU)
        k=back((u-.2)/.25) if u>.2 else .001; a=u>3.1; bill(c,270,380,1.0*k*(1 if not a else .8),"$100",-.08,RED); bill(c,800,380,(1.0 if not a else 1.25)*k,"$20",.06)
        z=cl((u-2.0)/.25); c.set_source_rgb(*WH); c.set_line_width(26); c.set_line_cap(1)
        if z: c.move_to(130,290); c.line_to(130+280*z,290+180*z); c.stroke()
    else: 
        plain(c); spiral(c,540,880,t); person(c,540,1560,1.65,YOU,t,1,cap=True,mood="happy",pose="wave"); text(c,"FOLLOW",540,330,210,YOU,"Anton",ol=14,sc=p)
CAP=[]
KEY={"yes":GRN,"no":RED,"$20":GRN,"$20?":GRN,"$100":RED,"$100?":RED,"$100,":RED,"17%":YOU,"50%":GRN,"face":RED,"tiny":GRN,"trick":YOU,"perfect":YOU,"follow":YOU,"big":RED,"second":GRN,"wrong":RED}
for s in SEG:
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(cur)>=3 or len(" ".join(cur+[w]))>15 or cur[-1][-1] in ".,?!"): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur); wt=[sum(len(w)+1.2+(5 if w[0]=="$" or w[-1:]=="%" else 0)+(12 if "1975" in w else 0) for w in q)+(3.5 if q[-1][-1] in ".,?!" else 0) for q in g]; tt=s["t"]
    for q,x in zip(g,wt): dd=s["d"]*x/sum(wt); CAP.append((tt,tt+dd,q)); tt+=dd
def draw(t):
    f=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(f); i=max(k for k in range(len(ST)) if t>=ST[k]); c.save(); scene(c,i,t); c.restore()
    for a,b,q in CAP:
        if a<=t<b+.05 and not any(a2<=t for a2,_,_ in CAP if a2>a):
            size=92; c.select_font_face("Poppins",0,1); c.set_font_size(size); ws=[c.text_extents(w+" ")[4] for w in q]; tw=sum(ws)-c.text_extents(" ")[4]; z=min(1,900/tw)*(.86+.14*back((t-a)/.12))
            c.save(); c.translate(540,1545); c.scale(z,z); x=-tw/2
            for w,ww in zip(q,ws): text(c,w,x,0,size,KEY.get(w.lower().strip(".,?!") if w[0]!="$" else w.strip("?.,!"),WH),anchor=0,ol=13); x+=ww
            c.restore()
    a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4); return cv2.cvtColor(a,cv2.COLOR_BGRA2RGB)
def audio():
    v,sr=sf.read("voice.wav"); n=int(T*sr); v=np.pad(v,(0,max(0,n-len(v))))[:n]; o=np.zeros(n+sr*3); q=lambda d:np.arange(int(sr*d))/sr; g=np.random.default_rng(2)
    def add(t,s,a): k=max(0,int(t*sr)); o[k:k+len(s)]+=s[:len(o)-k]*a
    fr=lambda m:440*2**((m-69)/12); ch=[(45,57,60,64),(41,53,57,60),(38,50,53,57),(40,52,56,59)]
    for b in range(int(T/3.2)+1):
        x=q(3.5); e=np.minimum(1,x/.6)*np.minimum(1,(3.5-x)/.6)
        for m in ch[b%4]: add(b*3.2,(np.sin(2*np.pi*fr(m)*x)+.3*np.sin(2*np.pi*fr(m)*2.003*x))*e,.022)
        for k in range(8): x2=q(.5); add(b*3.2+k*.4,np.sin(2*np.pi*fr(ch[b%4][1+(k*2)%3]+12)*x2)*np.exp(-x2*9),.022); z=q(.04); add(b*3.2+k*.4,np.diff(g.normal(size=len(z)+1))*np.exp(-z*110),.012)
    wh=lambda:np.convolve(g.normal(size=int(sr*.3)),np.ones(8)/8,'same')*np.sin(np.pi*q(.3)/.3)**2
    pop=lambda:np.sin(2*np.pi*(350*q(.1)+2500*q(.1)**2))*np.exp(-q(.1)*25)
    thud=lambda:np.sin(2*np.pi*(45*q(.5)+5*(1-np.exp(-q(.5)*25))))*np.exp(-q(.5)*9)
    for i in range(1,18): add(ST[i]-.08,wh(),.22)
    for i in(2,3,6,7,10): add(ST[i]+.03,pop(),.2)
    add(2,pop(),.3); add(ST[3]+.05,thud(),.35); add(ST[7]+.05,thud(),.4); add(ST[13]+.93,thud(),.9); add(ST[13]+.93,g.normal(size=int(sr*.12))*np.exp(-q(.12)*40),.2)
    for m,k in((76,0),(81,.09)): x=q(.6); add(ST[11]+.45+k,np.sin(2*np.pi*fr(m)*x)*np.exp(-x*7),.12); add(ST[15]+2.9+k,np.sin(2*np.pi*fr(m)*x)*np.exp(-x*7),.12)
    m=v*.95+o[:n]; m[-sr//3:]*=np.linspace(1,0,sr//3); m=np.tanh(m*1.25); sf.write("mix.wav",m/abs(m).max()*.9,sr)
if sys.argv[1]=="stills":
    P=[(0,.3),(0,2.6),(1,1),(2,.8),(3,.4),(4,1.2),(5,2),(6,1),(7,.8),(8,1.2),(9,1.2),(10,.9),(11,.9),(12,1.8),(12,4.6),(13,.4),(13,1.6),(14,5),(15,3.3),(16,2.6),(17,.9)]
    im=[cv2.resize(draw(ST[a]+b),(270,480),interpolation=cv2.INTER_AREA) for a,b in P]; cv2.imwrite("s.jpg",cv2.cvtColor(np.vstack([np.hstack(im[k:k+7]) for k in(0,7,14)]),cv2.COLOR_RGB2BGR))
else:
    audio(); out="How to get a yes - psychology trick.mp4"
    p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i mix.wav -af apad -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t {T+.4} tmp.mp4".split(),stdin=subprocess.PIPE)
    for n in range(int(T*FPS)): p.stdin.write(draw(n/FPS).tobytes())
    th=cv2.cvtColor(cv2.imread('Thumbnail - How to get a yes.png'),cv2.COLOR_BGR2RGB).tobytes()
    for n in range(14): p.stdin.write(th)
    p.stdin.close(); assert p.wait()==0; os.rename("tmp.mp4",out)
