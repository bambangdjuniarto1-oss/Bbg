# Narasi (Supertonic 3, lokal). python3 vo.py <outdir> [voice] -> vo.wav + vo.json (waktu per kalimat)
import sys,json,numpy as np,soundfile as sf
from supertonic import TTS
out=sys.argv[1]; voice=sys.argv[2] if len(sys.argv)>2 else 'M1'
# [scene, teks yang dibaca, potongan caption di layar, jeda sesudahnya]
L=[
 ['meja','Setiap dua menit, pekerja tersibuk diganggu notifikasi.',['Setiap dua menit, pekerja tersibuk','diganggu notifikasi.'],.3],
 ['meja','Mulai dari pesan, email, hingga undangan rapat.',['Mulai dari pesan,','email,','hingga undangan rapat.'],.4],
 ['longsor','Riset Maikrosoft mencatat, gangguan itu mencapai dua ratus tujuh puluh lima kali sehari.',['Riset Microsoft mencatat,','gangguan itu mencapai','275 kali sehari.'],.3],
 ['longsor','Pekerja rata-rata menerima seratus tujuh belas email, dan seratus lima puluh tiga pesan per hari.',['Pekerja rata-rata menerima','117 email','dan 153 pesan per hari.'],.55],
 ['jalan','Rapat di atas jam delapan malam juga naik enam belas persen dalam setahun.',['Rapat di atas jam 8 malam','juga naik 16 persen','dalam setahun.'],.6],
 ['pagi','Lalu, seberapa besar bantuan A I? Survei bank sentral Amerika menemukan, penggunanya menghemat sekitar dua koma dua jam per minggu.',['Lalu, seberapa besar bantuan AI?','Survei bank sentral Amerika menemukan,','penggunanya menghemat','sekitar 2,2 jam per minggu.'],.4],
 ['pagi','Itu setara dua puluh enam menit per hari kerja. Cukup untuk secangkir kopi.',['Itu setara 26 menit','per hari kerja.','Cukup untuk secangkir kopi.'],.6],
 ['bongkar','Seluruh gambar dalam laporan ini bukan rekaman kamera, melainkan rumus matematika, yang ditulis Klod Opus lima koma enam.',['Seluruh gambar dalam laporan ini','bukan rekaman kamera,','melainkan rumus matematika','yang ditulis Claude Opus 5.6.'],.55],
 ['akhir','Menurut Anda, tugas mana yang paling layak diserahkan ke A I? Email, laporan, atau rapat?',['Menurut Anda, tugas mana yang','paling layak diserahkan ke AI?','Email, laporan, atau rapat?'],2.2],
]
tts=TTS(); st=tts.get_voice_style(voice); sr=tts.sample_rate
t=.35; buf=[np.zeros(int(t*sr))]; J=[]
for sc,say,cap,gap in L:
    w,_=tts.synthesize(say,voice_style=st,lang='id',total_steps=16,speed=1.19); w=np.squeeze(w)
    a=np.where(np.abs(w)>.012)[0]; w=w[max(0,a[0]-int(.03*sr)):a[-1]+int(.08*sr)]
    J.append(dict(scene=sc,t0=round(t,3),t1=round(t+len(w)/sr,3),say=say,cap=cap)); buf+= [w,np.zeros(int(gap*sr))]; t+=len(w)/sr+gap
sf.write(f'{out}/vo.wav',np.concatenate(buf),sr); json.dump(dict(dur=round(t,3),lines=J),open(f'{out}/vo.json','w'),ensure_ascii=False,indent=1); print(voice,round(t,2))
