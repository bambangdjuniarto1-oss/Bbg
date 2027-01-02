# joglo di tengah sawah. python3 adegan.py <tekstur> <out> <mode> <t1,t2,..> [lebar] [spp]
# mode (kumulatif): dasar | hdri | tekstur | normal | pantul | air | vol (cahaya di udara saja)
import sys,os,math,time,json,numpy as np,bpy; from scipy.ndimage import map_coordinates,gaussian_filter
from kamera import kam,FOV
TX,OUT,MODE=sys.argv[1:4]; TS=[float(x) for x in sys.argv[4].split(',')]; LW=int(sys.argv[5]) if len(sys.argv)>5 else 1080; SPP=int(sys.argv[6]) if len(sys.argv)>6 else 24
VOL=MODE=='vol'; K=5 if VOL else ['dasar','hdri','tekstur','normal','pantul','air'].index(MODE); os.makedirs(OUT,exist_ok=True); rng=np.random.default_rng(7); T0=time.time()
SUN=np.array([math.sin(math.radians(34.5))*math.cos(math.radians(9)),math.cos(math.radians(34.5))*math.cos(math.radians(9)),math.sin(math.radians(9))])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection; nrm=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
# ================= bahan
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
    def math(s,op,a,b=0.): return s.n('Math',{'operation':op},i0=a,i1=b).outputs[0]
    def mix(s,f,a,b,bl='MIX'):
        q=s.t.nodes.new('ShaderNodeMix'); q.data_type='RGBA'; q.blend_type=bl
        for i,v in((0,f),(6,a),(7,b)):
            if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,q.inputs[i])
            else: q.inputs[i].default_value=tuple(v)+(1,) if i and len(v)==3 else v
        return q.outputs[2]
def gbr(f,data=False): im=bpy.data.images.load(f'{TX}/{f}',check_existing=True); im.colorspace_settings.name='Non-Color' if data else 'sRGB'; return im
AMB=.55   # cahaya rata sebelum pantulan dihitung
def bahan(nm,tx=None,warna=(.5,.5,.5),sk=1.,kasar=.6,bump=.5,tebal=.01,logam=0,kilap=.5,emis=None,tint=None,terus=0,datar=None,coat=0,hr=.25,dua=False,tex_d=None):
    m=M(nm); w=warna; b=m.n('BsdfPrincipled'); s=lambda i,v: m.t.links.new(v,b.inputs[i]) if isinstance(v,bpy.types.NodeSocket) else setattr(b.inputs[i],'default_value',v)
    h=None
    if tx and K>=2:
        v=m.n('VectorMath',{'operation':'MULTIPLY'},i0=m.n('UVMap',{'uv_map':'UVMap'}).outputs[0],i1=(1/sk,1/sk,1) if not isinstance(sk,tuple) else (1/sk[0],1/sk[1],1)).outputs[0]; w=m.n('TexImage',{'image':gbr((tex_d if tex_d and K==2 else tx+'_c')+'.jpg')},Vector=v).outputs[0]
        if tint: w=m.mix(1.,w,tint,'MULTIPLY')
        if K>=3: h=m.n('TexImage',{'image':gbr(tx+'_h.png',True)},Vector=v).outputs[0]
    elif K<2 and datar: w=datar
    ks=kasar if K>=3 else max(kasar,.75)
    if h is not None: ks=m.math('ADD',kasar,m.math('MULTIPLY',m.math('SUBTRACT',.5,h),hr)); s('Normal',m.n('Bump',Strength=bump,Distance=tebal,Height=h).outputs[0])
    wc=w if isinstance(w,bpy.types.NodeSocket) else tuple(w)+(1,); s('Base Color',wc); s('Roughness',ks); s('Metallic',logam if K>=3 else 0); s('Specular IOR Level',kilap if K>=3 else .15); s('Coat Weight',coat if K>=3 else 0); b.inputs['Coat Roughness'].default_value=.12
    if terus and K>=1: s('Subsurface Weight',0.); tr=m.n('BsdfTranslucent',Color=m.mix(1.,w,(1.5,1.7,.7),'MULTIPLY') if isinstance(w,bpy.types.NodeSocket) else tuple(np.clip(np.array(w)*[1.5,1.7,.7],0,1))+(1,)); o=m.n('MixShader',i0=terus,i1=b.outputs[0],i2=tr.outputs[0]).outputs[0]
    else: o=b.outputs[0]
    if emis: s('Emission Color',tuple(emis[:3])+(1,)); s('Emission Strength',emis[3])
    elif K<4: s('Emission Color',wc if K else m.mix(1.,wc,(1.,1.,1.),'MULTIPLY')); s('Emission Strength',AMB*(1. if K else 1.15))
    if VOL: o=m.n('BsdfDiffuse',Color=(0,0,0,1)).outputs[0]
    m.t.links.new(o,m.o.inputs[0]); return m.m
