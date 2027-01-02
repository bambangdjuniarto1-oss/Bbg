# GBLA + kota asli di Blender. python3 adegan.py <data> <out> <mode> <t1,t2,..> [lebar] [spp]
# mode: kasar | bentuk | warna | tekstur | material | malam
import sys,os,pickle,math,numpy as np,cv2,bpy,time
from kamera import kam,FOV
D,OUT,MODE=sys.argv[1:4]; TS=[float(x) for x in sys.argv[4].split(',')]; LW=int(sys.argv[5]) if len(sys.argv)>5 else 1080; SPP=int(sys.argv[6]) if len(sys.argv)>6 else 32
O=D+'/o'; os.makedirs(OUT,exist_ok=True); rng=np.random.default_rng(11); T0=time.time(); TK=['kasar','bentuk','warna','tekstur','material','malam'].index(MODE); KASAR=TK==0; NITE=TK==5
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
# ---------- mesh & material
def mesh(nm,V,F,mat,uv=None,mi=None,smooth=False,uv2=None,link=True):
    V=np.asarray(V,'f4'); me=bpy.data.meshes.new(nm)
    if isinstance(F,tuple): idx,tot=F            # (indeks loop, jumlah sudut per muka)
    else: F=np.asarray(F,'i4'); idx=F.ravel(); tot=np.full(len(F),F.shape[1],'i4')
    me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(len(idx)); me.loops.foreach_set('vertex_index',np.asarray(idx,'i4')); me.polygons.add(len(tot)); st=np.r_[0,np.cumsum(tot)[:-1]].astype('i4'); me.polygons.foreach_set('loop_start',st)
    for n,u in(('UVMap',uv),('U2',uv2)):
        if u is not None: l=me.uv_layers.new(name=n); l.data.foreach_set('uv',np.asarray(u,'f4').ravel())
    for m in(mat if isinstance(mat,list) else [mat]): me.materials.append(m)
    if mi is not None: me.polygons.foreach_set('material_index',np.asarray(mi,'i4'))
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(tot),bool))
    me.update(calc_edges=True); ob=bpy.data.objects.new(nm,me)
    if link: col.objects.link(ob)
    return ob
class M:
    def __init__(s,nm): s.m=bpy.data.materials.new(nm); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.o=s.n('OutputMaterial')
    def n(s,ty,props={},**k):
        q=s.t.nodes.new('ShaderNode'+ty)
        for a,b in props.items(): setattr(q,a,b)
        for a,b in k.items():
            i=q.inputs[int(a[1:]) if a[0]=='i' and a[1:].isdigit() else a.replace('_',' ')]
            if isinstance(b,bpy.types.NodeSocket): s.t.links.new(b,i)
            else: i.default_value=b
        return q
    def math(s,op,a,b=0,c=None): 
        k=dict(i0=a,i1=b); 
        if c is not None: k['i2']=c
        return s.n('Math',{'operation':op},**k).outputs[0]
    def mix(s,f,a,b,bl='MIX'):
        c=lambda v: v if isinstance(v,bpy.types.NodeSocket) else (tuple(v)+(1,) if len(v)==3 else v)
        q=s.t.nodes.new('ShaderNodeMix'); q.data_type='RGBA'; q.blend_type=bl
        for i,v in((0,f),(6,c(a)),(7,c(b))):
            if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,q.inputs[i])
            else: q.inputs[i].default_value=v
        return q.outputs[2]
    def pos(s): return s.n('NewGeometry').outputs['Position']
    def sep(s,v): return s.n('SeparateXYZ',Vector=v).outputs
    def vm(s,op,a,b): return s.n('VectorMath',{'operation':op},i0=a,i1=b).outputs[0]
def gambar(path,data=False):
    im=bpy.data.images.load(path,check_existing=True); im.colorspace_settings.name='Non-Color' if data else 'sRGB'; return im
def gfloat(nm,a):
    if nm in bpy.data.images: return bpy.data.images[nm]
    h,w=a.shape[:2]; im=bpy.data.images.new(nm,w,h,float_buffer=True,is_data=True); im.colorspace_settings.name='Non-Color'; b=np.ones((h,w,4),'f4'); b[...,:3]=a[::-1]; im.pixels.foreach_set(b.ravel()); im.pack() if 0 else None; return im
def petauv(m,R): return m.n('VectorMath',{'operation':'MULTIPLY_ADD'},i0=m.pos(),i1=(.5/R,.5/R,0),i2=(.5,.5,0)).outputs[0]
if NITE: KD=np.load(O+'/kolam_dalam.npy'); KL=np.load(O+'/kolam_luar.npy')
def kolam(m,luar=False,lepas=7.):   # cahaya lampu jalan di titik dunia, meluruh ke atas
    c=m.n('TexImage',{'image':gfloat('kL',KL),'extension':'CLIP'},Vector=petauv(m,6600)).outputs[0]
    if not luar:
        d=m.n('TexImage',{'image':gfloat('kD',KD),'extension':'CLIP'},Vector=petauv(m,1000)).outputs[0]; p=m.sep(m.pos()); q=m.math('MAXIMUM',m.math('ABSOLUTE',p[0]),m.math('ABSOLUTE',p[1])); c=m.mix(m.math('GREATER_THAN',q,999),d,c)
    if lepas: z=m.sep(m.pos())[2]; c=m.mix(1.,c,m.n('CombineColor',Red=(e:=m.math('EXPONENT',m.math('DIVIDE',z,-lepas))),Green=e,Blue=e).outputs[0],'MULTIPLY')
    return c
ABU=(.46,.46,.47)
def jadi(nm,warna,rough=.7,metal=0,kol=1.,emis=None,bump=None,bstr=.3,bdist=.1,luar=False,m=None,spec=.5,lepas=7.):
    """warna: tuple/soket; emis: soket warna tambahan"""
    m=m or M(nm)
    if TK==1: warna=ABU
    if TK<4: rough,metal,bump,spec=.9,0,None,.1
    b=m.n('BsdfPrincipled'); s=lambda i,v: m.t.links.new(v,b.inputs[i]) if isinstance(v,bpy.types.NodeSocket) else setattr(b.inputs[i],'default_value',v)
    wc=warna if isinstance(warna,bpy.types.NodeSocket) else tuple(warna)+(1,); s('Base Color',wc); s('Roughness',rough); s('Metallic',metal); s('Specular IOR Level',spec)
    if bump is not None: s('Normal',m.n('Bump',Strength=bstr,Distance=bdist,Height=bump).outputs[0])
    if NITE:
        e=None
        if kol: e=m.mix(1.,warna,kolam(m,luar,lepas),'MULTIPLY'); e=m.mix(1.,e,(kol,)*3,'MULTIPLY')
        if emis is not None: e=m.mix(1.,e,emis,'ADD') if e is not None else emis
        if e is not None: s('Emission Color',e); s('Emission Strength',1.)
    m.t.links.new(b.outputs[0],m.o.inputs[0]); return m.m
