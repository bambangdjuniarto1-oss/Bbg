# semua bahan digambar lewat kode. python3 tekstur.py <out>   (warna *_c.jpg, tinggi *_h.png, langit.hdr)
import sys,os,numpy as np,cv2; from multiprocessing import Pool
O=sys.argv[1]; os.makedirs(O,exist_ok=True); ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def fbm(h,w,sy,sx,seed,ok=6,g=.5):
    r=np.random.default_rng(seed); o=np.zeros((h,w),'f4'); a=1.;s=0
    for i in range(ok):
        my,mx=min(sy*2**i,h//2),min(sx*2**i,w//2); q=np.pad(r.random((my,mx),'f4'),2,mode='wrap'); fy,fx=h/my,w/mx; b=cv2.resize(q,(int((mx+4)*fx),int((my+4)*fy)),interpolation=cv2.INTER_CUBIC); ey,ex=int(2*fy),int(2*fx); o+=a*b[ey:ey+h,ex:ex+w]; s+=a; a*=g
    return o/s
def simpan(n,c,h): cv2.imwrite(f'{O}/{n}_c.jpg',(np.clip(c,0,1)**(1/2.2)*255).astype('u1')[...,::-1],[1,94]); cv2.imwrite(f'{O}/{n}_h.png',(np.clip(h,0,1)*65535).astype('u2'))
mixc=lambda a,b,t: np.asarray(a,'f4')+(np.asarray(b,'f4')-np.asarray(a,'f4'))*t[...,None]
def kayu(nm,g,t,seed):   # serat sepanjang u
    H,W=1024,2048; a=fbm(H,W,7,2,seed,4); w=fbm(H,W,3,3,seed+1,3); y=np.arange(H)[:,None]/H; cin=.5+.5*np.sin(2*np.pi*(9*y+2.6*a+1.4*w)*1.); por=fbm(H,W,220,10,seed+2,2); hal=fbm(H,W,90,4,seed+3,4); v=np.clip(.55*cin**1.5+.75*hal-.15,0,1); c=mixc(g,t,v)*(1-.45*ss(.60,.78,por))[...,None]*(.8+.4*a)[...,None]; simpan(nm,c,.55*hal+.25*cin-.45*ss(.6,.78,por)+.3)
def jati(_): kayu('jati',(.115,.042,.014),(.36,.165,.062),3)
def gelap(_): kayu('jatigelap',(.045,.017,.007),(.150,.060,.023),13)
def tegel(_):   # tegel kunci: 2x2 tegel per gambar
    n=1024; y,x=np.mgrid[0:n,0:n].astype('f4')/n*2; fx,fy=x%1-.5,y%1-.5; r=np.hypot(fx,fy); th=np.arctan2(fy,fx); px,py=np.abs(fx),np.abs(fy); m=px+py; e=.006; L=lambda d:ss(e,-e,d)
    kr,mr,hj,ab=(.60,.52,.38),(.215,.040,.022),(.045,.085,.070),(.055,.050,.046); c=np.broadcast_to(np.array(kr,'f4'),(n,n,3)).copy()
    def cat(d,w): nonlocal c; c=mixc(c,w,L(d)) if 0 else c+(np.array(w,'f4')-c)*L(d)[...,None]
    cr=np.hypot(.5-px,.5-py); cat(cr-.30,mr); cat(cr-.255,kr); cat(cr-.225,hj); cat(cr-.12,kr); cat(cr-.085,mr)
    cat(np.abs(m-.40)-.016,ab); pet=.235*(.62+.38*np.abs(np.cos(2*th))**.7); cat(r-pet,mr); cat(r-pet*.74,kr); pe2=.15*(.55+.45*np.abs(np.sin(2*th))**.8); cat(r-pe2,hj); cat(r-.045,kr); cat(r-.022,mr)
    for a in(0,1): u,v=(px,py) if a==0 else (py,px); cat(np.hypot(u-.44,v)*1.0-.034,hj)
    nat=np.minimum(.5-px,.5-py); g=ss(.008,.003,nat); nn=fbm(n,n,9,9,5,6); c=c*(.72+.55*nn)[...,None]; c=c*(1-g[...,None]*.72); rng=np.random.default_rng(3); q=rng.uniform(.86,1.1,(2,2)); c*=cv2.resize(q.astype('f4'),(n,n),interpolation=0)[...,None]; simpan('tegel',c,.75-.6*g+.12*(nn-.5))
def batu(_):   # batu candi
    n=2048; R=8; r=np.random.default_rng(2); h=np.zeros((n,n),'f4'); t=np.zeros((n,n),'f4'); bh=n//R
    for i in range(R):
        x=int(r.integers(0,200)); x0=x
        while x<x0+n-10:
            w=int(r.integers(190,420)); w=min(w,x0+n-x); w=w if x0+n-x-w>150 else x0+n-x; yy,xx=np.mgrid[0:bh,0:w]; d=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,bh-1-yy)); k=ss(1,15,d)*(.72+.28*r.random()); ix=(x+np.arange(w))%n; h[i*bh:(i+1)*bh,ix]=k; t[i*bh:(i+1)*bh,ix]=r.random(); x+=w
    f=fbm(n,n,10,10,8,8,.6); p=fbm(n,n,200,200,9,3); pori=ss(.66,.78,p); H=h*.75+.22*f-.16*pori; c=mixc((.075,.072,.068),(.245,.235,.215),np.clip(.35*t+.9*f-.12,0,1))*(.25+.75*ss(.1,.6,h))[...,None]*(1-.5*pori)[...,None]; lum=ss(.58,.72,fbm(n,n,5,5,31,5))[...,None]*.5; c=c*(1-lum)+np.array([.05,.075,.03],'f4')*lum; simpan('batu',c,H)
