# kunci 3D -> 30 fps: proyeksi ulang dua arah, kabut, cahaya di udara, kabur gerak, warna, teks
# python3 film.py <render> <sprite> <out> <i> <n>   atau  --still t1,t2 out.jpg
import sys,os,glob,json,cv2,numpy as np; from functools import lru_cache; from kamera import kam,FOV; from baca import exr
H_=os.path.dirname(os.path.abspath(__file__)); RD,SD=sys.argv[1:3]; cv2.setNumThreads(1); WD=json.load(open(H_+'/waktu.json')); G=WD['kata']; DUR=WD['DUR']; N=round(DUR*30); W,H=1080,1920; FL=float(W/2/np.tan(np.radians(FOV/2))); LB=WD['lebur']; PO=WD['polos']; JD=WD['jadi']; TN=WD['tanya']
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)); SP={}
SUN=np.array([np.sin(np.radians(34.5))*np.cos(np.radians(9)),np.cos(np.radians(34.5))*np.cos(np.radians(9)),np.sin(np.radians(9))],'f4')
def sp(k):
    if k not in SP: a=cv2.imread(f'{SD}/{k}.png',-1).astype('f4')/255; ys,xs=np.where(a[...,3]>.002); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; a=a[y0:y1,x0:x1]; SP[k]=(a[...,2::-1]*a[...,3:],a[...,3:],x0,y0)
    return SP[k]
def tempel(f,k,y,al=1,sc=1,dx=0):
    if al<=.004: return
    c,a,x0,y0=sp(k); h,w=a.shape[:2]
    if abs(sc-1)>.002: c=cv2.resize(c,None,fx=sc,fy=sc); a=cv2.resize(a,(c.shape[1],c.shape[0]))[...,None]
    X=int(round(x0+dx+(w-c.shape[1])/2)); Y=int(round(y+y0+(h-c.shape[0])/2)); l=max(-X,0); r=min(c.shape[1],W-X); u=max(-Y,0); b=min(c.shape[0],H-Y)
    if r>l and b>u: f[Y+u:Y+b,X+l:X+r]=f[Y+u:Y+b,X+l:X+r]*(1-a[u:b,l:r]*al)+c[u:b,l:r]*al
