"""Adegan "Bedah Bisnis: Rokok Rp26.000 — yang paling untung bukan pabriknya" (cukai rokok & Gudang Garam).
Rumus 3K seperti video Persib: KORBAN (kamu beli rokok, yang paling untung bukan pabrik) -> KEJUTAN 1 (Rp19.000 ke
negara, pabrik Rp7.000, untung bersih Rp1.700, negara 11x) -> hitung punyamu (Rp7 juta/tahun, Rp211 T) -> KEJUTAN 2
(cukai tinggi disengaja, tapi 3,2 miliar batang hilang dan laba justru +308%) -> pelajaran UMKM + CTA Kalkulator HPP
-> KAIL part 2 (rokok tanpa pita cukai) -> komentar SETUJU/NGGAK + follow.
Dua dunia: kota diorama diperluas (warung rokok, kawasan pabrik Gudang Garam, kebun tembakau, Kas Negara) +
panggung neon (bungkus rokok GENERIK, pilar, tumpukan koin, berita sumber).

  PSB_TEX=DIR python3 render/scenes_ggm.py -- --scene G01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import math
import os
import random
import sys

import bpy  # noqa: F401

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lowpoly as lp  # noqa: E402,F401
import world as W  # noqa: E402
import world_psb as P  # noqa: E402   (sebelum world_fom: set G.TEX dari PSB_TEX)
import world_fom as F  # noqa: E402,F401
import world_gta as G  # noqa: E402
import world_laundry as L  # noqa: E402
import world_prk as R  # noqa: E402
import world_vap as V  # noqa: E402
import world_ctd as C  # noqa: E402
import world_bdg as B  # noqa: E402
import world_hdh as D  # noqa: E402
import world_hotel as H_  # noqa: E402
import world_hpp as HP  # noqa: E402
import world_amdk as A  # noqa: E402
import world_ggm as GG  # noqa: E402
import world_qrs as Q  # noqa: E402
import scenes_nkh as K  # noqa: E402
import scenes_ojl as SO  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in, pop_out  # noqa: E402

TIMELINE = [("G01", 0.00), ("G02", 3.20), ("G03", 6.55), ("G04", 12.50), ("G05", 18.05), ("G06", 21.30),
            ("G07", 25.10), ("G08", 30.05), ("G09", 33.35), ("G10", 36.45), ("G11", 43.40), ("G12", 49.30),
            ("G13", 52.15), ("G14", 55.80), ("G15", 61.50), ("G16", 65.95), ("G17", 69.75), ("G18", 71.80),
            ("G19", 75.40), ("G20", 79.55), ("G21", 84.85), ("G22", 88.10), ("G23", 92.25), ("G24", 98.95)]
END_T = 102.4
CITY = {"G01", "G04", "G08", "G10", "G17", "G21", "G24"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
G0 = GG.G0
phone, float_bob, coin_arc = SO.phone, SO.float_bob, SO.coin_arc


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def kota(n, people=True):
    H_.glassy("q_glass", .3)
    return GG.city_ggm(n + TAIL, people=people)


def neon(**kw):
    kw.setdefault("grid", "hd_grid")
    kw.setdefault("em", 1.3)
    H_.glassy("q_glass", .22)
    return K.neon(**kw)


def sign(name, body, loc, size=.6, fill="hd_red", txt="hd_white", **kw):
    return D.plate_sign(name, body, loc, size, fill, txt, **kw)


def gold(name, body, loc, size=.6, **kw):
    return D.plate_sign(name, body, loc, size, "hd_gold", "hd_ink", em=1.0, txt_em=.3, **kw)


def slam(ob, f, z_from, z_to, dur=7, s=1.0):
    x, y = ob.location.x, ob.location.y
    key(ob, "location", 1, (x, y, z_from))
    key(ob, "location", f, (x, y, z_from))
    anim(ob, "location", f, f + dur, (x, y, z_from), (x, y, z_to), "in")
    key(ob, "scale", 1, (.001,) * 3)
    key(ob, "scale", f - 1, (.001,) * 3)
    key(ob, "scale", f, (s, s, s))
    key(ob, "scale", f + dur, (1.12 * s, 1.12 * s, .86 * s))
    key(ob, "scale", f + dur + 4, (s, s, s))


def stamp_in(ob, f, s=1.0, dur=6):
    key(ob, "scale", 1, (.001,) * 3)
    key(ob, "scale", f - 1, (.001,) * 3)
    key(ob, "scale", f, (2.4 * s,) * 3)
    anim(ob, "scale", f, f + dur, (2.4 * s,) * 3, (s, s, s), "in")


def pulse(ob, f0, f1, amp=.06, period=24):
    s0 = ob.scale.x
    for f in range(f0, f1 + 1, 3):
        v = s0 * (1 + amp * math.sin(2 * math.pi * (f - f0) / period))
        key(ob, "scale", f, (v, v, v))


def vanish(ob, f, dur=5):
    s = ob.scale.x
    key(ob, "scale", f, (s, s, s))
    key(ob, "scale", f + dur, (.001,) * 3)


def grow_z(ob, f0, f1, kind="out"):
    key(ob, "scale", 1, (1, 1, .001))
    key(ob, "scale", f0, (1, 1, .001))
    anim(ob, "scale", f0, f1, (1, 1, .001), (1, 1, 1), kind)


def spin(ob, f0, f1, turns=1.0):
    z0 = ob.rotation_euler.z
    anim(ob, "rotation_euler", f0, f1, (0, 0, z0), (0, 0, z0 + 2 * math.pi * turns), "inout")


def coins(name, n, loc, s=1.0):
    """tumpukan koin emas (ikon uang)."""
    mb = W.MB(name)
    for i in range(n):
        mb.cyl(0, 0, i * .2 * s, i * .2 * s + .17 * s, .62 * s, "coin_g", n=24)
    ob = mb.build(loc)
    V.glow(ob, {"coin_g": .9})
    return ob


def negara(name, loc, s=1.0):
    """ikon gedung negara: kuil berpilar putih + atap segitiga + bendera merah putih."""
    mb = W.MB(name)
    mb.box(-1.6 * s, -.9 * s, 0, 1.6 * s, .9 * s, .25 * s, "hd_white")
    mb.box(-1.45 * s, -.75 * s, .25 * s, 1.45 * s, .75 * s, .45 * s, "hd_white")
    for k in range(5):
        x = (-1.1 + k * .55) * s
        mb.cyl(x, -.55 * s, .45 * s, 1.75 * s, .13 * s, "hd_white", n=10)
    mb.box(-1.3 * s, -.6 * s, .45 * s, 1.3 * s, .7 * s, 1.75 * s, "kas_navy")
    mb.box(-1.55 * s, -.85 * s, 1.75 * s, 1.55 * s, .85 * s, 1.95 * s, "hd_white")
    mb.prism_x([(-.85 * s, 1.95 * s), (.85 * s, 1.95 * s), (0, 2.65 * s)], -1.55 * s, 1.55 * s, "hd_white")
    mb.cyl(0, 0, 2.55 * s, 3.7 * s, .03 * s, "hd_white", n=6)
    mb.box(.03 * s, -.02 * s, 3.3 * s, .75 * s, .02 * s, 3.6 * s, "flag_red")
    mb.box(.03 * s, -.02 * s, 3.0 * s, .75 * s, .02 * s, 3.3 * s, "hd_white")
    ob = mb.build(loc)
    V.glow(ob, {"hd_white": .5})
    return ob


def pabrik(name, loc, s=1.0, logo=True):
    """ikon pabrik: deret 3 gudang beratap biru bermuka segitiga putih (gaya emblem) + cerobong + emblem."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_m")
    for k in range(3):
        x = (-1.1 + k * 1.1) * s
        mb.box(x - .5 * s, -.6 * s, 0, x + .5 * s, .6 * s, .9 * s, "gg_wall")
        mb.box(x - .51 * s, -.61 * s, 0, x + .51 * s, .61 * s, .14 * s, "gg_red")
        mb.prism_y([(x - .56 * s, .9 * s), (x + .56 * s, .9 * s), (x, 1.45 * s)], -.65 * s, .65 * s, "gg_navy")
        mb.prism_y([(x - .42 * s, .92 * s), (x + .42 * s, .92 * s), (x, 1.36 * s)], -.67 * s, -.66 * s, "gg_gable")
    for k in range(4):
        mb.cyl(1.25 * s, .3 * s, k * .5 * s, (k + 1) * .5 * s, .2 * s - k * .01 * s, "gg_chim2" if k % 2 else
               "gg_chim", n=12)
    mb.build(parent=root)
    if logo:
        lg = G.img_plane(name + "_lg", "lg_gg_em", h=.9 * s, loc=(-.2 * s, -.7 * s, 1.55 * s), em=1.1)
        lg.parent = root
    root.location = loc
    return root


