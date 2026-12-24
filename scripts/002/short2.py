import sys,json,os
argv=sys.argv; src=open("/home/claude/mind-swirl/scripts/mind.py").read().split('CAP=[]')[0]; exec(src)
fs=open("/home/claude/long1/film.py").read(); 
MAYA,LEO,HAIR=hx("FF8FA3"),hx("3FC1B0"),hx("5A2350"); ORG,PNK,VIO,SKY=hx("FF9B54"),hx("FF4F8B"),hx("7B61FF"),hx("6FC3FF")
exec(fs[fs.index("def hero("):fs.index("class cam:")]); exec(fs[fs.index("def rays("):fs.index("# ---- people")].replace("cx=960,cy=560","cx=540,cy=900"))
SG=J["seg"]; ID={s["id"]:k for k,s in enumerate(SG)}; ST=[max(0,s["t"]-.08) for s in SG]; ST[0]=0; EN=ST[1:]+[T]; at=lambda i:SG[ID[i]]["t"]
def grad(c,a,b):
    g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint()
def park(c,t):
    grad(c,"8FD8FF","DFF6FF"); c.arc(860,560,80,0,7); c.set_source_rgb(*hx("FFE27A")); c.fill()
    for x,s in((120,1),(960,1.2)): box(c,x-22*s,900,44*s,480,8,hx("8A5A36")); [ (c.arc(x+dx*s,860+dy*s,120*s,0,7),c.set_source_rgb(*hx("5CBF6A")),c.fill()) for dx,dy in((0,0),(-80,70),(80,70))]
    box(c,-10,1340,1100,700,0,hx("6FCB6B")); box(c,-10,1340,1100,10,0,LINE,.5)
def yard(c,t):
    grad(c,"FFC27A","FFE8BF"); box(c,-10,820,1100,540,0,hx("D9775A")); 
    for r in range(8):
        for k in range(9): box(c,k*140-(r%2)*70,830+r*66,130,58,4,hx("E48A6C"))
    box(c,840,520,16,840,0,hx("5B5985")); box(c,730,480,240,170,10,WH); box(c,800,540,100,80,4,RED); box(c,806,546,88,68,4,WH); box(c,-10,1340,1100,700,0,hx("9A8FB0")); box(c,-10,1340,1100,10,0,LINE,.5)
def room2(c,t):
    grad(c,"3B2A6B","6A3F8F"); 
    for k in range(9): c.arc(60+k*120,560+30*math.sin(k*1.5),13,0,7); c.set_source_rgb(*[YOU,PNK,GRN,SKY][(k+int(t*2))%4]); c.fill()
    box(c,90,700,250,190,14,LINE); box(c,104,714,222,162,8,hx("FF9B54")); box(c,-10,1340,1100,700,0,hx("2B1D4F")); box(c,-10,1340,1100,10,0,LINE,.5)
def door(c,t,op):
    grad(c,"2B3156","454E80"); box(c,-10,1340,1100,700,0,hx("5A3F3A")); box(c,-10,1340,1100,10,0,LINE,.5)
    box(c,560,560,440,790,8,hx("7A4B2E")); box(c,590,590,380,760,4,hx("0F1430"))
    if op>.02:
        c.save(); c.rectangle(590,590,380,760); c.clip(); c.set_source_rgba(.75,.85,1,.6); c.set_line_width(4)
        for k in range(26): x=590+(k*97)%380; y=590+(k*131+t*1300)%760; c.move_to(x,y); c.line_to(x-8,y+40)
        c.stroke(); leo(c,790,1350,1.12,t,-1,mood="happy",talk=1 if at("g1")<t<at("g1")+1.6 else 0); c.restore()
        box(c,575,1080,110,80,16,WH); c.set_source_rgba(1,1,1,.5); c.set_line_width(8)
        for k in range(3): c.move_to(600+k*28,1065); c.curve_to(585+k*28,1040,615+k*28,1025,600+k*28,1000+6*math.sin(t*4+k)); c.stroke()
    w=380*(1-.86*op); box(c,590,590,w,760,4,hx("B9703F")); 
    if op<.5: c.arc(590+w-40,980,18,0,7); c.set_source_rgb(*YOU); c.fill()
