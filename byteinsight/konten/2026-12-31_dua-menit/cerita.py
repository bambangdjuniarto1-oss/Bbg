# Naskah gerak: t (detik) -> semua parameter dunia
import numpy as np, json, sys, os
from numpy import sin, cos, pi, exp
from dunia import nm, ss
CUT=dict(meja=0,longsor=8.95,jalan=18.95,pagi=24.35,bongkar=39.45,akhir=49.3,tutup=56.0); DUR=58.4
KILAT=[(5.86,.12),(8.3,.1),(38.8,.1)]   # petunjuk: dunia sekejap kehilangan bahan & cahaya
def ey(y,p,r=0):   # matriks kepala: dunia -> kepala
    Y=np.array([[cos(y),0,sin(y)],[0,1,0],[-sin(y),0,cos(y)]]); X=np.array([[1,0,0],[0,cos(p),-sin(p)],[0,sin(p),cos(p)]]); Z=np.array([[cos(r),-sin(r),0],[sin(r),cos(r),0],[0,0,1]]); return (Y@X@Z).T
def qe(y,p,r):
    def a(v,t): return np.array([*(np.array(v)*sin(t/2)),cos(t/2)])
    def m(a,b): return np.array([*(a[3]*b[:3]+b[3]*a[:3]+np.cross(a[:3],b[:3])),a[3]*b[3]-a[:3]@b[:3]])
    return m(m(a([0,1,0],y),a([1,0,0],p)),a([0,0,1],r))
def pop(t,t0,d=.5):
    x=(t-t0)/d
    return 0 if x<=0 else 1+exp(-6*x)*(-cos(9*x))
def kf(t,ks):      # keyframe halus
    ks=[(a,np.asarray(b,float)) for a,b in ks]
    if t<=ks[0][0]: return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<b: return x+(y-x)*ss(a,b,t)
    return ks[-1][1]
def kedip(t): return max(exp(-((t%2.7-1.9)/.055)**2),0)
MALAM=dict(hdr='malam',SD=nm([-.62,.72,.55]),SC=np.array([2.7,1.75,1.05]),AMB=(.1,.1,.13),FC=(.02,.028,.07),FD=.05,FS=6.,GB=0.,WALL=(.045,.075,.20),OUT=1.5,FRM=.22,PL=(0,.72,.42),PC=(.42,.75,1.75))
PAGI=dict(hdr='pagi',SD=nm([-.80,.56,.50]),SC=np.array([6.0,4.3,2.6]),AMB=(.45,.45,.45),FC=(.75,.60,.45),FD=.018,FS=4.,GB=1.,WALL=(.64,.55,.45),OUT=1.15,FRM=1.,PL=(0,0,0),PC=(0,0,0))
SORE=dict(PAGI,hdr='sore',SC=np.array([6.0,3.5,1.8]),WALL=(.03,.075,.45),FC=(.42,.30,.42),FRM=.9,OUT=1.0)
D=dict(CB=(0,0,-1.),HL=(-.42,.17,1.12),HR=(.42,.17,1.12),BL=0.,MO=0.,BR=0.,LP=.28,SCR=1.,MS=1.,CLK=0.,MG=(1.28,0,.55),HM=ey(0,0),CF=2.5)
SIM=None
def sim(): 
    global SIM
    if SIM is None: SIM=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../bahan/dua-menit/longsor.npz'))
    return SIM
def adegan(t):
    n=[k for k,v in CUT.items() if t>=v][-1]
    return n if n!='tutup' else 'akhir'
