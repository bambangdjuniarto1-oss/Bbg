"""Adegan "Persib 2026 dalam angka" (PS6, Bedah Bisnis). Rumus 3K: KAIL (3x juara beruntun, peringkat 7 Asia) -> KEJUTAN (55 laga, 6/6, bintang 5,
11 juta pengikut, 16 brand) -> PELAJARAN (prestasi + bobotoh = brand menempel; tahun yang nggak mulus) -> CTA (momen paling berkesan? follow).
  FRK_LIB=.. FRK_TEX=.. python3 render/scenes_ps6.py -- --scene S01 --out DIR [--res 720x1280] [--samples 2] [--frames a-b]"""
import math, os, random, sys
import bpy
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_frk as F
from scenes_frk import K, E, FM, Q, WF, CAM, EV, R, TAU, TAIL, anim, cam, hud, hsize, pop, bob, sway, fly, shake, flash, confetti, fr, ev, beam, swing, floor_gloss, room
from frk_props import Actor, P, crowd, led, phone, pic, quad, text, model
import world_ps6 as W
TIMELINE = [("S01", 0.00), ("S02", 4.38), ("S03", 5.94), ("S04", 9.74), ("S05", 12.10), ("S06", 15.88), ("S07", 20.80), ("S08", 24.28), ("S09", 26.84), ("S10", 31.54),
            ("S11", 34.06), ("S12", 37.66), ("S13", 40.74), ("S14", 42.66), ("S15", 46.58), ("S16", 48.88), ("S17", 53.42), ("S18", 58.74), ("S19", 62.86), ("S20", 65.60), ("S21", 70.60), ("S22", 72.12)]
END_T = 76.2
K.TIMELINE, K.END_T = TIMELINE, END_T
_cam, _shake, PEND = cam, shake, []
def cam(*a, **k):                                            # guncangan yang dipanggil sebelum kamera ada ditunda sampai kamera dibuat
    c = _cam(*a, **k); [_shake(*x) for x in PEND]; PEND.clear(); return c
def shake(*a): _shake(*a) if "c" in CAM else PEND.append(a)
CF = ("#1E63FF", "#FFC22E", "#F4F2EE", "#6FB4FF", "#0E3FC8")
def M():
    return dict(blue=FM.solid("biru_t", "#1C5CFF", .2, coat=1., em=.75), ice=FM.emit("neon_es", "#7FD0FF", 2.0), navy=FM.solid("navy_t", "#0A1C66", .22, .3, coat=1., em=.12), sil=FM.solid("perak_t", "#D5DDEC", .18, .9, em=.25), grey=FM.solid("abu_t", "#8792AC", .4, em=.35))
def B(k): m = M(); return m[k] if k in m else P(k)
# ---------------------------------------------------------------- dunia
def arena(n, disc=True, mood=1., crowd_=True, jump=.16, em=.30, fog=(60, 900, .55, (.03, .07, .24)), kota=False, seed=3, flood=1., beams=6):
    """stadion malam; mood < 1 = redup/dingin"""
    room(bg=(.006, .012, .045), bloom=(.50, 1.35), exposure=.60); sc = bpy.context.scene; g = sc.compositing_node_group
    if fog: bpy.data.node_groups.remove(g); E.comp(sc, fog, (.50, 1.35), 1.12)
    W.bowl(n, TAIL, crowd_, em * mood, jump, flood * mood, seed, led=2.0 * mood)
    if kota: W.city()
    if disc: W.disc()
    cs = ("#2F7BFF", "#8FD0FF", "#FFC860")
    for i in range(beams):
        a = TAU * (i + .5) / beams; x, y = W.ring(12, a); b = beam((x, y, 34), (x * .1, y * .1, 0), cs[i % 3], 5000 * mood, ang=4.5, L=62); swing(b, n, .16, 1.3, i * 1.1)
def key(e=900, loc=(-5, -9, 7), tgt=(0, 0, 2.4), col=(1, .93, .84), rim=(.35, .58, 1), s=3.):
    """lampu objek: kunci hangat + rim biru kiri-kanan"""
    a = E.area("kunci", loc, tgt, s, e, col); a.visible_camera = False
    for x in (-8, 8): r = E.area("rim", (x, 5, 5), tgt, 2.5, e * .8, rim); r.visible_camera = False
