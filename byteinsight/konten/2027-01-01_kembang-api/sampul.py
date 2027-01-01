# latar sampul: frame kembang api + angka yang meletus. python3 sampul.py <src png> <sprite>
import sys; a=sys.argv; exec(open('film.py').read().split("if __name__")[0].replace('os.path.abspath(__file__)',"'"+__import__('os').getcwd()+"/film.py'"))
im=cv2.imread(src+'/0401.jpg').astype('f4')/255; x,y=TR[400,:2]; x-=45; s=1.313; f=cv2.warpAffine(im,np.float32([[s,0,540-(x+8)*s],[0,s,800-y*s]]),(1080,1180),flags=cv2.INTER_CUBIC); f=np.clip(f+.5*(f-cv2.GaussianBlur(f,(0,0),2.5)),0,1)**.85; F=np.zeros((1920,1080,3),'f4'); F[:1180]=f
for X,Y,z in((812,388,80),(225,425,72),(828,530,102),(236,566,86),(868,668,68),(232,700,68)):
    m=tulis('+Rp17.800',z); g=cv2.GaussianBlur(np.pad(m,40),(0,0),12)[...,None]; h,w=g.shape[:2]; taruh(F,g*np.array([.08,.33,1.],'f4')*.9,np.clip(g*.8,0,1),X-w/2,Y-h/2); taruh(F,m[...,None]*np.array([.42,.88,1.],'f4'),m[...,None],X-w/2+40,Y-h/2+40)
cv2.imwrite('../../bahan/kembang-api/cover.jpg',np.clip(F[:1180]*255,0,255).astype('u1'),[1,95])
