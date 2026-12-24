import sys; sys.argv=["x"]+sys.argv[1:]
from shoot import *
src=open("/home/claude/mind-swirl/scripts/mind.py").read().split('CAP=[]')[0].replace('open("tl.json")','open("/home/claude/sec/tl.json")'); exec(src)
W,H=1920,1080; J=json.load(open("tl.json")); SG=J["seg"]; T=J["T"]; AT={i:a for i,a in CUT}; LN={s["id"]:s for s in SG}
yy,xx=np.mgrid[0:H,0:W]; VG=np.clip(1.06-.42*(((xx/W-.5)*1.15)**2+((yy/H-.5)*1.0)**2)*2,0,1); VG=np.repeat((VG*255).astype(np.uint8)[...,None],3,2)
CAP=[]
for s in SG:
    g=[];cur=[]
    for w in s["text"].split():
        if cur and (len(" ".join(cur+[w]))>42 or (cur[-1][-1] in ".?!" and len(" ".join(cur))>12)): g.append(cur);cur=[]
        cur.append(w)
    g.append(cur)
    if len(g)>1 and len(g[-1])<=2 and len(' '.join(g[-2]+g[-1]))<54: q_=g.pop(); g[-1]+=q_
    wt=[sum(len(w)+1.3+4*(w[-1] in ".?!")+2*(w[-1]==",")+(9 if w.strip(".,").isdigit() else 0) for w in x) for x in g]; tt=s["t"]
    for x,z in zip(g,wt): dd=s["d"]*z/sum(wt); CAP.append((tt,tt+dd,x,s["who"])); tt+=dd
fade=lambda t,a,b,f=.35:cl(min((t-a)/f,(b-t)/f))
def overlay(c,t):
    k=at(t); i,a=CUT[k]; u=t-a; e=END[k]
    def big(s,x,y,size,col=WH,a_=1,anchor=.5,font="Anton"):
        if a_>0: text(c,s,x+3,y+5,size,LINE,font,anchor,a=a_*.55); text(c,s,x,y,size,col,font,anchor,a=a_)
    def day(n,t0,t1): 
        q=fade(t,t0,t1)
        if q>0: big("DAY",90,150,44,WH,q*.85,0); big(str(n),90,262,118,YOU,q,0)
    day(1,AT["a1"]+.3,AT["a6"]); day(21,AT["c1"]+.2,AT["c4"]-.1); day(66,AT["c6"]+.2,AT["d1"]-.3); day(112,AT["d2"]+.1,AT["d4"]-.1); day(240,AT["e1"]+.1,AT["f1"]-.2); day(365,AT["f1"]+.2,AT["f3"]-.1)
    if i=="h1": q=fade(t,.0-.35,e); big(str(max(1,int(1+364*sm(u/2.6)))),1790,300,190,YOU,q,1); big("DAYS",1790,372,54,WH,q,1)
    if i=="h2":
        for n,(s,t0) in enumerate((("NO POSTS",.0),("NO PHOTOS",.95),("NOT ONE WORD",1.85))): big(s,1800,330+n*150,120,(WH,WH,YOU)[n],cl((u-t0)/.15),1)
    if i=="h4": q=fade(t,a+.9,e+.1,.5); big("1 YEAR IN SECRET",960,250,170,YOU,q)
    if i=="b1":
        if u<3.2: big("REAL STUDY, 2009",960,170,80,WH,fade(t,a+.3,a+3.2))
        elif u<6.4: big("PLANS READ",1610,250,100,RED,cl((u-3.7)/.2)); big("BY SOMEONE",1610,345,76,WH,cl((u-3.9)/.2))
        else: big("PLANS READ",480,300,110,DAD,cl((u-7.2)/.2)); big("BY NOBODY",480,400,80,WH,cl((u-7.4)/.2))
    if i=="b2": big("WHO WORKED LONGER?",960,190,120,WH,cl((u-2.2)/.2)); big("NOTICED",560,930,64,RED,cl(u/.3)); big("UNNOTICED",1370,930,64,DAD,cl(u/.3))
    if i=="b4": big("APPLAUSE COMES TOO EARLY",960,170,96,YOU,fade(t,a+1.2,e))
    if i=="c5": big("66 DAYS",960,860,170,YOU,fade(t,a+3.0,e-.1)); big("ON AVERAGE",960,935,56,WH,fade(t,a+3.2,a+6.4)); big("FROM 18 TO MUCH MORE",960,935,56,WH,fade(t,a+6.6,e-.1))
    if i=="d5": big("RESTING ISN'T QUITTING",960,880,110,YOU,fade(t,a+.3,e-.1))
    if i=="g2": big("SOMEONE WHOSE",430,300,76,WH,cl((u-3.8)/.2)); big("OPINION MATTERS",430,400,100,YOU,cl((u-4.4)/.2))
    if i=="g3": big("TELL THE RIGHT ONE",960,180,120,YOU,fade(t,a+1.4,e))
    if i=="g4": big("ONE SMALL LIGHT",1350,500,120,YOU,fade(t,a+2.4,e))
    if i=="g6": big("subscribe.",1010,210,96,WH,cl((u-.2)/.4),.5,"Poppins"); big("(quietly)",1010,300,60,YOU,cl((u-1.0)/.4),.5,"Poppins")
    for a0,b0,x,wh in CAP:
        if a0-.03<=t<b0+.03:
            s=" ".join(x); c.select_font_face("Poppins",0,1); c.set_font_size(50); w=c.text_extents(s)[4]; box(c,960-w/2-26,994,w+52,70,18,LINE,.6); text(c,s,960,1046,50,{"N":WH,"Y":YOU,"L":hx("7FE3D5")}[wh]); break
