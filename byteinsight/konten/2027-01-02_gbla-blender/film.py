# reproyeksi kunci 3D + mobil, hujan, kembang api, asap + teks
# python3 film.py <data> <render> <sprite> <out> <i> <n>   atau  --still t1,t2 out.jpg
import sys,os,glob,json,pickle,cv2,numpy as np; from functools import lru_cache
from kamera import kam,proj,FOV; from baca import exr
H_=os.path.dirname(os.path.abspath(__file__)); DD,RD,SD=sys.argv[1:4]; cv2.setNumThreads(1); WD=json.load(open(H_+'/waktu.json')); G=WD['tahap']; DUR=WD['DUR']; N=round(DUR*30); W,H=1080,1920; FL=W/2/np.tan(np.radians(FOV/2))
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(max((x-a)/(b-a),0),1)); SP={}
# ---------- sprite teks
def sp(k):
    if k not in SP: a=cv2.imread(f'{SD}/{k}.png',-1).astype('f4')/255; ys,xs=np.where(a[...,3]>.002); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; a=a[y0:y1,x0:x1]; SP[k]=(a[...,:3]*a[...,3:],a[...,3:],x0,y0)
    return SP[k]
def tempel(f,k,y,al=1,sc=1,dx=0,x0c=0):
    if al<=.003: return
    c,a,x0,y0=sp(k); h,w=a.shape[:2]
    if abs(sc-1)>.002: c=cv2.resize(c,None,fx=sc,fy=sc); a=cv2.resize(a,(c.shape[1],c.shape[0]))[...,None]
    X=int(round(x0+dx+(w-c.shape[1])/2)); Y=int(round(y+y0+(h-c.shape[0])/2)); l=max(-X,x0c-X,0); r=min(c.shape[1],W-X); u=max(-Y,0); b=min(c.shape[0],H-Y)
    if r>l and b>u: f[Y+u:Y+b,X+l:X+r]=f[Y+u:Y+b,X+l:X+r]*(1-a[u:b,l:r]*al)+c[u:b,l:r]*al
# ---------- reproyeksi
KN={m:sorted(float(os.path.basename(p)[len(m)+1:-4]) for p in glob.glob(f'{RD}/{m}_*.exr')) for m in('kasar','bentuk','warna','tekstur','material','malam')}
@lru_cache(7)
def kunci(m,t):
    r=exr(f'{RD}/{m}_{t:05.2f}.exr'); h,w=r['A'].shape; k=w/W; Z=np.minimum(r['Z'],6e4).astype('f4'); K=kam(t); C=np.dstack([np.log1p(np.clip(r['C'],0,60)),r['A'][...,None]]).astype('f4'); M=np.dstack([r['N'],r['D']]).astype('f4'); rapikan(C,M,Z,K,m=='malam'); return C,Z,M,k,K
def rapikan(C,M,Z,K,mlm):   # buang dinding yang mengintip di atap ujung & kepala lampu (digambar ulang sebagai titik cahaya)
    p,R=K; W_=(SINAR@R.T.astype('f4'))*Z[...,None]+p.astype('f4'); x,y=np.abs(W_[...,0]+6),np.abs(W_[...,1]+9); q=((x/103)**2.6+(y/139)**2.6)**(1/2.6); m=((np.abs(q-1)<.014)&(W_[...,2]>21.8)&(W_[...,2]<26)&(y>70)).astype('u1')
    if mlm:
        d=np.hypot(LXY[:,0],LXY[:,1])<1450; a,b,z=proj(np.c_[LXY,LZ][d],0,k=K); l=C[...,:3].max(-1); pk=l>cv2.blur(l,(25,25))*1.35+.10; t=np.zeros_like(m)
        for i,j,zz in zip(a,b,z):
            if zz>20 and -9<i<W+9 and -9<j<H+9: cv2.circle(t,(int(i),int(j)),int(1.1/zz*FL)+3,1,-1)
        m|=t&pk.astype('u1')
    m=cv2.dilate(m,np.ones((5,5),'u1')); v=1-m.astype('f4')
    if m.any():
        for A in(C,M):
            n=sum(cv2.GaussianBlur(A*v[...,None],(0,0),s)*w for s,w in((3,1),(9,1e-3))); d=sum(cv2.GaussianBlur(v,(0,0),s)*w for s,w in((3,1),(9,1e-3))); k=m>0; A[k]=(n/np.maximum(d,1e-7)[...,None])[k]
