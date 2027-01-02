# dipakai lewat adegan.py. lantai z=0, +y = arah terbang
def atap(cx,cy,cin,usuk=.55):   # cin: (setengah x, setengah y, z) dari tepi ke puncak
    sud=lambda q,dz=0,ins=0: np.array([[cx-q[0]+ins,cy-q[1]+ins,q[2]+dz],[cx+q[0]-ins,cy-q[1]+ins,q[2]+dz],[cx+q[0]-ins,cy+q[1]-ins,q[2]+dz],[cx-q[0]+ins,cy+q[1]-ins,q[2]+dz]])
    for a,b in zip(cin[:-1],cin[1:]):
        A,B=sud(a),sud(b); Ai,Bi=sud(a,-.17),sud(b,-.17)
        for i in range(4):
            j=(i+1)%4; p=[A[i],A[j],B[j],B[i]]; e=nrm(A[j]-A[i]); u=lambda v:(v-A[i])@e; n=np.cross(A[j]-A[i],B[i]-A[i]); n=nrm(n); up=np.cross(n,e); vv=lambda v:(v-A[i])@up; bidang(GENTENG,[p],[[(u(v),vv(v)) for v in p]]); q=[Ai[i],Ai[j],Bi[j],Bi[i]]; bidang(PAPAN,[q],[[(vv(v),u(v)) for v in q]],balik=True)
            if np.linalg.norm(B[j]-B[i])>.2 or 1:
                L=np.linalg.norm(A[j]-A[i]); m=int(L/usuk)
                for k in range(1,m):   # usuk
                    s=k/m; x=u(A[i])+s*L; lo=A[i]+e*x; ub0,ub1=u(B[i]),u(B[j]); hi=vv(B[i]); f=1.
                    if x<ub0: f=x/max(ub0,1e-6)
                    if x>ub1: f=(L-x)/max(L-ub1,1e-6)
                    if f*hi<.25: continue
                    batang(JATI,lo-n*.24,lo+up*hi*f-n*.24,.07,.10,bv=.006)
            batang(GENTENG,A[i]+[0,0,.06],B[i]+[0,0,.06],.24,.2,bv=.07); batang(GELAP,A[i]-[0,0,.28],B[i]-[0,0,.28],.14,.2)
            if a is cin[0]: batang(GELAP,A[i]-[0,0,.10],A[j]-[0,0,.10],.07,.26)
    T=sud(cin[-1]); batang(GENTENG,T[0]*.5+T[3]*.5+[0,0,.08],T[1]*.5+T[2]*.5+[0,0,.08],.34,.3,bv=.1) if cin[-1][0]>cin[-1][1] else batang(GENTENG,T[0]*.5+T[1]*.5+[0,0,.08],T[2]*.5+T[3]*.5+[0,0,.08],.34,.3,bv=.1)
def saka(x,y,h,w=.26,ump=True):
    if ump: z0=.42; putar(LBATU,[(0,0),(w*1.25,0),(w*1.25,.10),(w*1.0,.20),(w*.82,z0),(0,z0)],(x,y,0),4,R=np.array([[.7071,-.7071,0],[.7071,.7071,0],[0,0,1]]),halus=False)
    else: z0=0
    kotak(JATI,(x,y,(z0+h)/2),(w,w,h-z0),b=.025,serat=2); kotak(GELAP,(x,y,z0+.10),(w*1.18,w*1.18,.12),b=.02); kotak(GELAP,(x,y,h-.25),(w*1.18,w*1.18,.14),b=.02); kotak(KUNING,(x,y,z0+.20),(w*1.06,w*1.06,.035),b=.008)
def tumpang(cx,cy,ax,ay,z,n=5):   # tumpang sari: balok bersusun makin ke dalam
    for k in range(n):
        a,b=ax-k*.36,ay-k*.36; zz=z+k*.27; m=JATI if k%2 else GELAP
        for s in(-1,1): kotak(m,(cx,cy+s*b,zz),(2*a+.5,.24,.20),b=.02); kotak(m,(cx+s*a,cy,zz+.01),(.24,2*b+.5,.20),b=.02); kotak(KUNING,(cx,cy+s*(b-.125),zz-.06),(2*a,.012,.03),b=.002); kotak(KUNING,(cx+s*(a-.125),cy,zz-.06),(.012,2*b,.03),b=.002)
    a,b=ax-n*.36+.2,ay-n*.36+.2; zz=z+n*.27-.1; bidang(UKIR,[[(cx-a,cy-b,zz),(cx-a,cy+b,zz),(cx+a,cy+b,zz),(cx+a,cy-b,zz)]],[[(0,0),(0,1.*b/a),(2,1.*b/a),(2,0)]])