def genteng(_):
    n=1024; kx,ky=6,5; y,x=np.mgrid[0:n,0:n].astype('f4')/n; j=np.floor(y*ky); u=(x*kx)%1; v=(y*ky)%1; prof=np.where(u<.72,np.zeros_like(u)+.15+.35*(1-np.sin(np.pi*u/.72)),.15+.85*np.sin(np.pi*(u-.72)/.28)); h=prof*.62+.38*(1-v); r=np.random.default_rng(6); q=cv2.resize(r.random((ky,kx),'f4'),(n,n),interpolation=0); f=fbm(n,n,8,8,7,7,.6); c=mixc((.13,.042,.022),(.33,.12,.055),np.clip(.6*q+.8*f-.3,0,1))*(.30+.70*ss(0,.12,v)*ss(1.0,.93,v)*.9+.1)[...,None]; l=ss(.55,.72,fbm(n,n,4,4,9,6))[...,None]*.45; c=c*(1-l)+np.array([.05,.045,.032],'f4')*l; simpan('genteng',c,h)
def ukiran(_):   # sulur timbul, cermin kiri-kanan: 1 panel = 1024x2048
    W,H=512,2048; s=2; im=np.zeros((H*s,W*s),'u1'); lv=np.zeros((H*s,W*s),'f4'); r=np.random.default_rng(12)
    def daun(x,y,a,L,w):
        t=np.linspace(0,1,24); pr=np.sin(np.pi*t**.75)*w*(1+.16*np.sin(t*26)); cx=x+np.cos(a+t*.7)*t*L; cy=y+np.sin(a+t*.7)*t*L; nx,ny=-np.sin(a+t*.7),np.cos(a+t*.7); P=np.r_[np.c_[cx+nx*pr,cy+ny*pr],np.c_[cx-nx*pr,cy-ny*pr][::-1]]; cv2.fillPoly(im,[np.int32(P*s)],255); cv2.polylines(lv,[np.int32(np.c_[cx,cy]*s)],False,1.,3)
    def ulir(x,y,a,L,arah,w,dep):
        n=90; kk=np.linspace(0,1,n); px,py=[x],[y]; an=a
        for i in range(1,n): an+=arah*(.008+.125*kk[i]**2.3); px.append(px[-1]+np.cos(an)*L/n); py.append(py[-1]+np.sin(an)*L/n)
        for i in range(n-1): cv2.line(im,(int(px[i]*s),int(py[i]*s)),(int(px[i+1]*s),int(py[i+1]*s)),255,max(int(w*(1-.55*kk[i])*s),2))
        cv2.circle(im,(int(px[-1]*s),int(py[-1]*s)),int(w*1.15*s),255,-1)
        for i in range(8,n-16,11 if dep else 9):
            an=np.arctan2(py[i+1]-py[i],px[i+1]-px[i]); daun(px[i],py[i],an-arah*.95,L*.24*(1-.35*kk[i]),w*1.55)
            if i%2==0: daun(px[i],py[i],an+arah*.9,L*.17,w*1.25)
        if dep: ulir(px[26],py[26],np.arctan2(py[27]-py[26],px[27]-px[26])-arah*.75,L*.62,-arah,w*.8,0)
    for k,y in enumerate(range(160,H+200,330)): ulir(500,y,np.pi+.55,640,1 if k%2 else -1,26,1); ulir(470,y+150,np.pi-.25,430,-1 if k%2 else 1,22,0)
    for y in range(-10,H+120,110): daun(512,y+80,-np.pi/2-.25,130,44)
    im[:,:int(26*s)]=0; d=cv2.distanceTransform(im,cv2.DIST_L2,5)/s; h=np.sqrt(np.clip(1-(1-np.clip(d/13,0,1))**2,0,1))*.75+.15*(im>0); h-=cv2.GaussianBlur(lv,(0,0),2.2)*.35*(im>0); h=cv2.resize(h.astype('f4'),(W,H),interpolation=cv2.INTER_AREA); h=np.hstack([h,h[:,::-1]]); by=np.minimum(np.arange(H),H-1-np.arange(H))[:,None]; bx=np.minimum(np.arange(2*W),2*W-1-np.arange(2*W))[None]; b=np.minimum(by,bx); bk=ss(30,26,b); h=h*(1-bk)+bk*.95*ss(0,8,b)
    f=fbm(H,2*W,8,60,4,4); oc=cv2.GaussianBlur(h,(0,0),9); c=mixc((.060,.022,.009),(.34,.155,.060),np.clip(.15+.75*h+.35*(f-.5),0,1)); simpan('ukiran',c,h*.9+.05*f); cv2.imwrite(f'{O}/ukiran_d.jpg',(np.clip(mixc((.16,.065,.026),(.27,.12,.047),(h>.3).astype('f4')),0,1)**(1/2.2)*255).astype('u1')[...,::-1],[1,94])
