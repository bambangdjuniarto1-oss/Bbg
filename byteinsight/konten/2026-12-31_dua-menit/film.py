# python3 film.py <vo dir> <sprite dir> <out dir> <i> <n>   atau  --still t1,t2 out.jpg
import sys,cv2,json,os,numpy as np
from dunia import *; from cerita import *
vd,sd=sys.argv[1:3]; V=json.load(open(vd+'/vo.json'))['lines']
SP={}
def sp(k):
    if k not in SP:
        a=cv2.imread(f'{sd}/{k}.png',-1).astype('f4')/255; ys,xs=np.where(a[...,3]>.002); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; a=a[y0:y1,x0:x1]; SP[k]=(a[...,2::-1]*a[...,3:],a[...,3:],x0,y0)
    return SP[k]
def tempel(f,k,x,y,al=1,sc=1,klip=1):
    if al<=.003: return
    c,a,x0,y0=sp(k); h,w=a.shape[:2]
    if abs(sc-1)>.002: c=cv2.resize(c,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR); a=cv2.resize(a,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_LINEAR)[...,None]
    X=int(round(x+x0+(w-c.shape[1])/2)); Y=int(round(y+y0+(h-c.shape[0])/2)); Y0,Y1=max(Y,0),min(Y+c.shape[0],1920); X0,X1=max(X,0),min(X+c.shape[1],1080)
    if Y1<=Y0 or X1<=X0: return
    c=c[Y0-Y:Y1-Y,X0-X:X1-X]; a=a[Y0-Y:Y1-Y,X0-X:X1-X]
    if klip<1: h2=int(c.shape[0]*klip); c=c[:h2]; a=a[:h2]; Y1=Y0+h2
    f[Y0:Y1,X0:X1]=f[Y0:Y1,X0:X1]*(1-a*al)+c*al
def masuk(f,k,x,y,t,a,b,dy=46):   # muncul naik, hilang memudar
    if a<=t<b: e=1-(1-min((t-a)/.32,1))**4; tempel(f,k,x,y+dy*(1-e),min((t-a)/.12,1)*ss(b,b-.16,t))
MULAI=[[.33,2.08],[3.64,4.42,4.70],[6.5,8.25,9.15],[11.56,12.85,14.15],[17.62,19.2,20.62],[22.05,24.55,26.85,27.75],[30.13,31.62,32.76],[34.85,36.42,37.85,39.26],[42.2,43.84,45.65]]   # dari transkrip per kata
CAP=[]
for i,l in enumerate(V):
    for j,a in enumerate(MULAI[i]): CAP.append((f'c{i}_{j}',a,MULAI[i][j+1] if j<len(MULAI[i])-1 else l['t1']+.25))
Tc={k:a for k,a,b in CAP}
LT=[('lt1',3.6,6.3),('lt2',6.6,11.4),('lt3',11.6,17.34),('lt4',17.7,21.72),('lt5',22.1,29.9),('lt6',30.15,34.52)]
def sapu(f,k,x,y,t,a,b):   # lower third: tersapu dari kiri
    if not a<=t<b: return
    c,al,x0,y0=sp(k); e=1-(1-min((t-a)/.38,1))**4; e=min(e,1-ss(b-.18,b,t)); w=int(c.shape[1]*e); 
    if w>0: Y=y+y0; X=x+x0; f[Y:Y+c.shape[0],X:X+w]=f[Y:Y+c.shape[0],X:X+w]*(1-al[:,:w])+c[:,:w]
DG={}
def angka(f,n,x,y,al):   # penghitung besar
    from PIL import Image,ImageDraw,ImageFont
    if n not in DG:
        im=Image.new('L',(620,260)); ImageDraw.Draw(im).text((8,0),str(n),font=ImageFont.truetype(sd+'/bric.ttf',230),fill=255); DG[n]=np.asarray(im,'f4')[...,None]/255
    a=DG[n]*al; f[y:y+260,x:x+620]=f[y:y+260,x:x+620]*(1-a)+a