def count(c,n,u,col=YOU):
    s=f"{int(n)}"; box(c,190,170,700,300,50,LINE); text(c,s,540,385,230,col,"Anton",sc=1+.12*max(0,1-abs(u)/.2)); text(c,"HOURS" if int(n)!=1 else "HOUR",540,447,50,WH)
def scene(c,i,t):
    q=SG[i]["id"]; u=t-ST[i]; d=EN[i]-ST[i]; s=SG[i]; k=1 if s["t"]<t<s["t"]+s["d"]-.06 else 0; v=lambda w:k if s["who"]==w else 0
    if q=="a":
        park(c,t); box(c,140,1130,800,34,12,hx("C98B4E")); box(c,200,1160,30,190,4,hx("8A5A36")); box(c,850,1160,30,190,4,hx("8A5A36"))
        z=1; n=200*sm((u-1.9)/1.3) if u>1.9 else 0
        hero(c,290,1375,1.06,t,-1,spin=3,mood="sad"); leo(c,800,1375,1.08,t,1,mood="n"); count(c,n,u-3.2,GRN if n>=200 else YOU)
        if u<1.9: text(c,"STRANGER",800,640,92,WH,"Anton",ol=12,sc=back((u+.3)/.25),rot=.06); c.set_source_rgb(*WH); c.move_to(770,668); c.line_to(830,668); c.line_to(800,710); c.close_path(); c.fill()
    elif q[0]=="b":
        park(c,t); hero(c,290,1375,1.06,t,1,mood="n",talk=v("Y")); leo(c,800,1375,1.08,t,-1,mood="n",talk=v("L"),pose="ask" if v("L") else "idle"); count(c,1,t-at("b"))
        if q=="b2" and u>1.3: text(c,"...",540,900,200,WH,"Anton",ol=14)
    elif q[0]=="c":
        yard(c,t); count(c,lerp(1,50,sm((t-at("c"))/.8)),t-at("c")-.8); b=abs(math.sin(t*5))*330
        hero(c,290,1375,1.06,t,1,mood="happy" if q!="c2" else "angry",talk=v("Y"),pose="cross" if q=="c2" else "idle"); leo(c,800,1375,1.08,t,-1,mood="happy",talk=v("L"),pose="wave" if q!="c2" else "shrug")
        if q=="c": c.arc(545,1310-b,46,0,7); c.set_source_rgb(*ORG); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke()
        if q=="c1": bubble(c,"STEVE!",740,588,back(u/.2),1,WH,LINE,110)
    elif q[0]=="d":
        room2(c,t); count(c,lerp(50,90,sm((t-at("d"))/.8)),t-at("d")-.8); L=q=="d2"; j=abs(math.sin(t*16))*22 if L else 0
        hero(c,290,1375-j,1.06,t,1,spin=4 if L else 1,mood="happy",talk=v("Y"),pose="stop" if L else "idle"); leo(c,800,1375-(22-j if L else 0),1.08,t,-1,mood="sly" if not L else "happy",talk=v("L"),pose="think" if q=="d1" else "idle")
        if q in("d1","d2"): bubble(c,"BANANA",760,588,back((t-at("d1"))/.2),1,YOU,LINE,110)
        if L: text(c,"HA HA",270,650,100,WH,"Anton",ol=12,rot=-.15+.05*math.sin(t*20)); text(c,"HA",560,820,90,PNK,"Anton",ol=12,rot=.1)
    elif q=="e":
        rays(c,"5D7BFF","16205C",t); text(c,"HOW LONG IT TAKES",540,300,110,WH,"Anton",ol=12)
        for n,(a,h,col,t0) in enumerate((("CASUAL FRIEND",50,SKY,.4),("FRIEND",90,YOU,1.2),("CLOSE FRIEND",200,GRN,3.6))):
            g=sm((u-t0)/.6); y=470+n*280; text(c,a,110,y,64,WH,"Anton",0,a=cl((u-t0)*4)); box(c,110,y+30,max(2,860*h/215*g),130,24,col); text(c,f"{h}{'+' if h>=200 else ''} h",140,y+128,96,LINE,"Anton",0,a=cl((g-.6)*3))
        text(c,"Hall, 2018",540,1370,46,hx("B9C6FF"))
    elif q=="f":
        h=2.7
        for n in(0,1):
            on=(u<h)==(n==0); y0=n*730; c.save(); c.rectangle(0,y0,W,730 if n==0 else 1200); c.clip(); c.set_source_rgb(*hx("39406B" if n==0 else "F2784B")); c.paint()
            y=y0+(705 if n==0 else 690)
            if n==0: hero(c,300,y,.74,t,1,mood="sad"); leo(c,780,y,.74,t,-1,mood="n"); box(c,120,y-190,840,24,8,hx("C98B4E")); [box(c,x,y-270,150,80,8,WH) for x in(330,600)]; text(c,"COUNTS LESS",540,y0+150,104,WH,"Anton",ol=10,sc=back((u-1.0)/.2) if u>1 else .001)
            else: jj=abs(math.sin(t*9))*40*(u>h); hero(c,300,y-jj,.74,t,1,spin=3,mood="happy",pose="wave"); leo(c,780,y-40*(u>h)+jj,.74,t,-1,mood="happy",pose="wave"); text(c,"COUNTS MORE",540,y0+150,104,YOU,"Anton",ol=10,sc=back((u-h)/.2) if u>h else .001)
            if not on: c.set_source_rgba(.05,.05,.1,.45 if u>.2 else 0); c.paint()
            c.restore()
        box(c,0,722,W,16,0,LINE)
    elif q in("g","g1"):
        op=sm((t-at("g1")+.45)/.35); door(c,t,op); hero(c,270,1375,1.06,t,1,spin=.3 if op<.5 else 2,mood="sad" if op<.6 or q=="g" else "happy"); count(c,lerp(90,200,sm((t-at("g"))/1.0)),t-at("g")-1,GRN)
        if op<.3 and t>at("g1")-.95: text(c,"KNOCK KNOCK",760,540,80,WH,"Anton",ol=12,rot=.05*math.sin(t*40))
    elif q=="h":
        rays(c,"FFB347","A03A5C",t); hero(c,310,1400,1.1,t,1,mood="happy"); leo(c,790,1400,1.12,t,-1,mood="happy"); box(c,480,1000,130,90,18,WH); text(c,"SOUP",545,1062,44,LINE,"Anton")
        text(c,"NOT LUCK.",540,330,190,WH,"Anton",ol=14,sc=back((u-.3)/.2) if u>.3 else .001); text(c,"200 HOURS",540,560,220,YOU,"Anton",ol=14,sc=back((u-1.5)/.2) if u>1.5 else .001,rot=-.04)
    else:
        rays(c,"2ED6A1","0B4B4F",t); hero(c,310,1400,1.1,t,1,mood="happy",pose="wave"); leo(c,790,1400,1.12,t,-1,mood="happy",pose="wave"); 
        text(c,"SEND THIS",540,330,190,WH,"Anton",ol=14,sc=back(u/.2)); text(c,"TO YOUR 200",540,540,160,YOU,"Anton",ol=14,sc=back((u-.5)/.2) if u>.5 else .001)
