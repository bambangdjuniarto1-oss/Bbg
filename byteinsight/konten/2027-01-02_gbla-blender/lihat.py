# lihat cepat hasil render.  python3 lihat.py <exr...> <out.jpg>
import sys,numpy as np,cv2; from baca import exr
I=[]
for p in sys.argv[1:-1]:
    r=exr(p); C=np.clip(r['C'],0,None); C=C/(1+.15*C); im=np.clip(C,0,1)**(1/2.2)+(1-r['A'][...,None])*[.12,.12,.22]; I.append((np.clip(im,0,1)[...,::-1]*255).astype('u1'))
cv2.imwrite(sys.argv[-1],np.hstack(I),[1,93])