U_,V_=np.meshgrid((np.arange(W)+.5-W/2)/FL,(H/2-np.arange(H)-.5)/FL); SINAR=np.dstack([U_,V_,-np.ones_like(U_)]).astype('f4')
def warp(m,t):
    ks=[k for k in KN[m] if (k>=100)==(t>=100)]; i=int(np.clip(np.searchsorted(ks,t)-1,0,max(len(ks)-2,0))); pr=[ks[i]]+([ks[i+1]] if len(ks)>1 else []); w=[1.] if len(pr)==1 else (lambda u:[1-u,u])(float(np.clip((t-pr[0])/(pr[1]-pr[0]),0,1))); p,R=kam(t); dr=(SINAR@R.T.astype('f4')); o=0; om=0; oz=None; sw=0
    for kt,wi in zip(pr,w):
        wb=wi
        if wi<.004: continue
        C,Z,M,k,(q,Q)=kunci(m,kt); z=cv2.resize(Z,(W,H),interpolation=0) if k!=1 else Z.copy(); dq=(p-q)@Q; B=(dr@Q.astype('f4'))
        for it in range(4):
            X=B*z[...,None]+dq.astype('f4'); zz=np.maximum(-X[...,2],1); mx=(X[...,0]/zz*FL+W/2)*k-.5; my=(H/2-X[...,1]/zz*FL)*k-.5; mx,my=mx.astype('f4'),my.astype('f4')
            if it==3: break
            za=cv2.remap(Z,mx,my,0,borderMode=1); z=np.maximum(z+(za-zz)*np.where(za>5e4,1,1.),5)
        h_,w_=Z.shape; wi=(wi*np.clip(np.minimum(np.minimum(mx,w_-1-mx),np.minimum(my,h_-1-my))/6,0,1)+1e-5)[...,None].astype('f4'); sw=sw+wi; c=cv2.remap(C,mx,my,cv2.INTER_CUBIC,borderMode=1); o=o+c*wi; om=om+cv2.remap(M,mx,my,1,borderMode=1)*wi; wi=wb
        if oz is None or wi>.5: oz=z
    o=o/sw; om=om/sw; a=np.clip(o[...,3:],0,1); return np.expm1(np.maximum(o[...,:3],0)),a,oz,om,p,R,dr