def cover(c):
    # top: strangers, cold and far apart. bottom: best friends, warm and close
    M=930
    c.save(); c.rectangle(0,0,W,M); c.clip(); g=C.LinearGradient(0,0,0,M); g.add_color_stop_rgb(0,*hx("5F7391")); g.add_color_stop_rgb(1,*hx("2C3A57")); c.set_source(g); c.paint()
    hero(c,170,1190,1.25,1.1,-1,mood="sad",pose="cross"); leo(c,915,1200,1.25,1.1,1,mood="n",pose="cross"); text(c,"...",540,800,150,WH,"Anton",ol=12); c.restore()
    c.save(); c.rectangle(0,M,W,H-M); c.clip(); g=C.RadialGradient(540,1450,60,540,1450,1000); g.add_color_stop_rgb(0,*hx("FFE14D")); g.add_color_stop_rgb(1,*hx("FF5A3C")); c.set_source(g); c.paint()
    for k in range(16):
        q=k*math.pi/8; c.move_to(540,1450); c.line_to(540+1600*math.cos(q),1450+1600*math.sin(q)); c.line_to(540+1600*math.cos(q+.18),1450+1600*math.sin(q+.18)); c.close_path(); c.set_source_rgba(1,1,1,.16); c.fill()
    leo(c,740,2270,1.72,1.1,-1,mood="happy"); hero(c,345,2260,1.72,1.1,1,mood="happy")
    # arms round each other's shoulders
    seg(c,[(600,1650),(420,1590),(215,1660)],74,tuple(min(1,v*1.1) for v in LEO)); seg(c,[(480,1700),(700,1650),(850,1705)],74,hx("FFDC44"))
    c.restore()
    box(c,0,M-11,W,22,0,WH)
    text(c,"HOUR 1",540,330,230,WH,"Anton",ol=20,rot=-.03)
    c.save(); c.translate(540,1090); c.rotate(-.03); box(c,-450,-150,900,250,40,LINE); text(c,"HOUR 200",0,68,220,YOU,"Anton"); c.restore()
