# video asli + angka rupiah yang keluar dari letusan. python3 film.py <src png> <sprite> <out> <i> <n>  |  --still t1,t2 out.jpg
import sys,os,json,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); src,sd=sys.argv[1:3]; cv2.setNumThreads(1); Q=json.load(open(H+'/waktu.json')); V=json.load(open(H+'/takarir.json')); DUR=Q['DUR']; B,C,D,E,F=[Q[k] for k in'BCDEF']; TR=np.load(H+'/lacak.npy')*1.5; DT=json.load(open(H+'/dentum.json')); UL=17.64; NS=len(TR)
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
    for c,a in zip(s,adv): g=gl(c,z); d=(a-z*rapat-font(z).getlength(c))/2; X=max(int(round(x+d)),0); m[:,X:X+g.shape[1]]=np.maximum(m[:,X:X+g.shape[1]],g[:,:m.shape[1]-X]); x+=a
    return m
rp=lambda n:'Rp'+f'{int(n):,}'.replace(',','.')
def angka(f,s,z,x,y,al=1,kol=(1,1,1),kanan=False,sc=1):
    m=tulis(s,z); 
    if abs(sc-1)>.003: m=cv2.resize(m,None,fx=sc,fy=sc)
    b=cv2.GaussianBlur(np.pad(m,24),(0,0),9)[...,None]; X=x-(m.shape[1] if kanan else 0); taruh(f,np.zeros((*b.shape[:2],3),'f4'),np.clip(b*.75,0,1),X-24,y-24+3,al); m=m[...,None]; taruh(f,m*np.array(kol[::-1],'f4'),m,X,y,al)
# ---------- kamera: video 1080p penuh, putaran kedua menyambung di detik UL
CUT=[(0,C,1.,1.03),(C,D,1.,1.03),(D,E,1.05,1.0),(E,F,1.05,1.08),(F,DUR+1,1.04,1.0)]
IM={}
def asli(x):
    i=int(x); a=min(max(i,0),NS-1); w=x-i
    def b(k):
        if k not in IM:
            if len(IM)>4: IM.clear()
            IM[k]=cv2.imread(f'{src}/{k+1:04d}.jpg').astype('f4')/255
        return IM[k]
    return b(a) if w<.05 or a+1>=NS else b(a)*(1-w)+b(a+1)*w
def kamera(t):
    a,b,z0,z1=[c for c in CUT if c[0]<=t][-1]; fi=min((t if t<UL+.2 else t-UL)*30,NS-1.01); s=z0+(z1-z0)*(t-a)/(b-a); i=int(fi); x,y=TR[i,:2]*(1-fi+i)+TR[i+1,:2]*(fi-i); cx=min(max(x+120,540/s),1080-540/s); cy=min(max(730,960/s),1920-960/s); return fi,s,cx,cy,((x-cx)*s+540,(y-cy)*s+960),i
def dasar(t):
    fi,s,cx,cy,P,i=kamera(t); im=asli(fi); im=im.copy() if s<1.0005 else cv2.warpAffine(im,np.float32([[s,0,540-cx*s],[0,s,960-cy*s]]),(1080,1920),flags=cv2.INTER_LANCZOS4); return np.clip(im,0,1),P,s,i
