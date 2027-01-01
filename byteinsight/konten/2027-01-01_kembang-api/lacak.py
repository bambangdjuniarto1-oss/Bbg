# lacak puncak gedung peluncur di tiap frame -> lacak.npy (x, y, skala, kecerahan) dalam piksel video asli. python3 lacak.py <dir png>
import sys,cv2,glob,numpy as np
F=sorted(glob.glob(sys.argv[1]+'/*.png')); P=np.array([130.,520.]); i0=59; g=[cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2GRAY) for f in F]; n=len(F); M=[None]*n
def gerak(a,b):
    m=np.zeros_like(a); m[530:,:]=255; p=cv2.goodFeaturesToTrack(a,500,.01,8,mask=m); q,s,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(25,25),maxLevel=4); r,s2,_=cv2.calcOpticalFlowPyrLK(b,a,q,None,winSize=(25,25),maxLevel=4)
    ok=(s[:,0]>0)&(np.abs(p-r).max((1,2))<1); A,_=cv2.estimateAffinePartial2D(p[ok],q[ok],ransacReprojThreshold=2); return np.vstack([A,[0,0,1]])
M[i0]=np.eye(3)
for i in range(i0+1,n): M[i]=gerak(g[i-1],g[i])@M[i-1]
for i in range(i0-1,-1,-1): M[i]=gerak(g[i+1],g[i])@M[i+1]
o=[]
for i in range(n):
    x,y,_=M[i]@[*P,1]; s=np.hypot(M[i][0,0],M[i][1,0]); a=g[i][max(0,int(y-180*s)):max(int(y),1),max(0,int(x-60*s)):max(1,int(x+60*s))]; o.append((x,y,s,a.mean() if a.size else 0))
np.save(sys.argv[1]+'/lacak.npy',np.array(o)); T=[]
for i in (0,150,300,400,470,520,541): a=cv2.imread(F[i]); cv2.circle(a,(int(o[i][0]),int(o[i][1])),12,(0,255,0),3); T.append(cv2.resize(a,(270,480)))
cv2.imwrite(sys.argv[1]+'/cek.jpg',np.hstack(T)); print(np.array(o)[::60].round(1).tolist())
