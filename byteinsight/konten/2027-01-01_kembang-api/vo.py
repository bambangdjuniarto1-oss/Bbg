# Narasi dengan VoxCPM2 (Apache-2.0). Suara dirancang dari deskripsi teks, bukan tiruan orang nyata.
# <venv>/python vo.py <ref.wav> <outdir> <take>
import torch,sys,soundfile as sf,os
if not hasattr(torch.jit,'script'): torch.jit.script=lambda f,*a,**k:f
import voxcpm.model.voxcpm2 as v2; v2.pick_runtime_dtype=lambda d,c:'float32'   # CPU tanpa bf16: float32 jauh lebih cepat
from voxcpm import VoxCPM
REF='Setiap dua menit, pekerja tersibuk diganggu notifikasi. Tapi, ada satu yang janggal di video ini. Perhatikan cangkir kopinya.'
B={'A':'Satu juta rupiah, terbakar setiap detik.',
'B':'Itu perkiraan biaya kembang api tahun baru, di Bundaran HI.',
'C':'Patokannya, pesta kembang api di Pantai Kuta. Anggaran resminya sembilan ratus juta rupiah, untuk lima belas menit.',
'D':'Di Bundaran HI, kembang api menyala delapan menit. Hitungannya, empat ratus delapan puluh juta rupiah. Dan itu, baru satu gedung.',
'E':'Kalau dua gedung menyala sama lama, totalnya sembilan ratus enam puluh juta rupiah.',
'F':'Setara tiga belas tahun gaji minimum Jakarta. Habis, dalam delapan menit.',
'G':'Menurut Anda, sepadan, atau mubazir?'}
if __name__=='__main__':
    ref,o=sys.argv[1:3]; os.makedirs(o,exist_ok=True); torch.set_num_threads(4); m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False)
    for k,b,x in [(k,b,x) for k in sys.argv[3:] for b,x in B.items()]:
        if os.path.exists(f'{o}/{b}{k}.wav'): continue
        torch.manual_seed(100+int(k)); w=m.generate(text=x,prompt_wav_path=ref,prompt_text=REF,reference_wav_path=ref,cfg_value=2.0,inference_timesteps=12); sf.write(f'{o}/{b}{k}.wav',w,m.tts_model.sample_rate); print('OK',b,k,flush=True)
