# Thumbnails of long video 3: python3 thumb.py 1|2|3 out.png (run in the work folder)
import sys; A=sys.argv[1:]; sys.argv=["x","none"]
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+"/film.py").read().replace("__name__","'no'"))
w,h=1280,720; S=C.ImageSurface(C.FORMAT_RGB24,w,h); c=C.Context(S); n=int(A[0])
def bg(a,b,x,y):
    g=C.RadialGradient(x,y,30,x,y,950); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint()
    for k in range(18): a_=k*math.pi/9; c.move_to(x,y); c.line_to(x+1500*math.cos(a_),y+1500*math.sin(a_)); c.line_to(x+1500*math.cos(a_+.16),y+1500*math.sin(a_+.16)); c.close_path(); c.set_source_rgba(1,1,1,.08); c.fill()
def paperF(x,y,s,rot,g="F",col=RED):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-118,-138,236,276,12,LINE); box(c,-106,-126,212,252,8,WH); text(c,g,0,84,230,col,"Anton"); c.restore()
if n==1:   # hero shocked, gold car, F
    bg("35D6A8","06463F",330,380); car(c,880,620,1.02,.5); paperF(895,480,.88,.1); hero(c,290,1580,2.15,1.15,1,mood="sad"); text(c,"HIS CAR?!",790,230,215,YOU,"Anton",ol=18,rot=-.04)
elif n==2: # A vs F in two halves
    c.rectangle(0,0,640,h); c.set_source_rgb(*hx("2F6BE0")); c.fill(); c.rectangle(640,0,640,h); c.set_source_rgb(*hx("E0502F")); c.fill()
    nora(c,250,1250,1.6,1.1,1,mood="sad"); rico(c,1000,1250,1.6,1.1,-1,mood="sly"); paperF(500,480,.9,-.08,"A",hx("1FA85A")); paperF(780,480,.9,.08); text(c,"WHO GOT RICH?",640,170,170,YOU,"Anton",ol=18)
else:      # hero between
    bg("FFD23D","C9530E",360,380); car(c,900,640,.95,.5); rico(c,900,900,1.05,1.1,-1,mood="sly",pose="cross"); car(c,900,680,1.0,.5); hero(c,280,1500,2.05,1.15,1,mood="sad"); paperF(1130,330,.8,.1); text(c,"F = RICH?",790,190,190,WH,"Anton",ol=18,rot=-.03)
a=np.frombuffer(S.get_data(),np.uint8).reshape(h,w,4)[:,:,:3]; cv2.imwrite(A[1],a)
