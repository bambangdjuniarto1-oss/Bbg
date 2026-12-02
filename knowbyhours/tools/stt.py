import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[1], device="cpu", compute_type="int8", download_root=sys.argv[2])
for f in sys.argv[3:]:
    raw = subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32)/32768
    segs, info = m.transcribe(a, language="id", beam_size=5)
    print("=====", f, flush=True)
    for s in segs: print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}", flush=True)