MD=('dasar','hdri','tekstur','normal','pantul','air','vol'); KN={m:sorted(float(os.path.basename(p)[len(m)+1:-4]) for p in glob.glob(f'{RD}/{m}_*.exr')) for m in MD}
U_,V_=np.meshgrid((np.arange(W)+.5-W/2)/FL,(H/2-np.arange(H)-.5)/FL); SINAR=np.dstack([U_,V_,-np.ones_like(U_)]).astype('f4'); UU,VV=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4'))
@lru_cache(5)
def kunci(m,t): r=exr(f'{RD}/{m}_{t:06.3f}.exr'); A=np.clip(r['A'],0,1)*(m!='dasar')+(m=='dasar'); mo=np.clip((r['M']-(1-A))/np.maximum(A,.02),0,1) if r['M'] is not None else A*0; F=1-np.exp(-np.maximum(mo*9000-60,0)/6800); C=np.dstack([np.log1p(np.clip(r['C'],0,60)),A,F*A]).astype('f4'); return C,np.minimum(r['Z'],2e4).astype('f4'),C.shape[1]/W,kam(t)
def warp(m,t):   # dua kunci terdekat, tiap piksel cari kedalamannya sendiri, yang tertutup dibuang
    ks=KN[m]; i=int(np.clip(np.searchsorted(ks,t+1e-4)-1,0,max(len(ks)-2,0))); pr=[ks[i]]+([ks[i+1]] if len(ks)>1 else []); u=float(np.clip((t-pr[0])/(pr[1]-pr[0]),0,1)) if len(pr)>1 else 0; p,R=kam(t); dr=SINAR@R.T.astype('f4'); o=0;sw=0;oz=0
    for kt,wi in zip(pr,(1-u,u)):
        if wi<.01: continue
        C,Z,k,(q,Q)=kunci(m,kt); dq=((p-q)@Q).astype('f4'); B=dr@Q.astype('f4'); best=None
        z0=cv2.resize(Z,(W,H),interpolation=0) if k!=1 else Z
        for aw in(z0,cv2.erode(z0,np.ones((41,41),'u1')) if abs(kt-t)>.02 else None):
            if aw is None: continue
            z=aw.copy()
            for it in range(5):
                X=B*z[...,None]+dq; zz=np.maximum(-X[...,2],.02); mx=(X[...,0]/zz*FL+W/2)*k-.5; my=(H/2-X[...,1]/zz*FL)*k-.5; za=cv2.remap(Z,mx,my,0,borderMode=1); e=np.abs(za-zz)/zz
                if it==4: break
                z=np.clip(z+(za-zz)*.95,.05,2e4)
            if best is None: best=[mx,my,z,e]
            else: g=(e<best[3]*.6)|((e<.02)&(z<best[2]*.985)); best=[np.where(g,a,b).astype('f4') for a,b in zip((mx,my,z,e),best)]
        z=cv2.medianBlur(np.ascontiguousarray(best[2].astype('f4')),5); X=B*z[...,None]+dq; zz=np.maximum(-X[...,2],.02); mx=(X[...,0]/zz*FL+W/2)*k-.5; my=(H/2-X[...,1]/zz*FL)*k-.5; e=np.minimum(best[3],1)
        h_,w_=Z.shape; tp=np.clip(np.minimum(np.minimum(mx,w_-1-mx),np.minimum(my,h_-1-my))/8+.02,0,1); wt=(wi*(np.exp(-(e/.03)**2)+2e-3)*np.where(tp>.02,tp,1e-3)+1e-7).astype('f4')[...,None]; mx,my=mx.astype('f4'),my.astype('f4'); c=np.dstack([cv2.remap(q_,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE) for q_ in(C[...,:3].copy(),C[...,3:].copy())]); o=o+c*wt; oz=oz+np.minimum(z,2e4)[...,None]*wt; sw=sw+wt
    o=o/sw; return np.expm1(np.maximum(o[...,:3],0)),(oz/sw)[...,0],p,R,dr,np.clip(o[...,3:4],0,1),np.clip(o[...,4:5],0,1)
LGT=cv2.imread(os.path.dirname(RD.rstrip('/'))+'/t/langit.hdr',-1)[...,::-1].astype('f4')*1.7; LGT=np.minimum(LGT,40)
def langit(d): h,w=LGT.shape[:2]; L=cv2.copyMakeBorder(LGT,0,0,2,2,cv2.BORDER_WRAP); return cv2.remap(L,((np.arctan2(d[...,0],d[...,1])/(2*np.pi)+.5)*w+1.5).astype('f4'),((.5-np.arcsin(np.clip(d[...,2],-1,1))/np.pi)*h-.5).astype('f4'),1,borderMode=cv2.BORDER_REPLICATE)
def volum(t):
    ks=KN['vol']
    if not ks: return 0
    f=lambda k: cv2.resize(exr(f'{RD}/vol_{k:06.3f}.exr')['C'],(W,H),interpolation=cv2.INTER_CUBIC); i=int(np.clip(np.searchsorted(ks,t+1e-4)-1,0,len(ks)-1)); j=min(i+1,len(ks)-1); u=float(np.clip((t-ks[i])/max(ks[j]-ks[i],1e-6),0,1)); a=f(ks[i])*(1-u)+(f(ks[j])*u if u>.01 else 0); return np.maximum(a,0)