def card(name, img, h, loc, rot_z=0.0, em=1.1, t=None, sid=None):
    ob = G.img_plane(name, img, h=h, loc=loc, rot_z=rot_z, em=em)
    if t is not None:
        pop_in(ob, fr(sid, t), 1.0, 8)
    return ob


def tag_pop(name, body, sid, t, loc, size=.4, fill="hd_red", hold=None, **kw):
    sg = sign(name, body, loc, size, fill, **kw)
    pop_in(sg, fr(sid, t), 1.0, 6)
    if hold:
        vanish(sg, fr(sid, t + hold))
    return sg


# ================================================================== KORBAN
def g01(n, A_):
    """Setiap kamu beli sebungkus rokok 26 ribu: dari udara kota diorama yang luas, kamera menukik ke warung 24 jam;
    pembeli menyodorkan uang, penjual menyerahkan sebungkus; pelat harga Rp26.000 menghentak."""
    sid = "G01"
    info = kota(n)
    w = info["warung"]
    cx, y0 = w["cx"], Q.ROW_N
    pk = GG.pack3d("pk", .55, (cx - .8, y0 + 1.0, G0 + 1.4), 0.0)
    pop_in(pk, fr(sid, 1.0), .55, 6)
    anim(pk, "location", fr(sid, 1.6), fr(sid, 2.6), (cx - .8, y0 + 1.0, G0 + 1.4), (cx + .4, y0 + .35, G0 + 1.4))
    pr = gold("pr", "Rp26.000", (cx - .2, y0 - 1.2, G0 + 2.45), .36)
    stamp_in(pr, fr(sid, 1.54), 1.0, 6)
    camera(sid, [(0.0, (60, -10, 2), -118, 46, 230), (1.4, (cx + 3, y0 - 1, 2.0), -106, 44, 30),
                 (3.20, (cx, y0 + .2, G0 + 1.9), -100, 13, 8.4)], lens=24)
    A_["WR"] = w["sign"]


def g02(n, A_):
    """ada satu pihak yang paling untung — dan itu bukan pabriknya: tanda tanya emas bermahkota (kiri) vs ikon pabrik
    + logo Gudang Garam (kanan) yang dicoret silang merah."""
    sid = "G02"
    neon(rig_c=(0, 0, 3.2), rig_s=1.5)
    V.disc_ped("pdL", 1.25, "n_gold", (-1.8, 0, 0), h=.6)
    V.disc_ped("pdR", 1.45, "n_red", (1.7, 0, 0), h=.6)
    qm = V.qmark("qm", (-1.8, 0, .7), 1.0, "n_gold", 6.0)
    pop_in(qm, fr(sid, 3.3), 1.0, 7)
    pulse(qm, fr(sid, 3.6), n_all(n), .05, 16)
    cr = W.MB("crown")
    for k in range(5):
        a = k * 2 * math.pi / 5
        cr.poly([(math.cos(a) * .55, math.sin(a) * .55, 0), (math.cos(a + .63) * .55, math.sin(a + .63) * .55, 0),
                 (math.cos(a + .31) * .5, math.sin(a + .31) * .5, .55)], [(0, 1, 2)], "n_gold")
    cr.cyl(0, 0, -.25, 0, .57, "n_gold", n=16)
    cro = cr.build((-1.8, 0, 3.75))
    V.glow(cro, {"n_gold": 4.0})
    pop_in(cro, fr(sid, 4.31), 1.0, 7)
    spin(cro, fr(sid, 4.31), n_all(n), .6)
    pb = pabrik("pb", (1.7, .2, .6), 1.15)
    slam(pb, fr(sid, 4.85), 7.0, .6, 6, 1.0)
    lg = P.logo_card("lg", "lg_gg", 1.35, (1.7, -.1, 2.9), 0.0, pad=.12, em=1.15, plate_em=.6)
    pop_in(lg, fr(sid, 5.0), 1.0, 7)
    x1 = B.cross_x("x1", (1.7, -.9, 2.3), 1.35)
    pop_in(x1, fr(sid, 5.42), 1.0, 6)
    pt = gold("pt", "PALING UNTUNG?", (-1.15, -.5, 5.0), .32)
    pop_in(pt, fr(sid, 4.2), 1.0, 7)
    camera(sid, [(3.20, (0, 0, 2.6), -80, 8, 13.6), (4.8, (0, 0, 2.6), -90, 7, 12.8), (6.55, (0, 0, 2.6), -98, 7, 12.4)],
           lens=24)