def panel(x0,y0,x1,y1,z0,z1,bagi,tb=.07,dua=True):   # gebyok: bingkai + panel ukir
    a,b=np.array([x0,y0]),np.array([x1,y1]); L=np.linalg.norm(b-a); e=(b-a)/L; n=np.array([e[1],-e[0]]); rz=math.atan2(e[1],e[0]); P=lambda s,z,o=0: np.r_[a+e*s+n*o,z]
    kotak(GELAP,P(L/2,(z0+z1)/2),(L,tb*.5,z1-z0),rz,serat=2)
    for i in range(bagi):
        s0,s1=L*i/bagi+.09,L*(i+1)/bagi-.09; h=z1-z0-.18
        for sg in((1,-1) if dua else (1,)):
            o=sg*(tb*.25+.012); q=[P(s0,z0+.09,o),P(s1,z0+.09,o),P(s1,z1-.09,o),P(s0,z1-.09,o)]; r=(h/(s1-s0))/2.; uv=[(0,0),(1,0),(1,r),(0,r)]; bidang(UKIR,[q],[uv],balik=sg<0)
    for i in range(bagi+1): kotak(JATI,P(L*i/bagi,(z0+z1)/2),(.16,tb*1.7,z1-z0),rz,b=.012,serat=2)
    for z in(z0+.05,z1-.05): kotak(JATI,P(L/2,z),(L,tb*1.9,.14),rz,b=.012,serat=0)
def pot(mat,x,y,z,r,h): putar(mat,[(0,0),(r*.62,0),(r*.70,h*.05),(r*.98,h*.55),(r,h*.72),(r*.86,h*.94),(r*.92,h),(r*.80,h),(r*.78,h*.88),(0,h*.86)],(x,y,z))
def guci(mat,x,y,z,r,h): putar(mat,[(0,0),(r*.45,0),(r*.62,h*.10),(r,h*.42),(r*.92,h*.60),(r*.45,h*.82),(r*.34,h*.90),(r*.48,h),(r*.40,h),(r*.28,h*.9),(0,h*.8)],(x,y,z))
def gantung(x,y,z,r,h,top,mat=None):   # lampu kubah rotan
    putar(mat or ROTAN,[(.05,h),(r*.45,h*.93),(r*.80,h*.62),(r,0),(r*.97,0),(r*.77,h*.60),(r*.42,h*.89),(.04,h*.96)],(x,y,z),36); putar(LAMPU,[(0,.0),(.07,.03),(.085,.09),(.06,.16),(0,.18)],(x,y,z+h*.35)); batang(HITAM,(x,y,z+h),(x,y,top),.012)
def kursi(x,y,rz,mat=None):   # kursi makan: kayu + dudukan rotan
    c,s=math.cos(rz),math.sin(rz); R=np.array([[c,-s,0],[s,c,0],[0,0,1]]); P=lambda a,b,z: np.array([x,y,0])+R@np.array([a,b,z])
    for a in(-.21,.21): batang(JATI,P(a,-.20,0),P(a,-.19,.44),.04); batang(JATI,P(a,.21,0),P(a*.95,.27,.90),.04)
    kotak(JATI,P(0,0,.43),(.48,.46,.05),rz,b=.015); bantal(mat or KAIN,P(0,0,.475),(.45,.43,.07),rz,.3); kotak(ROTAN,P(0,.255,.70),(.40,.02,.26),rz); kotak(JATI,P(0,.27,.88),(.46,.035,.07),rz,b=.012)
