# Narasi (Supertonic 3, lokal). python3 vo.py <outdir> [voice] -> vo.wav + vo.json (waktu per kalimat)
import sys,json,numpy as np,soundfile as sf
from supertonic import TTS
out=sys.argv[1]; voice=sys.argv[2] if len(sys.argv)>2 else 'M1'
# [scene, teks yang dibaca, potongan caption di layar, jeda sesudahnya]
L=[
 ['laut','Laut ini nggak pernah ada.',['Laut ini nggak pernah ada.'],.35],
 ['laut','Nggak ada kamera. Semuanya kode, ditulis A I.',['Nggak ada kamera.','Semuanya kode, ditulis AI.'],.45],
 ['rilis','Namanya Klod Opus lima koma enam.',['Namanya Claude Opus 5.6.'],.2],
 ['rilis','Dirilis Antropik dua puluh satu Desember, dengan harga yang sama seperti versi sebelumnya.',['Dirilis Anthropic 21 Desember,','harganya sama seperti versi sebelumnya.'],.5],
 ['komputer','Tes pertama: bikin komputer virtual di dalam brauser. Waktunya cuma sepuluh menit.',['Tes pertama: bikin komputer virtual','di dalam browser.','Waktunya cuma 10 menit.'],.25],
 ['komputer','Versi lama menyerah. Opus lima koma enam berhasil di tiga dari lima percobaan.',['Versi lama menyerah.','Opus 5.6 berhasil','di 3 dari 5 percobaan.'],.5],
 ['puzzle','Tes kedua: menyusun pazel pakai maus, tanpa lihat gambar contohnya.',['Tes kedua: menyusun puzzle pakai mouse,','tanpa lihat gambar contohnya.'],.25],
 ['puzzle','Versi lama nggak pernah selesai. Yang baru, selesai lima dari lima.',['Versi lama nggak pernah selesai.','Yang baru, selesai 5 dari 5.'],.5],
 ['skor','Di indeks kecerdasan Artifisial Analisis, skornya enam puluh lima. Paling tinggi di antara pesaingnya.',['Di indeks kecerdasan Artificial Analysis,','skornya 65.','Paling tinggi di antara pesaingnya.'],.5],
 ['tapi','Tapi dia bukan juara di semua hal. Untuk otomasi bisnis, Jéminai empat Neon masih unggul.',['Tapi dia bukan juara di semua hal.','Untuk otomasi bisnis,','Gemini 4 Neon masih unggul.'],.35],
 ['tapi','Dan sebagian besar angka ini datang dari Antropik sendiri.',['Dan sebagian besar angka ini','datang dari Anthropic sendiri.'],.5],
 ['akhir','Jadi, kerjaanmu berani kamu serahkan ke A I? Jawab: berani, atau belum.',['Jadi, kerjaanmu berani','kamu serahkan ke AI?','Jawab: BERANI atau BELUM.'],1.6],
]
tts=TTS(); st=tts.get_voice_style(voice); sr=tts.sample_rate
t=.35; buf=[np.zeros(int(t*sr))]; J=[]
for sc,say,cap,gap in L:
    w,_=tts.synthesize(say,voice_style=st,lang='id',total_steps=16,speed=1.19); w=np.squeeze(w)
    a=np.where(np.abs(w)>.012)[0]; w=w[max(0,a[0]-int(.03*sr)):a[-1]+int(.08*sr)]
    J.append(dict(scene=sc,t0=round(t,3),t1=round(t+len(w)/sr,3),say=say,cap=cap)); buf+= [w,np.zeros(int(gap*sr))]; t+=len(w)/sr+gap
sf.write(f'{out}/vo.wav',np.concatenate(buf),sr); json.dump(dict(dur=round(t,3),lines=J),open(f'{out}/vo.json','w'),ensure_ascii=False,indent=1); print(voice,round(t,2))
