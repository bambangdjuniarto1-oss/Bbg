# rangkai ruas jalan asli jadi lajur panjang, lalu isi mobil.  python3 mobil.py <data>
import sys,pickle,numpy as np
from kamera import kam
D=sys.argv[1]; J=pickle.load(open(D+'/o/jalur.pkl','rb')); rng=np.random.default_rng(3); E=[]
for c,p,sat in J:
    if np.hypot(*(p.mean(0)))>4200: continue
    E.append((c,p,1 if sat else 2));
    if not sat: E.append((c,p[::-1],2))
key=lambda q: (round(q[0]),round(q[1])); mulai={}
for i,(c,p,n) in enumerate(E): mulai.setdefault(key(p[0]),[]).append(i)
pakai=set(); L=[]; akhir={key(p[-1]) for c,p,n in E}
def sambung(i):
    r=[i]; pakai.add(i)
    while 1:
        c,p,n=E[r[-1]]; d=p[-1]-p[-2]; d/=np.linalg.norm(d)+1e-9; best=None
        for j in mulai.get(key(p[-1]),[]):
            if j in pakai or E[j][0]!=c: continue
            e=E[j][1][1]-E[j][1][0]; e/=np.linalg.norm(e)+1e-9; s=e@d
            if s>.55 and (best is None or s>best[0]): best=(s,j)
        if best is None: return r
        r.append(best[1]); pakai.add(best[1])
for o in (0,1):
    for i,(c,p,n) in enumerate(E):
        if i in pakai or (o==0 and key(p[0]) in akhir): continue
        r=sambung(i); q=np.concatenate([E[k][1][(1 if a else 0):] for a,k in enumerate(r)]); l=np.linalg.norm(np.diff(q,axis=0),axis=1); q=np.r_[q[:1],q[1:][l>.05]]; L.append((c,q,n))
C=[]; P=[]; off=0
for c,q,n in L:
    d=np.linalg.norm(np.diff(q,axis=0),axis=1); s=np.r_[0,np.cumsum(d)]
    if s[-1]<60: continue
    sm=np.arange(0,s[-1],4.); x=np.c_[np.interp(sm,s,q[:,0]),np.interp(sm,s,q[:,1])]
    for lj,(of,v,jr) in enumerate({'motorway':((-3.6,24,62),(0,27,80),(3.6,31,100)),'secondary':((-1.9,12,46),(1.9,14,60)) if n==1 else ((1.9,12,50),),'tertiary':((-1.9,11,44),(1.9,13,58)) if n==1 else ((1.9,11,58),)}[c]):
        k=max(int(s[-1]/jr),1); pos=(np.arange(k)+rng.uniform(.15,.85,k))*s[-1]/k
        for a in pos: C.append((len(P),a,v,of,s[-1],rng.random(),1 if rng.random()<.1 else 0))
    P.append(x)
n=max(map(len,P)); print('lajur',len(P),'mobil',len(C),'panjang km',round(sum(len(p) for p in P)*4/1000,1)); pickle.dump((P,np.array(C)),open(D+'/o/mobil.pkl','wb'))
