# musik + efek, disintesis dari nol. python3 suara.py <workdir> -> mix.wav
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
wd=sys.argv[1]; SR=44100; D=52.6; N=int(D*SR); rng=np.random.default_rng(5); tt=np.arange(N)/SR
mus=np.zeros((N,2)); fx=np.zeros((N,2))
def flt(a,f,k='low',o=2): return sosfilt(butter(o,np.array(f)/(SR/2),k,output='sos'),a,axis=0)
def put(b,a,t,g=1,p=0.): 
    i=int(t*SR); a=a[:max(0,N-i)]; b[i:i+len(a),0]+=a*g*min(1,1-p); b[i:i+len(a),1]+=a*g*min(1,1+p)
def env(n,a,d): e=np.exp(-np.arange(n)/SR/d); k=int(a*SR); e[:k]*=np.linspace(0,1,k); return e
def tone(f,d,a=.004,dc=.2,h=(1,.3,.1)): n=int(d*SR); q=np.arange(n)/SR; return sum(g*np.sin(2*np.pi*f*(i+1)*q) for i,g in enumerate(h))*env(n,a,dc)
def nois(d,a,dc,f,k): n=int(d*SR); return flt(rng.standard_normal(n),f,k)*env(n,a,dc)
hz=lambda m:440*2**((m-69)/12)
# laut
sea=flt(rng.standard_normal((N,2)),[120,1400],'band')*(.55+.45*np.sin(2*np.pi*tt/4.3-1.2))[:,None]
g=np.interp(tt,[0,.3,1.8,3.2,44.8,45.6,49.6,50.3],[.0,.5,.5,0,0,.5,.5,0]); fx+=sea*g[:,None]*.34
# akor per adegan (pad hangat) + bass + ketukan 112 bpm
B=60/112; ch=[(45,[57,60,64,71]),(41,[57,60,65,67]),(48,[55,60,64,67]),(43,[55,59,62,69])]
t=4.42; i=0
while t<49.7:
    r,cs=ch[i%4]; d=4*B; n=int((d+.5)*SR); q=np.arange(n)/SR; e=np.minimum(1,q/.35)*np.minimum(1,(d+.5-q)/.5)
    for j,m in enumerate(cs): 
        for de in(-.06,.06): put(mus,np.sign(np.sin(2*np.pi*hz(m+de)*q))*e,t,.018,.5*np.sign(de))
    for b in range(8):
        if b not in(3,): put(mus,tone(hz(r-12 if b%4 else r-12),.24,.004,.13,(1,.45,.2)),t+b*B/2,.2)
    if t<44.6:
        for b in range(4):
            if t>11 : k=int(.28*SR); q2=np.arange(k)/SR; put(mus,np.sin(2*np.pi*(46*q2+9*(1-np.exp(-q2*32))))*env(k,.001,.09),t+b*B,.5)
            put(mus,nois(.06,.001,.014,7000,'high'),t+(b+.5)*B,.1,.3)
            if t>11 and b%2: put(mus,nois(.16,.001,.045,[1200,6000],'band'),t+b*B,.16)
        for b,m in enumerate([0,2,1,3,2,1,3,0]): put(mus,tone(hz(cs[m]+12),.3,.003,.09,(1,.15)),t+b*B/2,.05,.5*(-1)**b)
    t+=d; i+=1
mus=flt(mus,5200)
q=np.arange(int(4.6*SR))/SR
for m,p in((45,-.3),(52,.3),(57,0),(64,.4)): put(mus,sum(np.sin(2*np.pi*hz(m)*h*q)/h**2 for h in(1,2,3))*np.minimum(1,q/1.2)*np.minimum(1,(4.6-q)/.5),0,.05,p)
# efek
def whoosh(t,d=.5,g=.5): n=int(d*SR); a=rng.standard_normal(n); lo,hi=flt(a,500),flt(a,[900,5000],'band'); k=np.linspace(0,1,n); put(fx,(lo*(1-k)*1.6+hi*k)*k**2.4,t-d,g)
def boom(t,g=.6): n=int(.9*SR); q=np.arange(n)/SR; put(fx,np.sin(2*np.pi*(38*q+7*(1-np.exp(-q*22))))*env(n,.001,.25),t,g); put(fx,nois(.2,.001,.05,2500,'low'),t,.22*g)
def tik(t,g=.12,f=2600): put(fx,nois(.03,.0005,.006,[f*.6,f*1.5],'band'),t,g*3,rng.uniform(-.4,.4))
def klik(t,g=.3): put(fx,tone(720,.05,.0005,.012),t,g*.5); put(fx,nois(.03,.0005,.005,1800,'high'),t,g)
def ding(t,m=76,g=.16): put(fx,tone(hz(m),1.1,.002,.28,(1,.2,.25,.05)),t,g)
for a in(4.42,11.6,21.72,29.6,36.02,44.88): whoosh(a,.42,.55); boom(a,.55)
for k in range(46): tik(1.74+k*.025,.09,3200)
for k in range(56): tik(12.0+k*.088+rng.uniform(-.02,.02),.10)
for k in range(5): tik(5.55+k*.11,.3,1500)
boom(6.15,.5); klik(9.75,.4); boom(15.1,.5)
for k in range(8): tik(15.5+k*.2,.3,1900)
put(fx,tone(150,.5,.003,.16,(1,.6,.5,.4)),18.12,.3); put(fx,tone(113,.6,.003,.2,(1,.6,.5,.4)),18.27,.3)
for k in range(6): tik(17.4+k*.24,.25,1200)
for m,d in((60,0),(67,.09),(72,.18),(79,.27)): ding(19.0+d,m,.12)
for k in range(5): klik(20.15+k*.1,.3)
for k in range(25): klik(22.5+k*.115+.27,.34)
for k in range(5): ding(27.62+k*.19,(72,74,76,79,84)[k],.05)
for c,v in enumerate((65,62,61,59,55)):
    for z in range(0,v,2): tik(30.44+c*.3+z*.034,.12,1000+z*28)
boom(34.0,.5); ding(34.05,76,.16); ding(34.05,83,.1)
boom(39.3,.4); whoosh(41.6,.4,.4)
for k in range(3): klik(42.05+k*.32,.4)
klik(48.17,.5); ding(48.17,72); klik(48.77,.5); ding(48.77,67)
whoosh(50.2,.4,.5); boom(50.82,.7); [ding(50.82,m,.13) for m in(57,64,69,76)]
vo,sr=sf.read(wd+'/vo.wav'); vo=resample_poly(vo,SR,sr); v=np.zeros(N); v[:min(N,len(vo))]=vo[:N]; v=flt(v,75,'high'); v/=np.abs(v).max()
e=np.sqrt(np.maximum(0,flt(v**2,7))); duck=1-.55*np.clip(e/.09,0,1); duck=np.minimum.reduce([np.roll(duck,-k) for k in(0,1500,3000)])
m=v[:,None]*.92+(mus*.42+fx*.55)*flt(duck,9)[:,None]; m*=np.interp(tt,[0,.05,D-.7,D],[0,1,1,0])[:,None]
sf.write(wd+'/mix.wav',np.tanh(m*.9),SR); print('rms vo',(v**2).mean()**.5,'mus',(mus**2).mean()**.5,'fx',(fx**2).mean()**.5)
