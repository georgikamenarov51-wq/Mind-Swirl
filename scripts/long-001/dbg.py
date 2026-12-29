from sims import *
for f,ax in((e_hill,0),(e_drop,1)):
    for s in range(3):
        r=f(s,True); print(f.__name__,round(r['T']),[(n,[round(r['frames'][min(len(r['frames'])-1,int(t*30))][0][n][ax]) for t in range(4,76,8)]) for n in NAMES][:3])
print(FIN,MILL,BOOST)
