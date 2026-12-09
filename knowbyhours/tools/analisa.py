#!/usr/bin/env python3
"""Editor video gaya "analisa bola": label nama ala game PS yang mengikuti pemain, cincin sorot di kaki,
panah arah serangan (animasi), caption, slow-mo, freeze + zoom. Output 1080x1920 mp4 (H.264 sementara, audio ikut).
Hasilnya lalu dibungkus stabilo/reel-full.js (logo, kredit, bubble hook, end card, HEVC <3MB).

  python3 tools/analisa.py <cfg.json> <out.mp4>

cfg = {
  "src": "bahan/.../clip.mp4", "fps": 30,
  "tracks": {"nama": {"start": f, "box": [x,y,w,h], "end": f}, ...}   # di koordinat video sumber; CSRT maju/mundur
  "timeline": [{"a": f0, "b": f1, "speed": 1|0.5}, {"freeze": f, "dur": 0.8, "zoom": 1.5, "on": "track" | "center": [x,y]}, ...],
  "tags":   [{"track": "nama", "text": "FERMÍN", "a": f0, "b": f1, "ring": true}],
  "arrows": [{"a": f0, "b": f1, "from": "track"|[x,y], "to": [dx,dy] (relatif ke from) | [x,y], "rel": true, "bend": 0.2}],
  "captions": [{"a": f0, "b": f1, "text": "INTO THE <hl>BOX</hl>"}]
}
Frame di tags/arrows/captions = nomor frame SUMBER (freeze memakai frame-nya sendiri).
"""
import json, os, re, subprocess, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, 'stabilo/fonts/Anton-Regular.ttf')
FONT2 = os.path.join(ROOT, 'stabilo/fonts/Archivo-ExtraBold.ttf')
Y, K, W = (255, 225, 77), (11, 11, 12), (255, 255, 255)
OW, OH = 1080, 1920

cfg = json.load(open(sys.argv[1])); OUT = sys.argv[2]
cap = cv2.VideoCapture(cfg['src']); frames = []
while True:
    ok, f = cap.read()
    if not ok: break
    frames.append(f)
SH, SW = frames[0].shape[:2]; S = OW / SW
fps = cfg.get('fps', 30)

# ---------- tracking (CSRT), dihaluskan ----------
def track(t):
    out = {t['start']: list(t['box'])}
    for end in ([t['end']] if isinstance(t['end'], int) else t['end']):
        step = 1 if end > t['start'] else -1
        tr = cv2.TrackerCSRT_create(); tr.init(frames[t['start']], tuple(t['box']))
        for i in range(t['start'] + step, end + step, step):
            ok, b = tr.update(frames[i])
            if ok: out[i] = [int(v) for v in b]
    ks = sorted(out); arr = np.array([out[k] for k in ks], float)
    sm = np.array([arr[max(0, i - 3):i + 4].mean(0) for i in range(len(arr))])
    return {k: sm[i] for i, k in enumerate(ks)}
TR = {n: track(t) for n, t in cfg.get('tracks', {}).items()}
def box(n, f):
    d = TR[n]
    if f in d: return d[f]
    k = min(d, key=lambda x: abs(x - f)); return d[k]

def font(sz, bold=False): return ImageFont.truetype(FONT2 if bold else FONT, sz)

# ---------- elemen gambar (koordinat output) ----------
def draw_tag(im, x, y, text, alpha=1.0):
    """label nama di atas kepala: teks Anton putih bergaris hitam + segitiga kuning menunjuk ke bawah"""
    d = ImageDraw.Draw(im); f = font(56)
    tw = d.textlength(text, font=f)
    ty = y - 108
    d.text((x - tw / 2, ty), text, font=f, fill=W + (int(255 * alpha),), stroke_width=5, stroke_fill=K + (int(255 * alpha),))
    tri = [(x - 17, y - 34), (x + 17, y - 34), (x, y - 10)]
    d.polygon([(px, py + 3) for px, py in tri], fill=K + (int(200 * alpha),))
    d.polygon(tri, fill=Y + (int(255 * alpha),))