# ---------- langit & kabut
def fbm(n,seed,ok=6,sk=4):
    r=np.random.default_rng(seed); o=np.zeros((n,n),'f4'); a=1;s=0
    for i in range(ok): m=sk*2**i; g=r.random((m,m),'f4'); g=np.pad(g,2,mode='wrap'); b=cv2.resize(g,(n+4*n//m,)*2,interpolation=cv2.INTER_CUBIC); e=2*n//m; o+=a*b[e:e+n,e:e+n]; s+=a; a*=.52
    return o/s
AW=fbm(1024,3)
AWAN=[(-62,5.6,4.5),(-49,7.6,6),(-38,5.2,4.2),(-29,7.8,5),(-20,5.5,5),(-10,8,5)]
def langit(m,dr,t,kilat):
    d=dr/np.linalg.norm(dr,axis=-1,keepdims=True); e=np.clip(d[...,2],-.05,1); 
    if m=='kasar':
        c=np.array([.30,.70,1.],'f4')+(np.array([.75,.93,1.],'f4')-np.array([.30,.70,1.],'f4'))*np.exp(-e*9)[...,None]; az=np.degrees(np.arctan2(d[...,0],d[...,1])); el=np.degrees(np.arcsin(d[...,2])); z=np.zeros(el.shape,'u1')
        for a0,e0,s in AWAN:
            for dx,dy,r in((-1,0,.55),(-.35,.28,.75),(.4,.2,.68),(1.05,0,.5)): z|=(((az-a0-dx*s*.55)**2+(el-e0-dy*s*.45)**2)<(r*s*.42)**2).astype('u1')
        return np.where(z[...,None]>0,1.,c).astype('f4')
    q=1400/np.maximum(d[...,2],.03); u=((d[...,0]*q+t*22)/16000*1024)%1024; v=((d[...,1]*q)/16000*1024)%1024; n=cv2.remap(AW,u.astype('f4'),v.astype('f4'),1,borderMode=cv2.BORDER_WRAP); aw=np.clip((n-.44)*3.6,0,1)*np.clip((d[...,2]-.03)*9,0,1)
    if m=='bentuk': return (np.array([.62,.63,.66],'f4')+(1-np.exp(-e*4))[...,None]*np.array([-.14,-.13,-.10],'f4'))
    if m!='malam': c=np.array([.66,.76,.88],'f4')*np.exp(-e*6)[...,None]+np.array([.16,.36,.72],'f4')*(1-np.exp(-e*6))[...,None]; return c+(np.array([.92,.93,.95],'f4')-c)*aw[...,None]*.8
    c=np.array([.070,.052,.066],'f4')*np.exp(-e*12)[...,None]+np.array([.014,.021,.056],'f4')*(1-np.exp(-e*7))[...,None]; return c+aw[...,None]*(np.array([.030,.029,.045],'f4')*np.exp(-e*2)[...,None]+kilat*.022)
# ---------- kembang api & asap (3D)
rg=np.random.default_rng(21); WAR=np.array([[.18,.42,1.],[1.,.78,.32],[.85,.92,1.],[.10,.55,1.],[1.,.55,.18]])
def jadwal(a,b,jr,seed):
    r=np.random.default_rng(seed); o=[]; t=a
    while t<b: an=r.random()*6.28; ra=r.uniform(20,150); o.append((t,-5+ra*np.cos(an),-10+ra*np.sin(an),r.uniform(*((300,430) if t<5 else (225,345) if t<20.6 else (190,330))),int(r.integers(5)),r.uniform(52,86),int(r.integers(1e9)))); t+=r.uniform(*jr)
    return o
BUR=jadwal(-.8,4.7,(.22,.5),1)+jadwal(G[6]+.25,G[8]+.1,(.28,.6),2)+jadwal(G[8]-.1,DUR,(.15,.38),6)
json.dump([[b[0],b[3]] for b in BUR],open(f'{H_}/letusan.json','w')) if os.access(H_,os.W_OK) and not os.path.exists(H_+'/letusan.json') else 0
@lru_cache(64)
def butir(s):
    r=np.random.default_rng(s); n=110; v=r.normal(size=(n,3)); v/=np.linalg.norm(v,axis=1)[:,None]; return v*r.uniform(.82,1.05,(n,1)),r.uniform(.75,1.25,n)
def api(t):   # -> titik (xyz), warna, dan sumber cahaya
    X=[];C=[];LT=[]
    for t0,x,y,z,w,v,s in BUR:
        d=t-t0
        if -.55<d<0: 
            for k in range(7): q=d-k*.022; h=z*(1-(q/1.05)**2*1.0); X.append([[x+q*9,y,max(h,45)]]); C.append([WAR[1]*(1-k/7)*1.6])
        if not 0<=d<2.0: continue
        D,lf=butir(s); g=4.6; I=np.exp(-d*1.55)*min(d/.04,1); wr=WAR[w]; w2=WAR[(w+2)%5]; LT.append((np.array([x,y,z]),wr*I*1.0))
        for k in range(20):
            e=max(d-k*.0115*(1+d),0); r=v*1.25*(1-np.exp(-1.9*e))/1.0; q=np.array([x,y,z])+D*r-np.array([0,0,1])*(g*1.6*e*e); kd=np.clip(1-d/(1.6*lf),0,1)**1.2*(.7+.6*((np.sin(D[:,0]*99+t*31)>-.3) if d>.7 else 1)); X.append(q); C.append((np.where((np.abs(D[:,2:])<.35),w2,wr)*kd[:,None]*(1-k/20)**1.3*.62*(.55+1.0*min(d/.35,1))))
    return (np.concatenate(X),np.concatenate(C),LT) if X else (np.zeros((0,3)),np.zeros((0,3)),LT)
def titik(buf,P,C,t,Z,K,tol=6):
    if len(P)==0: return
    x,y,z=proj(np.asarray(P,float),t,k=K); xi=x-.5; yi=y-.5; ok=(z>3)&(xi>0)&(xi<W-2)&(yi>0)&(yi<H-2); xi,yi,z,c=xi[ok],yi[ok],z[ok],np.asarray(C)[ok]; i,j=xi.astype(int),yi.astype(int)
    v=z<np.maximum(Z[j,i],Z[np.minimum(j+1,H-1),i])+tol; i,j,c,fx,fy=i[v],j[v],c[v],(xi-i)[v],(yi-j)[v]
    for a,b,wt in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)): np.add.at(buf,(j+b,i+a),(c*wt[:,None]).astype('f4'))