def batik(_):   # parang: pita miring berisi lidah api
    n=1024; y,x=np.mgrid[0:n,0:n].astype('f4')/n; a=(x+y)*4; b=(x-y)*4; u=a%1; k=np.floor(a); w=(b*1.5+.5*k)%1; c=np.broadcast_to(np.array([.055,.030,.020],'f4'),(n,n,3)).copy(); e=.02; L=lambda d:ss(e,-e,d)[...,None]
    def cat(d,q): nonlocal c; c=c+(np.array(q,'f4')-c)*L(d)
    kr,cq=(.62,.50,.32),(.27,.115,.040); cat(np.abs(u-.5)-.38,cq); s=(w-.5)+.28*np.sin((u-.5)*6.0); cat(np.maximum(np.abs(s)-.30*np.sqrt(np.clip(1-((u-.5)/.36)**2,0,1)),np.abs(u-.5)-.35),kr); cat(np.maximum(np.abs(s)-.17*np.sqrt(np.clip(1-((u-.5)/.28)**2,0,1)),np.abs(u-.5)-.27),(.055,.03,.02)); cat(np.maximum(np.abs(s)-.05,np.abs(u-.5)-.18),kr); cat(np.hypot((u-.02+.5)%1-.5,(w%.5-.25)*.66)-.035,kr)
    f=fbm(n,n,12,12,4,5); t=(np.sin(x*n*np.pi/2.5)*np.sin(y*n*np.pi/2.5))*.5+.5; simpan('batik',c*(.75+.5*f)[...,None],t*.6+.4*f)