def malas(x,y,rz):   # kursi santai rotan
    c,s=math.cos(rz),math.sin(rz); R=np.array([[c,-s,0],[s,c,0],[0,0,1]]); P=lambda a,b,z: np.array([x,y,0])+R@np.array([a,b,z])
    for a in(-.36,.36): batang(JATI,P(a,-.38,0),P(a,-.34,.60),.05); batang(JATI,P(a,.36,0),P(a,.46,.66),.05); batang(JATI,P(a,-.42,.60),P(a,.50,.60),.07,.035,bv=.012)
    rb=R@np.array([[1,0,0],[0,math.cos(-.10),-math.sin(-.10)],[0,math.sin(-.10),math.cos(-.10)]]); kotak(ROTAN,P(0,0,.36),(.70,.74,.05),R=rb,b=.02); rb2=R@np.array([[1,0,0],[0,math.cos(1.25),-math.sin(1.25)],[0,math.sin(1.25),math.cos(1.25)]]); kotak(ROTAN,P(0,.50,.68),(.70,.72,.04),R=rb2,b=.02); bantal(KAIN,P(0,-.02,.46),(.64,.70,.17),e=.38,R=rb); bantal(TERAKOTA,P(0,.36,.72),(.56,.48,.16),e=.45,R=rb2)
def papan(x0,x1,y0,y1,z,lb=.2,mat=None):
    x=x0
    while x<x1-.02:
        y=y0-rng.uniform(0,1.5)
        while y<y1: l=rng.uniform(1.6,2.9); a,b=max(y,y0),min(y+l,y1); (b-a>.05) and kotak(mat or JATI,(x+lb/2,(a+b)/2,z-.02),(lb-.006,b-a-.006,.04),b=.004,serat=1); y+=l
        x+=lb
def lempeng(mat,x0,x1,y0,y1,z): bidang(mat,[[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]],[[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]])
def dinding(mat,x0,y0,x1,y1,z0,z1,tb=.3): a,b=np.array([x0,y0,0.]),np.array([x1,y1,0.]); c=(a+b)/2; c[2]=(z0+z1)/2; L=np.linalg.norm(b-a); kotak(mat,c,(L,tb,z1-z0),math.atan2(y1-y0,x1-x0),b=.02,serat=0)
# ---- pendopo (pusat 0,-14)
kotak(LBATU,(0,-14,-.25),(14.6,13.6,.44),b=.03); lempeng(TEGEL,-6.9,6.9,-20.4,-7.9,.003); [kotak(LBATU,(0,-14+s*6.45,-.02),(14.6,.55,.07),b=.015) for s in(-1,1)]; [kotak(LBATU,(s*7.05,-14,-.02),(.5,13.6,.07),b=.015) for s in(-1,1)]
for i in range(3): kotak(LBATU,(0,-20.95-i*.38,-.09-.12*i),(5.2,.42,.13),b=.02)
atap(0,-14,[(8.3,8.1,3.25),(4.9,4.9,4.55),(3.0,3.0,5.7),(1.7,.05,9.1)])
for x in(-2.9,2.9):
    for y in(-16.9,-11.1): saka(x,y,4.7,.32)
for x in(-5.9,-1.95,1.95,5.9):
    for y in(-19.7,-8.3): saka(x,y,3.7,.20)
for y in(-15.9,-12.1):
    for x in(-5.9,5.9): saka(x,y,3.7,.20)
for s in(-1,1): kotak(GELAP,(0,-14+s*5.7,3.62),(12.2,.18,.22),b=.02); kotak(GELAP,(s*5.9,-14,3.62),(.18,11.6,.22),b=.02)
tumpang(0,-14,2.9,2.9,4.45,5); gantung(0,-14,3.25,.62,.52,5.6)
for x in(-4.6,4.6):   # bangku panjang + gong + pot
    kotak(JATI,(x,-14,.42),(.62,2.8,.06),b=.02); [kotak(JATI,(x+a,-14+b,.2),(.08,.08,.40)) for a in(-.22,.22) for b in(-1.25,1.25)]; [bantal(BATIK,(x-.02*np.sign(x),-14+b,.62),(.18,.5,.42),0,.45,skuv=1.5) for b in(-1.05,1.0)]; bantal(KAIN,(x,-14,.50),(.58,2.6,.12),0,.25)
# ---- rumah utama (x -8..8, y -6..16)
kotak(LBATU,(0,5,-.25),(17.4,23.4,.44),b=.03); lempeng(TEGEL,-8.1,8.1,-7.9,4.6,.006); papan(-8.,8.,4.6,16.2,.012,.2)
lempeng(LBATU,-8.1,8.1,4.45,4.75,.018)
atap(0,5,[(10.9,13.9,3.75),(6.3,8.7,5.55),(3.9,5.0,6.9),(.05,3.0,11.2)],.62)
for x in(-3.5,3.5):
    for y in(.2,9.8): saka(x,y,5.6,.36)
