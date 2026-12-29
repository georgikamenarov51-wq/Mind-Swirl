import numpy as np, wave, math
from draw import out,hits,Tw,CARD,END,T_OPEN,NAMES
SR=48000; n=int(END*30)/30; L=int(n*SR); mix=np.zeros((L,2)); bed=np.zeros((L,2)); rng=np.random.default_rng(3)
def add(b,t,x,g=1,pan=0):
    i=int(t*SR); 
    if i>=L: return
    x=x[:L-i]; b[i:i+len(x),0]+=x*g*math.sqrt((1-pan)/2); b[i:i+len(x),1]+=x*g*math.sqrt((1+pan)/2)
def T(d): return np.arange(int(d*SR))/SR
def hz(m): return 440*2**((m-69)/12)
def mar(m,d=.45):
    t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-9*t)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-30*t))*np.minimum(t/.002,1)
def kick():
    t=T(.25); return np.sin(2*np.pi*(48*t+ 60/28*(1-np.exp(-28*t))))*np.exp(-14*t)
def hat(): t=T(.05); x=rng.normal(size=len(t)); return np.diff(x,prepend=0)*np.exp(-90*t)
def bass(m,d):
    t=T(d); f=hz(m); return np.tanh(1.6*np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-3*t)*np.minimum(t/.005,1)
NOTE=dict(zip(['circle','hexagon','pentagon','square','star','triangle'],[60,63,65,67,70,72]))
lt=-1
for t,a,b,imp in hits:
    if t-lt<.035 or t>CARD: continue
    lt=t; g=min(.5,.12+imp/3500)
    add(mix,t,mar(NOTE[a]+12),g,rng.uniform(-.4,.4))
    if b: add(mix,t,mar(NOTE[b]+12),g*.7)
for i in range(3): add(mix,i,mar(72,.3),.5)
add(mix,T_OPEN,mar(84,.6),.6)
for k,o in enumerate(out):
    t=T(.55); nz=rng.normal(size=len(t)); nz=np.convolve(nz,np.ones(6)/6,'same')
    add(mix,o[0],nz*np.exp(-11*t),.55); f=700*np.exp(-5*t)+70; add(mix,o[0],np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-6*t),.55)
for j,m in enumerate([72,75,79,84]): add(mix,Tw+.25+j*.09,mar(m,1.2),.5)
for j in range(6): add(mix,CARD+.35+.12*j,mar(72+[0,3,5,7,10,12][5-j],.4),.35)
for m in(60,67,72,75): add(mix,CARD+2,mar(m,1.6),.35)
beat=60/116; roots=[36,36,44,39]; k=0
while k*beat/2<n:
    t=k*beat/2; bar=int(k//8); r=roots[bar%4]
    alive=6-sum(o[0]<=t for o in out)
    if t>=T_OPEN or k%4==0:
        if k%2==0: add(bed,t,kick(),.55)
        elif t>=T_OPEN: add(bed,t,hat(),.10)
        if k%8 in(0,3,6): add(bed,t,bass(r,.4),.30)
    if alive<=2 and t<Tw and k%2: add(bed,t,mar(r+36+(k%8),.2),.18)
    k+=1
for o in out:   # music dips under each pop
    i=int(o[0]*SR); d=int(.5*SR); bed[i:i+d]*=np.linspace(.2,1,len(bed[i:i+d]))[:,None]
x=np.tanh((mix*.8+bed*.75)*1.1); x[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]; x*=.89/abs(x).max()
w=wave.open('a.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
