# musik 120 bpm + efek, tanpa narasi.  python3 suara.py <out.wav>
import json,os,sys
HH=os.path.dirname(os.path.abspath(__file__)); Q=json.load(open(HH+'/waktu.json')); wdir=os.path.dirname(os.path.abspath(sys.argv[1])); OUT=sys.argv[1]; q=open(HH+'/../2026-12-31_dua-menit/suara.py').read(); exec(q[:q.index("news(0,4.3")].replace('D=58.4',f"D={Q['DUR']}"))
G=Q['tahap']; A0=Q['tanya']; E0=Q['akhir']; z=np.arange(N)/SR; nb=lambda n: rng.standard_normal(n)
def whoosh(t,d=.5,g=.5): n=int(d*SR); a=nb(n); k=np.linspace(0,1,n); put(fx,(flt(a,600)*(1-k)*1.6+flt(a,[900,5000],'band')*k)*np.sin(np.pi*k**1.6)**2,t,g)
def boom(t,g=.5,f=38,d=.28): n=int(1.4*SR); x=np.arange(n)/SR; put(fx,np.sin(2*np.pi*(f*x+8*(1-np.exp(-x*20))))*env(n,.001,d),t,g)
def tepuk(t,g=.2):
    for j in range(7): n=int(.16*SR); put(fx,flt(nb(n),[900,3200],'band')*env(n,.001,.028),max(t+rng.normal(0,.011),0),g*.55,rng.uniform(-.8,.8))
def snare(t,g=.2): n=int(.22*SR); put(mus,flt(nb(n),[1200,7000],'band')*env(n,.001,.06),t,g)
def hat(t,g=.05): n=int(.05*SR); put(mus,flt(nb(n),7000,'high')*env(n,.001,.012),t,g,.2)
def saw(f,n,c): x=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*h*x+h)/h*np.exp(-h*f/c) for h in range(1,24) if f*h<9000)
CH=[(57,60,64),(53,57,60),(48,55,64),(55,59,62)]
for i in range(int(Q['DUR']/2)+1):
    t=i*2.; c=CH[i%4]; n=int(2.25*SR); e=np.minimum(np.arange(n)/SR/.12,1)*np.minimum((n-np.arange(n))/SR/.25,1); terang=900+ (1500 if t>=13 else 0)+(1200 if t>=21 else 0)
    for m in c:
        for dt,p in((-.06,-.5),(.07,.5)): put(mus,saw(hz(m+dt),n,terang)*e,t,.045,p)
    for b in range(8):   # bas & arpeggio
        u=t+b*.25
        if u>=4.5 or u<3.5: n2=int(.24*SR); put(mus,saw(hz(c[0]-12 if c[0]>50 else c[0]),n2,500)*env(n2,.004,.13),u,.15)
        if u>=13: put(mus,tone(hz(c[(b*2)%3]+12+(12 if b%4==3 else 0)),.3,.002,.07,(1,.3,.12)),u,.055,.4*(-1)**b)
for b in range(int(Q['DUR']*2)):
    u=b*.5; diam=3.5<=u<4.5 or 20.5<=u<21
    if diam: continue
    if u>=7 or u<3.5: put(mus,kick(),u,.42)
    if b%2 and (u>=9 or u<3.5): snare(u,.20)
    if u>=11: hat(u+.25); hat(u+.125,.02); hat(u+.375,.02)
for s in(0.,15.,17.,21.,23.,24.,26.): [tepuk(s+x,.34) for x in(0,.5,1.,1.25,1.5) if s+x<Q['DUR']-.2]   # irama tepuk tribun
# langkah
for i,t in enumerate([A0]+G+[E0]): whoosh(t-.02,.55,.55); boom(t+.02,.45)
n=int(.5*SR); 
for k,t in enumerate((13.05,13.18,13.34)): put(fx,flt(nb(n),[150,1800],'band')*env(n,.001,.05)+.5*np.sin(2*np.pi*62*np.arange(n)/SR)*env(n,.001,.12),t,.55-.08*k,(-.5,.5,0)[k])   # saklar lampu
for a,d in((11.6,1.4),(19.8,1.2)): n=int(d*SR); k=np.linspace(0,1,n); put(fx,flt(nb(n),[700,6000],'band')*k**3,a,.30); put(fx,np.sin(2*np.pi*np.cumsum(180+700*k**2)/SR)*k**2.5,a,.10)
# suasana: penonton, mobil, hujan
rm=lambda p:(np.interp(z,*zip(*p)))[:,None]; st=lambda lo,hi: np.c_[flt(nb(N),[lo,hi],'band'),flt(nb(N),[lo,hi],'band')]
orang=st(300,1400)*(1+.35*np.sin(2*np.pi*.37*z)*np.sin(2*np.pi*.21*z+1))[:,None]+.5*st(1400,3000); fx+=orang*rm([(0,.10),(3.4,.10),(3.6,.01),(13,.0),(13.6,.07),(17,.08),(18,.12),(20.9,.10),(21.2,.20),(23.8,.15),(28,.12)])
fx+=st(120,700)*rm([(0,0),(15,0),(15.4,.16),(16.8,.14),(17.4,.05),(28,.04)]); fx+=st(2500,9000)*rm([(0,.022),(3.4,.022),(3.6,0),(17,0),(17.5,.040),(28,.036)])
for t0,h in json.load(open(HH+'/letusan.json')):
    if t0<0 or t0>Q['DUR']-.1: continue
    n=int(1.1*SR); x=nb(n); g=rng.uniform(.5,1); p=rng.uniform(-.7,.7); put(fx,(flt(x,420)*2.6*env(n,.001,.14)+flt(x,[900,5000],'band')*env(n,.001,.035)*.7)*g,t0+.06,.34,p); c=flt(nb(n),3000,'high')*(rng.random(n)<.02)*env(n,.15,.3); put(fx,c*g,t0+.35,.5,p)
m=mus*.62+fx*.62; m*=np.interp(z,[0,.01,Q['DUR']-.5,Q['DUR']],[0,1,1,0])[:,None]; sf.write(OUT,np.tanh(m*1.05),SR)
