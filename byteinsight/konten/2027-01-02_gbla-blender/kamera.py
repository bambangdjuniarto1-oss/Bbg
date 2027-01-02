# lintasan kamera, dipakai bareng oleh adegan.py dan film.py
import numpy as np
from scipy.interpolate import PchipInterpolator as P
FOV=36.; T_=[0,4.6,19,20.4,23.6,27.5]
KEY=[[129,930,318,-16],[132,845,296,-16],[143,715,258,-10],[145,690,250,-4],[158,455,150,42],[164,425,140,44]]   # azimut, jarak, tinggi, z bidik
F=P(T_,np.array(KEY,float),axis=0)
def smooth(t): return np.mean([F(np.clip(t+d,0,27.5)) for d in np.linspace(-.9,.9,13)],axis=0)
def kam(t):
    if t>=100: u=(t-100)/2.6; az,d,h,tz=139-3.4*u,800-14*u,96+4*u,-132.   # kamera kedua: rendah di atas tol
    else: az,d,h,tz=smooth(t)
    a=np.radians(az); c=np.array([-5,-10,0.]); p=c+[d*np.sin(a),d*np.cos(a),h]; f=c+[0,0,tz]-p; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,f); return p,np.stack([r,u,-f],1)   # kolom: kanan, atas, belakang
def proj(P3,t,w=1080,h=1920,k=None):
    p,R=k or kam(t); q=(P3-p)@R; z=-q[...,2]; fl=w/2/np.tan(np.radians(FOV/2)); zz=np.maximum(z,1e-3); return q[...,0]/zz*fl+w/2,h/2-q[...,1]/zz*fl,z