ASP=[]; r_=np.random.default_rng(8)
for i in range(150):
    th=r_.choice([0,1])*np.pi+np.pi/2+r_.normal(0,.5); ASP.append((r_.uniform(0,1),-6+84*np.cos(th)*r_.uniform(.9,1.1),-9+118*np.sin(th)*r_.uniform(.95,1.05),r_.uniform(4.5,7.5),r_.uniform(0,6.28),int(r_.integers(6)),r_.uniform(.7,1.3)))
TX=[]
for i in range(6): n=fbm(192,40+i,5,3); y,x=np.mgrid[0:192,0:192]/95.5-1; r=np.hypot(x,y); TX.append((np.clip((n-.30)*2.6,0,1)*np.clip(1.15-r*1.2,0,1)**1.3).astype('f4'))
def asap(f,t,t0,Z,K,kasar=False,lampu=()):
    Q=[]
    for ph,x,y,um,a,j,s in ASP:
        q=(t-t0)/um+ph; g=int(np.floor(q)); u=q-g
        if t-u*um<t0: continue
        Q.append((np.array([x+u*um*5.5+3*np.sin(a+u*5),y+u*um*2.5,20+u*um*13*s*(1-.25*u)]),u,a,j,s))
    if not Q: return f
    x,y,z=proj(np.array([q[0] for q in Q]),t,k=K)
    for i in np.argsort(-z):
        P,u,a,j,s=Q[i]; R=(11+34*u**.7)*s*(.36 if kasar else 1); 
        if kasar and i%2: continue
        rp=R/z[i]*FL; al=min(u/.10,1)*(1-u)**1.15*.50; X0,Y0=x[i],y[i]
        if X0<-rp or X0>W+rp or rp<3: continue
        n=int(rp*2)|1; ix,iy=int(X0-n//2),int(Y0-n//2); l,r,tt,b=max(-ix,0),min(n,W-ix),max(-iy,0),min(n,H-iy)
        if r<=l or b<=tt: continue
        sl=(slice(iy+tt,iy+b),slice(ix+l,ix+r)); dz=np.clip((Z[sl]-z[i]+R*.5)/(R),0,1)
        if kasar: yy,xx=np.mgrid[0:n,0:n]; m=((xx-n/2)**2+(yy-n/2)**2<(n*.36)**2).astype('f4')[tt:b,l:r]*(u<.8)*(dz>.5); f[sl]=f[sl]*(1-m[...,None])+np.array([.10,.38,1.],'f4')*(1.-.3*u)*m[...,None]; continue
        M=cv2.warpAffine(TX[j],cv2.getRotationMatrix2D((95.5,95.5),np.degrees(a)+u*50,n/192)+np.array([[0,0,n/2-95.5],[0,0,n/2-95.5]]),(n,n))[tt:b,l:r]*al*dz
        c=np.array([.035,.17,.85])*(1.0*np.exp(-max(P[2]-40,0)/55)+.16)
        for Lp,Lc in lampu: c=c+Lc*np.array([.5,.7,1.])*1.5/(1+(np.linalg.norm(P-Lp)/70)**2)
        f[sl]=f[sl]*(1-M[...,None])+c.astype('f4')*M[...,None]
    return f
# ---------- mobil
LJ,MB=pickle.load(open(DD+'/o/mobil.pkl','rb')); LAMP=np.load(DD+'/o/lampu.npy'); TG=np.load(DD+'/o/tinggi.npy'); LXY=LAMP[:,:2]
def zt(p): i=np.clip((1000-p[:,1]).astype(int),0,1999); j=np.clip((p[:,0]+1000).astype(int),0,1999); return np.where((np.abs(p)<1000).all(1),TG[i,j],0)
LZ=zt(LXY)+LAMP[:,2]; LC=np.where(LAMP[:,4:5]>0,[[.80,.92,1.1]],[[1.25,.74,.30]])*(.6+.4*np.minimum(LAMP[:,3:4],1.3)); jauh=np.hypot(LXY[:,0],LXY[:,1])
PAL=np.array([[.72,.72,.73],[.03,.03,.035],[.30,.31,.33],[.50,.03,.03],[.03,.08,.30],[.75,.75,.76],[.10,.10,.11]]); PALK=np.array([[.95,.2,.15],[.98,.8,.1],[.1,.5,.95],[.98,.98,.98],[.95,.5,.1]])
PT=[]; off=np.zeros(len(LJ)+1,int)
for i,p in enumerate(LJ): off[i+1]=off[i]+len(p)
PT=np.concatenate(LJ)
def posisi(t):
    li=MB[:,0].astype(int); L=MB[:,4]; s=(MB[:,1]+MB[:,2]*t)%L; n=off[li+1]-off[li]; q=np.clip(s/4,0,n-1.001); i=q.astype(int); f=(q-i)[:,None]; a=PT[off[li]+i]; b=PT[off[li]+np.minimum(i+1,n-1)]; k0=np.maximum(i-1,0); k1=np.minimum(i+2,n-1); d=PT[off[li]+k1]-PT[off[li]+k0]; d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; p=a+(b-a)*f+np.c_[-d[:,1],d[:,0]]*MB[:,3:4]; return p,d,np.clip(np.minimum(s,L-4-s)/14,0,1)
def mobil(f,buf,t,Z,K,malam=True,kasar=False,gain=1.):
    p,d,al=posisi(t); z0=zt(p); P=np.c_[p,z0]; x,y,z=proj(P,t,k=K); ok=(z>40)&(x>-60)&(x<W+60)&(y>0)&(y<H+60)&(al>.02)&(z<4200); pk=K[0]; ix=np.where(ok)[0]; ix=ix[np.argsort(-z[ix])]; sh=4; lap=np.zeros((H,W,3),'f4'); 
    ov=np.zeros((H,W,3),'u1'); ma=np.zeros((H,W),'u1'); pal=PALK if kasar else PAL
    for i in ix:
        if z[i]>2300: break_=0; continue
        xi,yi=int(np.clip(x[i],0,W-1)),int(np.clip(y[i],0,H-1))
        if z[i]>Z[yi,xi]+5: continue
        tr=MB[i,6]>0; Lh,Wh,h1,h2=(4.6,1.25,1.2,3.3) if tr else (2.2,.9,.95,1.5)
        if kasar: Lh,Wh,h1,h2=Lh*1.25,Wh*1.3,h1*1.3,h2*1.4
        dx=np.r_[d[i],0]; nx=np.r_[-d[i][1],d[i][0],0]; kol=pal[int(MB[i,5]*997)%len(pal)]; bx=lambda a,b,w,u,v,tp: np.array([P[i]+dx*q+nx*r*w+np.array([0,0,s]) for s,tq in((u,0),(v,tp)) for q,r in((a+tq,-1),(b-tq,-1),(b-tq,1),(a+tq,1))])
        for B,c in((bx(-Lh,Lh,Wh,.3,h1,0),kol),(bx(-Lh,Lh*.45,Wh,h1,h2,0),np.array([.8,.8,.8])*.9) if tr else (bx(-1.75,1.0,Wh*.92,h1,h2,.42),np.array([.03,.04,.05]) if not kasar else kol*.8)):
            X,Y,_=proj(B,t,k=K); q=np.c_[X,Y]; C0=B.mean(0)
            for fc in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)):
                g=B[list(fc)]; n=np.cross(g[1]-g[0],g[3]-g[0]); n/=np.linalg.norm(n)+1e-9
                if n@(g.mean(0)-C0)<0: n=-n
                if n@(pk-g.mean(0))<=0: continue
                lt=(.35+.55*max(n@np.array([.45,-.55,.70]),0)) if not malam else (.10+.16*max(n[2],0)+.04); cc=(kol if fc==(4,5,6,7) and not tr and B is not None and c[0]<.05 and not kasar else c)*lt; 
                u8=np.clip(np.sqrt(np.clip(cc,0,1))*255,0,255); pts=np.int32(q[list(fc)]*16); cv2.fillConvexPoly(ov,pts,u8.tolist(),cv2.LINE_AA,4); cv2.fillConvexPoly(ma,pts,255,cv2.LINE_AA,4)
    if len(ix): m=ma.astype('f4')[...,None]/255*gain; f=f*(1-m)+(ov.astype('f4')/255)**2*np.where(m>0,1,0)*gain
    if malam:
        tc=pk-P; tc/=np.linalg.norm(tc,axis=1)[:,None]; co=(d*tc[:,:2]).sum(1); n=np.c_[-d[:,1],d[:,0]]; u=ix
        for s in(-.65,.65):
            hp=np.c_[p[u]+d[u]*2.3+n[u]*s,z0[u]+.75]; titik(buf,hp,np.array([[1.3,1.25,1.1]])*(np.clip(co[u]*1.3+.35,.06,1.3)*al[u]*gain)[:,None]*(700/np.maximum(z[u],450))[:,None]**1.2*2.2,t,Z,K)
            hp=np.c_[p[u]-d[u]*2.3+n[u]*s,z0[u]+.85]; titik(buf,hp,np.array([[1.5,.07,.04]])*(np.clip(-co[u]*1.3+.35,.06,1.2)*al[u]*gain)[:,None]*(700/np.maximum(z[u],450))[:,None]**1.2*1.9,t,Z,K)
        sb=np.zeros((H,W,3),'f4')   # sorot di aspal
        for dd,g in((7,1.),(12,.8),(18,.5)): titik(sb,np.c_[p[u]+d[u]*dd,z0[u]+.1],np.array([[1.,.93,.75]])*(al[u]*gain*g)[:,None]*(700/np.maximum(z[u],450))[:,None]**2,t,Z,K)
        f=f+cv2.GaussianBlur(sb,(0,0),6.5,sigmaY=4.5)*22*.14
    return f