JATI=bahan('jati','jati',(.28,.125,.048),(1.6,.8),.36,.5,.004,datar=(.62,.36,.18),coat=.15)
PAPAN=bahan('papan','jati',(.28,.125,.048),(1.9,.9),.55,.5,.004,datar=(.66,.42,.24),tint=(1.25,1.2,1.15))
GELAP=bahan('gelap','jatigelap',(.085,.035,.014),(1.7,.8),.34,.5,.004,datar=(.38,.22,.13),coat=.2)
TEGEL=bahan('tegel','tegel',(.34,.27,.20),.62,.16,.25,.003,datar=(.86,.78,.66),kilap=.6,hr=.10)
BATU=bahan('batu','batu',(.17,.16,.15),(2.9,2.9),.72,1.,.05,datar=(.62,.62,.62))
LBATU=bahan('lbatu','batu',(.17,.16,.15),(5.5,5.5),.42,.5,.012,datar=(.70,.70,.68),hr=.3)
GENTENG=bahan('genteng','genteng',(.24,.085,.042),(1.45,1.5),.62,1.,.07,datar=(.85,.40,.25))
UKIR=bahan('ukir','ukiran',(.22,.092,.036),(1.,1.),.34,1.,.055,datar=(.62,.36,.18),coat=.25,tex_d='ukiran_d')
BATIK=bahan('batik','batik',(.27,.15,.08),.85,.85,.5,.003,datar=(.80,.55,.35),kilap=.2)
PLES=bahan('plester','plester',(.58,.52,.43),3.,.8,.4,.004,datar=(.95,.92,.86))
KAIN=bahan('kain','kain',(.52,.47,.38),.55,.9,.6,.003,datar=(.93,.90,.83),kilap=.2)
TERAKOTA=bahan('terakota','kain',(.40,.13,.055),.5,.9,.6,.003,datar=(.93,.50,.33),tint=(.80,.27,.13),kilap=.2)
HIJAU=bahan('hijau','kain',(.06,.12,.085),.5,.9,.6,.003,datar=(.35,.62,.50),tint=(.13,.27,.20),kilap=.2)
ROTAN=bahan('rotan','rotan',(.36,.20,.08),.16,.55,1.,.006,datar=(.88,.66,.40))
HITAM=bahan('hitam',None,(.018,.017,.016),1,.35,logam=.6,datar=(.22,.22,.24))
KUNING=bahan('kuningan',None,(.62,.40,.14),1,.22,logam=1,datar=(.92,.75,.35))
KERAMIK=bahan('keramik',None,(.60,.57,.50),1,.25,datar=(.95,.94,.90),coat=.5)
KBIRU=bahan('kbiru',None,(.030,.075,.095),1,.18,datar=(.30,.55,.70),coat=.6)
LAMPU=bahan('lampu',None,(1,.8,.5),emis=(1.,.60,.26,9. if K else 1.6)); LILIN=bahan('lilin',None,(1,.8,.5),emis=(1.,.55,.20,30. if K else 1.6))
DAUN=bahan('daun',None,(.050,.115,.020),1,.45,terus=.35,datar=(.30,.68,.25)); KELAPA=bahan('kelapa',None,(.070,.120,.020),1,.38,terus=.3,datar=(.32,.70,.22)); PISANG=bahan('pisang',None,(.085,.190,.030),1,.38,terus=.4,datar=(.40,.78,.28)); PADI=bahan('padi',None,(.150,.235,.035),1,.5,terus=.45,datar=(.50,.80,.25)); PADIK=bahan('padik',None,(.30,.26,.055),1,.5,terus=.45,datar=(.85,.80,.30)); RMPT=bahan('rumputb',None,(.062,.130,.020),1,.5,terus=.35,datar=(.42,.75,.28)); BUNGA=bahan('bunga',None,(.70,.16,.20),1,.5,terus=.3,datar=(1.,.5,.6))
BATANG=bahan('batang','kain',(.16,.125,.085),.4,.85,1.,.01,tint=(.36,.30,.22),datar=(.66,.50,.34))
LUMPUR=bahan('lumpur','lumpur',(.085,.055,.032),6.,.85,tint=(.62,.58,.55),bump=.8,tebal=.05,datar=(.60,.45,.30)); RUMPUT=bahan('rumput','rumput',(.045,.095,.018),5.,.85,.8,.05,datar=(.45,.76,.30))
def mair(nm,dalam=False):
    m=M(nm)
    if VOL: m.t.links.new(m.n('BsdfDiffuse',Color=(0,0,0,1)).outputs[0],m.o.inputs[0]); return m.m
    if K<5: 
        k=(.10,.52,.80) if dalam else ((.35,.66,.86) if K==0 else (.20,.26,.30)); b=m.n('BsdfPrincipled',Base_Color=k+(1,),Roughness=.55 if dalam or K<1 else .06,Emission_Color=k+(1,),Emission_Strength=AMB if K<4 else 0); m.t.links.new(b.outputs[0],m.o.inputs[0]); return m.m
    p=m.n('NewGeometry').outputs['Position']; n1=m.n('TexNoise',Vector=p,Scale=1.5 if dalam else .8,Detail=3.).outputs[0]; n2=m.n('TexNoise',Vector=p,Scale=6. if dalam else 3.5,Detail=2.).outputs[0]; h=m.math('ADD',n1,m.math('MULTIPLY',n2,.22)); nn=m.n('Bump',Strength=.55 if dalam else .10,Distance=.10 if dalam else .05,Height=h).outputs[0]; fr=m.n('Fresnel',IOR=1.33,Normal=nn).outputs[0]; gl=m.n('BsdfGlossy',Color=(1,1,1,1),Roughness=.015,Normal=nn).outputs[0]
    if dalam: tr=m.n('BsdfRefraction',Color=(.80,.97,.98,1),Roughness=0.,IOR=1.33,Normal=nn).outputs[0]; lp=m.n('LightPath'); ts=m.n('BsdfTransparent',Color=(.80,.97,.98,1)).outputs[0]; o=m.n('MixShader',i0=fr,i1=tr,i2=gl).outputs[0]; o=m.n('MixShader',i0=m.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']),i1=o,i2=ts).outputs[0]
    else: o=m.n('MixShader',i0=m.math('MINIMUM',m.math('ADD',fr,.04),1.),i1=m.n('BsdfDiffuse',Color=(.030,.026,.016,1)).outputs[0],i2=gl).outputs[0]
    m.t.links.new(o,m.o.inputs[0]); return m.m
AIRS=mair('airsawah'); AIRK=mair('airkolam',True)
def mdasar():   # dasar kolam + kaustik
    if K<5 or VOL: return bahan('dkolam',None,(.08,.45,.75),1,.6,datar=(.12,.60,.90))
    m=M('dkolam'); p=m.n('NewGeometry').outputs['Position']; w=m.n('TexNoise',Vector=p,Scale=1.1,Detail=2.).outputs[1]; q=m.n('VectorMath',{'operation':'ADD'},i0=p,i1=m.n('VectorMath',{'operation':'SCALE'},i0=w,Scale=.45).outputs[0]).outputs[0]; f=None
    for sk in(1.5,2.3): d=m.n('TexVoronoi',{'feature':'SMOOTH_F1'},Vector=q,Scale=sk,Smoothness=.25).outputs[0]; e=m.math('POWER',d,5.); f=e if f is None else m.math('ADD',f,e)
    c=m.n('TexImage',{'image':gbr('batu_c.jpg')},Vector=m.n('VectorMath',{'operation':'MULTIPLY'},i0=m.n('UVMap',{'uv_map':'UVMap'}).outputs[0],i1=(.34,.34,1)).outputs[0]).outputs[0]; c=m.mix(1.,c,(.55,2.3,2.5),'MULTIPLY'); cc=m.n('CombineColor',Red=(f2:=m.math('MULTIPLY',f,1.7)),Green=f2,Blue=f2).outputs[0]; b=m.n('BsdfPrincipled',Base_Color=c,Roughness=.6,Emission_Color=m.mix(1.,(.25,.75,.70),cc,'MULTIPLY'),Emission_Strength=.62); m.t.links.new(b.outputs[0],m.o.inputs[0]); return m.m
DKOLAM=mdasar()
# ================= bentuk
class Geo:
    def __init__(s): s.V=[];s.F=[];s.N=[];s.U=[];s.S=[];s.n=0
    def add(s,V,F,U,halus=False):   # F: daftar array (m,k); U: daftar (m,k,2)
        for f,u in zip(F,U): s.F.append((np.asarray(f)+s.n).ravel()); s.N.append(np.full(len(f),np.shape(f)[1])); s.U.append(np.asarray(u,'f4').reshape(-1,2)); s.S.append(np.full(len(f),halus))
        s.V.append(np.asarray(V,'f4')); s.n+=len(V)
BK={}
def mesh(nm,V,idx,tot,uv,mats,mi=None,smooth=None,link=True):
    me=bpy.data.meshes.new(nm); me.vertices.add(len(V)); me.vertices.foreach_set('co',np.asarray(V,'f4').ravel()); me.loops.add(len(idx)); me.loops.foreach_set('vertex_index',np.asarray(idx,'i4')); me.polygons.add(len(tot)); me.polygons.foreach_set('loop_start',np.r_[0,np.cumsum(tot)[:-1]].astype('i4'))
    l=me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',np.asarray(uv,'f4').ravel())
    for m in(mats if isinstance(mats,list) else [mats]): me.materials.append(m)
    if mi is not None: me.polygons.foreach_set('material_index',np.asarray(mi,'i4'))
    if smooth is not None: me.polygons.foreach_set('use_smooth',np.asarray(smooth,bool))
    me.update(calc_edges=True); ob=bpy.data.objects.new(nm,me); link and col.objects.link(ob); return ob
def G(mat): return BK.setdefault(mat.name,(Geo(),mat))[0]
def tutup():
    for nm,(g,mat) in BK.items(): mesh('g_'+nm,np.concatenate(g.V),np.concatenate(g.F),np.concatenate(g.N),np.concatenate(g.U),mat,smooth=np.concatenate(g.S))
    BK.clear()
SG=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)],float)
_id=lambda s:int((s[0]>0)*4+(s[1]>0)*2+(s[2]>0))
def _tpl():
    Q=[];E=[];C=[]
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3
        for s in(-1,1):
            f=[]
            for u,v in((-1,-1),(1,-1),(1,1),(-1,1)): p=[0,0,0]; p[a]=s;p[b]=u;p[c]=v; f.append(_id(p)*3+a)
            Q.append(f if s>0 else f[::-1])
        for s in(-1,1):
            for u in(-1,1):   # rusuk sejajar sumbu a
                p=[0,0,0]; f=[]
                for w,ax in((-1,b),(1,b),(1,c),(-1,c)): p[a]=w;p[b]=s;p[c]=u; f.append(_id(p)*3+ax)
                E.append(f if s*u<0 else f[::-1])
    for k,g in enumerate(SG): C.append([k*3,k*3+1,k*3+2] if np.prod(g)>0 else [k*3+2,k*3+1,k*3])
    return np.array(Q),np.array(E),np.array(C)
