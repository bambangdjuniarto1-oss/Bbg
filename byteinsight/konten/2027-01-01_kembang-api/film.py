# video asli + angka rupiah yang keluar dari letusan. python3 film.py <src png> <sprite> <out> <i> <n>  |  --still t1,t2 out.jpg
import sys,os,json,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); src,sd=sys.argv[1:3]; cv2.setNumThreads(1); Q=json.load(open(H+'/waktu.json')); V=json.load(open(H+'/takarir.json')); DUR=Q['DUR']; B,C,D,E,F,G=[Q[k] for k in'BCDEFG']; TR=np.load(src+'/lacak.npy'); NS=len(TR)
def ss(a,b,x): u=min(max((x-a)/(b-a),0),1); return u*u*(3-2*u)
SP={}
def sp(k):
    if k not in SP: a=cv2.imread(f'{sd}/{k}.png',-1).astype('f4')/255; ys,xs=np.where(a[...,3]>.002); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; a=a[y0:y1,x0:x1]; SP[k]=(a[...,:3]*a[...,3:],a[...,3:],x0,y0)
    return SP[k]
def taruh(f,c,a,X,Y,al=1):
    h,w=a.shape[:2]; X=int(round(X)); Y=int(round(Y)); x0,y0=max(X,0),max(Y,0); x1,y1=min(X+w,1080),min(Y+h,1920)
    if al<=.003 or x1<=x0 or y1<=y0: return
    c=c[y0-Y:y1-Y,x0-X:x1-X]; a=a[y0-Y:y1-Y,x0-X:x1-X]; f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-a*al)+c*al
def tempel(f,k,y,al=1,sc=1,lebar=1):
    c,a,x0,y0=sp(k); h,w=a.shape[:2]
    if abs(sc-1)>.002: c=cv2.resize(c,None,fx=sc,fy=sc); a=cv2.resize(a,(c.shape[1],c.shape[0]))[...,None]
    if lebar<1: n=max(int(c.shape[1]*lebar),1); c=c[:,:n]; a=a[:,:n]; taruh(f,c,a,x0,y+y0,al); return
    taruh(f,c,a,x0+(w-c.shape[1])/2,y+y0+(h-c.shape[0])/2,al)
