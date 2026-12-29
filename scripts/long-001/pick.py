import json,collections
from sims import *
R=json.load(open('runs.json')); N=len(R)
print(N,collections.Counter(r['rank'][0] for r in R))
for k in range(7): print(EV[k][0],collections.Counter(r['orders'][k][0] for r in R).most_common(3))
chg=0; S=[]
for r in R:
    tot={n:0 for n in NAMES}; leads=[]
    for k,o in enumerate(r['orders']):
        if k==6: pre=dict(tot)
        for i,n in enumerate(o): tot[n]+=PTS[i]*EV[k][2]
        leads.append(max(NAMES,key=lambda n:(tot[n],-o.index(n))))
    a=sorted(pre.values(),reverse=True); w=r['rank'][0]; prerank=sorted(NAMES,key=lambda n:-pre[n]).index(w); chg+=leads[5]!=w
    wins=len({o[0] for o in r['orders'][:6]}); T=sum(r['T'])
    f=r['orders'][6]; 
    # pacing only: many leaders, close before the final, champion decided in the last seconds, no dull events
    sc=len(set(leads))*1.2+sum(x!=y for x,y in zip(leads,leads[1:]))*.6+wins*.5-(a[0]-a[2])*.35-(a[0]-a[3])*.15-(a[0]-a[4])*.05+(w in f[:2])*1.0+(leads[5]==f[1])*1.5+(leads[5]!=w)*1-abs(T-240)/12-max(0,20-r['T'][1])*.2
    S.append((sc,r['seed'],w,leads,T,r['T'],sorted(pre.values()),sorted(tot.values()),wins))
print('leader before final loses',chg/N, 'ties at top',sum(sorted(r['tot'].values())[-1]==sorted(r['tot'].values())[-2] for r in R)/N)
for s in sorted(S,reverse=True)[:8]: print(s)
