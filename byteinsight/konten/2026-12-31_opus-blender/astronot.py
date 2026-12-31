# SPDX-License-Identifier: GPL-3.0-or-later
# Adegan Blender 5.3 yang seluruhnya ditulis sebagai kode. python3 astronot.py <tex> <out> <hasil|kerangka|bahan|cahaya> <frames "a,b,c" | "awal:akhir:langkah"> [lebar] [sampel]
import bpy, bmesh, sys, os, time, math, numpy as np
from math import sin, cos, pi, radians as rad
from mathutils import Vector as V, Matrix, Euler, Quaternion, noise
TEX,OUT,MODE,FR=sys.argv[1:5]; W=int(sys.argv[5]) if len(sys.argv)>5 else 720; SPP=int(sys.argv[6]) if len(sys.argv)>6 else 24
FPS=30; CUT=[0,171,356,573,734,882]   # batas adegan (frame)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection; HASIL=MODE!='kerangka'
def ss(a,b,x): x=max(0,min(1,(x-a)/(b-a))); return x*x*(3-2*x)
# ---------- bahan ----------
def bahan(n,c=(.8,.8,.8),r=.5,m=0.,bump=None,emi=None,**k):
    M=bpy.data.materials.new(n); M.diffuse_color=(*c,1); M.use_nodes=True; T=M.node_tree; b=T.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    if emi: b.inputs['Emission Color'].default_value=(*emi[0],1); b.inputs['Emission Strength'].default_value=emi[1]
    if bump:
        tc=T.nodes.new('ShaderNodeTexCoord'); h=None
        for (jenis,sk,kuat) in bump:
            t=T.nodes.new('ShaderNodeTexVoronoi' if jenis=='v' else 'ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sk
            if jenis=='n': t.inputs['Detail'].default_value=5
            T.links.new(tc.outputs['Object'],t.inputs['Vector']); B=T.nodes.new('ShaderNodeBump'); B.inputs['Strength'].default_value=kuat; B.inputs['Distance'].default_value=.02; T.links.new(t.outputs[0],B.inputs['Height'])
            if h: T.links.new(h.outputs[0],B.inputs['Normal'])
            h=B
        T.links.new(h.outputs[0],b.inputs['Normal'])
    return M
kain=bahan('kain',(.80,.785,.75),.88,bump=[('n',5,.55),('n',90,.12)],Sheen_Weight=.25); keras=bahan('keras',(.82,.81,.79),.32,bump=[('n',14,.05)]); visor=bahan('visor',(1.,.60,.17),.035,1.)
merah=bahan('merah',(.75,.05,.025),.8,bump=[('n',60,.15)]); karet=bahan('karet',(.10,.105,.115),.65,bump=[('n',70,.2)]); logam=bahan('logam',(.62,.63,.65),.28,1.,bump=[('n',30,.06)]); biru=bahan('biru',(.012,.07,1.),.5)
foil=bahan('foil',(.80,.80,.79),.24,.9,bump=[('v',5.5,.40),('n',16,.35)]); panel=bahan('panel',(.74,.735,.71),.55,bump=[('n',3,.08),('n',40,.06)]); emas=bahan('emas',(.95,.58,.18),.28,1.,bump=[('v',8,.5)]); jendela=bahan('jendela',(.02,.02,.02),.05,emi=((1.,.72,.38),5.))
gelap=bahan('gelap',(.05,.05,.055),.5)
# ---------- pembuat bentuk ----------
def obj(n,me,mt=None,par=None,loc=(0,0,0),rot=(0,0,0),halus=True):
    o=bpy.data.objects.new(n,me); col.objects.link(o); o.location=loc; o.rotation_euler=rot
    if par: o.parent=par
    if mt: me.materials.append(mt)
    if halus:
        for p in me.polygons: p.use_smooth=True
    return o
def kosong(n,par=None,loc=(0,0,0),rot=(0,0,0)): o=bpy.data.objects.new(n,None); col.objects.link(o); o.location=loc; o.rotation_euler=rot; o.parent=par; return o
def bm2(n,f,*a,**k): b=bmesh.new(); f(b,*a,**k); me=bpy.data.meshes.new(n); b.to_mesh(me); b.free(); return me
def kotak(n,s,mt,par=None,loc=(0,0,0),rot=(0,0,0),bv=.0):
    def f(b): bmesh.ops.create_cube(b,size=1); bmesh.ops.scale(b,vec=s,verts=b.verts); (bmesh.ops.bevel(b,geom=b.edges[:],offset=bv,segments=4 if HASIL else 1,affect='EDGES',profile=.5) if bv else None)
    o=obj(n,bm2(n,f),mt,par,loc,rot,bool(bv)); return o
def tab(n,r,h,mt,par=None,loc=(0,0,0),rot=(0,0,0),r2=None,seg=48,bv=0.):
    def f(b): bmesh.ops.create_cone(b,cap_ends=True,segments=seg if HASIL else 12,radius1=r,radius2=r if r2 is None else r2,depth=h); (bmesh.ops.bevel(b,geom=[e for e in b.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>.8],offset=bv,segments=3,affect='EDGES') if bv and HASIL else None)
    o=obj(n,bm2(n,f),mt,par,loc,rot); 
    if HASIL: m=o.modifiers.new('e','EDGE_SPLIT'); m.split_angle=.7
    return o
def bola(n,s,mt,par=None,loc=(0,0,0),rot=(0,0,0),seg=48):
    def f(b): bmesh.ops.create_uvsphere(b,u_segments=seg if HASIL else 12,v_segments=(seg if HASIL else 12)//2,radius=1); bmesh.ops.scale(b,vec=s,verts=b.verts)
    return obj(n,bm2(n,f),mt,par,loc,rot)
def ruas(n,L,r0,r1,mt,par,lip=0,amp=.012,sd=0,ov=1.):   # ruas lengan/kaki memanjang ke -z, dengan lipatan kain
    if not HASIL: return kotak(n,(r0*1.6,r0*1.6*ov,L),mt,par,(0,0,-L/2))
    nu,nv=56,70; vs=[];fs=[]
    for j in range(nv+1):
        t=j/nv; r=r0+(r1-r0)*t; ends=min(1,t/.07,(1-t)/.07); r*=.80+.20*math.sqrt(max(ends,0)); li=amp*sin(t*lip*2*pi)*(ends) if lip else 0
        for i in range(nu):
            a=i/nu*2*pi; p=V((cos(a)*3,sin(a)*3,t*L*16+sd*7.3)); w=noise.noise(p*.9)*.020+noise.noise(V((cos(a)*2+sd,sin(a)*2,t*L*34)))*.012; w*=min(1,r/.10)**1.6; q=r+(li*(.7+.6*noise.noise(V((a,t*3,sd))))+w*ends); vs.append((cos(a)*q,sin(a)*q*ov,-t*L))
    for j in range(nv):
        for i in range(nu): fs.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i)[::-1])
    fs.append(tuple(range(nu))); fs.append(tuple(range(nv*nu,nv*nu+nu))[::-1]); me=bpy.data.meshes.new(n); me.from_pydata(vs,[],fs); o=obj(n,me,mt,par); return o