def hall(n, c="#0B1434", bars=True):
    """aula gelap: lantai mengilap, kolom neon biru"""
    room(bg=(.010, .016, .05), bloom=(.45, 1.35), exposure=.45); floor_gloss(c, .10, 70); bm = WF.bmesh.new()
    for i in range(26):
        a = R(10 + 160 * i / 25); x, y = 17 * math.cos(a), 15 * math.sin(a) + 1; WF.box(bm, (x, y, 6), (.9, .9, 12), 0, a); WF.box(bm, (x * .972, y * .972, 6), (.10, .10, 12), 1 + i % 3 // 2, a)
    WF.fin(bm, "kolom", [FM.solid("kolom", "#0E1740", .3, .2, coat=.6), FM.emit("nn2F7BFF", "#2F7BFF", 5), FM.emit("nnFFC22E", "#FFC22E", 5)])
def cheer(pts, n, acts=("wave1", "dance1", "laugh1", "dance2", "wave1"), chs=("mas", "neng", "abang", "cewek", "kaos", "mbak", "bapak"), seed=1, z=.0, sc=1.):
    rnd = random.Random(seed); L = []
    for i, (x, y, rz) in enumerate(pts): L.append(Actor(chs[i % len(chs)], acts[i % len(acts)], (x, y, z), rz, rnd.randrange(200), rnd.uniform(.9, 1.15), sc))
    return L
def count(vals, t0, t1, size, face, side, v, d, sid):
    """angka 3D yang berganti cepat; nilai terakhir menetap"""
    st = (t1 - t0) / max(1, len(vals) - 1); ev(t0, 0, round((t1 - t0) * 30) + 6)
    for i, x in enumerate(vals):
        o = hud(text(f"{sid}{i}", str(x), size, face, side), 0, v, d); a = fr(t0 + i * st); z = fr(t0 + (i + 1) * st)
        if i == len(vals) - 1: pop(o, t0 + i * st, 9)
        else:
            for f, h in ((0, True), (a, False), (z, True)): o.hide_render = h; o.keyframe_insert("hide_render", frame=f)
            for c in o.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if False else []: pass
    return o
def grow(o, t, dur=12):
    """tumbuh dari bawah (skala Z)"""
    ev(t, 0, dur); f = fr(t); s = tuple(o.scale); anim(o, "scale", f, f + dur, (s[0], s[1], .001), s, "out"); return o
def spin(o, n, w=1., z0=0.):
    for f in (1, n + TAIL): o.rotation_euler.z = z0 + w * f / 30; o.keyframe_insert("rotation_euler", frame=f)
def fw(t, n, c, r, col="#FFD15A", k=80, seed=0, size=.5): ev(t, 0, 10); W.firework(fr(t), n, c, r, col, k, seed, size)
def lab(nm, s, sz, face, side, u, v, t, d=3., tilt=(0, 0, 0), t_out=None, sp=0.): o = hud(text(nm, s, hsize(sz, d), B(face), B(side)), u, v, d, tilt); pop(o, t, 9, t_out, sp); return o
def card(nm, img, sz, u, v, t, d=3., tilt=(0, 0, 0), t_out=None, em=.9, alpha=False): o = hud(pic(nm, img, hsize(sz, d), em=em, alpha=alpha), u, v, d, tilt); pop(o, t, 10, t_out); return o

# ---------------------------------------------------------------- ADEGAN
def s01(n):                                                  # Tahun 2026, Persib jadi klub pertama ...
    arena(n, disc=False, kota=True, fog=(150, 2200, .60, (.04, .08, .26)), jump=.25); key(26000, (-30, -50, 50), (0, 0, 8), s=12)
    cam("S01", [(0, (0, 0, 24), -126, 27, 300), (1.1, (0, 0, 12), -106, 40, 205), (1.8, (0, 0, 12), -97, 34, 112), (2.5, (0, 0, 12), -91, 19, 74), (4.38, (0, 0, 12.5), -82, 9, 61)], 24, fill=0)
    a = text("th", "2026", 12.5, B("gold"), B("navy"), loc=(0, 0, .2)); pop(a, .34, 12, None, 1.6); g = pic("lg", "logo", 15, (0, 1, 12.4), em=.95, alpha=True); pop(g, 1.82, 12); confetti(n, 1.84, (0, -6, 20), 130, 1, 22, CF, 13, .28); shake(1.84, .5)
    for i, (t, x, y, z, r, c) in enumerate(((.05, 20, 90, 96, 50, "#FFD15A"), (.12, -70, 60, 105, 46, "#7FC4FF"), (.75, 75, 70, 120, 52, "#FFD15A"), (1.4, -30, 110, 92, 40, "#5C93FF"), (2.1, 46, 90, 78, 32, "#FFD15A"), (2.7, -42, 90, 84, 34, "#9FD4FF"), (3.3, 30, 90, 90, 36, "#5C93FF"), (3.9, -24, 90, 74, 30, "#FFD15A"))): fw(t, n, (x, y, z), r, c, 90, i, 1.1)
def s02(n):                                                  # juara tiga kali beruntun
    arena(n, jump=.25); key(1500); led("fj", "n_juara", 6.3, (0, 4.2, 3.5), 0, 1.0)
    cam("S02", [(4.38, (0, 0, 4.0), -97, 5, 15.5), (5.94, (0, 0, 4.0), -85, 4, 12.6)], 24, fill=1)
    for i, (x, t) in enumerate(((-1.75, 4.41), (1.75, 4.74), (0, 5.20))): o = W.trophy(f"pl{i}", 1.75 if i < 2 else 2.15, (x, -2.0 - (i == 2) * .8, .5)); pop(o, t, 9, None, 3.); confetti(n, t, (x, -2, 2.6), 50, i, 6, CF); shake(t, .07)
    lab("x3", "3X JUARA", .110, "gold", "navy", 0, .60, 4.45, 3., (0, 0, 3), None, 1.5); fw(4.5, n, (-26, 74, 62), 20, "#FFD15A", 70, 3, .6); fw(5.2, n, (26, 74, 66), 22, "#7FC4FF", 70, 4, .6)
def board(rows, y=2.6, w=6.1, z0=.62, gap=.1, em=1.1):
    """papan peringkat bertumpuk: rows = [(tekstur, detik, sisi)] dari atas ke bawah"""
    h = w * 300 / 1600; L = []; z = z0 + (len(rows) - 1) * (h + gap)
    for i, (t, at, sd) in enumerate(rows): o = led(f"bd{i}", t, w, (0, y, z), 0, em); L.append(o); fly(o, at, at + .34, (sd * 16, y, z), (0, y, z), 0, "out"); ev(at, 0, 11); z -= h + gap; [setattr(o, "hide_render", v) or o.keyframe_insert("hide_render", frame=f) for f, v in ((0, True), (max(1, fr(at)), False))]
    return L
def peta(pins, z=.53, w=11.):
    """peta Asia Tenggara menyala di lantai panggung + pin"""
    h = w / Q.asp("peta"); m = FM.image("peta", Q.tx("peta"), .9); b = WF.MB(); X = [(w / 2 * math.cos(a), h / 2 * math.sin(a)) for a in W.ang(64)]; s = 5.9; bm = WF.bmesh.new(); uv = bm.loops.layers.uv.new("UVMap"); f = bm.faces.new([bm.verts.new((s * math.cos(a), s * math.sin(a), z)) for a in W.ang(72)])
    for l in f.loops: l[uv].uv = (.5 + l.vert.co.x / w, .46 + l.vert.co.y / h)
    return WF.fin(bm, "peta", [m])
def s03(n):                                                  # AFC menempatkan Persib di peringkat 7 Asia
    arena(n); key(1100); peta([]); led("jd", "r_judul", 6.3, (0, 2.7, 6.0), 0, 1.1); board([("r7", 9.05, 1), ("r8", 7.0, -1), ("r11", 7.46, 1), ("r17", 7.9, -1)], 2.7)
    cam("S03", [(5.94, (0, 1.5, 3.9), -108, 13, 17), (7.6, (0, 1.5, 3.8), -94, 7, 13.4), (9.0, (0, 1.5, 3.9), -88, 5, 12.8), (9.74, (0, 1.5, 4.2), -87, 4, 11.4)], 24, fill=1)
    shake(9.24, .10); flash(9.24, (0, -1, 5), 1500, (.5, .7, 1)); confetti(n, 9.26, (0, 1, 5), 70, 2, 6, CF); b = W.football((-2.6, -2.2, 1.35), .8); pop(b, 6.5, 10); spin(b, n, 1.5); t = W.trophy("ta", 1.5, (2.4, -2.0, .5)); pop(t, 6.9, 10); spin(t, n, 1.2); lab("p7", "#7 ASIA", .10, "gold", "navy", 0, -.60, 9.3, 3., (0, 0, -3), None, 1.2)
def s04(n):                                                  # di atas klubnya Cristiano Ronaldo
    arena(n, jump=.22); key(1100); w = 5.6; h = w * 300 / 1600; a = led("a7", "r7", w, (0, 0, 3.9), 0, 1.15); b = led("a8", "r8", w, (0, 0, 2.55), 0, 1.0); bm = WF.bmesh.new(); WF.box(bm, (0, .3, 1.45), (4.6, 1.6, 2.1), 0, 0, .08); [WF.box(bm, (0, -.52, z), (4.3, .05, .05), 1) for z in (.75, 1.45, 2.15)]; WF.fin(bm, "tumpu", [B("navy"), FM.emit("nn2F7BFF", "#2F7BFF", 5)]); fly(a, 9.76, 10.06, (0, 0, 9.5), (0, 0, 3.72), 0, "in"); shake(10.06, .16); flash(10.06, (0, -3, 4), 1400, (1, .8, .4)); confetti(n, 10.06, (0, -1, 4), 60, 3, 6, CF); ev(9.76, 0, 16)
    cam("S04", [(9.74, (0, 0, 4.0), -72, -2, 9.6), (10.3, (0, 0, 3.7), -84, 2, 11.4), (12.10, (0, 0, 3.7), -100, 6, 11.8)], 24, fill=1)
    lab("da", "DI ATAS KLUBNYA", .050, "white", "navy", 0, .50, 10.26); lab("rn", "RONALDO", .095, "gold", "navy", 0, .375, 11.26, 3., (0, 0, 2), None, 1.); g = W.football((3.3, -3.4, 1.3), .8); fly(g, 9.9, 11.2, (9, -6, .9), (1.9, -3.2, 1.3), 1.5); spin(g, n, 5)
def s05(n):                                                  # Ini rekap 2026 dalam angka
    hall(n); key(1700, s=4); W.disc(6.0, .5)
    cam("S05", [(12.10, (0, 0, 3.0), -122, 16, 17), (13.6, (0, 0, 3.1), -98, 7, 12.6), (14.9, (0, 0, 3.1), -86, 5, 11.9), (15.88, (0, 0, 3.1), -80, 4, 11.2)], 24, fill=1)
    a = text("r26", "2026", 2.55, B("gold"), B("navy"), loc=(0, -.6, 2.7)); pop(a, 13.62, 12, None, 3.1); r = text("rk", "REKAP", 1.05, B("white"), B("navy"), loc=(0, -.6, 4.95)); pop(r, 12.6, 9); d = text("da", "DALAM ANGKA", .78, B("ice"), B("navy"), loc=(0, -.7, 1.55)); pop(d, 14.96, 10); shake(13.66, .12); confetti(n, 13.66, (0, -1, 4), 90, 5, 7, CF); flash(13.66, (0, -4, 4), 1500, (1, .8, .45))
    for i, (s, c) in enumerate((("55", "blue"), ("6/6", "sil"), ("#7", "gold"), ("16", "blue"), ("3X", "gold"), ("11 JT", "sil"), ("5", "blue"))):
        o = text(f"ob{i}", s, .78, B(c), B("navy")); pop(o, 12.2 + i * .2, 9)
        for f in range(1, n + TAIL + 1, 3): q = TAU * i / 7 + f / 30 * .75; o.location = (3.0 * math.cos(q), 4.0 * math.sin(q) + .6, 2.6 + 2.5 * math.sin(q * 2 + i) * .5 + (i % 2) * 1.4); o.rotation_euler.z = .3 * math.sin(q); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
def s06(n):                                                  # 55 pertandingan, terbanyak di antara klub Indonesia
    arena(n, disc=False); key(2600, (-7, -12, 9), (0, 2, 1), s=4); k = 0; rnd = random.Random(8)
    for r in range(11):
        for c in range(5):
            o = W.football((-3.0 + c * 1.5, -3.2 + r * 1.5, .62), .62); t = 15.92 + k * .021; x, y, z = o.location; fly(o, t, t + .36, (x + rnd.uniform(-2, 2), y + 3, 9 + rnd.random() * 3), (x, y, z), 0, "in"); ev(t, 0, 12); k += 1
            for f in (1, n + TAIL): o.rotation_euler = (f / 30 * -1.2 + k, k * .7, 0); o.keyframe_insert("rotation_euler", frame=f)
    cam("S06", [(15.88, (0, 1.5, 1.6), -112, 30, 19), (17.2, (0, 1.2, 2.0), -96, 22, 15.5), (18.7, (0, 1, 2.2), -88, 17, 14.6), (20.80, (0, 1, 2.2), -76, 14, 14.0)], 24, fill=1)
    count([1, 5, 9, 14, 19, 24, 30, 35, 40, 45, 50, 53, 55], 15.94, 17.06, hsize(.27, 3.), B("gold"), B("navy"), .22, 3., "ct"); shake(17.08, .10); lab("lg", "PERTANDINGAN", .058, "white", "navy", 0, .115, 17.1, 2.9); card("cl", "l55", .20, 0, -.40, 18.0, 2.8, (0, 0, -2)); lab("tb", "TERBANYAK DI INDONESIA", .042, "ice", "navy", 0, .61, 18.74, 2.9); confetti(n, 18.76, (0, 0, 5), 80, 4, 8, CF)
def s07(n):                                                  # 6 kemenangan dari 6 laga fase grup ACL Two
    arena(n, jump=.2); key(1100); w = 2.58; h = w * 620 / 900
    for i in range(6):
        x = (-1.37, 1.37)[i % 2]; z = 1.42 + (2 - i // 2) * (h + .16); o = led(f"m{i}", f"m{i+1}", w, (x, 2.0, z), 0, 1.05); t = 20.96 + i * .16; pop(o, t, 9, None, 2.4)
    cam("S07", [(20.80, (0, 1, 3.9), -106, 8, 15), (22.0, (0, 1, 4.0), -94, 4, 12.8), (24.28, (0, 1, 4.0), -83, 3, 12.2)], 24, fill=1)
    lab("s6", "6/6", .15, "gold", "navy", 0, -.575, 21.94, 2.8, (0, 0, -3), None, 1.6); shake(21.96, .1); lab("ac", "MENANG SEMUA, ACL TWO", .040, "white", "navy", 0, .60, 22.9, 2.9); confetti(n, 21.98, (0, 0, 5), 80, 7, 7, CF); fw(22.0, n, (-24, 74, 64), 20, "#FFD15A", 70, 5, .6); fw(23.3, n, (22, 74, 66), 20, "#7FC4FF", 70, 6, .6)
def s08(n):                                                  # menaklukkan FC Seoul 3-1
    arena(n, disc=False, jump=.3); key(1500, (-6, 34, 8), (0, 50, 2.5)); Y = 52.5; b = W.football((0, 30, .3), .30)
    for t0, t1, p, q, a in ((24.28, 24.95, (1.5, Y - 15, .3), (-2.5, Y + 1.1, 2.0), 1.6),): fly(b, t0, t1, p, q, a, "in"); ev(t0, 0, 24)
    fly(b, 24.96, 25.5, (-2.5, Y + 1.2, 2.0), (-2.3, Y + .9, .3), 0, "in"); 
    for f in (1, n): b.rotation_euler = (-f * .5, 0, f * .1); b.keyframe_insert("rotation_euler", frame=f)
    cheer([(-1.35, Y - 6.4, R(-14)), (1.3, Y - 6.2, R(16)), (.1, Y - 5.6, R(4)), (-2.3, Y - 4.6, R(-20)), (2.5, Y - 4.4, R(22))], n, seed=4); cam("S08", [(24.28, (0, Y, 2.6), -99, 3, 16), (25.0, (-.6, Y, 2.7), -93, 3, 11.5), (26.84, (0, Y, 2.8), -84, 4, 12.5)], 24, fill=1)
    card("sk", "skor", .235, 0, .33, 24.95, 2.8, (0, 0, 0), None, 1.15); shake(24.97, .2); flash(24.97, (0, Y - 3, 4), 1800, (.6, .8, 1)); confetti(n, 24.97, (0, Y - 1, 3), 90, 3, 8, CF); card("sf", "n_seoul", .31, 0, -.34, 25.9, 2.7, (0, 0, 3)); fw(25.0, n, (-22, 128, 50), 18, "#FFD15A", 70, 7, .6); fw(25.9, n, (20, 128, 54), 20, "#7FC4FF", 70, 8, .6)
def s09(n):                                                  # bintang kelima di dada, gelar terbanyak era Liga Indonesia
    arena(n); key(1500, (-5, -9, 8), (0, 0, 3.4)); H = 5.4; j = W.jersey("js", H, (0, 0, .7)); g = pic("lgd", "logo_polos", 1.45, (0, -.98, 3.35), em=.75, alpha=True); ev(26.84, 0, 4)
    for i in range(5):
        t = 27.02 + i * .14 if i < 4 else 27.62; x = (i - 2) * .62; z = 5.02 + .16 * (2 - abs(i - 2)) - .02; b = i == 4; o = W.star(f"bt{i}", .30, (x, -1.02, z)); q = (x + (i - 2) * 1.6, -7.5, z + 2.2); fly(o, t, t + .32, q, (x, -1.02, z), .6, "in"); anim(o, "rotation_euler", fr(t), fr(t) + 12, (0, 4.5, 0), (0, 0, 0), "out"); ev(t, 0, 14); [setattr(o, "hide_render", v) or o.keyframe_insert("hide_render", frame=f) for f, v in ((0, True), (fr(t), False))]; flash(t + .32, (x, -2, z), 160 if not b else 700, (1, .8, .4), .3)
    shake(27.95, .12); confetti(n, 27.96, (0, -1, 5.4), 90, 5, 6, CF)
    for i in range(5): o = pic(f"ty{i}", f"th{i+1}", .37, ((i - 2) * .95, -3.1, .62 + (.16 if i == 4 else 0)), em=.95, alpha=True); pop(o, 29.1 + i * .16, 8)
    cam("S09", [(26.84, (0, -1, 4.9), -104, 3, 5.6), (28.0, (0, -1, 4.7), -92, 2, 6.4), (29.0, (0, -.5, 3.6), -90, 4, 11.6), (31.54, (0, -.5, 3.6), -78, 5, 11.2)], 24, fill=1); lab("gt", "GELAR TERBANYAK", .050, "gold", "navy", 0, .585, 29.5, 2.9); lab("el", "ERA LIGA INDONESIA", .036, "white", "navy", 0, .525, 30.2, 2.9)
def s10(n):                                                  # di luar lapangan angkanya juga ikut naik
    hall(n, "#0A1538"); key(1700, s=4); gl = FM.solid("batang_b", "#1C5CFF", .12, .1, coat=1., em=.9); gd = FM.solid("batang_e", "#FFC23C", .14, .5, coat=1., em=.8); X = []
    for i in range(6): h = .7 + i * i * .13 + i * .2; bm = WF.bmesh.new(); WF.box(bm, (0, 0, h / 2), (.82, .82, h), 0, 0, .05); o = WF.fin(bm, f"bt{i}", [gl if i < 5 else gd], (-2.6 + i * 1.04, 0, 0)); grow(o, 31.75 + i * .2, 14); X.append((-2.6 + i * 1.04, h))
    bm = WF.bmesh.new(); pts = [Vector((x - .2, -.9, h + .7)) for x, h in X]; [W.tube(bm, a, b, .09, .09, 0) for a, b in zip(pts, pts[1:])]; o = WF.fin(bm, "panah", [B("ice")]); pop(o, 32.5, 12); cn = WF.bmesh.new(); WF.cyl(cn, (0, 0, -.35), .34, .0, .75, 24, 0); c = WF.fin(cn, "ujung", [B("ice")], pts[-1] + Vector((.12, 0, .2))); c.rotation_euler.y = R(28); pop(c, 32.7, 9); crowd([(-3.6 + i * .8, 2.4 + (i % 3) * .7, R(-30 + i * 7)) for i in range(10)], n + TAIL, 4, False); cheer([(-2.4, -2.3, R(-14)), (-1.3, -2.5, R(4)), (1.1, -2.4, R(12))], n, ("wave1", "talk1", "laugh1"), seed=7)
    cam("S10", [(31.54, (-.6, 0, 2.2), -116, 5, 12), (32.9, (0, 0, 3.2), -94, 4, 13), (34.06, (.3, 0, 3.6), -82, 5, 12.6)], 24, fill=1); lab("dl", "DI LUAR LAPANGAN", .045, "white", "navy", 0, .62, 31.62); lab("nk", "ANGKANYA NAIK", .060, "gold", "navy", 0, .52, 32.56, 2.9, (0, 0, 3)); confetti(n, 32.8, (2.6, -1, 6), 60, 2, 5, CF)
def s11(n):                                                  # pengikut IG tembus 11 juta, nomor 2 di Asia
    arena(n); key(1300, (-5, -9, 8), (0, 0, 3.4)); p = phone("ig", "ph_ig", 5.6, (0, 0, .75), 0, 1.05); pop(p, 34.08, 12, None, 2.6); rnd = random.Random(3); hm = FM.solid("hati_m", "#FF2C55", .2, coat=1., em=.8); bm = WF.bmesh.new(); V = [(16 * math.sin(a) ** 3 / 17, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 17) for a in W.ang(36)]; f = bm.faces.new([bm.verts.new((x, -.12, z)) for x, z in V]); g = WF.bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v.co, "y", .12) for v in g["geom"] if isinstance(v, WF.bmesh.types.BMVert)]; WF.bmesh.ops.recalc_face_normals(bm, faces=bm.faces); hh = WF.fin(bm, "hati", [hm], (0, 60, -5)).data
    for i in range(34):
        x = rnd.choice((-1, 1)) * rnd.uniform(1.5, 3.4); y = rnd.uniform(-2, 2); o = WF.inst(hh, (x, y, 0), rnd.uniform(.12, .30)); s = rnd.uniform(0, 3.2)
        for fr_ in range(1, n + TAIL + 1, 4): u = ((fr_ / 30 + s) % 3.2) / 3.2; o.location = (x + .25 * math.sin(fr_ / 9 + i), y, .6 + 7 * u); o.keyframe_insert("location", frame=fr_)
    cam("S11", [(34.06, (0, 0, 3.6), -112, 6, 13), (35.4, (0, 0, 3.7), -96, 3, 11.3), (36.5, (0, 0, 3.7), -88, 3, 11.0), (37.66, (0, 0, 3.7), -78, 4, 11.4)], 24, fill=1)
    count(["8 JT", "9 JT", "10 JT", "11 JUTA"], 35.3, 35.76, hsize(.125, 2.7), B("gold"), B("navy"), -.38, 2.7, "ij"); shake(35.78, .1); flash(35.78, (0, -5, 4), 1400, (1, .8, .5)); confetti(n, 35.78, (0, -2, 4), 80, 6, 7, CF); lab("n2", "NOMOR 2 DI ASIA", .050, "white", "navy", 0, -.50, 36.64, 2.7)
