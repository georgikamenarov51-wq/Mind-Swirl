import os,sys
here=os.path.dirname(os.path.abspath(__file__)); TL=os.environ.get("TL","tl.json")
src=open(here+"/mind.py").read().replace('open("tl.json")','open(TL)').split('if sys.argv[1]=="stills"')[0]; exec(src)
w,h=1280,720; sf=C.ImageSurface(C.FORMAT_RGB24,w,h); c=C.Context(sf); PINK=hx("FF4F8B")
c.set_source_rgb(*hx("3B1FA8")); c.paint()
g=C.RadialGradient(330,400,40,330,400,900); g.add_color_stop_rgb(0,*hx("8A5BFF")); g.add_color_stop_rgb(1,*hx("2A1470")); c.set_source(g); c.paint()
for k in range(18):   # rays behind the hero
    a=k*math.pi/9; c.move_to(330,400); c.line_to(330+1500*math.cos(a),400+1500*math.sin(a)); c.line_to(330+1500*math.cos(a+.16),400+1500*math.sin(a+.16)); c.close_path(); c.set_source_rgba(1,1,1,.06); c.fill()
def heart(x,y,s,col,rot=0,ol=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.move_to(0,.35); c.curve_to(-1.1,-.35,-.55,-1.05,0,-.45); c.curve_to(.55,-1.05,1.1,-.35,0,.35); c.close_path(); c.restore()
    c.set_source_rgb(*col); c.fill_preserve() if ol else c.fill()
    if ol: c.set_source_rgb(*LINE); c.set_line_width(ol); c.set_line_join(1); c.stroke()
person(c,1085,1010,1.15,hx("FF9DBB"),1.2,-1,mood="happy",pose="idle")
person(c,330,1590,2.25,YOU,1.1,1,cap=True,mood="sad",pose="idle",talk=.0)
for x,y,s,r in((1215,300,46,.3),(905,470,40,-.3),(690,610,34,.2)): heart(x,y,s,PINK,r,7)
# sweat drops
for x,y in((95,330),(70,430)): c.move_to(x,y-34); c.curve_to(x+30,y+8,x+16,y+30,x,y+30); c.curve_to(x-16,y+30,x-30,y+8,x,y-34); c.set_source_rgb(*hx("7FE0FF")); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke()
text(c,"DON'T JUST SAY",900,165,122,WH,"Anton",ol=16,rot=-.03)
c.save(); c.translate(790,300); c.rotate(-.03); box(c,-150,-105,300,170,34,LINE); box(c,-138,-93,276,146,26,hx("FFE14D")); text(c,'"HI"',0,40,140,LINE,"Anton"); c.restore()
a=np.frombuffer(sf.get_data(),np.uint8).reshape(h,w,4)[:,:,:3]; cv2.imwrite(sys.argv[1],a)