def cincin(n,R,r,mt,par,loc=(0,0,0),rot=(0,0,0)):
    if not HASIL: return tab(n,R+r,r*2,mt,par,loc,rot)
    vs=[];fs=[];A,B=48,14
    for i in range(A):
        for j in range(B): a=i/A*2*pi;b=j/B*2*pi; vs.append(((R+r*cos(b))*cos(a),(R+r*cos(b))*sin(a),r*sin(b)))
    for i in range(A):
        for j in range(B): fs.append((i*B+j,((i+1)%A)*B+j,((i+1)%A)*B+(j+1)%B,i*B+(j+1)%B))
    me=bpy.data.meshes.new(n); me.from_pydata(vs,[],fs); return obj(n,me,mt,par,loc,rot)
def kawat(n,pts,r,mt,par=None):
    c=bpy.data.curves.new(n,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=3; s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=4
    for p,q in zip(s.points,pts): p.co=(*q,1)
    o=bpy.data.objects.new(n,c); col.objects.link(o); c.materials.append(mt); o.parent=par; return o
# ---------- astronot (tinggi sekitar 2 m; +z kepala, -y wajah) ----------
A=kosong('astro'); T=kosong('torso',A)
if HASIL:
    t=kotak('dada',(.56,.40,.56),keras,T,(0,0,.02),bv=.13); ruas('pinggang',.34,.235,.215,kain,kosong('pg',T,(0,0,-.16)),5,.012,3,.82); ruas('panggul',.20,.225,.20,kain,kosong('pp',T,(0,0,-.40)),1,.01,5,.80)
else: kotak('dada',(.50,.36,.95),keras,T,(0,0,-.16))
kotak('dcm',(.34,.15,.24),keras,T,(0,-.235,-.02),bv=.025)
if HASIL:
    for i in range(4): tab(f'kn{i}',.018,.03,merah if i==0 else gelap,T,(-.11+i*.073,-.318,.03),(pi/2,0,0),bv=.004)
    kotak('lyr',(.17,.01,.055),gelap,T,(0,-.313,-.055),bv=.004); kotak('logo_l',(.085,.008,.085),keras,T,(.17,-.205,.17),(0,0,.1),.008); kotak('logo_p',(.03,.012,.03),biru,T,(.185,-.208,.187),(0,0,.1))
    cincin('gelang_pg',.218,.016,logam,T,(0,0,-.40)); bpy.data.objects['gelang_pg'].scale=(1,.82,1)
kotak('ransel',(.52,.27,.76),keras,T,(0,.31,.10),bv=.05); kotak('ransel2',(.40,.10,.24),panel,T,(0,.47,-.08),bv=.02)
if HASIL:
    for sx in(-1,1): kawat(f'selang{sx}',[(sx*.19,.20,-.2),(sx*.30,.02,-.22),(sx*.25,-.20,-.13),(sx*.14,-.26,-.05)],.017,gelap if sx<0 else logam,T)
    cincin('leher',.185,.024,logam,T,(0,-.02,.315))
K=kosong('kepala',T,(0,-.02,.30)); bola('helm',(.205,.215,.215),keras,K,(0,.012,.185),seg=64)
if HASIL:
    # visor emas: potongan bola di depan
    def fv(b):
        bmesh.ops.create_uvsphere(b,u_segments=96,v_segments=64,radius=1); [b.verts.remove(v) for v in [v for v in b.verts if v.co.y>-.30 or abs(v.co.z)>.74]]; bmesh.ops.scale(b,vec=(.212,.232,.215),verts=b.verts)
    v=obj('visor',bm2('visor',fv),visor,K,(0,.004,.185)); 
    for z,r in((.159,.150),(-.159,.150)): pass
    kotak('lampuL',(.05,.10,.055),keras,K,(-.215,-.05,.27),bv=.012); kotak('lampuR',(.05,.10,.055),keras,K,(.215,-.05,.27),bv=.012)
    lk=bahan('lampuk',(1,1,1),.2,emi=((1,.95,.85),14.)); tab('lkL',.017,.006,lk,K,(-.215,-.102,.27),(pi/2,0,0)); tab('lkR',.017,.006,lk,K,(.215,-.102,.27),(pi/2,0,0))
else: kotak('visor',(.30,.06,.22),emas,K,(0,-.2,.185))
J={}
def tangan(s):
    b=J['bahu'+s]=kosong('bahu'+s,T,(.27*(1 if s=='L' else -1),0,.17)); sg=1 if s=='L' else -1; ruas('la'+s,.33,.118,.098,kain,b,5,.011,1+sg); bola('bb'+s,(.128,.128,.128),kain,b,(0,0,0))
    if HASIL: cincin('gb'+s,.118,.02,logam,b,(0,0,-.03)); cincin('st'+s,.109,.013,merah,b,(0,0,-.19))
    e=J['siku'+s]=kosong('siku'+s,b,(0,0,-.32)); bola('bs'+s,(.098,.098,.098),kain,e); ruas('lb'+s,.29,.098,.076,kain,e,4,.010,3+sg)
    h=J['tgn'+s]=kosong('tgn'+s,e,(0,0,-.30))
    if HASIL:
        cincin('gt'+s,.078,.014,logam,h,(0,0,.005)); bola('tp'+s,(.056,.040,.068),kain,h,(0,0,-.065))
        for i in range(4):
            j=J[f'jr{i}'+s]=kosong(f'jr{i}'+s,h,((-.039+i*.026),0,-.115)); ruas(f'r1{i}'+s,.050,.0185,.017,kain,j,0,0,i); k2=J[f'jk{i}'+s]=kosong(f'jk{i}'+s,j,(0,0,-.045)); ruas(f'r2{i}'+s,.048,.0175,.0145,karet,k2,0,0,i+4)
        j=J['jp'+s]=kosong('jp'+s,h,(-.045*sg,-.01,-.05),(0,rad(38)*sg,0)); ruas('jpm'+s,.075,.021,.016,karet,j,0,0,9)
    else: kotak('tp'+s,(.10,.06,.16),karet,h,(0,0,-.08))
def kaki(s):
    sg=1 if s=='L' else -1; b=J['pha'+s]=kosong('pha'+s,T,(.115*sg,0,-.52)); ruas('ka'+s,.44,.142,.112,kain,b,5,.013,11+sg); bola('bp'+s,(.142,.142,.13),kain,b,(0,0,0))
    if HASIL: cincin('sk'+s,.128,.014,merah,b,(0,0,-.24))
    l=J['lut'+s]=kosong('lut'+s,b,(0,0,-.43)); bola('bl'+s,(.113,.115,.11),kain,l); ruas('kb'+s,.42,.113,.088,kain,l,5,.012,15+sg)
    f=J['tlp'+s]=kosong('tlp'+s,l,(0,0,-.43)); 
    if HASIL: cincin('gk'+s,.092,.014,logam,f,(0,0,.02))
    kotak('sp'+s,(.135,.30,.13),kain if HASIL else karet,f,(0,-.055,-.055),bv=.05); kotak('sol'+s,(.142,.315,.035),karet,f,(0,-.058,-.125),bv=.012)
for s in'LR': tangan(s); kaki(s)
# tali pengaman yang putus
tali=kawat('tali',[(.2,-.18,-.38)]+[(.2+.09*i,-.24-.12*sin(i*.9),-.40-.10*i+.10*sin(i*1.7)) for i in range(1,13)],.011,merah,T)
# ---------- stasiun ----------
ST=kosong('stasiun'); R0=1.55
tab('modul',R0,7,foil if HASIL else panel,ST,(-3.9,0,0),(0,pi/2,0),seg=96)
tab('ujung',R0,.75,panel,ST,(-.03,0,0),(0,pi/2,0),r2=.95,seg=96); tab('pintu',.80,.22,logam,ST,(.42,0,0),(0,pi/2,0),bv=.04); tab('pintu2',.62,.06,gelap,ST,(.55,0,0),(0,pi/2,0),bv=.02)
for x in(-7.2,-5.4,-3.6,-1.8,-.42): (cincin if HASIL else (lambda n,R,r,m,p,l,o: tab(n,R+r,r*2,m,p,l,o)))(f'rg{x}',R0+.015,.05,logam,ST,(x,0,0),(0,pi/2,0))
if HASIL:
    rng=np.random.default_rng(4)
    for i in range(34):
        a=rng.uniform(0,2*pi); x=rng.uniform(-7,-.7); s=rng.uniform(.15,.6); o=kotak(f'pl{i}',(s,rng.uniform(.15,.5),.05),panel if i%4 else gelap,ST,(x,(R0+.02)*sin(a),(R0+.02)*cos(a)),(-a,0,0),.012)
    for i,a in enumerate((-.9,-1.6,-2.3,.4,1.2)): kawat(f'kb{i}',[(-7+j*.75,(R0+.05+.02*sin(j*2.1+i))*sin(a+.04*sin(j+i)),(R0+.05)*cos(a+.04*sin(j+i))) for j in range(9)],.022,gelap if i%2 else logam,ST)
    for i,(x,z) in enumerate(((-2.7,.35),(-4.5,.35),(-4.5,-.6))): tab(f'jd{i}',.24,.10,logam,ST,(x,-math.sqrt(R0**2-z*z)-.0,z),(pi/2-math.asin(z/R0),0,0),bv=.02); tab(f'jk{i}',.17,.12,jendela,ST,(x,-math.sqrt(R0**2-z*z)-.0,z),(pi/2-math.asin(z/R0),0,0))
# pegangan
def rel(n,a,b,arah): a,b,arah=V(a),V(b),V(arah)*.13; kawat(n,[a,a+arah*.9,a+arah+(b-a)*.04,b+arah-(b-a)*.04,b+arah*.9,b],.021,emas if HASIL else logam,ST)
rel('rel1',(-1.35,-1.48,.42),(-.45,-1.48,.42),(0,-1,.25)); rel('rel2',(-3.4,-1.48,-.42),(-2.2,-1.48,-.42),(0,-1,-.25)); rel('rel3',(-1.6,-1.0,1.18),(-.5,-1.0,1.18),(0,-.65,.75))
# rangka + panel surya
kotak('rangka',(.5,.5,9),logam if HASIL else panel,ST,(-4.6,.9,4.6)) if not HASIL else None
if HASIL:
    for sx in(-1,1):
        for sy in(-1,1): tab(f'rk{sx}{sy}',.035,9,logam,ST,(-4.6+sx*.25,.9+sy*.25,4.6),seg=12)
    for i in range(18):
        for k,(dx,dy) in enumerate(((1,0),(0,1))): tab(f'rd{i}{k}',.018,.72,logam,ST,(-4.6+(.25 if dy else 0),.9+(.25 if dx else 0),.35+i*.5),((pi/4*(-1)**i,0,0) if dy else (0,pi/4*(-1)**i,0)),seg=8)
sel=bahan('sel',(.02,.035,.16),.22,.55)
if HASIL:
    T2=sel.node_tree; b=T2.nodes['Principled BSDF']; tc=T2.nodes.new('ShaderNodeTexCoord'); br=T2.nodes.new('ShaderNodeTexBrick'); br.offset=0; br.inputs['Color1'].default_value=(.012,.028,.17,1); br.inputs['Color2'].default_value=(.02,.045,.24,1); br.inputs['Mortar'].default_value=(.75,.52,.24,1); br.inputs['Scale'].default_value=1.; br.inputs['Mortar Size'].default_value=.012; br.inputs['Brick Width'].default_value=.24; br.inputs['Row Height'].default_value=.24; T2.links.new(tc.outputs['Object'],br.inputs['Vector']); T2.links.new(br.outputs['Color'],b.inputs['Base Color'])
for i,(sx,z) in enumerate(((1,8.4),(-1,8.4),(1,5.9),(-1,5.9))): kotak(f'surya{i}',(8.6,2.1,.04),sel,ST,(-4.6+sx*4.9,.9,z),(rad(24),0,0)); tab(f'tg{i}',.05,9.2,logam,ST,(-4.6+sx*4.6,.9,z-.04),(0,pi/2,0),seg=12)
# ---------- Bumi ----------
RE=900.; ALT=430.; la,lo=rad(-1.5),rad(116); bumi=kosong('bumi',None,(0,0,-(RE+ALT)))
z=V((cos(la)*cos(lo),cos(la)*sin(lo),sin(la))); utara=V((-sin(la)*cos(lo),-sin(la)*sin(lo),cos(la))); timur=utara.cross(z); QB=Matrix((timur,utara,z)).to_4x4(); bumi.rotation_mode='QUATERNION'; QB0=QB.to_quaternion(); bumi.rotation_quaternion=QB0
def bolabumi(n,R,mt,nu=256,nv=128):
    if not HASIL: nu,nv=48,24
    vs=[];uv=[];fs=[]
    for j in range(nv+1):
        for i in range(nu+1): t=(j/nv-.5)*pi; g=(i/nu-.5)*2*pi; vs.append((R*cos(t)*cos(g),R*cos(t)*sin(g),R*sin(t))); uv.append((i/nu,j/nv))
    for j in range(nv):
        for i in range(nu): a=j*(nu+1)+i; fs.append((a,a+1,a+nu+2,a+nu+1))
    me=bpy.data.meshes.new(n); me.from_pydata(vs,[],fs); u=me.uv_layers.new(); 
    for l in me.loops: u.data[l.index].uv=uv[l.vertex_index]
    o=obj(n,me,mt,bumi); return o
def gambar(T,f,warna=True): n=T.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(os.path.join(TEX,f)); n.interpolation='Cubic'; (setattr(n.image.colorspace_settings,'name','Non-Color') if not warna else None); return n
def simpul(T,j,*lk,**v):
    n=T.nodes.new(j)
    for a,b in v.items(): setattr(n,a,b)
    for i,x in enumerate(lk):
        if x is None: continue
        if hasattr(x,'default_value') or hasattr(x,'links'): T.links.new(x,n.inputs[i])
        else: n.inputs[i].default_value=x
    return n
if HASIL:
    mb=bahan('mbumi',r=.8); Tb=mb.node_tree; P=Tb.nodes['Principled BSDF']; w=gambar(Tb,'earth-blue-marble.jpg'); hs=simpul(Tb,'ShaderNodeHueSaturation',None,1.12,1.25,None,w.outputs[0]); Tb.links.new(hs.outputs[0],P.inputs['Base Color'])
    la_=gambar(Tb,'earth-water.png',False); mr=simpul(Tb,'ShaderNodeMapRange',la_.outputs[0],0.,1.,.85,.34); Tb.links.new(mr.outputs[0],P.inputs['Roughness']); tp=gambar(Tb,'earth-topology.png',False); bp=simpul(Tb,'ShaderNodeBump',None); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=6.; Tb.links.new(tp.outputs[0],bp.inputs['Height']); Tb.links.new(bp.outputs[0],P.inputs['Normal'])
    bolabumi('permukaan',RE,mb)
    ma=bahan('mawan',(.95,.96,.98),.95); Ta=ma.node_tree; P=Ta.nodes['Principled BSDF']; w=gambar(Ta,'clouds.png'); tc=Ta.nodes.new('ShaderNodeTexCoord'); no=simpul(Ta,'ShaderNodeTexNoise',tc.outputs['Object']); no.inputs['Scale'].default_value=.045; no.inputs['Detail'].default_value=9; no.inputs['Roughness'].default_value=.62
    k=simpul(Ta,'ShaderNodeMapRange',no.outputs[0],.30,.68,.25,1.35); mu=simpul(Ta,'ShaderNodeMath',w.outputs['Alpha'],k.outputs[0],operation='MULTIPLY'); mu2=simpul(Ta,'ShaderNodeMath',mu.outputs[0],1.12,operation='MULTIPLY',use_clamp=True); Ta.links.new(mu2.outputs[0],P.inputs['Alpha']); o=bolabumi('awan',RE*1.004,ma)
    # atmosfer: pinggiran biru yang mengikuti arah matahari
    mt=bpy.data.materials.new('atm'); mt.use_nodes=True; Tt=mt.node_tree; Tt.nodes.clear(); ou=Tt.nodes.new('ShaderNodeOutputMaterial'); tr=Tt.nodes.new('ShaderNodeBsdfTransparent'); em=Tt.nodes.new('ShaderNodeEmission'); ad=Tt.nodes.new('ShaderNodeAddShader'); ge=Tt.nodes.new('ShaderNodeNewGeometry')
    d1=simpul(Tt,'ShaderNodeVectorMath',ge.outputs['Normal'],ge.outputs['Incoming'],operation='DOT_PRODUCT'); ab=simpul(Tt,'ShaderNodeMath',d1.outputs['Value'],operation='ABSOLUTE'); mp=simpul(Tt,'ShaderNodeMapRange',ab.outputs[0],.0,.36,0.,1.); rp=Tt.nodes.new('ShaderNodeValToRGB'); Tt.links.new(mp.outputs[0],rp.inputs[0]); e=rp.color_ramp.elements; e[0].position=0; e[0].color=(0,0,0,1); e[1].position=1; e[1].color=(.01,.025,.05,1)
    for ps,c in((.22,(.03,.12,.42,1)),(.48,(.16,.42,.95,1)),(.62,(.20,.42,.80,1)),(.80,(.06,.14,.28,1))): x=e.new(ps); x.color=c
    SUNV=simpul(Tt,'ShaderNodeCombineXYZ',0.,0.,1.); d2=simpul(Tt,'ShaderNodeVectorMath',ge.outputs['Normal'],SUNV.outputs[0],operation='DOT_PRODUCT'); lit=simpul(Tt,'ShaderNodeMapRange',d2.outputs['Value'],-.18,.35,0.,1.); st=simpul(Tt,'ShaderNodeMath',lit.outputs[0],2.6,operation='MULTIPLY'); Tt.links.new(rp.outputs[0],em.inputs[0]); Tt.links.new(st.outputs[0],em.inputs[1]); Tt.links.new(tr.outputs[0],ad.inputs[0]); Tt.links.new(em.outputs[0],ad.inputs[1]); Tt.links.new(ad.outputs[0],ou.inputs[0]); at=bolabumi('atmosfer',RE*1.028,mt); at.visible_shadow=False; at.visible_diffuse=False; o.visible_diffuse=False; o.visible_shadow=False
else:
    lt=bahan('laut',(.16,.22,.30)); dr=bahan('darat',(.30,.27,.22)); o=bolabumi('permukaan',RE,lt); o.data.materials.append(dr); im=bpy.data.images.load(TEX+'/earth-water.png'); px=np.array(im.pixels[:]).reshape(im.size[1],im.size[0],-1)[...,0]
    nu,nv=192,96; bpy.data.objects.remove(o); 
    vs=[];fs=[];mi=[]
    for j in range(nv+1):
        for i in range(nu): t=(j/nv-.5)*pi; g=(i/nu-.5)*2*pi; vs.append((RE*cos(t)*cos(g),RE*cos(t)*sin(g),RE*sin(t)))
    for j in range(nv):
        for i in range(nu): fs.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i)); mi.append(int(px[int((j+.5)/nv*px.shape[0]),int((i+.5)/nu*px.shape[1])]<.5))
    me=bpy.data.meshes.new('bk'); me.from_pydata(vs,[],fs); me.materials.append(lt); me.materials.append(dr); [setattr(p,'material_index',m) for p,m in zip(me.polygons,mi)]; o=bpy.data.objects.new('bk',me); col.objects.link(o); o.parent=bumi