# ================================================================== KEJUTAN 1: Rp26.000 dibagi
def g03(n, A_):
    """Dari 26 ribu itu, 19 ribu langsung disetor ke negara lewat cukai: bungkus raksasa di kiri, hujan koin
    melengkung ke ikon gedung negara di kanan; pelat Rp19.000 merah + KE NEGARA; kartu berita Katadata."""
    sid = "G03"
    neon(rig_c=(0, 0, 3.3), rig_s=1.6)
    V.disc_ped("pd", 1.5, "n_red", (-1.7, 0, 0), h=.4)
    pk = GG.pack3d("pk", 3.6, (-1.7, 0, .4), .18)
    slam(pk, fr(sid, 6.6), 8.0, .4, 6, 3.6)
    p1 = gold("p1", "Rp26.000", (-1.7, -.6, 4.05), .5)
    pop_in(p1, fr(sid, 6.84), 1.0, 6)
    ng = negara("ng", (2.0, .4, 0), 1.0)
    pop_in(ng, fr(sid, 10.45), 1.0, 8)
    coin_arc("ca", sid, 9.1, 19, (-1.4, 0, 3.2), (2.0, .2, 1.6), .1, .55, 3.0, 4, 16)
    p2 = sign("p2", "Rp19.000", (.2, -.9, 5.15), .62, "hd_red")
    stamp_in(p2, fr(sid, 9.04), 1.0, 6)
    p3 = sign("p3", "KE NEGARA", (2.0, -.6, 4.2), .36, "hd_navy")
    pop_in(p3, fr(sid, 11.19), 1.0, 6)
    p4 = sign("p4", "CUKAI + PAJAK", (2.0, -.6, 3.65), .26, "hd_red")
    pop_in(p4, fr(sid, 11.94), 1.0, 6)
    kd = card("kd", "art_kata2", 1.25, (.3, -2.7, .15), .0, 1.05, 10.45, sid)
    camera(sid, [(6.55, (0, 0, 2.8), -84, 7, 14.6), (9.3, (0, 0, 2.9), -90, 6, 14.0), (12.50, (.1, 0, 2.9), -97, 7, 13.6)],
           lens=24)
    A_["KD"] = (kd, (0, 0, 1.3))


def g04(n, A_):
    """Pabriknya cuma pegang 7 ribu, itu pun belum dipotong tembakau, cengkeh, gaji buruh, distribusi, iklan: kawasan
    pabrik Gudang Garam (gerbang, kantor, deret gudang khas emblem); tumpukan 7 koin di gerbang menyusut satu per satu
    tiap pelat potongan merah muncul di gudang tembakau, cengkeh, buruh, tronton, papan logo."""
    sid = "G04"
    info = kota(n)
    fac = info["fac"]
    gx, gy, _ = fac["gate"]
    cs = []
    for i in range(7):
        c = coins(f"c{i}", 1, (gx + 7.0, gy - 5.0, G0 + i * .62), 3.0)
        cs.append(c)
        pop_in(c, fr(sid, 12.7 + .06 * i), 1.0, 5)
    p7 = sign("p7", "PABRIK: Rp7.000", (gx + 7.0, gy - 5.5, G0 + 5.6), 1.3, "hd_green")
    stamp_in(p7, fr(sid, 13.59), 1.0, 6)
    cuts = [("TEMBAKAU", 15.38, (171.0, 44.0, G0 + 3.6)), ("CENGKEH", 16.0, (181.0, 45.0, G0 + 2.6)),
            ("GAJI BURUH", 16.45, (204.0, 16.0, G0 + 3.4)), ("DISTRIBUSI", 17.09, (222.0, 16.0, G0 + 4.6)),
            ("IKLAN", 17.61, (184.0, 21.5, G0 + 11.0))]
    for k, (lab, t, loc) in enumerate(cuts):
        tg = sign(f"cut{k}", "- " + lab, loc, 2.0, "hd_red")
        pop_in(tg, fr(sid, t), 1.0, 6)
        vanish(cs[6 - k], fr(sid, t), 4)
    camera(sid, [(12.50, (gx + 7, gy - 5, 4.0), -94, 56, 36), (14.6, (gx + 8, gy + 6, 5.0), -104, 30, 58),
                 (18.05, (gx + 10, gy + 12, 5.0), -112, 36, 70)], lens=24)
    A_["FAC"] = (fac["logo"], (0, 0, 2.2))


def g05(n, A_):
    """Kalau dihitung dari laporan keuangan Gudang Garam: logo resmi (kiri atas), kartu ringkasan laporan keuangan
    GGRM (kanan) menghentak dan melayang; HP berita Stockwatch di kiri bawah."""
    sid = "G05"
    neon(rig_c=(0, 0, 3.4), rig_s=1.6)
    lg = P.logo_card("lg", "lg_gg", 2.1, (-2.1, .3, 3.1), .2, pad=.16, em=1.15, plate_em=.6)
    pop_in(lg, fr(sid, 18.15), 1.0, 8)
    lk = card("lk", "lk_gg", 5.4, (1.25, .4, .3), -.16, 1.1)
    slam(lk, fr(sid, 19.62), 6.0, .3, 7, 1.0)
    float_bob(lk, fr(sid, 20.4), n_all(n), .06, 60)
    sw = phone("sw", "art_sw", 3.4, (-2.2, -1.6, .1), .3, sid, 18.6, n, .3)
    camera(sid, [(18.05, (0, 0, 3.0), -98, 7, 13.6), (21.30, (0, 0, 3.0), -86, 6, 12.6)], lens=24)
    A_["LK"] = (lk, (0, 0, 5.6))
    A_["SW"] = (sw["root"], (0, 0, 3.5))


def g06(n, A_):
    """untung bersihnya cuma sekitar Rp1.700 per bungkus: bungkus besar di tengah; di sebelahnya dua keping koin
    mungil di cakram sorot; pelat UNTUNG BERSIH / BUNGKUS + Rp1.700 hijau."""
    sid = "G06"
    neon(rig_c=(0, 0, 2.6), rig_s=1.5)
    V.disc_ped("pd", 1.3, "n_gold", (-1.25, .3, 0), h=.4)
    pk = GG.pack3d("pk", 3.4, (-1.25, .3, .4), .2)
    pop_in(pk, fr(sid, 21.35), 3.4, 7)
    V.disc_ped("pd2", .75, "n_green", (1.65, -.3, 0), h=.35)
    cn = coins("cn", 2, (1.65, -.3, .35), .9)
    pop_in(cn, fr(sid, 22.74), 1.0, 6)
    rg = V.ring_obj("rg", (1.65, -.3, .4), 1.05, .06, "n_green", 7.0)
    pop_in(rg, fr(sid, 22.8), 1.0, 7)
    pulse(rg, fr(sid, 23.1), n_all(n), .12, 14)
    u = gold("u", "UNTUNG BERSIH / BUNGKUS", (.3, -.9, 4.55), .3)
    pop_in(u, fr(sid, 21.45), 1.0, 7)
    v = sign("v", "Rp1.700", (1.65, -.6, 1.55), .5, "hd_green")
    stamp_in(v, fr(sid, 22.74), 1.0, 6)
    camera(sid, [(21.30, (0, 0, 2.2), -100, 10, 12.0), (23.2, (.3, -.2, 1.8), -92, 10, 10.6),
                 (25.10, (.5, -.3, 1.6), -86, 10, 10.0)], lens=24)


