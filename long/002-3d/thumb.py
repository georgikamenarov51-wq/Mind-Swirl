import comp as Z, cv2, numpy as np, base64
from comp import *
F=Film.__new__(Film); port=8171
F.srv=http.server.ThreadingHTTPServer(("127.0.0.1",port),Q); threading.Thread(target=F.srv.serve_forever,daemon=True).start()
F.p=sync_playwright().start(); F.b=F.p.chromium.launch(args=["--use-gl=angle","--use-angle=gl-egl","--ignore-gpu-blocklist","--no-sandbox"]); F.g=F.b.new_page(); F.g.on("pageerror",lambda e:print("ERR",e)); F.g.goto(f"http://127.0.0.1:{port}/filmt.html?w=1920"); F.g.wait_for_function("window.ready",timeout=90000)
x=cv2.imdecode(np.frombuffer(base64.b64decode(F.g.evaluate("thumb()").split(",")[1]),np.uint8),1); F.close()
x=(x*np.linspace(1,.30,1920).reshape(1,-1,1).clip(.42,1)).astype(np.uint8) # calmer behind the words
q=cv2.resize(x,(240,135),interpolation=3); b=cv2.subtract(q,np.full_like(q,190)); x=cv2.add(x,cv2.resize(cv2.GaussianBlur(b,(0,0),5),(1920,1080)))
s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s)
text(c,"1 YEAR",1395,430,330,YOU,"Anton",.5,ol=26); text(c,"TOLD NO ONE",1395,680,205,WH,"Anton",.5,ol=24)
a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4); m=a[...,3:].astype(np.float32)/255; x=(x*(1-m)+a[...,:3]).clip(0,255).astype(np.uint8); y=cv2.resize(x,(1280,720),interpolation=3); cv2.imwrite("Secret year thumbnail.jpg",y,[1,93]); p=np.full((720,1500,3),25,np.uint8); p[:,:1280]=y; p[20:132,1290:1490]=cv2.resize(y,(200,112),interpolation=3); cv2.imwrite("t.jpg",p)