def plester(_): n=1024; f=fbm(n,n,5,5,21,8,.6); simpan('plester',mixc((.50,.44,.35),(.66,.60,.50),f),f)
def kain(_): n=1024; y,x=np.mgrid[0:n,0:n]; t=(np.sin(x*np.pi/4)*.5+.5)*((y//8)%2)+(np.sin(y*np.pi/4)*.5+.5)*(1-(y//8)%2); f=fbm(n,n,30,30,22,5); simpan('kain',mixc((.42,.38,.31),(.60,.55,.46),.5*f+.5*t),t*.7+.3*f)
def rotan(_): n=512; y,x=np.mgrid[0:n,0:n]; k=32; i,j=(x//k),(y//k); a=(i+j)%2; u=np.where(a,(x%k),(y%k))/k; v=np.where(a,(y%k),(x%k))/k; h=np.sin(np.pi*u)**.5*(.5+.5*np.sin(np.pi*v)); f=fbm(n,n,20,20,3,4); simpan('rotan',mixc((.10,.045,.016),(.52,.31,.13),np.clip(h*.9+.3*(f-.5),0,1)),h)
def lumpur(_): n=1024; f=fbm(n,n,7,7,41,8,.58); simpan('lumpur',mixc((.045,.028,.016),(.155,.100,.055),f),f)
def rumput(_): n=1024; f=fbm(n,n,14,14,42,7,.62); g=fbm(n,n,4,4,43,4); simpan('rumput',mixc((.020,.045,.008),(.085,.155,.028),np.clip(f*.8+g*.5-.15,0,1)),f)
def langit(_):   # senja: matahari az 34.5 derajat dari +y ke +x, tinggi 9
    W,H=4096,2048; az=(np.arange(W)+.5)/W*2*np.pi-np.pi; el=np.pi/2-(np.arange(H)+.5)/H*np.pi; A,E=np.meshgrid(az,el); A,E=A.astype('f4'),E.astype('f4'); d=np.stack([np.cos(E)*np.sin(A),np.cos(E)*np.cos(A),np.sin(E)],-1); sa,se=np.radians(34.5),np.radians(9.); sn=np.array([np.cos(se)*np.sin(sa),np.cos(se)*np.cos(sa),np.sin(se)],'f4'); mu=(d@sn); e=np.maximum(d[...,2],0)
    zen=np.array([.060,.125,.33]); hor=np.array([1.15,.52,.20]); ber=np.array([.62,.36,.40]); q=(mu*.5+.5)[...,None]; h0=ber+(hor-ber)*q**2; t=np.exp(-e*4.6)[...,None]; mid=np.array([.30,.30,.48])*(1-q)+np.array([.80,.50,.36])*q; c=zen*(1-t)+(mid*(1-np.exp(-e*11)[...,None]*1.)+h0*np.exp(-e*11)[...,None])*t
    c=c+np.array([1.6,.85,.36])*np.exp((mu-1)*9)[...,None]*.38+np.array([3.2,2.0,1.0])*np.exp((mu-1)*120)[...,None]*.9
    N=2048; r=0
    for hg,sk,den,tb,seed,dr in((1.,5200,.50,3.0,51,.10),(2.6,15000,.47,1.5,52,.35)):
        n=fbm(N,N,7,7,seed,9,.56); wr=fbm(N,N,5,5 if hg<2 else 14,seed+7,5); n=.72*n+.28*wr; D=np.clip((n-den)*tb*2.2,0,1); sh=np.zeros_like(D)
        for k in range(1,13): sh+=np.roll(np.roll(D,-int(round(k*5*sn[1])),0),-int(round(k*5*sn[0])),1)
        sh=np.exp(-sh*.20); f=hg*1500/np.maximum(d[...,2],.012); u=((d[...,0]*f)/sk/ (1 if hg<2 else .6)*N)%N; v=((d[...,1]*f)/sk*N)%N; s=lambda a:cv2.remap(a,u.astype('f4'),v.astype('f4'),1,borderMode=cv2.BORDER_WRAP); al=s(D)*ss(.015,.10,d[...,2])*(.92 if hg<2 else .55); li=s(sh); ph=.35+1.5*np.clip(mu,0,1)**8+.5*np.clip(mu,0,1)**2; gel=np.array([.125,.105,.185])*(.8+.5*q); te=np.array([1.55,.62,.22])*ph[...,None]+np.array([.42,.17,.14]); cl=gel+te*li[...,None]*(1.1-.35*al[...,None]); c=c*(1-al[...,None])+cl*al[...,None]
    b=ss(0,-.06,d[...,2])[...,None]; c=c*(1-b)+np.array([.10,.09,.07])*b; cv2.imwrite(f'{O}/langit.hdr',c[...,::-1].astype('f4')); k=c[:1100]; cv2.imwrite(f'{O}/_langit.jpg',(np.clip(1-np.exp(-k*1.3),0,1)**(1/2.2)*255).astype('u1')[...,::-1])
if __name__=='__main__':
    F=[langit,batu,ukiran,jati,gelap,tegel,genteng,batik,plester,kain,rotan,lumpur,rumput]
    with Pool(4) as p: [p.apply_async(f,(0,),error_callback=lambda e:print('GAGAL',repr(e))) for f in F]; p.close(); p.join()
