# Thumbnail concepts for Short 5. Run in the work folder with tl.json + voice.wav:  python3 thumb.py
import os,sys
_d=os.path.dirname(os.path.abspath(__file__)); __file__=_d+"/short5.py"; exec(open(__file__).read().split('if __name__=="__main__"')[0])
def glow(c,x,y,r,a=.8):
    g=C.RadialGradient(x,y,40,x,y,r); g.add_color_stop_rgba(0,1,.97,.7,a); g.add_color_stop_rgba(1,1,.95,.6,0); c.set_source(g); c.paint()
def A(c):  # the absurd board and one panicking face
    grad(c,"2FA884","0E5A46"); glow(c,540,1150,950); box(c,40,770,1000,330,30,LINE); box(c,58,788,964,294,20,WOOD); box(c,78,808,924,254,10,BRD); formula(c,540,925,1.3)
    hero(c,540,2570,2.75,.62,1,mood="nerv",pose="idle"); sweat(c,330,1190,3,.2); sweat(c,770,1230,3,.3)
    text(c,"EVERYONE'S",540,400,215,WH,"Anton",ol=28,rot=-.03); text(c,"FAKING IT",540,670,260,YOU,"Anton",ol=30,rot=-.03)
def B(c):  # calm outside, question marks inside
    rays(c,"63D8FF","1257B8",.6); hero(c,520,2620,2.4,.62,1,mood="nerv",pose="idle"); sweat(c,345,1310,3,.2); sweat(c,790,1290,3,.3)
    cloud(c,560,800,1.75,1); fish(c,455,800,1.35,LINE,w=15); text(c,"?!",722,870,205,RED,"Anton",ol=14)
    text(c,"\"I GET IT\"",540,430,275,WH,"Anton",ol=30,rot=-.03)
def D(c):  # everybody stares at the raised hand
    grad(c,"6A35C9","22104F"); glow(c,540,1250,900,.7)
    for n in range(8):
        x,y=(150 if n%2==0 else 930),850+(n//2)*250
        for m in(-52,52): circ(c,x+m,y,46,WH,9); circ(c,x+m+(16 if x<540 else -16),y+6,21,LINE)
    hero(c,520,2250,2.1,.62,1,mood="nerv",pose="hand"); sweat(c,360,1130,2.6,.2)
    text(c,"DON'T",540,380,270,WH,"Anton",ol=28,rot=-.03); text(c,"ASK!",540,660,280,RED,"Anton",ol=30,rot=-.03)
im=[]
for n,fn in(("A",A),("B",B),("D",D)):
    f=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(f); fn(c); f.flush(); a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4)[:,:,:3].copy(); cv2.imwrite(f"thumb_{n}.png",a); im.append(a)
z=lambda a,w:cv2.resize(a,(w,w*16//9),interpolation=cv2.INTER_AREA)
s=np.full((980,1800,3),40,np.uint8); s[:,900:]=245
for k,a in enumerate(im): b=z(a,400); s[20:20+b.shape[0],20+k*430:420+k*430]=b; b=z(a,120); s[750:750+b.shape[0],60+k*150:180+k*150]=b; s[750:750+b.shape[0],1000+k*150:1120+k*150]=b
cv2.imwrite("tc.jpg",s)