def teks(f,t):
    f=f.astype('f4')/255; n=[k for k,v in CUT.items() if t>=v][-1]; s=t-CUT[n]
    if n=='tutup':
        e=ss(0,.3,s); f*=1-.94*e; k=1-(1-min(s/.5,1))**4; tempel(f,'akhir',0,480+40*(1-k),min(s/.25,1)); return f
    g=np.linspace(1,0,760)[:,None,None]; f[:760]*=1-.34*g*ss(0,.01,1)     # teks atas tetap kebaca
    tempel(f,'head',0,158)
    if t<3.5: tempel(f,'buka',0,244,ss(3.5,3.32,t))
    a,b=8.75,11.45
    if a<=t<b: k=np.clip((t-a)/1.9,0,1); angka(f,int(round(275*(1-(1-k)**2.2))),62,248,min((t-a)/.15,1)*ss(b,b-.15,t)); masuk(f,'k275',0,512,t,a+.1,b,20)
    a,m,b=12.8,14.7,CUT['jalan']; masuk(f,'b117',0,262,t,a,b+1); masuk(f,'b153',0,404,t,m,b+1); masuk(f,'k117',0,572,t,a+.1,b+1,20)
    a,b=19.55,CUT['pagi']; masuk(f,'b16',0,262,t,a,b+1); masuk(f,'k16',0,470,t,a+.1,b+1,20)
    a,b=28.05,30.1; masuk(f,'b22',0,262,t,a,b); masuk(f,'k22',0,470,t,a+.12,b,20)
    a,b=30.6,CUT['bongkar']; masuk(f,'b26',0,262,t,a,b+1); masuk(f,'k26',0,470,t,a+.12,b+1,20)
    for k,a,b in LT: sapu(f,k,0,1140,t,a,b)
    if n=='bongkar':
        for i in range(12):
            a=1.55+i*.36; b=a+.36 if i<11 else 9
            if a<=s<b: tempel(f,f'f{i}',0,268+14*(1-min((s-a)/.1,1)))
        if s>1.5:
            for i in range(12):
                x=72+i*79; on=s>=1.55+i*.36; f[572:584,x:x+67]=np.array([1,.353,.122]) if on else f[572:584,x:x+67]*.6+.12
    if n=='akhir':
        masuk(f,'jend',0,244,t,42.25,99)
        for k,t0,x in(('p1',3.7,120),('p2',4.3,429),('p3',5.02,806)): 
            if s>t0: tempel(f,k,x,1306,min((s-t0)/.08,1),1+.25*np.exp(-9*(s-t0))*np.cos(16*(s-t0)))
    for k,a,b in CAP:
        if k=='c8_2': continue
        if a<=t<b: e=min((t-a)/.13,1); tempel(f,k,0,1392,e)
    return f
def lompat(f,t):  # whip antar lokasi
    for c in(CUT['jalan'],CUT['pagi'],CUT['akhir']):
        d=t-c
        if abs(d)<.14:
            z=1+(.32 if d<0 else .22)*(1-abs(d)/.14)**2; h=f; acc=0
            for i in range(9): q=1+(z-1)*(.45+.55*i/8); acc=acc+cv2.warpAffine(h,cv2.getRotationMatrix2D((540,900),0,q),(1080,1920))
            f=(acc/9).astype('f4')
    return f
def frame(d,t):
    u=par(t if t<CUT['tutup'] else min(t,49.5)); im=d.gambar(u); return np.clip(teks(lompat(im.copy().astype('f4'),t),t)*255,0,255).astype('u1')
if __name__=='__main__':
    d=Dunia()
    if sys.argv[3]=='--still': cv2.imwrite(sys.argv[5],np.hstack([cv2.resize(frame(d,float(t)),(360,640),interpolation=cv2.INTER_AREA) for t in sys.argv[4].split(',')])[...,::-1])
    else:
        o,i,n=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); os.makedirs(o,exist_ok=True)
        for k in range(i,int(DUR*30),n):
            p=f'{o}/{k:05d}.jpg'
            if not os.path.exists(p): cv2.imwrite(p,frame(d,k/30)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,96])