def kembang(x,s): a=cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(a,(0,0),s/4),(W,H))
aces=lambda x:np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)
ET=np.array([0,5,7,8.3,9.6,10.6,12,13.7,15.5,17.2,18.6,20,21.5,23.8,30.]); EV=np.array([1.45,1.4,1.3,1.9,1.75,1.55,1.6,1.6,1.5,1.3,1.0,1.0,1.0,1.0,1.02]); ev=lambda t:float(np.interp(t,ET,EV))
VG=(1-.30*np.clip((UU/W-.5)**2*1.2+(VV/H-.5)**2*1.3,0,1)**1.1*1.7)[...,None].astype('f4')
def tahap(t): return sum(t>=g for g in G)
def rupa(n,t):   # n: 0 polos, 1..8 kata ke-n sudah dipakai -> RGB layar
    m=('dasar','hdri','tekstur','normal','pantul','pantul','air','air','air')[n]; C,Z,p,R,dr,A,F=warp(m,t); d=dr/np.linalg.norm(dr,axis=-1,keepdims=True)
    if n==0: return np.clip(C*.80,0,1)**(1/2.2)
    C=C+langit(d)*(1-A)
    luar=(A[...,0]<.5); mu=np.clip(d@SUN,0,1)
    F=F*.9; kb=np.array([.40,.45,.68],'f4')*.95+np.array([1.15,.55,.20],'f4')*(mu**6)[...,None]; sk=langit(d)*(1-A); C=(C-sk)*(1-F/np.maximum(A,.02))+kb*F+sk
    if n<=3: x=C*(.62 if n==1 else .78); return aces(x)**(1/2.2)
    if 5<=n: 
        q=float(ss(18.9,17.4,t)) if t>17.4 else 1.
        if q>0 and G[4]-.1<t<G[5]+1.2: v=volum(t); v=np.maximum(v-.012,0); C=C+v*np.array([1.,.80,.56],'f4')*1.15*q
    if n>=6: C=C+(np.array([1.5,.80,.36],'f4')*((mu**260)*1.6+(mu**28)*.20)[...,None])*cv2.GaussianBlur((luar|(F[...,0]>.05)).astype('f4'),(0,0),2)[...,None]
    C=C*ev(t)
    if n>=7:   # kabur gerak: jejak piksel selama 0,6 bingkai
        q,Q=kam(t-.02); X=((dr*Z[...,None]+p.astype('f4'))-q.astype('f4'))@Q.astype('f4'); zz=np.maximum(-X[...,2],.05); ux=(X[...,0]/zz*FL+W/2)-UU; uy=(H/2-X[...,1]/zz*FL)-VV; g=np.minimum(1,90/np.maximum(np.hypot(ux,uy),1)); ux=cv2.GaussianBlur((ux*g).astype('f4'),(0,0),3); uy=cv2.GaussianBlur((uy*g).astype('f4'),(0,0),3); o=0; ns=9
        for s in np.linspace(-.5,.5,ns).tolist(): o=o+cv2.remap(C.astype('f4'),UU+ux*s,VV+uy*s,1,borderMode=cv2.BORDER_REPLICATE)
        C=o/ns
    C=C.astype('f4')
    if n>=8:
        br=np.maximum(C-1.1,0); br=np.minimum(br,9); C=C+kembang(br,9)*.10+kembang(br,36)*.09+kembang(br,110)*.07; x=aces(C*.90); l=x@np.array([.25,.65,.10],'f4'); l=l[...,None]; x=l+(x-l)*1.16; x=x*(1-ss(.0,.55,l)*0)+np.array([-.005,.001,.008],'f4')*(1-ss(0,.45,l))+np.array([.050,.014,-.040],'f4')*ss(.35,.95,l); x=np.clip(x,0,1); x=x*VG; x=np.clip(x,0,1)**(1/2.2); x=x+(x-.5)*.10*(1-np.abs(2*x-1)); r=np.random.default_rng(int(t*30)+9); gr=cv2.GaussianBlur(r.standard_normal((H,W)).astype('f4'),(0,0),.7)*.014; return np.clip(x+gr[...,None],0,1)
    x=aces(C*.80); l=(x@np.array([.25,.65,.10],'f4'))[...,None]; x=l+(x-l)*.88; return np.clip(x,0,1)**(1/2.2)
