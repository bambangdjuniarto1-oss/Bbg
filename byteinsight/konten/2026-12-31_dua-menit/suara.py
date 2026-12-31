# musik + efek disintesis dari nol. python3 suara.py <workdir> -> mix.wav
import sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
wd=sys.argv[1]; SR=44100; D=47.8; N=int(D*SR); rng=np.random.default_rng(5); tt=np.arange(N)/SR; mus=np.zeros((N,2)); fx=np.zeros((N,2))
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
C=dict(l=4.95,j=15.78,p=19.75,b=31.66,a=38.92,t=45.3)
# lofi per bagian; tempo dipas ke potongan
MIN=[(45,[60,64,67,71]),(41,[60,64,65,69]),(38,[60,65,69,72]),(40,[59,62,64,68])]; MAJ=[(41,[57,60,64,67]),(43,[59,62,64,67]),(45,[60,64,67,71]),(36,[55,59,64,67])]
def bagian(t0,t1,ch,nb,dr,ar,vol=1):
    B=(t1-t0)/nb
    for b in range(nb):
        t=t0+b*B; r,c=ch[(b//4)%4]
        if b%4==0:
            for j,m in enumerate(c): put(mus,ep(m,min(4*B,t1-t)*1.05),t+j*.014,.075*vol,(-.4,.3,-.15,.45)[j])
        if b%4 in(0,2): put(mus,tone(hz(r),B*1.5,.006,.32,(1,.35,.08)),t,.2*vol)
        elif b%4==3: put(mus,tone(hz(r+7),B*.7,.006,.16,(1,.3)),t+B/2,.13*vol)
        if dr:
            if b%2==0: put(mus,kick(),t,.5*vol)
            else: put(mus,nois(.18,.001,.05,[900,5200],'band'),t,.17*vol); put(mus,kick(),t+B*.5,.28*vol)
            for h in(0,.5): put(mus,nois(.05,.001,.012+.016*(h>0),7500,'high'),t+h*B+(.02 if h else 0),.085*vol,.3)
        if ar:
            for h in(0,1): put(mus,tone(hz(c[(b*3+h*2)%4]+12),.4,.002,.12,(1,.12,.05)),t+h*B/2,.045*vol*ar,.5*(-1)**(b+h))
bagian(.0,C['l'],MIN,8,0,0,.9); bagian(C['l'],C['j'],MIN,20,1,1.2); bagian(C['j'],C['p'],MIN[1:],6,0,.4,.85); bagian(C['p'],C['b'],MAJ,20,1,.8); bagian(C['b'],C['b']+1.5,MAJ[3:],2,0,0,.4); bagian(C['b']+1.5,C['a'],MAJ,12,1,1.3); bagian(C['a'],C['t'],MAJ,12,1,.7); 
for j,m in enumerate((53,57,60,64,67)): put(mus,ep(m,2.4),C['t']+j*.05,.1,(-.4,.4,-.2,.2,0)[j])
mus=flt(mus,6500)
def whoosh(t,d=.4,g=.5): n=int(d*SR); a=rng.standard_normal(n); k=np.linspace(0,1,n); put(fx,(flt(a,600)*(1-k)*1.6+flt(a,[900,5000],'band')*k)*k**2.2,t-d,g)
def boom(t,g=.5): n=int(.7*SR); q=np.arange(n)/SR; put(fx,np.sin(2*np.pi*(40*q+7*(1-np.exp(-q*22))))*env(n,.001,.2),t,g)
def ting(t,k=0,g=.2,p=0):      # nada notifikasi buatan sendiri
    for d,m in((0,(83,79,74)[k]),(.075,(88,86,81)[k])): put(fx,tone(hz(m),.5,.002,.11,(1,.25,.12)),t+d,g,p)
def plop(t,f=300,g=.3,p=0): n=int(.14*SR); q=np.arange(n)/SR; put(fx,np.sin(2*np.pi*f*(q+.9*q*q*4))*env(n,.002,.035),t,g,p)
def tuk(t,g=.2,p=0,f=420): put(fx,tone(f,.09,.001,.018,(1,.5,.3)),t,g,p); put(fx,nois(.05,.0005,.01,1500,'high'),t,g*.35,p)
for k in range(34): tuk(1.0+k*.118+rng.uniform(-.03,.03),.05,rng.uniform(-.2,.2),1500)
tuk(.16,.6,0,190); ting(.2,0,.22); ting(2.5,0,.2,-.5); ting(3.12,1,.2,.5); ting(3.78,2,.2)
for i in range(8): plop(4.18+i*.085,260+i*45,.3,(-1)**i*.5)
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
put(fx,tone(hz(81),.9,.002,.25,(1,.2,.1)),24.9,.16); tuk(24.88,.35,-.4,240); tuk(C['p']+6.7,.55,0,150); tuk(C['p']+8.5,.18,.3,900)
bird=lambda t,p: [put(fx,np.sin(2*np.pi*np.cumsum(np.linspace(3300,4300,int(.07*SR)))/SR)*np.hanning(int(.07*SR)),t+z*.11,.035,p) for z in range(3)]
for t,p in((20.6,.6),(23.1,-.6),(26.6,.5),(28.9,-.4),(30.6,.6)): bird(t,p)
whoosh(C['b']+.72,.4,.4); put(fx,tone(70,.5,.002,.15,(1,.5,.4)),C['b']+.72,.35)
for i in range(12): t=C['b']+1.55+i*.36; tuk(t,.3,(-1)**i*.3,500); put(fx,tone(hz([65,69,72,76,77,81,84,88,89,93,96,100][i]-5),.5,.002,.12,(1,.2)),t,.085)
for a in(C['j'],C['p'],C['a']): whoosh(a+.02,.4,.55); boom(a,.45)
for i,t in enumerate((2.85,3.42,4.1)): plop(C['a']+t,300+i*90,.35,(-.5,0,.5)[i]); tuk(C['a']+t+.42,.32,(-.5,0,.5)[i],200)
whoosh(C['t'],.35,.35); boom(C['t'],.45)
vo,sr=sf.read(wd+'/vo.wav'); vo=resample_poly(vo,SR,sr); v=np.zeros(N); v[:min(N,len(vo))]=vo[:N]; v=flt(v,75,'high'); v/=np.abs(v).max()
e=np.sqrt(np.maximum(0,flt(v**2,7))); duck=1-.5*np.clip(e/.09,0,1); duck=np.minimum.reduce([np.roll(duck,-k) for k in(0,1500,3000)])
m=v[:,None]*.92+(mus*.62+fx*.6)*flt(duck,9)[:,None]; m*=np.interp(tt,[0,.02,D-.6,D],[0,1,1,0])[:,None]
sf.write(wd+'/mix.wav',np.tanh(m*.9),SR); print('rms',*[round(float((x**2).mean()**.5),4) for x in(v,mus,fx)])
