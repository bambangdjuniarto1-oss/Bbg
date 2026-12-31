"""Isi frame genap yang tidak dirender (render_frk.sh SPARSE=1) dengan RIFE (ONNX, CPU): tengah dari frame f-1 dan f+1.
Frame kejutan (muncul, kilat, guncang) sudah dirender asli, jadi tidak pernah ditebak.

  FRK_RIFE=rife49.onnx python3 render/interp_frk.py DIR_FULL [S01 S02 ...]
"""
import glob, json, os, sys, time
import cv2, numpy as np, onnxruntime as ort
MODEL = os.environ.get("FRK_RIFE", "/tmp/claude-0/s/657525857306/scratchpad/frk/lib/rife/r49.onnx")
o = ort.SessionOptions(); o.intra_op_num_threads = int(os.environ.get("THREADS", 4)); NET = ort.InferenceSession(MODEL, o, providers=["CPUExecutionProvider"])

def mid(a, b):
    h, w = a.shape[:2]; ph, pw = -h % 32, -w % 32
    f = lambda i: np.pad(i, ((0, ph), (0, pw), (0, 0)), "edge").astype("f4").transpose(2, 0, 1)[None, ::-1].copy() / 255
    r = NET.run(None, {"img0": f(a), "img1": f(b), "timestep": np.array([.5], "f4")})[0][0]
    return (r[::-1].transpose(1, 2, 0)[:h, :w] * 255 + .5).clip(0, 255).astype("u1")

root = sys.argv[1]; miss = 0
for sid in sys.argv[2:] or sorted(os.path.basename(d) for d in glob.glob(f"{root}/S*")):
    a = json.load(open(f"{root}/{sid}/anchors.json")); n = a["n"] + a["tail"]; P = lambda f: f"{root}/{sid}/frames/{f:04d}.png"; t = time.time(); k = 0
    for f in range(1, n + 1):
        if os.path.exists(P(f)): continue
        if not (os.path.exists(P(f - 1)) and os.path.exists(P(f + 1))): miss += 1; continue
        cv2.imwrite(P(f) + ".tmp.png", mid(cv2.imread(P(f - 1)), cv2.imread(P(f + 1)))); os.replace(P(f) + ".tmp.png", P(f)); k += 1
    print(sid, "isi", k, "dari", n, round(time.time() - t), "dtk", flush=True)
print("BOLONG", miss)
