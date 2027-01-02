# musik 120 bpm + efek, tanpa narasi.  python3 suara.py <out.wav>
import json,os,sys
HH=os.path.dirname(os.path.abspath(__file__)); Q=json.load(open(HH+'/waktu.json')); wdir=os.path.dirname(os.path.abspath(sys.argv[1])); OUT=sys.argv[1]; q=open(HH+'/../2026-12-31_dua-menit/suara.py').read(); exec(q[:q.index("news(0,4.3")].replace('D=58.4',f"D={Q['DUR']}"))
G=Q['kata']; A0=Q['polos']; B0=Q['sebut']; J0=Q['jadi']; E0=Q['tanya']; z=np.arange(N)/SR; nb=lambda n: rng.standard_normal(n)
def whoosh(t,d=.5,g=.5): n=int(d*SR); a=nb(n); k=np.linspace(0,1,n); put(fx,(flt(a,600)*(1-k)*1.6+flt(a,[900,5000],'band')*k)*np.sin(np.pi*k**1.6)**2,t,g)
def boom(t,g=.5,f=38,d=.28): n=int(1.4*SR); x=np.arange(n)/SR; put(fx,np.sin(2*np.pi*(f*x+8*(1-np.exp(-x*20))))*env(n,.001,d),t,g)
def snare(t,g=.2): n=int(.22*SR); put(mus,flt(nb(n),[1200,7000],'band')*env(n,.001,.06),t,g)
def hat(t,g=.05): n=int(.05*SR); put(mus,flt(nb(n),7000,'high')*env(n,.001,.012),t,g,.2)
def saw(f,n,c): x=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*h*x+h)/h*np.exp(-h*f/c) for h in range(1,24) if f*h<9000)
# pelog-ish: nada gamelan lembut di atas bas elektronik
def bonang(f,t,g,p=0): n=int(1.8*SR); x=np.arange(n)/SR; put(mus,sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-x*d) for r,a,d in((1,1,3.2),(2.01,.35,5),(2.76,.30,7),(5.1,.10,12)))*np.minimum(x/.002,1),t,g,p)
CH=[(50,57,62,65),(46,53,58,65),(41,53,57,60),(48,55,60,64)]; BP=113; S4=60/BP/4*2
P0=[0,2,1,3,2,1,3,2]
BT=60/112.5   # 8 ketuk = 4,267 dtk
for i in range(int(Q['DUR']/(4*BT))+1):
    t=i*4*BT; c=CH[i%4]; n=int(4.3*BT*SR); e=np.minimum(np.arange(n)/SR/.2,1)*np.minimum((n-np.arange(n))/SR/.3,1); pol=A0<=t+.5<G[0]; cut=700 if pol else 900+80*max(t-7,0)
    for m in c[1:]:
        for dt,p in((-.06,-.5),(.07,.5)): put(mus,saw(hz(m+dt),n,cut)*e,t,.030,p)
    for b in range(8):
        u=t+b*BT/2
        if not(A0<=u<G[0]): n2=int(.28*SR); put(mus,saw(hz(c[0]-12 if c[0]>45 else c[0]),n2,480)*env(n2,.004,.15),u,.17)
        if u<A0 or u>=G[1]: bonang(hz(c[P0[(b+i)%8]]+12+(12 if b%4==3 else 0)),u,.060,.45*(-1)**b)
        elif b%4==0: bonang(hz(c[1]+12),u,.05)
for b in range(int(Q['DUR']/BT)):
    u=b*BT
    if A0-.1<=u<G[0]-.1 or J0-.45<=u<J0-.05: continue
    put(mus,kick(),u,.44)
    if b%2 and (u>=G[2] or u<A0): snare(u,.17)
    if u>=G[3] or u<A0: hat(u+BT/2); hat(u+BT/4,.02); hat(u+BT*.75,.02)
for t in [A0,B0]: whoosh(t-.02,.5,.4)
for i,t in enumerate(G): whoosh(t-.04,.55,.5); boom(t+.02,.42); bonang(hz((62,64,65,69,70,72,74,77)[i]),t+.05,.16)
whoosh(J0-.1,.9,.55); boom(J0,.7,34,.45); whoosh(E0-.02,.45,.35)
d=1.1; n=int(d*SR); k=np.linspace(0,1,n); put(fx,flt(nb(n),[700,6000],'band')*k**3,J0-d,.30)
# suasana: angin terbang, sawah, air kolam
rm=lambda p:(np.interp(z,*zip(*p)))[:,None]; st=lambda lo,hi: np.c_[flt(nb(N),[lo,hi],'band'),flt(nb(N),[lo,hi],'band')]
fx+=st(140,900)*(1+.4*np.sin(2*np.pi*.5*z)*np.sin(2*np.pi*.31*z+1))[:,None]*rm([(0,.20),(4.1,.22),(4.3,.03),(7.3,.03),(7.6,.10),(10,.06),(17,.06),(17.8,.16),(20,.20),(22.5,.24),(24,.12),(30,.08)])
jk=(np.sin(2*np.pi*4350*z)*(np.sin(2*np.pi*31*z)>0)*(np.sin(2*np.pi*1.7*z)>-.2)+.7*np.sin(2*np.pi*5100*z)*(np.sin(2*np.pi*23*z)>.2)*(np.sin(2*np.pi*1.1*z+2)>0))[:,None]*np.array([[.8,1.]]); fx+=jk*rm([(0,.010),(4.1,.010),(4.3,0),(7.4,0),(8,.006),(10,.002),(18,.005),(21,.010),(30,.010)])
fx+=st(400,3800)*(.6+.4*np.sin(2*np.pi*.9*z)*np.sin(2*np.pi*2.3*z))[:,None]*rm([(0,0),(17.8,0),(18.2,.14),(20,.10),(20.8,0),(30,0)])
m=mus*.62+fx*.62; m*=np.interp(z,[0,.01,Q['DUR']-.5,Q['DUR']],[0,1,1,0])[:,None]; sf.write(OUT,np.tanh(m*1.05),SR)
