import time,sys,collections; from sims import *
for k in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(7)):
    t=time.time(); R=[EV[k][3](s) for s in range(20)]; dt=(time.time()-t)/20
    Ts=sorted(r['T'] for r in R); m={n:round(sum(r['order'].index(n)+1 for r in R)/20,1) for n in NAMES}
    print(EV[k][0],'%.2fs'%dt,'T',Ts[0].__round__(),round(Ts[10]),round(Ts[-1]),m,dict(collections.Counter(r['order'][0] for r in R)))