def fb(seed):
    r=np.random.default_rng(seed); o=0;a=1;s=0
    for i in range(6): k=5*2**i; o=o+a*cv2.resize(r.random((k*2,k),'f4'),(W,H),interpolation=cv2.INTER_CUBIC); s+=a; a*=.55
    o=o/s; return (o-o.min())/(o.max()-o.min())
NZ=[fb(i) for i in range(3)]
GT=[(PO,8,0)]+[(g,i,i+1) for i,g in enumerate(G)]
def gambar(t):
    n=8 if t<PO else tahap(t); A=rupa(n,t); warna=(1.,.72,.38)
    for k,(g,a,b) in enumerate(GT):
        if g<=t<g+LB:   # lebur: tepi bercahaya yang merambat
            u=(t-g)/LB; L=rupa(a,t); z=NZ[k%3]*.62+.38*(VV/H if k%2 else 1-VV/H); e=(z-(u*1.16-.08)); m=(1/(1+np.exp(np.clip(e*90,-30,30))))[...,None]; gl=(np.exp(-(e/.014)**2)+.35*np.exp(-(e/.05)**2))[...,None]; A=L*(1-m)+A*m; A=A+np.array(warna,'f4')*gl*.85*min(1,(1-u)*5,u*8); break
    A=np.clip(A,0,1).astype('f4'); z=1.028; return np.clip(cv2.warpAffine(A,np.array([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,1)   # pangkas tepi yang tak terlihat dari kunci mana pun
def masuk(t,a,b,d=.22): return float(ss(a,a+d,t)*(1-ss(b-d*.8,b,t)))
def bingkai(k):
    t=(k+.0)/30; f=gambar(t).astype('f4'); f=f.copy(); g=(1-.30*np.clip(1-VV/560,0,1)**1.2)[...,None]; f*=g
    tempel(f,'head',150); em=lambda x:1-(1-min(max(x,0),1))**3; naik=lambda a:34*(1-em((t-a)/.35))
    if t<PO+.1: tempel(f,'hook',250+(0 if t<.01 else 0),masuk(t,-1,PO)); tempel(f,'cip',560,masuk(t,-1,PO))
    if t>=PO+.1: tempel(f,'minta',262+naik(PO+.15),masuk(t,PO+.15,WD['sebut'])); tempel(f,'sebut',262+naik(WD['sebut']),masuk(t,WD['sebut'],G[0]))
    for i,a in enumerate(G):
        b=G[i+1] if i<7 else JD
        if a-.05<=t<b: tempel(f,f'dot{i}',228,1); tempel(f,f's{i}',1290+naik(a+.12),masuk(t,a+.12,b,.2))
    if t>=JD: tempel(f,'jadi',262+naik(JD+.1),masuk(t,JD+.1,TN))
    if t>=JD+.5: tempel(f,'kredit',1452,masuk(t,JD+.5,TN))
    if t>=TN: tempel(f,'tanya',228+naik(TN+.05),masuk(t,TN+.05,DUR+9,.25))
    return f
sv=lambda f:(np.clip(f,0,1)*255+.5).astype('u1')[...,::-1]
if __name__=='__main__':
    if sys.argv[3]=='--still': cv2.imwrite(sys.argv[5],np.hstack([cv2.resize(sv(bingkai(round(float(t)*30))),(540,960),interpolation=3) for t in sys.argv[4].split(',')]),[1,92]); sys.exit()
    OUT,i0,n0=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); os.makedirs(OUT,exist_ok=True)
    for k in range(i0*N//n0,(i0+1)*N//n0):
        p=f'{OUT}/{k:05d}.jpg'
        if os.path.exists(p): continue
        cv2.imwrite(p+'.tmp.jpg',sv(bingkai(k)),[1,96]); os.rename(p+'.tmp.jpg',p)
