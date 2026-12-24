import sys,time; from shoot import *
F=Film(960,8131); im=[]; fr=float(sys.argv[1]) if len(sys.argv)>1 else .6
for (i,a),e in zip(CUT,END):
    try: x=F.raw(a+(e-a)*fr)
    except Exception as ex: print(i,str(ex)[:160]); x=np.zeros((540,960,3),np.uint8)
    x=cv2.resize(x,(480,270),interpolation=cv2.INTER_AREA); cv2.putText(x,i,(8,26),0,.8,(255,255,255),2); im.append(x)
while len(im)%4: im.append(np.zeros_like(im[0]))
n=len(im)//2//4*4
for k,p in enumerate((im[:n],im[n:])): cv2.imwrite(f"s{k}.jpg",np.vstack([np.hstack(p[j:j+4]) for j in range(0,len(p),4)]))
F.close()