# ---------- angka yang keluar dari letusan
RNG=np.random.default_rng(27); SH=17800; BUTIR=[]   # satu angka untuk tiap dentuman yang terdeteksi di suara video
for k,T in enumerate(DT+[x+UL for x in DT if x>.25]):
    j=(k*5)%12; BUTIR.append((T,'+Rp17.800',(195,540,880)[j%3]+RNG.uniform(-22,22),(508,600,690,778)[j//3]+RNG.uniform(-12,12),0,0,(56,68,60)[(j%3+j//3)%3],1.3))
def butir(f,t,P,i,al0):
    for T,s,dx,h,vx,vy,z,L in BUTIR:
        d=t-T
        if not 0<=d<L: continue
        kecil=1
        if E-.2<T<F: continue
        q=1-np.exp(-8*d); x=P[0]+(dx-P[0])*q; y=P[1]-110+(h-P[1]+110)*q-14*d; pop=1+.55*np.exp(-9*d)-1.1*np.exp(-26*d); al=min(d/.05,1)*ss(L,L-.5,d)*al0
        m=tulis(s,int(z)); m=cv2.resize(m,None,fx=pop,fy=pop) if abs(pop-1)>.02 else m; h_,w=m.shape; x=min(max(x,w*.42+46),1040-w*.44)
        k=min(d/.55,1); kol=np.array([1,1,.93])*(1-k)+np.array(((1,.80,.28),(1,.62,.25),(1,.93,.72))[int(T*100)%3])*k if kecil else np.array([1,.84,.30])
        g=cv2.GaussianBlur(np.pad(m,40),(0,0),11)[...,None]; X,Y=int(x-w/2)-40,int(y-h_/2)-40; G0=g*np.array([.10,.35,1.],'f4')*(1.5*np.exp(-2.2*d)+.25)
        x0,y0,x1,y1=max(X,0),max(Y,0),min(X+g.shape[1],1080),min(Y+g.shape[0],1920)
        if x1>x0 and y1>y0: f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-.5*g[y0-Y:y1-Y,x0-X:x1-X]*al)+G0[y0-Y:y1-Y,x0-X:x1-X]*al
        taruh(f,m[...,None]*kol[::-1].astype('f4'),m[...,None],x-w/2,y-h_/2,al)
def masuk(f,k,y,t,a,b,dy=36):
    if a<=t<b: e=1-(1-min((t-a)/.3,1))**4; tempel(f,k,y+dy*(1-e),min((t-a)/.1,1)*ss(b,b-.14,t))
def frame(k):
    t=k/30; f,P,s,i=dasar(t); gel=.45*ss(E,E+.3,t)*ss(F+.15,F-.1,t)+.18*ss(C,C+.3,t)*ss(D+.1,D-.1,t); f=f*(1-gel); g=np.linspace(1,0,420)[:,None,None]; f[:420]*=1-.55*g; g=np.linspace(0,1,520)[:,None,None]; f[1400:]*=1-.6*g
    for c in CUT[1:]: d=t-c[0]; f=f+(.55*np.exp(-d*16) if 0<=d<.3 else 0)
    butir(f,t,P,i,1); tempel(f,'head',150)
    # papan angka berjalan
    y=236; n=sum(x<=t for x in DT); d=t-DT[n-1] if n else 1
    if t<D or t>=F: tempel(f,'lab1' if t<D else 'lab3',y); angka(f,rp(n*SH),116,54,y+56,sc=1+.035*np.exp(-d*18)*(t<D)); angka(f,f'{n} letusan',46,1028,y+112,kanan=True)
    elif t<E: u=min(max((t-D-Q['m0'])/Q['md'],0),1); dt=18+42*(1-(1-u)**2); n=int(135+315*(dt-18)/42+.01); tempel(f,'lab2',y); angka(f,rp(n*SH),116,54,y+56); angka(f,f'{n} letusan',46,1028,y+112,kanan=True)
    else: u=min(max((t-E-Q['e0'])/Q['ed'],0),1); dt=46*(1-(1-u)**2); tempel(f,'lab4',y); angka(f,rp(6136941*dt/46),116,54,y+56)
    tempel(f,'est',y)
    if t<B: e=1-(1-min((t+.12)/.25,1))**3; tempel(f,'hook',790,ss(B,B-.16,t),1+.12*(1-e))
    masuk(f,'cara',1330,t,B+.2,C,10)
    for j,a in enumerate(Q['r']):
        if a<=t<D: e=1-(1-min((t-a)/.3,1))**4; tempel(f,f'r{j}',(960 if j<3 else 1330),ss(D,D-.14,t)*min((t-a)/.08,1),1,max(e,.02))
    if D<=t<F:
        L=60 if t<E else 46; al=min((t-(D if t<E else E))/.12,1)
        if t<E: angka(f,f'{int(dt)} detik',150,50,1090,al); masuk(f,'tempo',1330,t,D+.3,E,10)
        else: masuk(f,'ump',800,t,E,F); angka(f,f'{int(dt+.01)} detik',230,46,985,al,sc=1+.08*np.exp(-max(t-E-Q['e0']-Q['ed'],0)*9)*(u>=1)); masuk(f,'umpk',1330,t,E+.5,F,10)
        for j in range(L): w=960/L; x0=int(60+j*w); x1=int(60+(j+1)*w)-4; f[1284:1308,x0:x1]=np.array([.12,.35,1.]) if j<int(dt+.01) else f[1284:1308,x0:x1]*.5+.15
    if t>=F: masuk(f,'tanya',830,t,F+.05,99); masuk(f,'met',1180,t,F+.2,99,10)
    for j,q in enumerate(V):
        if q[1]<=t<q[2]: e=min((t-q[1])/.13,1); tempel(f,f'c{j}',1400,e,1+.08*(1-e)**2)
    return (np.clip(f,0,1)*255+.5).astype('u1')
if __name__=='__main__':
    if sys.argv[3]=='--still': cv2.imwrite(sys.argv[5],np.hstack([cv2.resize(frame(round(float(t)*30)),(400,711),interpolation=cv2.INTER_AREA) for t in sys.argv[4].split(',')]))
    else:
        o,i,n=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); os.makedirs(o,exist_ok=True)
        for k in range(i,int(DUR*30),n): os.path.exists(f'{o}/{k:05d}.jpg') or cv2.imwrite(f'{o}/{k:05d}.jpg',frame(k),[cv2.IMWRITE_JPEG_QUALITY,98])