# ---------- cahaya, kamera ----------
su=bpy.data.lights.new('surya','SUN'); su.energy=5.2; su.angle=rad(.6); su.color=(1,.955,.89); SU=bpy.data.objects.new('surya',su); col.objects.link(SU)
fi=bpy.data.lights.new('isi','SUN'); fi.energy=.42; fi.angle=rad(120); fi.color=(.45,.66,1.); FI=bpy.data.objects.new('isi',fi); col.objects.link(FI); FI.rotation_euler=(pi,0,0); 
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; Tw=wd.node_tree; bg=Tw.nodes['Background']
if HASIL:
    tc=Tw.nodes.new('ShaderNodeTexCoord'); vo=simpul(Tw,'ShaderNodeTexVoronoi',tc.outputs['Generated']); vo.inputs['Scale'].default_value=190; r=simpul(Tw,'ShaderNodeMapRange',vo.outputs['Distance'],.0,.055,1.,0.); wn=simpul(Tw,'ShaderNodeSeparateColor',vo.outputs['Color']); pw=simpul(Tw,'ShaderNodeMath',wn.outputs[0],7.,operation='POWER'); m=simpul(Tw,'ShaderNodeMath',r.outputs[0],pw.outputs[0],operation='MULTIPLY'); Tw.links.new(m.outputs[0],bg.inputs[1]); bg.inputs[0].default_value=(.9,.95,1,1)