def g07(n, A_):
    """negara dapat hampir 11 kali lipat dari untung pabriknya: pilar merah NEGARA menjulang (ikon gedung negara di
    puncak) vs pilar hijau mungil PABRIK; pelat x11 emas menghentak di tengah."""
    sid = "G07"
    neon(rig_c=(0, 0, 4), rig_s=1.6, fade=(14, 60))
    p1 = V.pillar("pn", 6.0, 2.0, 2.0, "n_red", 1.4, 6.0, (-1.7, 0, 0))
    grow_z(p1, fr(sid, 25.9), fr(sid, 26.9))
    ng = negara("ng", (-1.7, 0, 6.05), .62)
    pop_in(ng, fr(sid, 26.8), 1.0, 7)
    p2 = V.pillar("pp", .55, 2.0, 2.0, "n_green", 1.4, 6.0, (1.7, 0, 0))
    grow_z(p2, fr(sid, 28.66), fr(sid, 28.95))
    pb = pabrik("pb", (1.7, 0, .6), .62, logo=False)
    pop_in(pb, fr(sid, 28.7), 1.0, 7)
    v1 = sign("v1", "Rp19.071", (-1.7, -1.2, 3.0), .42, "hd_red")
    pop_in(v1, fr(sid, 26.2), 1.0, 6)
    v2 = sign("v2", "Rp1.700", (1.7, -1.2, 2.0), .42, "hd_green")
    pop_in(v2, fr(sid, 28.9), 1.0, 6)
    x = gold("x", "x11", (0, -1.6, 4.55), .95)
    stamp_in(x, fr(sid, 27.09), 1.0, 6)
    camera(sid, [(25.10, (0, 0, 3.6), -100, 8, 15.8), (27.3, (0, 0, 3.6), -92, 7, 15.6), (30.05, (0, 0, 3.5), -86, 8,
                                                                                          15.8)], lens=24)


# ================================================================== HITUNG PUNYAMU
def g08(n, A_):
    """Sekarang hitung punyamu. Sebungkus sehari: warung dari samping — pembeli kembali membeli sebungkus; pelat
    1 BUNGKUS / HARI di atas etalase."""
    sid = "G08"
    info = kota(n)
    w = info["warung"]
    cx, y0 = w["cx"], Q.ROW_N
    pk = GG.pack3d("pk", .55, (cx + .4, y0 + .35, G0 + 1.4), .4)
    pop_in(pk, fr(sid, 31.86), .55, 6)
    s1 = sign("s1", "1 BUNGKUS / HARI", (cx - .2, y0 - 1.3, G0 + 2.5), .3, "hd_red")
    stamp_in(s1, fr(sid, 32.4), 1.0, 6)
    camera(sid, [(30.05, (cx, y0 + .2, G0 + 1.8), -62, 14, 9.6), (31.8, (cx, y0 + .2, G0 + 1.9), -72, 12, 8.6),
                 (33.35, (cx, y0 + .2, G0 + 2.0), -80, 11, 8.2)], lens=24)


def g09(n, A_):
    """setahun kamu setor hampir 7 juta ke negara: 365 bungkus mini muncul bergelombang (grid 25 x 15), tumpukan uang
    tumbuh di belakang; pelat 365 BUNGKUS dan Rp6,96 JUTA KE NEGARA."""
    sid = "G09"
    neon(rig_c=(0, 0, 2.6), rig_s=1.6)
    rows = []
    cols = ("pk_r", "pk_w")
    for r in range(15):
        mb = W.MB(f"row{r}")
        nn = 25 if r < 14 else 365 - 14 * 25
        for c in range(nn):
            x = (c - 12) * .32
            y = -3.2 + r * .3
            mb.box(x - .1, y - .04, .06, x + .1, y + .04, .36, cols[0])
            mb.box(x - .1, y - .041, .24, x + .1, y + .041, .36, cols[1])
        ob = mb.build()
        rows.append(ob)
        pop_in(ob, fr(sid, 33.45 + .07 * r), 1.0, 6)
    m, h = R.money_stack("mn", 9, (0, 2.6, 0), "money_red", 3, 2, 1.0)
    grow_z(m, fr(sid, 34.6), fr(sid, 35.6))
    s1 = gold("s1", "365 BUNGKUS", (-.6, -3.6, 1.3), .42)
    pop_in(s1, fr(sid, 33.9), 1.0, 6)
    s2 = sign("s2", "Rp6,96 JUTA KE NEGARA", (0, 1.6, 4.4), .4, "hd_red")
    stamp_in(s2, fr(sid, 35.12), 1.0, 6)
    camera(sid, [(33.35, (0, -.6, 1.6), -96, 30, 13.0), (35.0, (0, -.2, 1.8), -90, 26, 13.0), (36.45, (0, 0, 2.0), -84,
                                                                                               22, 13.2)], lens=24)


def g10(n, A_):
    """Tahun lalu negara mengumpulkan Rp211 triliun dari cukai hasil tembakau: dari boulevard (tronton & lalu lintas)
    kamera naik menyusuri menara KAS NEGARA sampai mahkotanya; pelat Rp211 TRILIUN melayang di muka menara."""
    sid = "G10"
    info = kota(n)
    cx, cy = Q.BI_C
    pl = sign("pl", "Rp211 TRILIUN", (cx, cy - 8.0, G0 + 24.0), 2.6, "hd_red")
    stamp_in(pl, fr(sid, 39.21), 1.0, 7)
    s2 = gold("s2", "CUKAI HASIL TEMBAKAU 2025", (cx, cy - 8.2, G0 + 19.6), 1.15)
    pop_in(s2, fr(sid, 41.5), 1.0, 7)
    camera(sid, [(36.45, (cx + 8, 2, 4.0), -70, 14, 46), (39.0, (cx, cy - 8, 18.0), -86, 10, 58),
                 (43.40, (cx, cy - 6, 28.0), -92, 8, 62)], lens=24)
    A_["KAS"] = (pl, (0, 0, 3.4))
    _ = info