KEY={"200":GRN,"50":YOU,"90":YOU,"best":YOU,"banana":YOU,"steve":RED,"soup":YOU,"luck":RED,"joking":GRN,"stranger":SKY}; CAP=[]
for s in SG:
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(cur)>=3 or len(" ".join(cur+[w]))>16 or cur[-1][-1] in ".,?!"): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur); wt=[sum(len(w)+1.2+(8 if w.strip(".,")=="200" else 0) for w in x)+(3.5 if x[-1][-1] in ".,?!" else 0) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
def draw(t):
    f=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(f)
    if t>=T: cover(c)
    else:
        i=max(k for k in range(len(ST)) if t>=ST[k]); c.save(); scene(c,i,t); c.restore()
        for a,b,x,wh in CAP:
            if a-.03<=t<b+.03:
                c.select_font_face("Poppins",0,1); c.set_font_size(92); ws=[c.text_extents(w+" ")[4] for w in x]; tw=sum(ws)-c.text_extents(" ")[4]; z=min(1,900/tw)*(.86+.14*back((t-a)/.12)); c.save(); c.translate(540,1545); c.scale(z,z); X=-tw/2
                for w,ww in zip(x,ws): text(c,w,X,0,92,KEY.get(w.lower().strip(".,?!"),{"N":WH,"Y":YOU,"L":hx("7FE3D5")}[wh]),anchor=0,ol=13); X+=ww
                c.restore(); break
    a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4); return cv2.cvtColor(a,cv2.COLOR_BGRA2RGB)