nz=lambda m,sk,det=3,v=None: m.n('TexNoise',Vector=v or m.pos(),Scale=sk,Detail=det).outputs[0]
ramp=lambda m,x,a,b: m.n('MapRange',i0=x,i1=a,i2=b).outputs[0]
# ---------- tanah
TG=np.load(O+'/tinggi.npy'); E=np.load(D+'/elev.npz'); EV,ex0,ey0,ez=E['E'],int(E['x0']),int(E['y0']),int(E['z']); EV=cv2.GaussianBlur(EV,(0,0),2.5); X0,Y0=107.7121,-6.9575; kx=111320*math.cos(math.radians(Y0)); ky=110574.
from scipy.ndimage import map_coordinates
ambil=lambda A,r,c,mo: map_coordinates(A,[np.ravel(r),np.ravel(c)],order=1,mode=mo)
def tinggi(x,y):
    x=np.asarray(x,'f4'); y=np.asarray(y,'f4'); n=2**ez; tx=((x/kx+X0+180)/360*n-ex0)*256; la=np.radians(y/ky+Y0); ty=((1-np.arcsinh(np.tan(la))/np.pi)/2*n-ey0)*256
    z=ambil(EV,ty,tx,'nearest')-668; r=np.hypot(x,y).ravel(); w=np.clip((r-1500)/2500,0,1); z=np.maximum(z,-4)*w*w*(3-2*w)
    d=ambil(TG,1000-y,x+1000,'constant'); return (z+d).reshape(x.shape)
def kisi(xs,ys,lub=None):
    xx,yy=np.meshgrid(xs,ys); V=np.c_[xx.ravel(),yy.ravel(),tinggi(xx,yy).ravel()]; n=len(xs); i=(np.arange(len(ys)-1)[:,None]*n+np.arange(n-1)).ravel(); F=np.c_[i,i+1,i+n+1,i+n]
    if lub: c=V[F].mean(1); F=F[~((np.abs(c[:,0])<lub)&(np.abs(c[:,1])<lub))]
    return V,F
def mtanah(nm,R,luar):
    m=M(nm); v=petauv(m,R); nmf='luar' if luar else 'dalam'
    if TK<=2:
        c=m.n('TexImage',{'image':gambar(f'{O}/{nmf}_datar.png'),'extension':'EXTEND'},Vector=v).outputs[0]
        if KASAR: c=m.n('HueSaturation',Saturation=1.7,Value=1.25,Color=c).outputs[0]
        if TK==1: c=m.mix(.25,ABU,m.n('HueSaturation',Saturation=0.,Color=c).outputs[0]); 
        g=m.n('BsdfDiffuse',Color=c); m.t.links.new(g.outputs[0],m.o.inputs[0]); return m.m
    c=m.n('TexImage',{'image':gambar(f'{O}/{nmf}_rinci.png'),'extension':'EXTEND'},Vector=v).outputs[0]; w=m.n('TexImage',{'image':gambar(f'{O}/{nmf}_basah.png',True),'extension':'EXTEND'},Vector=v).outputs[0]
    if luar: far=m.n('VectorMath',{'operation':'LENGTH'},i0=m.pos()).outputs[1]; c=m.mix(ramp(m,far,5600,7000),c,m.mix(nz(m,.004),(.035,.06,.02),(.10,.13,.05)))
    if TK>=4: c=m.mix(m.math('MULTIPLY',w,.45),c,(.02,.02,.022)); ro=m.math('SUBTRACT',.85,m.math('MULTIPLY',w,.80))
    else: ro=.9
    h=m.math('ADD',nz(m,.9,4),m.math('MULTIPLY',nz(m,.12,2),2.)); return jadi(nm,c,ro,m=m,bump=h,bstr=.22,bdist=.25,luar=luar,kol=2.1,lepas=0,spec=.6)
V,F=kisi(np.linspace(-1000,1000,401 if KASAR else 667),np.linspace(-1000,1000,401 if KASAR else 667)); mesh('dalam',V,F,mtanah('dalam',1000,0),smooth=True)
V,F=kisi(np.r_[np.linspace(-19000,-7000,61)[:-1],np.linspace(-7000,7000,141),np.linspace(7000,19000,61)[1:]],np.r_[np.linspace(-3000,8000,111),np.linspace(8000,31000,116)[1:]],1000); mesh('luar',V,F,mtanah('luar',6600,1),smooth=True)
# ---------- stadion
TH=np.linspace(0,2*np.pi,481)[:-1]; CX,CY=-6.,-9.
def cincin(a,b,n=2.6,th=TH): a,b=np.broadcast_to(a,th.shape),np.broadcast_to(b,th.shape); c,s=np.abs(np.cos(th)),np.abs(np.sin(th)); r=((c/a)**n+(s/b)**n)**(-1/n); return np.c_[CX+r*np.cos(th),CY+r*np.sin(th)]
ss=lambda a,b,x: (lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
RO=cincin(113,149); ey=np.abs(RO[:,1]-CY); e1=ss(104,92,ey); e2=ss(117,113,ey)        # e1: sisi panjang lebih lebar & tinggi; e2: cangkang turun ke tanah
RI=cincin(74-9*e1,104-2*e1,2.5); ZI=37+7.5*e1
def sapu(P,mat,nm,tutup=True,u=None,smooth=False,mask=None,uvs=None,balik=False):   # P: [n_profil][n_th,3]
    P=np.stack(P); k,n=P.shape[:2]; j=np.arange(n); a=(np.arange(k-1)[:,None]*n+j); b=(np.arange(k-1)[:,None]*n+(j+1)%n); F=np.stack([a,b,b+n,a+n],-1)
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,0],axis=0),axis=1))] if uvs is None else np.asarray(uvs); uv=np.zeros(F.shape+(0,)) if 0 else np.stack([np.stack([j/n+0*a,L[:-1,None]+0*a],-1),np.stack([(j+1)/n+0*a,L[:-1,None]+0*a],-1),np.stack([(j+1)/n+0*a,L[1:,None]+0*a],-1),np.stack([j/n+0*a,L[1:,None]+0*a],-1)],2)
    if balik: F=F[...,::-1]; uv=uv[:,:,::-1]
    F=F.reshape(-1,4); uv=uv.reshape(-1,4,2)
    if mask is not None: q=mask[None].repeat(k-1,0).ravel(); F=F[q]; uv=uv[q]
    return mesh(nm,P.reshape(-1,3),F,mat,uv=uv,smooth=smooth)