FN={}
def font(z): FN.setdefault(z,ImageFont.truetype(H+'/../../bahan/kembang-api/bric.ttf',z)); return FN[z]
GL={}
def gl(ch,z):
    if (ch,z) not in GL: w=int(font(z).getlength(ch)+z*.3); im=Image.new('L',(w,int(z*1.3))); ImageDraw.Draw(im).text((z*.1,0),ch,font=font(z),fill=255,stroke_width=max(z//60,0),stroke_fill=255); GL[ch,z]=np.asarray(im,'f4')/255
    return GL[ch,z]
def tulis(s,z,rapat=-.045):   # teks angka lebar tetap -> alpha
    adv=[(font(z).getlength('0') if c.isdigit() else font(z).getlength(c))+z*rapat for c in s]; m=np.zeros((int(z*1.3),int(sum(adv)+z*.5)),'f4'); x=0
    for c,a in zip(s,adv): g=gl(c,z); d=(a-z*rapat-font(z).getlength(c))/2; X=int(round(x+d)); m[:,X:X+g.shape[1]]=np.maximum(m[:,X:X+g.shape[1]],g[:,:m.shape[1]-X]); x+=a
    return m
rp=lambda n:'Rp'+f'{int(n):,}'.replace(',','.')
def angka(f,s,z,x,y,al=1,kol=(1,1,1),kanan=False,sc=1):
    m=tulis(s,z); 
    if abs(sc-1)>.003: m=cv2.resize(m,None,fx=sc,fy=sc)
    b=cv2.GaussianBlur(np.pad(m,24),(0,0),9)[...,None]; X=x-(m.shape[1] if kanan else 0); taruh(f,np.zeros((*b.shape[:2],3),'f4'),np.clip(b*.75,0,1),X-24,y-24+3,al); m=m[...,None]; taruh(f,m*np.array(kol[::-1],'f4'),m,X,y,al)
# ---------- kamera: (awal, akhir, frame video awal, laju, zoom awal, zoom akhir, fokus y)
CUT=[(0,C,0,1.,1.0,1.10,.38),(C,D,180,.8,1.22,1.34,.30),(D,E,300,.62,1.0,1.06,.42),(E,F,405,.75,1.10,1.20,.40),(F,G,60,.6,1.5,1.62,.62),(G,DUR+1,0,1.,1.12,1.0,.38)]
IM={}
def asli(x):
    i=int(x); a=min(max(i,0),NS-1); w=x-i
    def b(k):
        if k not in IM:
            if len(IM)>4: IM.clear()
            IM[k]=cv2.imread(f'{src}/{k+1:04d}.png').astype('f4')/255
        return IM[k]
    return b(a) if w<.05 or a+1>=NS else b(a)*(1-w)+b(a+1)*w
def kamera(t):
    a,b,f0,l,z0,z1,fy=[c for c in CUT if c[0]<=t][-1]; fi=min(f0+(t-a)*30*l,NS-1.01); u=(t-a)/(b-a); z=z0+(z1-z0)*u; z+=.16*(1-ss(0,.3,t-a)) if a>0 else 0; i=int(fi); x,y=TR[i,:2]*(1-fi+i)+TR[i+1,:2]*(fi-i); s=1.5*z
    cx=min(max(360+(x+90-360)*min(1,(z-1)*3.2),540/s),720-540/s); cy=min(max(1280*fy,960/s),1280-960/s); return fi,s,cx,cy,((x-cx)*s+540,(y-cy)*s+960),i
def dasar(t):
    fi,s,cx,cy,P,i=kamera(t); im=cv2.warpAffine(asli(fi),np.float32([[s,0,540-cx*s],[0,s,960-cy*s]]),(1080,1920),flags=cv2.INTER_CUBIC); im=im+.5*(im-cv2.GaussianBlur(im,(0,0),2.2)); return np.clip(im,0,1),P,s,i
# ---------- angka yang keluar dari letusan
RNG=np.random.default_rng(27); SH=180000; PER=.18    # Rp180.000 tiap tembakan, 5,56 tembakan per detik = Rp1 juta per detik
BUTIR=[]
for k in range(int(DUR/PER)+1):
    j=k%5; BUTIR.append((k*PER,'+Rp180.000',RNG.uniform(-20,50),RNG.uniform(60,200),(90,620,330,840,480)[j]+RNG.uniform(-70,70),(-420,-250,-330,-60,-20)[(j*2+k//5)%5]+RNG.uniform(-40,40),(44,60,50,68,46)[(k*3)%5],1.5))
SLOT=[(790,540),(270,690),(800,720),(250,880),(790,900),(280,540),(800,610),(270,1030)]
for m in range(8): BUTIR.append((D+Q['m0']+m*Q['md'],'+Rp60 juta',*SLOT[m],0,0,104,1.25))
BUTIR.append((E+Q['e0'],'+Rp480 juta',40,120,420,-60,158,1.9))
def butir(f,t,P,i,al0):
    for T,s,dx,h,vx,vy,z,L in BUTIR:
        d=t-T
        if not 0<=d<L: continue
        kecil=z<70
        if kecil and not (T<D-.3 or T>G): continue
        e=1-np.exp(-2.4*d); x=P[0]+dx+vx*e/1.35; y=P[1]-h*min(P[1]/700,1)+vy*e/1.5+70*d*d; pop=1+.55*np.exp(-9*d)-1.1*np.exp(-26*d); al=min(d/.05,1)*ss(L,L-.5,d)*al0
        m=tulis(s,int(z)); m=cv2.resize(m,None,fx=pop,fy=pop) if abs(pop-1)>.02 else m; h_,w=m.shape; x=min(max(x,w*.42+46),1040-w*.44); y=max(y,472+z*.35)
        if s=='+Rp60 juta': q=1-np.exp(-7*d); x=P[0]+(dx-P[0])*q; y=P[1]-120+(h-P[1]+120)*q
        k=min(d/.55,1); kol=np.array([1,1,.93])*(1-k)+np.array(((1,.80,.28),(1,.62,.25),(1,.93,.72))[int(T*100)%3])*k if kecil else np.array([1,.84,.30])
        g=cv2.GaussianBlur(np.pad(m,40),(0,0),11)[...,None]; X,Y=int(x-w/2)-40,int(y-h_/2)-40; G0=g*np.array([.10,.35,1.],'f4')*(1.5*np.exp(-2.2*d)+.25)
        x0,y0,x1,y1=max(X,0),max(Y,0),min(X+g.shape[1],1080),min(Y+g.shape[0],1920)
        if x1>x0 and y1>y0: f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-.5*g[y0-Y:y1-Y,x0-X:x1-X]*al)+G0[y0-Y:y1-Y,x0-X:x1-X]*al
        taruh(f,m[...,None]*kol[::-1].astype('f4'),m[...,None],x-w/2,y-h_/2,al)
def masuk(f,k,y,t,a,b,dy=36):
    if a<=t<b: e=1-(1-min((t-a)/.3,1))**4; tempel(f,k,y+dy*(1-e),min((t-a)/.1,1)*ss(b,b-.14,t))
def frame(k):
    t=k/30; f,P,s,i=dasar(t); gel=.52*ss(F,F+.3,t)*ss(G+.15,G-.1,t)+.25*ss(C,C+.3,t)*ss(D+.1,D-.1,t); f=f*(1-gel); g=np.linspace(1,0,420)[:,None,None]; f[:420]*=1-.55*g; g=np.linspace(0,1,520)[:,None,None]; f[1400:]*=1-.6*g
    for c in CUT[1:]: d=t-c[0]; f=f+(.55*np.exp(-d*16) if 0<=d<.3 else 0)
    butir(f,t,P,i,1 if t<C or t>G else .8); tempel(f,'head',150)
    # papan angka berjalan
    y=236
    if t<D: n=int(t/PER+1e-6)*SH; lab='lab1'; p=1+.03*np.exp(-((t/PER)%1)*PER*18)
    elif t<E: m=(t-D-Q['m0'])/Q['md']; q=int(np.clip(m+1,0,8)); n=60e6*q; lab='lab2'; p=1+.10*np.exp(-max((m%1)*Q['md'],0)*12)*(0<=m<8)
    else: u=ss(0,.9,t-E-Q['e0']); n=480e6+480e6*u; lab='lab3'; p=1+.10*np.exp(-max(t-E-Q['e0']-.9,0)*8)*(t>E+Q['e0']+.9)
    if t<G: tempel(f,lab,y); angka(f,rp(n),128,54,y+50,sc=p); tempel(f,'est',y)
    else: tempel(f,'nonton',y); angka(f,rp(int(t/PER+1e-6)*SH),128,54,y+50); tempel(f,'est',y)
    if t<B+1.0:
        e=1-(1-min((t+.12)/.25,1))**3; tempel(f,'hook',800,ss(B+1.0,B+.84,t),1+.12*(1-e))
    for j,a in enumerate(Q['r']):
        if a<=t<D: e=1-(1-min((t-a)/.3,1))**4; tempel(f,f'r{j}',(920 if j<5 else 1330),ss(D,D-.14,t)*min((t-a)/.08,1),1,max(e,.02))
    if D+Q['m0']<=t<E:
        m=int(np.clip((t-D-Q['m0'])/Q['md']+1,1,8))
        for j in range(8): x=60+j*121; f[1290:1310,x:x+111]=np.array([.12,.35,1.]) if j<m else f[1290:1310,x:x+111]*.5+.15
        angka(f,f'menit {m}/8',64,54,1196)
    masuk(f,'dur',1326,t,D+.3,E,10); masuk(f,'dua',1326,t,E+.3,F,10)
    if F<=t<G:
        masuk(f,'ump',800,t,F+.1,G+1)
        for j in range(13):
            a=F+.55+j*.1; x=60+(j%7)*137; y2=1092+(j//7)*112
            if t>=a: q=min((t-a)/.12,1); f[y2:y2+100,x:x+125]=f[y2:y2+100,x:x+125]*(1-q)+np.array([.12,.35,1.])*q; angka(f,str(j+1),60,x+(44 if j<9 else 26),y2+10,q,(.055,.055,.063))
        masuk(f,'umpk',1326,t,F+.5,G+1,10)
    if t>=G: masuk(f,'tanya',830,t,G+.05,99); masuk(f,'met',1180,t,G+.2,99,10)
    for j,q in enumerate(V):
        if q[1]<=t<q[2]: e=min((t-q[1])/.13,1); tempel(f,f'c{j}',1400,e,1+.08*(1-e)**2)
    return (np.clip(f,0,1)*255+.5).astype('u1')
if __name__=='__main__':
    if sys.argv[3]=='--still': cv2.imwrite(sys.argv[5],np.hstack([cv2.resize(frame(round(float(t)*30)),(400,711),interpolation=cv2.INTER_AREA) for t in sys.argv[4].split(',')]))
    else:
        o,i,n=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); os.makedirs(o,exist_ok=True)
        for k in range(i,int(DUR*30),n): os.path.exists(f'{o}/{k:05d}.jpg') or cv2.imwrite(f'{o}/{k:05d}.jpg',frame(k),[cv2.IMWRITE_JPEG_QUALITY,95])
