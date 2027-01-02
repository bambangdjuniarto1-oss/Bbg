# dipakai lewat adegan.py: sawah terasering, tumbuhan, gunung
def halus2(h,w,sk,seed): q=gaussian_filter(np.random.default_rng(seed).standard_normal((h,w)),sk,mode='wrap'); return q/q.std()
RG=.25; GX=np.arange(-74,74+RG,RG); GY=np.arange(-112,104+RG,RG); XX,YY=np.meshgrid(GX,GY); NO=halus2(len(GY),len(GX),34,3)*.9+halus2(len(GY),len(GX),12,4)*.10
def jarak(x,y): ax=np.maximum(np.abs(x)-21,0); d1=np.maximum(-31.5-y,0); d2=np.maximum(y-33.6,0); return np.hypot(ax,np.hypot(d1,d2*1.35))
DJ=jarak(XX,YY); LB=6.6; q_=DJ/LB+NO*.55*np.clip(DJ/9,0,1); LV=np.where(DJ>0,np.floor(np.maximum(q_,0))+1,0); FR=q_-np.floor(q_); TG=.56
Z0=np.where(LV>0,-.36-TG*LV,-.36); LV=np.minimum(LV,15); GR=np.hypot(*np.gradient(q_,RG)); sw=LV>0
pem=(FR>1-.42*np.clip(GR,.06,.5))&sw   # pematang di bibir teras
SK=np.floor((XX*(np.abs(YY+1)>30)+YY*(np.abs(YY+1)<=30))/15+LV*.37+.35*NO).astype(int); sk2=np.zeros_like(pem); sk2[:,1:]|=SK[:,1:]!=SK[:,:-1]; sk2[1:]|=SK[1:]!=SK[:-1]; import scipy.ndimage as nd; pem|=nd.binary_dilation(sk2&sw,iterations=1)
g_=np.clip(GR,.06,.5); GRh=gaussian_filter(g_,2); dl=.34*GRh; rp=np.clip((FR-(1-dl))/dl,0,1); rp=rp*rp*(3-2*rp); lip=np.exp(-((FR-(1-dl-.24*GRh))/(.17*GRh))**2)
H1=np.where(sw,-.36-TG*(np.minimum(LV-0.,15)+np.where(LV<15,rp,0)),-.36); H1=np.where((~sw),H1-TG*np.clip(DJ,0,1)*0,H1); H1=H1+np.where(sw,.17*lip*(1-rp),0); k2=gaussian_filter((sk2&sw).astype('f4'),1.)*2.2; H1=np.maximum(H1,np.where(sw&(rp<.02),Z0+.17*np.clip(k2,0,1),-99)); H1=H1+np.where(sw,0,.02*halus2(*XX.shape,5,9)); H1=gaussian_filter(H1,.7); TEB=np.hypot(*np.gradient(H1,RG))>.28
JN=((LV.astype(int)*7919+SK*104729)%97)/97.; JN=np.where((YY<-31)&(np.abs(XX+4)<17),JN*.62,JN); JN=np.where((YY>34),np.clip(JN*.85+.15,0,1),JN); JEN=np.where(~sw,-1,np.where(JN<.34,0,np.where(JN<.54,1,np.where(JN<.88,2,3))))   # 0 cermin air, 1 bibit, 2 hijau, 3 menguning
dalamrumah=(np.abs(XX)<9.3)&(YY>-20.6)&(YY<33)
def tinggi(x,y): return map_coordinates(H1,[(np.asarray(y)-GY[0])/RG,(np.asarray(x)-GX[0])/RG],order=1,mode='nearest')
def kisi(X,Y,Z,mats,mi=None,buang=None,sku=1.):
    h,w=X.shape; i=(np.arange(h-1)[:,None]*w+np.arange(w-1)).ravel(); F=np.c_[i,i+1,i+w+1,i+w]; 
    if buang is not None: k=~buang[:-1,:-1].ravel(); F=F[k]; mi=mi[:-1,:-1].ravel()[k] if mi is not None else None
    elif mi is not None: mi=mi[:-1,:-1].ravel()
    V=np.c_[X.ravel(),Y.ravel(),Z.ravel()]; used=np.zeros(len(V),bool); used[F.ravel()]=1; mp=np.cumsum(used)-1; uv=V[F.ravel()][:,:2]; return mesh('kisi',V[used],mp[F].ravel(),np.full(len(F),4),uv,mats,mi,smooth=np.ones(len(F),bool))