TQ,TE,TC=_tpl()
def kotak(mat,c,uk,rz=0.,b=.01,R=None,serat=None):   # c: pusat, uk: ukuran; serat: sumbu serat (bawaan: terpanjang)
    c,uk=np.asarray(c,float),np.asarray(uk,float)/2; b=min(b,uk.min()*.45); V=np.zeros((24,3))
    for k,g in enumerate(SG):
        for a in range(3): q=g*(uk-b); q[a]=g[a]*uk[a]; V[k*3+a]=q
    ax=int(np.argmax(uk)) if serat is None else serat; of=rng.random(2)*3; oth=[i for i in range(3) if i!=ax]; U=np.zeros((24,2))
    def uvf(F,nax): 
        P=V[F]; out=np.zeros(F.shape+(2,))
        for i in range(len(F)): n=nax[i]; r=[q for q in range(3) if q!=n]; u=ax if ax in r else r[0]; v=[q for q in r if q!=u][0]; out[i]=np.stack([P[i][:,u],P[i][:,v]],-1)+of
        return out
    nq=[0,0,0,0]; qa=np.repeat(np.arange(3),2); ea=np.repeat([1,2,0],4); W=V@(R.T if R is not None else np.array([[math.cos(rz),math.sin(rz),0],[-math.sin(rz),math.cos(rz),0],[0,0,1]]))+c; G(mat).add(W,[TQ,TE,TC],[uvf(TQ,np.array([0,0,1,1,2,2])),uvf(TE,ea),uvf(TC,np.zeros(8,int)+oth[0])])
