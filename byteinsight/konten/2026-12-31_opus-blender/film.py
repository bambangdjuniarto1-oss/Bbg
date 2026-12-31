# susun layar terbelah + teks. python3 film.py <render dir> <sprite dir> <out dir> <i> <n>   atau  --still t1,t2 out.jpg
import sys,os,json,cv2,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); rd,sd=sys.argv[1:3]; V=json.load(open(H+'/takarir.json')); CUT=[0,171,356,573,734]; N=882; ATAS,BAR=890,130; cv2.setNumThreads(1)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(max((x-a)/(b-a),0),1)); SP={}
def sp(k):
    if k not in SP: a=cv2.imread(f'{sd}/{k}.png',-1).astype('f4')/255; ys,xs=np.where(a[...,3]>.002); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; a=a[y0:y1,x0:x1]; SP[k]=(a[...,:3]*a[...,3:],a[...,3:],x0,y0)
    return SP[k]
def tempel(f,k,y,al=1,sc=1,lebar=1):
    if al<=.003: return
    c,a,x0,y0=sp(k); h,w=a.shape[:2]
    if abs(sc-1)>.002: c=cv2.resize(c,None,fx=sc,fy=sc); a=cv2.resize(a,(c.shape[1],c.shape[0]))[...,None]
    X=max(int(round(x0+(w-c.shape[1])/2)),0); Y=int(round(y+y0+(h-c.shape[0])/2)); w=int(min(c.shape[1],1080-X)*lebar); h=c.shape[0]; f[Y:Y+h,X:X+w]=f[Y:Y+h,X:X+w]*(1-a[:h,:w]*al)+c[:h,:w]*al
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def baca(d,k):
    p=f'{rd}/{d}/{k:05d}.jpg'; a=cv2.imread(p)
    if a is not None: return a
    a,b=(cv2.imread(f'{rd}/{d}/{q:05d}.jpg') for q in(k-1,k+1))
    if b is None or k+1 in CUT: return a    # jangan campur dua adegan
    if a is None or k in CUT: return b
    g=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(a,b)]; F=DIS.calc(*g,None); h,w=g[0].shape; X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
    return cv2.addWeighted(cv2.remap(a,X-F[...,0]/2,Y-F[...,1]/2,1,borderMode=1),.5,cv2.remap(b,X+F[...,0]/2,Y+F[...,1]/2,1,borderMode=1),.5,0)
def atas(d,k):
    a=cv2.resize(baca(d,k),(1080,ATAS),interpolation=cv2.INTER_LANCZOS4 if d!='A_b' else cv2.INTER_AREA).astype('f4')/255
    if d=='A_b': return np.clip(a,0,1)
    a=np.clip(a+.45*(a-cv2.GaussianBlur(a,(0,0),1.6)),0,1); s=cv2.resize(np.maximum(a-.72,0),(270,222),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(s,(0,0),5)*.55+cv2.GaussianBlur(s,(0,0),18)*.6; a=a+cv2.resize(b,(1080,ATAS)); return a
SAPU=[(22.10,'A_b'),(23.05,'A_c'),(23.68,'A_h')]
def panel(k):
    t=k/30; A=atas('A_h',k)
    if 22.1<=t<24.2:
        lp=[(T,d) for T,d in SAPU if t>=T]; T,d=lp[-1]; dl=lp[-2][1] if len(lp)>1 else 'A_h'; e=ss(0,.42,t-T); X=int(1080*e); new=A if d=='A_h' else atas(d,k)
        if e<1: old=A if dl=='A_h' else atas(dl,k); A=old.copy(); A[:,:X]=new[:,:X]; A[:,max(X-4,0):X+4]=1
        else: A=new
    B=cv2.imread(f'{rd}/A_k/{k:05d}.jpg'); B=cv2.resize(B,(1080,1920-ATAS-BAR)).astype('f4')/255 if B is not None else np.zeros((900,1080,3),'f4')
    return A,B
def lompat(f,t):   # perpindahan cepat antar adegan
    for c in CUT[1:]:
        d=t-c/30
        if abs(d)<.12:
            z=1+(.30 if d<0 else .20)*(1-abs(d)/.12)**2; h,w=f.shape[:2]; acc=0
            for i in range(7): acc=acc+cv2.warpAffine(f,cv2.getRotationMatrix2D((w/2,h/2),0,1+(z-1)*(.45+.55*i/6)),(w,h))
            f=acc/7
    return f
def frame(k):
    t=k/30; A,B=panel(k); A=lompat(A,t); B=lompat(B,t); f=np.zeros((1920,1080,3),'f4'); f[:ATAS]=A; f[ATAS+BAR:]=B; g=np.linspace(1,0,300)[:,None,None]; f[:300]*=1-.45*g; g=np.linspace(0,1,260)[:,None,None]; f[ATAS-260:ATAS]*=1-.5*g; tempel(f,'bar',ATAS); tempel(f,'head',150)
    c='cip_a'
    for T,q in((22.1,'t1'),(23.05,'t2'),(23.68,'t3')): c=q if T<=t<24.5 else c
    tempel(f,c,228); tempel(f,'cip_b',1046)
    if 13.6<=t<19.1:
        on=0 if t<17.45 else 1 if t<18.2 else 2
        for i in range(3):
            a=13.6+i*.55; ada=t>=16.72 and i==on
            if t>=a: tempel(f,f'k{i}'+('on' if ada or t<a+.55 and t<15.4 else ''),1112+i*75,ss(19.1,18.95,t),1,min((t-a)/.5,1))
    if t>=24.6: tempel(f,'kredit',1112,min((t-24.6)/.2,1))
    for i,q in enumerate(V):
        a,b=q[1:3]
        if a<=t<b: e=min((t-a)/.14,1); tempel(f,f'c{i}',ATAS-(158 if len(q)>3 else 128),e,1+.10*(1-e)**2)
    return (np.clip(f,0,1)*255+.5).astype('u1')
if __name__=='__main__':
    if sys.argv[3]=='--still': cv2.imwrite(sys.argv[5],np.hstack([cv2.resize(frame(round(float(t)*30)),(400,711),interpolation=cv2.INTER_AREA) for t in sys.argv[4].split(',')]))
    else:
        o,i,n=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); os.makedirs(o,exist_ok=True)
        for k in range(i,N,n): os.path.exists(f'{o}/{k:05d}.jpg') or cv2.imwrite(f'{o}/{k:05d}.jpg',frame(k),[cv2.IMWRITE_JPEG_QUALITY,96])