def grade(x,t):
    if x.shape[1]!=W: x=cv2.resize(x,(W,H),interpolation=cv2.INTER_CUBIC); x=cv2.addWeighted(x,1.25,cv2.GaussianBlur(x,(0,0),1.3),-.25,0)
    q=cv2.resize(x,(W//8,H//8),interpolation=cv2.INTER_AREA); day=CUT[at(t)][0]; day=day[0] in 'f' or day in('g1','g3','g5','g6','e1','e2','h3','c1','c2','c3'); b=cv2.subtract(q,np.full_like(q,225 if day else 190)); b=cv2.addWeighted(cv2.GaussianBlur(b,(0,0),4),.5 if day else 1.0,cv2.GaussianBlur(b,(0,0),13),.4 if day else 1.0,0); x=cv2.add(x,cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)); x=cv2.multiply(x,VG,scale=1/255)
    f=1.0
    for i,d in (("h4",.3),("a1",.45),("f1",.35),("g1",.0)):
        if d and abs(t-AT[i])<d: f=min(f,abs(t-AT[i])/d)
    f=min(f,cl((T-t)/.8)); return x if f>=1 else cv2.convertScaleAbs(x,alpha=f)
def comp(F,t):
    x=grade(F.raw(t),t); s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s); overlay(c,t); a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4); m=a[...,3]
    ys=np.where(m.any(1))[0]
    if len(ys):
        y0,y1=ys[0],ys[-1]+1; al=255-m[y0:y1]; x[y0:y1]=cv2.add(cv2.multiply(x[y0:y1],cv2.merge([al]*3),scale=1/255),a[y0:y1,:,:3])
    return x
if __name__=="__main__":
    if sys.argv[1]=="stills":
        F=Film(1440,8141); P=[("h1",.0),("h1",2.4),("h2",2.6),("h4",2.5),("a1",3.5),("a2",.5),("a3",.8),("a3",4),("a7",3),("b1",5.6),("b2",4.2),("b4",4),("c5",5),("c6",3),("d2",2),("d3",.8),("d5",3),("e1",3.6),("e1",1),("f1",4.5),("f4",.5),("g2",6),("g4",4),("g6",2)]
        im=[cv2.resize(comp(F,AT[i]+b),(640,360),interpolation=cv2.INTER_AREA) for i,b in P]; cv2.imwrite("c0.jpg",np.vstack([np.hstack(im[k:k+3]) for k in range(0,12,3)])); cv2.imwrite("c1.jpg",np.vstack([np.hstack(im[k:k+3]) for k in range(12,24,3)]))
        import time; t=time.time(); [comp(F,20+k*7) for k in range(12)]; print("s/frame",(time.time()-t)/12,"frames",int(T*24)); F.close()
    else:
        n0,n1,port=map(int,sys.argv[2:5]); F=None
        for a in range(n0,n1,192):
            out=f"parts/{a:05d}.mp4"
            if os.path.exists(out): continue
            F=F or Film(1440,port); p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 24 -i - -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -threads 1 parts/t{a:05d}.mp4".split(),stdin=subprocess.PIPE)
            for n in range(a,min(a+192,n1)): p.stdin.write(cv2.cvtColor(comp(F,n/24),cv2.COLOR_BGR2RGB).tobytes())
            p.stdin.close(); assert p.wait()==0; os.rename(f"parts/t{a:05d}.mp4",out); print(a,flush=True)
        if F: F.close()