def arah(a,b):   # matriks: sumbu x sepanjang a->b
    d=nrm(np.asarray(b,float)-a); z=np.array([0,0,1.]) if abs(d[2])<.95 else np.array([0,1.,0]); y=nrm(np.cross(z,d)); return np.stack([d,y,np.cross(d,y)],1)
def batang(mat,a,b,w,h=None,bv=.01): a,b=np.asarray(a,float),np.asarray(b,float); kotak(mat,(a+b)/2,(np.linalg.norm(b-a),w,h or w),b=bv,R=arah(a,b),serat=0)
def putar(mat,prof,c,n=28,R=None,halus=True,skuv=1.):   # benda bubut, prof: (r,z)
    pr=np.asarray(prof,float); th=np.linspace(0,2*np.pi,n+1); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]; V=np.stack([np.outer(pr[:,0],np.cos(th)),np.outer(pr[:,0],np.sin(th)),np.repeat(pr[:,1:],n+1,1)],-1); m=len(pr); rr=max(pr[:,0].max(),.01); uv=np.stack([np.broadcast_to(th*rr,(m,n+1)),np.repeat(L[:,None],n+1,1)],-1)*skuv; V=V.reshape(-1,3); V=(V@R.T if R is not None else V)+c; i=(np.arange(m-1)[:,None]*(n+1)+np.arange(n)).ravel(); F=np.c_[i,i+1,i+n+2,i+n+1]; G(mat).add(V,[F],[uv.reshape(-1,2)[F]],halus)