tumpang(0,5,3.5,4.8,5.35,6)
for x in(-8,8):
    for y in(-6,-.5,5,10.5,16): saka(x,y,4.25,.24,False)
for x in(-2.9,2.9): saka(x,16,4.25,.24,False)
for s in(-1,1): kotak(GELAP,(0,5+s*11,4.15),(16.4,.22,.26),b=.02); kotak(GELAP,(s*8,5,4.15),(.22,22.3,.26),b=.02)
panel(-8,-6,-1.75,-6,0,3.5,4); panel(1.75,-6,8,-6,0,3.5,4); panel(-1.75,-6,1.75,-6,3.0,4.0,2); dinding(PLES,-8,-6,8,-6,4.0,4.35,.12)
for s in(-1,1): kotak(JATI,(s*1.75,-6,1.5),(.18,.26,3.),b=.02); kotak(KUNING,(s*1.75,-6,.35),(.20,.28,.05))
# daun pintu terbuka ke dalam
for s in(-1,1): panel(s*1.72,-5.9,s*2.35,-4.55,.03,2.95,1,.05)
# sisi kiri: ukiran besar lalu batu candi
panel(-7.86,-.35,-7.86,5.35,.0,3.9,4,.10,True); dinding(BATU,-8.05,-6,-8.05,-.3,0,4.1,.26); dinding(BATU,-8.05,5.3,-8.05,16,0,4.1,.26)
# sisi kanan: kisi kayu, cahaya sore masuk lewat sini
for a,b in((-6,-.5),(-.5,5),(5,10.5),(10.5,16)):
    for y in np.arange(a+.25,b-.1,.24): kotak(JATI,(8.,y,2.05),(.045,.055,3.95),b=.006,serat=2)
    for z in(.10,1.1,2.9,3.95): kotak(GELAP,(8.02,(a+b)/2,z),(.07,b-a,.09),b=.01)
