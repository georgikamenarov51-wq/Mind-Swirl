import sys
from draw import *
w=sys.argv[1]; s=skia.Surface(1280,720); c=s.getCanvas(); c.clear(rgb(64,40,72))
for a in range(14):
    q=skia.Path(); b=a*2*math.pi/14; q.moveTo(850,330); q.lineTo(850+1500*math.cos(b),330+1500*math.sin(b)); q.lineTo(850+1500*math.cos(b+.22),330+1500*math.sin(b+.22)); q.close(); c.drawPath(q,P(rgb(84,52,92)))
q=skia.Path(); q.moveTo(-20,740)
for x in range(-20,1301,10): q.lineTo(x,585+22*math.sin(x/95)+10*math.sin(x/37))
q.lineTo(1300,740); q.close(); c.drawPath(q,P(rgb(255,112,30))); c.drawPath(q,P(rgb(255,214,70),'s',22))
for x,y,r in((120,665,16),(420,690,24),(760,672,18),(1010,690,12)): c.drawCircle(x,y,r,P(rgb(255,190,60)))
c.save(); c.translate(860,560); c.rotate(-7)
box(c,-260,-28,250,56,rgb(232,120,90),14,11); c.rotate(13); box(c,20,-28,250,56,rgb(232,120,90),14,11); c.restore()
c.save(); c.translate(860,338); c.rotate(-6); c.scale(3.5,3.5); shape(c,w,0,0,math.radians(45) if w=='square' else 0,1,look=(-80,300),mood='scared'); c.restore()
crown(c,845,162 if w!='triangle' else 100,2.0)
text(c,'Only one',50,190,132,WHITE,align='l',out=INK); text(c,'wins',50,330,150,GOLD,align='l',out=INK)
s.makeImageSnapshot().save(sys.argv[2],skia.kPNG)
