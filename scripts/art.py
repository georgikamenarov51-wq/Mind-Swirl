src=open("mind.py").read().split('if sys.argv[1]=="stills"')[0]; exec(src)
def eye(c,x,y,r,col,ph=0):
    c.arc(x,y,r,0,7); c.set_source_rgb(*WH); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(r*.16); c.stroke()
    n=90
    for k in range(n+1):
        a=k/n*2.6*2*math.pi+ph; q=r*.80*k/n; (c.move_to if k==0 else c.line_to)(x+q*math.cos(a),y+q*math.sin(a))
    c.set_source_rgb(*col); c.set_line_width(r*.15); c.set_line_cap(1); c.set_line_join(1); c.stroke()
def save(sf,w,h,fn):
    a=np.frombuffer(sf.get_data(),np.uint8).reshape(h,w,4); cv2.imwrite(fn,a[:,:,:3])
# profile picture
N=1024; sf=C.ImageSurface(C.FORMAT_RGB24,N,N); c=C.Context(sf); plain(c,hx("2A1F6B")); spiral(c,512,540,.3,1,hx("6A5BE0"),900)
c.move_to(230,1100); c.curve_to(240,860,784,860,794,1100); c.close_path(); c.set_source_rgb(*tuple(v*.8 for v in YOU)); c.fill()
c.arc(512,560,310,0,7); c.set_source_rgb(*YOU); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(20); c.stroke()
c.arc(512,500,318,math.pi,2*math.pi); c.close_path(); c.set_source_rgb(*RED); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(20); c.set_line_join(1); c.stroke()
rr(c,470,462,440,66,33); c.set_source_rgb(*RED); c.fill_preserve(); c.set_source_rgb(*LINE); c.stroke()
eye(c,440,630,98,hx("4B3BD1")); eye(c,672,630,98,hx("4B3BD1"),math.pi)
c.arc(565,715,100,.16*math.pi,.8*math.pi); c.set_source_rgb(*LINE); c.set_line_width(24); c.set_line_cap(1); c.stroke()
save(sf,N,N,"Profile picture.png")
# thumbnail
sf=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(sf); plain(c); spiral(c,650,1000,.4,.75)
person(c,755,1880,1.95,DAD,1,-1,tie=True,mood="happy",pose="idle")
hy=1880-1.95*520+1.95*math.sin(2.6+755)*4
for e,p in((-8,0),(-70,3)): eye(c,755+e*2-6,hy-4,50,hx("4B3BD1"),p)
person(c,285,1900,1.7,YOU,1,1,cap=True,mood="sly",pose="think")
text(c,"MAKE THEM SAY",540,240,150,WH,"Anton",ol=16); text(c,"YES",540,590,340,GRN,"Anton",ol=24,rot=-.05)
save(sf,W,H,"Thumbnail - How to get a yes.png")
a=cv2.imread("Profile picture.png"); m=np.zeros((N,N,3),np.uint8); cv2.circle(m,(512,512),512,(1,1,1),-1); b=a*m+(1-m)*30
s=np.full((800,1200,3),30,np.uint8); s[100:700,20:620]=cv2.resize(b,(600,600),interpolation=3); s[700:764,20:84]=cv2.resize(b,(64,64),interpolation=3); s[:,700:1150]=cv2.resize(cv2.imread("Thumbnail - How to get a yes.png"),(450,800),interpolation=3); cv2.imwrite("a.jpg",s)
