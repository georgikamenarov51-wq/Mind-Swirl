import comp as Z, cv2, numpy as np, base64
from comp import *
F=Film.__new__(Film); port=8171
F.srv=http.server.ThreadingHTTPServer(("127.0.0.1",port),Q); threading.Thread(target=F.srv.serve_forever,daemon=True).start()
F.p=sync_playwright().start(); F.b=F.p.chromium.launch(args=["--use-gl=angle","--use-angle=gl-egl","--ignore-gpu-blocklist","--no-sandbox"]); F.g=F.b.new_page(); F.g.on("pageerror",lambda e:print("ERR",e)); F.g.goto(f"http://127.0.0.1:{port}/filmt.html?w=1920"); F.g.wait_for_function("window.ready",timeout=90000)

dec=lambda n:cv2.imdecode(np.frombuffer(base64.b64decode(F.g.evaluate(n+"()").split(",")[1]),np.uint8),1)
B=dec("before"); A_=dec("after"); F.close(); cv2.imwrite("tb.png",B); cv2.imwrite("ta.png",A_)
exec(open("tc.py").read())