cd=bpy.data.cameras.new('kam'); CAM=bpy.data.objects.new('kam',cd); col.objects.link(CAM); sc.camera=CAM; cd.clip_end=6000; cd.clip_start=.05; cd.sensor_width=36
def lihat(p,t,rol=0): d=(V(t)-V(p)); CAM.location=p; CAM.rotation_mode='QUATERNION'; CAM.rotation_quaternion=d.to_track_quat('-Z','Y')@Quaternion((0,0,1),rol)
def matahari(d):
    d=V(d).normalized(); SU.rotation_mode='QUATERNION'; SU.rotation_quaternion=d.to_track_quat('Z','Y')
    if HASIL: SUNV.inputs[0].default_value,SUNV.inputs[1].default_value,SUNV.inputs[2].default_value=d
def sd(n,x=0,y=0,z=0):
    if n in J: J[n].rotation_euler=(rad(x),rad(y),rad(z))
def jari(s,k,t=0):
    for i in range(4): sd(f'jr{i}{s}',k*(58+4*i)+sin(t*1.7+i)*4); sd(f'jk{i}{s}',k*70)
def lp(a,b,k): return a+(b-a)*k
def tinggi(a): bumi.location=(0,0,-(RE+a))
def goyang(t,a): return V((noise.noise(V((t*.9,1.3,0)))+.4*noise.noise(V((t*3.1,7,0))),noise.noise(V((t*.9,4.1,2)))+.4*noise.noise(V((t*3.1,2,5))),noise.noise(V((t*.9,9.7,4)))+.4*noise.noise(V((t*3.1,5,1)))))*a
def akar(o):
    while o.parent: o=o.parent
    return o