# ruang duduk
lempeng(BATIK,-7.1,-2.5,.1,4.5,.022); [kotak(GELAP,(-4.8,2.3+s*2.25,.012),(4.7,.07,.022),b=.004) for s in(-1,1)]
kotak(JATI,(-6.75,2.3,.17),(1.02,3.5,.12),b=.02); [kotak(JATI,(-6.75+a,2.3+b,.06),(.09,.09,.14)) for a in(-.4,.4) for b in(-1.6,1.6)]
for i in range(3): bantal(KAIN,(-6.66,1.18+1.12*i,.37),(.98,1.10,.30),0,.28); bantal(KAIN,(-7.10,1.18+1.12*i,.72),(.30,1.08,.58),0,.38)
for y,m in((.80,BATIK),(1.35,TERAKOTA),(3.25,HIJAU),(3.78,BATIK)): bantal(m,(-6.80,y,.70),(.20,.50,.46),.12*(1 if y<2 else -1),.48,skuv=1.6)
[kotak(JATI,(-6.75,2.3+s*1.82,.42),(1.0,.10,.50),b=.03) for s in(-1,1)]
putar(JATI,[(0,.33),(.66,.33),(.70,.36),(.70,.40),(.66,.42),(0,.42)],(-4.95,2.3,0),40,skuv=1.); putar(GELAP,[(.16,0),(.20,.04),(.10,.18),(.13,.33)],(-4.95,2.3,0)); guci(KBIRU,-4.85,2.52,.42,.10,.26); [kotak(m,(-5.15,2.1,.435+.03*i),(.30,.21,.026),.2+.25*i,b=.003) for i,m in enumerate((TERAKOTA,KERAMIK,HIJAU))]; putar(KERAMIK,[(0,0),(.05,0),(.13,.05),(.15,.08),(.14,.08),(.11,.05),(0,.03)],(-4.72,2.1,.42))
malas(-3.05,1.35,-math.pi/2-.25); malas(-3.05,3.35,-math.pi/2+.25)
for x,y,z,r in((-4.95,2.3,2.55,.52),(-5.75,1.25,2.95,.34),(-4.25,3.45,3.05,.38)): gantung(x,y,z,r,r*.8,5.6)
# lampu lantai + guci besar + pot
guci(KBIRU,-7.35,-1.15,0,.30,.95); guci(TERAKOTA,-6.85,-1.55,0,.22,.62); pot(LBATU,-7.2,-4.9,0,.42,.62); pot(KERAMIK,7.1,-4.9,0,.42,.62); pot(KERAMIK,-7.2,6.3,0,.36,.55); pot(LBATU,7.1,15.1,0,.42,.62); pot(TERAKOTA,-7.1,15.2,0,.42,.62); pot(KERAMIK,3.7,15.2,0,.30,.48)
# konsol kanan depan: guci & cermin
kotak(JATI,(7.35,-2.2,.78),(.48,2.2,.06),b=.015); [kotak(JATI,(7.35+a,-2.2+b,.38),(.06,.06,.76)) for a in(-.18,.18) for b in(-1.0,1.0)]; [guci(m,7.35,y,.81,r,h) for m,y,r,h in((KBIRU,-2.9,.15,.42),(KERAMIK,-2.5,.10,.24),(KUNING,-1.6,.12,.30))]
# ruang makan
MX,MY=5.3,4.3; kotak(JATI,(MX,MY,.73),(1.15,3.5,.08),b=.03,serat=1); [kotak(GELAP,(MX,MY+s*1.25,.35),(.80,.10,.70),b=.02) for s in(-1,1)]; kotak(GELAP,(MX,MY,.25),(.08,2.5,.10))
for i in range(4): y=MY-1.26+.84*i; kursi(MX-.82,y,math.pi/2,TERAKOTA if i%2 else KAIN); kursi(MX+.82,y,-math.pi/2,KAIN if i%2 else TERAKOTA)
for i in range(4): y=MY-1.26+.84*i; [putar(KERAMIK,[(0,.004),(.09,.004),(.14,.022),(.135,.026),(.085,.012),(0,.012)],(MX+s*.36,y,.77)) for s in(-1,1)]
guci(KBIRU,MX,MY-.3,.77,.12,.34); putar(KUNING,[(0,0),(.10,0),(.17,.06),(.16,.065),(.09,.02),(0,.02)],(MX,MY+.75,.77))
for y in(-1.15,0,1.15): gantung(MX,MY+y,2.05,.27,.26,5.4)
# dapur kiri belakang
kotak(BATU,(-4.7,11.6,.44),(1.0,3.4,.86),b=.02,serat=1); kotak(KERAMIK,(-4.7,11.6,.90),(1.16,3.6,.06),b=.015); [ (putar(JATI,[(0,.62),(.17,.62),(.19,.65),(.17,.69),(0,.69)],(-3.75,y,0),20),[batang(HITAM,(-3.75+a,y+b,0),(-3.75+a*.5,y+b*.5,.62),.022) for a in(-.17,.17) for b in(-.17,.17)]) for y in(10.5,11.6,12.7)]
kotak(JATI,(-7.55,11.2,.44),(.66,7.2,.86),b=.01,serat=1); kotak(KERAMIK,(-7.53,11.2,.90),(.72,7.3,.05),b=.01); [kotak(GELAP,(-7.21,y,.44),(.012,.02,.80)) for y in np.arange(7.9,14.9,.6)]; [kotak(KUNING,(-7.20,y+.3,.74),(.02,.20,.02)) for y in np.arange(7.9,14.5,.6)]
for z in(1.65,2.15): kotak(JATI,(-7.72,11.2,z),(.34,6.4,.05),b=.01,serat=1)
for i,y in enumerate(np.arange(8.3,14.3,.42)): m=(KERAMIK,KBIRU,TERAKOTA,KUNING,KERAMIK)[i%5]; z=1.68 if i%2 else 2.18; guci(m,-7.72,y,z,.07+.03*((i*7)%3),.20+.05*((i*5)%3))
for y in(10.5,11.6,12.7): gantung(-4.7,y,2.15,.24,.24,5.2,TERAKOTA if 0 else None)
putar(KERAMIK,[(0,0),(.10,0),(.22,.09),(.24,.13),(.22,.13),(.10,.03),(0,.02)],(-4.6,12.4,.93)); [bantal(TERAKOTA,(-4.6+a,12.4+b,1.02),(.10,.10,.10),0,1.) for a,b in((-.06,0),(.06,.04),(0,-.07))]
# sudut baca kanan belakang: dipan
kotak(JATI,(6.5,12.6,.30),(1.5,2.9,.12),b=.02,serat=1); [kotak(JATI,(6.5+a,12.6+b,.15),(.12,.12,.30)) for a in(-.66,.66) for b in(-1.35,1.35)]; bantal(KAIN,(6.5,12.6,.45),(1.42,2.8,.24),0,.22); [bantal(m,(7.05,y,.74),(.22,.56,.50),0,.48,skuv=1.5) for m,y in((BATIK,11.6),(TERAKOTA,12.25),(HIJAU,13.0),(BATIK,13.6))]; lempeng(BATIK,4.6,7.6,10.9,14.4,.022); putar(JATI,[(0,.40),(.26,.40),(.28,.43),(.26,.46),(0,.46)],(5.2,13.7,0)); putar(GELAP,[(.05,0),(.05,.40)],(5.2,13.7,0)); guci(KERAMIK,5.2,13.7,.46,.08,.22)
# teras belakang + kolam
papan(-9.,9.,16.2,18.7,-.02,.16); KX0,KX1,KY0,KY1=-5.4,5.4,19.1,33.0
for x0,x1,y0,y1 in((-9.5,KX0,18.7,33.4),(KX1,9.5,18.7,33.4),(KX0,KX1,18.7,KY0)): lempeng(LBATU,x0,x1,y0,y1,-.03)
bidang(AIRK,[[(KX0,KY0,-.10),(KX1,KY0,-.10),(KX1,KY1+.1,-.10),(KX0,KY1+.1,-.10)]],[[(0,0),(1,0),(1,1),(0,1)]])
D_=-1.35; lempeng(DKOLAM,KX0,KX1,KY0,KY1,D_); P_=[((KX0,KY0),(KX1,KY0)),((KX1,KY0),(KX1,KY1)),((KX1,KY1),(KX0,KY1)),((KX0,KY1),(KX0,KY0))]
for a,b in P_: L=math.dist(a,b); bidang(DKOLAM,[[(*a,D_),(*a,-.03 if a[1]<KY1 or b[1]<KY1 else -.12),(*b,-.03 if b[1]<KY1 or a[1]<KY1 else -.12),(*b,D_)]],[[(0,0),(0,1.3),(L,1.3),(L,0)]])
dinding(BATU,-9.6,33.25,9.6,33.25,-3.2,-.14,.5); dinding(BATU,-9.6,18,-9.6,33.4,-3.2,-.05,.3); dinding(BATU,9.6,18,9.6,33.4,-3.2,-.05,.3)
for s in(-1,1):   # kursi jemur
    for y in(22.5,25.6):
        x=s*7.5; kotak(JATI,(x,y,.20),(.72,1.95,.07),b=.02,serat=1); [kotak(JATI,(x+a,y+b,.08),(.07,.07,.20)) for a in(-.3,.3) for b in(-.85,.85)]; bantal(KAIN,(x,y-.25,.31),(.66,1.35,.14),0,.25); c_,s_=math.cos(.6),math.sin(.6); bantal(KAIN,(x,y+.70,.52),(.66,.80,.13),e=.25,R=np.array([[1,0,0],[0,c_,-s_],[0,s_,c_]])); bantal(TERAKOTA,(x,y+.72,.64),(.44,.26,.14),e=.5,R=np.array([[1,0,0],[0,c_,-s_],[0,s_,c_]]))
