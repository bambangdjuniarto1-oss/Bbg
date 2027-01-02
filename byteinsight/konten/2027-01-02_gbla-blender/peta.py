# data Overture/OSM -> peta tanah, bangunan, lampu, jalur mobil.  python3 peta.py <folder data>
import shapely.ops,sys,pickle,numpy as np,cv2,shapely,shapely.wkb as W,time
D=sys.argv[1]; X,Y=107.7121,-6.9575; kx=111320*np.cos(np.radians(Y)); ky=110574; rng=np.random.default_rng(7); T0=time.time()
xy=lambda g: shapely.transform(g,lambda a:np.c_[(a[:,0]-X)*kx,(a[:,1]-Y)*ky])
L=lambda n: pickle.load(open(f'{D}/{n}.pkl','rb'))
def muat(n): 
    A=L(n); G=xy(shapely.from_wkb(np.array([a['geometry'] for a in A],object))); return A,G
LU,GL=muat('l'); WA,GW=muat('w'); SG,GS=muat('s')
LEB={'motorway':12.5,'trunk':10,'primary':9,'secondary':8.5,'tertiary':8,'residential':5,'living_street':4,'unclassified':5,'service':4.5,'footway':2,'path':1.8,'pedestrian':4,'cycleway':2.5,'track':3,'steps':2,'unknown':4}
def noise(n,sk,seed,ok=4):   # n px, skala dalam px
    r=np.random.default_rng(seed); o=np.zeros((n,n),'f4'); a=1;s=0
    for i in range(ok):
        m=max(int(n/sk*2**i),2); m=min(m,n); o+=a*cv2.resize(r.random((m+1,m+1),'f4'),(n,n),interpolation=cv2.INTER_CUBIC); s+=a; a*=.55
    return np.clip(o/s,0,1)
def peta(R,N):
    k=N/2/R; px=lambda a:np.int32(np.c_[(a[:,0]+R)*k,(R-a[:,1])*k]*16); kelas=np.zeros((N,N),'u1')   # 0 tanah kering
    def isi(m,g,v,w=0):
        for p in shapely.get_parts(g):
            if p.geom_type=='Polygon': cv2.fillPoly(m,[px(np.array(p.exterior.coords))]+[px(np.array(h.coords)) for h in p.interiors],v,cv2.LINE_8,4)
            elif p.geom_type=='LineString' and w: cv2.polylines(m,[px(np.array(p.coords))],0,v,max(int(round(w*k)),1),cv2.LINE_8,4)
    KL={'farmland':1,'meadow':1,'grass':2,'pitch':2,'park':2,'garden':2,'residential':3,'retail':4,'parking':4,'industrial':4,'commercial':4,'stadium':4,'religious':4}
    box=shapely.box(-R,-R,R,R)
    for o in (3,1,2,4):
        for a,g in zip(LU,GL):
            if KL.get(a['class'])==o and g.intersects(box): isi(kelas,g,o)
    for a,g in zip(WA,GW):
        if g.intersects(box): isi(kelas,g,5,{'river':9,'canal':6,'stream':3.5,'drain':2.5,'ditch':2}.get(a['class'],3))
    jalan=np.zeros((N,N),'u1'); tepi=np.zeros((N,N),'u1'); rel=np.zeros((N,N),'u1'); S=[(a,g) for a,g in zip(SG,GS) if g.intersects(box)]
    for a,g in S:
        if a['subtype']=='rail': isi(rel,g,255,4)
        else: isi(tepi,g,255,LEB.get(a['class'],4)+2.4)
    for c in LEB:
        for a,g in S:
            if a['subtype']=='road' and a['class']==c: isi(jalan,g,{'motorway':4,'trunk':3,'primary':3,'secondary':3,'tertiary':3}.get(c,1 if c in('footway','path','track','steps','cycleway') else 2),LEB[c])
    kelas[tepi>0]=6; kelas[rel>0]=8; kelas[jalan>0]=7; return kelas,jalan,S,isi,k
