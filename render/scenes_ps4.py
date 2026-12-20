"""Adegan "Persib: brand & bobotoh satu mesin" (PS4, Bedah Bisnis).
Rumus 3K: KAIL (siapa aja yang ngomongin Persib: aktor, musisi lagu Persib, akun media fans jutaan pengikut, bobotoh
nobar di kolong jembatan — nggak satu pun karyawan Persib; Ganindra Bimo kasih jersey ke Zlatan & Nico Paz, nonton
final Piala Dunia pakai jersey Persib, sebagai bobotoh) -> KEJUTAN (IG Persib tembus 11 juta, nomor 2 di Asia; efek
sampai lapangan: 18 laga kandang beruntun tak terkalahkan di GBLA, Hodak: dukungan bobotoh keuntungan besar; Tolic:
atmosfer musim ini lebih luar biasa; brand + tim satu mesin: prestasi -> bangga -> bersuara -> sponsor -> tim kuat;
16 sponsor musim ini) -> PELAJARAN (identitas yang dibanggakan; ruang pelanggan bersuara; jaga kualitas produk) ->
CTA (nonton Persib dari kota mana? komen; follow). Dunia: kota Bandung malam yang DIPERLUAS (world_ps4) + GBLA +
panggung biru Persib. Foto tokoh/berita & logo resmi dibaca dari PSB_TEX (tidak disimpan di repo).

  PSB_TEX=DIR python3 render/scenes_ps4.py -- --scene P01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import json
import math
import os
import random
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_ps3 as S3  # noqa: E402  (helper panggung/arena/logo; TIMELINE-nya ditimpa di bawah)
import scenes_jbt as SJ  # noqa: E402
import scenes_tpg as ST  # noqa: E402
import scenes_idm as SI  # noqa: E402
import scenes_gok as SG  # noqa: E402
import scenes_kcf as KC  # noqa: E402
import scenes_ojl as SO  # noqa: E402
import scenes_laundry as LW  # noqa: E402
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_gta as G  # noqa: E402
import world_vap as V  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_jbt as WJ  # noqa: E402
import world_psb as P  # noqa: E402
import world_ps2 as P2  # noqa: E402
import world_ps3 as WP  # noqa: E402
import world_ps4 as WP4  # noqa: E402
import world_hdh as HD  # noqa: E402
import world_ctd as C  # noqa: E402
import scenes_nkh as K  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in  # noqa: E402

TIMELINE = [("P01", 0.00), ("P02", 1.87), ("P03", 7.49), ("P04", 10.61), ("P05", 13.88), ("P06", 15.29),
            ("P07", 19.11), ("P08", 22.48), ("P09", 26.23), ("P10", 31.82), ("P11", 35.02), ("P12", 38.66),
            ("P13", 43.14), ("P14", 48.12), ("P15", 51.76), ("P16", 60.99), ("P17", 65.58), ("P18", 69.13),
            ("P19", 73.66), ("P20", 79.40), ("P21", 86.35), ("P22", 88.79), ("P23", 93.13)]
END_T = 95.45
CITY = {"P01", "P10", "P17", "P23"}
ARENA = {"P11", "P12", "P13"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY | ARENA
G0 = WP.G0
slam, face, spin, pulse = SG.slam, SG.face, SG.spin, SG.pulse
stamp_in, bob, drop = KC.stamp_in, KC.bob, KC.drop
CLAMP = KC.CLAMP
cam_pt, anchor = ST.cam_pt, ST.anchor
sb, gold, navy, crm, wheat = KC.sb, KC.gold, KC.navy, ST.crm, ST.wheat
arrow3d = SJ.arrow3d
stage, logo, text3d, pos_badge, blue, ink = S3.stage, S3.logo, S3.text3d, S3.pos_badge, S3.blue, S3.ink
TEX = os.environ.get("PSB_TEX", "")

lp.PAL.update({"p4_conc": "#8C93A0", "p4_conc2": "#6E7582", "p4_screen": "#0C1D4F", "p4_card": "#F4EFE6",
               "p4_star": "#E9B949", "p4_grey": "#9AA3B2", "p4_shop": "#1F4FD1", "p4_shop2": "#F2F5FA",
               "p4_awn": "#2D6BFF", "p4_tile": "#1F4FD1", "p4_tile2": "#16399A", "p4_ring": "#E9B949",
               "p4_x": "#C2455C", "p4_navy": "#0C1D4F"})
SI.DARK.update({"p4_tile": "hd_navy"})
LOCKED = []
ROWS = {}
STK = {"bottom": .56}


# ------------------------------------------------------------------ util kamera-kunci (kota & arena)
def cp(fn, name, body, cam, u, v, sr=.05, fwd=.3):
    """pelat terkunci kamera; baris atas (v>0) ditumpuk otomatis dari atas tanpa saling menutupi."""
    if v > 0:
        if v not in ROWS:
            va = STK["bottom"] - 1.8 * sr
            ROWS[v] = va
            STK["bottom"] = va - 1.8 * sr - .015
        v = ROWS[v]
    ob = ST.cp(fn, name, body, cam, u, v, sr * .85, fwd)
    LOCKED.append((ob, cam))
    return ob


def cpic(name, img, cam, u, v, hf=.3, fwd=.3, border=.05, em=.95):
    """foto/kartu berita terkunci kamera: (u, v) = pusat di layar, hf = tinggi sebagai fraksi tinggi layar."""
    tgt, az, el, dist = cam
    p, d = cam_pt(cam, u, v, fwd)
    q, _ = cam_pt(cam, u, v + .01, fwd)
    up = (q - p).normalized()
    h = hf * 2 * d * ST.TAN_V
    b = border * h
    ob = P.photo(name, img, h - 2 * b, (0, 0, 0), face(az), em=em, border=b, tilt=-math.radians(el))
    c = p - up * (h / 2)
    ob.location = (c.x, c.y, c.z)
    LOCKED.append((ob, cam))
    return ob


def _lock_plates(sid):
    cam = bpy.context.scene.camera
    if sid in (CITY | ARENA) and cam is not None:
        for ob, camf in LOCKED:
            ob.parent = cam
            ob.matrix_parent_inverse = SJ._cam_matrix(camf).inverted()
    LOCKED.clear()
    ROWS.clear()
    STK["bottom"] = .56


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def st_cam(sid, t0, t1, z=2.4, d=12.6, sweep=(-84, -96), el=7):
    KC.st_cam(sid, t0, t1, z, d * .93, sweep, el)


# ------------------------------------------------------------------ dunia
def kota(n, fw=False, people=True):
    CLAMP[0] = None
    return WP4.city_ps4(n_all(n), people=people, fw=fw)


def arena(n, jump=True, flare=True):
    CLAMP[0] = None
    st = P.stadium("gbla", crowd=True, ground=True)
    if jump and st.get("fans"):
        P.crowd_jump(st["fans"], 1, n_all(n), .14, 13)
    if flare:
        P.flares("fl", 26, (-22, 9, 22, 15), 6.0, 3)
    WJ.night_light(.5, "#0B1430", .35, "#081226", .7)
    WJ.bloom(.6, .5, 1.0)
    return st


# ------------------------------------------------------------------ properti
def pic(name, img, h, loc, sid, t, rot_z=0.0, border=.07, em=.95, swing=True):
    """foto dokumenter berbingkai putih; muncul dengan ayunan kecil."""
    ob = P.photo(name, img, h, loc, rot_z, em=em, border=border)
    pop_in(ob, fr(sid, t), 1.0, 9)
    if swing:
        f = fr(sid, t)
        anim(ob, "rotation_euler", f, f + 12, (0, 0, rot_z + .35), (0, 0, rot_z), "back")
    return ob


def news(name, img, h, loc, sid, t, rot_z=0.0):
    return pic(name, img, h, loc, sid, t, rot_z, border=.05, em=1.0)


def phone(name, img, h, loc, sid, t, n, rot_z=0.0, span=.35, t_scroll=None):
    return SO.phone(name, img, h, loc, rot_z, sid, t, n, span, t_scroll)


def jersey(name, loc, s, number="11", sid=None, t=None):
    j = P.jersey(name, loc, s, "psb_blue", "psb_white", number)
    lg = G.img_plane(name + "_l", "lg_persib", h=.85 * s, loc=(.62 * s, -.24 * s, 2.25 * s), em=.9)
    lg.parent = j
    if t is not None:
        drop(j, fr(sid, t), 3.0, 7)
    return j


def xmark(name, loc, s, sid, t):
    x = V.xmark(name, loc, s, "p4_x", 3.0)
    f = fr(sid, t)
    key(x, "scale", 1, (.001,) * 3)
    key(x, "scale", f - 1, (.001,) * 3)
    key(x, "scale", f, (s * 1.6,) * 3)
    anim(x, "scale", f, f + 5, (s * 1.6,) * 3, (s, s, s), "out")
    return x


def star(name, loc, s=1.0, key_="p4_star", em=1.5):
    mb = W.MB(name)
    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        r = s if i % 2 == 0 else s * .42
        pts.append((r * math.cos(a), r * math.sin(a)))
    mb.prism_y(pts, -.08 * s, .08 * s, key_)
    ob = mb.build(loc)
    V.glow(ob, {key_: em})
    return ob


def chat_bubble(name, loc, s, sid, t, rise=4.0, key_="kc_bub", rot_z=0.0, dest=None, dur=40):
    b = KC.bubble(name, loc, s, key_, rot_z)
    f = fr(sid, t)
    key(b, "scale", 1, (.001,) * 3)
    key(b, "scale", f, (.001,) * 3)
    anim(b, "scale", f, f + 6, (.001,) * 3, (1, 1, 1), "back")
    anim(b, "location", f, f + dur, loc, dest or (loc[0], loc[1], loc[2] + rise), "out")
    return b


def label(fn, name, body, loc, size, sid, t):
    ob = fn(name, body, loc, size)
    stamp_in(ob, fr(sid, t), 1.0, 6)
    return ob


def mini_crowd(name, n, x0, x1, y0, y1, z, s=.5, seed=3, keys=("psb_blue", "psb_blue2", "psb_white")):
    rnd = random.Random(seed)
    mb = W.MB(name)
    for _ in range(n):
        C.mini_person(mb, rnd.uniform(x0, x1), rnd.uniform(y0, y1), z, s, rnd.choice(keys),
                      rnd.choice(("skin1", "skin2")), "hair_blk")
    return mb.build()


def gear2(name, r, teeth, key_, loc, sid, t, turns, n, logo_img=None, txt=None):
    g = P.gear(name, r, teeth, .5, key_, loc)
    pop_in(g, fr(sid, t), 1.0, 8)
    f0 = fr(sid, t)
    anim(g, "rotation_euler", f0, n_all(n), (0, 0, 0), (0, turns * 2 * math.pi, 0), "linear")
    if txt:
        tx = text3d(name + "_t", txt, (loc[0], loc[1] - .45, loc[2] - r - .75), .34, "hd_white", 2.0)
        pop_in(tx, fr(sid, t + .1), 1.0, 6)
    return g


def confetti(name, n, area, z0, z1, n_frames, seed=5, s=.08, keys=("psb_blue2", "hd_white", "psb_gold")):
    """kertas biru-putih-emas melayang jatuh berputar (gerak terus sepanjang adegan = layar tidak pernah diam)."""
    rnd = random.Random(seed)
    for k in range(n):
        mb = W.MB(f"{name}{k}")
        c = keys[k % len(keys)]
        mb.box(-s, -.008, -s * .6, s, .008, s * .6, c)
        ob = mb.build()
        V.glow(ob, {c: .9})
        x, y = rnd.uniform(area[0], area[2]), rnd.uniform(area[1], area[3])
        ph, sp = rnd.uniform(0, 1), rnd.uniform(.9, 1.6) * (z1 - z0) / 7.0
        for f in list(range(1, n_frames + 1, 12)) + [n_frames]:
            zz = z1 - ((ph * (z1 - z0) + sp * (f - 1) / 30) % (z1 - z0))
            key(ob, "location", f, (x + .35 * s / .08 * math.sin(f * .09 + k), y, zz))
            key(ob, "rotation_euler", f, (f * .2 + k, f * .13, f * .17))


def flashes(name, sid, t0, t1, n, area, seed=4, r=.09):
    """kilat kamera wartawan: titik putih menyala sekejap di sekitar subjek."""
    rnd = random.Random(seed)
    for k in range(n):
        mb = W.MB(f"{name}{k}")
        mb.sphere(0, 0, 0, r, "hd_white")
        ob = mb.build((rnd.uniform(area[0], area[3]), rnd.uniform(area[1], area[4]), rnd.uniform(area[2], area[5])))
        V.glow(ob, {"hd_white": 12.0})
        f = fr(sid, t0 + (t1 - t0) * k / n + rnd.uniform(0, .1))
        key(ob, "scale", 1, (.001,) * 3)
        key(ob, "scale", f - 1, (.001,) * 3)
        key(ob, "scale", f, (2.2,) * 3)
        key(ob, "scale", f + 3, (.001,) * 3)


def stage_fx(sid, n):
    """suasana panggung: konfeti di belakang konten + sedikit di depan."""
    nf = n_all(n)
    confetti(f"cf{sid}_", 46, (-3.4, 1.0, 3.4, 2.4), -.5, 8.5, nf, seed=int(sid[1:]))
    confetti(f"cg{sid}_", 10, (-3.0, -2.2, 3.0, -1.8), -.5, 8.5, nf, seed=int(sid[1:]) + 50, s=.06)


# ================================================================== KAIL
def p01(n, A_):
    """Coba lihat siapa aja yang ngomongin Persib: dari langit diorama kota Bandung malam yang LUAS (cincin perumahan
    warga barat-timur-selatan) kamera menukik ke GBLA; puluhan gelembung obrolan biru naik dari rumah-rumah warga;
    logo resmi Persib di atas stadion; pelat SIAPA AJA YANG NGOMONGIN PERSIB?"""
    sid = "P01"
    info = kota(n, fw=False)
    sx, sy, _ = info["stadium"]["c"]
    tgt = (sx, sy + 10, G0 + 14)
    camf = (tgt, -92, 30, 170.0)
    camera(sid, [(0.0, (40, -30, 0), -76, 58, 640), (1.0, (sx + 10, sy + 20, 6), -86, 40, 300),
                 (1.87, tgt, -92, 30, 170.0)], lens=24)
    rnd = random.Random(5)
    for k in range(34):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(30, 110)
        x, y = sx + r * math.cos(a), sy + 40 + .6 * r * math.sin(a)
        chat_bubble(f"bb{k}", (x, y, G0 + 8 + rnd.uniform(0, 10)), rnd.uniform(3.0, 5.5), sid, .05 + .035 * k,
                    rise=14.0, key_=("kc_bub", "psb_blue2", "hd_white")[k % 3])
    lg = logo("lg", 20.0, (sx, sy - 4, G0 + 30), em=1.3)
    pop_in(lg, fr(sid, .9), 1.0, 12)
    p0 = cp(navy, "p0", "SIAPA AJA YANG", camf, -.08, .52, .05)
    stamp_in(p0, fr(sid, .4), 1.0, 6)
    p1 = cp(gold, "p1", "NGOMONGIN PERSIB?", camf, .06, .4, .055)
    stamp_in(p1, fr(sid, 1.1), 1.0, 6)
    A_["S"] = (anchor("s_a", (sx, sy, G0 + 10)), (0, 0, 0))


def p02(n, A_):
    """Ada aktor, musisi yang bikin lagu khusus buat Persib, akun media fans yang pengikutnya jutaan: tiga 'suara'
    muncul tepat saat disebut — foto aktor (Ganindra Bimo) berlabel AKTOR, HP pemutar lagu 'Kami Biru' (Yannahead)
    berlabel MUSISI, HP profil akun media fans berlabel AKUN MEDIA FANS + JUTAAN PENGIKUT."""
    sid = "P02"
    stage()
    pic("ak", "ph_bimo", 1.55, (0, -.1, 4.25), sid, 1.97)
    label(gold, "akl", "AKTOR", (0, -.5, 3.85), .26, sid, 2.05)
    phone("mu", "scr_music", 3.1, (-1.4, .3, .35), sid, 2.65, n, .12, .0)
    label(blue, "mul", "MUSISI", (-1.4, -.6, .2), .24, sid, 2.75)
    label(crm, "mul2", "LAGU BUAT PERSIB", (-1.4, -.65, -.25), .14, sid, 3.5)
    phone("fa", "scr_fans", 3.1, (1.4, .3, .35), sid, 5.03, n, -.12, .2, 5.8)
    label(navy, "fal", "AKUN MEDIA FANS", (1.4, -.6, .2), .18, sid, 5.1)
    label(gold, "fal2", "JUTAAN PENGIKUT", (1.4, -.65, -.25), .15, sid, 6.1)
    label(navy, "p0", "YANG NGOMONGIN PERSIB", (0, -1.2, 6.55), .3, sid, 1.9)
    camera(sid, [(1.87, (0, 0, 3.0), -86, 6, 12.8), (4.6, (0, 0, 2.9), -90, 6, 12.4), (7.49, (0, 0, 2.8), -94, 6, 12.0)],
           lens=24)
    A_["P0"] = (anchor("p0_a", (0, 0, 3.0)), (0, 0, 0))


def p03(n, A_):
    """sampai Bobotoh biasa yang bikin nobar di kolong jembatan: jalan layang beton di panggung; di kolongnya puluhan
    bobotoh berkaus biru menonton layar besar; kartu berita detikJabar (nobar di kolong Flyover Pasupati) melayang;
    pelat BOBOTOH BIASA + NOBAR DI KOLONG JEMBATAN."""
    sid = "P03"
    stage()
    br = W.MB("bridge")
    br.box(-7.0, .4, 3.0, 7.0, 2.6, 3.45, "p4_conc")
    br.box(-7.0, .3, 3.45, 7.0, .45, 3.85, "p4_conc2")
    br.box(-7.0, .3, 2.85, 7.0, .45, 3.0, "p4_conc2")
    for x in (-3.3, 3.3):
        br.box(x - .35, 1.2, .45, x + .35, 1.9, 3.0, "p4_conc2")
        br.box(x - .55, 1.0, 2.7, x + .55, 2.1, 3.0, "p4_conc2")
    for x in (-4.5, -1.5, 1.5, 4.5):
        br.box(x - .04, .9, 3.45, x + .04, .98, 4.6, "p3_grey")
        br.box(x - .04, .9, 4.55, x + .45, .98, 4.62, "p3_grey")
        br.sphere(x + .45, .94, 4.52, .09, "lamp_w" if "lamp_w" in lp.PAL else "hd_white")
    for k in range(10):
        bx = -6.5 + k * 1.5
        br.box(bx, .9, 3.452, bx + .7, 1.1, 3.46, "hd_white")
    bo = br.build()
    lbr = crm("lbr", "JALAN LAYANG", (2.2, .25, 3.05), .13)
    pop_in(lbr, fr(sid, 7.7), 1.0, 6)
    pop_in(bo, fr(sid, 7.55), 1.0, 8)
    sc = G.img_plane("scr", "ph_gol", w=2.2, loc=(0, 2.1, 1.0), em=1.4, frame="p4_screen")
    pop_in(sc, fr(sid, 9.05), 1.0, 8)
    cr = mini_crowd("crowd", 46, -2.6, 2.6, -.9, 1.1, .45, .55)
    pop_in(cr, fr(sid, 7.8), 1.0, 8)
    nw = news("nw", "nw_nobar", 1.85, (-.2, -.6, 4.05), sid, 9.1, .04)
    label(blue, "p0", "BOBOTOH BIASA", (0, -1.2, 6.55), .32, sid, 7.8)
    label(gold, "p1", "NOBAR DI KOLONG JEMBATAN", (0, -1.4, .2), .22, sid, 9.6)
    st_cam(sid, 7.49, 10.61, 2.7, 12.6, (-84, -94), 8)
    A_["NW"] = (nw, (0, 0, 1.0))


def p04(n, A_):
    """Nggak satu pun dari mereka karyawan Persib: empat foto suara (AKTOR, MUSISI, MEDIA FANS, BOBOTOH) berjajar;
    kartu identitas KARYAWAN PERSIB berlogo resmi muncul lalu dicap silang; pelat NGGAK SATU PUN + BUKAN KARYAWAN."""
    sid = "P04"
    stage()
    items = (("ph_bimo", "AKTOR"), ("scr_music", "MUSISI"), ("scr_fans", "MEDIA FANS"), ("ph_nobar", "BOBOTOH"))
    for k, (img, lb) in enumerate(items):
        x = -2.0 + k * 1.33
        is_phone = img.startswith("scr")
        ob = P.photo(f"it{k}", img, 1.6 if is_phone else .62, (x, .2, 3.9 if is_phone else 4.4), (k - 1.5) * -.05,
                     em=.95, border=.04)
        pop_in(ob, fr(sid, 10.65 + .12 * k), 1.0, 8)
        t = crm(f"il{k}", lb, (x, -.3, 3.55), .12)
        pop_in(t, fr(sid, 10.75 + .12 * k), 1.0, 6)
    idc = W.MB("idcard")
    idc.box(-1.25, -.06, 0, 1.25, .06, 1.7, "p4_card")
    idc.box(-1.25, -.08, 1.25, 1.25, -.06, 1.7, "psb_blue")
    io = idc.build((0, .3, .85))
    pop_in(io, fr(sid, 11.9), 1.0, 8)
    lg = logo("idl", .78, (-.7, -.06, .12), em=1.0)
    lg.parent = io
    t1 = text3d("idt", "KARYAWAN", (.42, -.1, .62), .2, "hd_navy", .4)
    t1.parent = io
    t2 = text3d("idt2", "PERSIB", (.42, -.1, .3), .2, "psb_blue", .6)
    t2.parent = io
    t3 = text3d("idt3", "ID CARD", (0, -.1, 1.36), .17, "hd_white", 1.5)
    t3.parent = io
    xmark("x", (0, -.3, 1.7), 1.15, sid, 12.65)
    label(navy, "p0", "NGGAK SATU PUN", (0, -1.2, 6.55), .34, sid, 10.65)
    label(gold, "p1", "BUKAN KARYAWAN PERSIB", (0, -1.4, .2), .24, sid, 12.7)
    st_cam(sid, 10.61, 13.88, 2.7, 12.6, (-94, -86))
    A_["IO"] = (io, (0, 0, 1.0))


def p05(n, A_):
    """Ganindra Bimo contohnya: foto besar Ganindra Bimo (aktor asal Bandung, kolektor jersey) + papan nama
    GANINDRA BIMO · AKTOR & BOBOTOH; kamera mendorong masuk."""
    sid = "P05"
    stage()
    pic("bm", "ph_bimo", 2.05, (0, 0, 2.6), sid, 13.9, swing=False)
    label(navy, "n0", "GANINDRA BIMO", (0, -.6, 1.75), .36, sid, 13.95)
    label(gold, "n1", "AKTOR & BOBOTOH", (0, -.7, 1.0), .26, sid, 14.25)
    label(blue, "p0", "CONTOHNYA", (0, -1.2, 6.2), .3, sid, 14.44)
    flashes("fl", sid, 13.9, 15.25, 16, (-2.6, -1.0, .6, 2.6, -.4, 5.2))
    for k in range(8):
        a = 2 * math.pi * k / 8
        st_ = star(f"st{k}", (2.45 * math.cos(a), -.3, 3.65 + 1.55 * math.sin(a)), .13)
        pop_in(st_, fr(sid, 14.0 + .05 * k), 1.0, 5)
    camera(sid, [(13.88, (0, 0, 3.4), -88, 4, 13.4), (15.29, (0, 0, 3.4), -91, 4, 11.4)], lens=24)
    A_["P0"] = (anchor("p0_a", (0, 0, 3.4)), (0, 0, 0))


def p06(n, A_):
    """Dia ngasih jersey Persib ke Zlatan Ibrahimovic dan Nico Paz: jersey Persib 3D jatuh & berputar; kartu berita
    IDN Times (Bimo memberi jersey ke Zlatan, Mei 2026) dan harapanrakyat/VIVA (Nico Paz, Nov 2026) muncul
    tepat saat nama disebut; label ZLATAN IBRAHIMOVIC + NICO PAZ."""
    sid = "P06"
    stage()
    j = jersey("jy", (0, .3, .45), .42, "11", sid, 15.6)
    spin(j, fr(sid, 15.9), fr(sid, 16.9), 1.0)
    label(blue, "jl", "JERSEY PERSIB", (0, -.6, .3), .22, sid, 15.99)
    news("zl", "nw_zlatan", 1.95, (-1.3, -.2, 3.35), sid, 16.87, .05)
    label(navy, "zn", "ZLATAN IBRAHIMOVIC", (-1.3, -.7, 3.0), .14, sid, 16.95)
    news("pz", "nw_paz", 1.95, (1.3, 0, 3.35), sid, 18.17, -.05)
    label(gold, "pn", "NICO PAZ", (1.3, -.7, 3.0), .2, sid, 18.2)
    label(navy, "p0", "DIA NGASIH JERSEY PERSIB", (0, -1.2, 6.55), .28, sid, 15.6)
    st_cam(sid, 15.29, 19.11, 2.8, 12.6, (-86, -93))
    A_["J"] = (j, (0, 0, 1.0))


def p07(n, A_):
    """dan datang ke final Piala Dunia pakai jersey Persib: kartu berita IDN Times (Bimo di final Piala Dunia 2026,
    Juli 2026) besar di tengah; trofi emas kecil; pelat FINAL PIALA DUNIA 2026 + PAKAI JERSEY PERSIB."""
    sid = "P07"
    stage()
    news("wc", "nw_wc", 3.0, (0, 0, 1.75), sid, 19.4)
    tr = P.trophy("tr", .55, (-1.95, -.4, .45))
    pop_in(tr, fr(sid, 19.9), 1.0, 8)
    label(navy, "p0", "FINAL PIALA DUNIA 2026", (0, -1.2, 6.5), .3, sid, 19.9)
    flashes("fl", sid, 19.5, 22.3, 18, (-2.6, -1.0, 1.4, 2.6, -.4, 5.4), seed=8)
    label(gold, "p1", "PAKAI JERSEY PERSIB", (0, -1.4, .9), .28, sid, 20.95)
    st_cam(sid, 19.11, 22.48, 3.0, 12.4, (-93, -87))
    A_["P0"] = (anchor("p0_a", (0, 0, 3.0)), (0, 0, 0))


def p08(n, A_):
    """Semua itu dia lakukan sebagai Bobotoh: tiga foto asli (Bimo & Zlatan, Bimo & Nico Paz, Bimo di final Piala
    Dunia) menyebar seperti kipas; jersey Persib di tengah; pelat SEMUA ITU + SEBAGAI BOBOTOH."""
    sid = "P08"
    stage()
    for k, (img, x, z, r, t) in enumerate((("ph_bimo_zlatan", -1.45, 3.7, .14, 22.5), ("ph_bimo_paz", 0, 4.05, 0, 22.65),
                                          ("ph_bimo_wc", 1.45, 3.7, -.14, 22.8))):
        pic(f"f{k}", img, 1.15, (x, .1 - .2 * (k == 1), z), sid, t, r, .06)
    j = jersey("jy", (0, .4, .45), .38, "", sid, 23.4)
    pulse(j, fr(sid, 24.4), n_all(n), .04, 20)
    for k in range(10):
        a = 2 * math.pi * k / 10
        st_ = star(f"st{k}", (2.2 * math.cos(a), -.3, 2.0 + 1.0 * math.sin(a)), .14)
        pop_in(st_, fr(sid, 24.4 + .03 * k), 1.0, 5)
    label(navy, "p0", "SEMUA ITU DIA LAKUKAN", (0, -1.2, 6.55), .28, sid, 22.5)
    label(gold, "p1", "SEBAGAI BOBOTOH", (0, -1.4, .25), .4, sid, 24.32)
    st_cam(sid, 22.48, 26.23, 2.9, 12.5, (-86, -94))
    A_["P1"] = (anchor("p1_a", (0, 0, 2.5)), (0, 0, 0))


# ================================================================== KEJUTAN
def p09(n, A_):
    """Semua suara itu bikin Instagram Persib tembus 11 juta pengikut, nomor 2 di Asia: HP raksasa profil akun resmi
    @persib (11,1 jt pengikut); podium klub Asia 1 AL-NASSR · 2 PERSIB (logo resmi) · 3 AL-HILAL (GoodStats);
    pelat INSTAGRAM PERSIB + NOMOR 2 DI ASIA."""
    sid = "P09"
    stage()
    phone("ig", "scr_ig_persib", 4.3, (-1.25, .3, 1.75), sid, 27.3, n, .1, .0)
    pd = P2.podium("pd", (1.2, .2, .45), .5)
    for k, b in enumerate(pd["blocks"]):
        pop_in(b, fr(sid, 30.44 + (0, -.08, .08)[k]), 1.0, 7)
    lg = logo("lg", .8, (1.2 - 2.3 * .5, .0, .45 + 1.6 * .5 + .05), em=1.2)
    pop_in(lg, fr(sid, 30.64), 1.0, 8)
    for k, (txt, x, hh, fn, t) in enumerate((("AL-NASSR", 0, 2.4, crm, 30.5), ("PERSIB", -2.3, 1.6, gold, 30.64),
                                             ("AL-HILAL", 2.3, 1.1, crm, 30.7))):
        lb = fn(f"pl{k}", txt, (1.2 + x * .5, -.42, .45 + hh * .5 * .72), .12 if fn is crm else .14)
        stamp_in(lb, fr(sid, t), 1.0, 5)
    label(blue, "p0", "INSTAGRAM PERSIB", (0, -1.2, 6.55), .32, sid, 27.44)
    label(gold, "p2", "NOMOR 2 DI ASIA", (1.2, -1.3, 4.6), .24, sid, 30.44)
    label(navy, "p1", "11 JUTA+", (1.2, -1.3, 5.4), .32, sid, 28.9)
    label(crm, "src", "DATA: GOODSTATS (SEP 2026)", (1.2, -1.0, .12), .1, sid, 30.6)
    st_cam(sid, 26.23, 31.82, 2.9, 12.5, (-88, -93))
    A_["P1"] = (anchor("p1_a", (0, 0, 3.0)), (0, 0, 0))


def p10(n, A_):
    """Tapi efeknya nggak berhenti di media sosial: kamera melayang di atas kota luas; arus bobotoh & bus di jalan;
    foto asli konvoi juara 24 Mei 2026 (lautan bobotoh di Asia Afrika; pemain di atas bus membawa trofi) terkunci
    di layar; pelat NGGAK BERHENTI DI MEDSOS + KONVOI JUARA 2026."""
    sid = "P10"
    info = kota(n, fw=True)
    sx, sy, _ = info["stadium"]["c"]
    tgt = (sx - 10, sy + 50, G0 + 4)
    camf = (tgt, -100, 34, 150.0)
    camera(sid, [(31.82, (sx + 40, sy + 70, 4), -70, 44, 260.0), (35.02, tgt, -100, 34, 150.0)], lens=24)
    a = cpic("k0", "ph_konvoi", camf, -.05, 0.0, .19)
    pop_in(a, fr(sid, 32.5), 1.0, 9)
    b = cpic("k1", "ph_konvoi_bus", camf, .05, -.41, .19)
    pop_in(b, fr(sid, 33.6), 1.0, 9)
    p0 = cp(navy, "p0", "NGGAK BERHENTI", camf, -.08, .52, .05)
    stamp_in(p0, fr(sid, 32.48), 1.0, 6)
    p1 = cp(blue, "p1", "DI MEDIA SOSIAL", camf, .08, .4, .05)
    stamp_in(p1, fr(sid, 33.73), 1.0, 6)
    p2 = cp(gold, "p2", "KONVOI JUARA · 24 MEI 2026", camf, 0, -.7, .036)
    stamp_in(p2, fr(sid, 32.7), 1.0, 6)
    A_["S"] = (anchor("s_a", (sx, sy, G0 + 10)), (0, 0, 0))


def p11(n, A_):
    """Musim lalu Persib nggak terkalahkan 18 laga beruntun di GBLA: di dalam GBLA penuh bobotoh, 18 ubin laga
    (centang 'tak kalah') menyala berurutan melayang di atas lapangan; kartu berita VIVA (18 laga kandang beruntun);
    pelat MUSIM LALU + 18 LAGA TAK TERKALAHKAN + DI GBLA."""
    sid = "P11"
    arena(n)
    for k in range(18):
        r, c = divmod(k, 9)
        x, z = -6.0 + c * 1.5, 4.45 - r * 1.45
        mb = W.MB(f"tl{k}")
        mb.box(-.62, -.12, 0, .62, .12, 1.25, "p4_tile")
        mb.box(-.62, -.16, 1.02, .62, -.12, 1.25, "psb_gold")
        ob = mb.build((x, 0, z))
        V.glow(ob, {"p4_tile": .8, "psb_gold": 1.2})
        ck = Q.check_badge(f"ck{k}", (0, -.2, .5), .95, "jb_untung")
        ck.parent = ob
        stamp_in(ob, fr(sid, 36.7 + .045 * k), 1.0, 4)
    camf = ((0, 0, 4.0), -92, 16, 26.0)
    camera(sid, [(35.02, (0, 0, 3.0), -108, 26, 30.0), (38.66, (0, 0, 4.0), -90, 14, 25.0)], lens=24)
    nw = cpic("nw", "nw_gbla", camf, .0, -.25, .2)
    pop_in(nw, fr(sid, 37.9), 1.0, 9)
    p0 = cp(navy, "p0", "MUSIM LALU", camf, -.1, .52, .045)
    stamp_in(p0, fr(sid, 35.05), 1.0, 6)
    p1 = cp(gold, "p1", "18 LAGA BERUNTUN", camf, .06, .4, .055)
    stamp_in(p1, fr(sid, 36.7), 1.0, 6)
    p2 = cp(blue, "p2", "TAK TERKALAHKAN DI GBLA", camf, 0, .28, .045)
    stamp_in(p2, fr(sid, 37.9), 1.0, 6)
    A_["C"] = (anchor("c_a", (0, 0, 3)), (0, 0, 0))


def p12(n, A_):
    """dan pelatihnya bilang dukungan Bobotoh adalah keuntungan besar setiap main di kandang: tribun GBLA bergemuruh
    + suar biru; foto Bojan Hodak di GBLA + kartu kutipan persib.co.id; foto asli tribun bobotoh; papan nama
    BOJAN HODAK · PELATIH 2025/26; pelat KEUNTUNGAN BESAR."""
    sid = "P12"
    arena(n)
    camf = ((0, 6, 3.0), -84, 12, 26.0)
    camera(sid, [(38.66, (0, 4, 2.5), -70, 16, 30.0), (43.14, (0, 6, 3.0), -84, 12, 26.0)], lens=24)
    b = cpic("nw", "nw_hodak", camf, 0, -.17, .32)
    pop_in(b, fr(sid, 39.66), 1.0, 9)
    p0 = cp(navy, "p0", "BOJAN HODAK", camf, -.1, .52, .05)
    stamp_in(p0, fr(sid, 38.9), 1.0, 6)
    p1 = cp(blue, "p1", "PELATIH 2025/26", camf, .08, .4, .04)
    stamp_in(p1, fr(sid, 39.2), 1.0, 6)
    p2 = cp(gold, "p2", "KEUNTUNGAN BESAR", camf, 0, -.62, .05)
    stamp_in(p2, fr(sid, 41.0), 1.0, 6)
    A_["C"] = (anchor("c_a", (0, 0, 3)), (0, 0, 0))


def p13(n, A_):
    """Musim ini, pelatih barunya bilang atmosfernya malah lebih luar biasa dari musim lalu: GBLA dari belakang
    gawang, suar biru; foto Igor Tolic + kartu berita Bola.com (Sep 2026); foto tribun penuh; papan nama IGOR TOLIC
    · PELATIH 2026/27; pelat LEBIH LUAR BIASA."""
    sid = "P13"
    arena(n)
    camf = ((6, 0, 3.0), 180, 30, 17.0)
    camera(sid, [(43.14, (6, 2, 2.5), 160, 34, 19.0), (48.12, (6, 0, 3.0), 180, 30, 17.0)], lens=24)
    b = cpic("nw", "nw_tolic", camf, 0, -.17, .32)
    pop_in(b, fr(sid, 44.6), 1.0, 9)
    p0 = cp(navy, "p0", "MUSIM INI", camf, -.12, .52, .04)
    stamp_in(p0, fr(sid, 43.16), 1.0, 6)
    p1 = cp(blue, "p1", "IGOR TOLIC · PELATIH BARU", camf, .04, .4, .04)
    stamp_in(p1, fr(sid, 43.84), 1.0, 6)
    p2 = cp(gold, "p2", "LEBIH LUAR BIASA", camf, 0, -.62, .05)
    stamp_in(p2, fr(sid, 45.84), 1.0, 6)
    A_["C"] = (anchor("c_a", (0, 0, 3)), (0, 0, 0))


def p14(n, A_):
    """Di sinilah brand dan tim jadi satu mesin: dua roda gigi raksasa saling mengunci — BRAND (logo resmi Persib)
    dan TIM (jersey Persib); lalu bingkai mesin menyatu; pelat BRAND + TIM = SATU MESIN."""
    sid = "P14"
    stage()
    g1 = gear2("g1", 1.35, 14, "psb_gold", (-1.05, .3, 4.2), sid, 48.62, -1.2, n, txt=None)
    g2 = gear2("g2", 1.35, 14, "psb_blue2", (1.05, .3, 2.0), sid, 49.55, 1.2, n)
    g2.rotation_euler.y = math.pi / 14
    lg = logo("lg", 1.3, (-1.05, -.2, 3.55), em=1.2)
    pop_in(lg, fr(sid, 48.7), 1.0, 8)
    j = jersey("jy", (1.05, -.2, 1.45), .24, "")
    pop_in(j, fr(sid, 49.6), 1.0, 8)
    label(gold, "l0", "BRAND", (-2.0, -.7, 5.75), .24, sid, 48.62)
    label(blue, "l1", "TIM", (1.05, -.7, .25), .3, sid, 49.55)
    fm = W.MB("frame")
    for (a, b, c, d) in ((-2.6, .5, 2.6, .7), (-2.6, 6.1, 2.6, 6.3), (-2.6, .5, -2.4, 6.3), (2.4, .5, 2.6, 6.3)):
        fm.box(a, .9, b, c, 1.0, d, "psb_blue2")
    fo = fm.build()
    V.glow(fo, {"psb_blue2": 4.0})
    pop_in(fo, fr(sid, 50.59), 1.0, 8)
    label(navy, "p0", "SATU MESIN", (.4, -1.3, 6.75), .4, sid, 50.59)
    st_cam(sid, 48.12, 51.76, 3.2, 13.0, (-86, -93))
    A_["P0"] = (anchor("p0_a", (0, 0, 3.0)), (0, 0, 0))


def p15(n, A_):
    """Prestasi bikin Bobotoh bangga, rasa bangga bikin mereka bersuara, suara mereka menarik sponsor, dan sponsor
    bikin tim makin kuat: siklus 4 simpul berfoto asli menyala tepat saat disebut — PRESTASI (trofi juara 2025/26),
    BANGGA (bobotoh di GBLA dengan trofi), BERSUARA (Instagram resmi Persib), SPONSOR (Pesta Biru 2026); panah
    melingkar; logo di tengah; pelat TIM MAKIN KUAT."""
    sid = "P15"
    stage()
    nodes = (("ph_juara", "PRESTASI", (0, 5.55), 51.76, gold), ("ph_bobotoh1", "BANGGA", (1.6, 3.35), 53.16, blue),
             ("scr_ig_persib", "BERSUARA", (0, 1.25), 55.33, navy), ("ph_launch", "SPONSOR", (-1.6, 3.35), 57.46, gold))
    for k, (img, lb, (x, z), t, fn) in enumerate(nodes):
        if img.startswith("scr"):
            ob = P.photo(f"nd{k}", img, 1.45, (x, .2, z - .6), 0, em=.95, border=.03)
        else:
            ob = P.photo(f"nd{k}", img, .9, (x, .2, z - .3), 0, em=.95, border=.05)
        pop_in(ob, fr(sid, t), 1.0, 8)
        pulse(ob, fr(sid, t) + 9, fr(sid, t) + 33, .08, 24)
        tl = fn(f"nl{k}", lb, (x, -.3, z - .68 if not img.startswith("scr") else z - .9), .19)
        stamp_in(tl, fr(sid, t + .05), 1.0, 5)
    cx, cz = 0, 3.3
    pts_all = []
    for k in range(4):
        a0 = math.pi / 2 - k * math.pi / 2 - .45
        a1 = a0 - math.pi / 2 + .9
        pts = [(cx + 1.7 * math.cos(a0 + (a1 - a0) * u), .45, cz + 2.1 * math.sin(a0 + (a1 - a0) * u))
               for u in [i / 12 for i in range(13)]]
        pts_all.append(pts)
        rc = P.route_curve(f"ar{k}", pts, "p4_ring", .05, 4.0)
        t = (52.6, 54.65, 57.04, 59.02)[k]
        f0, f1 = fr(sid, t - .2), fr(sid, t + .35)
        key(rc.data, "bevel_factor_end", 1, 0.0)
        key(rc.data, "bevel_factor_end", f0, 0.0)
        key(rc.data, "bevel_factor_end", f1, 1.0)
    lg = logo("lg", 1.0, (0, .1, 2.8), em=1.2)
    pop_in(lg, fr(sid, 51.9), 1.0, 8)
    spin(lg, fr(sid, 59.5), fr(sid, 60.4), 1.0)
    label(navy, "p0", "BRAND + TIM", (0, -1.2, 6.6), .3, sid, 51.8)
    label(gold, "p1", "TIM MAKIN KUAT", (0, -1.4, .2), .32, sid, 59.5)
    camera(sid, [(51.76, (0, 0, 3.4), -86, 6, 12.0), (56.4, (0, 0, 3.3), -90, 6, 11.7), (60.99, (0, 0, 3.2), -94, 6, 11.4)],
           lens=24)
    A_["LG"] = (lg, (0, 0, 0))


def p16(n, A_):
    """Buktinya, musim ini ada 16 sponsor: 16 ubin sponsor (nama teks saja) bermunculan 4x4; kartu berita Rakyat
    Merdeka (16 sponsor, 6 baru — diumumkan di Pesta Biru, 25 Agu 2026); pelat MUSIM 2026/27 + 16 SPONSOR."""
    sid = "P16"
    stage()
    names = ("INDOFOOD", "BANK BJB", "KOPI ABC", "COMBIPHAR", "KELME", "GREENFIELDS", "FOOMUNITY", "LE MINERALE",
             "TEH PUCUK", "TRIMA+", "SEMEN KUJANG", "SE'INDONESIA", "PANTHER", "RINSO", "SUNLIGHT", "NEXAI")
    for k, nm in enumerate(names):
        r, c = divmod(k, 4)
        x, z = -1.83 + c * 1.22, 3.05 - r * .72
        mb = W.MB(f"sp{k}")
        mb.box(-.57, -.06, 0, .57, .06, .6, "p4_shop2")
        mb.box(-.57, -.08, 0, .57, -.06, .07, "psb_blue")
        ob = mb.build((x, .3, z))
        V.glow(ob, {"p4_shop2": .35})
        sz = min(.15, 1.0 / max(1, len(nm)) * 1.35)
        tx = text3d(f"spt{k}", nm, (0, -.1, .24), sz, "hd_navy", .3)
        tx.parent = ob
        stamp_in(ob, fr(sid, 61.1 + .13 * k), 1.0, 4)
    nw = news("nw", "nw_sponsor", 1.6, (0, .2, 3.85), sid, 61.71)
    label(navy, "p0", "MUSIM 2026/27", (0, -1.2, 6.55), .3, sid, 61.71)

    st_cam(sid, 60.99, 65.58, 2.8, 12.6, (-86, -93))
    A_["NW"] = (nw, (0, 0, 1.0))


# ================================================================== PELAJARAN
def p17(n, A_):
    """Buat kamu yang punya usaha, ada 3 pelajaran dari sini: Jalan UMKM kota Bandung malam — toko-toko ramai; tiga
    pin bernomor 1-2-3 menancap di atas toko; pelat BUAT YANG PUNYA USAHA + 3 PELAJARAN."""
    sid = "P17"
    info = kota(n, people=True)
    cx = info["hero"]["cx"]
    az = -86
    camf = ((cx + 3.0, Q.ROW_N - 2.0, 1.4), az, 46, 36.0)
    camera(sid, [(65.58, (cx + 2.5, Q.ROW_N - 1.0, 1.0), -80, 56, 46.0), (69.13, (cx + 3.0, Q.ROW_N - 2.0, 1.4), az, 46,
                                                                          36.0)], lens=24)
    lp.PAL["ts_b4"] = "#0C1D4F"
    for k in range(3):
        x = cx - 5 + k * 8
        pn = P.map_pin(f"pn{k}", (x, Q.ROW_N - 4.0, G0), 1.5, "psb_gold", 3.0)
        slam(pn, fr(sid, 67.56 + .2 * k), G0 + 20, G0, 6, 1.0)
        tx = pos_badge(f"pt{k}", k + 1, (x, Q.ROW_N - 4.4, G0 + 4.6), .85)
        tx.rotation_euler = (-math.radians(30), 0, face(az))
        pop_in(tx, fr(sid, 67.62 + .2 * k), 1.0, 6)
    rnd = random.Random(3)
    shp = mini_crowd("shp", 46, cx - 11, cx + 15, Q.ROW_N - 3.2, Q.ROW_N - .8, G0, .95, seed=9,
                     keys=("psb_blue", "psb_blue2", "hd_white", "wall_peach"))
    shp.name = "shoppers"
    for k in range(18):
        x = cx - 10 + k * 1.4
        chat_bubble(f"bb{k}", (x, Q.ROW_N - 1.5, G0 + 2.5), rnd.uniform(.6, .95), sid, 65.7 + .1 * k, rise=3.5,
                    key_=("kc_bub", "hd_white", "psb_blue2")[k % 3])
    p0 = cp(navy, "p0", "BUAT YANG PUNYA USAHA", camf, -.04, .44, .05)
    stamp_in(p0, fr(sid, 65.6), 1.0, 6)
    p1 = cp(gold, "p1", "3 PELAJARAN", camf, .06, .27, .06)
    stamp_in(p1, fr(sid, 67.56), 1.0, 6)
    A_["H"] = (anchor("h_a", (cx, Q.ROW_N, G0 + 3)), (0, 0, 0))


def shop(name, loc, s=1.0):
    mb = W.MB(name)
    mb.box(-1.6 * s, 0, 0, 1.6 * s, 1.4 * s, 2.2 * s, "p4_shop")
    mb.box(-1.0 * s, -.02, .0, 1.0 * s, 0, 1.4 * s, "jb_win")
    mb.box(-1.75 * s, -.6 * s, 2.0 * s, 1.75 * s, .2, 2.3 * s, "p4_awn")
    for i in range(7):
        mb.box(-1.75 * s + i * .5 * s, -.62 * s, 1.85 * s, -1.5 * s + i * .5 * s, -.58 * s, 2.0 * s, "p4_shop2")
    mb.box(-1.4 * s, -.05, 2.35 * s, 1.4 * s, .1, 3.0 * s, "p4_shop2")
    ob = mb.build(loc)
    V.glow(ob, {"p4_awn": .3})
    return ob


def p18(n, A_):
    """Pertama, punya identitas yang bikin orang bangga, bukan cuma logo: lencana 1; toko berwarna identitas
    (biru-putih) dengan papan TOKOMU; pelanggan berkaus warna sama berkerumun bangga + bintang; pelat IDENTITAS
    + BUKAN CUMA LOGO."""
    sid = "P18"
    stage()
    bd = pos_badge("b1", 1, (-1.9, -.2, 5.55), .45)
    slam(bd, fr(sid, 69.15), 10.0, 5.55, 6, 1.0)
    so = shop("shop", (0, .6, .45), 1.0)
    pop_in(so, fr(sid, 69.4), 1.0, 8)
    st_ = text3d("sht", "TOKOMU", (0, .5, 3.0), .32, "hd_navy", .4)
    pop_in(st_, fr(sid, 69.5), 1.0, 6)
    cr = mini_crowd("cr", 22, -2.4, 2.4, -1.0, .1, .45, .5, keys=("p4_shop", "p4_awn"))
    pop_in(cr, fr(sid, 71.33), 1.0, 8)
    for k in range(6):
        s_ = star(f"st{k}", (-2.0 + k * .8, -.6, 3.8 + .25 * (k % 2)), .16)
        pop_in(s_, fr(sid, 71.91 + .04 * k), 1.0, 5)
    label(navy, "p0", "PUNYA IDENTITAS", (.4, -1.2, 6.55), .3, sid, 70.23)
    label(blue, "p1", "BIKIN ORANG BANGGA", (0, -1.25, 4.75), .24, sid, 71.33)
    label(gold, "p2", "BUKAN CUMA LOGO", (0, -1.4, .2), .32, sid, 72.41)
    st_cam(sid, 69.13, 73.66, 2.8, 12.6, (-86, -93))
    A_["SO"] = (so, (0, 0, 1.0))


def p19(n, A_):
    """Kedua, kasih ruang pelanggan ikut bersuara, karena cerita mereka lebih dipercaya daripada iklanmu: lencana 2;
    HP berisi ulasan pelanggan + gelembung cerita bintang 5 membanjir; papan IKLAN abu-abu kecil mengecil; pelat
    RUANG PELANGGAN BERSUARA + LEBIH DIPERCAYA."""
    sid = "P19"
    stage()
    bd = pos_badge("b2", 2, (-1.9, -.2, 5.55), .45)
    slam(bd, fr(sid, 73.7), 10.0, 5.55, 6, 1.0)
    phone("ph", "scr_comments_ps4", 3.6, (-.9, .3, .45), sid, 74.3, n, .1, .3, 75.0)
    rnd = random.Random(7)
    for k in range(7):
        chat_bubble(f"bb{k}", (-.6, -.1, 2.4), rnd.uniform(.26, .34), sid, 75.14 + .2 * k,
                    key_=("kc_bub", "hd_white")[k % 2], dest=(.75 + (k % 2) * 1.15 + rnd.uniform(-.1, .1), -.3,
                                                              1.2 + .5 * k), dur=16)
    for k in range(5):
        s_ = star(f"st{k}", (.8 + k * .38, -.4, 5.0), .15)
        pop_in(s_, fr(sid, 76.53 + .06 * k), 1.0, 5)
    ad = W.MB("ad")
    ad.box(-.7, -.05, 0, .7, .05, .9, "p4_grey")
    ad.box(-.05, -.04, -.9, .05, .04, 0, "p4_grey")
    ao = ad.build((1.7, .4, 1.35))
    pop_in(ao, fr(sid, 77.6), 1.0, 6)
    t = text3d("adt", "IKLAN", (0, -.08, .32), .26, "hd_white", .3)
    t.parent = ao
    anim(ao, "scale", fr(sid, 78.64), fr(sid, 78.64) + 10, (1, 1, 1), (.55, .55, .55), "out")
    label(navy, "p0", "PELANGGAN IKUT BERSUARA", (.3, -1.2, 6.55), .26, sid, 74.3)
    label(gold, "p1", "LEBIH DIPERCAYA", (.9, -1.3, 4.3), .24, sid, 77.53)
    label(crm, "p2", "DARIPADA IKLANMU", (0, -1.4, .2), .22, sid, 78.2)
    st_cam(sid, 73.66, 79.4, 2.8, 12.6, (-93, -86))
    A_["PH"] = (anchor("ph_a", (0, 0, 2.5)), (0, 0, 0))


def p20(n, A_):
    """Ketiga, jaga kualitas produk, karena brand dan produk itu satu mesin yang saling mendorong: lencana 3; dua
    roda gigi BRAND (emas) + PRODUK (biru) saling memutar; lencana centang KUALITAS; panah saling mendorong;
    pelat JAGA KUALITAS PRODUK + SATU MESIN."""
    sid = "P20"
    stage()
    bd = pos_badge("b3", 3, (-1.9, -.2, 5.55), .45)
    slam(bd, fr(sid, 79.45), 10.0, 5.55, 6, 1.0)
    g1 = gear2("g1", 1.25, 14, "psb_gold", (-1.0, .3, 3.6), sid, 82.35, -1.6, n)
    g2 = gear2("g2", 1.25, 14, "psb_blue2", (1.0, .3, 1.6), sid, 80.55, 1.6, n)
    g2.rotation_euler.y = math.pi / 14
    label(gold, "l0", "BRAND", (-1.0, -.5, 3.4), .22, sid, 82.35)
    label(blue, "l1", "PRODUK", (1.0, -.5, 1.4), .22, sid, 80.55)
    ck = Q.check_badge("ck", (1.9, -.3, 3.4), 1.5, "jb_untung")
    stamp_in(ck, fr(sid, 81.0), 1.0, 6)
    t = crm("ckl", "KUALITAS", (1.9, -.4, 2.55), .14)
    pop_in(t, fr(sid, 81.05), 1.0, 5)
    for k, (a, b) in enumerate((((-.2, -.3, 2.2), True), ((.2, -.3, 3.0), False))):
        ar = arrow3d(f"ar{k}", a, .4, "psb_gold", b, .6)
        pop_in(ar, fr(sid, 85.15 + .1 * k), 1.0, 6)
    label(navy, "p0", "JAGA KUALITAS PRODUK", (.3, -1.2, 6.55), .28, sid, 80.23)
    label(gold, "p1", "SATU MESIN", (0, -1.4, .2), .36, sid, 83.89)
    label(crm, "p2", "SALING MENDORONG", (0, -1.3, -.4), .18, sid, 85.15)
    st_cam(sid, 79.4, 86.35, 2.8, 12.8, (-86, -94))
    A_["P1"] = (anchor("p1_a", (0, 0, 2.5)), (0, 0, 0))


# ================================================================== CTA
CITIES = (("BANDUNG", 86.5), ("JAKARTA", 87.1), ("TASIKMALAYA", 87.2), ("CIREBON", 87.3), ("SURABAYA", 87.45),
          ("MEDAN", 87.6), ("MAKASSAR", 87.75), ("DENPASAR", 87.85), ("PALEMBANG", 87.95), ("BALIKPAPAN", 88.05),
          ("PONTIANAK", 88.15), ("JAYAPURA", 88.25), ("SEMARANG", 88.3), ("YOGYAKARTA", 88.35), ("PADANG", 88.45),
          ("MANADO", 88.55), ("BATAM", 88.6), ("KUPANG", 88.65), ("AMBON", 88.7), ("LAMPUNG", 88.4),
          ("GARUT", 87.25), ("BOGOR", 87.15), ("BEKASI", 87.18), ("SUKABUMI", 87.22))


def idn_map(sid):
    CLAMP[0] = None
    WJ.night_light(.6, "#0B1430", .4, "#081226", .7)
    gm = W.MB("gnd")
    gm.box(-80, -80, -.4, 80, 80, -.05, "p4_navy")
    gm.build()
    mp = P.map_floor("map", "map_idn", 15.6, (0, 0, 0), 1.0)
    pos = json.load(open(os.path.join(TEX, "map_idn.json"))) if TEX else {}

    def at(nm, z=.08):
        u, v = pos[nm]
        return (-mp["w"] / 2 + u * mp["w"], mp["h"] / 2 - v * mp["h"], z)
    WJ.bloom(.6, .5, 1.0)
    return mp, at


def arcs(sid, at, static):
    """busur biru dari BANDUNG ke tiap kota (digambar saat pinnya muncul; static=1 sudah utuh)."""
    bx, by, _ = at("BANDUNG")
    for k, (nm, t) in enumerate(CITIES):
        x, y, _ = at(nm)
        dd = math.hypot(x - bx, y - by)
        if nm == "BANDUNG" or dd < .9:
            continue
        hgt = .25 + .22 * dd
        pts = [(bx + (x - bx) * u, by + (y - by) * u, .1 + hgt * 4 * u * (1 - u)) for u in [i / 14 for i in range(15)]]
        rc = P.route_curve(f"ac{k}", pts, "psb_blue2", .022, 3.0)
        if not static:
            f0, f1 = fr(sid, t - .25), fr(sid, t + .05)
            key(rc.data, "bevel_factor_end", 1, 0.0)
            key(rc.data, "bevel_factor_end", f0, 0.0)
            key(rc.data, "bevel_factor_end", f1, 1.0)


def p21(n, A_):
    """Bobotoh, kamu nonton Persib dari kota mana? peta Indonesia rebah (Natural Earth); pin emas BANDUNG menancap,
    lalu pin biru bermunculan di kota-kota se-Indonesia; pelat BOBOTOH + DARI KOTA MANA?"""
    sid = "P21"
    mp, at = idn_map(sid)
    for k, (nm, t) in enumerate(CITIES):
        big = nm == "BANDUNG"
        pn = P.map_pin(f"pn{k}", at(nm), .55 if big else .3, "psb_gold" if big else "psb_blue2", 3.0)
        pop_in(pn, fr(sid, t), 1.0, 7)
    arcs(sid, at, 0)
    for nm, dx, dy in (("BANDUNG", 0, -1.0), ("MEDAN", 0, .9), ("MAKASSAR", 0, -.8), ("JAYAPURA", -.6, .8)):
        x, y, _ = at(nm)
        lt = WK._text("lt_" + nm, nm, (x + dx, y + dy, .12), .45, "psb_gold" if nm == "BANDUNG" else "hd_white", 2.5,
                      rot=(0, 0, 0), depth=.03)
        pop_in(lt, fr(sid, dict(CITIES)[nm] + .05), 1.0, 6)
    tgt = (0, 1.5, 0)
    camera(sid, [(86.35, (0, 1.0, 0), -92, 70, 30.0), (88.79, tgt, -90, 66, 27.0)], lens=24)
    for k, (fn, nm, body, x, y, sz, t) in enumerate(((blue, "p0", "BOBOTOH,", -2.0, 10.5, .9, 86.35),
                                                     (gold, "p1", "NONTON DARI KOTA MANA?", 0, 8.6, .75, 87.8))):
        pl = fn(nm, body, (x, y, .6), sz)
        pl.rotation_euler.x = -math.radians(66)
        stamp_in(pl, fr(sid, t), 1.0, 6)
    A_["BD"] = (anchor("bd_a", at("BANDUNG")), (0, 0, 0))


def p22(n, A_):
    """Tulis di komen, kita lihat seberapa luas birunya: peta Indonesia; titik biru menyebar dari Bandung ke seluruh
    pulau (gelombang cincin biru); HP kolom komentar (asal kota) bergulir; pelat TULIS DI KOMEN + SEBERAPA LUAS
    BIRUNYA."""
    sid = "P22"
    mp, at = idn_map(sid)
    for k, (nm, t) in enumerate(CITIES):
        big = nm == "BANDUNG"
        pn = P.map_pin(f"pn{k}", at(nm), .55 if big else .3, "psb_gold" if big else "psb_blue2", 3.0)
        pulse(pn, fr(sid, 89.0) + k, n_all(n), .12, 18)
    arcs(sid, at, 1)
    bx, by, _ = at("BANDUNG")
    for k in range(4):
        ro = LW.ring(f"rg{k}", (bx, by, .1), 1.0, .025, "psb_blue2", 64, 1.6)
        f0 = fr(sid, 90.4 + .5 * k)
        key(ro, "scale", 1, (.001, .001, 1))
        key(ro, "scale", f0, (.001, .001, 1))
        anim(ro, "scale", f0, f0 + 40, (.001, .001, 1), (7, 7, 1), "out")
    ph = SO.phone("ph", "scr_comments_ps4", 6.4, (0, -7.5, .3), 0.0, sid, 88.85, n, .6, 89.2)
    ph["root"].rotation_euler.x = -math.radians(10)
    tgt = (0, 0, 1.2)
    camera(sid, [(88.79, (0, 1.5, 0), -90, 66, 27.0), (93.13, tgt, -90, 58, 25.0)], lens=24)
    for k, (fn, nm, body, x, y, sz, t) in enumerate(((wheat, "p0", "TULIS DI KOMEN", 0, 9.4, .85, 88.8),
                                                     (gold, "p1", "SEBERAPA LUAS BIRUNYA", 0, 7.6, .75, 90.52))):
        pl = fn(nm, body, (x, y, .6), sz)
        pl.rotation_euler.x = -math.radians(60)
        stamp_in(pl, fr(sid, t), 1.0, 6)
    A_["PH"] = (ph["root"], (0, 0, 2.0))


def p23(n, A_):
    """Follow biar nggak ketinggalan, fren: dari GBLA kamera mundur naik memperlihatkan seluruh diorama kota Bandung
    yang luas — ratusan rumah warga, stadion menyala, kembang api biru-putih; logo resmi Persib."""
    sid = "P23"
    info = kota(n, fw=True)
    sx, sy, _ = info["stadium"]["c"]
    lg = logo("lg", 20.0, (sx, sy - 4, G0 + 30), em=1.3)
    pop_in(lg, fr(sid, 93.3), 1.0, 12)
    camera(sid, [(93.13, (sx, sy + 8, G0 + 10), -100, 20, 110), (94.2, (sx + 10, sy + 40, 6), -96, 34, 260),
                 (95.45, (50, -40, 0), -92, 52, 700)], lens=24)
    A_["S"] = (anchor("s_a", (sx, sy, G0 + 8)), (0, 0, 0))


def _wrap(sid, fn):
    def run(n, A):
        r = fn(n, A)
        if sid not in CITY | ARENA | {"P21", "P22"}:
            stage_fx(sid, n)
        elif sid in ARENA:
            confetti(f"ca{sid}_", 70, (-14, -8, 14, 8), 0, 14, n_all(n), seed=int(sid[1:]), s=.16)
        _lock_plates(sid)
        return r
    return run


SCENES = {f"P{i:02d}": _wrap(f"P{i:02d}", globals()[f"p{i:02d}"]) for i in range(1, 24)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
