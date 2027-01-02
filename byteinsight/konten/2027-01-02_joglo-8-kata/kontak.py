import sys,glob,os,numpy as np,cv2; from baca import exr
aces=lambda x:np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1); I=[]
for p in sorted(glob.glob(sys.argv[2])): i=cv2.resize((aces(exr(p)['C']*1.1)**(1/2.2)*255).astype('u1')[...,::-1],(150,267),interpolation=3).copy(); cv2.putText(i,os.path.basename(p)[-10:-4],(4,16),0,.5,(0,255,255),1); I.append(i)
n=13; I+=[I[0]*0]*((-len(I))%n); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
