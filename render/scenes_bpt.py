"""Adegan "Gaji bupati vs ongkos jadi bupati" (BPT).
Rumus 3K: KAIL (gaji + tunjangan bupati cuma Rp5,8 juta/bulan; ongkos jadi bupati bisa Rp30 miliar; sisanya siapa
yang bayar?) -> KEJUTAN 1 (5 tahun = ±Rp350 juta; balik modal 30 M dari gaji butuh >400 tahun = 85 periode;
uangnya bukan dari kantong sendiri: survei KPK 82% calon punya donatur, rata-rata pengusaha setempat) -> KEJUTAN 2
(sponsor nggak gratis: imbalannya proyek & izin, proyek dibayar APBD = pajak kamu; di Senayan lebih terang: ICW 354
dari 580 anggota DPR terafiliasi bisnis; pengusaha sekalian jadi penguasa) -> PELAJARAN (tiap modal nuntut balik,
termasuk modal politik; hitung kapan tiap rupiah balik modal; template di link bio) -> CTA (berani nolak sponsor?
cerita di komen; video berikutnya ongkos jadi anggota DPR; follow).
Dunia: kota KABUPATEN diorama luas (world_bpt) — 15 dari 25 adegan di kota; studio panggung TEBAL non-neon.
Tokoh nyata, calon, partai TIDAK digambarkan; nama lembaga hanya teks biasa.

  PSB_TEX=DIR python3 render/scenes_bpt.py -- --scene B01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_tpg as ST  # noqa: E402  (helper pelat/kamera/donat; TIMELINE-nya ditimpa di bawah)
import scenes_idm as SI  # noqa: E402
import scenes_gok as SG  # noqa: E402
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_laundry as L  # noqa: E402
import world_vap as V  # noqa: E402
import world_hotel as H  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_tpg as WT  # noqa: E402
import world_bpt as WB  # noqa: E402
import scenes_nkh as K  # noqa: E402
import scenes_ojl as SO  # noqa: E402
import scenes_kcf as KC  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in, arc_move  # noqa: E402

TIMELINE = [("B01", 0.00), ("B02", 1.66), ("B03", 5.96), ("B04", 9.66), ("B05", 12.26), ("B06", 17.20),
            ("B07", 19.94), ("B08", 23.26), ("B09", 27.36), ("B10", 32.58), ("B11", 35.10), ("B12", 37.66),
            ("B13", 40.66), ("B14", 42.46), ("B15", 44.46), ("B16", 47.62), ("B17", 53.62), ("B18", 59.24),
            ("B19", 61.92), ("B20", 66.00), ("B21", 69.90), ("B22", 74.72), ("B23", 79.64), ("B24", 81.24),
            ("B25", 86.62)]
END_T = 89.2
CITY = {"B01", "B03", "B04", "B08", "B10", "B11", "B12", "B13", "B14", "B15", "B17", "B18", "B22", "B24", "B25"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
G0 = WB.G0
pulse, vanish, spin, face, slam = SG.pulse, SG.vanish, SG.spin, SG.face, SG.slam
ped, card, grow = SI.ped, SI.card, SI.grow
stamp_in, bob, drop, pin = KC.stamp_in, KC.bob, KC.drop, KC.pin
CLAMP = KC.CLAMP
cp, cam_pt, donut, chain, anchor = ST.cp, ST.cam_pt, ST.donut, ST.chain, ST.anchor
sb, gold, red, green, navy, crm, wheat = KC.sb, KC.gold, KC.red, KC.green, KC.navy, ST.crm, ST.wheat

lp.PAL.update({"bp_grn": "#1F6B45", "pl_grn2": "#123E28", "seat_g": "#E3B04A", "seat_n": "#5E6470",
               "seat_n2": "#454A55", "q_red": "#E0262F"})
SI.DARK.update({"bp_grn": "pl_grn2"})


def dgreen(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "bp_grn", rot_z, "hd_white", em=.18, txt_em=.3)


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def kota(n, people=True):
    CLAMP[0] = None
    return WB.city_bpt(n_all(n), people=people)


def stage(theme="money", c=(0, 0, 2.4), s=1.5, lim=2.15):
    CLAMP[0] = lim
    return WB.studio(c, s, theme=theme)


def st_cam(sid, t0, t1, z=2.4, d=12.6, sweep=(-84, -96), el=7):
    KC.st_cam(sid, t0, t1, z, d, sweep, el)


# ------------------------------------------------------------------ properti
def pallet(name, loc, nx=5, ny=4, nz=8, s=1.0):
    """tumpukan uang merah (Rp100.000-an) berbentuk blok; pivot di dasar."""
    ob = H.money_pallet(name, nx, ny, nz, s).build(loc)
    V.glow(ob, {"money_red": .12})
    return ob


def qmark(name, loc, size=6.0, rot_z=0.0, key_="q_red"):
    t = WK._text(name, "?", loc, size, key_, .8, depth=.5 * size / 6)
    t.rotation_euler.z = rot_z
    return t


def mini_pendopo(name, loc, s=1.0, key_roof="pd_roof"):
    """ikon pendopo kecil (1 periode jabatan): lantai + 4 tiang + atap limas bertingkat."""
    mb = W.MB(name)
    mb.box(-.5 * s, -.4 * s, 0, .5 * s, .4 * s, .1 * s, "pd_floor")
    for sx in (-.38, .38):
        for sy in (-.28, .28):
            mb.box((sx - .04) * s, (sy - .04) * s, .1 * s, (sx + .04) * s, (sy + .04) * s, .5 * s, "pd_wood")
    mb.poly(*WB._hip(0, 0, .5 * s, .62 * s, .5 * s, .3 * s, .2 * s, .2 * s), key_roof)
    mb.poly(*WB._hip(0, 0, .7 * s, .3 * s, .2 * s, .05 * s, .02 * s, .22 * s), "pd_roof2")
    return mb.build(loc)


def gold_chair(name, loc, s=1.0, rot_z=0.0):
    mb = W.MB(name)
    mb.box(-.55 * s, -.5 * s, 0, .55 * s, .5 * s, .55 * s, "hd_gold")
    mb.box(-.55 * s, .35 * s, .55 * s, .55 * s, .5 * s, 1.7 * s, "hd_gold")
    mb.box(-.45 * s, -.45 * s, .55 * s, .45 * s, .3 * s, .65 * s, "fl_r")
    for sx in (-1, 1):
        mb.box(sx * .55 * s - .07 * s, -.5 * s, .55 * s, sx * .55 * s + .07 * s, .45 * s, .95 * s, "hd_gold")
    ob = mb.build(loc)
    ob.rotation_euler.z = rot_z
    V.glow(ob, {"hd_gold": .35})
    return ob


def briefcase(name, loc, s=1.0):
    mb = W.MB(name)
    L.rbox(mb, -.45 * s, -.14 * s, 0, .45 * s, .14 * s, .62 * s, "pj_exc2", c=.05 * s)
    mb.box(-.15 * s, -.04 * s, .62 * s, .15 * s, .04 * s, .72 * s, "pj_exc2")
    mb.box(-.46 * s, -.15 * s, .3 * s, .46 * s, .15 * s, .34 * s, "hd_gold")
    return mb.build(loc)


def coin_stream(prefix, sid, t, n, p0, p1, dt=.06, s=.8, arc=6.0, seed=1, dur=18):
    SO.coin_arc(prefix, sid, t, n, p0, p1, dt, s, arc, seed, dur)


def money_fly(prefix, sid, t, n, p0, p1, dt=.08, s=1.0, arc=8.0, seed=2, dur=20):
    """ikat uang merah beterbangan dari p0 ke p1 (berputar)."""
    rnd = random.Random(seed)
    for i in range(n):
        mb = W.MB(f"{prefix}{i}")
        H.money_bundle(mb, 0, 0, 0, s)
        ob = mb.build(p0)
        f0 = fr(sid, t + dt * i)
        q0 = (p0[0] + rnd.uniform(-1, 1), p0[1] + rnd.uniform(-1, 1), p0[2])
        q1 = (p1[0] + rnd.uniform(-2, 2), p1[1] + rnd.uniform(-1.5, 1.5), p1[2] + rnd.uniform(-.5, .5))
        arc_move(ob, f0, f0 + dur, q0, q1, arc, "inout")
        key(ob, "scale", 1, (.001,) * 3)
        key(ob, "scale", f0, (.001,) * 3)
        key(ob, "scale", f0 + 3, (1, 1, 1))
        anim(ob, "rotation_euler", f0, f0 + dur, (0, 0, rnd.uniform(0, 3)), (rnd.uniform(1, 3), 0, rnd.uniform(3, 6)),
             "linear")


# ================================================================== KAIL
def b01(n, A_):
    """Gaji bupati di daerah kamu: dari udara kota kabupaten diorama luas kamera menukik ke PENDOPO KABUPATEN (joglo)
    di balik alun-alun yang ramai kampanye; pelat GAJI BUPATI + DI DAERAH KAMU."""
    sid = "B01"
    info = kota(n)
    px, py, pz = info["pendopo"]["face"]
    az = -92
    tgt = (px, py - 4, 7.0)
    camf = (tgt, az, 16, 50.0)
    camera(sid, [(0.0, (60, -30, 0), -98, 56, 520), (1.0, (px + 6, py - 8, 8), -96, 30, 120),
                 (1.66, tgt, az, 16, 50.0)], lens=24)
    p0 = cp(gold, "p0", "GAJI BUPATI", camf, 0, .42, .08)
    stamp_in(p0, fr(sid, .5), 1.0, 6)
    p1 = cp(navy, "p1", "DI DAERAH KAMU", camf, .2, .22, .05)
    pop_in(p1, fr(sid, 1.1), 1.0, 6)
    A_["PD"] = (info["pendopo"]["text"], (0, 0, 0))


def b02(n, A_):
    """kalau dijumlah sama tunjangan jabatannya, cuma 5,8 juta sebulan: SLIP PENGHASILAN raksasa (gaji pokok
    Rp2,1 jt + tunjangan Rp3,78 jt = Rp5,88 jt); tumpukan koin kecil; pelat GAJI + TUNJANGAN, Rp5,8 JUTA, SEBULAN."""
    sid = "B02"
    stage("money")
    sl = card("sl", "slip_bpt", 4.3, (-1.35, .6, .35), .1, .95, sid, 1.75)
    p0 = navy("p0", "GAJI + TUNJANGAN", (1.45, -1.1, 4.65), .34)
    pop_in(p0, fr(sid, 2.3), 1.0, 6)
    p1 = gold("p1", "Rp5,8 JUTA", (1.6, -1.35, 3.55), .56)
    stamp_in(p1, fr(sid, 3.66), 1.0, 6)
    p2 = crm("p2", "SEBULAN", (1.9, -1.2, 2.5), .38)
    stamp_in(p2, fr(sid, 4.86), 1.0, 6)
    for k in range(6):
        c = KC.coin_stack(f"cs{k}", (1.0 + k * .42, .3, .45), 1 + k % 3, .3)
        pop_in(c, fr(sid, 3.8 + .06 * k), 1.0, 5)
    st_cam(sid, 1.66, 5.96, 2.4, 12.6, (-86, -94))
    A_["SL"] = (sl, (0, 0, 1.5))


def b03(n, A_):
    """Padahal ongkos buat jadi bupati bisa sampai 30 miliar: KAMPANYE di alun-alun — panggung, layar baliho, massa
    bersorak, bendera warna-warni; ikat uang merah berhamburan ke panggung; pelat ONGKOS JADI BUPATI + Rp30 MILIAR."""
    sid = "B03"
    info = kota(n)
    sx, sy, sz = info["stage"]["stage"]
    az = -84
    tgt = (sx + 2, sy - 2, 4.0)
    camf = (tgt, az, 18, 34.0)
    camera(sid, [(5.96, (sx - 2, sy - 3, 2.6), -100, 10, 16), (6.8, tgt, az, 16, 31), (9.66, tgt, az, 18, 34.0)],
           lens=24)
    money_fly("mf", sid, 7.0, 16, (sx + 14, sy - 14, 18), (sx, sy, sz + .4), .07, 1.1, 6.0, 3, 18)
    pl = pallet("pl", (sx + 7.0, sy - 1.0, G0 + .1), 4, 3, 6, .8)
    grow(pl, fr(sid, 8.1), fr(sid, 8.1) + 10, 1.0)
    p0 = cp(navy, "p0", "ONGKOS JADI BUPATI", camf, -.04, .42, .05)
    pop_in(p0, fr(sid, 6.86), 1.0, 6)
    p1 = cp(red, "p1", "Rp30 MILIAR", camf, .1, .2, .08)
    stamp_in(p1, fr(sid, 8.17), 1.0, 6)
    A_["ST"] = (info["stage"]["screen"], (0, 0, 0))


def b04(n, A_):
    """Terus, sisanya siapa yang bayar?: di depan pendopo — tumpukan koin kecil (gaji) vs blok uang raksasa; tanda
    tanya merah raksasa berputar di atas pendopo; pelat SISANYA + SIAPA YANG BAYAR?"""
    sid = "B04"
    info = kota(n)
    ax_, ay_, az_ = info["pendopo"]["alun"]
    az = -94
    tgt = (ax_, ay_ + 4, 8.0)
    camf = (tgt, az, 14, 44.0)
    camera(sid, [(9.66, (ax_ - 6, ay_ + 2, 6), -110, 20, 40), (11.0, tgt, az, 15, 46), (12.26, tgt, az, 14, 44.0)],
           lens=24)
    cs = KC.coin_stack("cs", (ax_ - 6, ay_ - 2, G0 + .1), 4, .9)
    pop_in(cs, fr(sid, 9.8), 1.0, 6)
    pl = pallet("pl", (ax_ + 4, ay_ - 2, G0 + .1), 5, 4, 10, 1.0)
    grow(pl, fr(sid, 10.0), fr(sid, 10.0) + 12, 1.0)
    q = qmark("q", (ax_, ay_ + 8, G0 + 16), 9.0, face(az))
    stamp_in(q, fr(sid, 10.85), 1.0, 7)
    anim(q, "rotation_euler", fr(sid, 10.85), n_all(n), (math.pi / 2, 0, face(az) - .3), (math.pi / 2, 0, face(az) + .3),
         "inout")
    p0 = cp(crm, "p0", "SISANYA", camf, -.2, .44, .05)
    pop_in(p0, fr(sid, 10.62), 1.0, 6)
    p1 = cp(red, "p1", "SIAPA YANG BAYAR?", camf, .05, .24, .06)
    stamp_in(p1, fr(sid, 10.86), 1.0, 6)
    A_["Q"] = (q, (0, 0, 0))


# ================================================================== KEJUTAN 1
def b05(n, A_):
    """5 tahun menjabat, gaji plus tunjangan terkumpul sekitar 350 juta: 5 kolom TAHUN 1-5, tiap kolom 12 koin
    (12 bulan) bertumpuk berurutan = 60 x Rp5,88 jt = Rp352,8 jt; pelat 5 TAHUN, 60 x Rp5,88 JT, ±Rp350 JUTA."""
    sid = "B05"
    stage("money")
    for c in range(5):
        x = -2.6 + c * 1.3
        lb = crm(f"lb{c}", f"TH {c + 1}", (x, -.9, .62), .22)
        pop_in(lb, fr(sid, 12.35 + .08 * c), 1.0, 5)
        for m in range(12):
            mb = W.MB(f"cn{c}_{m}")
            mb.cyl(0, 0, 0, .17, .48, "coin_g", n=22)
            ob = mb.build((x, .3, .45 + m * .2))
            V.glow(ob, {"coin_g": .35})
            drop(ob, fr(sid, 12.6 + (c * 12 + m) * .045), 2.0, 5)
    p0 = navy("p0", "5 TAHUN", (-1.4, -1.2, 5.0), .44)
    stamp_in(p0, fr(sid, 12.3), 1.0, 6)
    p1 = crm("p1", "60 BULAN x Rp5,88 JT", (1.0, -1.1, 4.1), .3)
    pop_in(p1, fr(sid, 13.6), 1.0, 6)
    p2 = gold("p2", "± Rp350 JUTA", (.4, -1.4, 3.15), .52)
    stamp_in(p2, fr(sid, 15.36), 1.0, 6)
    st_cam(sid, 12.26, 17.20, 2.5, 12.6, (-94, -86))
    A_["P2"] = (p2, (0, 0, 0))


def b06(n, A_):
    """Kalau mau balik modal 30 miliar cuma dari gaji: dua bar PRESISI di grid tiap Rp5 M — GAJI 5 TAHUN Rp0,35 M
    (garis tipis) vs ONGKOS Rp30 M (menjulang); pelat BALIK MODAL? + CUMA DARI GAJI + 1 : 85."""
    sid = "B06"
    stage("red")
    unit = 4.5 / 30.0
    bs = ST.bars_chart("b", [(30.0, "hd_red", 17.4), (.3528, "coin_g", 18.3)], (-.2, .3, .45), unit, 1.6, 2.9,
                       [5, 10, 15, 20, 25, 30], sid)
    l0 = crm("l0", "ONGKOS", (bs[0][1], -1.5, .3), .3)
    pop_in(l0, fr(sid, 17.3), 1.0, 6)
    l1 = crm("l1", "GAJI 5 TAHUN", (bs[1][1], -1.5, .3), .28)
    pop_in(l1, fr(sid, 18.3), 1.0, 6)
    v0 = red("v0", "Rp30 M", (bs[0][1] + 1.25, -.9, bs[0][2] - .7), .36)
    stamp_in(v0, fr(sid, 18.22), 1.0, 6)
    v1 = gold("v1", "Rp0,35 M", (bs[1][1], -.8, 1.25), .34)
    stamp_in(v1, fr(sid, 18.98), 1.0, 6)
    p0 = navy("p0", "BALIK MODAL?", (.9, -1.2, 5.25), .38)
    pop_in(p0, fr(sid, 17.5), 1.0, 6)
    p1 = sb("p1", "1 : 85", (1.55, -1.3, 2.6), .5, "hd_ink", 0.0, "hd_gold", em=.1, txt_em=.4)
    stamp_in(p1, fr(sid, 19.45), 1.0, 6)
    st_cam(sid, 17.20, 19.94, 2.6, 12.8, (-88, -94))
    A_["B0"] = (bs[0][0], (0, 0, 0))


def b07(n, A_):
    """butuh lebih dari 400 tahun: 85 ikon pendopo kecil (1 ikon = 1 periode 5 tahun) muncul cepat berderet
    (5 x 17); pelat 85 PERIODE + LEBIH DARI 400 TAHUN."""
    sid = "B07"
    stage("power")
    k = 0
    tb = W.MB("trib")
    for r in range(5):
        tb.box(-4.2, .3 + r * .5 - .3, 0, 4.2, .3 + r * .5 + .25, .15 + r * .48, "kp_stage")
        tb.box(-4.22, .3 + r * .5 - .32, .15 + r * .48, 4.22, .3 + r * .5 + .27, .19 + r * .48, "kp_stage2")
    trib = tb.build((0, 0, 0))
    V.glow(trib, {"kp_stage2": .5})
    pop_in(trib, fr(sid, 19.96), 1.0, 5)
    for r in range(5):
        for c in range(17):
            x = -3.68 + c * .46
            ob = mini_pendopo(f"mp{k}", (x, .3 + r * .5, .19 + r * .48), .31, "pd_roof" if k < 84 else "q_red")
            pop_in(ob, fr(sid, 20.0 + k * .016), 1.0, 4)
            k += 1
    p0 = navy("p0", "85 PERIODE", (-1.3, -1.2, 6.3), .42)
    stamp_in(p0, fr(sid, 21.0), 1.0, 6)
    p1 = gold("p1", "> 400 TAHUN", (.6, -1.4, 5.35), .6)
    stamp_in(p1, fr(sid, 21.42), 1.0, 6)
    p2 = crm("p2", "Rp30 M ÷ Rp70,6 JT/TAHUN", (.3, -1.2, 4.5), .26)
    pop_in(p2, fr(sid, 22.0), 1.0, 6)
    camera(sid, [(19.94, (0, 1.0, 2.2), -90, 20, 12.5), (21.6, (0, 1.0, 3.0), -92, 16, 14.2),
                 (23.26, (0, 1.0, 3.0), -95, 15, 14.6)], lens=24)
    A_["P1"] = (p1, (0, 0, 0))


def b08(n, A_):
    """Uang sebanyak itu jelas nggak semua dari kantong sendiri: blok uang raksasa jatuh di alun-alun depan
    pendopo; dompet kecil 'kantong sendiri' di sebelahnya; pelat UANG SEBANYAK ITU + BUKAN DARI KANTONG SENDIRI."""
    sid = "B08"
    info = kota(n)
    ax_, ay_, _ = info["pendopo"]["alun"]
    az = -100
    tgt = (ax_ + 2, ay_ - 2, 4.0)
    camf = (tgt, az, 20, 36.0)
    camera(sid, [(23.26, (ax_ + 8, ay_ - 4, 10), -86, 34, 70), (25.0, tgt, az, 22, 40), (27.36, tgt, az, 20, 36.0)],
           lens=24)
    pl = pallet("pl", (ax_ + 3, ay_ - 2, G0 + .1), 6, 4, 12, 1.0)
    slam(pl, fr(sid, 23.5), G0 + 30, G0 + .1, 8, 1.0)
    wl = W.MB("wl")
    L.rbox(wl, -.9, -.2, 0, .9, .2, 1.2, "pd_wood2", c=.1)
    wl.box(-.6, -.24, .5, .6, -.2, .8, "hd_gold")
    wo = wl.build((ax_ - 6, ay_ - 4, G0 + .1))
    wo.rotation_euler.z = face(az)
    pop_in(wo, fr(sid, 26.3), 1.0, 6)
    x = V.xmark("x", (ax_ - 6, ay_ - 4.4, G0 + 1.4), 2.4, "x_red", 1.4)
    x.rotation_euler.z = face(az)
    stamp_in(x, fr(sid, 26.6), 2.4, 5)
    p0 = cp(wheat, "p0", "UANG SEBANYAK ITU", camf, 0, .44, .055)
    pop_in(p0, fr(sid, 23.3), 1.0, 6)
    p1 = cp(red, "p1", "BUKAN DARI KANTONG SENDIRI", camf, 0, .24, .045)
    stamp_in(p1, fr(sid, 25.48), 1.0, 6)
    A_["PL"] = (pl, (0, 0, 3))


def b09(n, A_):
    """Survei KPK menemukan 82% calon kepala daerah mengaku punya donatur: donat PRESISI 82,3% (emas) vs 17,7%;
    pelat 82%, SURVEI KPK 2018, CALON KEPALA DAERAH, PUNYA DONATUR."""
    sid = "B09"
    stage("power")
    a = 360 * .823
    donut("dn", (0, .6, 2.9), [(0, a, "ch_gold"), (a, 360, "ch_grey")], 1.2, 2.25, .5, sid, 29.1, .011)
    p0 = gold("p0", "82%", (0, -.1, 2.32), .78)
    stamp_in(p0, fr(sid, 29.1), 1.0, 6)
    p1 = navy("p1", "SURVEI KPK 2018", (-.6, -1.2, 5.2), .36)
    pop_in(p1, fr(sid, 27.4), 1.0, 6)
    p2 = crm("p2", "CALON KEPALA DAERAH", (.9, -1.15, 4.6), .26)
    pop_in(p2, fr(sid, 30.42), 1.0, 6)
    p3 = red("p3", "PUNYA DONATUR", (0, -1.35, .7), .46)
    stamp_in(p3, fr(sid, 32.12), 1.0, 6)
    camera(sid, [(27.36, (0, 0, 2.7), -86, 7, 12.8), (30.0, (0, 0, 2.7), -90, 7, 12.2),
                 (32.58, (0, 0, 2.7), -94, 7, 12.4)], lens=24)
    A_["DN"] = (p0, (0, 0, 0))


def b10(n, A_):
    """dan rata-rata pengusaha setempat: distrik usaha — menara KONTRAKTOR, kantor TAMBANG & PROPERTI ditandai pin;
    aliran koin emas dari gedung-gedung itu ke panggung kampanye; pelat PENGUSAHA SETEMPAT."""
    sid = "B10"
    info = kota(n)
    kx, ky, kz = info["kontr"]["face"]
    sx, sy, sz = info["stage"]["stage"]
    az = -104
    tgt = (kx - 8, ky - 6, 18.0)
    camf = (tgt, az, 18, 120.0)
    camera(sid, [(32.58, (kx, ky, 26), -96, 24, 90), (34.0, tgt, az, 19, 115), (35.10, tgt, az, 18, 120.0)],
           lens=24)
    srcs = [info["kontr"]["top"], info["kontr"]["tambang"], info["kontr"]["properti"]]
    for k, (x, y, z) in enumerate(srcs):
        pp = pin(f"pn{k}", (x, y, z + 2.0), 5.0)
        pp.rotation_euler.z = face(az)
        pop_in(pp, fr(sid, 33.0 + .12 * k), 1.0, 6)
        coin_stream(f"cn{k}", sid, 33.4 + .1 * k, 8, (x, y, z), (sx, sy, sz + 2), .07, 2.2, 22.0, k, 22)
    p0 = cp(gold, "p0", "PENGUSAHA SETEMPAT", camf, 0, .42, .055)
    stamp_in(p0, fr(sid, 33.4), 1.0, 6)
    A_["KO"] = (info["kontr"]["texts"][0], (0, 0, 0))


def b11(n, A_):
    """Sponsor itu nggak nyumbang cuma-cuma: rantai emas raksasa membentang dari menara KONTRAKTOR ke PENDOPO;
    koper uang melayang di tengah rantai; pelat SPONSOR + NGGAK CUMA-CUMA."""
    sid = "B11"
    info = kota(n)
    kx, ky, kz = info["kontr"]["top"]
    px, py, pz = info["pendopo"]["top"]
    az = -96
    tgt = ((kx + px) / 2, (ky + py) / 2 - 8, 14.0)
    camf = (tgt, az, 16, 150.0)
    camera(sid, [(35.10, (tgt[0] + 10, tgt[1], 16), -104, 18, 140), (37.66, tgt, az, 16, 150.0)], lens=24)
    lk = chain("ch", (kx - 6, ky, kz - 6), (px + 8, py, pz - 2), 18, 3.2)
    for k, c in enumerate(lk):
        pop_in(c, fr(sid, 35.3 + .035 * k), 1.0, 5)
    bc = briefcase("bc", ((kx + px) / 2, (ky + py) / 2 - 2, (kz + pz) / 2 - 6), 6.0)
    bc.rotation_euler.z = face(az)
    pop_in(bc, fr(sid, 35.9), 1.0, 7)
    bob(bc, fr(sid, 35.9) + 7, n_all(n), .6, 30)
    p0 = cp(navy, "p0", "SPONSOR", camf, -.2, .44, .055)
    pop_in(p0, fr(sid, 35.15), 1.0, 6)
    p1 = cp(red, "p1", "NGGAK CUMA-CUMA", camf, .1, .24, .06)
    stamp_in(p1, fr(sid, 36.45), 1.0, 6)
    A_["BC"] = (bc, (0, 0, 2))


# ================================================================== KEJUTAN 2
def b12(n, A_):
    """Kata pimpinan KPK, imbalannya biasanya proyek dan izin: PROYEK APBD — gedung setengah jadi, tower crane
    berputar, ekskavator menggali; SPK bercap PEMENANG dan SURAT IZIN bercap DISETUJUI melayang; pelat IMBALANNYA,
    PROYEK, + IZIN."""
    sid = "B12"
    info = kota(n)
    bx, by, bz = info["proyek"]["building"]
    az = -112
    tgt = (bx - 10, by - 14, 10.0)
    camf = (tgt, az, 18, 66.0)
    camera(sid, [(37.66, (bx - 20, by - 20, 8), -124, 14, 50), (39.0, tgt, az, 17, 62), (40.66, tgt, az, 18, 66.0)],
           lens=24)
    a, _ = cam_pt(camf, -.5, -.36, .35)
    b, _ = cam_pt(camf, .5, -.36, .35)
    d0 = card("spk", "spk_bpt", 5.2, tuple(a), face(az), .95, sid, 39.6)
    d1 = card("izn", "izin_bpt", 5.2, tuple(b), face(az), .95, sid, 40.1)
    for d_ in (d0, d1):
        bob(d_, fr(sid, 40.2), n_all(n), .4, 30)
    p0 = cp(navy, "p0", "IMBALANNYA", camf, -.15, .46, .045)
    pop_in(p0, fr(sid, 38.85), 1.0, 6)
    p1 = cp(gold, "p1", "PROYEK", camf, -.14, .3, .055)
    stamp_in(p1, fr(sid, 39.66), 1.0, 6)
    p2 = cp(red, "p2", "+ IZIN", camf, .22, .14, .05)
    stamp_in(p2, fr(sid, 40.16), 1.0, 6)
    A_["PJ"] = (info["proyek"]["sign"], (0, 0, 0))


def b13(n, A_):
    """padahal proyek itu dibayar dari APBD: gedung KAS DAERAH; arus koin emas mengalir dari kas daerah ke lokasi
    PROYEK di timur; pelat DIBAYAR + APBD."""
    sid = "B13"
    info = kota(n)
    fx, fy, fz = info["kas"]["face"]
    gx, gy, gz = info["proyek"]["building"]
    az = -100
    tgt = ((fx + gx) / 2 - 6, fy - 2, 10.0)
    camf = (tgt, az, 18, 108.0)
    camera(sid, [(40.66, (fx, fy - 4, 8), -98, 20, 60), (41.6, tgt, az, 16, 100), (42.46, tgt, az, 18, 108.0)],
           lens=24)
    coin_stream("cn", sid, 41.0, 22, (fx, fy - 2, fz + 4), (gx, gy, gz + 6), .045, 2.0, 18.0, 4, 20)
    p0 = cp(navy, "p0", "DIBAYAR DARI", camf, -.22, .46, .045)
    pop_in(p0, fr(sid, 41.3), 1.0, 6)
    p1 = cp(gold, "p1", "APBD", camf, .18, .2, .09)
    stamp_in(p1, fr(sid, 42.02), 1.0, 6)
    A_["KAS"] = (info["kas"]["text"], (0, 0, 0))


def b14(n, A_):
    """yang isinya juga pajak kamu: jalan UMKM — dari toko-toko, warung, gerobak gorengan koin pajak naik ke udara
    menuju KAS DAERAH; pelat PAJAK KAMU."""
    sid = "B14"
    info = kota(n)
    cx = info["hero"]["cx"]
    kx, ky, kz = info["kas"]["top"]
    az = -104
    tgt = (cx + 30, -20, 8.0)
    camf = (tgt, az, 20, 92.0)
    camera(sid, [(42.46, (cx + 4, -26, 3.0), -110, 12, 26), (43.4, tgt, az, 18, 80), (44.46, tgt, az, 20, 92.0)],
           lens=24)
    pts = [p for p in info["tax"] if abs(p[0] - cx) < 90][:16]
    for k, p in enumerate(pts):
        coin_stream(f"tx{k}", sid, 42.6 + .05 * k, 3, p, (kx, ky, kz + 6), .1, 1.4, 18.0, k, 24)
    p0 = cp(red, "p0", "PAJAK KAMU", camf, 0, .36, .08)
    stamp_in(p0, fr(sid, 43.2), 1.0, 6)
    A_["CART"] = (info["corner"]["carts"][0]["root"], (0, 0, 1.6))


def b15(n, A_):
    """Di Senayan, hubungannya malah lebih terang: kamera terbang ke utara menuju GEDUNG DPR berkubah hijau; lampu
    sorot menyala terang di muka gedung; pelat SENAYAN + LEBIH TERANG."""
    sid = "B15"
    info = kota(n)
    dx, dy, dz = info["dpr"]["face"]
    az = -90
    tgt = (dx, dy, 14.0)
    camf = (tgt, az, 14, 86.0)
    camera(sid, [(44.46, (dx, 60, 30), -90, 40, 140), (45.8, tgt, az, 16, 96), (47.62, tgt, az, 14, 86.0)], lens=24)
    lt = V.area("dp_flood", (dx, dy - 30, 26), (dx, dy, 12), 0.0, 40, (1.0, .92, .78))
    for f, e in ((1, 0.0), (fr(sid, 46.5), 0.0), (fr(sid, 46.75), 90000.0), (n_all(n), 60000.0)):
        lt.data.energy = e
        lt.data.keyframe_insert("energy", frame=f)
    p0 = cp(navy, "p0", "SENAYAN", camf, -.15, .44, .06)
    pop_in(p0, fr(sid, 44.62), 1.0, 6)
    p1 = cp(gold, "p1", "LEBIH TERANG", camf, .1, .24, .065)
    stamp_in(p1, fr(sid, 46.64), 1.0, 6)
    A_["DPR"] = (info["dpr"]["text"], (0, 0, 0))


def b16(n, A_):
    """ICW mencatat 354 dari 580 anggota DPR terafiliasi bisnis: ruang sidang setengah lingkaran 580 kursi (PRESISI);
    354 kursi berubah emas berurutan (59 blok x 6); pelat ICW, 354, DARI 580, TERAFILIASI BISNIS, ±61%."""
    sid = "B16"
    stage("power")
    rows = 10
    rs = [2.0 + .27 * k for k in range(rows)]
    tot = sum(rs)
    cnt = [int(round(580 * r / tot)) for r in rs]
    cnt[-1] += 580 - sum(cnt)
    seats = []
    for k, (r, m) in enumerate(zip(rs, cnt)):
        for i in range(m):
            th = math.pi * (1 - (i + .5) / m)
            seats.append((th, r, k))
    seats.sort(key=lambda s: (-s[0], s[1]))
    base = W.MB("seats")
    gold_pos = []
    for idx, (th, r, k) in enumerate(seats):
        x, y, z = r * math.cos(th), .6 + r * math.sin(th) * .85, .3 + k * .1
        base.box(x - .07, y - .07, z, x + .07, y + .07, z + .16, "seat_n" if k % 2 else "seat_n2")
        if idx < 354:
            gold_pos.append((x, y, z))
    V.glow(base.build(), {"seat_n": .05})
    for g in range(59):
        mb = W.MB(f"sg{g}")
        for (x, y, z) in gold_pos[g * 6:(g + 1) * 6]:
            mb.box(x - .085, y - .085, z - .01, x + .085, y + .085, z + .2, "seat_g")
        ob = mb.build()
        V.glow(ob, {"seat_g": .6})
        pop_in(ob, fr(sid, 48.3 + g * .028), 1.0, 4)
    pd = W.MB("podium")
    pd.box(-.6, -.3, .3, .6, .3, 1.0, "hd_navy")
    pd.build((0, .1, 0))
    p0 = navy("p0", "ICW · 2024", (-1.7, -1.2, 5.0), .34)
    pop_in(p0, fr(sid, 47.7), 1.0, 6)
    p1 = gold("p1", "354", (-1.0, -1.4, 3.95), .7)
    stamp_in(p1, fr(sid, 48.34), 1.0, 6)
    p2 = crm("p2", "DARI 580", (1.3, -1.3, 4.0), .46)
    stamp_in(p2, fr(sid, 50.66), 1.0, 6)
    p3 = red("p3", "TERAFILIASI BISNIS", (0, -1.5, 2.95), .44)
    stamp_in(p3, fr(sid, 52.54), 1.0, 6)
    p4 = crm("p4", "± 61%", (2.3, -1.2, 5.0), .3)
    pop_in(p4, fr(sid, 51.2), 1.0, 6)
    camera(sid, [(47.62, (0, 1.2, 2.2), -88, 26, 12.4), (50.6, (0, 1.2, 2.2), -91, 24, 12.0),
                 (53.62, (0, 1.2, 2.2), -94, 22, 12.2)], lens=24)
    A_["P1"] = (p1, (0, 0, 0))


def b17(n, A_):
    """Jadi banyak pengusaha yang nggak cuma membiayai penguasa, tapi sekalian jadi penguasa: plaza GEDUNG DPR —
    pengusaha berjas menenteng koper naik tangga lalu duduk di KURSI EMAS di serambi; ikat uang mengikuti;
    pelat PENGUSAHA, MEMBIAYAI PENGUASA, SEKALIAN JADI PENGUASA."""
    sid = "B17"
    info = kota(n)
    sx, sy, sz = info["dpr"]["steps"]
    az = -98
    tgt = (sx, sy + 2, 6.0)
    camf = (tgt, az, 12, 34.0)
    camera(sid, [(53.62, (sx - 4, sy - 10, 3), -108, 10, 22), (56.2, (sx - 2, sy - 2, 5), -102, 12, 30),
                 (59.24, tgt, az, 12, 34.0)], lens=24)
    ch = gold_chair("gc", (sx, sy + 3.2, G0 + .5), 1.6, 0.0)
    pop_in(ch, fr(sid, 56.0), 1.0, 7)
    boss = L.character("boss", WB.BOSS, (sx - 3, sy - 4, G0 + .1), 0.0, s=L.CH_S * 1.4)
    bc = briefcase("bcs", (0, 0, 0), .7)
    bc.parent = boss["armR"]
    bc.location = (0, 0, -.9)
    L.walk_to(boss, [(sx - 3, sy - 4), (sx - .5, sy - 1), (sx, sy + 2.2)], 1, speed=2.0)
    f_sit = fr(sid, 57.45)
    boss["body"].location = (sx, sy + 2.2, G0 + .1)
    L.pose(boss, "sit", f_sit)
    key(boss["body"], "location", f_sit, (sx, sy + 3.0, G0 + .6))
    key(boss["body"], "rotation_euler", f_sit - 4, tuple(boss["body"].rotation_euler))
    key(boss["body"], "rotation_euler", f_sit, (0, 0, 0.0))
    money_fly("mf", sid, 55.0, 10, (sx - 12, sy - 14, 12), (sx, sy + 2, G0 + 2), .1, .8, 5.0, 6, 18)
    p0 = cp(gold, "p0", "PENGUSAHA", camf, -.25, .46, .05)
    pop_in(p0, fr(sid, 54.52), 1.0, 6)
    p1 = cp(navy, "p1", "MEMBIAYAI PENGUASA", camf, .1, .3, .045)
    pop_in(p1, fr(sid, 55.64), 1.0, 6)
    p2 = cp(red, "p2", "SEKALIAN JADI PENGUASA", camf, 0, .1, .05)
    stamp_in(p2, fr(sid, 56.94), 1.0, 6)
    A_["GC"] = (ch, (0, 0, 2))


# ================================================================== PELAJARAN
def b18(n, A_):
    """Buat kamu yang punya usaha, pelajarannya sederhana: kembali ke jalan UMKM — gerobak gorengan & toko tepung
    yang ramai; pelat BUAT KAMU YANG PUNYA USAHA + PELAJARANNYA."""
    sid = "B18"
    info = kota(n)
    cx = info["hero"]["cx"]
    az = -100
    tgt = (cx + .4, -26.0, 3.0)
    camf = (tgt, az, 14, 20.0)
    camera(sid, [(59.24, (cx + 6, -30, 6), -88, 26, 46), (60.4, tgt, az, 15, 22), (61.92, tgt, az, 14, 20.0)],
           lens=24)
    p0 = cp(wheat, "p0", "BUAT KAMU YANG PUNYA USAHA", camf, 0, .44, .045)
    pop_in(p0, fr(sid, 59.3), 1.0, 6)
    p1 = cp(gold, "p1", "PELAJARANNYA", camf, 0, .24, .07)
    stamp_in(p1, fr(sid, 60.48), 1.0, 6)
    A_["CART"] = (info["corner"]["carts"][0]["root"], (0, 0, 1.6))


def b19(n, A_):
    """setiap modal yang keluar pasti nuntut balik, termasuk modal politik: koin emas besar dilempar keluar lalu
    berbalik pulang seperti bumerang (jejak titik); pendopo mini + blok uang kecil; pelat MODAL KELUAR, NUNTUT BALIK,
    MODAL POLITIK."""
    sid = "B19"
    stage("money")
    ped("pd", 1.0, "bp_grn", (-1.9, .3, 0))
    cs = KC.coin_stack("cs", (-1.9, .3, .45), 5, .55)
    pop_in(cs, fr(sid, 62.0), 1.0, 6)
    c = WK.coin("bc", (-1.9, .2, 2.2), 1.3)
    pop_in(c, fr(sid, 62.2), 1.0, 5)
    f0, f1, f2 = fr(sid, 62.5), fr(sid, 63.3), fr(sid, 64.0)
    arc_move(c, f0, f1, (-1.9, .2, 2.2), (2.6, -.2, 3.0), 1.6, "out")
    arc_move(c, f1, f2, (2.6, -.2, 3.0), (-1.6, -.3, 2.0), -1.2, "inout")
    for f in range(f0, f2 + 1, 2):
        c.rotation_euler.z = f * .45
        c.keyframe_insert("rotation_euler", frame=f)
    mp = mini_pendopo("mp", (1.9, .6, .45), 1.6)
    pop_in(mp, fr(sid, 64.6), 1.0, 7)
    pl = pallet("pl", (2.0, -.3, .45), 2, 1, 3, .5)
    pop_in(pl, fr(sid, 64.8), 1.0, 6)
    p0 = red("p0", "MODAL KELUAR", (-1.2, -1.2, 5.0), .38)
    pop_in(p0, fr(sid, 62.3), 1.0, 6)
    p1 = gold("p1", "NUNTUT BALIK", (.8, -1.35, 4.0), .5)
    stamp_in(p1, fr(sid, 63.42), 1.0, 6)
    p2 = navy("p2", "TERMASUK MODAL POLITIK", (0, -1.4, 3.0), .36)
    stamp_in(p2, fr(sid, 64.64), 1.0, 6)
    st_cam(sid, 61.92, 66.0, 2.5, 12.6, (-86, -94))
    A_["C"] = (c, (0, 0, 0))


def b20(n, A_):
    """Jadi biasakan ngitung kapan tiap rupiah di bisnismu balik modal: kartu HITUNG BALIK MODAL (contoh gerobak:
    modal Rp6 jt, untung Rp1,5 jt/bulan = 4 bulan); kalender 4 lembar terbalik; pelat BIASAKAN NGITUNG + KAPAN BALIK
    MODAL?"""
    sid = "B20"
    stage("money")
    lg = card("lg", "payback_bpt", 4.4, (-1.0, .7, .35), .08, .95, sid, 66.1)
    for k in range(4):
        pg = W.MB(f"pg{k}")
        L.rbox(pg, -.5, -.05, 0, .5, .05, .9, "hd_white", c=.05)
        pg.box(-.5, -.07, .7, .5, -.05, .9, "hd_red")
        po = pg.build((2.0 + (k % 2) * 1.1, .2, .5 + (k // 2) * 1.1))
        tx = WK._text(f"pgt{k}", str(k + 1), (0, -.08, .18), .42, "hd_ink", 0.0, depth=.02)
        tx.parent = po
        stamp_in(po, fr(sid, 67.4 + .2 * k), 1.0, 5)
    p0 = navy("p0", "BIASAKAN NGITUNG", (.3, -1.2, 5.0), .4)
    stamp_in(p0, fr(sid, 66.2), 1.0, 6)
    p1 = gold("p1", "KAPAN BALIK MODAL?", (.9, -1.4, 3.85), .44)
    stamp_in(p1, fr(sid, 68.6), 1.0, 6)
    st_cam(sid, 66.0, 69.9, 2.5, 12.6, (-94, -86))
    A_["LG"] = (lg, (0, 0, 1.8))


def b21(n, A_):
    """Template Finance Business Tracker-nya udah aku siapin di link bio: HP raksasa berisi tracker bergulir; pelat
    TEMPLATE + FINANCE BUSINESS TRACKER + LINK DI BIO."""
    sid = "B21"
    stage("money")
    ph = SO.phone("ph", "scr_tracker", 4.4, (-.9, .6, .3), .12, sid, 69.95, n, .55, 70.6)
    p0 = navy("p0", "TEMPLATE", (1.2, -1.1, 5.0), .42)
    pop_in(p0, fr(sid, 69.95), 1.0, 6)
    p1 = dgreen("p1", "FINANCE BUSINESS TRACKER", (0, -1.25, 4.1), .36)
    stamp_in(p1, fr(sid, 70.3), 1.0, 6)
    p2 = gold("p2", "LINK DI BIO", (1.1, -1.4, 3.0), .56)
    stamp_in(p2, fr(sid, 73.3), 1.0, 6)
    ar = W.MB("ar")
    ar.prism_y([(-.5, 0), (.5, 0), (0, -.6)], -.12, .12, "hd_gold")
    ar.box(-.18, -.12, 0, .18, .12, .8, "hd_gold")
    ao = ar.build((2.1, -1.3, 1.8))
    pop_in(ao, fr(sid, 73.4), 1.0, 6)
    bob(ao, fr(sid, 73.4) + 6, n_all(n), .15, 16)
    st_cam(sid, 69.9, 74.72, 2.7, 12.6, (-93, -86))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


# ================================================================== CTA
def b22(n, A_):
    """Jujur aja, kalau kamu yang dibiayai 30 miliar, kamu berani nolak permintaan sponsor?: senja di depan PENDOPO —
    blok uang Rp30 M di halaman, pengusaha menyodorkan SPK; matahari meredup jingga; pelat DIBIAYAI Rp30 M, BERANI
    NOLAK?, PERMINTAAN SPONSOR."""
    sid = "B22"
    info = kota(n)
    px, py, pz = info["pendopo"]["face"]
    az = -96
    tgt = (px, py - 6, 5.0)
    camf = (tgt, az, 12, 34.0)
    camera(sid, [(74.72, (px - 4, py - 12, 3), -108, 8, 22), (77.0, tgt, az, 12, 32), (79.64, tgt, az, 12, 34.0)],
           lens=24)
    ST.sun_shift(fr(sid, 75.0), fr(sid, 77.5), 1.6, (1.0, .55, .32))
    pl = pallet("pl", (px + 6, py - 8, G0 + .1), 4, 3, 8, .9)
    grow(pl, fr(sid, 76.6), fr(sid, 76.6) + 10, 1.0)
    boss = L.character("boss", WB.BOSS, (px - 4, py - 9, G0 + .1), math.pi * .15, s=L.CH_S * 1.3)
    L.pose(boss, "arms_fwd")
    sp = card("spk", "spk_bpt", 2.6, (px - 3.2, py - 10.2, G0 + 1.4), face(az), .95, sid, 78.3)
    p0 = cp(gold, "p0", "DIBIAYAI Rp30 M", camf, -.1, .46, .05)
    stamp_in(p0, fr(sid, 76.6), 1.0, 6)
    p1 = cp(red, "p1", "BERANI NOLAK?", camf, .1, .26, .075)
    stamp_in(p1, fr(sid, 78.1), 1.0, 6)
    p2 = cp(navy, "p2", "PERMINTAAN SPONSOR", camf, -.05, .08, .045)
    pop_in(p2, fr(sid, 78.4), 1.0, 6)
    A_["SP"] = (sp, (0, 0, 1))


def b23(n, A_):
    """Cerita di komen, aku baca satu-satu: HP kolom komentar bergulir; gelembung komentar membanjir."""
    sid = "B23"
    stage("money")
    ph = SO.phone("ph", "scr_comments_bpt", 4.4, (0, .6, .3), 0.0, sid, 79.7, n, .6, 80.0)
    rnd = random.Random(4)
    for k in range(14):
        s = rnd.uniform(.26, .42)
        side = -1 if k % 2 else 1
        b = KC.bubble(f"bb{k}", (0, .2, 2.4), s, rot_z=side * -.12)
        f0 = fr(sid, 79.8 + .07 * k)
        key(b, "scale", 1, (.001,) * 3)
        key(b, "scale", f0, (.001,) * 3)
        anim(b, "scale", f0, f0 + 6, (.001,) * 3, (1, 1, 1), "back")
        anim(b, "location", f0, f0 + 9, (0, .2, 2.4), (side * rnd.uniform(1.6, 3.1), rnd.uniform(-.6, .4),
                                                       rnd.uniform(.9, 4.4)), "out")
    p0 = wheat("p0", "CERITA DI KOMEN", (0, -1.2, 5.0), .46)
    stamp_in(p0, fr(sid, 79.68), 1.0, 6)
    p1 = navy("p1", "AKU BACA SATU-SATU", (0, -1.4, 4.0), .4)
    pop_in(p1, fr(sid, 80.32), 1.0, 6)
    st_cam(sid, 79.64, 81.24, 2.6, 12.8, (-86, -92))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


def b24(n, A_):
    """Video berikutnya aku hitung ongkos jadi anggota DPR: kubah hijau GEDUNG DPR; label harga raksasa bertanda
    tanya berayun digantung rantai dari kubah; pelat VIDEO BERIKUTNYA + ONGKOS JADI ANGGOTA DPR."""
    sid = "B24"
    info = kota(n)
    dx, dy, dz = info["dpr"]["dome"]
    az = -92
    tgt = (dx, dy - 14, 16.0)
    camf = (tgt, az, 12, 70.0)
    camera(sid, [(81.24, (dx - 6, dy - 22, 12), -100, 22, 60), (83.6, tgt, az, 12, 74), (86.62, tgt, az, 12, 70.0)],
           lens=24)
    tag_root = anchor("tag_r", (dx + 8, dy - 18, dz + 6))
    tg = sb("tag", "Rp ??? M", (0, 0, -6.5), 2.4, "hd_red", face(az), "hd_white", em=.25, txt_em=.4)
    tg.parent = tag_root
    lk = chain("tch", (dx + 8, dy - 18, dz + 6), (dx + 8, dy - 18, dz - 2.0), 6, 1.4)
    for c in lk:
        c.parent = tag_root
        c.location = Vector(c.location) - Vector(tag_root.location)
    stamp_in(tag_root, fr(sid, 84.4), 1.0, 7)
    for f in range(fr(sid, 84.4), n_all(n) + 1, 3):
        tag_root.rotation_euler = (0, .12 * math.sin(f * .12), 0)
        tag_root.keyframe_insert("rotation_euler", frame=f)
    p0 = cp(navy, "p0", "VIDEO BERIKUTNYA", camf, -.15, .46, .045)
    pop_in(p0, fr(sid, 81.3), 1.0, 6)
    p1 = cp(gold, "p1", "ONGKOS JADI ANGGOTA DPR", camf, 0, .26, .05)
    stamp_in(p1, fr(sid, 83.3), 1.0, 6)
    A_["DPR"] = (info["dpr"]["text"], (0, 0, 0))


def b25(n, A_):
    """Follow biar nggak ketinggalan, fren: dari alun-alun kamera mundur naik memperlihatkan seluruh kota kabupaten
    (pendopo, proyek, DPR, sawah, pelabuhan)."""
    sid = "B25"
    info = kota(n)
    ax_, ay_, _ = info["pendopo"]["alun"]
    camera(sid, [(86.62, (ax_, ay_, 3), -100, 16, 40), (87.6, (ax_ + 30, ay_, 6), -98, 34, 160),
                 (89.2, (50, -10, 0), -96, 46, 540)], lens=24)
    A_["PD"] = (info["pendopo"]["text"], (0, 0, 0))


SCENES = {f"B{i:02d}": globals()[f"b{i:02d}"] for i in range(1, 26)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