Z=lambda p,z: np.c_[p,np.broadcast_to(z,len(p))]
def cang(s,ang=0,turun=0): p=RI+(RO-RI)*np.broadcast_to(s,len(TH))[:,None]; return np.c_[p,np.maximum(ZI*np.sqrt(np.maximum(1-np.broadcast_to(s,len(TH))**2,0))-turun,0)]
SM=np.where(e2>.5,.997,0)+np.where(e2>.5,0,.845); SM=.845+(.997-.845)*e2   # batas bawah atap
ma=M('atap'); u=ma.sep(ma.n('UVMap',{'uv_map':'UVMap'}).outputs[0])
if TK>=3:
    sw=ma.math('PINGPONG',ma.math('MULTIPLY',u[0],480),.5); ln=ramp(ma,sw,.06,0.); pn=ma.math('PINGPONG',ma.math('DIVIDE',u[1],9.),.5); c=ma.mix(ma.math('MULTIPLY',ma.math('MAXIMUM',ln,ramp(ma,pn,.012,0.)),.45),ma.mix(nz(ma,.06,5),(.40,.42,.44),(.62,.64,.66)),(.16,.17,.19))
else: c=(.62,.64,.66); ln=None
zb=ma.sep(ma.pos())[2]; biru=ma.mix(1.,(.01,.10,.55),ma.n('CombineColor',Red=(q:=ma.math('EXPONENT',ma.math('DIVIDE',zb,-9.))),Green=q,Blue=q).outputs[0],'MULTIPLY') if NITE else None
ATAP=jadi('atap',(.80,.80,.82) if KASAR else c,ma.math('ADD',.22,ma.math('MULTIPLY',nz(ma,.3),.25)),.18 if NITE else .5,m=ma,bump=ma.math('SUBTRACT',1.,ln) if ln is not None else None,bstr=.5,bdist=.15,emis=biru,kol=1.2,lepas=9.)
polos=lambda nm,c,r=.7,mt=0,em=None,kol=1.,lp=7.: jadi(nm,c,r,mt,kol=kol,emis=(M0:=None) or em,lepas=lp) if em is None else emm(nm,c,r,mt,em)
def emm(nm,c,r,mt,em): m=M(nm); return jadi(nm,c,r,mt,m=m,emis=m.n('RGB').outputs[0] if 0 else m.mix(0.,em,em))
BETON=polos('beton',(.50,.49,.47) if not KASAR else (.75,.75,.75)); PUTIH=polos('putih',(.72,.72,.71)); GELAP=polos('gelap',(.055,.06,.07),.5,.3,kol=.3); KACA=polos('kaca',(.03,.04,.06),.15,0,em=(.18,.13,.06) if NITE else None)
NP=20 if not KASAR else 4; sapu([cang(SM*i/NP) for i in range(NP+1)],ATAP,'atap',smooth=not KASAR)
if not KASAR:
    def mtr():   # rangka baja biru muda, disorot biru dari bawah
        m=M('rangka'); z=m.sep(m.pos())[2]; e=m.math('EXPONENT',m.math('DIVIDE',z,-14.)); em=m.mix(1.,(.02,.22,1.),m.n('CombineColor',Red=e,Green=e,Blue=e).outputs[0],'MULTIPLY') if NITE else None; return jadi('rangka',(.42,.60,.76),.4,.4,m=m,emis=em)
    RANGKA=mtr(); sapu([cang(SM*i/NP*.985,turun=1.9) for i in range(NP+1)],GELAP,'plafon',balik=True)
    # bibir atap
    def pipa(pts,r,mat,nm,tertutup=True,sg=6):
        pts=np.asarray(pts,float); t=np.roll(pts,-1,0)-np.roll(pts,1,0); t/=np.linalg.norm(t,axis=1)[:,None]; up=np.array([0,0,1.]); s=np.cross(t,up); s/=np.linalg.norm(s,axis=1)[:,None]; w=np.cross(s,t); return sapu([pts+r*(np.cos(a)*s+np.sin(a)*w) for a in np.linspace(0,2*np.pi,sg+1)],mat,nm,smooth=True)
    pipa(cang(0,turun=.7),1.0,PUTIH,'bibir'); pipa(cang(SM,turun=.5),1.2,ATAP,'eave')
    def balok(P,Q,w,mat,nm):   # banyak batang sekaligus
        P,Q=np.asarray(P,float),np.asarray(Q,float); d=Q-P; L=np.linalg.norm(d,axis=1)[:,None]; d/=L; a=np.cross(d,np.where(np.abs(d[:,2:])>.9,[[1,0,0.]],[[0,0,1.]])); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(d,a); w=np.broadcast_to(w,len(P))[:,None]/2
        V=np.stack([P+w*(-a-b),P+w*(a-b),P+w*(a+b),P+w*(-a+b),Q+w*(-a-b),Q+w*(a-b),Q+w*(a+b),Q+w*(-a+b)],1).reshape(-1,3); F=np.array([[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7],[3,2,1,0]]); return mesh(nm,V,(np.arange(len(P))[:,None,None]*8+F).reshape(-1,4),mat)
    # gading terbuka di ujung utara & selatan
    PP=[];QQ=[];WW=[]; idx=[i for i in range(0,480,7) if e2[i]<.35]
    for i in idx:
        f=lambda s,of: np.array([*(RI[i]+(RO[i]-RI[i])*s*(1-of*.02)),max((ZI[i]-of*1.4)*math.sqrt(max(1-min(s,1)**2,0)),.0)]); S_=np.r_[np.linspace(.80,.96,6),.985,1.0]; A_=[f(s,0) for s in S_]; B_=[f(s,2.2) for s in S_]; B_[-1]=B_[-1]*[1,1,0]; n=(RO[i]-[CX,CY])/np.linalg.norm(RO[i]-[CX,CY]); tg=np.array([-n[1],n[0],0])
        for sd in(-.9,.9):
            o=tg*sd; PP+= [a+o for a in A_[:-1]]+[b+o for b in B_[:-1]]+[a+o for a in A_]+[a+o for a in A_[:-1]]; QQ+=[a+o for a in A_[1:]]+[b+o for b in B_[1:]]+[b+o for b in B_]+[b+o for b in B_[1:]]; WW+=[.55]*(2*(len(S_)-1))+[.3]*(2*len(S_)-1)
        PP+=[a-tg*.9 for a in A_]; QQ+=[a+tg*.9 for a in A_]; WW+=[.3]*len(A_)
    balok(PP,QQ,WW,RANGKA,'gading')
    # badan gedung: dinding, lantai, kolom
    W0=cincin(103,139); W1=cincin(108,144); ends=e2<.6
    sapu([Z(W0,0),Z(W0,25)],KACA,'dinding')
    for z in(5.2,10.4,15.6,20.5): sapu([Z(W0,z),Z(W1,z),Z(W1,z+1.1),Z(W0,z+1.1)],BETON,'lantai',balik=False)
    k=np.arange(0,480,5); balok(Z(W1[k],0)*[.995,.995,1],Z(W1[k],23)*[.995,.995,1],1.0,BETON,'kolom')
    # pita biru di fasad ujung
    BN=cincin(110.5,146.5); mp=M('pita'); uu=mp.sep(mp.n('UVMap',{'uv_map':'UVMap'}).outputs[0]); cb=mp.mix(ramp(mp,mp.math('PINGPONG',mp.math('MULTIPLY',uu[0],68.57),.5),.05,.03),(.02,.07,.30),(.01,.02,.08)) if TK>2 else (.02,.07,.30)
    PITA=jadi('pita',cb,.5,m=mp,emis=mp.mix(1.,cb,(2.2,2.6,3.2),'MULTIPLY') if NITE else None); sapu([Z(BN,6.5),Z(BN,13.5)],PITA,'pita',mask=ends)
