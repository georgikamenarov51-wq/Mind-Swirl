import json,base64,threading,http.server,cv2,numpy as np
from playwright.sync_api import sync_playwright
J=json.load(open("tl.json")); SG=J["seg"]; T=J["T"]
# a line may use two shots; (id, start)
CUT=[]
for s in SG:
    CUT.append((s["id"],max(0,s["t"]-.18)))
    if s["id"]=="d2": CUT.append(("d2w",s["t"]+s["d"]*.62))
CUT[0]=("h1",0.); END=[c[1] for c in CUT[1:]]+[T]
def at(t): return max(k for k in range(len(CUT)) if t>=CUT[k][1]-1e-6)
def talk(t):
    for s in SG:
        if s["t"]<=t<s["t"]+s["d"]-.06 and s["who"]!="N": return s["who"]
    return ""
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
class Film:
    def __init__(s,w,port):
        s.srv=http.server.ThreadingHTTPServer(("127.0.0.1",port),Q); threading.Thread(target=s.srv.serve_forever,daemon=True).start()
        s.p=sync_playwright().start(); s.b=s.p.chromium.launch(args=["--use-gl=angle","--use-angle=gl-egl","--ignore-gpu-blocklist","--no-sandbox"]); s.g=s.b.new_page(); s.g.on("pageerror",lambda e:print("ERR",str(e)[:300],flush=True)); s.g.goto(f"http://127.0.0.1:{port}/film.html?w={w}"); s.g.wait_for_function("window.ready",timeout=60000)
    def raw(s,t):
        k=at(t); i,a=CUT[k]; d=s.g.evaluate("a=>shot(...a)",[i,t-a,END[k]-a,t,talk(t)]); return cv2.imdecode(np.frombuffer(base64.b64decode(d.split(",")[1]),np.uint8),1)
    def close(s): s.b.close(); s.p.stop(); s.srv.shutdown()
