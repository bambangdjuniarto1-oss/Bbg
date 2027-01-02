# 233 ribu tapak bangunan -> mesh ringkas.  python3 bangunan.py <folder data>
import sys,pickle,numpy as np,shapely,cv2
from kamera import kam
D=sys.argv[1]; X,Y=107.7121,-6.9575; kx=111320*np.cos(np.radians(Y)); ky=110574; B=pickle.load(open(D+'/b.pkl','rb')); G=shapely.from_wkb(np.array([b['geometry'] for b in B],object)); G=shapely.transform(G,lambda a:np.c_[(a[:,0]-X)*kx,(a[:,1]-Y)*ky])
C=shapely.get_coordinates(shapely.centroid(G)); A=shapely.area(G); ok=np.zeros(len(G),bool)
TT=np.linspace(100,102.6,4) if len(sys.argv)>2 else np.arange(0,27.6,1.5)
for t in TT:
    p,R=kam(t); q=C-p[:2]; f=-R[:2,2]/np.linalg.norm(R[:2,2]); z=q@f; x=q@R[:2,0]; ok|=(z>(40 if t>=100 else 120))&(np.abs(x)<z*np.tan(np.radians(18.6))+60)&(z<7200)
st=np.array([b['class']=='stadium' for b in B]); ok&=~st&(A>9)&~((np.abs(C[:,0]+6)<116)&(np.abs(C[:,1]+9)<152)); jab=np.array([(b['names'] or {}).get('primary','')=='Masjid Raya Al-Jabbar' for b in B]); print('jabbar',np.round(shapely.get_coordinates(G[jab][0])[:5]) if jab.any() else None); ok&=~jab
E=sum(1 for o,b in zip(ok,B) if o); print('bangunan dipakai',E); ix=np.where(ok)[0]; rng=np.random.default_rng(5); O=D+('/o2' if len(sys.argv)>2 else '/o')
r=np.zeros((2000,2000),'u1')
for g in G[(np.abs(C)<1000).all(1)]:
    for p in shapely.get_parts(g): cv2.fillPoly(r,[np.int32(np.c_[p.exterior.coords.xy[0],p.exterior.coords.xy[1]]*np.array([1,-1])+1000)],255)
np.save(O+'/raster_b.npy',r)
R=shapely.oriented_envelope(G[ix]); a=A[ix]; kecil=(a<420)&(shapely.get_num_coordinates(R)==5); h=np.where(a<60,rng.uniform(2.6,3.6,len(a)),np.where(a<420,rng.choice([3.4,3.8,6.6,7.2,9.6],len(a),p=[.3,.2,.27,.18,.05]),np.where(a<3000,rng.uniform(6,13,len(a)),rng.uniform(9,16,len(a))))); dt=np.array([B[i]['height'] or (B[i]['num_floors'] or 0)*3.4 for i in ix],float); h=np.where(dt>2,np.minimum(dt,60),h)
q=shapely.get_coordinates(R[kecil]).reshape(-1,5,2)[:,:4]; s=np.linalg.norm(q[:,1]-q[:,0],axis=1)<np.linalg.norm(q[:,2]-q[:,1],axis=1); q[s]=np.roll(q[s],-1,axis=1)   # sisi 0-1 selalu terpanjang
e1=q[:,1]-q[:,0]; e2=q[:,2]-q[:,1]; ar=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]; q[ar<0]=q[ar<0][:,[1,0,3,2]]
np.savez(O+'/bang.npz',q=q.astype('f4'),h=h[kecil].astype('f4'),hb=h[~kecil].astype('f4')); pickle.dump([np.array(shapely.simplify(shapely.get_parts(g)[0],.6).exterior.coords)[:-1].astype('f4') for g in G[ix][~kecil]],open(O+'/besar.pkl','wb')); print('kecil',kecil.sum(),'besar',(~kecil).sum())
