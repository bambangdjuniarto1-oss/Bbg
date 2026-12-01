import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[1], device="cpu", compute_type="int8", download_root=sys.argv[2])
for f in sys.argv[3:]:
    raw = subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32)/32768
    segs, info = m.transcribe(a, language="en", beam_size=5, word_timestamps=True)
    print("=====", f, flush=True)
    for s in segs: print(' '.join(f"{w.word.strip()}@{w.start:.1f}" for w in s.words), flush=True)
