src=open("art.py").read().split("# profile picture")[0]; exec(src)
VI,VD,PK=hx("7B61FF"),hx("2A1F6B"),hx("FF7AC6")
def head(c,x,y,R,look=0):
    """yellow face whose skull is a swirl"""
    c.save(); c.translate(x,y); c.scale(R/300,R/300)
    c.arc(0,0,300,0,7); c.set_source_rgb(*YOU); c.fill()
    c.save(); c.arc(0,0,300,0,7); c.clip(); c.rectangle(-320,-320,640,320); c.clip(); c.set_source_rgb(*WH); c.paint()
    for q,col in((0,VI),(math.pi,PK)):
        n=500
        for k in range(n+1):
            a=k/n*2.6*2*math.pi+q-.6; r=430*k/n; (c.move_to if k==0 else c.line_to)(r*math.cos(a),-125+r*math.sin(a))
        c.set_source_rgb(*col); c.set_line_width(42); c.set_line_cap(1); c.set_line_join(1); c.stroke()
    c.restore()
    c.set_source_rgb(*LINE); c.set_line_width(22); c.set_line_cap(1); c.arc(0,0,300,0,7); c.stroke(); c.move_to(-298,0); c.line_to(298,0); c.stroke()
    for s in(-1,1):
        c.arc(s*105,82,46,0,7); c.set_source_rgb(*WH); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(14); c.stroke(); c.arc(s*105+18+look,86,23,0,7); c.fill()
    c.set_line_width(20); c.move_to(-160,26); c.line_to(-60,40); c.move_to(60,34); c.line_to(165,8); c.stroke()
    c.move_to(-75,178); c.curve_to(-20,222,70,214,112,150); c.stroke(); c.restore()
N=1024; sf=C.ImageSurface(C.FORMAT_RGB24,N,N); c=C.Context(sf); plain(c,VD)
g=C.RadialGradient(512,512,100,512,512,560); g.add_color_stop_rgb(0,*hx("4A38B0")); g.add_color_stop_rgb(1,*VD); c.set_source(g); c.paint()
head(c,512,512,385); save(sf,N,N,"Mind Swirl profile picture.png")
w,h=1920,1080; sf=C.ImageSurface(C.FORMAT_RGB24,w,h); c=C.Context(sf); plain(c,VD); spiral(c,480,560,.4,.55,hx("5A48D0"),1900)
head(c,470,570,375,6)
text(c,"MIND SWIRL",1370,290,120,YOU,"Anton",ol=12); 
box(c,920,362,920,290,60,LINE); box(c,936,378,888,258,48,RED); text(c,"SUBSCRIBE",1380,576,186,WH,"Anton")
text(c,"A new mind trick",1340,810,80,WH,ol=9); text(c,"every day",1340,910,80,GRN,ol=9)
# cursor
c.save(); c.translate(1745,585); c.scale(1.5,1.5); c.move_to(0,0)
for p in((0,120),(28,94),(48,140),(72,130),(52,85),(90,82)): c.line_to(*p)
c.close_path(); c.set_source_rgb(*WH); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(9); c.set_line_join(1); c.stroke(); c.restore()
save(sf,w,h,"Mind Swirl subscribe.png")
a=cv2.imread("Mind Swirl profile picture.png"); m=np.zeros((N,N,3),np.uint8); cv2.circle(m,(512,512),512,(1,1,1),-1); b=a*m+(1-m)*30
s=np.full((620,1560,3),30,np.uint8); s[20:520,20:520]=cv2.resize(b,(500,500),interpolation=3); s[540:604,20:84]=cv2.resize(b,(64,64),interpolation=3); s[20:560,560:1520]=cv2.resize(cv2.imread("Mind Swirl subscribe.png"),(960,540),interpolation=3); cv2.imwrite("b.jpg",s)
