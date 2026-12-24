
sh=lambda im,dx:cv2.warpAffine(im,np.float32([[1,0,dx],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
# diagonal split: top x=1010, bottom x=860
L_=sh(B,-430); R_=sh(A_,440)
L_=cv2.convertScaleAbs(L_,alpha=1.02); hsv=cv2.cvtColor(R_,cv2.COLOR_BGR2HSV); hsv[...,1]=cv2.convertScaleAbs(hsv[...,1],alpha=1.15); R_=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([[1010,0],[W,0],[W,H],[860,H]])],255,cv2.LINE_AA); mm=cv2.merge([m]*3).astype(np.float32)/255; x=(L_*(1-mm)+R_*mm).astype(np.uint8)
s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s)
def line(w,col): c.move_to(1012,-20); c.line_to(858,H+20); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
line(46,LINE); line(26,WH)
def label(s_,xx,yy,size,col,rot):
    text(c,s_,xx,yy,size,col,"Anton",.5,ol=22,rot=rot)
label("DAY 1",300,190,175,WH,-.04); label("DAY 365",1500,190,175,YOU,.03)
def bars(xx,yy,vals,col):
    box(c,xx-14,yy-14,468,300,34,WH); box(c,xx-4,yy-4,448,280,26,hx("1B1838"))
    for n,(nm,v) in enumerate(vals):
        y=yy+48+n*66; text(c,nm,xx+22,y+16,44,WH,"Anton",0); box(c,xx+205,y-20,215,38,19,hx("4A4670")); box(c,xx+205,y-20,max(38,215*v),38,19,col)
bars(36,775,(("POWER",.25),("CALM",.2),("HABIT",.05),("TOLD",0)),RED); bars(948,785,(("POWER",.9),("CALM",.85),("HABIT",1),("TOLD",0)),GRN)
# TOLD stays at zero on both sides, that is the joke
for xx,Y0 in((36,775),(948,785)): box(c,xx+205,Y0+48+3*66-20,215,38,19,hx("4A4670")); text(c,"0 PEOPLE",xx+312,Y0+48+3*66+14,34,YOU,"Anton",.5)
a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4); m=a[...,3:].astype(np.float32)/255; x=(x*(1-m)+a[...,:3]).clip(0,255).astype(np.uint8)
y=cv2.resize(x,(1280,720),interpolation=3); cv2.imwrite("Secret year before after.jpg",y,[1,93]); p=np.full((720,1500,3),25,np.uint8); p[:,:1280]=y; p[20:132,1290:1490]=cv2.resize(y,(200,112),interpolation=3); cv2.imwrite("t.jpg",p)