def draw_ring(im, cx, cy, w, ph):
    d = ImageDraw.Draw(im); r = w * 0.95
    for k, a in ((1.0, 230), (1.35 + 0.15 * np.sin(ph), 110)):
        rr = r * k
        d.ellipse([cx - rr, cy - rr * 0.38, cx + rr, cy + rr * 0.38], outline=Y + (a,), width=5)

def bez(p0, p2, bend, n=60):
    p0, p2 = np.array(p0, float), np.array(p2, float); m = (p0 + p2) / 2; v = p2 - p0
    p1 = m + np.array([-v[1], v[0]]) * bend
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2

def draw_arrow(im, p0, p2, prog, bend=0.18):
    pts = bez(p0, p2, bend); n = max(2, int(len(pts) * prog)); pts = pts[:n]
    d = ImageDraw.Draw(im)
    # garis putus-putus: bayangan hitam lalu kuning
    for col, wd in ((K + (170,), 15), (Y + (255,), 9)):
        for i in range(0, n - 1, 4):
            seg = [tuple(pts[i]), tuple(pts[min(i + 2, n - 1)])]
            d.line(seg, fill=col, width=wd)
    a, b = pts[-2], pts[-1]; v = b - a; v = v / (np.linalg.norm(v) + 1e-6); nv = np.array([-v[1], v[0]])
    tip = b + v * 22
    head = [tuple(tip), tuple(b - v * 18 + nv * 22), tuple(b - v * 18 - nv * 22)]
    d.polygon([(x + 3, y + 3) for x, y in head], fill=K + (170,))
    d.polygon(head, fill=Y + (255,))

def draw_caption(im, text, t_in):
    """caption bawah: Anton, putih bergaris hitam; <hl>kata</hl> jadi kotak kuning teks hitam. Muncul dengan naik sedikit."""
    d = ImageDraw.Draw(im); f = font(76)
    parts = re.split(r'(<hl>.*?</hl>)', text); segs = []
    for p in parts:
        if not p: continue
        hl = p.startswith('<hl>'); segs.append((re.sub('</?hl>', '', p), hl))
    widths = [d.textlength(s, font=f) + (24 if hl else 0) for s, hl in segs]
    total = sum(widths); x = (OW - total) / 2
    e = min(1, t_in / 0.18); y = 1470 + (1 - e) * 30; al = int(255 * e)
    for (s, hl), wd in zip(segs, widths):
        if hl:
            d.rectangle([x, y + 4, x + wd, y + 100], fill=Y + (al,))
            d.text((x + 12, y), s, font=f, fill=K + (al,))
        else:
            d.text((x, y), s, font=f, fill=W + (al,), stroke_width=6, stroke_fill=K + (al,))
        x += wd

def pt(p, f):
    if isinstance(p, str):
        b = box(p, f); return [(b[0] + b[2] / 2) * S, (b[1] + b[3]) * S]
    return [p[0] * S, p[1] * S]

