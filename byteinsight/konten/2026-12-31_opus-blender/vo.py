# Narasi dengan VoxCPM2 (Apache-2.0). Suara dirancang dari deskripsi teks, bukan tiruan orang nyata.
# <venv>/python vo.py <ref.wav> <outdir> <take>
import torch,sys,soundfile as sf,os
if not hasattr(torch.jit,'script'): torch.jit.script=lambda f,*a,**k:f
from voxcpm import VoxCPM
REF='Setiap dua menit, pekerja tersibuk diganggu notifikasi. Tapi, ada satu yang janggal di video ini. Perhatikan cangkir kopinya.'
B={'A':'Astronot ini terlepas dari stasiun luar angkasa. Untungnya, dia tidak pernah ada.',
'B':'Adegan ini dibuat oleh Claude Opus lima koma enam, di Blender, aplikasi tiga dimensi yang gratis.',
'C':'Perhatikan layar bawah. AI menulis kode Python, lalu kode itu menyusun bentuk, gerak, dan kamera.',
'D':'Layar atas adalah hasilnya, setelah Blender menghitung bahan, cahaya, dan bayangan.',
'E':'Mau dibahas langkahnya? Tulis Blender, di kolom komentar.'}
if __name__=='__main__':
    ref,o=sys.argv[1:3]; os.makedirs(o,exist_ok=True); torch.set_num_threads(4); m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False)
    for k,b,x in [(k,b,x) for k in sys.argv[3:] for b,x in B.items()]:
        torch.manual_seed(100+int(k)); w=m.generate(text=x,prompt_wav_path=ref,prompt_text=REF,reference_wav_path=ref,cfg_value=2.0,inference_timesteps=12); sf.write(f'{o}/{b}{k}.wav',w,m.tts_model.sample_rate); print('OK',b,k,flush=True)
