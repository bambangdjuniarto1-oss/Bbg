# python3 dentum.py <video> -> dentum.json (detik tiap dentuman di video asli)
# dentuman = lonjakan serempak di >=2 pita frekuensi; dibandingkan dengan derau acak sebagai pembanding
import numpy as np,subprocess,sys
from scipy.signal import find_peaks,butter,sosfiltfilt
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def hit(a,p,nb=2,dist=8):
    P=[]
    for lo,hi in((150,500),(500,1500),(1500,4000),(4000,10000)):
        x=sosfiltfilt(butter(4,[lo,hi],'band',fs=24000,output='sos'),a); e=np.sqrt(np.convolve(x*x,np.ones(240)/240,'same'))[::120]; d=20*np.log10(e+1e-6); P.append(find_peaks(d,prominence=p,distance=dist)[0])
    al=np.sort(np.concatenate(P)); out=[]; i=0
    while i<len(al):
        j=i
        while j<len(al) and al[j]-al[i]<=4: j+=1
        if j-i>=nb: out.append(al[i:j].mean()); i=j
        else: i+=1
    return np.array(out)/200
import json; h=hit(a,6,3); n=np.random.default_rng(1).standard_normal(len(a)).astype('f4')*a.std(); print('video',len(h),'| derau pembanding',len(hit(n,6,3))); json.dump([round(float(x),3) for x in h],open('dentum.json','w'))