def bantal(mat,c,uk,rz=0.,e=.35,R=None,n=20,skuv=1.):   # kotak empuk (superelipsoid)
    u=np.linspace(-np.pi,np.pi,2*n+1); v=np.linspace(-np.pi/2,np.pi/2,n+1); U,Vv=np.meshgrid(u,v); f=lambda q,p: np.sign(q)*np.abs(q)**p; P=np.stack([f(np.cos(Vv),e)*f(np.cos(U),e),f(np.cos(Vv),e)*f(np.sin(U),e),f(np.sin(Vv),e)],-1)*np.asarray(uk)/2; a=np.abs(P/np.asarray(uk)); k=np.argmax(a,-1); uv=np.where((k==2)[...,None],P[...,:2],np.where((k==0)[...,None],P[...,1:],P[...,[0,2]]))*skuv; P=P.reshape(-1,3); P=P@(R.T if R is not None else np.array([[math.cos(rz),math.sin(rz),0],[-math.sin(rz),math.cos(rz),0],[0,0,1]]))+c; m=2*n+1; i=(np.arange(n)[:,None]*m+np.arange(m-1)).ravel(); F=np.c_[i,i+1,i+m+1,i+m]; G(mat).add(P,[F],[uv.reshape(-1,2)[F]],True)
def bidang(mat,P,uv,halus=False,balik=False): P=np.asarray(P,float).reshape(-1,4,3); uv=np.asarray(uv,float).reshape(-1,4,2); F=np.arange(len(P)*4).reshape(-1,4); G(mat).add(P.reshape(-1,3),[F[:,::-1] if balik else F],[uv[:,::-1] if balik else uv],halus)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'rumah.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'alam.py')).read())
# ================= langit, matahari, render
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); wo=nt.nodes.new('ShaderNodeOutputWorld'); bg=nt.nodes.new('ShaderNodeBackground'); nt.links.new(bg.outputs[0],wo.inputs[0]); S_=bpy.data.lights.new('s','SUN'); so=bpy.data.objects.new('s',S_); col.objects.link(so)
from mathutils import Vector,Matrix
def sudut(v): so.rotation_euler=Vector(v).to_track_quat('Z','Y').to_euler()
if VOL: bg.inputs[1].default_value=0.; S_.energy=7.; S_.color=(1.,.66,.36); S_.angle=.008; sudut(SUN)
elif K==0:
    tc=nt.nodes.new('ShaderNodeTexCoord'); e=nt.nodes.new('ShaderNodeTexEnvironment'); from cv2 import cvtColor; import cv2
    p=f'{OUT}/_langit0.png'
    if not os.path.exists(p):
        h=np.linspace(np.pi/2,-np.pi/2,1024)[:,None]; q=np.clip(np.floor(np.clip(np.sin(h),0,1)**.6*9)/9,0,1); im=(np.array([.80,.93,1.])*(1-q[...,None])+np.array([.25,.58,.93])*q[...,None])*np.ones((1,2048,1)); im=(im*255).astype('u1').copy(); r=np.random.default_rng(5)
        for i in range(26):
            x,y,s=r.uniform(0,2048),r.uniform(330,478),r.uniform(16,40)*1.0
            for dx,rr in((-1.3,.55),(-.5,.85),(.35,1.),(1.2,.6)): cv2.ellipse(im,(int(x+dx*s),int(y-rr*s*.25)),(int(rr*s),int(rr*s*.42)),0,0,360,(255,255,255),-1,cv2.LINE_AA)
            cv2.rectangle(im,(int(x-1.8*s),int(y)),(int(x+1.8*s),int(y+.5*s)),tuple(int(v) for v in im[min(int(y+.5*s)+2,1023),0]),-1)
        cv2.imwrite(p,im[...,::-1])
    e.image=bpy.data.images.load(p); nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.72; S_.energy=2.1; S_.angle=.0; sudut((-.5,-.6,1.))
