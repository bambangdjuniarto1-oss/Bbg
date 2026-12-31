# musik + efek disintesis dari nol, pakai alat dari 'dua menit'. python3 suara.py <workdir> -> mix.wav
import os
q=open(os.path.dirname(os.path.abspath(__file__))+'/../2026-12-31_dua-menit/suara.py').read()
exec(q[:q.index("news(0,4.3")].replace('D=58.4','D=29.4'))
def whoosh(t,d=.4,g=.5): n=int(d*SR); a=rng.standard_normal(n); k=np.linspace(0,1,n); put(fx,(flt(a,600)*(1-k)*1.6+flt(a,[900,5000],'band')*k)*k**2.2,t-d,g)
def boom(t,g=.5): n=int(.9*SR); z=np.arange(n)/SR; put(fx,np.sin(2*np.pi*(38*z+8*(1-np.exp(-z*20))))*env(n,.001,.26),t,g)
def plop(t,f=300,g=.3,p=0): n=int(.14*SR); z=np.arange(n)/SR; put(fx,np.sin(2*np.pi*f*(z+.9*z*z*4))*env(n,.002,.035),t,g,p)
def tuk(t,g=.2,p=0,f=420): put(fx,tone(f,.09,.001,.018,(1,.5,.3)),t,g,p); put(fx,nois(.05,.0005,.01,1500,'high'),t,g*.35,p)
def radio(t,f): n=int(.12*SR); put(fx,np.sin(2*np.pi*f*np.arange(n)/SR)*np.hanning(n)**.25,t,.055)
C=[0,5.7,11.867,19.1,24.467]
# 1-2: tegang (dengung rendah + denyut), 3-4: denyut berita, 5: mayor, terbuka
for a,b,f in((0,5.75,55),(5.7,11.9,43.65)): z=np.arange(int((b-a)*SR))/SR; put(mus,sum(g*np.sin(2*np.pi*f*h*z+.6*np.sin(z*.9*h)) for h,g in((1,1),(2,.55),(3,.3),(4.02,.16)))*np.minimum(1,z/.25+.35)*np.minimum(1,(b-a-z)/.3),a,.15)
for i in range(11): put(mus,kick(),i*.52,.34); put(mus,kick(),i*.52+.16,.18)
news(C[1],C[2],AM[1:]+AM[:1],0,.75); news(C[2],C[3],AM,1,.9); news(C[3],C[4],AM[2:]+AM[:2],1,.95); news(C[4],D,CM,1,.85)
for t,c,g in((0,(45,57,64,69),.9),(C[1],(41,57,65),.8),(C[2],(45,57,64),.6),(C[3],(48,60,67),.7),(C[4],(48,60,64,67,72),.9)): pukul(t,c,g)
mus=flt(mus,6500)
# napas di dalam helm
for i,t in enumerate(np.arange(.1,11.6,1.55)):
    for d,L,f,g in((0,.62,(500,2600),.16),(.78,.6,(300,1500),.12)): n=int(L*SR); put(fx,flt(rng.standard_normal(n),f,'band')*np.hanning(n),t+d,g*(1. if t<5.5 else .55))
radio(.02,2525); radio(11.7,2475); tuk(2.55,.6,-.2,170); boom(2.56,.6); whoosh(3.3,.7,.35)
for a in C[1:]: whoosh(a+.03,.4,.55); boom(a,.42)
for k in range(22): tuk(13.62+k*.083+rng.uniform(-.02,.02),.07,rng.uniform(-.25,.25),1500+rng.uniform(-200,300))
for k in range(26): plop(15.78+k*.052,280+k*22,.15,.4*np.sin(k))
for i,t in enumerate((16.72,17.45,18.2)): put(fx,tone(hz(69+i*4),.6,.002,.16,(1,.25)),t,.13); tuk(t,.2,0,500)
for i,t in enumerate((22.12,23.07,23.7)): whoosh(t+.42,.42,.35); put(fx,tone(hz(72+i*4),.7,.002,.2,(1,.25)),t+.4,.12)
plop(26.4,420,.4); 
vo,sr=sf.read(wd+'/vo.wav'); vo=resample_poly(vo,SR,sr); v=np.zeros(N); k=min(N,len(vo)); v[:k]=vo[:k]; v=flt(v,75,'high'); v/=np.abs(v).max()
e=np.sqrt(np.maximum(0,flt(v**2,7))); duck=1-.5*np.clip(e/.09,0,1); duck=np.minimum.reduce([np.roll(duck,-k) for k in(0,1500,3000)])
m=v[:,None]*.92+(mus*.62+fx*.6)*flt(duck,9)[:,None]; m*=np.interp(tt,[0,.01,D-.12,D],[0,1,1,0])[:,None]
sf.write(wd+'/mix.wav',np.tanh(m*.9),SR); print('rms',*[round(float((x**2).mean()**.5),4) for x in(v,mus,fx)])