# ================================================================== KEJUTAN 2
def g11(n, A_):
    """Cukai setinggi ini memang disengaja supaya orang mengurangi rokok: bungkus raksasa, pita cukai menghentak di
    tutupnya; pelat DISENGAJA; panah merah turun + pelat KURANGI ROKOK."""
    sid = "G11"
    neon(rig_c=(0, 0, 3.0), rig_s=1.6)
    V.disc_ped("pd", 1.5, "n_red", (-1.0, 0, 0), h=.4)
    pk = GG.pack3d("pk", 3.8, (-1.0, 0, .4), .15, pita=False)
    pop_in(pk, fr(sid, 43.45), 3.8, 7)
    pt = G.img_plane("pt", "pita", w=2.2, loc=(-1.0, -.6, 3.25), rot_z=.15, em=1.3)
    slam(pt, fr(sid, 43.6), 7.0, 3.25, 6, 1.0)
    d1 = gold("d1", "DISENGAJA", (-1.0, -.9, 4.65), .5)
    stamp_in(d1, fr(sid, 45.21), 1.0, 6)
    ar = C.arrow_up("ar", 1.0, "n_red")
    ar.location = (1.6, 0, 3.9)
    ar.rotation_euler = (0, math.pi, 0)
    V.glow(ar, {"n_red": 5.0})
    grow_z(ar, fr(sid, 46.85), fr(sid, 47.4))
    k1 = sign("k1", "KURANGI ROKOK", (.85, -1.9, .85), .28, "hd_red")
    pop_in(k1, fr(sid, 47.31), 1.0, 6)
    camera(sid, [(43.40, (0, 0, 2.6), -80, 8, 13.4), (46.0, (0, 0, 2.6), -90, 7, 12.8), (49.30, (0, 0, 2.6), -100, 7,
                                                                                          12.6)], lens=24)


def g12(n, A_):
    """Tapi lihat yang terjadi. Dalam 6 bulan: 6 ubin bulan JAN-JUN menyala berurutan + pelat SEMESTER I 2026; mata
    sorot (cincin) berdenyut."""
    sid = "G12"
    neon(rig_c=(0, 0, 3.2), rig_s=1.5)
    months = ["JAN", "FEB", "MAR", "APR", "MEI", "JUN"]
    for k, m in enumerate(months):
        c, r = k % 3, k // 3
        x = -1.9 + c * 1.9
        z = 3.6 - r * 1.5
        tl = sign(f"m{k}", m, (x, -.5, z), .5, "hd_navy", em=.8)
        pop_in(tl, fr(sid, 49.4 + .06 * k), 1.0, 6)
        hi = sign(f"mh{k}", m, (x, -.56, z), .5, "hd_red", em=1.4)
        f0 = fr(sid, 51.0 + .17 * k)
        key(hi, "scale", 1, (.001,) * 3)
        key(hi, "scale", f0 - 1, (.001,) * 3)
        anim(hi, "scale", f0, f0 + 5, (.6, .6, .6), (1.04, 1.04, 1.04), "out")
    sm = gold("sm", "SEMESTER I 2026", (0, -.9, 5.2), .42)
    pop_in(sm, fr(sid, 50.8), 1.0, 7)
    rg = V.ring_obj("rg", (0, .6, 3.0), 3.4, .06, "n_gold", 6.0)
    rg.rotation_euler = (math.pi / 2, 0, 0)
    pop_in(rg, fr(sid, 49.6), 1.0, 8)
    camera(sid, [(49.30, (0, 0, 3.2), -88, 6, 14.5), (52.15, (0, 0, 3.2), -94, 6, 13.6)], lens=24)


def g13(n, A_):
    """penjualan Gudang Garam hilang 3,2 miliar batang: dua pilar batang rokok S1 2025 (23,7 M) vs S1 2026 (20,5 M);
    potongan merah 3,2 M di puncak pilar kanan pecah jadi batang-batang yang beterbangan; HP berita iNews."""
    sid = "G13"
    neon(rig_c=(0, 0, 3.4), rig_s=1.6, fade=(14, 60))
    p1 = V.pillar("p1", 5.4, 1.8, 1.8, "n_gold", 1.4, 6.0, (-1.5, .6, 0))
    p2 = V.pillar("p2", 4.67, 1.8, 1.8, "n_cyan", 1.4, 6.0, (1.5, .6, 0))
    p3 = V.pillar("p3", .73, 1.8, 1.8, "n_red", 1.6, 7.0, (1.5, .6, 4.67), cap=False)
    grow_z(p1, fr(sid, 52.2), fr(sid, 52.9))
    grow_z(p2, fr(sid, 52.3), fr(sid, 53.0))
    grow_z(p3, fr(sid, 52.35), fr(sid, 53.0))
    vanish(p3, fr(sid, 53.91), 7)
    mb = W.MB("cigs")
    rnd = random.Random(4)
    cg = []
    for k in range(16):
        c = W.MB(f"cg{k}")
        GG.cig(c, 0, 0, 0, 1.0)
        ob = c.build((1.5 + rnd.uniform(-.7, .7), .6 + rnd.uniform(-.5, .5), 4.8 + rnd.uniform(0, .5)))
        f0 = fr(sid, 53.91)
        key(ob, "scale", 1, (.001,) * 3)
        key(ob, "scale", f0 - 1, (.001,) * 3)
        key(ob, "scale", f0, (1, 1, 1))
        p0 = tuple(ob.location)
        p1_ = (p0[0] + rnd.uniform(1.0, 3.5), p0[1] - rnd.uniform(0, 2), p0[2] + rnd.uniform(1.0, 3.0))
        anim(ob, "location", f0, f0 + 24, p0, p1_, "out")
        anim(ob, "rotation_euler", f0, f0 + 24, (0, 0, 0), (rnd.uniform(-3, 3), rnd.uniform(-3, 3), 0), "out")
        key(ob, "scale", f0 + 20, (1, 1, 1))
        key(ob, "scale", f0 + 26, (.001,) * 3)
        cg.append(ob)
    _ = mb
    v1 = gold("v1", "2025: 23,7 M", (-1.5, -.6, 2.7), .28)
    pop_in(v1, fr(sid, 52.6), 1.0, 6)
    v2 = sign("v2", "2026: 20,5 M", (1.5, -.6, 2.7), .28, "hd_navy")
    pop_in(v2, fr(sid, 52.9), 1.0, 6)
    v3 = sign("v3", "-3,2 MILIAR BATANG", (0, -1.0, 6.55), .42, "hd_red")
    stamp_in(v3, fr(sid, 53.91), 1.0, 6)
    ph = phone("ph", "art_inews", 2.7, (3.0, -2.7, .1), -.4, sid, 52.5, n, .3)
    camera(sid, [(52.15, (0, 0, 3.6), -96, 7, 15.4), (55.80, (0, 0, 3.6), -86, 7, 14.8)], lens=24)
    A_["IN"] = (ph["root"], (0, 0, 3.4))