else:
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,-math.pi/2); e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(f'{TX}/langit.hdr'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.7; S_.energy=13.; S_.color=(1.,.60,.30); S_.angle=.012; sudut(SUN)
if K>=4 and not VOL:   # isian hangat dari lampu-lampu rumah
    for (x,y,z,a,b,e) in((0,-14,4.2,5.,5.,230),(-4.6,2.3,4.4,4.5,5.,210),(4.8,4.2,4.4,4.,6.,190),(-4.8,11.6,4.2,3.,5.,150),(5.2,12.4,4.1,4.,4.,110),(0,-10.6,3.3,9.,.5,120)):
        l=bpy.data.lights.new('isi','AREA'); l.shape='RECTANGLE'; l.size=a; l.size_y=b; l.energy=e; l.color=(1.,.72,.44); o=bpy.data.objects.new('isi',l); o.location=(x,y,z); o.rotation_euler=(.9,0,0) if b<1 else (0,0,0); col.objects.link(o); o.visible_camera=False; o.visible_glossy=False
r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='FAST'; c.use_adaptive_sampling=True; c.adaptive_threshold=.08 if K>=4 else .12; c.adaptive_min_samples=6; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4.; c.blur_glossy=.5
c.max_bounces=8 if K>=5 else 5 if K==4 else 2; c.diffuse_bounces=3 if K>=4 else 0; c.glossy_bounces=3 if K>=4 else 1 if K>=3 else 0; c.transmission_bounces=4 if K>=5 else 0; c.transparent_max_bounces=6; c.volume_bounces=0
if K>=4: c.use_fast_gi=False
r.use_persistent_data=True; r.resolution_x=LW; r.resolution_y=LW*16//9; r.threads_mode='FIXED'; r.threads=int(os.environ.get('UTAS','4')); r.film_transparent=K>=1 and not VOL; sc.view_settings.view_transform='Standard'
if VOL:
    me=mesh('udara',[(x,y,z) for x in(-8.4,8.4) for y in(-5.7,15.9) for z in(.02,8.)],np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]]).ravel(),[4]*6,np.zeros((24,2)),(lambda m:(m.t.links.new(m.n('VolumeScatter',Color=(1,1,1,1),Density=.05,Anisotropy=.55).outputs[0],m.o.inputs[1]),m.m)[1])(M('udara')))
ca=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',ca); col.objects.link(co); sc.camera=co; ca.sensor_fit='HORIZONTAL'; ca.sensor_width=36; ca.lens=18/math.tan(math.radians(FOV/2)); ca.clip_start=.03; ca.clip_end=2e4
vl=sc.view_layers[0]; vl.use_pass_z=True; vl.use_pass_mist=True; ms=sc.world.mist_settings; ms.start=0; ms.depth=9000; ms.falloff='LINEAR'; im=r.image_settings; im.media_type='MULTI_LAYER_IMAGE'; im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'; im.exr_codec='DWAA'
print('siap %.1f'%(time.time()-T0),flush=True)
for t in TS:
    f=f'{OUT}/{MODE}_{t:06.3f}.exr'
    if os.path.exists(f): continue
    p,R=kam(t); q=np.eye(4); q[:3,:3]=R; q[:3,3]=p; co.matrix_world=Matrix(q.tolist()); t1=time.time(); r.filepath=f; bpy.ops.render.render(write_still=True); print(MODE,t,'render %.1f'%(time.time()-t1),flush=True)