SPG = [(-1, 3), (1, 3), (-1, 2), (1, 2), (0, 2), (-1, 1), (1, 1), (0, 1), (-1, 0), (1, 0), (0, 0)]
def tiles(t0, dt, face=True, only=None):
    """16 nama mitra terbang menempel ke jersey (4 baris x 4 kolom)"""
    L = []; w = 1.27; h = w * 300 / 760
    for i in range(16):
        c, r = i % 4, i // 4; x = (c - 1.5) * (w + .07); z = 4.05 - r * (h + .10); y = -1.42 - .04 * (1.5 - abs(c - 1.5)); o = pic(f"sp{i}", f"sp{i+1:02d}", h, (x, y, z), 0, .85, alpha=True); L.append(o)
        if t0 is not None: a = random.Random(i).uniform(0, TAU); q = (x + 7 * math.cos(a), -7, z + 4 * math.sin(a)); fly(o, t0 + i * dt, t0 + i * dt + .30, q, (x, y, z), 0, "in"); ev(t0 + i * dt, 0, 11); [setattr(o, "hide_render", v) or o.keyframe_insert("hide_render", frame=f) for f, v in ((0, True), (fr(t0 + i * dt), False))]
    return L
def s12(n):                                                  # musim ini 16 brand ikut menempel di jersey
    arena(n); key(1400, (-5, -9, 8), (0, 0, 3.4)); W.jersey("js", 6.0, (0, 0, .55)); pic("lgd", "logo_polos", .78, (1.02, -1.16, 4.48), em=.75, alpha=True); tiles(38.36, .085)
    cam("S12", [(37.66, (0, 0, 3.4), -110, 5, 13), (38.6, (0, 0, 3.5), -95, 3, 11.9), (40.74, (0, 0, 3.5), -83, 3, 11.4)], 24, fill=1); lab("l6", "16 BRAND", .100, "gold", "navy", 0, .535, 38.40, 2.9, (0, 0, 2), None, 1.4); lab("mj", "MENEMPEL DI JERSEY", .040, "white", "navy", 0, -.54, 39.5, 2.8); shake(38.42, .08)