def overlay(base_bgr, f, t_global, zoom=None):
    img = cv2.resize(base_bgr, (OW, OH), interpolation=cv2.INTER_LANCZOS4)
    im = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).convert('RGBA')
    lay = Image.new('RGBA', (OW, OH), (0, 0, 0, 0))
    for r in cfg.get('arrows', []):
        if r['a'] <= f <= r['b']:
            p0 = pt(r['from'], f); p2 = [p0[0] + r['to'][0] * S, p0[1] + r['to'][1] * S] if r.get('rel', True) else pt(r['to'], f)
            if r.get('lift'): p0 = [p0[0], p0[1] - r['lift'] * S]
            draw_arrow(lay, p0, p2, min(1, (f - r['a'] + 1) / max(1, r.get('grow', 12))), r.get('bend', .18))
    for g in cfg.get('tags', []):
        if g['a'] <= f <= g['b']:
            b = box(g['track'], f); cx = (b[0] + b[2] / 2) * S
            if g.get('ring'): draw_ring(lay, cx, (b[1] + b[3]) * S, b[2] * S * .75, t_global * 6)
            draw_tag(lay, cx, b[1] * S, g['text'], min(1, (f - g['a'] + 1) / 6))
    im = Image.alpha_composite(im, lay)
    if zoom:  # freeze-zoom: crop di sekitar titik lalu besarkan
        z, cx, cy = zoom; w, h = OW / z, OH / z
        x0 = min(max(0, cx - w / 2), OW - w); y0 = min(max(0, cy - h / 2), OH - h)
        im = im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((OW, OH), Image.LANCZOS)
    cap_l = Image.new('RGBA', (OW, OH), (0, 0, 0, 0))
    for c in cfg.get('captions', []):
        if c['a'] <= f <= c['b']:
            draw_caption(cap_l, c['text'], (f - c['a']) / fps if 'tin' not in c else c['tin'])
    im = Image.alpha_composite(im, cap_l)
    return cv2.cvtColor(np.array(im.convert('RGB')), cv2.COLOR_RGB2BGR)

# ---------- render timeline ----------
tmp = OUT + '.v.mp4'
vw = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{OW}x{OH}', '-r', str(fps), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
audio = []  # (start_s, dur_s, speed) dari sumber
n = 0
for seg in cfg['timeline']:
    if 'freeze' in seg:
        f = seg['freeze']; k = int(seg['dur'] * fps); z = seg.get('zoom', 1)
        for i in range(k):
            e = min(1, i / (k * 0.35)); e = e * e * (3 - 2 * e); zz = 1 + (z - 1) * e
            if seg.get('center'): c = [seg['center'][0] * S, seg['center'][1] * S]
            else:
                c = pt(seg['on'], f) if seg.get('on') else [OW / 2, OH / 2]; c = [c[0], c[1] - 120]
            # freeze: caption memakai frame freeze, waktu masuk dihitung dari awal freeze
            vw.stdin.write(overlay(frames[f], f, n / fps, (zz, c[0], c[1]) if zz > 1.001 else None).tobytes()); n += 1
        audio.append((f / fps, seg['dur'], 'freeze'))
        continue
    a, b, sp = seg['a'], seg['b'], seg.get('speed', 1)
    rep = int(round(1 / sp))
    for f in range(a, b + 1):
        out = overlay(frames[f], f, n / fps)
        for _ in range(rep): vw.stdin.write(out.tobytes()); n += 1
    audio.append((a / fps, (b - a + 1) / fps, sp))
vw.stdin.close(); vw.wait()

# audio: potongan asli; slow-mo pakai atempo, freeze ambil ambience dari titik itu (dipanjangkan tempo 0.5)
fc, ins = [], []
for i, (st, du, sp) in enumerate(audio):
    if sp == 'freeze':
        fc.append(f"[0:a]atrim={st}:{st + du / 2},asetpts=PTS-STARTPTS,atempo=0.5,volume=0.8[a{i}]")
    elif sp == 1:
        fc.append(f"[0:a]atrim={st}:{st + du},asetpts=PTS-STARTPTS[a{i}]")
    else:
        fc.append(f"[0:a]atrim={st}:{st + du},asetpts=PTS-STARTPTS,atempo={sp}[a{i}]")
fc.append(''.join(f'[a{i}]' for i in range(len(audio))) + f'concat=n={len(audio)}:v=0:a=1[aout]')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', cfg['src'], '-i', tmp, '-filter_complex', ';'.join(fc),
                '-map', '1:v', '-map', '[aout]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', OUT], check=True)
os.remove(tmp)
print('ok', OUT, f'{n / fps:.1f}s')