# ---------- hujan
HJ=[]
for i,(n,l,g) in enumerate(((1500,34,.5),(800,62,.65),(240,120,.8))):
    r=np.random.default_rng(50+i); a=np.zeros((2400,1300),'u1')
    for _ in range(n): x,y=r.uniform(0,1300),r.uniform(0,2400); q=r.uniform(.6,1.3)*l; [cv2.line(a,(int(x*8),int((y+o)*8)),(int((x-q*.10)*8),int((y+o+q)*8)),int(r.uniform(90,255)*g),1,cv2.LINE_AA,3) for o in(0,-2400)]
    HJ.append(cv2.GaussianBlur(a,(0,0),.7+.5*i).astype('f4')/255)
def hujan(t): 
    o=np.zeros((H,W),'f4')
    for i,a in enumerate(HJ): s=int(t*(1500+900*i)); y=(np.arange(H)-s)%2400; x=(np.arange(W)+int(s*.10))%1300; o+=a[y][:,x]*(.55,.8,.9)[i]
    return o
# ---------- satu tampilan utuh
def tampil(nm,t):
    m={'mobil':'malam','hujan':'malam','akhir':'malam'}.get(nm,nm); C,A,Z,M,p,R,dr=warp(m,100+t-G[5] if nm=='mobil' else t); K=(p,R); malam=m=='malam'; X=nm in('hujan','akhir'); bu=np.zeros((H,W,3),'f4'); L=[]; kil=np.zeros(3,'f4')
    if X or nm=='kasar':
        AX,AC,L=api(t); kil=np.array(sum((c for _,c in L),np.zeros(3)),'f4')
    if malam:   # redam silau di dalam mangkuk
        Wd=dr*Z[...,None]+p.astype('f4'); q=((np.abs(Wd[...,0]+6)/92)**2.5+(np.abs(Wd[...,1]+9)/129)**2.5)**.4; C=C*(1-.48*np.clip((1-q)*9,0,1)*np.clip((34-Wd[...,2])/5,0,1))[...,None]
    if X and L:   # kembang api menerangi kota: normal + warna asli
        s=2; Wd=(dr[::s,::s]*Z[::s,::s,None]+p.astype('f4')); Nn=M[::s,::s,:3]; I=np.zeros(Wd.shape,'f4')
        for q,c in L: v=q.astype('f4')-Wd; r2=(v*v).sum(-1); I+=(np.clip((v*Nn).sum(-1)/np.sqrt(r2),0,1)/(1+r2/150**2))[...,None]*c.astype('f4')
        C=C+cv2.resize(I,(W,H))*M[...,3:]*A*.85
    if nm in('mobil','hujan','akhir'): C=mobil(C,bu,t,Z,K)
    elif nm=='kasar': C=mobil(C,bu,t,Z,K,False,True)
    if malam: v=LAMP[:,3]>0; zj=np.linalg.norm(np.c_[LXY,LZ]-p,axis=1); titik(bu,np.c_[LXY,LZ],LC*(np.clip(620/zj,.16,1.15)**.9*1.5)[:,None],t,Z,K,8)
    lg=langit(m,dr,t,kil); kab={'malam':np.array([.050,.046,.066]),'kasar':np.array([.62,.86,1.]),'bentuk':np.array([.62,.63,.66])}.get(m,np.array([.60,.69,.80])).astype('f4'); pj={'malam':3400 if X else 6000,'kasar':15000,'bentuk':7000}.get(m,8000); F=(1-np.exp(-np.maximum(Z-350,0)/pj))[...,None]*.96; 
    if malam: kab=kab*.85+kil*.006
    C=(C*(1-F)+kab*F*A)*1.+lg*(1-A)
    if X:
        L2=[(q,c*1.) for q,c in L]; C=asap(C,t,-6. if t<5 else G[6]-2.6,Z,K,False,L2); titik(bu,AX,AC*1.0,t,Z*0+1e9,K)
        # kabut bercahaya di atas mangkuk stadion
        x,y,z=proj(np.array([[-5,-10,42.]]),t,k=K); r=150/z[0]*FL; yy,xx=np.ogrid[:H,:W]; g=np.exp(-(((xx-x[0])/r)**2+((yy-y[0]+r*.12)/(r*.55))**2)*1.6).astype('f4'); C=C+g[...,None]*np.array([.014,.022,.040],'f4')
        C=C+hujan(t)[...,None]*(np.array([.062,.071,.095],'f4')+kil*.02)
    if nm=='kasar':
        C=asap(C,t,-6 if t<5 else t-5,Z,K,True)
        if len(AX):
            x,y,z=proj(AX,t,k=K); s=np.arange(len(AX))%23==0
            for a,b,zz,c in zip(x[s],y[s],z[s],AC[s]):
                if c.max()>.35: c=np.clip(c/c.max(),0,1); q=int(4.2/zz*FL); cv2.rectangle(C,(int(a)-q,int(b)-q),(int(a)+q,int(b)+q),[float(v) for v in c],-1)
    return C,bu,malam