for x,y in((-8.4,19.4),(8.4,19.4),(-8.6,30.6),(8.6,30.6)): pot(LBATU,x,y,-.03,.46,.66)
# jalan depan + lampion batu
for i in range(9): kotak(LBATU,(.25*(-1)**i,-22.6-i*.95,-.33),(2.1,.72,.12),.05*(-1)**i,b=.03)
def lampion(x,y,z): kotak(LBATU,(x,y,z+.12),(.42,.42,.24),b=.03); kotak(BATU,(x,y,z+.48),(.20,.20,.52),b=.02); kotak(LBATU,(x,y,z+.78),(.44,.44,.09),b=.02); kotak(LILIN,(x,y,z+.96),(.16,.16,.24),b=.01); [kotak(LBATU,(x+a,y+b,z+.97),(.05,.05,.30)) for a in(-.15,.15) for b in(-.15,.15)]; putar(LBATU,[(.42,0),(.36,.07),(.16,.20),(.05,.34),(0,.36)],(x,y,z+1.12),4,halus=False)
for y in(-22.5,-25.3,-28.1,-30.6):
    for s in(-1,1): lampion(s*2.0,y,-.36)
for s in(-1,1): lampion(s*6.4,33.0-.1,-.05) if 0 else lampion(s*8.7,27.9,-.03)