kolamlub=(np.abs(XX)<9.4)&(YY>-19.9)&(YY<33)
kisi(XX,YY,H1,[LUMPUR,RUMPUT],np.where(sw&~pem&~TEB&(rp<.02)&(JEN<2),0,1),kolamlub)
ge=sw&~pem&(rp<.02)&(JEN<2); _,ix=nd.distance_transform_edt(~ge,return_indices=True); ZA=Z0[ix[0],ix[1]]+.065; air=(nd.distance_transform_edt(~ge)<3.2)&(ge|(H1>ZA-.05)); kisi(XX,YY,ZA,[AIRS],None,~air)
# ---- luar
R_=np.r_[np.linspace(60,160,26)[:-1],np.geomspace(160,9000,70)]; A_=np.linspace(0,2*np.pi,385); AA,RR=np.meshgrid(A_,R_); XF,YF=RR*np.sin(AA),RR*np.cos(AA); nf=lambda sk,s: (lambda g: map_coordinates(g,[(YF/sk)%256,(XF/sk)%256],order=1,mode='wrap'))(halus2(256,256,3,s))
ZF=-10.5+nf(40,1)*1.1*np.clip((RR-120)/200,0,1)+np.clip((RR-350)/1500,0,1)**1.3*(42+38*nf(130,2)); ZF=np.maximum(ZF,np.where(RR>300,-12,-99))
def gunung(cx,cy,H,L,s):
    d=np.hypot(XF-cx,YF-cy); a=np.arctan2(YF-cy,XF-cx); r=np.random.default_rng(s); g=sum(np.sin(a*k+r.uniform(0,6.3)+np.log1p(d/300)*r.uniform(-1,1))*(1/k**.6) for k in(5,9,14,23,31,47,61)); h=H*np.exp(-np.maximum(d-130,0)/L)*(1+.045*g*np.clip(d/1400,0,1)*np.exp(-d/5200)*2.2); return h
XF0,YF0=XF,YF
ZF=ZF+(gunung(-1900,-5600,1780,1500,1)+gunung(1500,-7400,1350,1300,5)+gunung(-1500,5600,2250,1500,8))*(lambda u:u*u*(3-2*u))(np.clip((RR-1500)/2600,0,1))
di=(np.abs(XF)<73.5)&(YF>-111.5)&(YF<103.5); ZF=np.where(di,-30,ZF)
HUTAN=(lambda m:(m.t.links.new(m.n('BsdfDiffuse',Color=m.mix(m.n('TexNoise',Vector=m.n('NewGeometry').outputs['Position'],Scale=.018,Detail=8.).outputs[0],(.016,.034,.014),(.060,.095,.032)) if K>=2 and not VOL else ((0,0,0,1) if VOL else (.28,.58,.28,1) if K<=1 else (.05,.085,.025,1))).outputs[0],m.o.inputs[0]),m.m)[1])(M('hutan')); kisi(XF,YF,ZF,[HUTAN],None,di&(np.abs(XF)<70)&(np.abs(YF+4)<100))
# ================= tumbuhan
def proto(nm,bag):   # bag: [(V,F,uv|None,mat)]
    V=[];I=[];N=[];U=[];MI=[];n=0;ms=[]
    for v,f,u,m in bag:
        v=np.asarray(v,float); f=np.asarray(f); V.append(v); I.append((f+n).ravel()); N.append(np.full(len(f),f.shape[1])); U.append((np.asarray(u) if u is not None else v[:,:2])[f].reshape(-1,2)); ms.append(m); MI.append(np.full(len(f),len(ms)-1)); n+=len(v)
    ob=mesh(nm,np.concatenate(V),np.concatenate(I),np.concatenate(N),np.concatenate(U),ms,np.concatenate(MI),smooth=np.ones(sum(map(len,N)),bool),link=False); return ob
