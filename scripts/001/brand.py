import skia, math, sys
from draw import shape,text,P,C,INK,PAPER,INSIDE,RED,AB,PO,NAMES
def ring(c,x,y,r,w,g0,g1):
    c.drawCircle(x,y,r,P(INSIDE)); rc=skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r)
    c.drawArc(rc,g1,360-(g1-g0),False,P(INK,'s',w))
    for a in(g0,g1):
        q=math.radians(a); c.drawCircle(x+r*math.cos(q),y+r*math.sin(q),w*.75,P(RED)); c.drawCircle(x+r*math.cos(q),y+r*math.sin(q),w*.75,P(INK,'s',w*.22))
def trail(c,x,y,dx,dy,n,s):
    for b in range(12,0,-1): c.drawCircle(x-dx*b,y-dy*b,46*s*(1-b/14),P(C[n],a=80*(1-b/13)))
def save(s,p): s.makeImageSnapshot().save(p,skia.kPNG)
Y=skia.Color(240,178,20)
# profile picture: must read at ~40px, so one big face
s=skia.Surface(800,800); c=s.getCanvas(); c.clear(skia.Color(36,123,190))
ring(c,400,400,322,46,-78,-28); shape(c,'circle',388,412,0,4,look=(220,-200),mood='win'); save(s,'../profile-photo.png')
# banner; safe area is the middle 1235x338 of 2048x1152
s=skia.Surface(2048,1152); c=s.getCanvas(); c.clear(PAPER)
for x,y,r in((130,200,230),(1930,960,260)): c.drawCircle(x,y,r,P(INSIDE)); c.drawCircle(x,y,r,P(INK,'s',22))
for n,x,y,a,z,l in(('triangle',150,215,.3,1.9,(200,120)),('hexagon',1910,950,.2,2,(-200,-120)),('star',1790,215,.3,1.7,(-200,120)),('pentagon',250,930,-.2,1.7,(200,-120)),('square',1010,160,.3,1.5,(0,200)),('circle',1060,985,0,1.7,(0,-200))): shape(c,n,x,y,a,z,look=l,mood='win')
text(c,'Shape Shakeout',1024,560,124); text(c,'A new shape battle every day. Pick yours.',1024,628,42,face=PO)
c.drawRoundRect(skia.Rect.MakeXYWH(864,654,320,76),38,38,P(RED)); text(c,'Subscribe',1024,707,44,skia.ColorWHITE)
save(s,'../channel-banner.png')
# thumbnail
s=skia.Surface(1280,720); c=s.getCanvas(); c.clear(Y)
ring(c,985,360,270,40,144,216)
for n,x,y,a,z,l,m in(('triangle',985,240,.2,1.15,(-250,60),'scared'),('hexagon',1125,370,.2,1.15,(-250,60),'scared'),('star',975,480,.2,1.2,(-250,-60),'scared')): shape(c,n,x,y,a,z,look=l,mood=m)
trail(c,735,368,-11,0,'circle',1.7); shape(c,'circle',725,368,0,1.6,look=(-300,0),mood='scared')
text(c,'Save him!',50,330,98,align='l')
c.drawRoundRect(skia.Rect.MakeXYWH(50,400,480,130),65,65,P(RED)); c.drawRoundRect(skia.Rect.MakeXYWH(50,400,480,130),65,65,P(INK,'s',9)); text(c,'Subscribe',290,488,66,skia.ColorWHITE)
save(s,'../subscribe-thumbnail.png')
sh=skia.Surface(1400,1500); c=sh.getCanvas(); c.clear(skia.ColorWHITE)
o=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
I=lambda p: skia.Image.open(p)
def put(p,x,y,w,h): c.drawImageRect(I(p),skia.Rect.MakeXYWH(x,y,w,h),o)
put('../profile-photo.png',10,10,500,500); put('../profile-photo.png',540,10,48,48)
b=skia.Path(); c.save(); b.addCircle(800,260,240); c.clipPath(b,True); put('../profile-photo.png',560,20,480,480); c.restore()
put('../channel-banner.png',10,530,700,394); put('../subscribe-thumbnail.png',10,940,960,540)
c.drawImageRect(I('../channel-banner.png'),skia.Rect.MakeXYWH(406,407,1235,338),skia.Rect.MakeXYWH(730,600,660,181),o); save(sh,'brand.png')