STAS=[o for o in bpy.data.objects if akar(o)==ST]
BAGIAN=sorted([o for o in bpy.data.objects if o.type in('MESH','CURVE') and akar(o)==A],key=lambda o:('dada' not in o.name,'helm' not in o.name))
# ---------- koreografi ----------
def pose(t,w,bx,by,sk,jr,ph,lu):       # melayang: lengan dan kaki berayun pelan
    for a in'LR': q=1 if a=='L' else -1; sd('bahu'+a,bx+12*sin(w*t+q),-q*(by+9*sin(w*.85*t+q))); sd('siku'+a,sk-12*sin(w*.95*t+q)); jari(a,jr+.1*sin(t+q),t); sd('pha'+a,ph+q*13*sin(w*.9*t),-q*11); sd('lut'+a,lu+q*12*sin(w*.9*t+1)); sd('tlp'+a,20)
def atur(f):
    t=f/FPS; g=goyang(t,1); bumi.rotation_quaternion=Quaternion((1,0,0),rad(-.10*t))@Quaternion((0,1,0),rad(.12*t))@QB0; A.rotation_mode='XYZ'; cd.dof.use_dof=False; fi.energy=.42
    for o in STAS: o.hide_render=f>=CUT[4]
    if f<CUT[1]:                                   # 1. menggantung, lalu lepas
        s=t; lp_=2.55; L=max(0,s-lp_); k=ss(lp_-.12,lp_+.25,s); tinggi(120)
        A.location=V((.62,-1.86,.22))+V((.50*L+.06*L*L,-.40*L-.03*L*L,-.30*L-.10*L*L))+goyang(t,.02)
        A.rotation_euler=(rad(-6+5*sin(s*1.5)-24*L),rad(-82+4*sin(s*1.9)+20*L),rad(8+4*sin(s*1.2)+16*L))
        sd('bahuR',-166+5*sin(s*1.9)+46*ss(0,1.3,L),lp(8,28,k),0); sd('sikuR',-lp(10,34,k),0,0); jari('R',lp(1.05,.12,k),t)
        r=ss(.7,2.3,s)*(1-k); sd('bahuL',lp(-35,-150,r)+14*sin(s*4.2)-38*k,lp(-38,-12,r)-24*k,0); sd('sikuL',-lp(55,18,r)-14*sin(s*3.3+1)); jari('L',.25+.3*sin(s*3)**2,t)
        sd('phaL',-24+20*sin(s*2.6)); sd('lutL',42+22*sin(s*2.6+1)); sd('phaR',-6-20*sin(s*2.6+.5)); sd('lutR',34-18*sin(s*2.6+1.4)); sd('tlpL',18); sd('tlpR',22); K.rotation_euler=(rad(lp(26,4,k)),0,rad(lp(24,-14,ss(1.2,2.4,s))+6*sin(s*1.7)))
        z=ss(0,5.5,s); lihat(V((1.9+.6*z,-5.3-1.1*z,1.75+.25*z))+g*.035,V((.42+.85*z,-1.80,-.12-.42*z))+g*.02,rad(-5+3*g.x)); cd.lens=35; matahari((.62,-.62,.50))
    elif f<CUT[2]:                                 # 2. jatuh menjauh, Indonesia di bawah
        s=t-CUT[1]/FPS; tinggi(430); A.location=V((.9+.10*s,-2.2-.15*s,-1.75-.46*s-.045*s*s)); A.rotation_euler=(rad(-62-26*s),rad(24*sin(s*.7)),rad(20+30*s))
        for a in'LR': q=1 if a=='L' else -1; sd('bahu'+a,-70+26*sin(s*2.7+q),-q*(62+12*sin(s*2.2+q))); sd('siku'+a,-34-16*sin(s*3+q)); jari(a,.25,t); sd('pha'+a,-28+q*20*sin(s*2.4),-q*14); sd('lut'+a,46+q*18*sin(s*2.4+1)); sd('tlp'+a,20)
        K.rotation_euler=(rad(-8),0,rad(10*sin(s))); lihat(V((1.9-.10*s,-3.5+.04*s,1.7-.22*s))+g*.05,V(A.location)*.86+V((.0,.12,-.35))+g*.03,rad(10-4*s)); cd.lens=27; matahari((.75,-.35,.62))
    elif f<CUT[3]:                                 # 3. dekat: Bumi terpantul di visor
        s=t-CUT[2]/FPS; tinggi(75); A.location=(60,-40,0); A.rotation_euler=(rad(10-2*s),rad(-12+4*s),rad(-22+6.5*s)); K.rotation_euler=(rad(10+3*sin(s)),0,rad(6*sin(s*.8))); pose(s,1.3,-50,38,-62,.35,-30,40)
        z=ss(0,7.2,s); lihat(V((60.75-.62*z,-42.25+.42*z,.86-.10*z))+g*.018,V((59.98,-40,.27+.12*z))+g*.012,rad(6-9*z)); cd.lens=34; matahari((.55,-.55,.50)); cd.dof.use_dof=HASIL and MODE!='bahan'; cd.dof.focus_distance=2.05-.42*z; cd.dof.aperture_fstop=5.6
    elif f<CUT[4]:                                 # 4. mengitari badan, stasiun di belakang
        s=t-CUT[3]/FPS; tinggi(120); A.location=(3.2,-5.4,.1); A.rotation_euler=(rad(-10+5*s),rad(14-5*s),rad(24-4*s)); K.rotation_euler=(rad(6),0,rad(12*sin(s*.8))); pose(s,1.1,-46,52,-40,.3,-26,42)
        z=ss(-.6,7,s); q=rad(-58+44*z); lihat(V((3.2,-5.4,.0))+V((3.9*sin(-q),-3.9*cos(q),1.05-.2*z))+g*.03,V((2.95,-5.4,-.18))+g*.02,rad(4-6*z)); cd.lens=36; matahari((-.30,-.55,.72))
    else:                                          # 5. meluncur ke arah kamera, matahari terbit
        s=t-CUT[4]/FPS; tinggi(110); A.location=(-40,-60,0); A.rotation_euler=(rad(38+3*sin(s)),rad(8*sin(s*.8)),rad(-14+6*s)); K.rotation_euler=(rad(-28+4*sin(s*1.1)),0,rad(5*sin(s))); pose(s,1.2,-14,80,-16,.12,-40,62); fi.energy=1.5
        z=ss(0,5,s); lihat(V((-39.3-.5*z,-63.3+.35*z,.95-.05*z))+g*.03,V((-39.95,-60,-.02+.1*z))+g*.02,rad(-5+7*z)); cd.lens=33; matahari((-.62,-.62,lp(.34,.52,z)))
    if MODE=='kerangka':                           # adegan 3: model hilang, disusun satu per satu, lalu mulai bergerak
        dlm=CUT[2]<=f<CUT[3] and t>13.55
        for i,o in enumerate(BAGIAN): m=1. if not dlm else max(1-ss(13.55,13.8,t),ss(0,.26,t-15.75-i*1.35/len(BAGIAN))); o.hide_render=m<=.01; o.delta_scale=(m,m,m)
        if dlm and t>13.8:
            m=ss(17.35,18.1,t)
            for o in [*J.values(),K]: o.rotation_euler=[a*m for a in o.rotation_euler]
