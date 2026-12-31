# musik + efek disintesis dari nol. python3 suara.py <workdir> -> mix.wav
import sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
wd=sys.argv[1]; SR=44100; D=58.4; N=int(D*SR); rng=np.random.default_rng(5); tt=np.arange(N)/SR; mus=np.zeros((N,2)); fx=np.zeros((N,2))
def flt(a,f,k='low',o=2): return sosfilt(butter(o,np.array(f)/(SR/2),k,output='sos'),a,axis=0)
def put(b,a,t,g=1,p=0.):
    i=int(t*SR); 
    if i<0 or i>=N: return
    a=a[:max(0,N-i)]; b[i:i+len(a),0]+=a*g*min(1,1-p); b[i:i+len(a),1]+=a*g*min(1,1+p)
def env(n,a,d): e=np.exp(-np.arange(n)/SR/d); k=max(int(a*SR),1); e[:k]*=np.linspace(0,1,k); return e
def tone(f,d,a=.004,dc=.2,h=(1,.3,.1)): n=int(d*SR); q=np.arange(n)/SR; return sum(g*np.sin(2*np.pi*f*(i+1)*q) for i,g in enumerate(h))*env(n,a,dc)
def nois(d,a,dc,f,k): n=int(d*SR); return flt(rng.standard_normal(n),f,k)*env(n,a,dc)
hz=lambda m:440*2**((m-69)/12)
def ep(m,d): n=int(d*SR); q=np.arange(n)/SR; return np.sin(2*np.pi*hz(m)*q+1.1*np.exp(-q*5)*np.sin(2*np.pi*hz(m)*2*q))*env(n,.004,d*.45)   # piano elektrik
def kick(g=1): k=int(.26*SR); q=np.arange(k)/SR; return g*np.sin(2*np.pi*(46*q+9*(1-np.exp(-q*32))))*env(k,.001,.085)
C=dict(l=8.95,j=18.95,p=24.35,b=39.45,a=49.3,t=56.0)
# musik berita: ostinato senar staccato, bas berdenyut, timpani di tiap pergantian segmen
def senar(m,d,dc): n=int(d*SR); q=np.arange(n)/SR; f=hz(m); x=sum(((q*f*k+p)%1-.5) for k,p in((1,0),(1.004,.3),(.996,.6))); return flt(x,min(f*5,5200))*env(n,.006,dc)
def pukul(t,ch,g=1):
    for m in ch: put(mus,senar(m,1.6,.42),t,.085*g,(m%5-2)*.2)
    n=int(1.1*SR); q=np.arange(n)/SR; put(mus,np.sin(2*np.pi*(55*q+5*(1-np.exp(-q*20))))*env(n,.002,.28),t,.55*g)
