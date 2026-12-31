# Narasi (Supertonic 3, lokal). python3 vo.py <outdir> [voice] -> vo.wav + vo.json (waktu per kalimat)
import sys,json,numpy as np,soundfile as sf
from supertonic import TTS
out=sys.argv[1]; voice=sys.argv[2] if len(sys.argv)>2 else 'M1'
# [scene, teks yang dibaca, potongan caption di layar, jeda sesudahnya]
L=[
 ['meja','Tiap dua menit, ada aja yang ganggu.',['Tiap 2 menit,','ada aja yang ganggu.'],.3],
 ['meja','Chat masuk. Email masuk. Rapat dadakan.',['Chat masuk.','Email masuk.','Rapat dadakan.'],.5],
 ['longsor','Riset Maikrosoft: pekerja yang paling sibuk, diganggu dua ratus tujuh puluh lima kali sehari.',['Riset Microsoft:','pekerja yang paling sibuk','diganggu 275 kali sehari.'],.25],
 ['longsor','Yang biasa aja, tetap nerima seratus tujuh belas email, dan seratus lima puluh tiga chat.',['Yang biasa aja,','tetap nerima 117 email','dan 153 chat.'],.6],
 ['jalan','Pantesan, badan udah di jalan pulang. Kepala, masih di kantor.',['Pantesan, badan udah','di jalan pulang.','Kepala, masih di kantor.'],.6],
 ['pagi','Terus, A I bisa bantu apa? Survei di Amerika: pemakainya hemat sekitar dua koma dua jam seminggu.',['Terus, AI bisa bantu apa?','Survei di Amerika:','pemakainya hemat','sekitar 2,2 jam seminggu.'],.4],
 ['pagi','Itu kira-kira dua puluh enam menit tiap hari kerja. Cukup buat ngopi, tanpa buka laptop.',['Itu kira-kira 26 menit','tiap hari kerja.','Cukup buat ngopi,','tanpa buka laptop.'],.6],
 ['bongkar','Oh ya. Kopi ini nggak nyata. Semua gambar di video ini rumus matematika, ditulis Klod Opus lima koma enam.',['Oh ya, kopi ini nggak nyata.','Semua gambar di video ini','rumus matematika,','ditulis Claude Opus 5.6.'],.55],
 ['akhir','Jadi, kerjaan apa yang paling pengen kamu lempar ke A I? Email, laporan, atau rapat?',['Jadi, kerjaan apa yang','paling pengen kamu lempar ke AI?','Email, laporan, atau rapat?'],2.2],
]
tts=TTS(); st=tts.get_voice_style(voice); sr=tts.sample_rate
t=.35; buf=[np.zeros(int(t*sr))]; J=[]
for sc,say,cap,gap in L:
    w,_=tts.synthesize(say,voice_style=st,lang='id',total_steps=16,speed=1.19); w=np.squeeze(w)
    a=np.where(np.abs(w)>.012)[0]; w=w[max(0,a[0]-int(.03*sr)):a[-1]+int(.08*sr)]
    J.append(dict(scene=sc,t0=round(t,3),t1=round(t+len(w)/sr,3),say=say,cap=cap)); buf+= [w,np.zeros(int(gap*sr))]; t+=len(w)/sr+gap
sf.write(f'{out}/vo.wav',np.concatenate(buf),sr); json.dump(dict(dur=round(t,3),lines=J),open(f'{out}/vo.json','w'),ensure_ascii=False,indent=1); print(voice,round(t,2))