WARNA=np.array([[150,142,112],[104,150,62],[96,160,70],[168,158,146],[158,158,156],[70,120,150],[176,172,162],[96,98,104],[120,112,104]],'f4')/255  # RGB datar
def rinci(K,J,k,seed):
    N=len(K); n1=noise(N,60*k,seed); n2=noise(N,5*k,seed+1); n3=noise(N,500*k,seed+2); C=np.zeros((N,N,3),'f4'); w=np.zeros((N,N),'f4')
    yy,xx=np.mgrid[0:N,0:N].astype('f4')/k; a=.35+.0; u=xx*np.cos(a)+yy*np.sin(a)+n3*90; v=-xx*np.sin(a)+yy*np.cos(a)+n3*70   # petak sawah
    pu,pv=(u//34).astype('i4'),(v//17).astype('i4'); h=np.random.default_rng(9).random(65536).astype('f4')[(pu*7919+pv*104729+(pu*pv)%977*31)&65535]; pem=((u%34)<1.0)|((v%17)<.8)
    def cam(a,b,t): return np.array(a,'f4')+(np.array(b,'f4')-np.array(a,'f4'))*t[...,None]
    saw=cam([.17,.27,.075],[.34,.40,.13],np.clip(h*.62+n2*.35+n1*.5-.25,0,1))*(.90+.13*np.sin(v*5.2))[...,None]; bnj=h>.90; saw[bnj]=[.17,.18,.13]; saw[pem]=[.20,.22,.10]; C[:]=cam([.27,.25,.17],[.20,.26,.10],np.clip(n1*1.7-.4,0,1))*(.75+.5*n2[...,None])
    for i,c in {1:saw,2:cam([.13,.25,.06],[.25,.36,.11],n2),3:cam([.30,.28,.25],[.21,.24,.13],np.clip(n1*1.6-.3,0,1))*(.75+.5*n2[...,None]),4:cam([.34,.33,.31],[.44,.43,.41],n1)*(.85+.3*n2[...,None]),5:cam([.075,.11,.10],[.10,.14,.12],n1),6:cam([.38,.37,.34],[.25,.28,.18],np.clip(n1*1.8-.5,0,1)),7:cam([.15,.152,.16],[.22,.22,.225],n1)*(.85+.3*n2[...,None]),8:cam([.24,.22,.20],[.33,.30,.28],n2)}.items():
        m=K==i; C[m]=c[m]
    w[K==5]=1; w[(K==1)&bnj&~pem]=.95; gen=np.clip((n1*.6+n2*.4-.47)*7,0,1); w=np.where(K==7,.45+.5*gen,w); w=np.where(np.isin(K,(4,6)),.25+.65*gen,w); w=np.where((K==0)|(K==3),np.clip(gen-.35,0,1)*.8,w); return np.clip(C,0,1),w
import os; O=D+'/o'; os.makedirs(O,exist_ok=True); sv=lambda n,a: cv2.imwrite(f'{O}/{n}.png',(np.clip(a,0,1)*255).astype('u1')[...,::-1] if a.ndim==3 else (np.clip(a,0,1)*255).astype('u1'),[cv2.IMWRITE_PNG_COMPRESSION,1])
# lampu jalan: tiap 32-45 m di sisi jalan
LP=[]
for a,g in zip(SG,GS):
    c=a['class']
    if a['subtype']!='road' or c in('footway','path','track','steps','cycleway','unknown',None): continue
    st={'motorway':45,'secondary':34,'tertiary':34}.get(c,42); l=g.length
    if l<8: continue
    d=np.arange(rng.random()*st*.6+2,l,st); p=shapely.get_coordinates(shapely.line_interpolate_point(g,d)); q=shapely.get_coordinates(shapely.line_interpolate_point(g,np.minimum(d+1,l))); q0=shapely.get_coordinates(shapely.line_interpolate_point(g,np.maximum(d-1,0))); t=q-q0; t/=np.maximum(np.linalg.norm(t,axis=1),.01)[:,None]; o=LEB.get(c,4)/2+.8; sgn=np.where(np.arange(len(d))%2,1,-1)
    if c=='motorway': sgn[:]=1
    LP.append(np.c_[p+np.c_[-t[:,1],t[:,0]]*(o*sgn)[:,None],np.full(len(d),{'motorway':11,'secondary':9,'tertiary':9}.get(c,6.5)),np.full(len(d),{'motorway':1.5,'secondary':1.3,'tertiary':1.25}.get(c,.55)),(rng.random(len(d))<({'motorway':.0,'secondary':.35,'tertiary':.35}.get(c,.55)))])
LP=np.concatenate(LP); LP=LP[np.hypot(LP[:,0],LP[:,1])<5600]; np.save(O+'/lampu.npy',LP.astype('f4')); print('lampu',len(LP))
def kolam(R,N):   # cahaya lampu di tanah
    k=N/2/R; P=np.zeros((N,N,3),'f4')
    for s in (4.5,11,24):
        m=np.zeros((N,N,3),'f4'); x=((LP[:,0]+R)*k).astype(int); y=((R-LP[:,1])*k).astype(int); ok=(x>=0)&(x<N)&(y>=0)&(y<N)
        kol=np.where(LP[:,4:5]>0,np.array([[.80,.90,1.]]),np.array([[1.,.62,.26]])); np.add.at(m,(y[ok],x[ok]),(kol*LP[:,3:4])[ok]); P+=cv2.GaussianBlur(m,(0,0),max(s*k,.7))*(2*np.pi*(max(s*k,.7))**2)*{4.5:.50,11:.40,24:.09}[s]
    return P
for nm,R,N in(('dalam',1000,8000),('luar',6600,8192)):
    K,J,S,isi,k=peta(R,N); print(nm,'kelas',time.time()-T0,flush=True); sv(nm+'_datar',WARNA[K]); C,w=rinci(K,J,k,3)
    if nm=='dalam':   # marka jalan
        M=np.zeros((N,N),'u1')
        for a,g in S:
            if a['class'] in('motorway','secondary','tertiary') and g.length>6:
                wd=LEB[a['class']]; of=[-wd/2+.5,wd/2-.5]
                for o in of: isi(M,shapely.offset_curve(g,o),200,.25)
                for o in ([-wd/6,wd/6] if a['class']=='motorway' else [0]):
                    h=shapely.offset_curve(g,o)
                    for q in shapely.get_parts(h):
                        for d in np.arange(0,q.length-3,9): isi(M,shapely.ops.substring(q,d,d+3.5),215,.25)
        # slot parkir di aspal stadion
        C=C*(1-M[...,None]/255*.8)+M[...,None]/255*.72; np.save(O+'/kelas.npy',K[::4,::4]); mt=np.zeros((N,N),'u1')
        for a,g in S:
            if a['class']=='motorway': isi(mt,g,255,15)
        mt=mt[::4,::4]; d=cv2.distanceTransform(255-mt,cv2.DIST_L2,5)*4/k; z=3.2*np.clip(1-d/11,0,1); z=cv2.GaussianBlur(z.astype('f4'),(0,0),2.2); air=cv2.GaussianBlur((K[::4,::4]==5).astype('f4'),(0,0),1.2); z=np.where(z<.3,z-1.5*air,z); np.save(O+'/tinggi.npy',z.astype('f4'))
    sv(nm+'_rinci',C); sv(nm+'_basah',w); print(nm,time.time()-T0,flush=True)
np.save(O+'/kolam_dalam.npy',kolam(1000,2000)); np.save(O+'/kolam_luar.npy',kolam(6600,4096))
# jalur mobil
JL=[]
for a,g in zip(SG,GS):
    if a['subtype']=='road' and a['class'] in('motorway','secondary','tertiary') and g.length>25: JL.append((a['class'],np.array(g.coords),bool([r for r in(a['access_restrictions'] or []) if r.get('access_type')=='denied' and (r.get('when') or {}).get('heading')=='backward'])))
pickle.dump(JL,open(O+'/jalur.pkl','wb')); print('jalur',len(JL),time.time()-T0)
