"""Adegan "Persib: hadiah juara liga cuma cukup bayar gaji sebulan" (PS3, Bedah Bisnis).
Rumus 3K: KAIL (juara 3x beruntun, hadiah ±Rp11 M; pakar SBM ITB: gaji pemain+pelatih ±Rp10 M/bulan -> hadiah cuma
cukup gaji 1 bulan) -> POS BIAYA (1 gaji: pemain >Rp1 M/bln, pelatih >Rp800 jt; 10 M x 12 = 120 M/thn; 2 stadion:
kelola GBLA 30 thn sejak 2024, pemeliharaan + ganti rumput total; 3 laga kandang: 1.200-3.000 personel; 4 perjalanan:
tandang liga + Thailand, Singapura, Malaysia; denda AFC hampir Rp1 M) -> TOTAL (±Rp160 M semusim = ±Rp4,7 M/laga)
-> PELAJARAN (hadiah & bonus = tambahan, bukan pondasi; pemasukan rutin + pengeluaran tercatat per pos; template
Finance Business Tracker di link bio) -> CTA (CEO Persib sehari +Rp10 M: pemain bintang / stadion / akademi? komen,
follow). Dunia: kota Bandung malam laga kandang (world_ps3) + stadion GBLA + panggung biru Persib.

  PSB_TEX=DIR python3 render/scenes_ps3.py -- --scene P01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import json
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_jbt as SJ  # noqa: E402  (helper properti; TIMELINE-nya ditimpa di bawah)
import scenes_tpg as ST  # noqa: E402
import scenes_idm as SI  # noqa: E402
import scenes_gok as SG  # noqa: E402
import scenes_kcf as KC  # noqa: E402
import scenes_ojl as SO  # noqa: E402
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_gta as G  # noqa: E402
import world_laundry as L  # noqa: E402
import world_vap as V  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_tpg as WT  # noqa: E402
import world_bpt as WB  # noqa: E402
import world_jbt as WJ  # noqa: E402
import world_psb as P  # noqa: E402
import world_ps2 as P2  # noqa: E402
import world_ps3 as WP  # noqa: E402
import world_ctd as C  # noqa: E402
import scenes_nkh as K  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in  # noqa: E402

TIMELINE = [("P01", 0.00), ("P02", 2.95), ("P03", 6.40), ("P04", 10.10), ("P05", 14.10), ("P06", 17.85),
            ("P07", 20.00), ("P08", 26.35), ("P09", 33.05), ("P10", 35.35), ("P11", 39.15), ("P12", 43.90),
            ("P13", 49.95), ("P14", 54.40), ("P15", 61.35), ("P16", 66.95), ("P17", 69.95), ("P18", 75.15),
            ("P19", 80.10), ("P20", 82.68), ("P21", 86.50), ("P22", 89.90), ("P23", 90.80)]
END_T = 92.4
CITY = {"P01", "P09", "P10", "P12", "P18", "P23"}
ARENA = {"P02", "P11", "P14"}                     # stadion GBLA berdiri sendiri (interior)
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY | ARENA
G0 = WP.G0
SC_ = WP.STAD_C
pulse, vanish, spin, face, slam = SG.pulse, SG.vanish, SG.spin, SG.face, SG.slam
card, grow = SI.card, SI.grow
stamp_in, bob, drop = KC.stamp_in, KC.bob, KC.drop
CLAMP = KC.CLAMP
cam_pt, anchor = ST.cam_pt, ST.anchor
sb, gold, red, green, navy, crm, wheat = KC.sb, KC.gold, KC.red, KC.green, KC.navy, ST.crm, ST.wheat
tag3d, arrow3d, stacked_bar, grid_lines = SJ.tag3d, SJ.arrow3d, SJ.stacked_bar, SJ.grid_lines
dgreen = SJ.dgreen
TEX = os.environ.get("PSB_TEX", "")

lp.PAL.update({"p3_cash": "#D9586E", "p3_cash2": "#C2455C", "p3_band": "#F4EFE6", "p3_gaji": "#2D6BFF",
               "p3_lain": "#E9B949", "p3_grey": "#7D8796", "p3_sec": "#3E4A3A", "p3_pol": "#6B5238",
               "p3_desk": "#5A3E2B", "p3_desk2": "#3E2A1E", "p3_brown": "#8A6A3A", "p3_sand": "#D8C08A",
               "p3_plane": "#F2F5FA", "p3_wing": "#2D6BFF", "p3_red": "#E5484D", "p3_month": "#1F4FD1",
               "p3_month2": "#16399A", "p3_found": "#2E9B57", "p3_found2": "#1F6FD1", "p3_wall": "#F2EBDD",
               "p3_roof": "#C9563A", "p3_ball": "#F4F6FA", "p3_env": "#F4EFE6"})
SI.DARK.update({"p3_gaji": "hd_navy"})
LOCKED = []


# ------------------------------------------------------------------ util pelat kota terkunci kamera
ROWS = {}
STK = {"bottom": .56}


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


def blue(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "p3_gaji", rot_z, "hd_white", em=.25, txt_em=.4)


def ink(name, body, loc, size=.3, rot_z=0.0):
    return sb(name, body, loc, size, "hd_ink", rot_z, "hd_white", em=.1, txt_em=.4)


# ------------------------------------------------------------------ dunia
def kota(n, fw=False, people=True):
    CLAMP[0] = None
    return WP.city_ps3(n_all(n), people=people, fw=fw)


def arena(n, sid, jump=True, flare=True):
    """stadion GBLA berdiri sendiri, malam, tribun penuh bobotoh biru."""
    CLAMP[0] = None
    st = P.stadium("gbla", crowd=True, ground=True)
    if jump and st.get("fans"):
        P.crowd_jump(st["fans"], 1, n_all(n), .14, 13)
    if flare:
        P.flares("fl", 22, (-22, 9, 22, 15), 6.0, 3)
    WJ.night_light(.5, "#0B1430", .35, "#081226", .7)
    WJ.bloom(.6, .5, 1.0)
    return st


def stage(theme="persib", c=(0, 0, 2.4), s=1.5, lim=2.15):
    """panggung tebal biru Persib (biru + emas + krem + navy) / 'money' / 'red'."""
    CLAMP[0] = lim
    if theme != "persib":
        out = WB.studio(c, s, 6.8, theme)
    else:
        out = WB.studio(c, s, 6.8, "power")
        lp.PAL.update({"ts_b1": "#1F4FD1", "ts_b2": "#E9B949", "ts_b3": "#F2F5FA", "ts_b4": "#0C1D4F",
                       "ts_rim": "#2D6BFF"})
        for ob in (out["floor"], out["back"]):
            me = ob.data
            for i, m in enumerate(me.materials):
                if m is None:
                    continue
                k = m.name.split("_", 1)[1].rsplit("_", 1)[0]
                em = float(m.name.rsplit("_", 1)[1])
                if k in ("ts_b1", "ts_b2", "ts_b3", "ts_b4", "ts_rim"):
                    me.materials[i] = lp.mat(k, emission=em)
    WJ.bloom(.45, .45, 1.2)
    return out


def st_cam(sid, t0, t1, z=2.4, d=12.6, sweep=(-84, -96), el=7):
    KC.st_cam(sid, t0, t1, z, d, sweep, el)


# ------------------------------------------------------------------ properti
def bundle(name, loc, s=1.0, rot_z=0.0):
    """gepok uang (ilustrasi): balok merah muda + pita putih + lembar di atas."""
    w, d, h = 1.5 * s, .7 * s, .34 * s
    mb = W.MB(name)
    mb.box(-w / 2, -d / 2, 0, w / 2, d / 2, h, "p3_cash")
    mb.box(-w / 2 + .02 * s, -d / 2 - .01, h * .1, w / 2 - .02 * s, d / 2 + .01, h * .9, "p3_cash2")
    mb.box(-.14 * s, -d / 2 - .02, -.005, .14 * s, d / 2 + .02, h + .01, "p3_band")
    ob = mb.build(loc)
    tp = G.img_plane(name + "_n", "note_100", w=w * .96, loc=(0, 0, h + .006), em=.5, center=True)
    tp.rotation_euler = (-math.pi / 2, 0, 0)
    tp.parent = ob
    ob.rotation_euler.z = rot_z
    return ob


def bundle_tower(prefix, sid, t, n, base, s=1.0, dt=.04, rnd=None):
    out = []
    for k in range(n):
        z = base[2] + k * .35 * s
        b = bundle(f"{prefix}{k}", (base[0], base[1], z), s, (k % 3 - 1) * .06)
        drop(b, fr(sid, t + dt * k), 3.5, 5)
        out.append(b)
    return out


def logo(name, h, loc, rot_z=0.0, em=1.1, white=False):
    return P.logo_card(name, "lg_persib_w" if white else "lg_persib", h, loc, rot_z, plate=None, em=em)


def text3d(name, body, loc, size, key_="hd_white", em=2.0):
    return WK._text(name, body, loc, size, key_, em, depth=.06)


def ball(name, loc, r=.3):
    mb = W.MB(name)
    mb.sphere(0, 0, 0, r, "p3_ball")
    for a in range(5):
        x, z = r * .92 * math.cos(a * 1.256), r * .92 * math.sin(a * 1.256)
        mb.sphere(x, -r * .3, z, r * .22, "hd_ink")
    return mb.build(loc)


def plane3d(name, s=1.0):
    mb = W.MB(name)
    mb.box(-1.4 * s, -.24 * s, -.24 * s, 1.4 * s, .24 * s, .24 * s, "p3_plane")
    mb.box(1.4 * s, -.18 * s, -.18 * s, 1.75 * s, .18 * s, .14 * s, "p3_plane")
    mb.box(-.3 * s, -1.9 * s, -.05 * s, .35 * s, 1.9 * s, .05 * s, "p3_wing")
    mb.box(-1.4 * s, -.75 * s, -.04 * s, -1.05 * s, .75 * s, .04 * s, "p3_wing")
    mb.box(-1.4 * s, -.04 * s, 0, -1.05 * s, .04 * s, .7 * s, "p3_wing")
    ob = mb.build()
    V.glow(ob, {"p3_wing": .6})
    return ob


def guards(prefix, rows, cols, origin, dx=1.0, dy=1.1, keys=("p3_sec", "p3_pol"), s=1.0):
    """barisan personel keamanan (mini) — satu objek per baris supaya bisa muncul bertahap."""
    out = []
    for r in range(rows):
        mb = W.MB(f"{prefix}{r}")
        for c in range(cols):
            x = origin[0] + (c - (cols - 1) / 2) * dx
            y = origin[1] + r * dy
            C.mini_person(mb, x, y, origin[2], s, keys[(r // 2) % len(keys)], "skin2", "hd_ink")
            mb.box(x - .21 * s, y - .21 * s, origin[2] + .9 * s, x + .21 * s, y + .21 * s, origin[2] + 1.02 * s, "hd_ink")
        out.append(mb.build())
    return out


def month_tile(name, label, loc, w=1.0, key_="p3_month", em=.5):
    mb = W.MB(name)
    mb.box(-w / 2, -.12, 0, w / 2, .12, w, key_)
    mb.box(-w / 2, -.16, w * .72, w / 2, -.12, w, "hd_red")
    ob = mb.build(loc)
    V.glow(ob, {key_: em})
    t = text3d(name + "_t", label, (0, -.18, w * .22), w * .3, "hd_white", 1.5)
    t.parent = ob
    return ob


# ================================================================== KAIL
def p01(n, A_):
    """Persib juara liga 3x beruntun: dari langit kota Bandung malam (rumah warga, lampu jendela, bendera biru-putih,
    arus bobotoh) kamera menukik ke GBLA yang menyala; kembang api biru-putih; 3 trofi naik di atas stadion + logo
    resmi Persib; pelat JUARA LIGA + 3X BERUNTUN."""
    sid = "P01"
    info = kota(n, fw=True)
    sx, sy, _ = info["stadium"]["c"]
    tgt = (sx, sy + 8, G0 + 27)
    camf = (tgt, -90, 18, 150.0)
    camera(sid, [(0.0, (sx + 20, sy + 90, 6), -70, 52, 380), (1.6, (sx, sy + 30, 12), -84, 30, 230),
                 (2.95, tgt, -90, 18, 150.0)], lens=24)
    for i, (x, t) in enumerate(zip((-16, 0, 16), (1.34, 1.6, 1.85))):
        tr = P.trophy(f"tr{i}", 6.4 if i == 1 else 5.2, (sx + x, sy - 6, G0 + 13))
        anim(tr, "location", fr(sid, t - .1), fr(sid, t + .5), (sx + x, sy - 6, G0 - 6), (sx + x, sy - 6, G0 + 13), "out")
        pop_in(tr, fr(sid, t - .1), 1.0, 12)
    lg = logo("lg", 19.0, (sx, sy - 4, G0 + 33), em=1.3)
    pop_in(lg, fr(sid, .45), 1.0, 12)
    p0 = cp(navy, "p0", "JUARA LIGA", camf, -.1, .52, .045)
    stamp_in(p0, fr(sid, .55), 1.0, 6)
    p1 = cp(gold, "p1", "3X BERUNTUN", camf, .1, .41, .055)
    stamp_in(p1, fr(sid, 1.34), 1.0, 6)
    A_["S"] = (anchor("s_a", (sx, sy, G0 + 10)), (0, 0, 0))


def p02(n, A_):
    """dan hadiah juaranya sekitar 11 miliar: di tengah lapangan GBLA trofi di podium; gepok uang jatuh menumpuk jadi
    menara di kiri-kanan trofi; pelat HADIAH JUARA + ±Rp11 MILIAR."""
    sid = "P02"
    arena(n, sid)
    V.disc_ped("pd", 1.6, "psb_blue2", (0, 0, .08), em=5.0, h=.35)
    tr = P.trophy("tr", 1.3, (0, 0, .43))
    pop_in(tr, fr(sid, 3.0), 1.0, 10)
    for side in (-1, 1):
        for c in range(2):
            bundle_tower(f"b{side}{c}_", sid, 4.7 + .1 * c, 9, (side * (2.3 + c * 1.7), -.4 + c * .5, .08), 1.0, .035)
    camf = ((0, 0, 2.0), -94, 10, 15.0)
    camera(sid, [(2.95, (0, 0, 2.2), -100, 18, 17.5), (6.4, (0, 0, 2.0), -88, 9, 14.5)], lens=24)
    p0 = cp(navy, "p0", "HADIAH JUARA", camf, -.08, .44, .06)
    stamp_in(p0, fr(sid, 3.08), 1.0, 6)
    p1 = cp(gold, "p1", "±Rp11 MILIAR", camf, .08, .27, .07)
    stamp_in(p1, fr(sid, 4.88), 1.0, 6)
    A_["TR"] = (tr, (0, 0, 2.2))


def p03(n, A_):
    """Kedengarannya besar, tapi menurut pakar ekonomi dari SBM ITB: menara uang Rp11 M menjulang; lalu podium
    pakar (mimbar + mikrofon, tanpa tokoh) muncul dengan papan nama PAKAR EKONOMI · SBM ITB."""
    sid = "P03"
    stage()
    for c in range(3):
        bundle_tower(f"b{c}_", sid, 6.45 + .08 * c, 12, (-1.9 + c * .25, .6 - c * .7, .45), .9, .02)
    lb = gold("lb", "Rp11 M", (-1.7, -1.0, 5.3), .34)
    stamp_in(lb, fr(sid, 6.6), 1.0, 6)
    pd = W.MB("pod")
    pd.box(-1.0, -.6, .45, 1.0, .6, 2.6, "p3_desk")
    pd.box(-1.15, -.75, 2.55, 1.15, .75, 2.75, "p3_desk2")
    pd.cyl(.3, -.3, 2.75, 3.4, .03, "hd_ink", n=6)
    pd.sphere(.3, -.3, 3.45, .09, "hd_ink")
    po = pd.build((1.6, .6, 0))
    stamp_in(po, fr(sid, 7.5), 1.0, 6)
    np_ = blue("np", "PAKAR EKONOMI", (1.6, -.5, 2.0), .24)
    stamp_in(np_, fr(sid, 8.18), 1.0, 6)
    nb = ink("nb", "SBM ITB", (1.6, -.55, 1.25), .3)
    stamp_in(nb, fr(sid, 8.86), 1.0, 6)
    q = V.qmark("q", (1.6, -.2, 4.4), .8, "p3_gaji", 5.0)
    pop_in(q, fr(sid, 6.9), .9, 8)
    p0 = navy("p0", "KEDENGARANNYA BESAR", (.2, -1.2, 6.5), .34)
    stamp_in(p0, fr(sid, 6.45), 1.0, 6)
    st_cam(sid, 6.4, 10.1, 2.6, 12.8, (-86, -94))
    A_["NB"] = (nb, (0, 0, 0))


def p04(n, A_):
    """gaji pemain dan pelatih Persib sekitar 10 miliar sebulan: rak jersey biru berlogo resmi Persib berjajar
    (pemain) + jaket pelatih; gepok uang mengalir ke atas; pelat GAJI PEMAIN + PELATIH + ±Rp10 M / BULAN."""
    sid = "P04"
    stage()
    rk = W.MB("rack")
    rk.box(-3.4, .9, 4.35, 3.4, 1.0, 4.45, "p3_grey")
    for x in (-3.4, 3.4):
        rk.box(x - .06, .9, .45, x + .06, 1.0, 4.45, "p3_grey")
    rk.build()
    nums = ("1", "8", "10", "14", "23", "")
    for k, x in enumerate((-2.75, -1.65, -.55, .55, 1.65, 2.75)):
        coach = k == 5
        j = P.jersey(f"j{k}", (x, .8, 2.45), .42, "hd_ink" if coach else "psb_blue", "psb_blue" if coach else "psb_white",
                     nums[k])
        lg = G.img_plane(f"jl{k}", "lg_persib", h=.36, loc=(.27, -.1, .95), em=.9)
        lg.parent = j
        drop(j, fr(sid, (11.02 if coach else 10.2 + .06 * k)), 3.0, 6)
    cl = ink("cl", "PELATIH", (2.75, -.2, 2.0), .2)
    stamp_in(cl, fr(sid, 11.02), 1.0, 6)
    pl_ = blue("pl_", "PEMAIN", (-1.1, -.2, 2.0), .2)
    stamp_in(pl_, fr(sid, 10.31), 1.0, 6)
    for c in range(5):
        bundle_tower(f"fb{c}_", sid, 12.3 + .06 * c, 5, (-2.4 + c * 1.2, -.6 + (c % 2) * .3, .45), .75, .03)
    p0 = navy("p0", "GAJI PEMAIN + PELATIH", (0, -1.2, 6.45), .32)
    stamp_in(p0, fr(sid, 10.2), 1.0, 6)
    p1 = blue("p1", "±Rp10 M / BULAN", (0, -1.35, 5.55), .44)
    stamp_in(p1, fr(sid, 12.31), 1.0, 6)
    st_cam(sid, 10.1, 14.1, 2.6, 12.6, (-94, -86))
    A_["P1"] = (p1, (0, 0, 0))


def p05(n, A_):
    """Artinya hadiah juara liga cuma cukup buat bayar gaji 1 bulan: dua bar PRESISI — HADIAH ±Rp10,5 M (trofi di
    puncak) vs GAJI 1 BULAN ±Rp10 M; lalu 12 ubin bulan: hanya 1 yang tertutup hadiah (hijau), 11 sisanya merah."""
    sid = "P05"
    stage()
    unit = 3.0 / 1.1e10
    bs = ST.bars_chart("b", [(1.05e10, "psb_gold", 14.85), (1.0e10, "p3_gaji", 16.6)], (-1.45, .4, .45), unit, 1.1,
                       1.75, [2.5e9, 5e9, 7.5e9, 1e10], sid)
    tr = P.trophy("tr", .5, (bs[0][1], .4, bs[0][2] + .05))
    stamp_in(tr, fr(sid, 15.12), 1.0, 6)
    l0 = crm("l0", "HADIAH", (bs[0][1], -1.0, .25), .2)
    pop_in(l0, fr(sid, 14.86), 1.0, 6)
    l1 = crm("l1", "GAJI 1 BLN", (bs[1][1], -1.0, .25), .2)
    pop_in(l1, fr(sid, 16.6), 1.0, 6)
    v0 = gold("v0", "±Rp10,5 M", (bs[0][1], -.8, bs[0][2] + .95), .22)
    stamp_in(v0, fr(sid, 15.2), 1.0, 6)
    v1 = blue("v1", "±Rp10 M", (bs[1][1], -.8, bs[1][2] + .45), .22)
    stamp_in(v1, fr(sid, 16.7), 1.0, 6)
    months = ("JAN", "FEB", "MAR", "APR", "MEI", "JUN", "JUL", "AGU", "SEP", "OKT", "NOV", "DES")
    for k, m in enumerate(months):
        r, c = divmod(k, 3)
        x, z = 1.05 + c * .86, 3.55 - r * .86
        tl = month_tile(f"m{k}", m, (x, .3, z), .76, "jb_untung" if k == 0 else "hd_red", .5 if k == 0 else .25)
        stamp_in(tl, fr(sid, 16.94 + (0 if k == 0 else .25 + .03 * k)), 1.0, 5)
    ck = Q.check_badge("ck", (1.05, -.1, 4.05), .5, "jb_untung")
    stamp_in(ck, fr(sid, 17.2), 1.0, 5)
    p0 = red("p0", "CUMA CUKUP 1 BULAN", (0, -1.2, 6.45), .36)
    stamp_in(p0, fr(sid, 15.58), 1.0, 6)
    st_cam(sid, 14.1, 17.85, 2.6, 12.8, (-88, -94))
    A_["P0"] = (p0, (0, 0, 0))


# ================================================================== POS BIAYA
def pos_badge(name, num, loc, s=1.0, key_="psb_gold"):
    """lencana POS bernomor raksasa: cakram tebal + angka 3D."""
    mb = W.MB(name)
    mb.disc_y(0, 0, 0, 1.25 * s, .3 * s, key_, n=40)
    mb.disc_y(0, -.16 * s, 0, 1.05 * s, .02 * s, "ts_b4" if key_ == "psb_gold" else "hd_ink", n=40)
    ob = mb.build(loc)
    V.glow(ob, {key_: .5})
    t = text3d(name + "_t", str(num), (0, -.36 * s, -.62 * s), 1.4 * s, "psb_gold" if key_ == "psb_gold" else "hd_white",
               2.5)
    t.parent = ob
    return ob


def p06(n, A_):
    """Pos paling besar, jelas, gaji: lencana POS 1 menghantam panggung; gepok uang meledak keluar di belakangnya;
    pelat POS PALING BESAR + GAJI."""
    sid = "P06"
    stage()
    bd = pos_badge("pb", 1, (0, .2, 3.5), 1.2)
    slam(bd, fr(sid, 17.92), 12.0, 3.5, 6, 1.0)
    rnd = random.Random(2)
    for k in range(14):
        a = rnd.uniform(0, 2 * math.pi)
        b = bundle(f"bx{k}", (0, .6, 3.0), .6, rnd.uniform(-1, 1))
        anim(b, "location", fr(sid, 19.7), fr(sid, 19.7) + 14, (0, .9, 3.0),
             (3.3 * math.cos(a), .9 + rnd.uniform(0, 1), 3.0 + 2.2 * math.sin(a)), "out")
        pop_in(b, fr(sid, 19.67), 1.0, 5)
    p0 = navy("p0", "POS PALING BESAR", (0, -1.2, 6.45), .38)
    stamp_in(p0, fr(sid, 17.95), 1.0, 6)
    p1 = blue("p1", "GAJI", (0, -1.4, .9), .55)
    stamp_in(p1, fr(sid, 19.67), 1.0, 6)
    st_cam(sid, 17.85, 20.0, 2.8, 12.6, (-92, -87))
    A_["PB"] = (bd, (0, 0, 0))


def p07(n, A_):
    """Ada pemain yang dikabarkan digaji 1 miliar lebih per bulan, dan pelatihnya di atas 800 juta: dua bar PRESISI
    per bulan — PEMAIN >Rp1 M (jersey di puncak) vs PELATIH >Rp800 jt (papan taktik); panah '+' di atas tiap bar."""
    sid = "P07"
    stage()
    unit = 3.9 / 1.2e9
    bs = ST.bars_chart("b", [(1.0e9, "p3_gaji", 21.95), (8.0e8, "hd_ink", 25.25)], (0, .4, .45), unit, 1.7, 3.3,
                       [2e8, 4e8, 6e8, 8e8, 1e9, 1.2e9], sid)
    jy = P.jersey("jy", (bs[0][1], .2, bs[0][2] + .1), .34, "psb_blue", "psb_white", "10")
    jl = G.img_plane("jyl", "lg_persib", h=.36, loc=(.27, -.1, .95), em=.9)
    jl.parent = jy
    stamp_in(jy, fr(sid, 22.2), 1.0, 6)
    tb = W.MB("tb")
    tb.box(-.75, -.05, 0, .75, .05, 1.05, "jb_untung")
    tb.box(-.7, -.07, .05, .7, -.05, 1.0, "pitch2")
    for x in (-.35, 0, .35):
        tb.box(x - .01, -.08, .05, x + .01, -.07, 1.0, "pline")
    tbo = tb.build((bs[1][1], .3, bs[1][2] + .15))
    stamp_in(tbo, fr(sid, 25.3), 1.0, 6)
    for k, (b, t) in enumerate(((bs[0], 23.0), (bs[1], 25.9))):
        ar = arrow3d(f"ar{k}", (b[1] + 1.1, -.2, b[2] - .2), .45, "psb_gold", False, .8)
        stamp_in(ar, fr(sid, t), 1.0, 6)
        bob(ar, fr(sid, t) + 6, n_all(n), .1, 18)
    l0 = crm("l0", "PEMAIN", (bs[0][1], -1.5, .3), .26)
    pop_in(l0, fr(sid, 20.48), 1.0, 6)
    l1 = crm("l1", "PELATIH", (bs[1][1], -1.5, .3), .26)
    pop_in(l1, fr(sid, 24.4), 1.0, 6)
    v0 = blue("v0", ">Rp1 M", (bs[0][1], -.9, bs[0][2] - .6), .3)
    stamp_in(v0, fr(sid, 22.0), 1.0, 6)
    v1 = ink("v1", ">Rp800 JT", (bs[1][1], -.9, bs[1][2] - .6), .28)
    stamp_in(v1, fr(sid, 25.3), 1.0, 6)
    p0 = navy("p0", "DIKABARKAN · PER BULAN", (0, -1.2, 6.5), .3)
    stamp_in(p0, fr(sid, 21.1), 1.0, 6)
    st_cam(sid, 20.0, 26.35, 2.8, 13.2, (-86, -94))
    A_["V0"] = (v0, (0, 0, 0))


def p08(n, A_):
    """Kalau 10 miliar dikali 12 bulan, setahun habis sekitar 120 miliar cuma buat gaji: 12 menara gepok (JAN..DES)
    muncul berurutan, masing-masing Rp10 M; persamaan 3D 'Rp10 M x 12 = Rp120 M'; bar tahunan raksasa tumbuh."""
    sid = "P08"
    stage()
    months = ("JAN", "FEB", "MAR", "APR", "MEI", "JUN", "JUL", "AGU", "SEP", "OKT", "NOV", "DES")
    for k, m in enumerate(months):
        r, c = divmod(k, 6)
        x, y = -3.0 + c * 1.2, .9 - r * 1.25
        t = 28.0 + .07 * k
        for j in range(8):
            b = bundle(f"t{k}_{j}", (x, y, .45 + j * .3), .66, (j % 2) * .1)
            drop(b, fr(sid, t + .02 * j), 2.5, 5)
        lbl = text3d(f"ml{k}", m, (x, y - .45, .2), .2, "hd_white", 2.0)
        pop_in(lbl, fr(sid, t), 1.0, 5)
    e0 = blue("e0", "Rp10 M", (-2.35, -1.2, 5.25), .3)
    stamp_in(e0, fr(sid, 26.64), 1.0, 6)
    e1 = gold("e1", "x 12", (-.55, -1.25, 5.25), .34)
    stamp_in(e1, fr(sid, 27.78), 1.0, 6)
    e2 = red("e2", "= Rp120 M", (1.75, -1.3, 5.25), .34)
    stamp_in(e2, fr(sid, 30.2), 1.0, 6)
    p0 = navy("p0", "SETAHUN · CUMA GAJI", (0, -1.2, 6.4), .34)
    stamp_in(p0, fr(sid, 29.26), 1.0, 6)
    st_cam(sid, 26.35, 33.05, 2.4, 12.4, (-80, -96), 16)
    A_["E2"] = (e2, (0, 0, 0))


def p09(n, A_):
    """Pos kedua adalah stadion: dari atas kota kamera meluncur ke GBLA; pin raksasa menancap di atas stadion;
    pelat POS 2 + STADION."""
    sid = "P09"
    info = kota(n)
    sx, sy, _ = info["stadium"]["c"]
    tgt = (sx, sy + 4, G0 + 8)
    camf = (tgt, -100, 24, 92.0)
    camera(sid, [(33.05, (sx + 30, sy + 120, 4), -60, 34, 200), (35.35, tgt, -100, 24, 92.0)], lens=24)
    pn = P.map_pin("pn", (sx, sy, G0 + 24), 6.0, "psb_gold", 3.0)
    slam(pn, fr(sid, 33.4), G0 + 70, G0 + 24, 7, 1.0)
    p0 = cp(gold, "p0", "POS 2", camf, -.12, .44, .07)
    stamp_in(p0, fr(sid, 33.15), 1.0, 6)
    p1 = cp(navy, "p1", "STADION", camf, .1, .27, .065)
    stamp_in(p1, fr(sid, 34.5), 1.0, 6)
    A_["S"] = (anchor("s_a", (sx, sy, G0 + 10)), (0, 0, 0))


def p10(n, A_):
    """Sejak 2024 Persib mengelola GBLA untuk 30 tahun: kamera mengitari GBLA; pita waktu 30 ubin (2024 -> 2054)
    terisi satu per satu melayang di depan stadion; logo Persib di atas; pelat KELOLA GBLA + 30 TAHUN."""
    sid = "P10"
    info = kota(n)
    sx, sy, _ = info["stadium"]["c"]
    tgt = (sx, sy, G0 + 10)
    camf = (tgt, -92, 20, 78.0)
    camera(sid, [(35.35, (sx, sy, G0 + 8), -104, 24, 88.0), (39.15, tgt, -82, 18, 74.0)], lens=24)
    y = sy - 30
    for k in range(30):
        x = sx - 29 + k * 2.0
        mb = W.MB(f"yr{k}")
        mb.box(-.85, -.4, 0, .85, .4, 2.2, "p3_gaji" if k else "psb_gold")
        ob = mb.build((x, y, G0 + 20))
        V.glow(ob, {"p3_gaji": 1.2, "psb_gold": 1.5})
        stamp_in(ob, fr(sid, 37.9 + .022 * k), 1.0, 4)
    t0 = text3d("y0", "2024", (sx - 29, y - .5, G0 + 23), 2.2, "psb_gold", 3.0)
    pop_in(t0, fr(sid, 35.68), 1.0, 6)
    t1 = text3d("y1", "2054", (sx + 29, y - .5, G0 + 23), 2.2, "hd_white", 3.0)
    pop_in(t1, fr(sid, 38.6), 1.0, 6)
    lg = logo("lg", 9.0, (sx, sy - 4, G0 + 26), em=1.2)
    pop_in(lg, fr(sid, 36.96), 1.0, 10)
    p0 = cp(navy, "p0", "KELOLA GBLA SEJAK 2024", camf, -.04, .44, .05)
    stamp_in(p0, fr(sid, 35.45), 1.0, 6)
    p1 = cp(gold, "p1", "30 TAHUN", camf, .1, .27, .07)
    stamp_in(p1, fr(sid, 38.16), 1.0, 6)
    A_["S"] = (anchor("s_a", (sx, sy, G0 + 12)), (0, 0, 0))


def p11(n, A_):
    """biaya pemeliharaannya jadi tanggungan Persib, termasuk rencana ganti rumput total: di dalam GBLA, petak rumput
    rusak (cokelat) bermunculan; lalu 12 gulungan rumput baru menggelinding menutup lapangan; pelat BIAYA PEMELIHARAAN,
    TANGGUNGAN PERSIB, GANTI RUMPUT TOTAL."""
    sid = "P11"
    arena(n, sid, flare=False)
    rnd = random.Random(5)
    pm = W.MB("worn")
    for k in range(26):
        x, y = rnd.uniform(-9.5, 9.5), rnd.uniform(-6, 6)
        r = rnd.uniform(.5, 1.3)
        pm.cyl(x, y, .07, .085, r, "p3_brown", n=10)
    wo = pm.build()
    pop_in(wo, fr(sid, 39.3), 1.0, 10)
    PW, PH = 21.0, 13.6
    for k in range(12):
        x0 = -PW / 2 + k * PW / 12
        mb = W.MB(f"turf{k}")
        mb.box(0, -PH / 2, .09, PW / 12 - .02, PH / 2, .2, "pitch1" if k % 2 else "pitch2")
        mb.box(0, -PH / 2, .02, PW / 12 - .02, PH / 2, .09, "p3_sand")
        ob = mb.build((x0, 0, 0))
        f0 = fr(sid, 42.5 + .09 * k)
        key(ob, "scale", 1, (1, .001, 1))
        key(ob, "scale", f0, (1, .001, 1))
        anim(ob, "scale", f0, f0 + 10, (1, .001, 1), (1, 1, 1), "out")
        rl = W.MB(f"roll{k}")
        rl.box(.05, -.45, 0, PW / 12 - .07, .45, .9, "pitch2")
        ro = rl.build((x0, -PH / 2, .1))
        anim(ro, "location", f0, f0 + 10, (x0, -PH / 2, .1), (x0, PH / 2, .1), "out")
        key(ro, "scale", 1, (.001,) * 3)
        key(ro, "scale", f0 - 1, (.001,) * 3)
        key(ro, "scale", f0, (1, 1, 1))
        key(ro, "scale", f0 + 10, (1, 1, 1))
        key(ro, "scale", f0 + 12, (.001,) * 3)
    camf = ((0, 0, 1.5), -96, 26, 24.0)
    camera(sid, [(39.15, (0, 0, 1.5), -110, 30, 26.0), (43.9, (0, 0, 1.5), -90, 24, 22.0)], lens=24)
    p0 = cp(navy, "p0", "BIAYA PEMELIHARAAN", camf, -.06, .44, .055)
    stamp_in(p0, fr(sid, 39.28), 1.0, 6)
    p1 = cp(blue, "p1", "TANGGUNGAN PERSIB", camf, .06, .32, .05)
    stamp_in(p1, fr(sid, 40.6), 1.0, 6)
    p2 = cp(gold, "p2", "GANTI RUMPUT TOTAL", camf, 0, .2, .055)
    stamp_in(p2, fr(sid, 42.62), 1.0, 6)
    A_["C"] = (anchor("c_a", (0, 0, 2)), (0, 0, 0))


def p12(n, A_):
    """Pos ketiga adalah laga kandang, pengamanannya bisa melibatkan 1.200 sampai 3.000 personel: plaza depan GBLA
    penuh bobotoh; barisan personel keamanan muncul bertahap (gelombang 1.200 lalu meluas sampai 3.000);
    pelat POS 3 · LAGA KANDANG + 1.200-3.000 PERSONEL."""
    sid = "P12"
    info = kota(n)
    sx, sy, _ = info["stadium"]["c"]
    gy = sy + 30.5
    rows = guards("gd", 16, 30, (sx, gy, G0 + .02), .95, 1.0, s=1.1)
    for r, ob in enumerate(rows):
        stamp_in(ob, fr(sid, (47.42 if r < 7 else 48.68) + .04 * (r % 9)), 1.0, 4)
    tgt = (sx, gy + 4, G0 + 2)
    camf = (tgt, 96, 30, 44.0)
    camera(sid, [(43.9, (sx, gy + 10, G0 + 3), 120, 24, 60.0), (49.95, tgt, 96, 30, 44.0)], lens=24)
    p0 = cp(gold, "p0", "POS 3", camf, 0, .5, .06)
    stamp_in(p0, fr(sid, 44.0), 1.0, 6)
    p1 = cp(navy, "p1", "LAGA KANDANG", camf, 0, .44, .055)
    stamp_in(p1, fr(sid, 44.88), 1.0, 6)
    p2 = cp(blue, "p2", "1.200 - 3.000 PERSONEL", camf, 0, .3, .05)
    stamp_in(p2, fr(sid, 47.42), 1.0, 6)
    A_["G"] = (anchor("g_a", (sx, gy, G0 + 2)), (0, 0, 0))


def p13(n, A_):
    """Pos keempat adalah perjalanan: peta Asia Tenggara (data Natural Earth) rebah; dari pin BANDUNG pesawat
    terbang menggambar rute ke Bangkok (Thailand), Singapura, Kuala Lumpur (Malaysia) tepat saat disebut;
    pelat POS 4 + PERJALANAN + TANDANG LIGA & ASIA."""
    sid = "P13"
    CLAMP[0] = None
    WJ.night_light(.6, "#0B1430", .4, "#081226", .7)
    gm = W.MB("gnd")
    gm.box(-60, -60, -.4, 60, 60, -.05, "ts_b4" if "ts_b4" in lp.PAL else "psb_navy")
    gm.build()
    mp = P.map_floor("map", "map_sea", 16.0, (0, 0, 0), .95)
    pos = json.load(open(os.path.join(TEX, "map_sea.json"))) if TEX else {}

    def at(nm, z=.08):
        u, v = pos[nm]
        return (-mp["w"] / 2 + u * mp["w"], mp["h"] / 2 - v * mp["h"], z)
    bd = at("BANDUNG")
    pb = P.map_pin("pb", bd, .55, "psb_gold", 3.0)
    pop_in(pb, fr(sid, 50.2), 1.0, 8)
    for k, (nm, t) in enumerate((("BANGKOK", 53.0), ("SINGAPURA", 53.28), ("KUALA LUMPUR", 53.82))):
        dst = at(nm)
        pts = [(bd[0] + (dst[0] - bd[0]) * u, bd[1] + (dst[1] - bd[1]) * u, .1 + 2.6 * 4 * u * (1 - u))
               for u in [i / 16 for i in range(17)]]
        rc = P.route_curve(f"rt{k}", pts, "route", .07, 6.0)
        f0, f1 = fr(sid, t - .5), fr(sid, t + .2)
        key(rc.data, "bevel_factor_end", 1, 0.0)
        key(rc.data, "bevel_factor_end", f0, 0.0)
        key(rc.data, "bevel_factor_end", f1, 1.0)
        pn = P.map_pin(f"pn{k}", dst, .4, "pin_red", 3.0)
        pop_in(pn, f1, 1.0, 7)
        pl = plane3d(f"pl{k}", .22)
        for f in range(f0, f1 + 1):
            u = (f - f0) / max(1, f1 - f0)
            i = min(15, int(u * 16))
            a, b = pts[i], pts[i + 1]
            key(pl, "location", f, tuple(a[j] + (b[j] - a[j]) * (u * 16 - i) for j in range(3)))
            key(pl, "rotation_euler", f, (0, 0, math.atan2(b[1] - a[1], b[0] - a[0])))
        key(pl, "scale", 1, (.001,) * 3)
        key(pl, "scale", f0 - 1, (.001,) * 3)
        key(pl, "scale", f0, (1, 1, 1))
        key(pl, "scale", f1, (1, 1, 1))
        key(pl, "scale", f1 + 3, (.001,) * 3)
    for nm, dx, dy in (("BANDUNG", 0, -1.1), ("BANGKOK", 1.6, -.6), ("KUALA LUMPUR", -2.6, .1), ("SINGAPURA", 2.4, -.5)):
        x, y, _ = at(nm)
        lt = WK._text("lt_" + nm, nm, (x + dx, y + dy, .12), .58, "psb_gold" if nm == "BANDUNG" else "hd_white", 2.5,
                      rot=(0, 0, 0), depth=.03)
        pop_in(lt, fr(sid, {"BANDUNG": 50.2, "BANGKOK": 53.1, "SINGAPURA": 53.4, "KUALA LUMPUR": 53.9}[nm]), 1.0, 6)
    tgt = (0, 2.4, 0)
    camf = (tgt, -90, 82, 30.0)
    camera(sid, [(49.95, tgt, -96, 84, 33.0), (54.4, tgt, -90, 80, 29.0)], lens=24)
    for k, (fn, nm, body, x, y, sz, t) in enumerate(((gold, "p0", "POS 4", -3.3, 13.0, 1.0, 50.05),
                                                     (navy, "p1", "PERJALANAN", 2.2, 13.0, .9, 50.68),
                                                     (blue, "p2", "TANDANG LIGA + ASIA", 0, 10.6, .75, 51.84))):
        pl = fn(nm, body, (x, y, .6), sz)
        pl.rotation_euler.x = -math.radians(80)
        stamp_in(pl, fr(sid, t), 1.0, 6)
    A_["BD"] = (anchor("bd_a", bd), (0, 0, 0))


def p14(n, A_):
    """Yang jarang dibahas, musim lalu Persib kena denda AFC hampir 1 miliar gara-gara ulah oknum suporter: tribun
    GBLA dengan suar menyala; amplop surat DENDA AFC jatuh menghantam lapangan; gepok uang tersedot keluar;
    pelat JARANG DIBAHAS, DENDA AFC, HAMPIR Rp1 MILIAR, ULAH OKNUM SUPORTER."""
    sid = "P14"
    arena(n, sid)
    P.flares("fl2", 30, (-20, -15, 20, -9), 6.0, 7)
    ev = W.MB("env")
    ev.box(-1.6, -.08, 0, 1.6, .08, 2.1, "p3_env")
    ev.prism_y([(-1.6, 2.1), (1.6, 2.1), (0, 1.0)], -.1, -.08, "hd_red")
    evo = ev.build((0, -2.0, .1))
    evo.scale = (1.5, 1.5, 1.5)
    t = text3d("evt", "DENDA AFC", (0, -.12, .4), .5, "hd_ink", .3)
    t.parent = evo
    slam(evo, fr(sid, 56.8), 10.0, .1, 6, 1.5)
    for k in range(8):
        b = bundle(f"bx{k}", (-1.2 + (k % 4) * .8, -2.4, .2), .5)
        anim(b, "location", fr(sid, 58.4 + .04 * k), fr(sid, 58.4 + .04 * k) + 14, (-1.2 + (k % 4) * .8, -2.4, .2),
             (-3 + k * .9, -6.5, 4.5 + (k % 3)), "out")
        pop_in(b, fr(sid, 58.4 + .04 * k), 1.0, 5)
    camf = ((0, -2.0, 3.4), -90, 12, 15.0)
    camera(sid, [(54.4, (0, 2, 4.4), -96, 22, 22.0), (56.6, (0, -1.0, 3.4), -92, 14, 16.0),
                 (61.35, (0, -2.0, 3.4), -88, 11, 15.0)], lens=24)
    p0 = cp(navy, "p0", "JARANG DIBAHAS", camf, -.08, .44, .055)
    stamp_in(p0, fr(sid, 54.5), 1.0, 6)
    p1 = cp(red, "p1", "DENDA AFC", camf, .1, .32, .065)
    stamp_in(p1, fr(sid, 56.8), 1.0, 6)
    p2 = cp(gold, "p2", "HAMPIR Rp1 MILIAR", camf, -.02, .2, .055)
    stamp_in(p2, fr(sid, 57.68), 1.0, 6)
    p3 = cp(crm, "p3", "ULAH OKNUM SUPORTER", camf, 0, -.38, .04)
    stamp_in(p3, fr(sid, 59.8), 1.0, 6)
    A_["EV"] = (evo, (0, 0, 1.0))


# ================================================================== TOTAL
def p15(n, A_):
    """Kalau ditotal, berbagai sumber memperkirakan anggaran Persib sekitar 160 miliar semusim: bar bertumpuk PRESISI
    — GAJI Rp120 M (biru) + POS LAIN ±Rp40 M (emas: stadion, laga kandang, perjalanan, denda) = Rp160 M; logo
    Persib di puncak; pelat ANGGARAN SEMUSIM + ±Rp160 M."""
    sid = "P15"
    stage()
    unit = 4.6 / 1.6e11
    base = (0.0, .4, .45)
    grid_lines("gl", base, unit, [4e10, 8e10, 1.2e11, 1.6e11], 3.6)
    sb_ = stacked_bar("sg", [(1.2e11, "p3_gaji", 61.5), (4.0e10, "p3_lain", 62.9)], base, unit, 2.2, sid)
    l0 = blue("l0", "GAJI Rp120 M", (0, -1.0, (sb_[0][1] + sb_[0][2]) / 2), .28)
    pop_in(l0, fr(sid, 61.9), 1.0, 6)
    l1 = gold("l1", "POS LAIN ±Rp40 M", (0, -1.0, (sb_[1][1] + sb_[1][2]) / 2), .22)
    stamp_in(l1, fr(sid, 63.1), 1.0, 6)
    for k, (txt, t) in enumerate((("STADION", 63.3), ("LAGA KANDANG", 63.45), ("PERJALANAN", 63.6), ("DENDA", 63.75))):
        tl = crm(f"t{k}", txt, (2.5, -.9, 4.4 - k * .55), .17)
        pop_in(tl, fr(sid, t), 1.0, 5)
    lg = logo("lg", 1.1, (-1.9, -.4, sb_[1][2] - .9), em=1.2)
    pop_in(lg, fr(sid, 64.7), 1.0, 8)
    p0 = navy("p0", "ANGGARAN SEMUSIM", (0, -1.2, 6.55), .34)
    stamp_in(p0, fr(sid, 61.5), 1.0, 6)
    p1 = red("p1", "±Rp160 M", (.6, -1.3, 5.7), .42)
    stamp_in(p1, fr(sid, 64.65), 1.0, 6)
    st_cam(sid, 61.35, 66.95, 2.9, 12.2, (-88, -93))
    A_["P1"] = (p1, (0, 0, 0))


def p16(n, A_):
    """atau 4,7 miliar setiap pertandingan: 34 ubin laga (bola di tiap ubin) menyala berurutan; satu ubin melompat
    maju bertanda Rp4,7 M; persamaan Rp160 M ÷ 34 LAGA."""
    sid = "P16"
    stage()
    tiles = []
    for k in range(34):
        r, c = divmod(k, 7)
        x, z = -2.46 + c * .82, 4.3 - r * .82
        mb = W.MB(f"lg{k}")
        mb.box(-.38, -.08, 0, .38, .08, .72, "p3_month" if k != 16 else "psb_gold")
        ob = mb.build((x, .5, z))
        V.glow(ob, {"p3_month": .7, "psb_gold": 1.0})
        bl = ball(f"bl{k}", (0, -.15, .36), .2)
        bl.parent = ob
        stamp_in(ob, fr(sid, 67.0 + .025 * k), 1.0, 4)
        tiles.append(ob)
    hl = tiles[16]
    x0, y0, z0 = tuple(hl.location)
    anim(hl, "location", fr(sid, 67.3), fr(sid, 67.3) + 8, (x0, y0, z0), (x0, -1.0, z0 + .2), "back")
    anim(hl, "scale", fr(sid, 67.3), fr(sid, 67.3) + 8, (1, 1, 1), (1.7, 1.7, 1.7), "back")
    eq = ink("eq", "Rp160 M : 34 LAGA", (0, -1.2, 6.45), .3)
    stamp_in(eq, fr(sid, 67.05), 1.0, 6)
    v = red("v", "±Rp4,7 M / LAGA", (0, -1.4, .75), .42)
    stamp_in(v, fr(sid, 67.3), 1.0, 6)
    st_cam(sid, 66.95, 69.95, 2.8, 12.6, (-93, -87))
    A_["V"] = (v, (0, 0, 0))


# ================================================================== PELAJARAN
def p17(n, A_):
    """Pelajarannya buat kamu yang punya usaha: hadiah dan bonus itu tambahan, bukan pondasi: rumah usaha berdiri di
    atas PONDASI 2 lapis (PEMASUKAN RUTIN + PENGELUARAN TERCATAT); trofi & pita BONUS hinggap di atap sebagai
    hiasan; pelat TAMBAHAN, BUKAN PONDASI."""
    sid = "P17"
    stage()
    f0 = W.MB("fnd0")
    f0.box(-2.6, -.6, .45, 2.6, 1.6, 1.15, "p3_found")
    a0 = f0.build()
    V.glow(a0, {"p3_found": .25})
    grow(a0, fr(sid, 70.2), fr(sid, 70.2) + 8)
    f1 = W.MB("fnd1")
    f1.box(-2.3, -.5, 1.15, 2.3, 1.5, 1.8, "p3_found2")
    a1 = f1.build()
    V.glow(a1, {"p3_found2": .25})
    grow(a1, fr(sid, 70.6), fr(sid, 70.6) + 8)
    hs = W.MB("house")
    hs.box(-1.8, -.2, 1.8, 1.8, 1.3, 3.9, "p3_wall")
    hs.prism_x([(-.4, 3.9), (1.5, 3.9), (.55, 5.0)], -2.0, 2.0, "p3_roof")
    hs.box(-.4, -.24, 1.8, .4, -.2, 3.0, "p3_desk")
    for x in (-1.2, 1.2):
        hs.box(x - .35, -.24, 2.6, x + .35, -.2, 3.3, "jb_win")
    ho = hs.build()
    pop_in(ho, fr(sid, 70.9), 1.0, 8)
    l0 = crm("l0", "PEMASUKAN RUTIN", (0, -.75, .8), .2)
    stamp_in(l0, fr(sid, 70.4), 1.0, 5)
    l1 = crm("l1", "PENGELUARAN TERCATAT", (0, -.65, 1.48), .17)
    stamp_in(l1, fr(sid, 70.8), 1.0, 5)
    tr = P.trophy("tr", .8, (.55, .55, 4.75))
    drop(tr, fr(sid, 71.95), 3.0, 7)
    bn = gold("bn", "BONUS", (-1.4, -.3, 5.2), .2)
    stamp_in(bn, fr(sid, 72.55), 1.0, 6)
    p0 = navy("p0", "HADIAH & BONUS", (0, -1.2, 6.5), .34)
    stamp_in(p0, fr(sid, 71.95), 1.0, 6)
    p1 = gold("p1", "TAMBAHAN", (-1.45, -1.35, 5.75), .28)
    stamp_in(p1, fr(sid, 73.35), 1.0, 6)
    p2 = red("p2", "BUKAN PONDASI", (1.35, -1.4, 5.75), .28)
    stamp_in(p2, fr(sid, 74.01), 1.0, 6)
    st_cam(sid, 69.95, 75.15, 2.7, 12.8, (-86, -94))
    A_["HO"] = (ho, (0, 0, 3.0))


def p18(n, A_):
    """Yang bikin bisnis bertahan itu pemasukan rutin dan pengeluaran yang tercatat jelas per pos: Jalan UMKM kota
    Bandung malam — toko-toko ramai; koin melompat dari tiap toko ke kasir berulang (rutin); papan POS berderet di
    depan toko; pelat PEMASUKAN RUTIN + CATAT PER POS."""
    sid = "P18"
    info = kota(n, people=True)
    cx = info["hero"]["cx"]
    az = -90
    az = -86
    tgt = (cx + 3.0, Q.ROW_N - 4.0, 3.2)
    camf = ((cx + 3.0, Q.ROW_N - 2.0, 1.4), az, 46, 36.0)
    camera(sid, [(75.15, (cx + 2.5, Q.ROW_N - 1.0, 1.0), -80, 54, 44.0), (80.1, (cx + 3.0, Q.ROW_N - 2.0, 1.4), az, 46, 36.0)], lens=24)
    for k in range(5):
        x = cx - 5 + k * 3.2
        SO.coin_arc(f"cn{k}_", sid, 76.5 + .3 * k, 6, (x, Q.ROW_N - 1.5, G0 + 1.0), (cx + 3, Q.ROW_N - 8, G0 + 4.4),
                    .18, .45, 2.4, k, 16)
    for k, (txt, t) in enumerate((("GAJI", 78.6), ("SEWA", 78.75), ("BAHAN", 78.9), ("LISTRIK", 79.05))):
        pl = ink(f"ps{k}", txt, (cx - 2.8 + k * 3.6, Q.ROW_N - 8.5, G0 + 1.6), .5, face(az))
        stamp_in(pl, fr(sid, t), 1.0, 5)
    p0 = cp(dgreen, "p0", "PEMASUKAN RUTIN", camf, -.06, .44, .055)
    stamp_in(p0, fr(sid, 76.48), 1.0, 6)
    p1 = cp(navy, "p1", "CATAT JELAS PER POS", camf, .06, .27, .05)
    stamp_in(p1, fr(sid, 78.1), 1.0, 6)
    A_["H"] = (anchor("h_a", (cx, Q.ROW_N, G0 + 3)), (0, 0, 0))


def p19(n, A_):
    """Template Finance Business Tracker-nya ada di link bio: HP raksasa berisi TRACKER bergulir; pelat TEMPLATE,
    FINANCE BUSINESS TRACKER, LINK DI BIO + panah."""
    sid = "P19"
    stage()
    ph = SO.phone("ph", "scr_tracker", 4.6, (-1.4, .6, .3), .12, sid, 80.15, n, .35, 80.8)
    p0 = navy("p0", "TEMPLATE", (1.4, -1.1, 5.7), .4)
    pop_in(p0, fr(sid, 80.15), 1.0, 6)
    p1 = dgreen("p1", "FINANCE BUSINESS", (1.4, -1.25, 4.85), .3)
    stamp_in(p1, fr(sid, 80.4), 1.0, 6)
    p1b = gold("p1b", "TRACKER", (1.4, -1.3, 4.15), .34)
    stamp_in(p1b, fr(sid, 81.19), 1.0, 6)
    p2 = blue("p2", "LINK DI BIO", (1.5, -1.4, 3.1), .42)
    stamp_in(p2, fr(sid, 81.91), 1.0, 6)
    ao = arrow3d("ao", (1.6, -1.3, 1.5), 1.0, "psb_gold", True, .5)
    pop_in(ao, fr(sid, 81.95), 1.0, 6)
    bob(ao, fr(sid, 81.95) + 6, n_all(n), .15, 16)
    st_cam(sid, 80.1, 82.68, 2.7, 12.6, (-93, -87))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


# ================================================================== CTA
def p20(n, A_):
    """Kalau kamu jadi CEO Persib sehari dan dapat tambahan 10 miliar: meja kerja CEO + papan nama CEO SEHARI, logo
    resmi Persib di dinding; gepok uang +Rp10 M jatuh menumpuk di meja; pelat CEO PERSIB SEHARI + +Rp10 MILIAR."""
    sid = "P20"
    stage()
    dk = W.MB("desk")
    dk.box(-2.4, -.6, 1.55, 2.4, .9, 1.75, "p3_desk")
    dk.box(-2.3, -.5, .45, -1.7, .8, 1.55, "p3_desk2")
    dk.box(1.7, -.5, .45, 2.3, .8, 1.55, "p3_desk2")
    dk.box(-1.7, .75, .45, 1.7, .85, 1.55, "p3_desk2")
    do = dk.build()
    pop_in(do, fr(sid, 82.8), 1.0, 8)
    nm = ink("nm", "CEO SEHARI", (0, -.75, 1.25), .24)
    stamp_in(nm, fr(sid, 83.24), 1.0, 6)
    lg = logo("lg", 2.6, (.9, 1.6, 1.8), em=1.2)
    pop_in(lg, fr(sid, 83.52), 1.0, 10)
    for c in range(3):
        bundle_tower(f"b{c}_", sid, 84.6 + .1 * c, 6, (-1.75 + (c % 2) * .9, -.1 + (c // 2) * .5, 1.75), .7, .03)
    p0 = navy("p0", "CEO PERSIB SEHARI", (0, -1.2, 6.45), .36)
    stamp_in(p0, fr(sid, 83.06), 1.0, 6)
    p1 = dgreen("p1", "+Rp10 MILIAR", (0, -1.35, 5.55), .44)
    stamp_in(p1, fr(sid, 85.12), 1.0, 6)
    st_cam(sid, 82.68, 86.5, 2.7, 12.6, (-87, -93))
    A_["P1"] = (p1, (0, 0, 0))


def p21(n, A_):
    """mau dipakai buat apa: pemain bintang, stadion, atau akademi? tiga balok bernomor 1-2-3: jersey berbintang,
    stadion mini (lapangan + tribun), akademi (gawang kecil + bola); pelat MAU DIPAKAI BUAT APA? + label."""
    sid = "P21"
    stage()
    for k, (x, key_) in enumerate(((-2.6, "psb_gold"), (0.0, "p3_gaji"), (2.6, "jb_untung"))):
        mb = W.MB(f"pd{k}")
        mb.box(-1.0, -.7, .45, 1.0, .7, 1.95, key_)
        ob = mb.build((x, .5, 0))
        V.glow(ob, {key_: .35})
        tx = text3d(f"pn{k}", str(k + 1), (0, -.75, .7), .9, "hd_white", 2.5)
        tx.parent = ob
        stamp_in(ob, fr(sid, (87.6, 88.61, 89.33)[k] - .1), 1.0, 5)
    jy = P.jersey("jy", (-2.6, .5, 1.95), .38, "psb_blue", "psb_white", "10")
    jl = G.img_plane("jyl", "lg_persib", h=.36, loc=(.27, -.1, .95), em=.9)
    jl.parent = jy
    stamp_in(jy, fr(sid, 87.6), 1.0, 6)
    sm = W.MB("mini_st")
    sm.box(-.8, -.5, 0, .8, .5, .06, "pitch2")
    for i in range(32):
        a0, a1 = 2 * math.pi * i / 32, 2 * math.pi * (i + 1) / 32
        for (r0, r1, z0, z1) in ((1.0, 1.15, 0, .35), (1.15, 1.3, .2, .6)):
            sm.poly([(r0 * math.cos(a0), r0 * .75 * math.sin(a0), z0), (r1 * math.cos(a0), r1 * .75 * math.sin(a0), z1),
                     (r1 * math.cos(a1), r1 * .75 * math.sin(a1), z1), (r0 * math.cos(a1), r0 * .75 * math.sin(a1), z0)],
                    [(0, 1, 2, 3)], "seat_a")
    smo = sm.build((0, .5, 1.95))
    stamp_in(smo, fr(sid, 88.61), 1.0, 6)
    gl = W.MB("goal")
    gl.box(-.7, 0, 0, -.62, .08, .7, "pline")
    gl.box(.62, 0, 0, .7, .08, .7, "pline")
    gl.box(-.7, 0, .62, .7, .08, .7, "pline")
    glo = gl.build((2.6, .7, 1.95))
    stamp_in(glo, fr(sid, 89.33), 1.0, 6)
    for k in range(3):
        b = ball(f"bb{k}", (2.2 + k * .4, .1, 2.12), .16)
        stamp_in(b, fr(sid, 89.4 + .05 * k), 1.0, 5)
    p0 = gold("p0", "MAU DIPAKAI BUAT APA?", (0, -1.2, 6.5), .36)
    stamp_in(p0, fr(sid, 86.59), 1.0, 6)
    for k, (txt, t, fn) in enumerate((("PEMAIN BINTANG", 87.6, gold), ("STADION", 88.61, blue),
                                       ("AKADEMI", 89.33, dgreen))):
        lb = fn(f"lb{k}", txt, ((-2.6, 0.0, 2.6)[k], -1.3, 4.45 - (k % 2) * .6), .28)
        stamp_in(lb, fr(sid, t), 1.0, 6)
    camera(sid, [(86.5, (0, .5, 2.8), -86, 10, 13.6), (88.2, (0, .5, 2.9), -90, 9, 13.4),
                 (89.9, (0, .5, 2.9), -94, 8, 13.2)], lens=24)
    A_["P0"] = (p0, (0, 0, 0))


def p22(n, A_):
    """Tulis di komen: HP kolom komentar bergulir; gelembung komentar membanjir; pelat TULIS DI KOMEN."""
    sid = "P22"
    stage()
    ph = SO.phone("ph", "scr_comments_ps3", 4.4, (0, .6, .3), 0.0, sid, 89.92, n, .6, 90.1)
    rnd = random.Random(4)
    for k in range(12):
        s = rnd.uniform(.26, .42)
        side = -1 if k % 2 else 1
        b = KC.bubble(f"bb{k}", (0, .2, 2.4), s, rot_z=side * -.12)
        f0 = fr(sid, 89.95 + .05 * k)
        key(b, "scale", 1, (.001,) * 3)
        key(b, "scale", f0, (.001,) * 3)
        anim(b, "scale", f0, f0 + 6, (.001,) * 3, (1, 1, 1), "back")
        anim(b, "location", f0, f0 + 9, (0, .2, 2.4), (side * rnd.uniform(1.6, 3.1), rnd.uniform(-.6, .4),
                                                       rnd.uniform(.9, 4.4)), "out")
    p0 = wheat("p0", "TULIS DI KOMEN", (0, -1.2, 5.6), .44)
    stamp_in(p0, fr(sid, 89.96), 1.0, 6)
    st_cam(sid, 89.9, 90.8, 2.6, 12.8, (-88, -92))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


def p23(n, A_):
    """Follow biar nggak ketinggalan, fren: dari plaza GBLA kamera mundur naik memperlihatkan seluruh kota Bandung
    malam — ratusan rumah warga, stadion menyala, kembang api biru-putih."""
    sid = "P23"
    info = kota(n, fw=True)
    sx, sy, _ = info["stadium"]["c"]
    camera(sid, [(90.8, (sx, sy + 8, G0 + 6), -100, 18, 70), (91.6, (sx + 10, sy + 40, 6), -96, 30, 170),
                 (92.4, (20, -40, 0), -92, 46, 420)], lens=24)
    A_["S"] = (anchor("s_a", (sx, sy, G0 + 8)), (0, 0, 0))


def _wrap(sid, fn):
    def run(n, A):
        r = fn(n, A)
        _lock_plates(sid)
        return r
    return run


SCENES = {f"P{i:02d}": _wrap(f"P{i:02d}", globals()[f"p{i:02d}"]) for i in range(1, 24)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