def g14(n, A_):
    """Anehnya, labanya sampai September justru naik 308%: tanda tanya; pilar laba Jan-Sep 2025 Rp1,11 T (kecil) vs
    2026 Rp4,52 T menjulang; panah hijau menembus; stempel +308%; HP berita SurabayaInside."""
    sid = "G14"
    neon(rig_c=(0, 0, 3.6), rig_s=1.6, fade=(14, 60))
    qm = V.qmark("qm", (0, .8, 4.6), .8, "n_gold", 6.0)
    pop_in(qm, fr(sid, 55.9), 1.0, 6)
    vanish(qm, fr(sid, 57.2))
    p1 = V.pillar("p1", 1.2, 1.8, 1.8, "n_green", 1.2, 5.0, (-1.2, .4, 0))
    p2 = V.pillar("p2", 4.9, 1.8, 1.8, "n_green", 1.6, 7.0, (1.2, .4, 0))
    grow_z(p1, fr(sid, 57.4), fr(sid, 57.9))
    grow_z(p2, fr(sid, 59.33), fr(sid, 60.1))
    v1 = sign("v1", "Rp1,11 T", (-1.2, -.7, 1.75), .42, "hd_navy")
    pop_in(v1, fr(sid, 57.6), 1.0, 6)
    v2 = sign("v2", "Rp4,52 T", (1.2, -.7, 5.45), .42, "hd_green")
    pop_in(v2, fr(sid, 59.9), 1.0, 6)
    lab = gold("lab", "LABA JAN-SEP", (-1.2, -.7, 3.1), .34)
    pop_in(lab, fr(sid, 57.35), 1.0, 6)
    ar = C.arrow_up("ar", 1.0, "n_green")
    ar.location = (2.55, -.2, 0)
    V.glow(ar, {"n_green": 6.0})
    grow_z(ar, fr(sid, 59.4), fr(sid, 60.0))
    pc = sign("pc", "+308%", (0, -1.4, 6.6), .75, "hd_green")
    stamp_in(pc, fr(sid, 59.67), 1.0, 6)
    ph = phone("ph", "art_si", 3.0, (-2.6, -2.4, .1), .35, sid, 56.4, n, .25)
    camera(sid, [(55.80, (0, 0, 3.3), -84, 7, 13.4), (58.6, (0, 0, 3.4), -90, 6, 13.2), (61.50, (0, 0, 3.5), -96, 7,
                                                                                         13.0)], lens=24)
    A_["SI"] = (ph["root"], (0, 0, 3.2))


def g15(n, A_):
    """Harga dinaikkan, cukai tahun ini nggak naik, dan biaya ditekan: tiga pelat tersusun dengan ikon — panah hijau
    naik (HARGA), tanda sama dengan emas (CUKAI 2026 TETAP), panah biru turun (BIAYA); HP berita detik."""
    sid = "G15"
    neon(rig_c=(0, 0, 3.4), rig_s=1.6)
    rows = [("HARGA NAIK", 61.6, 5.0, "hd_green"), ("CUKAI 2026 TETAP", 62.95, 3.5, "hd_gold"),
            ("BIAYA DITEKAN", 64.53, 2.0, "hd_blue")]
    for k, (lab, t, z, col) in enumerate(rows):
        if col == "hd_gold":
            sg = gold(f"r{k}", lab, (.3, -.5, z), .5)
        else:
            sg = sign(f"r{k}", lab, (.3, -.5, z), .5, col)
        stamp_in(sg, fr(sid, t), 1.0, 6)
    a1 = C.arrow_up("a1", .45, "n_green")
    a1.location = (-2.4, -.4, 4.85)
    V.glow(a1, {"n_green": 6.0})
    pop_in(a1, fr(sid, 61.6), 1.0, 6)
    eq = D._text("eq", "=", (-2.4, -.4, 3.4), 1.2, "n_gold", 5.0, depth=.15)
    pop_in(eq, fr(sid, 63.62), 1.0, 6)
    a3 = C.arrow_up("a3", .45, "n_cyan")
    a3.location = (-2.4, -.4, 3.05)
    a3.rotation_euler = (0, math.pi, 0)
    V.glow(a3, {"n_cyan": 6.0})
    pop_in(a3, fr(sid, 64.53), 1.0, 6)
    ph = phone("ph", "art_detik", 2.6, (2.1, -2.6, .1), -.35, sid, 62.6, n, .25)
    camera(sid, [(61.50, (0, 0, 3.0), -96, 8, 12.6), (65.95, (0, 0, 3.0), -88, 8, 12.0)], lens=24)
    A_["DT"] = (ph["root"], (0, 0, 3.1))