def par(t):
    n=adegan(t); s=t-CUT[n]; u=dict(D,T=t); 
    if n=='meja':
        u.update(MALAM,lok='malam'); z=min(s/4.2,1); w=np.interp(t,[0,2.05,2.3,2.72,3.1,3.5,4.0],[0,1.9,2.0,2.42,3.12,3.78,4.0]); kz=ss(4.25,7.0,t)
        u.update(CP=(.35-.5*z,2.35,7.5-.9*z),CT=(0,1.72,-.6),CLK=2*pi*(s*.5)); tk=.02*sin(t*21)
        u.update(HL=(-.33,.19+max(tk,0),1.05),HR=(.33,.19+max(-tk,0),1.05))
        look=kf(w,[(0,(0,.22)),(.12,(0,.3)),(.32,(.0,-.22)),(.9,(.0,.05)),(1.75,(0,.18)),(2.02,(0,-.2)),(2.2,(0,.12)),(2.45,(0,.2)),(2.7,(-.5,-.02)),(3.05,(-.5,-.02)),(3.25,(.5,-.02)),(3.65,(.5,0)),(3.9,(0,-.34)),(4.,(0,-.3))])
        lm=ss(4.3,5.0,t); u['HM']=ey(look[0]*(1-lm)+.62*lm,look[1]*(1-lm)+.42*lm,.06*sin(t*1.3)); u['BL']=kedip(t+1.2); u['BR']=1. if t>.3 else 0; u['MO']=-1. if t>.35 else .6
        if 3.6<t<4.6: u['MO']=-2.
        u['CP']=np.array(u['CP'])*(1-kz)+np.array([.55,1.65,4.7])*kz; u['CT']=np.array(u['CT'])*(1-kz)+np.array([.98,.12,.62])*kz; u['MG']=(1.10,0,.72)
        I=[]
        # notifikasi mantul di kepala
        for t0,sd,k in((0,1,0),(2.05,-1,1)):
            if t0<=t<t0+1.4:
                e=t-t0
                if e<.16: p=np.array([-.2*sd,3.5-4.6*e,-.55]); a=0
                else: q=e-.16; a=q; p=np.array([sd*(-.2+1.12*q),2.78+2.6*q-3.6*q*q,-.55+.7*q])
                I.append((p,qe(.1,.0,sd*(-.25-5*a)),k,1.25*(1-ss(1.0,1.4,e))*(1 if t0==0 else min(e/.05,1))))
        for k,t0,p in((0,2.5,(-1.12,2.55,-.35)),(1,3.12,(1.12,2.5,-.35)),(2,3.78,(.0,3.12,-.75))):
            I.append((np.array(p)+[0,.05*sin(t*2.2+k*2),0],qe(.22*(-1 if p[0]>0 else 1)*(p[0]!=0),0,.07*sin(t*1.7+k)),k,1.12*pop(w,t0)))
        rng=np.random.default_rng(3)
        for i,p in enumerate([(-1.3,3.35,-.8),(1.35,3.3,-.8),(-1.35,1.75,-.2),(1.4,1.72,-.3),(-.62,3.9,-1.1),(.7,3.95,-1.1),(-.75,2.95,.2),(.8,2.9,.3)]):
            I.append((np.array(p,float),qe(-.25*np.sign(p[0]),0,rng.uniform(-.25,.25)),[1,0,0,2,2,1,0,1][i],1.05*pop(w,4.18+i*.085,.4)))
        u['ins']=I; u['post']=dict(FZ=(7.6-.6*z)*(1-kz)+4.05*kz,DF=.085,EX=1.12,BLM=.42)
    elif n=='longsor':
        S=sim(); f=min(s*30,len(S['p'])-1); i=int(f); u.update(MALAM,lok='malam'); z=ss(0,10.6,s)
        p=S['p'][i]; q=S['q'][i]; u['ins']=[(p[j],q[j],S['k'][j],S['s'][j]) for j in range(p.shape[1-1]) if p[j][1]<5.4]
        u.update(CP=(.6*sin(s*.16)-.1,2.45+.35*z,6.6+.7*z),CT=(0,1.66+.08*z,-.6),CLK=2*pi*(3.2+s*.8),MG=(1.28,-9,.55))
        lk=.35*sin(s*2.1)*(1-ss(6,8,s)); u['HM']=ey(lk,-.12+.10*z,.1*sin(s*1.4)); u['BL']=max(kedip(t),.42*ss(5.7,6.6,s)); u['BR']=1.; u['MO']=-2. if s<3.2 else -1.
        u.update(HL=(-.62,.35+.25*sin(s*7)*(s<4),.95),HR=(.62,.35+.25*cos(s*7)*(s<4),.95)); u['post']=dict(FZ=7.2+.7*z,DF=.06,EX=1.12,BLM=.38)
    elif n=='jalan':
        z=min(s/5.4,1); b=.02*sin(t*17)+.02*sin(t*5.3)
        u.update(lok='jalan',hdr='jalan',SD=nm([.45,.75,.65]),SC=np.array([.36,.42,.85]),AMB=(.1,.1,.14),FC=(.115,.062,.13),FD=.048,FS=6.,GB=0.,WALL=(0,0,0),OUT=1.,FRM=1.,PL=(.4,4.3,.9),PC=(1.3,2.2,6.),CB=(0,1.02+b*.4,-.36),
          HL=(-.5,.58,1.12),HR=(.5,.58,1.12),CP=kf(s,[(0,(5.1,1.75,7.6)),(5.4,(3.7,2.35,6.7))]),CT=kf(s,[(0,(-.1,2.0,-.2)),(5.4,(-.1,2.45,-.2))]),CF=2.35)
        a=kf(s,[(0,(.12,.0)),(1.6,(.12,.02)),(2.3,(.30,-.16)),(4,(.32,-.2))]); u['HM']=ey(a[0],a[1],.04*sin(t*2)); u['BL']=max(kedip(t+.3),.3); u['BR']=1.; u['MO']=-1.
        I=[]
        for j in range(9):
            an=j/9*2*pi+t*.95; r=1.32+.12*sin(j*2.1); y=3.75+.26*sin(j*1.7+t*1.6)+.12*(j%2); I.append((np.array([r*cos(an),y,-.45+r*.75*sin(an)]),qe(.55+.3*sin(j+t),.1*sin(t*2+j),.2*sin(t*1.4+j*2)),[0,1,2][j%3],.74*pop(s,1.55+j*.09,.45) if j else .74*pop(s,.1)))
        u['ins']=I; u['post']=dict(FZ=8.4-1.1*z,DF=.07,EX=1.12,BLM=.42)
    elif n=='pagi':
        u.update(PAGI,lok='pagi'); sr=s; s=np.interp(s,[0,4.35,6.0,10.9,12.2,14.0,15.1],[0,4.35,5.2,5.9,7.1,9.0,9.75]); z=sr/15.1; hot=ss(-.0,.0001,s)
        u.update(CP=kf(sr,[(0,(-.55,2.5,7.0)),(10.5,(.45,2.3,6.5)),(15.1,(.55,2.2,5.7))]),CT=kf(sr,[(0,(0,1.75,-.5)),(10.5,(0,1.6,-.5)),(15.1,(.1,1.55,-.6))]))
        cl=ss(5.9,6.7,s); u['LP']=.28-1.84*cl; u['SCR']=1-ss(6.2,6.6,s); u['CLK']=2*pi*(.1+s*.02) if s<6.6 else 2*pi*(.232+.4333*ss(6.8,8.6,s))
        # kubus AI menyedot notifikasi (kubus = notif kecil bercahaya)
        I=[]; cu=kf(s,[(0,(0,3.05,-.25)),(4.35,(0,3.05,-.25)),(5.15,(-.98,.33,.95)),(12,(-.98,.33,.95))]); land=ss(4.35,5.15,s)
        for j in range(26):
            t0=.35+j*.155; a=j*2.4; p0=np.array([1.5*cos(a)*(.75+.35*sin(j*1.3)),1.9+1.75*((j*.618)%1),-.6+.8*sin(a)]); k=np.clip((s-t0)/.62,0,1)**2.2; r=(p0-cu); an=k*3.2; r=np.array([r[0]*cos(an)-r[2]*sin(an),r[1],r[0]*sin(an)+r[2]*cos(an)])*(1-k); sc=.78*(1-k**3)
            if k<1: I.append((cu+r+[0,.05*sin(t*2+j),0],qe(.3*sin(j)+k*5,k*4,.2*sin(j*2)),[1,0,2,0,1][j%5],sc))
        u['ins']=I[:]; u['ku']=(cu,1.-.12*land,land)
        lk=kf(s,[(0,(0,-.32)),(4.3,(0,-.32)),(5.2,(0,.12)),(6.6,(0,.15)),(7.2,(.42,.12)),(8.2,(.05,.0)),(12,(.05,-.02))]); hl=ss(5.6,6.6,sr)*ss(10.8,9.6,sr); u['HM']=ey(lk[0]-.38*hl*(1+.25*sin(t*1.7)),lk[1]+.12*hl,.05*sin(t*1.2))
        mg=kf(s,[(0,(1.28,0,.55)),(7.3,(1.28,0,.55)),(8.5,(.50,.62,.02)),(8.9,(.36,.93,.0)),(9.7,(.36,.93,.0)),(10.5,(.5,.55,.1)),(12,(.5,.55,.1))]); u['MG']=mg
        g=kf(s,[(0,(.42,.17,1.12)),(6.6,(.42,.17,1.12)),(7.3,(1.52,.26,1.62)),(12,(1.52,.26,1.62))]); 
        if s>7.3: g=mg-np.array([0,0,-1.])+[.27,.24,.02]
        l=kf(s,[(0,(-.42,.17,1.12)),(5.4,(-.42,.17,1.12)),(5.9,(-.4,.95,1.75)),(6.6,(-.4,.22,1.35)),(7.6,(-.45,.17,1.1))]); u['HR']=g; u['HL']=l
        u['BL']=max(kedip(t+.8),ss(8.9,9.1,s)*ss(10.0,9.75,s)); u['BR']=.6; u['MO']=1.; 
        if s<4: u['MO']=-2.
        u['post']=dict(FZ=7.2-1.1*z,DF=.075,EX=.92,BLM=.16)
    elif n=='bongkar':
        u.update(PAGI,lok='makro'); q=s; t0=.55; F=np.zeros(12)
        order=[6,7,3,0,1,4,5,2,11,10,8,9]
        for i,k in enumerate(order): F[k]=ss(4.35+i*.36,4.35+i*.36+.22,s)
        F=np.maximum(F,ss(2.95,2.72,s)); u['FX']=F; an=-.35+.75*ss(-1,10.5,s); u['MS']=max(ss(2.98,2.72,s),pop(s,4.2,.45)); u.update(MG=(-.42,0,0),CP=np.array([.1+4.6*sin(an),2.25,4.6*cos(an)+.1]),CT=np.array([.08,.60,.22]),CF=2.45,FD=.05,FS=5.,CLK=-9.)
        u['post']=dict(FZ=4.75,DF=.085*ss(.3,1,F[10]),EX=.55+.37*F[9],BLM=.2*F[8],ACS=F[9],VG=F[9])
    else:
        u.update(SORE,lok='sore',LP=-1.56,SCR=0.,MG=(9,0,.3),CLK=2*pi*.6); z=ss(0,8,s)
        u.update(CP=(.35-.55*z,2.35,7.7-.3*z),CT=(0,1.62,-.4))
        a=2.95; I=[]
        for j,(k,t0,x) in enumerate(((1,3.3,-1.02),(3,4.2,0),(2,5.15,1.02))):
            h=.42*max(0,sin(np.clip((s-t0)/.42,0,1)*pi)); I.append((np.array([x,.43+h+(.03 if k==3 else 0),1.02+(.12 if k==3 else 0)]),qe(-.16*np.sign(x)+.35*h,-.12,.10*sin(t*3+j)*h*3),k,1.16*pop(s,.12+j*.12)))
        u['ins']=I; lk=kf(s,[(0,(0,.05)),(3.1,(0,.02)),(3.4,(-.42,.16)),(4.0,(-.42,.16)),(4.3,(0,.24)),(4.9,(0,.24)),(5.2,(.42,.16)),(5.9,(.42,.16)),(6.3,(0,.0)),(9,(0,0))])
        u['HM']=ey(lk[0],lk[1],.10*sin(t*1.5)); u['BL']=kedip(t); u['BR']=1.; u['MO']=1. if s<3.1 or s>6. else 0.
        u.update(HL=(-.62,.17,1.0),HR=(.62,.17,1.0)); u['post']=dict(FZ=6.6,DF=.05,EX=.95,BLM=.16)
    for a,d in KILAT:
        if a<=t<a+d: u['FX']=np.zeros(12); u['post']=dict(u['post'],ACS=0.,BLM=0.,VG=0.,DF=0.,EX=u['post']['EX']*.5)
    ku=u.pop('ku',None)
    if ku is not None: L=ku[2]; u['ins'].append((ku[0]+np.array([0,.04*sin(t*2)*(1-L)-.09*L,0]),qe(t*1.1*(1-L)+.5*L,.5*(1-L),.4*(1-L)),4,ku[1]))
    return u
def layar(p,u):   # titik dunia -> piksel 1080x1920
    C=np.array(u['CP'],float); f=nm(np.array(u['CT'])-C); a=nm(np.cross(f,[0,1,0])); b=np.cross(a,f); d=np.array(p)-C; z=d@f; k=u['CF']*960/z; return 540+d@a*k,960-d@b*k,k