def sebar(nm,ob,P,rot,sk):   # instansi lewat geometry nodes
    P=np.asarray(P,'f4'); 
    if len(P)==0: return
    me=bpy.data.meshes.new(nm); me.vertices.add(len(P)); me.vertices.foreach_set('co',P.ravel()); a=me.attributes.new('rot','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.asarray(rot,'f4').ravel()); b=me.attributes.new('sk','FLOAT','POINT'); b.data.foreach_set('value',np.asarray(sk,'f4')); o=bpy.data.objects.new(nm,me); col.objects.link(o)
    g=bpy.data.node_groups.new(nm,'GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); N=g.nodes.new; i=N('NodeGroupInput'); u=N('NodeGroupOutput'); q=N('GeometryNodeInstanceOnPoints'); oi=N('GeometryNodeObjectInfo'); oi.inputs['Object'].default_value=ob; r=N('GeometryNodeInputNamedAttribute'); r.data_type='FLOAT_VECTOR'; r.inputs[0].default_value='rot'; s=N('GeometryNodeInputNamedAttribute'); s.data_type='FLOAT'; s.inputs[0].default_value='sk'; e=N('FunctionNodeEulerToRotation'); L=g.links.new; L(i.outputs[0],q.inputs['Points']); L(oi.outputs['Geometry'],q.inputs['Instance']); L(r.outputs[0],e.inputs[0]); L(e.outputs[0],q.inputs['Rotation']); L(s.outputs[0],q.inputs['Scale']); L(q.outputs[0],u.inputs[0]); md=o.modifiers.new('g','NODES'); md.node_group=g
def pipa(P,r,n=7):
    P=np.asarray(P,float); t=nrm(np.gradient(P,axis=0)); s=nrm(np.cross(t,[.3,1.,.1])); w=np.cross(s,t); th=np.linspace(0,2*np.pi,n+1); V=P[:,None]+np.asarray(r)[:,None,None]*(np.cos(th)[:,None]*s[:,None]+np.sin(th)[:,None]*w[:,None]); m=n+1; i=(np.arange(len(P)-1)[:,None]*m+np.arange(n)).ravel(); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; uv=np.stack(np.meshgrid(th*.12,L),-1).reshape(-1,2); return V.reshape(-1,3),np.c_[i,i+1,i+m+1,i+m],uv
def helai(a,d,L,w,turun,n=4,lip=.0):   # satu daun: pangkal a, arah d
    d=nrm(np.asarray(d,float)); s=nrm(np.cross(d,[0,0,1.]) if abs(d[2])<.97 else np.array([1.,0,0])); t=np.linspace(0,1,n+1); c=np.asarray(a)+np.outer(t*L,d)-np.outer(turun*L*t**2,[0,0,1.]); wd=w*np.sin(np.pi*np.clip(t*.86+.10,0,1))**.8; wd[-1]=w*.03; up=np.array([0,0,1.]); V=np.stack([c-s*wd[:,None]+up*lip*wd[:,None],c,c+s*wd[:,None]+up*lip*wd[:,None]],1).reshape(-1,3); i=np.arange(n)*3; return V,np.concatenate([np.c_[i,i+1,i+4,i+3],np.c_[i+1,i+2,i+5,i+4]])
def gab(L):
    V=[];F=[];n=0
    for v,f in L: V.append(v);F.append(f+n);n+=len(v)
    return np.concatenate(V),np.concatenate(F),None
def kelapa(s,T=8.5):
    r=np.random.default_rng(s); t=np.linspace(0,1,14); le=r.uniform(.8,2.2); an=r.uniform(0,6.28); P=np.c_[np.cos(an)*le*t**1.8,np.sin(an)*le*t**1.8,t*T]; v,f,u=pipa(P,.17-.07*t+.10*np.exp(-t*14)); D=[]; C=[]; top=P[-1]; nf_=20 if K else 11
    for i in range(nf_):
        a=i*2.39996+r.uniform(-.15,.15); el=1.15-1.45*(i/nf_)+r.uniform(-.1,.1); L=r.uniform(2.9,3.7); q=np.linspace(0,1,13 if K else 5); dx=np.array([np.cos(a),np.sin(a),0]); c=top+np.outer(q*L*np.cos(el*.8),dx)+np.outer(L*(np.sin(el)*q-(.62+.25*(el<0))*q**2),[0,0,1.]); tg=nrm(np.gradient(c,axis=0)); sd=np.cross(dx,[0,0,1.])
        if K==0: w_=.55*np.sin(np.pi*np.clip(q*.9+.08,0,1)); V_=np.stack([c-np.outer(w_,sd)-[0,0,.15],c,c+np.outer(w_,sd)-[0,0,.15]],1).reshape(-1,3); k=np.arange(len(q)-1)*3; C.append((V_,np.concatenate([np.c_[k,k+1,k+4,k+3],np.c_[k+1,k+2,k+5,k+4]]))); continue
        vv,ff,_=pipa(c,.030*(1-q*.85),4); C.append((vv,ff))
        for z in np.linspace(.12,.99,30):
            j=np.array([np.interp(z,q,c[:,m]) for m in range(3)]); tt=np.array([np.interp(z,q,tg[:,m]) for m in range(3)]); l=.85*np.sin(np.pi*min(z*.82+.16,1))**.7
            for sg in(-1,1): C.append(helai(j,tt*.75+sd*sg*1.+np.array([0,0,-.12+r.uniform(-.1,.1)]),l,.030,.38,2))
    for i in range(7): a=r.uniform(0,6.28); v_,u_=np.meshgrid(np.linspace(-1.57,1.57,7),np.linspace(0,6.283,10)); D.append((np.stack([np.cos(v_)*np.cos(u_)*.13,np.cos(v_)*np.sin(u_)*.13,np.sin(v_)*.16],-1).reshape(-1,3)+top+[np.cos(a)*.24,np.sin(a)*.24,-.22],np.array([[i_*7+j_,(i_+1)*7+j_,(i_+1)*7+j_+1,i_*7+j_+1] for i_ in range(9) for j_ in range(6)])))
    return proto(f'kelapa{s}',[(v,f,u,BATANG),(*gab(C),KELAPA),(*gab(D),KELAPA)])
def pisang(s,T=2.2,n=9):
    r=np.random.default_rng(s); v,f,u=pipa(np.c_[0*np.linspace(0,1,5),0*np.linspace(0,1,5),np.linspace(0,T,5)],np.linspace(.14,.07,5)); C=[]
    for i in range(n): a=i*2.4+r.uniform(-.2,.2); el=r.uniform(.5,1.15); C.append(helai((0,0,T-.1),(np.cos(a)*np.cos(el),np.sin(a)*np.cos(el),np.sin(el)),r.uniform(1.5,2.3),.27,r.uniform(.5,.95),9,.30))
    return proto(f'pisang{s}',[(v,f,u,PISANG),(*gab(C),PISANG)])
def pohon(s,T=4.5,R=2.4,mat=None,bunga=False):
    r=np.random.default_rng(s); P=np.c_[np.sin(np.linspace(0,1,6)*2)*.3,0*np.linspace(0,1,6),np.linspace(0,T*.7,6)]; bt=[pipa(P,np.linspace(.17,.10,6))]; C=[];B=[]; cen=[(0,0,T)]+[(R*.62*np.cos(a),R*.62*np.sin(a),T+r.uniform(-.7,.4)) for a in np.linspace(0,6.28,6)[:-1]]
    for c in cen: bt.append(pipa(np.linspace(P[-1],c,4),np.linspace(.09,.03,4),5))
    if K==0:
        for c in cen: v_,u_=np.meshgrid(np.linspace(-1.57,1.57,7),np.linspace(0,6.283,10)); C.append((np.stack([np.cos(v_)*np.cos(u_),np.cos(v_)*np.sin(u_),np.sin(v_)*.8],-1).reshape(-1,3)*R*.62+c,np.array([[i_*7+j_,(i_+1)*7+j_,(i_+1)*7+j_+1,i_*7+j_+1] for i_ in range(9) for j_ in range(6)])))
    else:
        for c in cen:
            d=nrm(r.normal(size=(330,3))); rad=R*.60*r.uniform(.55,1.05,330)[:,None]
            for p,dd in zip(np.asarray(c)+d*rad*[1,1,.78],d): (B if bunga and r.random()<.10 else C).append(helai(p,dd+r.normal(0,.5,3)+[0,0,-.1],r.uniform(.22,.36),.075,.3,2,.2))
    vb,fb,ub=[],[],[]; n=0
    for v,f,u in bt: vb.append(v);fb.append(f+n);ub.append(u);n+=len(v)
    L=[(np.concatenate(vb),np.concatenate(fb),np.concatenate(ub),BATANG),(*gab(C),mat or DAUN)]
    if B: L.append((*gab(B),BUNGA))
    return proto(f'pohon{s}',L)
def rumpun(nm,mat,n,L,w,mir,s):
    r=np.random.default_rng(s); C=[]
    for i in range(n): a=r.uniform(0,6.28); m_=r.uniform(.05,mir); C.append(helai((r.normal(0,.025),r.normal(0,.025),0),(np.cos(a)*m_,np.sin(a)*m_,1.),L*r.uniform(.7,1.15),w,r.uniform(.05,.35),3))
    return proto(nm,[(*gab(C),mat)])
def monstera(s):
    r=np.random.default_rng(s); C=[]
    for i in range(16): a=i*2.4; el=r.uniform(.5,1.3); d=np.array([np.cos(a)*np.cos(el),np.sin(a)*np.cos(el),np.sin(el)]); l=r.uniform(.5,1.05); vv,ff,_=pipa(np.outer(np.linspace(0,1,4),d*l),np.full(4,.012),4); C.append((vv,ff)); C.append(helai(d*l,(np.cos(a),np.sin(a),.1),r.uniform(.38,.56),.17,.55,6,.15))
    return proto(f'monstera{s}',[(*gab(C),DAUN)])
eul=lambda n,mi=.0: np.c_[rng.normal(0,mi+1e-6,n),rng.normal(0,mi+1e-6,n),rng.uniform(0,6.28,n)]
def titik(L): a=np.array(L,float); return np.c_[a[:,0],a[:,1],tinggi(a[:,0],a[:,1])-.05 if a.shape[1]==2 else a[:,2]]
KP=[kelapa(i,T) for i,T in((1,8.5),(2,10.),(3,7.))]; PH=[pohon(1),pohon(2,5.5,3.),pohon(3,2.6,1.7,bunga=True)]; PS=[pisang(1),pisang(2,1.5,8)]
kl=[[(-13,-24),(14,-27),(30,4),(-15,37),(26,-46),(-27,-58)],[(-17,-8),(15,-12),(-19,20),(31,30),(-34,-30),(-14,24)],[(-12,-30),(20,-22),(38,40),(-13.5,10),(-24,50),(37,-10),(-30,70)]]
for i,(o,l) in enumerate(zip(KP,kl)): P=titik(l); sebar(f'sk{i}',o,P,eul(len(P),.03),rng.uniform(.9,1.15,len(P)))
ln=[[(-13,3),(-14.5,16),(15,-9),(17,-5),(-24,-16),(27,14),(-21,-24)],[(-18,0),(29,24),(-22,8),(23,-12),(-17,28)],[(-10.2,-21.5),(10.2,-21.5),(-11.2,21),(11.4,20),(-11.5,31),(11.6,30.5),(11.5,-7),(-11.5,-6)]]
for i,(o,l) in enumerate(zip(PH,ln)): P=titik(l); sebar(f'sp{i}',o,P,eul(len(P),.02),rng.uniform(.85,1.2,len(P)))
ps=[[(10.5,-3),(-10.6,1),(11.2,11),(12.2,13.5),(-11.4,13),(10.6,3.5),(-16,33),(17,31)],[(10.4,7),(-10.4,6),(12.5,-15),(-12.3,-14),(-12,26),(12.6,15.5)]]
for i,(o,l) in enumerate(zip(PS,ps)): P=titik(l); sebar(f'ss{i}',o,P,eul(len(P),.05),rng.uniform(.85,1.25,len(P)))
MO=monstera(1); P=np.array([(-7.2,-4.9,.52),(7.1,-4.9,.52),(-7.2,6.3,.46),(7.1,15.1,.52),(-7.1,15.2,.52),(3.7,15.2,.40),(-8.4,19.4,.5),(8.4,19.4,.5),(-8.6,30.6,.5),(8.6,30.6,.5)]); sebar('mo',MO,P,eul(len(P)),rng.uniform(.9,1.3,len(P)))
# pepohonan jauh
n=900 if K else 400; a=rng.uniform(0,6.28,n); rr=80+rng.power(1.3,n)*620; X=np.c_[rr*np.sin(a),rr*np.cos(a)]; X=X[(np.abs(X[:,0])>76)|(X[:,1]<-114)|(X[:,1]>106)]; gr=halus2(128,128,3,77); X=X[gr[(X[:,1]//12).astype(int)%128,(X[:,0]//12).astype(int)%128]>-.1]; zz=map_coordinates(ZF,[np.interp(np.hypot(X[:,0],X[:,1]),R_,np.arange(len(R_))),(np.arctan2(X[:,0],X[:,1])%(2*np.pi))/(2*np.pi)*384],order=1); P=np.c_[X,zz-.3]; k=rng.integers(0,5,len(P))
for i,o in enumerate((KP[0],KP[1],PH[0],PH[1],PH[0])): q=P[k==i]; sebar(f'jauh{i}',o,q,eul(len(q),.04),rng.uniform(1.0,1.9,len(q)))
if K>=1:
    def bibit(cond,jr,ac):
        gx=np.arange(-73,73,jr); gy=np.arange(-111,103,jr); x,y=np.meshgrid(gx,gy); x=(x+rng.normal(0,ac,x.shape)).ravel(); y=(y+rng.normal(0,ac,y.shape)).ravel(); i,j=((y-GY[0])/RG).round().astype(int).clip(0,len(GY)-1),((x-GX[0])/RG).round().astype(int).clip(0,len(GX)-1); k=cond[i,j]; return np.c_[x,y,Z0[i,j]][k]
    bb=~nd.binary_dilation(pem,iterations=1)&sw; PD=[rumpun('padi1',PADI,15,.62,.011,.42,1),rumpun('padi2',PADIK,15,.72,.011,.5,2),rumpun('bibit',PADI,7,.26,.008,.35,3)]
    P=bibit(bb&(JEN==2),.20,.035); sebar('pd1',PD[0],P,eul(len(P),.08),rng.uniform(.75,1.2,len(P))); n1=len(P); P=bibit(bb&(JEN==3),.20,.035); sebar('pd2',PD[1],P,eul(len(P),.08),rng.uniform(.75,1.15,len(P))); n1+=len(P); P=bibit(bb&(JEN==1),.27,.02); sebar('pd3',PD[2],P,eul(len(P),.05),rng.uniform(.8,1.2,len(P))); n1+=len(P)
    RB=rumpun('rb',RMPT,12,.16,.006,.7,5); x=rng.uniform(-30,30,60000); y=rng.uniform(-36,38,60000); i,j=((y-GY[0])/RG).round().astype(int),((x-GX[0])/RG).round().astype(int); k=((~sw)|pem)[i,j]&~((np.abs(x)<9.8)&(y>-21)&(y<33.6))&~((np.abs(x)<1.3)&(y<-20)); P=np.c_[x,y,tinggi(x,y)-.01][k]; sebar('rbp',RB,P,eul(len(P),.1),rng.uniform(.5,1.3,len(P)))
    ii=np.argwhere((pem|TEB)&(np.abs(XX)<60)); ii=np.concatenate([ii,ii]); x=GX[ii[:,1]]+rng.uniform(-.12,.12,len(ii)); y=GY[ii[:,0]]+rng.uniform(-.12,.12,len(ii)); P=np.c_[x,y,tinggi(x,y)-.01]; sebar('rbq',RB,P,eul(len(P),.15),rng.uniform(.6,1.5,len(P))); print('padi',n1,'rumput',len(P),flush=True)
tutup()