# tribun berundak
def undak(a0,b0,z0,a1,b1,z1,n,v0,v1,mat,nm):
    P=[];U=[]
    for i in range(n+1):
        f=i/n; r=cincin(a0+(a1-a0)*f,b0+(b1-b0)*f,2.5+.1*f); P.append(Z(r,z0+(z1-z0)*max(i-1,0)/n+ (0 if i==0 else 0))); P.append(Z(r,z0+(z1-z0)*i/n)); U+=[v0+(v1-v0)*f]*2
    sapu(P[1:],mat,nm,uvs=U[1:])
def kursi():
    H,W=512,6144; im=np.zeros((H,W,3),'f4'); im[:]=[.035,.11,.42]; u=(np.arange(W)+.5)/W*2*np.pi; v=((np.arange(H)+.5)/H)[:,None]
    gl=.5+.5*np.sin(14*u+1.1*np.sin(3*u)+6*v); low=v<.47; kun=np.where(low,gl>.62-.25*np.sin(2*u)**2,(gl>.80)&(v<.68)); hij=np.where(low,gl>.50-.25*np.sin(2*u)**2,(gl>.68)&(v<.72)); im[hij&~kun]=[.10,.34,.22]; im[kun]=[.80,.42,.035]
    r=np.random.default_rng(4)
    if TK>=3:   # penonton
        q=r.random((H//8,W//3)); pal=np.array([[.03,.08,.45],[.04,.12,.60],[.02,.04,.20],[.75,.76,.78],[.03,.03,.04],[.35,.20,.13],[.5,.35,.05]]); c=pal[r.choice(7,(H//8,W//3),p=[.36,.27,.17,.06,.09,.03,.02])]*r.uniform(.6,1.25,(H//8,W//3,1)); isi=np.where(NITE,.86,.72); c=cv2.resize(c.astype('f4'),(W,H),interpolation=0); m=cv2.resize((q<isi).astype('f4'),(W,H),interpolation=0); m*=((np.arange(H)%8)<6)[:,None]; im=im*(1-m[...,None])+c*m[...,None]
        im[(np.arange(H)%8)==7]*=.45
    lo=np.zeros((H,W),bool); g=(np.arange(W)%(W//64))<9; lo[:,g]=1; im[lo]=[.42,.41,.39]; p=f'{OUT}/_kursi_{MODE}.png'; cv2.imwrite(p,(np.clip(im,0,1)**(1/2.2)*255).astype('u1')[::-1,:,::-1]); return p
mk=M('kursi'); KURSI=jadi('kursi',(.10,.30,.95) if KASAR else mk.n('TexImage',{'image':gambar(kursi())},Vector=mk.n('UVMap',{'uv_map':'UVMap'}).outputs[0]).outputs[0],.55,m=mk,kol=0)
undak(57,95.5,2.2,75,114,11,14 if not KASAR else 1,.0,.47,KURSI,'bawah'); undak(79,118.5,15,97,132,23.5,18 if not KASAR else 1,.5,1,KURSI,'atas')
if not KASAR:
    a,b=cincin(75,114,2.6),cincin(79,118.5,2.5); sapu([Z(cincin(57,95.5,2.5),0),Z(cincin(57,95.5,2.5),2.2)],BETON,'pagar'); sapu([Z(a,11),Z(cincin(77.5,117,2.55),11),Z(cincin(77.5,117,2.55),13),Z(b,13.3),Z(b,15)],PUTIH,'koridor'); sapu([Z(cincin(97,132),23.5),Z(cincin(97,132),24.5+5*e1)],GELAP,'belakang')
    def kotak(c,s,mat,nm,rz=0): x=np.array([[i,j,k] for k in(0,1) for i,j in((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))])*s; cs,sn=math.cos(rz),math.sin(rz); x=np.c_[x[:,0]*cs-x[:,1]*sn,x[:,0]*sn+x[:,1]*cs,x[:,2]]+c; return mesh(nm,x,[[3,2,1,0],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],mat)
    kotak((-79,-12,11.5),(13,52,3.2),KACA,'vip'); kotak((-77,-12,14.7),(19,56,.9),PUTIH,'vipatap'); LAYAR=emm('layar',(.02,.02,.02),.3,0,(1.2,2.6,6.) if NITE else (.02,.02,.02)); kotak((-6,112,20.5),(20,1.6,9),PUTIH,'papan'); kotak((-6,110.9,21.4),(17.5,.8,7.2),LAYAR,'layar')
# lapangan + lintasan
def arena():
    k=10; HX,HY=62,100; W,H=2*HX*k,2*HY*k; im=np.zeros((H,W,3),'f4'); y,x=np.mgrid[0:H,0:W].astype('f4'); x=(x+.5)/k-HX; y=HY-(y+.5)/k; r=np.random.default_rng(1); n=cv2.resize(r.random((H//4,W//4),'f4'),(W,H)); det=TK>=3
    R_=36.5; L_=42.2; d=np.hypot(x,np.maximum(np.abs(y)-L_,0))-R_; im[:]=[.16,.34,.07]; tr=(d>0)&(d<9.8); im[tr|((d<0)&(np.abs(y)>54.5))]=[.50,.075,.045] if not KASAR else [.95,.2,.1]; im[(x<-R_)&(x>-R_-11)&(np.abs(y)<62)]=[.50,.075,.045] if not KASAR else [.95,.2,.1]
    f=(np.abs(x)<34)&(np.abs(y)<52.5); g=(np.abs(x)<36)&(np.abs(y)<54.5); im[g]=[.13,.36,.05]
    if KASAR: im[g]=[.2,.8,.15]
    if det:
        im[g]=np.where(((np.floor((y[g]+54.5)/5.45)%2)==0)[:,None],[[.10,.30,.045]],[[.17,.43,.075]]); im*=(.82+.36*n[...,None]); 
        for i in range(9): im[np.abs(d-i*1.22)<.07]=[.85,.82,.8]
    l=lambda q: np.abs(q)<.11; gr=(f&(l(np.abs(x)-33.9)|l(np.abs(y)-52.4)|l(y)))|l(np.hypot(x,y)-9.15)|(np.hypot(x,y)<.35)
    for w,h in((20.16,16.5),(9.16,5.5)): yy=52.5-np.abs(y); gr|=((l(np.abs(x)-w)&(yy<h)&(yy>0))|(l(yy-h)&(np.abs(x)<w)))
    im[gr&g]=[.9,.9,.9]; p=f'{OUT}/_arena_{MODE}.png'; cv2.imwrite(p,(np.clip(im,0,1)**(1/2.2)*255).astype('u1')[...,::-1]); return p,HX,HY
p,HX,HY=arena(); m=M('arena'); AR=jadi('arena',m.n('TexImage',{'image':gambar(p)},Vector=m.n('UVMap',{'uv_map':'UVMap'}).outputs[0]).outputs[0],.6,m=m,kol=0); cx,cy=-4.,-10.; mesh('arena',[[cx-HX,cy-HY,.35],[cx+HX,cy-HY,.35],[cx+HX,cy+HY,.35],[cx-HX,cy+HY,.35]],[[0,1,2,3]],AR,uv=[[0,0],[1,0],[1,1],[0,1]])
sapu([Z(cincin(57,95.5),.3),Z(cincin(112,148),.3)],polos('lantai0',(.35,.34,.32)),'alas'); 
if not KASAR:
    g=[];h=[]
    for s in(-1,1): y=cy+s*52.5; g+=[[cx-3.66,y,.3],[cx+3.66,y,.3],[cx-3.66,y,2.8]]; h+=[[cx-3.66,y,2.8],[cx+3.66,y,2.8],[cx+3.66,y,2.8]]
    balok(g,h,.25,PUTIH,'gawang')
print('stadion',time.time()-T0,flush=True)
# ---------- kota
def mdinding():
    m=M('dinding'); uv=m.sep(m.n('UVMap',{'uv_map':'UVMap'}).outputs[0]); r=m.sep(m.n('UVMap',{'uv_map':'U2'}).outputs[0])
    cr=m.n('ValToRGB',Fac=r[0]); el=cr.color_ramp.elements; P=[(.62,.58,.50),(.70,.69,.66),(.52,.56,.60),(.66,.52,.38),(.45,.58,.52),(.72,.70,.62)] if not KASAR else [(.95,.35,.3),(.98,.8,.2),(.25,.65,.95),(.95,.95,.9),(.4,.85,.5),(.95,.55,.85)]
    while len(el)<6: el.new(.5)
    for i,c in enumerate(P): el[i].position=i/6; el[i].color=c+(1,)
    cr.color_ramp.interpolation='CONSTANT'; c=cr.outputs[0] if TK!=2 else (.68,.64,.57)
    if TK==2: c=m.mix(0.,c,c)
    if TK<3 or KASAR: return jadi('dinding',c,m=m)
    a=m.math('FRACT',m.math('DIVIDE',uv[0],2.9)); b=m.math('FRACT',m.math('DIVIDE',uv[1],3.3)); W=m.math('MULTIPLY',m.math('LESS_THAN',m.math('ABSOLUTE',m.math('SUBTRACT',a,.5)),.24),m.math('LESS_THAN',m.math('ABSOLUTE',m.math('SUBTRACT',b,.52)),.2)); 
    c=m.mix(m.math('MULTIPLY',nz(m,.35,4),.5),c,(.22,.20,.18)); c=m.mix(W,c,(.035,.045,.055)); em=None
    if NITE:
        cel=m.n('CombineXYZ',X=m.math('FLOOR',m.math('DIVIDE',uv[0],2.9)),Y=m.math('FLOOR',m.math('DIVIDE',uv[1],3.3)),Z=m.math('MULTIPLY',r[1],977.)).outputs[0]; w=m.n('TexWhiteNoise',{'noise_dimensions':'3D'},Vector=cel); on=m.math('MULTIPLY',W,m.math('GREATER_THAN',w.outputs[0],.60)); em=m.mix(on,(0,0,0),m.mix(m.sep(w.outputs[1])[0],(1.5,.72,.24),(1.1,1.05,.85)))
    return jadi('dinding',c,m.math('SUBTRACT',.8,m.math('MULTIPLY',W,.65)),m=m,emis=em,kol=1.5)
def mgenteng():
    m=M('genteng'); uv=m.sep(m.n('UVMap',{'uv_map':'UVMap'}).outputs[0]); r=m.sep(m.n('UVMap',{'uv_map':'U2'}).outputs[0])
    if TK==2: return jadi('genteng',(.42,.17,.10),m=m)
    cr=m.n('ValToRGB',Fac=r[1]); el=cr.color_ramp.elements; P=[(.30,.105,.06),(.36,.15,.085),(.22,.10,.075),(.27,.16,.12),(.16,.15,.15),(.40,.21,.11),(.25,.30,.34)] if not KASAR else [(.9,.25,.15),(.95,.45,.2),(.3,.45,.9),(.9,.3,.5),(.5,.3,.2),(.2,.7,.6),(.95,.7,.2)]
    while len(el)<7: el.new(.5)
    for i,c in enumerate(P): el[i].position=[0,.24,.42,.58,.72,.82,.94][i]; el[i].color=c+(1,)
    cr.color_ramp.interpolation='CONSTANT'; c=cr.outputs[0]
    if KASAR or TK<3: return jadi('genteng',c,m=m)
    g=m.math('PINGPONG',m.math('DIVIDE',uv[1],.55),.5); c=m.mix(m.math('MULTIPLY',nz(m,.4,5),.65),c,(.07,.055,.05)); c=m.mix(ramp(m,g,.1,0.),c,(.04,.03,.03)); return jadi('genteng',c,.42,m=m,bump=g,bstr=.6,bdist=.12,kol=.9)
def mdak():
    m=M('dak'); r=m.sep(m.n('UVMap',{'uv_map':'U2'}).outputs[0]); c=m.mix(r[0],(.30,.30,.31),(.55,.56,.57)) if TK!=2 else (.48,.48,.49); 
    if TK>=3 and not KASAR: c=m.mix(m.math('MULTIPLY',nz(m,.12,5),.6),c,(.14,.14,.14))
    return jadi('dak',c,.45,.1,m=m,kol=.9)
DI,GE,DK=mdinding(),mgenteng(),mdak(); OB=O+'2' if TS[0]>=100 else O; Bz=np.load(OB+'/bang.npz'); q,h=Bz['q'],Bz['h']; c=q.mean(1); z0=tinggi(c[:,0],c[:,1])-.3
if KASAR: s=np.hypot(c[:,0],c[:,1])<1900; q,h,c,z0=q[s],h[s],c[s],z0[s]
n=len(q); ids=np.c_[(np.arange(n)*.6180339)%1,(np.arange(n)*.7548776)%1].astype('f4'); lb=np.linalg.norm(q[:,2]-q[:,1],axis=1); pj=np.linalg.norm(q[:,1]-q[:,0],axis=1); rh=np.minimum(lb*.28,3.2)
if KASAR:
    V=np.concatenate([np.concatenate([q,np.repeat(z0[:,None,None],4,1)],2),np.concatenate([q,np.repeat((z0+h*1.25)[:,None,None],4,1)],2)],1); F=np.array([[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]]); I=(np.arange(n)[:,None,None]*8+F).reshape(-1,4); mesh('rumah',V.reshape(-1,3),I,[DI,GE],uv2=np.repeat(ids,20,0),uv=np.zeros((len(I)*4,2)),mi=np.tile([0,0,0,0,1],n))
else:
    o=.45; cc=c[:,None]; qo=cc+(q-cc)*(1+2*o/np.maximum(np.stack([pj]*4,1),3))[...,None]; zt=z0+h; m1=(qo[:,0]+qo[:,3])/2; m2=(qo[:,1]+qo[:,2])/2; dr=(m2-m1)/np.maximum(np.linalg.norm(m2-m1,axis=1),.1)[:,None]; tr=np.minimum(lb*.5,pj*.5)[:,None]*np.where((ids[:,0]<.45)[:,None],1,0.02); r1,r2=m1+dr*tr,m2-dr*tr; rz=(zt+rh)
    V=np.concatenate([np.dstack([q,np.repeat(z0[:,None],4,1)]),np.dstack([q,np.repeat(zt[:,None],4,1)]),np.dstack([qo,np.repeat(zt[:,None]-.15,4,1)]),np.c_[r1,rz][:,None],np.c_[r2,rz][:,None]],1)   # 14 titik
    idx=np.array([0,1,5,4, 1,2,6,5, 2,3,7,6, 3,0,4,7, 8,9,13,12, 10,11,12,13, 9,10,13, 11,8,12]); tot=np.array([4,4,4,4,4,4,3,3]); I=(np.arange(n)[:,None]*14+idx).ravel(); zr=np.zeros(n); sl=np.hypot(lb/2,rh)
    U=np.stack([np.c_[zr,zr],np.c_[pj,zr],np.c_[pj,h],np.c_[zr,h],np.c_[zr,zr],np.c_[lb,zr],np.c_[lb,h],np.c_[zr,h],np.c_[zr,zr],np.c_[pj,zr],np.c_[pj,h],np.c_[zr,h],np.c_[zr,zr],np.c_[lb,zr],np.c_[lb,h],np.c_[zr,h],np.c_[zr,zr],np.c_[pj,zr],np.c_[pj,sl],np.c_[zr,sl],np.c_[zr,zr],np.c_[pj,zr],np.c_[pj,sl],np.c_[zr,sl],np.c_[zr,zr],np.c_[lb,zr],np.c_[lb/2,sl],np.c_[zr,zr],np.c_[lb,zr],np.c_[lb/2,sl]],1)
    mesh('rumah',V.reshape(-1,3),(I,np.tile(tot,n)),[DI,GE],uv=U.reshape(-1,2),uv2=np.repeat(ids,30,0),mi=np.tile([0,0,0,0,1,1,1,1],n))
BS=pickle.load(open(OB+'/besar.pkl','rb')); hb=Bz['hb']; V=[];I=[];Tt=[];U=[];U2=[];MI=[];k0=0
for i,(p,h_) in enumerate(zip(BS,hb)):
    c=p.mean(0)
    if KASAR and np.hypot(*c)>1900: continue
    z=float(tinggi(c[:1],c[1:])[0])-.3; n=len(p)
    if np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])<0: p=p[::-1]
    V.append(np.r_[np.c_[p,np.full(n,z)],np.c_[p,np.full(n,z+h_)]]); j=np.arange(n); k=(j+1)%n; I.append(np.stack([j,k,k+n,j+n],1).ravel()+k0); Tt+=[4]*n+[n]; I.append(j+n+k0); l=np.linalg.norm(p[k]-p[j],axis=1); s=np.cumsum(l)-l; U.append(np.stack([np.c_[s,0*s],np.c_[s+l,0*s],np.c_[s+l,0*s+h_],np.c_[s,0*s+h_]],1).reshape(-1,2)); U.append(p); U2.append(np.tile([(i*.618)%1,(i*.7548)%1],(5*n,1))); MI+=[0]*n+[1]; k0+=2*n
mesh('gedung',np.concatenate(V),(np.concatenate(I),np.array(Tt)),[DI,DK],uv=np.concatenate(U),uv2=np.concatenate(U2),mi=MI); print('kota',time.time()-T0,flush=True)
# ---------- instansi: pohon & mobil parkir
KLS=np.load(O+'/kelas.npy'); RB=cv2.dilate(np.load(O+'/raster_b.npy'),np.ones((3,3),'u1')); LP=np.load(O+'/lampu.npy')
def aman(P,kls):
    x=np.clip((P[:,0]+1000).astype(int),0,1999); y=np.clip((1000-P[:,1]).astype(int),0,1999); d=(np.abs(P[:,0]-CX)<118)&(np.abs(P[:,1]-CY)<155); return np.isin(KLS[y,x],kls)&(RB[y,x]==0)&~d
def tebar(objs,P,sk,nm,ar=None):   # instansi lewat muka: posisi, skala, arah
    g=rng.integers(0,len(objs),len(P))
    for j,ob in enumerate(objs):
        s=g==j; p=P[s]; r=sk[s]/2; a=(rng.random(s.sum())*6.28 if ar is None else ar[s]); u=np.c_[np.cos(a),np.sin(a),0*a]*r[:,None]; v=np.c_[-np.sin(a),np.cos(a),0*a]*r[:,None]; V=np.stack([p-u-v,p+u-v,p+u+v,p-u+v],1).reshape(-1,3); par=mesh(nm+str(j),V,np.arange(len(V)).reshape(-1,4),BETON); par.instance_type='FACES'; par.use_instance_faces_scale=True; par.show_instancer_for_render=False; par.show_instancer_for_viewport=False; ob.parent=par
def pohon(seed):
    r=np.random.default_rng(seed); 
    if KASAR:
        bpy.ops.mesh.primitive_cone_add(vertices=6,radius1=.5,depth=1.5,location=(0,0,.95)); o=bpy.context.object; o.data.materials.append(jadi('ph',(.1,.75,.2))); bpy.ops.object.transform_apply(location=True); return o
    Vs=[];Fs=[];k=0
    for i in range(7):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3 if i<2 else 2,radius=1); o=bpy.context.object; v=np.array([x.co for x in o.data.vertices]); f=np.array([p.vertices[:] for p in o.data.polygons]); bpy.data.objects.remove(o); n=v/np.linalg.norm(v,axis=1)[:,None]; w=1+.22*np.sin(n@r.normal(0,5,3)+r.random()*6)+.18*np.sin(n@r.normal(0,11,3))+r.normal(0,.06,len(v)); a=r.random()*6.28; d=r.uniform(.05,.26) if i else 0; R=r.uniform(.19,.32); Vs.append(n*w[:,None]*R*[1,1,.85]+[d*math.cos(a),d*math.sin(a),r.uniform(.55,.95)]); Fs.append(f+k); k+=len(v)
    m=M('daun'); c=m.mix(m.n('ObjectInfo').outputs['Random'],(.030,.075,.018),(.085,.14,.03)) if TK!=2 else m.mix(0.,(.06,.22,.05),(0,0,0)); 
    if TK>2: c=m.mix(nz(m,1.3,4),m.mix(.5,c,(.01,.02,.005)),c)
    o=mesh('pohon',np.concatenate(Vs),np.concatenate(Fs),jadi('daun',c,.7,m=m,kol=1.6,lepas=6.)); return o
Q=[]
s=(np.abs(LP[:,:2])<995).all(1); o=LP[s,:2]; Q.append((o[rng.random(len(o))<.55]+rng.normal(0,2.2,(1,2)),[6,3,2,4,0],(4.5,8))); Q.append((rng.uniform(-995,995,(60000 if not KASAR else 16000,2)),[3],(3.5,8.5))); Q.append((rng.uniform(-995,995,(16000,2)),[0,2],(3.5,9)))
P=[];K=[]
for p,k,(a,b) in Q: p=p+rng.normal(0,1.5,p.shape); p=p[aman(p,k)]; P.append(p); K.append(rng.uniform(a,b,len(p)))
th=rng.random(260)*2*np.pi; p=np.c_[CX+128*np.cos(th)*1.0,CY+163*np.sin(th)]; p=p[aman(p,[0,2,4,6,3])]; P.append(p); K.append(rng.uniform(5,9,len(p)))
if not KASAR:
    ang=np.radians(rng.uniform(-75,20,46000)); r=np.sqrt(rng.uniform(1000**2,4200**2,46000)); p=np.c_[r*np.sin(ang),r*np.cos(ang)]; p=p[(np.abs(p)>1000).any(1)]; kl=cv2.imread(O+'/luar_datar.png'); x=((p[:,0]+6600)/13200*8192).astype(int); y=((6600-p[:,1])/13200*8192).astype(int); w=kl[y,x].astype(int); p=p[(np.abs(w-[146,158,168]).sum(1)<20)|((np.abs(w-[112,142,150]).sum(1)<20)&(rng.random(len(p))<.35))]; P.append(p); K.append(rng.uniform(5,11,len(p)))
P=np.concatenate(P); K=np.concatenate(K); tebar([pohon(i) for i in range(1 if KASAR else 4)],np.c_[P,tinggi(P[:,0],P[:,1])-.2],K,'hutan'); print('pohon',len(P),time.time()-T0,flush=True)
if not KASAR:
    def mobil():
        b=lambda x0,x1,y,z0,z1,t=0: np.array([[x0,-y,z0],[x1,-y,z0],[x1,y,z0],[x0,y,z0],[x0+t,-y+t*.3,z1],[x1-t,-y+t*.3,z1],[x1-t,y-t*.3,z1],[x0+t,y-t*.3,z1]]); V=np.r_[b(-2.15,2.15,.86,.3,.95),b(-1.7,1.05,.8,.95,1.5,.42)]/4.3; f=np.array([[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]]); m=M('cat'); cr=m.n('ValToRGB',Fac=m.n('ObjectInfo').outputs['Random']); el=cr.color_ramp.elements; cr.color_ramp.interpolation='CONSTANT'; P=[(.75,.75,.75),(.03,.03,.035),(.35,.36,.38),(.55,.03,.03),(.04,.10,.35),(.7,.7,.72)]
        while len(el)<6: el.new(.5)
        for i,c in enumerate(P): el[i].position=i/6; el[i].color=c+(1,)
        return mesh('mobil',V,np.r_[f,f+8],[jadi('cat',cr.outputs[0] if TK!=2 else m.mix(0.,(.6,.6,.62),(0,0,0)),.25,.3,m=m,kol=.7),KACA],mi=[0]*5+[1]*4+[0])
    import shapely; PK=pickle.load(open(D+'/o/parkir.pkl','rb')); P=[];A=[]
    for g in PK:
        g=np.asarray(g); d=np.diff(g,axis=0); L=np.linalg.norm(d,axis=1)
        for a,t,l in zip(g[:-1],d,L):
            if l<9: continue
            t=t/l; nn=np.array([-t[1],t[0]]); x=np.arange(2,l-2,2.6)
            for sd in(-1,1): P.append(a+x[:,None]*t+nn*sd*4.9); A.append(np.full(len(x),math.atan2(nn[1],nn[0])))
    P=np.concatenate(P); A=np.concatenate(A); s=aman(P,[2,4,0,6,3])&(rng.random(len(P))<.72); P,A=P[s],A[s]; tebar([mobil()],np.c_[P,tinggi(P[:,0],P[:,1])],np.full(len(P),4.3),'parkir',A); print('parkir',len(P))
# ---------- Masjid Al Jabbar (latar)
jc=np.array([-950.,1038.]); ja=math.radians(-24.8); R2=np.array([[math.cos(ja),-math.sin(ja)],[math.sin(ja),math.cos(ja)]]); t=np.linspace(0,2*np.pi,65)[:-1]; P=[]
for f in np.linspace(0,1,15): n=5-2.6*f; r=49*(1-f**2.4*.93); c_,s_=np.cos(t),np.sin(t); q=np.c_[np.sign(c_)*np.abs(c_)**(2/n),np.sign(s_)*np.abs(s_)**(2/n)]*r; P.append(np.c_[q@R2.T+jc,np.full(64,1+41*f)])
m=M('jab'); z=m.sep(m.pos())[2]; cj=m.mix(ramp(m,m.n('TexVoronoi',Vector=m.pos(),Scale=.16).outputs[0],.2,.7),(.10,.42,.40),(.72,.78,.70)) if TK>2 else (.45,.62,.60)
JB=jadi('jab',cj,.35,m=m,emis=m.mix(1.,cj,(.9,1.25,1.15),'MULTIPLY') if NITE else None); sapu(P,JB,'jabbar')
if not KASAR: a=np.array([[-60,-60],[60,-60],[60,60],[-60,60]])@R2.T+jc+np.array([32,-14]); balok(Z(a,0),Z(a,92),5.,JB,'menara'); balok(Z(a,92),Z(a,99),2.,JB,'pucuk')
# ---------- cahaya
W=bpy.data.worlds.new('W'); sc.world=W; W.use_nodes=True; bg=W.node_tree.nodes['Background']; nt=W.node_tree
def langit(a,b,k): tc=nt.nodes.new('ShaderNodeTexCoord'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],s.inputs[0]); nt.links.new(s.outputs[2],r.inputs[0]); r.color_ramp.elements[0].color=a+(1,); r.color_ramp.elements[1].color=b+(1,); r.color_ramp.elements[1].position=.5; nt.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=k
def surya(e,ang,w,rot): l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=ang; l.color=w; o=bpy.data.objects.new('s',l); o.rotation_euler=rot; col.objects.link(o)
if KASAR: langit((.75,.9,1.),(.45,.75,1.),.85); surya(3.2,.02,(1,.97,.9),(.75,.25,.9))
elif TK==1: langit((.95,.95,1.),(.8,.85,1.),.75); surya(1.9,.15,(1,1,1),(.85,.2,1.0))
elif TK<=4: langit((.80,.86,.95),(.42,.60,.92),.62); surya(2.7,.05,(1,.93,.82),(.9,.15,1.05))
else:
    langit((.075,.058,.075),(.020,.034,.085),1.0); surya(1.0,.06,(.52,.68,1.),(.80,.2,1.15))
    N=26
    for i in range(N):   # lampu sorot di bibir atap
        j=int(i*480/N); p=RI[j]; l=bpy.data.lights.new('f','AREA'); l.shape='RECTANGLE'; l.size=9; l.size_y=1.5; l.energy=11000; l.spread=math.radians(105); l.color=(.90,.95,1.); o=bpy.data.objects.new('f',l); o.location=(p[0]*.985,p[1]*.985,ZI[j]-2.2); import mathutils; tj=mathutils.Vector((CX+(p[0]-CX)*-.12,CY+(p[1]-CY)*-.02,0)); o.rotation_euler=(tj-o.location).to_track_quat('-Z','Y').to_euler(); col.objects.link(o)
    L=emm('lampu',(0,0,0),.5,0,(38.,42.,48.)); k=np.arange(0,480,4); p=np.c_[CX+(RI[k]-[CX,CY])*.992,ZI[k]-1.9]; d=np.roll(p,-1,0)-p; balok(p+d*.12,p+d*.62,1.0,L,'strip')
    s=(np.abs(LP[:,:2])<1000).all(1); p=np.c_[LP[s,:2],tinggi(LP[s,0],LP[s,1])]; h=LP[s,2]; tb=p.copy(); tb[:,2]+=h; balok(p,tb,.16,GELAP,'tiang'); wh=LP[s,4]>0
    for w,cc,nm in((wh,(20.,25.,30.),'lw'),(~wh,(32.,17.,6.),'lk')): balok(tb[w]-[0.4,0,0],tb[w]+[.4,0,0],.35,emm(nm,(0,0,0),.5,0,cc),nm)
print('siap',time.time()-T0,flush=True)
# ---------- render
cam=bpy.data.cameras.new('c'); cam.sensor_fit='HORIZONTAL'; cam.angle=math.radians(FOV); cam.clip_end=60000; cam.clip_start=5; co=bpy.data.objects.new('c',cam); col.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; cy_=sc.cycles; cy_.device='CPU'; cy_.samples=SPP; cy_.use_adaptive_sampling=True; cy_.adaptive_threshold=.03; cy_.use_denoising=True; cy_.denoiser='OPENIMAGEDENOISE'; cy_.max_bounces=3 if NITE else 2; cy_.diffuse_bounces=1 if NITE or KASAR else 2; cy_.glossy_bounces=2; cy_.sample_clamp_indirect=2.; cy_.sample_clamp_direct=40.; cy_.caustics_reflective=False; cy_.caustics_refractive=False
sc.render.resolution_x=LW; sc.render.resolution_y=LW*16//9; sc.render.film_transparent=True; sc.render.use_persistent_data=True; sc.render.threads_mode='AUTO'; sc.view_settings.view_transform='Standard'; vl=sc.view_layers[0]; vl.use_pass_z=True; vl.use_pass_normal=True; vl.use_pass_diffuse_color=True
im=sc.render.image_settings
try: im.media_type='MULTI_LAYER_IMAGE'
except Exception: pass
im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'; im.exr_codec='ZIP'
import mathutils
for t in TS:
    f=f'{OUT}/{MODE}_{t:05.2f}'
    if os.path.exists(f+'.exr'): continue
    p,R=kam(t); m4=mathutils.Matrix.Identity(4)
    for i in range(3):
        for j in range(3): m4[i][j]=R[i,j]
        m4[i][3]=p[i]
    co.matrix_world=m4; sc.render.filepath=f+'_.exr'; t1=time.time(); bpy.ops.render.render(write_still=True); os.rename(f+'_.exr',f+'.exr'); print(MODE,t,'render',round(time.time()-t1,1),flush=True)