def g16(n, A_):
    """Jualan lebih sedikit, tapi untung per bungkus lebih tebal: 10 bungkus berjajar, 4 lenyap; di atas 6 sisanya
    tumpukan koin menebal dari 1 ke 4 keping."""
    sid = "G16"
    neon(rig_c=(0, 0, 2.2), rig_s=1.5)
    keep = [1, 2, 4, 5, 7, 8]
    stacks = []
    for k in range(10):
        x = (k % 5 - 2) * .62 + (k // 5) * .31
        y_ = (k // 5) * .75
        pk = GG.pack3d(f"pk{k}", .62, (x, y_, .06), 0.0)
        pop_in(pk, fr(sid, 66.0 + .03 * k), .62, 5)
        if k not in keep:
            vanish(pk, fr(sid, 66.64 + .05 * k), 5)
        else:
            c1 = coins(f"cs{k}", 1, (x, y_ - .05, .64), .26)
            pop_in(c1, fr(sid, 66.3), 1.0, 5)
            c4 = coins(f"ct{k}", 5, (x, y_ - .05, .64), .26)
            key(c4, "scale", 1, (.001,) * 3)
            key(c4, "scale", fr(sid, 67.99), (.001,) * 3)
            anim(c4, "scale", fr(sid, 67.99), fr(sid, 68.5), (1, 1, .001), (1, 1, 1), "out")
            stacks.append(c4)
    s1 = sign("s1", "JUALAN LEBIH SEDIKIT", (0, -.6, 2.6), .2, "hd_red")
    pop_in(s1, fr(sid, 66.1), 1.0, 6)
    vanish(s1, fr(sid, 67.3), 4)
    s2 = sign("s2", "UNTUNG / BUNGKUS", (0, -.6, 2.85), .22, "hd_green")
    pop_in(s2, fr(sid, 67.5), 1.0, 6)
    s3 = gold("s3", "LEBIH TEBAL", (0, -.6, 2.3), .24)
    stamp_in(s3, fr(sid, 68.93), 1.0, 6)
    camera(sid, [(65.95, (.15, .3, 1.25), -96, 18, 7.4), (67.9, (.15, .3, 1.3), -90, 16, 7.1), (69.75, (.15, .3, 1.35),
                                                                                               -85, 16, 6.9)], lens=24)


# ================================================================== PELAJARAN + CTA PRODUK
def g17(n, A_):
    """Pelajarannya buat usaha kecil: kamera menyapu Jalan UMKM (warung, bengkel, minimarket, kedai) dari atas."""
    sid = "G17"
    info = kota(n)
    camera(sid, [(69.75, (-70, -30, 2.0), 196, 34, 54), (71.80, (-36, -30, 2.0), 184, 30, 50)], lens=24)
    A_["UM"] = ((-50.0, -30.0, 9.0))
    _ = info


def g18(n, A_):
    """Yang bikin selamat bukan jualan sebanyak-banyaknya: gunungan kardus barang naik bertubi-tubi; silang merah;
    pelat JUALAN SEBANYAK-BANYAKNYA dicoret."""
    sid = "G18"
    neon(rig_c=(0, 0, 3.0), rig_s=1.6)
    rnd = random.Random(8)
    for lay in range(6):
        mb = W.MB(f"lay{lay}")
        nb = 7 - lay
        for i in range(nb):
            x = (i - (nb - 1) / 2) * .95 + rnd.uniform(-.06, .06)
            A.carton(mb, x, rnd.uniform(-.1, .1), lay * .72, .9, .7, .7)
        ob = mb.build((0, .4, 0))
        V.glow(ob, {"carton": .7, "tape": .5, "br_blue": 1.4, "br_aqua": 1.6, "br_white": 1.0})
        f0 = fr(sid, 71.95 + .28 * lay)
        key(ob, "location", 1, (0, .4, 6))
        key(ob, "location", f0, (0, .4, 6))
        anim(ob, "location", f0, f0 + 6, (0, .4, 6), (0, .4, 0), "in")
    s1 = sign("s1", "JUALAN SEBANYAK-BANYAKNYA", (0, -.8, 4.7), .38, "hd_navy")
    pop_in(s1, fr(sid, 74.02), 1.0, 6)
    xx = B.cross_x("xx", (0, -1.0, 3.0), 1.5)
    pop_in(xx, fr(sid, 74.9), 1.0, 6)
    camera(sid, [(71.80, (0, 0, 2.4), -84, 10, 13.2), (73.6, (0, 0, 2.6), -90, 8, 12.8), (75.40, (0, 0, 2.8), -96, 8,
                                                                                         12.4)], lens=24)


def g19(n, A_):
    """tapi tahu persis untung dari setiap barang yang kamu jual: meja warung berisi 5 barang (bungkus, kopi sachet,
    mi instan, air botol, sabun) — label untung hijau muncul di atas tiap barang berurutan."""
    sid = "G19"
    neon(rig_c=(0, 0, 2.0), rig_s=1.5)
    mb = W.MB("tbl")
    mb.box(-2.6, -.8, 0, 2.6, .8, 1.0, "q_wood")
    mb.box(-2.7, -.9, 1.0, 2.7, .9, 1.12, "q_wood2")
    mb.build()
    xs = [-2.0, -1.0, 0, 1.0, 2.0]
    it = W.MB("items")
    it.box(-1.2, -.3, 1.12, -.8, .3, 1.85, "q_red")                         # kopi sachet (kotak renteng)
    it.box(-1.2, -.31, 1.55, -.8, .31, 1.65, "q_food4")
    it.box(-.4, -.3, 1.12, .4, .3, 1.45, "q_food4")                         # mi instan
    it.box(-.4, -.31, 1.32, .4, .31, 1.38, "q_red")
    it.cyl(1.0, 0, 1.12, 2.0, .22, "q_galon", n=12)                         # air botol
    it.cyl(1.0, 0, 2.0, 2.2, .09, "q_blue", n=8)
    it.box(1.7, -.25, 1.12, 2.3, .25, 1.42, "q_cyan")                       # sabun
    ob = it.build()
    pop_in(ob, fr(sid, 75.5), 1.0, 6)
    pk = GG.pack3d("pk", .8, (-2.0, 0, 1.12), .15)
    pop_in(pk, fr(sid, 75.5), .8, 6)
    tags = ["+Rp1.700", "+Rp400", "+Rp600", "+Rp900", "+Rp700"]
    for k, (x, tg) in enumerate(zip(xs, tags)):
        s = sign(f"t{k}", tg, (x * .82, -.5, 2.45 + (k % 2) * .5), .28, "hd_green")
        pop_in(s, fr(sid, 76.83 + .38 * k), 1.0, 6)
    h = gold("h", "TAHU UNTUNG TIAP BARANG", (0, -.8, 4.1), .29)
    stamp_in(h, fr(sid, 76.3), 1.0, 6)
    camera(sid, [(75.40, (0, 0, 2.3), -96, 14, 9.8), (77.5, (0, 0, 2.4), -90, 12, 9.5), (79.55, (0, 0, 2.5), -86, 12,
                                                                                         9.3)], lens=24)


def g20(n, A_):
    """Saya bikin kalkulator HPP sederhana — linknya ada di bio: laptop di cakram emas berisi sheet asli produk;
    badge Google Sheets; pelat KALKULATOR HPP; pelat LINK DI BIO hijau + panah naik memantul."""
    sid = "G20"
    neon(rig_c=(0, 0, 2.6), rig_s=1.5)
    V.disc_ped("pd", 2.6, "n_gold", (0, .3, 0), h=1.0)
    lap, lid = HP.laptop("lap", (0, .5, 1.0), .95, 1.83, 1.1, "scr_sheet")
    pop_in(lap, fr(sid, 79.7), 1.0, 8)
    key(lid, "rotation_euler", 1, (0, 0, 0))
    key(lid, "rotation_euler", fr(sid, 79.8), (0, 0, 0))
    anim(lid, "rotation_euler", fr(sid, 79.8), fr(sid, 80.6), (0, 0, 0), (-(1.83 - math.pi / 2), 0, 0), "out")
    bd = HP.badge("bd", (2.05, -.6, 4.4), .6, 1.0)
    pop_in(bd, fr(sid, 80.67), 1.0, 7)
    k1 = gold("k1", "KALKULATOR HPP", (-.55, -.7, 4.15), .36)
    stamp_in(k1, fr(sid, 80.06), 1.0, 6)
    lk = sign("lk", "LINK DI BIO", (-.3, -2.9, 1.2), .46, "hd_green")
    stamp_in(lk, fr(sid, 83.14), 1.0, 6)
    pulse(lk, fr(sid, 83.6), n_all(n), .05, 16)
    ar = C.arrow_up("ar", .42, "n_gold")
    ar.location = (1.85, -2.9, .95)
    V.glow(ar, {"n_gold": 5.0})
    pop_in(ar, fr(sid, 83.64), 1.0, 6)
    z0 = .95
    for f in range(fr(sid, 83.9), n_all(n) + 1, 3):
        key(ar, "location", f, (1.85, -2.9, z0 + .25 * abs(math.sin(2 * math.pi * f / 18))))
    camera(sid, [(79.55, (0, 0, 2.4), -98, 10, 11.6), (82.0, (0, 0, 2.4), -90, 8, 10.8), (84.85, (0, -.4, 2.2), -84, 8,
                                                                                          10.6)], lens=24)
    A_["LP"] = (lap, (0, 0, 3.6))


# ================================================================== KAIL part 2 + komentar
def g21(n, A_):
    """Lalu 3,2 miliar batang tadi pindah ke mana? Dari kawasan pabrik, tronton keluar; kamera mundur tinggi melihat
    kota; tanda tanya raksasa merah muncul di atas kota."""
    sid = "G21"
    info = kota(n)
    fac = info["fac"]
    gx, gy, _ = fac["gate"]
    sg = sign("sg", "3,2 MILIAR BATANG", (gx + 14, gy - 4, G0 + 24.0), 4.6, "hd_red")
    stamp_in(sg, fr(sid, 85.71), 1.0, 7)
    qm = V.qmark("qm", (gx + 14, gy - 2, G0 + 31.0), 10.0, "n_red", 6.0)
    pop_in(qm, fr(sid, 87.2), 1.0, 8)
    camera(sid, [(84.85, (gx + 10, gy + 4, 6.0), -104, 30, 66), (86.6, (gx + 10, gy - 2, 16.0), -110, 28, 105),
                 (88.10, (gx + 10, gy - 2, 22.0), -116, 28, 125)], lens=24)


def g22(n, A_):
    """Sebagian lari ke rokok tanpa pita cukai. Itu yang saya bedah di part 2: bungkus polos kusam menghentak, cahaya
    merah berkedip; pita cukai melayang lalu dicoret; pelat ROKOK ILEGAL; stempel PART 2 emas."""
    sid = "G22"
    neon(rig_c=(0, 0, 3.0), rig_s=1.6)
    V.disc_ped("pd", 1.5, "n_red", (-.9, 0, 0), h=.4)
    pk = GG.pack3d("pk", 3.6, (-.9, 0, .4), .18, polos=True)
    slam(pk, fr(sid, 88.3), 8.0, .4, 6, 3.6)
    pt = G.img_plane("pt", "pita", w=3.2, loc=(1.5, -.4, 2.7), rot_z=-.2, em=1.4)
    pop_in(pt, fr(sid, 88.99), 1.0, 6)
    xx = B.cross_x("xx", (1.5, -.8, 3.0), .6)
    pop_in(xx, fr(sid, 89.29), 1.0, 6)
    il = sign("il", "ROKOK ILEGAL", (-.9, -.9, 4.6), .46, "hd_red")
    stamp_in(il, fr(sid, 89.47), 1.0, 6)
    p2 = gold("p2", "PART 2", (1.4, -1.3, 5.5), .7)
    stamp_in(p2, fr(sid, 91.11), 1.0, 6)
    camera(sid, [(88.10, (0, 0, 2.8), -84, 8, 13.6), (90.0, (0, 0, 2.9), -92, 7, 13.0), (92.25, (0, 0, 3.0), -100, 7,
                                                                                         12.8)], lens=24)


def g23(n, A_):
    """Menurutmu, cukai harus turun biar rokok ilegal kalah? Komen SETUJU atau NGGAK: pelat pertanyaan, dua tombol
    besar SETUJU (hijau) dan NGGAK (merah) di atas cakram; bungkus legal vs polos kecil di belakang."""
    sid = "G23"
    neon(rig_c=(0, 0, 2.8), rig_s=1.6)
    q = gold("q", "CUKAI HARUS TURUN?", (0, -.4, 5.0), .44)
    stamp_in(q, fr(sid, 93.22), 1.0, 6)
    V.disc_ped("pdL", 1.25, "n_green", (-1.65, 0, 0), h=.5)
    V.disc_ped("pdR", 1.25, "n_red", (1.65, 0, 0), h=.5)
    b1 = sign("b1", "SETUJU", (-1.65, -.9, 1.0), .5, "hd_green")
    b2 = sign("b2", "NGGAK", (1.65, -.9, 1.0), .5, "hd_red")
    stamp_in(b1, fr(sid, 96.05), 1.0, 6)
    stamp_in(b2, fr(sid, 97.64), 1.0, 6)
    pulse(b1, fr(sid, 96.5), n_all(n), .05, 18)
    pulse(b2, fr(sid, 98.1), n_all(n), .05, 18)
    pa = GG.pack3d("pa", 1.6, (-1.65, .3, .5), .25)
    pb = GG.pack3d("pb", 1.6, (1.65, .3, .5), -.25, polos=True)
    pop_in(pa, fr(sid, 93.6), 1.6, 6)
    pop_in(pb, fr(sid, 94.25), 1.6, 6)
    camera(sid, [(92.25, (0, 0, 2.8), -98, 7, 13.0), (95.5, (0, 0, 2.7), -90, 7, 12.4), (98.95, (0, 0, 2.6), -82, 7,
                                                                                         12.2)], lens=24)


def g24(n, A_):
    """Follow, part duanya cuma ada di akun ini: dari warung rokok kamera naik mundur jauh sampai seluruh kota luas
    (Jalan UMKM, Kas Negara, kawasan pabrik, kebun tembakau) terlihat."""
    sid = "G24"
    info = kota(n)
    w = info["warung"]
    cx, y0 = w["cx"], Q.ROW_N
    camera(sid, [(98.95, (cx, y0 + .2, G0 + 2.0), -96, 26, 16), (100.4, (cx + 30, y0, 4.0), -100, 38, 120),
                 (102.40, (55, -5, 4.0), -110, 42, 330)], lens=24)


SCENES = {f"G{i:02d}": globals()[f"g{i:02d}"] for i in range(1, 25)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
