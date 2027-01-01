# pilih take, rapikan sunyi, susun -> vo.wav + kata.json (waktu tiap kata)
import sys,json,subprocess,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
tk,out=sys.argv[1:3]; P=sys.argv[3].split(','); GAP=[.35,.4,.4,.45,.4,.5,.4]; SR=48000; T=1.08
a=[np.zeros(int(.1*SR))]
for i,p in enumerate(P):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{tk}/{p}.wav','-af',f'atempo={T}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32); e=np.convolve(abs(x),np.ones(960)/960,'same'); k=np.where(e>.012*max(1,1))[0]; x=x[max(k[0]-1500,0):k[-1]+4000]; x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.12
    # sunyi panjang dipotong jadi maks 0,5 detik
    e=np.convolve(abs(x),np.ones(1440)/1440,'same')<.004; o=[];n=0
    for j in range(0,len(x),480): n=n+480 if e[j:j+480].all() else 0; (o.append(x[j:j+480]) if n<=int(.5*SR) else None)
    a+=[np.concatenate(o),np.zeros(int(GAP[i]*SR))]
v=np.concatenate(a); sf.write(out+'/vo.wav',v,SR); w16=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',out+'/vo.wav','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
W=[(w.word.strip(),round(float(w.start),2),round(float(w.end),2)) for s in WhisperModel('small',compute_type='int8').transcribe(w16,language='id',word_timestamps=True)[0] for w in s.words]
json.dump(W,open(out+'/kata.json','w')); print(len(v)/SR); print(' '.join(f'{a}@{b}' for a,b,c in W))