def audio():
    m=open("/home/claude/long1/music.py").read(); m=m[:m.index("part(0,")]; e={}; exec(m,e); e["at"]=at
    add,part,mus,fx,q,sr,N=[e[k] for k in("add","part","mus","fx","q","sr","N")]; Cj=[(48,55,60,64),(57,60,64,69),(53,57,60,65),(55,59,62,67)]; Dq=[(50,57,60,65),(55,59,62,65),(48,55,59,64),(57,61,64,67)]
    part(0,at("b")-.1,120,Cj,"fun",3); part(at("c"),at("d1")-.1,120,Cj,"fun",3); part(at("d2"),at("g")-.1,116,Cj,"fun",5); part(at("g")+.2,at("g1")-1,66,Dq,"warm",-2); part(at("g1"),T+.4,78,Cj,"warm",3,1.25)
    ir=e["g"].normal(size=int(sr*1.4))*np.exp(-q(1.4)*4.2); ir/=np.sqrt((ir**2).sum()); M=mus+.2*e["fftconvolve"](mus,ir)[:len(mus)]
    noise=e["noise"]; wh=noise(.3,0,500,5000)*np.sin(np.pi*q(.3)/.3)**2; pop=np.sin(2*np.pi*(380*q(.1)+2600*q(.1)**2))*np.exp(-q(.1)*24); thud=np.sin(2*np.pi*(44*q(.5)+5*(1-np.exp(-q(.5)*22))))*np.exp(-q(.5)*8)
    add(fx,0,thud,.5); add(fx,0,pop,.2)
    for i in("b","c","d","e","f","g","h","i"): add(fx,at(i)-.12,wh,.06)
    for i,n in(("a",26),("c",12),("d",12),("g",14)):
        for k in range(n): add(fx,at(i)+(1.85 if i=="a" else 0)+k*(1.3/n if i=="a" else .8/n),e["pluck"](84,.05),.06)
    for i in("c1","d1"): add(fx,at(i),pop,.2)
    for k in range(6): add(fx,at("b2")+1.25+k*.09,e["pluck"](96+(k%2),.06),.03)
    for k in range(2): add(fx,at("g1")-.9+k*.2,thud[:int(sr*.12)],.6)
    add(fx,at("g1")-.4,noise(.9,3,900,7000),.05)
    for k,x in enumerate((72,76,79,84)): add(fx,at("g1")+1.7+k*.09,e["piano"](x,.7),.09)
    add(fx,at("h")+1.4,thud,.4)
    v,_=sf.read("voice.wav"); n=int((T+.45)*sr); v=np.pad(v,(0,n))[:n]; env=np.sqrt(e["fftconvolve"](v**2,np.ones(int(sr*.25))/int(sr*.25),'same').clip(0)); o=v+M[:n]*(1-.45*np.minimum(1,env/.05))*.85+fx[:n]; o[-int(sr*.4):]*=np.linspace(1,0,int(sr*.4)); o=np.tanh(o*1.5); sf.write("mix.wav",o/abs(o).max()*.9,sr)
if argv[1]=="cover":
    f=C.ImageSurface(C.FORMAT_RGB24,W,H); cover(C.Context(f)); a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; cv2.imwrite("Thumbnail - Hour 1 vs Hour 200.png",a)
    p=np.full((1000,760,3),25,np.uint8); p[20:980,20:560]=cv2.resize(a,(540,960),interpolation=3); p[20:270,590:731]=cv2.resize(a,(141,250),interpolation=3); cv2.imwrite("cv.jpg",p)
elif argv[1]=="stills":
    ts=[0,1.2,3.2]+[ST[k]+(EN[k]-ST[k])*.75 for k in range(1,len(ST))]+[at("g1")-.7,T]; im=[cv2.resize(draw(x),(270,480),interpolation=cv2.INTER_AREA) for x in ts]
    while len(im)%7: im.append(np.zeros_like(im[0]))
    cv2.imwrite("s.jpg",cv2.cvtColor(np.vstack([np.hstack(im[k:k+7]) for k in range(0,len(im),7)]),cv2.COLOR_RGB2BGR))
else:
    audio(); out="200 hours until best friends.mp4"
    p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i mix.wav -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest tmp.mp4".split(),stdin=subprocess.PIPE)
    for n in range(int((T+.45)*30)): p.stdin.write(draw(n/30).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename("tmp.mp4",out)