AM=[(45,[57,60,64,69]),(41,[57,60,65,69]),(48,[55,60,64,67]),(43,[55,59,62,67])]; CM=[(48,[60,64,67,72]),(43,[59,62,67,71]),(45,[60,64,69,72]),(41,[60,65,69,72])]
def news(t0,t1,ch,dr,vol=1):
    nb=max(4,round((t1-t0)*118/60)); B=(t1-t0)/nb
    for b in range(nb):
        t=t0+b*B; r,c=ch[(b//4)%4]
        if b%4==0:
            for j2,m in enumerate(c[:3]): put(mus,flt(ep(m,min(4*B,t1-t)),2400),t,.05*vol,(-.4,.4,0)[j2])
        for h in range(4): m=c[(0,0,2,1,3,1,2,0)[(b*4+h)%8]]; put(mus,senar(m,.2,.06),t+h*B/4,(.075 if h==0 else .045)*vol,.35*(-1)**h)
        for h in(0,1): put(mus,tone(hz(r-12),B*.45,.004,.13,(1,.5,.25)),t+h*B/2,.17*vol)
        if dr:
            put(mus,kick(),t,.42*vol); put(mus,nois(.05,.001,.014,7500,'high'),t+B/2,.08*vol,.3)
            if b%2: put(mus,nois(.14,.001,.035,[1200,6000],'band'),t,.12*vol)
news(0,4.3,AM,1,.9); dr=np.arange(int(4.9*SR))/SR; put(mus,(np.sin(2*np.pi*55*dr)+.5*np.sin(2*np.pi*82.6*dr)+.25*np.sin(2*np.pi*116.5*dr))*np.minimum(1,dr/.8)*np.minimum(1,(4.9-dr)/.25),4.15,.13)
for z in range(9): put(mus,nois(.05,.0005,.009,3000,'high'),4.5+z*.5,.22,.4*(-1)**z)
news(C['l'],C['j'],AM,1); news(C['j'],C['p'],AM[1:]+AM[:1],0,.85); news(C['p'],C['b'],CM,1,.9); news(C['b'],C['b']+2.6,AM,0,.6); news(C['b']+4.3,C['a'],AM,1,1.); news(C['a'],C['t'],CM,0,.85)
pukul(0,(45,57,64,69,72)); pukul(C['l'],(45,57,64),.7); pukul(C['j'],(41,57,65),.7); pukul(C['p'],(48,60,67),.8); pukul(C['b'],(45,57,64),.6); pukul(C['a'],(48,60,67),.7); pukul(C['t'],(48,60,64,67,72,76),1.1)
mus=flt(mus,6500)
def whoosh(t,d=.4,g=.5): n=int(d*SR); a=rng.standard_normal(n); k=np.linspace(0,1,n); put(fx,(flt(a,600)*(1-k)*1.6+flt(a,[900,5000],'band')*k)*k**2.2,t-d,g)
def boom(t,g=.5): n=int(.7*SR); q=np.arange(n)/SR; put(fx,np.sin(2*np.pi*(40*q+7*(1-np.exp(-q*22))))*env(n,.001,.2),t,g)
def ting(t,k=0,g=.2,p=0):      # nada notifikasi buatan sendiri
    for d,m in((0,(83,79,74)[k]),(.075,(88,86,81)[k])): put(fx,tone(hz(m),.5,.002,.11,(1,.25,.12)),t+d,g,p)
def plop(t,f=300,g=.3,p=0): n=int(.14*SR); q=np.arange(n)/SR; put(fx,np.sin(2*np.pi*f*(q+.9*q*q*4))*env(n,.002,.035),t,g,p)
def tuk(t,g=.2,p=0,f=420): put(fx,tone(f,.09,.001,.018,(1,.5,.3)),t,g,p); put(fx,nois(.05,.0005,.01,1500,'high'),t,g*.35,p)
for k in range(9): tuk(1.0+k*.118+rng.uniform(-.03,.03),.05,rng.uniform(-.2,.2),1500)
tuk(.16,.6,0,190); ting(.2,0,.22); tuk(2.21,.5,0,190); ting(2.25,1,.2); ting(2.72,0,.18,-.5); ting(3.1,1,.18,.5); ting(3.5,2,.18)
def kresek(t,d=.13,g=.3): n=int(d*SR); a=np.repeat(rng.standard_normal(n//22+1),22)[:n]; put(fx,a*np.sign(np.sin(2*np.pi*73*np.arange(n)/SR)),t,g)
for a,d in((5.86,.14),(8.3,.12),(38.8,.12)): kresek(a,d)
whoosh(6.9,.5,.2); plop(C['b']+2.72,520,.5); 
S=np.load(wd+'/longsor.npz'); P=S['p']; v=np.diff(P[...,1],axis=0)*30
for i in range(P.shape[1]):
    h=np.where((v[1:,i]-v[:-1,i]>2.2)&(P[2:,i,1]<5))[0]
    if len(h): tuk(C['l']+h[0]/30,min(.05+.03*(v[h[0]+1,i]-v[h[0],i]),.26),float(np.clip(P[h[0]+2,i,0]/2.5,-.8,.8)),rng.uniform(150,380)); 
for i in range(9): ting(5.4+i*1.02+rng.uniform(0,.3),i%3,.055,rng.uniform(-.7,.7))
e=flt(rng.standard_normal(N),[70,420],'band'); g=np.interp(tt,[C['j'],C['j']+.3,C['p']-.3,C['p']],[0,1,1,0]); saw=np.sign(np.sin(2*np.pi*(62+3*np.sin(tt*1.3))*tt)); fx+=((e*.5+flt(saw,300)*.10)*g*.32)[:,None]
rn=flt(rng.standard_normal((N,2)),[1800,7000],'band'); fx+=rn*(g*.035)[:,None]
for j in range(1,9): plop(C['j']+1.55+j*.09,330+j*30,.17)
for j in range(26): 
    t=C['p']+.35+j*.155; plop(t+.52,340+j*26,.2,.4*np.sin(j)); whoosh(t+.55,.28,.07)
tuk(C['p']+6.,.35,-.4,240); tuk(C['p']+12.0,.55,0,150)
for a in(4.5,9.1,13.95,19.15,24.55,29.1,35.1): whoosh(a+.2,.28,.16)
for a in(11.3,15.3,16.95,22.0,33.05,36.5): put(fx,tone(hz(81),.7,.002,.2,(1,.2,.1)),a,.12)
whoosh(C['b']+2.75,.4,.4); put(fx,tone(70,.5,.002,.15,(1,.5,.4)),C['b']+2.75,.45)
for i in range(12): t=C['b']+4.35+i*.36; tuk(t,.3,(-1)**i*.3,500); put(fx,tone(hz([65,69,72,76,77,81,84,88,89,93,96,100][i]-5),.5,.002,.12,(1,.2)),t,.085)
for a in(C['l'],C['j'],C['p'],C['a']): whoosh(a+.02,.4,.55); boom(a,.45)
for i,t in enumerate((3.3,4.2,5.15)): plop(C['a']+t,300+i*90,.35,(-.5,0,.5)[i]); tuk(C['a']+t+.42,.32,(-.5,0,.5)[i],200)
whoosh(C['t'],.35,.35); boom(C['t'],.45)
vo,sr=sf.read(wd+'/vo.wav'); vo=resample_poly(vo,SR,sr); v=np.zeros(N); v[:min(N,len(vo))]=vo[:N]; v=flt(v,75,'high'); v/=np.abs(v).max()
e=np.sqrt(np.maximum(0,flt(v**2,7))); duck=1-.5*np.clip(e/.09,0,1); duck=np.minimum.reduce([np.roll(duck,-k) for k in(0,1500,3000)])
m=v[:,None]*.92+(mus*.62+fx*.6)*flt(duck,9)[:,None]; m*=np.interp(tt,[0,.02,D-.6,D],[0,1,1,0])[:,None]
sf.write(wd+'/mix.wav',np.tanh(m*.9),SR); print('rms',*[round(float((x**2).mean()**.5),4) for x in(v,mus,fx)])
