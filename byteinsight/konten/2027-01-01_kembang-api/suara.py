# suara asli video + narasi + efek hitungan. python3 suara.py <workdir> <video asli> -> mix.wav
import os,json,subprocess,sys
HH=os.path.dirname(os.path.abspath(__file__)); Q=json.load(open(HH+'/waktu.json')); q=open(HH+'/../2026-12-31_dua-menit/suara.py').read(); exec(q[:q.index("news(0,4.3")].replace('D=58.4',f"D={Q['DUR']}"))
B_,C_,D_,E_,F_=[Q[k] for k in'BCDEF']; DT=json.load(open(HH+'/dentum.json'))
def whoosh(t,d=.4,g=.5): n=int(d*SR); a=rng.standard_normal(n); k=np.linspace(0,1,n); put(fx,(flt(a,600)*(1-k)*1.6+flt(a,[900,5000],'band')*k)*k**2.2,t-d,g)
def boom(t,g=.5): n=int(.9*SR); z=np.arange(n)/SR; put(fx,np.sin(2*np.pi*(38*z+8*(1-np.exp(-z*20))))*env(n,.001,.26),t,g)
def koin(t,m,g=.1,p=0): put(fx,tone(hz(m),.35,.001,.07,(1,.35,.2)),t,g,p); put(fx,tone(hz(m+5),.4,.001,.09,(1,.3)),t+.05,g,p)
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[2],'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float); asli=np.zeros((N,2)); X=int(.4*SR); p=0
while p<N:   # diulang dengan sambungan halus
    s=a.copy(); r=np.linspace(0,1,X)[:,None]; s[-X:]*=r[::-1]; s[:X]*=(r if p else 1); k=min(len(s),N-p); asli[p:p+k]+=s[:k]; p+=len(s)-X
asli/=np.sqrt((asli**2).mean())
for k,t in enumerate(DT): put(fx,tone(hz((88,91,86,93,90)[k%5]),.12,.001,.02,(1,.2)),t,.05,(-.3,.3,0,.5,-.5)[k%5])
for t in(B_,C_,D_,E_,F_): whoosh(t+.03,.4,.45); boom(t,.4)
for i,t in enumerate(Q['r'][:3]): koin(t,(76,79,88)[i],.15)
for s0,d,n in((D_+Q['m0'],Q['md'],24),(E_+Q['e0'],Q['ed'],22)):
    for j in range(n): put(fx,tone(hz(70+j),.12,.001,.03,(1,.2)),s0+d*(1-(1-j/n)**.5),.07)
boom(E_+Q['e0']+Q['ed'],.9); koin(E_+Q['e0']+Q['ed'],91,.2)
for t in np.arange(0,F_,.52): put(mus,kick(),t,.28)
z=np.arange(N)/SR; mus+=(sum(g*np.sin(2*np.pi*55*h*z+.5*np.sin(z*.8*h)) for h,g in((1,1),(2,.5),(3,.25)))*.10)[:,None]
vo,sr=sf.read(wd+'/vo.wav'); vo=resample_poly(vo,SR,sr); v=np.zeros(N); k=min(N,len(vo)); v[:k]=vo[:k]; v=flt(v,75,'high'); v/=np.abs(v).max()
e=np.sqrt(np.maximum(0,flt(v**2,7))); duck=1-.62*np.clip(e/.09,0,1); duck=np.minimum.reduce([np.roll(duck,-k) for k in(0,1500,3000)]); dk=flt(duck,9)[:,None]
m=v[:,None]*.95+asli*.13*dk+(mus*.5+fx*.6)*dk; m*=np.interp(tt,[0,.01,D-.25,D],[0,1,1,0])[:,None]; sf.write(wd+'/mix.wav',np.tanh(m*.95),SR)