def s13(n):                                                  # enam di antaranya pendatang baru
    arena(n, jump=.22); key(1200); w = 2.95; h = w * 300 / 760
    for i in range(6): x = (-1.56, 1.56)[i % 2]; z = 1.55 + (2 - i // 2) * (h + .28); o = pic(f"nb{i}", f"sp{i+11:02d}", h, (x, -.2, z), 0, .95, alpha=True); pop(o, 40.80 + i * .12, 9, None, 2.); bob(o, n, 2, .05, 3, i)
    cam("S13", [(40.74, (0, 0, 3.5), -78, 3, 13), (42.66, (0, 0, 3.6), -97, 4, 11.6)], 24, fill=1); lab("pb", "6 PENDATANG BARU", .058, "gold", "navy", 0, .50, 41.66, 2.9, (0, 0, 2)); confetti(n, 41.68, (0, -1, 5), 80, 8, 6, CF); shake(41.68, .07)
def s14(n):                                                  # prestasi konsisten + bobotoh yang nggak berhenti bersuara
    arena(n, disc=False, jump=.3); st = FM.solid("beton_st", "#3A4358", .8); bm = WF.bmesh.new()
    for i in range(7): WF.box(bm, (0, 3 + i * 1.0, .25 * (i + 1) + .0), (22, 1.0, .5 * (i + 1)), 0)
    WF.box(bm, (0, -2.2, .55), (22, .10, 1.1), 1); WF.fin(bm, "undak", [st, FM.solid("dinding_b", "#0A2F96", .5, em=.10)]); crowd([(x + random.Random(i * 31 + int(x * 7)).uniform(-.2, .2), 3 + i, 0) for i in range(7) for x in [-6 + .82 * k for k in range(15)]], n + TAIL, 9, False, ["bapak", "abang", "mas", "kaos", "ibu", "neng", "cewek", "ojol"])
    for o in [o for o in bpy.data.objects if o.name.startswith("figuran")]:
        i = round(o.location.y - 3); z = .5 * (i + 1); ph = random.Random(hash(o.name)).uniform(0, 6)
        for f in range(1, n + TAIL + 3, 3): o.delta_location.z = z - .13 + .16 * abs(math.sin(f / 30 * 4.6 + ph)); o.keyframe_insert("delta_location", frame=f)
    cheer([(-2.5, .7, R(-14)), (-1.25, .2, R(-6)), (0, .6, 0), (1.25, .1, R(8)), (2.5, .7, R(14))], n, ("wave1", "dance1", "wave1", "dance2", "laugh1"), ("mas", "neng", "kaos", "cewek", "abang"), 3); key(2600, (-3, -7, 6), (0, 1.2, 1.5)); mg = model("Megaphone_01", (.55, -1.0, 1.25), 1.6, R(160)); q = quad("sp", 5.1, .98, FM.image("bn2", Q.tx("bn2"), .35), (0, -2.27, .02))
    for i, (x, c) in enumerate(((-4.2, "#1E63FF"), (4.3, "#FFC22E"), (-2.9, "#F4F2EE"), (3.1, "#1E63FF"))):
        b = WF.bmesh.new(); WF.cyl(b, (0, 0, 0), .03, .03, 4.2, 8, 0); pl = WF.fin(b, f"tg{i}", [B("sil")], (x, 2.2 + i * .4, 1.2)); g = WF.bmesh.new(); N = 14; V = [[g.verts.new((u * 2.1 / N, .12 * math.sin(u * .9) * u / N, 2.7 + v * 1.4)) for v in (0, 1)] for u in range(N + 1)]; [g.faces.new((V[u][0], V[u + 1][0], V[u + 1][1], V[u][1])) for u in range(N)]; fl = WF.fin(g, f"bd{i}", [FM.solid("bd" + c.strip("#"), c, .7, em=.3)]); fl.parent = pl; sg = -1 if x > 0 else 1; fl.scale.x = sg
        for f in range(1, n + TAIL + 3, 3): pl.rotation_euler = (.10 * math.sin(f / 30 * 3 + i), .34 * math.sin(f / 30 * 3.2 + i * 1.7), 0); fl.scale.y = math.cos(f / 30 * 7 + i); pl.keyframe_insert("rotation_euler", frame=f); fl.keyframe_insert("scale", frame=f)
    W.smoke(n, TAIL, [(-4.6, 2.5, 3), (4.6, 2.8, 3.2), (-3, 9, 5), (3.4, 9.5, 5.5)], 5, (.10, .28, .9), .55); flash(44.2, (-4, 1, 3), 500, (.4, .6, 1)); flash(45.9, (4, 1, 3), 500, (.4, .6, 1))
    cam("S14", [(42.66, (-1.2, 1.2, 2.3), -104, 6, 9.6), (44.3, (.2, 1.2, 2.2), -90, 4, 7.6), (46.58, (1.0, 1.2, 2.3), -78, 5, 8.4)], 24, focus=7.6, fstop=4., fill=1.2); card("nt", "n_tim", .28, 0, .36, 42.74, 2.8, (0, 0, -3), 44.3); lab("ks", "PRESTASI KONSISTEN", .046, "gold", "navy", 0, .01, 43.34, 2.7, (0, 0, 0), 44.3); lab("bb", "+ BOBOTOH", .080, "gold", "navy", 0, .50, 44.5, 2.8, (0, 0, 3), None, 1.2); shake(44.52, .05)
def s15(n):                                                  # itulah yang bikin brand mau ikut menempel
    arena(n, jump=.22); key(1400, (-5, -9, 8), (0, 0, 3.4)); m = W.magnet("mg", 1.45, (0, .2, 5.0)); pop(m, 46.6, 11, None, 2.); g = pic("lgm", "logo_polos", 1.5, (0, -.75, 4.45), em=.8, alpha=True); pop(g, 46.75, 10); rnd = random.Random(6)
    for i in range(16):
        x = (i % 4 - 1.5) * 1.45; z = 3.05 - (i // 4) * .58; h = .50; o = pic(f"mm{i}", f"sp{(i * 5) % 16 + 1:02d}", h, (x, -1, z), 0, .9, alpha=True); a = rnd.uniform(0, TAU); q = (6.5 * math.cos(a), -4 + 2 * rnd.random(), .8 + 4 * abs(math.sin(a))); t = 46.95 + i * .07; fly(o, t, t + .42, q, (x, -1, z), .8, "in"); ev(t, 0, 14); anim(o, "rotation_euler", fr(t), fr(t + .42), (rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1)), (0, 0, 0), "in")
    cam("S15", [(46.58, (0, 0, 3.6), -102, 4, 12.6), (48.88, (0, 0, 3.6), -84, 3, 11.4)], 24, fill=1); lab("mt", "BRAND IKUT MENEMPEL", .045, "gold", "navy", 0, -.60, 47.9, 2.8); shake(48.0, .07); flash(48.0, (0, -4, 4), 900, (.5, .7, 1))
def gloom(n, disc=True): arena(n, disc, mood=.42, jump=0, em=.16, fog=(30, 420, .62, (.030, .042, .075)), flood=.55, beams=0); W.rain(n, TAIL, (0, -2, 5)); key(560, col=(.72, .82, 1), rim=(.3, .42, .75))
def s16(n):                                                  # nggak selalu mulus; Hodak pergi, pelatih baru datang
    gloom(n); a = led("hd", "n_hodak", 5.6, (0, 1.2, 2.0), 0, .85); b = led("tl", "n_tolic", 5.6, (0, 1.2, 2.0), 0, 1.0); pop(a, 51.42, 10); ev(52.02, 0, 20); fly(a, 52.10, 52.5, (0, 1.2, 2.0), (-13, 1.2, 2.0), 0, "in"); fly(b, 52.48, 52.84, (13, 1.2, 2.0), (0, 1.2, 2.0), 0, "out"); [setattr(b, "hide_render", v) or b.keyframe_insert("hide_render", frame=f) for f, v in ((0, True), (fr(52.48), False))]
    Z = [1.6, 3.0, 2.3, 4.6, 3.4, 5.2, 2.6, 3.6]; gr = FM.solid("garis_r", "#FF3348", .25, coat=1., em=1.2)
    for i in range(7):
        bm = WF.bmesh.new(); W.tube(bm, (-2.6 + i * .74, .4, Z[i]), (-1.86 + i * .74, .4, Z[i + 1]), .10, .10, 0, 12); WF.ball(bm, (-1.86 + i * .74, .4, Z[i + 1]), .17, 1); o = WF.fin(bm, f"gz{i}", [B("ice") if Z[i + 1] > Z[i] else gr, B("sil")]); t = 48.96 + i * .2; ev(t, 0, 4)
        for f, h in ((0, True), (fr(t), False), (fr(51.36), True)): o.hide_render = h; o.keyframe_insert("hide_render", frame=f)
    cam("S16", [(48.88, (0, 0, 4.2), -100, 4, 14), (51.3, (0, 0, 4.2), -90, 3, 12.2), (53.42, (0, 0, 4.2), -83, 3, 11.6)], 24, fill=.7); lab("nm", "NGGAK SELALU MULUS", .047, "red", "white", 0, .50, 50.2, 2.9, (0, 0, -3), 51.3); lab("pg", "HODAK PERGI", .066, "red", "white", 0, .50, 51.98, 2.9, (0, 0, 4), 52.45); lab("dt", "PELATIH BARU", .062, "gold", "navy", 0, .50, 52.74, 2.9, (0, 0, -2))
    for t in (49.3, 50.2, 52.0): flash(t, (6, 10, 30), 90000, (.7, .8, 1), 4)
    b = W.football((-2.3, -2.6, 1.05), .55); m = model("modern_arm_chair_01", (2.2, -2.2, .5), 1.5, R(-20))
def s17(n):                                                  # posisi 4, tertinggal 7 poin, 1 laga tunda
    gloom(n); led("jd", "t_judul", 6.0, (0, 2.7, 7.0), 0, .95); L = board([("t1", 53.5, -1), ("t2", 53.7, 1), ("t3", 53.9, -1), ("t4", 54.84, 1)], 2.7, 6.0, 1.75, em=.95); cam("S17", [(53.42, (0, 1.5, 3.9), -101, 7, 15), (55.0, (0, 1.5, 3.9), -92, 4, 12.8), (58.74, (0, 1.5, 3.9), -81, 4, 12.4)], 24, fill=.8); shake(55.04, .12); flash(55.04, (0, -2, 2), 900, (.5, .7, 1))
    bm = WF.bmesh.new(); [W.tube(bm, a, b, .07, .07, 0) for a, b in (((0, 0, 0), (.35, 0, 0)), ((.35, 0, 0), (.35, 0, 3.7)), ((.35, 0, 3.7), (0, 0, 3.7)))]; lab("m7", "-7 POIN", .085, "red", "white", 0, -.48, 56.14, 2.8, (0, 0, -4), None, 1.); shake(56.16, .1); lab("lt", "1 LAGA TUNDA", .050, "gold", "navy", 0, -.60, 57.24, 2.8, (0, 0, 0)); flash(56.16, (8, 10, 30), 80000, (.7, .8, 1), 4)
def s18(n):                                                  # tim yang sama jadi klub terbaik Asia Tenggara versi AFC
    arena(n, jump=.28); key(1300); peta([]);
    cam("S18", [(58.74, (0, 1, 3.8), -74, 12, 16), (60.4, (0, 1, 3.9), -88, 6, 13), (62.86, (0, .5, 3.7), -101, 4, 12.4)], 24, fill=1)
    led("jd", "a_judul", 6.2, (0, 2.9, 5.9), 0, 1.1); board([("r7", 60.5, 1), ("r11", 59.2, -1), ("r17", 59.45, 1), ("r26", 59.7, -1)], 2.9); t = W.trophy("tj", 1.95, (0, -1.9, .55)); pop(t, 61.02, 11, None, 3.); confetti(n, 61.04, (0, -1, 4), 130, 9, 8, CF); shake(61.04, .12); flash(61.04, (0, -4, 4), 1500, (1, .8, .4)); lab("tb", "TERBAIK DI ASIA TENGGARA", .038, "gold", "navy", 0, .60, 61.3, 2.9, (0, 0, 0))
    for i, (at, x, c) in enumerate(((60.9, -24, "#FFD15A"), (61.4, 22, "#7FC4FF"), (62.0, 0, "#FFD15A"), (62.4, -18, "#5C93FF"))): fw(at, n, (x, 78, 64), 21, c, 75, 20 + i, .6)
def s19(n):                                                  # 2027 masih terbuka lebar
    arena(n, disc=False, jump=.25); bm = WF.bmesh.new(); Y = -44.; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith("gawang") and o.location.y < 0]; E.area("lrg", (0, Y - 11, 6.8), (0, Y, 2), 4, 520, (.55, .72, 1)).visible_camera = False
    for sx in (-1, 1): WF.box(bm, (sx * 4.9, Y - 6, 4.5), (3.2, 14, 9), 0); WF.box(bm, (sx * 3.24, Y - 6, .5), (.06, 14, .10), 1); WF.box(bm, (sx * 3.24, Y - 6, 7.2), (.06, 14, .10), 1)
    WF.box(bm, (0, Y - 6, 8.4), (8, 14, 1.2), 0); WF.box(bm, (0, Y - 6, .02), (6.6, 14, .04), 2); WF.fin(bm, "lorong", [FM.solid("lorong", "#0C1638", .35, coat=.5), FM.emit("nn2F7BFF", "#2F7BFF", 5), FM.solid("lt_lor", "#0A1230", .10, coat=1.)])
    for sx in (-1, 1):
        g = WF.bmesh.new(); WF.box(g, (-sx * 1.62, 0, 3.9), (3.24, .22, 7.8), 0, 0, .04); [WF.box(g, (-sx * 1.62, -.13, z), (2.7, .06, .12), 1) for z in (1.2, 3.9, 6.6)]; d = WF.fin(g, f"pintu{sx}", [FM.solid("pintu", "#1848D0", .25, .3, coat=.8, em=.10), B("gold")], (sx * 3.24, Y + .6, 0)); ev(63.3, 0, 40); anim(d, "rotation_euler", fr(63.4), fr(64.75), (0, 0, 0), (0, 0, sx * R(-112)), "inout")
    z = text("t27", "2027", 5.0, B("gold"), B("navy"), loc=(0, Y + 16, 1.0)); z.rotation_euler.z = 0; pop(z, 63.9, 14); q = E.area("sinar", (0, Y + 14, 8), (0, Y - 6, 2), 7, 2600, (.75, .86, 1)); q.visible_camera = q.visible_glossy = False; key(4000, (-7, Y + 2, 9), (0, Y + 16, 3)); confetti(n, 64.6, (0, Y + 12, 4), 110, 3, 9, CF, 5.5, .08)
    a = Actor("mas", "walk1", (-.75, Y - 7.4, .05), math.pi, 6).walk(n + TAIL); b = Actor("neng", "walk2", (.75, Y - 7.0, .05), math.pi, 20).walk(n + TAIL); fw(64.3, n, (-16, 60, 62), 20, "#FFD15A", 70, 31, .6); fw(64.9, n, (16, 60, 66), 20, "#7FC4FF", 70, 32, .6)
    cam("S19", [(62.86, (0, Y, 3.3), -92, 2, 16.5), (63.6, (0, Y, 3.4), -90, 2, 14.5), (65.60, (0, Y + 8, 3.6), -87, 3, 15)], 24, fill=.8); lab("tl", "MASIH TERBUKA LEBAR", .046, "white", "navy", 0, .54, 64.54, 2.9)
def s20(n):                                                  # momen Persib 2026 paling berkesan?
    arena(n, jump=.22); key(1200, (-4, -8, 6), (0, 0, 2)); IM = ("n_juara", "n_konvoi", "n_seoul", "n_korsel", "n_selebrasi", "n_tribun", "n_tim", "n_launch"); rt = Q.empty("karusel", (0, 0, 0))
    for i, im in enumerate(IM): a = TAU * i / 8; o = pic(f"k{i}", im, 2.75, (4.2 * math.sin(a), -4.2 * math.cos(a), 0), a, .9, .08, two=True); o.parent = rt
    rt.location = (0, 0, 3.55)
    for f in range(1, n + TAIL + 1): u = f / 30; rt.rotation_euler.z = -(u * .80 + .0); rt.keyframe_insert("rotation_euler", frame=f)
    cheer([(-1.25, -5.0, R(-14)), (0, -5.3, 0), (1.25, -4.9, R(16))], n, ("wave1", "dance1", "wave1"), ("neng", "kaos", "mas"), 2, .28, 1.35)
    cam("S20", [(65.60, (0, -.5, 3.9), -96, 7, 15), (68.0, (0, -.5, 3.8), -90, 4, 13), (70.60, (0, -.5, 3.8), -84, 4, 12.2)], 24, fill=1.1); lab("mm", "MOMEN PALING", .050, "white", "navy", 0, .645, 68.5, 2.9); lab("bk", "BERKESAN?", .078, "gold", "navy", 0, .535, 68.94, 2.9, (0, 0, 2), None, 1.); confetti(n, 68.96, (0, -2, 6), 60, 2, 5, CF)
def s21(n):                                                  # tulis di komen
    arena(n, jump=.2); key(1000, (-4, -8, 6), (0, -1, 1.8)); L = cheer([(-.95, -1.2, R(-10)), (.35, -1.5, R(4)), (1.4, -1.0, R(18))], n, ("talk1", "talk2", "talk1"), ("mas", "cewek", "neng"), 5, .5); L[0].hold_phone("ph_ig"); L[1].hold_phone("ph_ig")
    cam("S21", [(70.60, (.1, -1.2, 2.0), -98, 4, 6.2), (72.12, (.1, -1.2, 2.0), -86, 3, 5.2)], 26, focus=5., fstop=2.4, fill=1.2); lab("tk", "TULIS DI KOMEN", .056, "gold", "navy", 0, .44, 70.68, 2.8, (0, 0, 3), None, 1.)
def s22(n):                                                  # follow
    arena(n, disc=False, kota=True, fog=(150, 2200, .60, (.04, .08, .26)), jump=.3); key(26000, (-30, -50, 50), (0, 0, 8), s=12); g = pic("lg", "logo", 20, (0, 0, .6), em=.95, alpha=True); pop(g, 72.16, 12); confetti(n, 72.2, (0, -6, 14), 130, 11, 24, CF, 13, .28)
    cam("S22", [(72.12, (0, 0, 11), -100, 7, 46), (73.1, (0, 0, 12), -94, 20, 74), (73.7, (0, 0, 13), -89, 35, 115), (76.2, (0, 0, 30), -66, 30, 410)], 24, fill=0)
    for i in range(12): rnd = random.Random(i); fw(72.5 + i * .29, n, (rnd.uniform(-95, 95), rnd.uniform(20, 120), rnd.uniform(85, 140)), rnd.uniform(34, 56), ("#FFD15A", "#7FC4FF", "#5C93FF", "#F4F6FF")[i % 4], 80, 40 + i, 1.2)

F.SC = {f"S{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 23)}
_crisp = F.crisp
def crisp(): _crisp(); W.bobotoh()
F.crisp = crisp
if __name__ == "__main__": F.main()