def aces(x): return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)
VG=(lambda y,x:1-.34*np.clip((x/W-.5)**2*1.3+(y/H-.5)**2*1.5,0,1)**1.1*1.6)(*np.ogrid[:H,:W])[...,None].astype('f4')
def kembang(x,s): h,w=x.shape[:2]; a=cv2.resize(x,(w//4,h//4),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(a,(0,0),s/4),(w,h))
def akhir(nm,t):   # -> RGB layar 0..1
    C,bu,malam=tampil(nm,t); b1=cv2.GaussianBlur(bu,(0,0),.75)*2.6
    if nm=='akhir':
        x=C+b1+kembang(bu,5)*2.6+kembang(bu,16)*4.2; br=np.maximum(C+b1*.6-.75,0); br=br/(1+br*.12); x=x+kembang(br,7)*.11+kembang(br,26)*.08+kembang(br,80)*.05; x=x*VG*1.48; hj=np.clip((x[...,1]-np.maximum(x[...,0],x[...,2]))/(x[...,1]+.02),0,1)[...,None]; x=x*(1-hj*np.array([-.10,.34,-.16],'f4')); x=aces(x*.80); x=x**(1/2.2); l=x.mean(-1,keepdims=True); x=l+(x-l)*1.14; x=x+(1-l)**2*np.array([-.010,-.002,.022],'f4')+l**2*np.array([.018,.006,-.014],'f4'); s=(x-.5)*1.07+.495; r=np.random.default_rng(int(t*30)); g=r.normal(0,1,(H//2+1,W//2+1)).astype('f4'); g=cv2.resize(g,(W,H),interpolation=1); return np.clip(s+g[...,None]*.014,0,1)
    x=C+b1*(1.7 if nm=='hujan' else 1.3)
    if malam: x=x*1.25; x=x/(1+x*.32)*1.12; return np.clip(x,0,1)**(1/2.2)
    if nm=='kasar': return np.clip(x,0,1)**(1/2.0)
    x=x*1.12; return np.clip(x/(1+x*.22)*1.08,0,1)**(1/2.2)
LAP=['bentuk','warna','tekstur','material','malam','mobil','hujan','akhir']; SA=.5
def garis(f,X,pg=True):
    if 2<X<W-2: f[:,max(X-3,0):X+3]=1; (tempel(f,'pegang',930,1,1,X-540) if pg else 0)
def frame(k):
    t=k/30; A0,S0,Q0=WD['tanya'],G[0],WD['akhir']
    if t<A0+.5 or t>=Q0:   # terbelah
        u=t if t<A0+.5 else t-Q0; kw=t<A0+.5; X=540+int((190*np.sin(u*1.25-.25) if kw else 150*np.sin(u*.9+.3)))
        if kw: X=int(X+(0-X)*ss(A0,A0+.45,t))
        else: X=int(X*ss(0,.5,u))
        b=akhir('akhir',t); f=b
        if X>2: a=akhir('kasar',t); f=b.copy(); f[:,:X]=a[:,:X]; garis(f,X)
    elif t<S0+SA:
        b=akhir('akhir',t); f=b
        if t>=S0: a=akhir('bentuk',t); X=int(W*ss(0,SA,t-S0)); f=b.copy(); f[:,:X]=a[:,:X]; garis(f,X)
    else:
        i=max(j for j in range(8) if t>=G[j]); f=akhir(LAP[i],t)
        if i and t<G[i]+SA: a=akhir(LAP[i-1],t); X=int(W*ss(0,SA,t-G[i])); f=np.concatenate([f[:,:X],a[:,X:]],1); garis(f,X)
    f=f[...,::-1].copy(); return teks(f,t)
def teks(f,t):
    A0,S0,E0,Q0=WD['tanya'],G[0],G[8],WD['akhir']; g=np.linspace(1,0,420)[:,None,None]**1.3; f[:420]*=1-.50*g; M=lambda a,b,d=.16: min(max((t-a)/d,0),1)*min(max((b-t)/.12,0),1)
    if t<A0 : e=M(-.3,A0); X=0; tempel(f,'dari',330,e); tempel(f,'hook',1330,e); tempel(f,'cip',1665,e)
    if A0<=t<S0: f*=1-.45*M(A0,S0,.2); e=min((t-A0)/.2,1); tempel(f,'gimana',760,M(A0,S0),1+.12*(1-e)**2)
    tempel(f,'head',150)
    for i in range(8):
        a,b=G[i]+(.12 if i else .2),G[i+1]+(.05 if i<7 else 0)
        if a<=t<b: tempel(f,f'dot{i}',262,1); e=min((t-a)/.22,1); tempel(f,f's{i}',(1470 if i==5 else 1395)+34*(1-e)**2,e*min(max((b-t)/.1,0),1))
    if E0<=t<Q0: e=min((t-E0)/.18,1); tempel(f,'jadi',300,M(E0,Q0,.12),1+.25*(1-e)**2); tempel(f,'kredit',1655,M(E0+.4,Q0,.3))
    if t>=Q0+.1: tempel(f,'polling',1180,min((t-Q0-.1)/.25,1)); tempel(f,'cip2',300,min((t-Q0-.2)/.2,1))
    return f
if __name__=='__main__':
    sv=lambda a:(np.clip(a,0,1)*255+.5).astype('u1')
    if sys.argv[4]=='--still': cv2.imwrite(sys.argv[6],np.hstack([cv2.resize(sv(frame(round(float(t)*30))),(540,960),interpolation=cv2.INTER_AREA) for t in sys.argv[5].split(',')]),[1,92])
    else:
        o,i,n=sys.argv[4],int(sys.argv[5]),int(sys.argv[6]); os.makedirs(o,exist_ok=True)
        for k in range(i*((N+n-1)//n),min((i+1)*((N+n-1)//n),N)): os.path.exists(f'{o}/{k:05d}.jpg') or cv2.imwrite(f'{o}/{k:05d}.jpg',sv(frame(k)),[cv2.IMWRITE_JPEG_QUALITY,97])