# ---------- render ----------
sc.render.resolution_x=W; sc.render.resolution_y=round(W*890/1080/2)*2 if HASIL else round(W*900/1080/2)*2; sc.render.fps=FPS; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95
if MODE=='bahan':                                  # geometri akhir + warna bahan, tanpa cahaya
    sc.render.engine='BLENDER_WORKBENCH'; h=sc.display.shading; h.light='FLAT'; h.color_type='TEXTURE'; h.show_cavity=True; h.cavity_type='BOTH'; h.background_type='VIEWPORT'; h.background_color=(.012,.013,.016); sc.display.render_aa='8'; sc.view_settings.view_transform='Standard'; [bpy.data.objects.remove(bpy.data.objects[n]) for n in('awan','atmosfer')]
elif HASIL:
    su.use_shadow=MODE!='cahaya'; fi.use_shadow=MODE!='cahaya'; sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.denoising_quality='FAST'; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=3; c.diffuse_bounces=1; c.glossy_bounces=2; c.transparent_max_bounces=6; c.caustics_reflective=False; c.sample_clamp_indirect=4; sc.render.use_persistent_data=True
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.15; sc.render.use_motion_blur=False
else:
    sc.render.engine='BLENDER_WORKBENCH'; h=sc.display.shading; h.light='STUDIO'; h.color_type='MATERIAL'; h.show_shadows=False; h.show_cavity=True; h.cavity_type='BOTH'; h.background_type='VIEWPORT'; h.background_color=(.33,.37,.42); h.show_object_outline=True; h.object_outline_color=(.05,.05,.06); sc.display.render_aa='8'; sc.view_settings.view_transform='Standard'
    sc.render.film_transparent=False; wd.color=(.33,.37,.42)
os.makedirs(OUT,exist_ok=True); F=range(*map(int,FR.split(':'))) if ':' in FR else list(map(int,FR.split(',')))
for f in F:
    p=f'{OUT}/{f:05d}.jpg'
    if os.path.exists(p): continue
    t=time.time(); atur(f); sc.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t,2),flush=True)
