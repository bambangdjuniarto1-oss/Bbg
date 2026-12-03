"""Adegan "Bedah Bisnis: Gratis ongkir 12.12 — ongkirnya cuma pindah ke harga" (contoh brand lokal Dobujack).
Rumus 3K: KORBAN (kamu checkout 12.12, ongkir nol, kurir tetap dibayar) -> KEJUTAN 1 (kaos Rp100.000: admin 10rb +
gratis ongkir 8rb + proses pesanan Rp1.250 = Rp19.250, lebih gede dari cukai sebungkus rokok, belum iklan & afiliator)
-> KEJUTAN 2 (harga marketplace dipasang lebih mahal dari website; yang nggak naikin harga, untungnya kepotong:
50% jadi 25%) -> CTA (masukin ke HPP, kalkulator di link bio) -> KAIL (setuju/nggak, part 2 harga coret).
Tiga dunia: kota diorama paling luas (gudang & toko Dobujack, distrik marketplace, perumahan pembeli), interior toko
& gudang (kamera pojok atas), panggung neon dengan PELAT TEBAL (isi solid redup + bingkai gelap, tanpa glow berlebih
supaya tulisan terbaca).

  PSB_TEX=DIR python3 render/scenes_gok.py -- --scene O01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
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
import world_prk as R  # noqa: E402,F401
import world_vap as V  # noqa: E402
import world_ctd as C  # noqa: E402
import world_bdg as B  # noqa: E402
import world_hdh as D  # noqa: E402
import world_hotel as H_  # noqa: E402
import world_hpp as HP  # noqa: E402
import world_ggm as GG  # noqa: E402
import world_gok as GK  # noqa: E402
import scenes_nkh as K  # noqa: E402
import scenes_ojl as SO  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in, pop_out  # noqa: E402

TIMELINE = [("O01", 0.00), ("O02", 3.50), ("O03", 5.95), ("O04", 9.68), ("O05", 12.25), ("O06", 15.10),
            ("O07", 18.55), ("O08", 23.10), ("O09", 26.65), ("O10", 29.20), ("O11", 31.90), ("O12", 34.35),
            ("O13", 37.30), ("O14", 41.10), ("O15", 45.55), ("O16", 48.85), ("O17", 54.10), ("O18", 58.90),
            ("O19", 60.80), ("O20", 64.40), ("O21", 66.20), ("O22", 69.30)]
END_T = 71.6
CITY = {"O01", "O02", "O03", "O05", "O08", "O12", "O14", "O16", "O17", "O19", "O22"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
G0 = GK.G0
coin_arc = SO.coin_arc


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def kota(n, people=True):
    H_.glassy("q_glass", .3)
    return GK.city_gok(n + TAIL, people=people)


def neon(**kw):
    """panggung neon versi TERBACA: grid redup, lampu kunci putih kuat, rim berwarna lemah."""
    kw.setdefault("grid", "hd_grid")
    kw.setdefault("em", .75)
    kw.setdefault("key_e", 2600.0)
    kw.setdefault("rim", 650.0)
    H_.glassy("q_glass", .22)
    return K.neon(**kw)


def fill(name, loc, target, energy=4000.0, size=16.0):
    return V.area(name, loc, target, energy, size, (1.0, .97, .92))


# ------------------------------------------------------------------ pelat TEBAL (keluhan video lalu: neon silau)
def bs(name, body, loc, size=.5, fill_="hd_red", txt="hd_white", rot_z=0.0, em=.3, txt_em=.45):
    """pelat solid redup + tulisan putih tebal + BINGKAI GELAP tebal di belakang (kontras tinggi, tanpa bloom)."""
    if fill_ in ("hd_green", "gk_green"):            # hijau terang: tulisan hitam, bukan putih (kontras)
        txt, txt_em = "hd_ink", 0.0
    sg = D.plate_sign(name, body, loc, size, fill_, txt, em=em, txt_em=txt_em, edge="hd_white", rot_z=rot_z)
    w, h = sg["w"], sg["h"]
    o = .16 * max(size, .35)
    bk = W.MB(name + "_bk")
    L.rbox(bk, -w / 2 - o, .12, -o, w / 2 + o, .34, h + o, "hd_ink", c=min(.35, (h + 2 * o) * .2))
    bo = bk.build(parent=sg)
    bo.visible_shadow = False
    return sg


def gold(name, body, loc, size=.5, rot_z=0.0):
    return bs(name, body, loc, size, "hd_gold", "hd_ink", rot_z, em=.4, txt_em=0.0)


def org(name, body, loc, size=.5, rot_z=0.0):
    return bs(name, body, loc, size, "gk_org", "hd_white", rot_z)


lp.PAL.update({"gk_org": "#EE4D2D", "gk_green": "#12A150", "money_100": "#D9333F", "money_100b": "#B21E2B",
               "gk_shirt": "#18191C", "gk_shirt2": "#F2F2F0", "gk_cut": "#FFFFFF", "gk_lock": "#F5B402"})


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


def spin(ob, f0, f1, turns=1.0):
    z0 = ob.rotation_euler.z
    anim(ob, "rotation_euler", f0, f1, (0, 0, z0), (0, 0, z0 + 2 * math.pi * turns), "inout")


def face(az):
    """rot_z supaya kartu/pelat menghadap kamera di azimut az (derajat)."""
    return math.radians(az + 90)


def tag_pop(name, body, sid, t, loc, size=.4, fill_="hd_red", hold=None, rot_z=0.0):
    sg = bs(name, body, loc, size, fill_, rot_z=rot_z)
    pop_in(sg, fr(sid, t), 1.0, 6)
    if hold:
        vanish(sg, fr(sid, t + hold))
    return sg


def card(name, img, h, loc, rot_z=0.0, em=1.0, t=None, sid=None, frame=None):
    ob = G.img_plane(name, img, h=h, loc=loc, rot_z=rot_z, em=em, frame=frame)
    if t is not None:
        pop_in(ob, fr(sid, t), 1.0, 8)
    return ob


def kaos(name, s=1.0, col="gk_shirt", loc=(0, 0, 0), rot_z=0.0):
    """kaos 3D tebal (siluet kaos oblong), pivot bawah-tengah, menghadap -Y."""
    pts = [(-.5, 0), (.5, 0), (.5, 1.15), (.72, 1.0), (.98, 1.32), (.55, 1.62), (.2, 1.62), (0, 1.5), (-.2, 1.62),
           (-.55, 1.62), (-.98, 1.32), (-.72, 1.0), (-.5, 1.15)]
    mb = W.MB(name)
    mb.prism_y([(x * s, z * s) for x, z in pts], -.12 * s, .12 * s, col)
    ring = [(math.cos(a) * .22 * s, 1.52 * s + math.sin(a) * .1 * s) for a in [math.pi * k / 8 for k in range(9, 16)]]
    for (x0, z0), (x1, z1) in zip(ring, ring[1:]):
        mb.box(min(x0, x1), -.135 * s, min(z0, z1) - .02 * s, max(x0, x1) + .01, -.12 * s, max(z0, z1) + .02 * s,
               "gk_shirt2" if col == "gk_shirt" else "gk_shirt")
    ob = mb.build(loc)
    ob.rotation_euler.z = rot_z
    return ob


def bar_seg(name, loc, w=1.6, d=1.1, h=.4, key_="money_100"):
    """satu ruas batang uang (lembar merah bertumpuk + pita)."""
    mb = W.MB(name)
    L.rbox(mb, -w / 2, -d / 2, 0, w / 2, d / 2, h - .02, key_, c=.05)
    mb.box(-w / 2 - .01, -.12, 0, w / 2 + .01, .12, h - .02, "money_100b")
    ob = mb.build(loc)
    return ob


def money_bar(prefix, x, n=10, h=.38, z0=.5, w=1.6):
    """batang Rp100.000 = n ruas (1 ruas = Rp10.000). Return list ruas (bawah -> atas)."""
    return [bar_seg(f"{prefix}{k}", (x, 0, z0 + k * h), w, 1.1, h) for k in range(n)]


def cut_flash(name, loc, w, sid, t):
    """garis potong putih menyala sesaat (efek gunting)."""
    mb = W.MB(name)
    mb.box(-w / 2, -.7, -.03, w / 2, .7, .03, "gk_cut")
    ob = mb.build(loc)
    V.glow(ob, {"gk_cut": 8.0})
    key(ob, "scale", 1, (.001,) * 3)
    key(ob, "scale", fr(sid, t) - 1, (.001, 1, 1))
    anim(ob, "scale", fr(sid, t), fr(sid, t) + 4, (.001, 1, 1), (1.3, 1, 1), "out")
    anim(ob, "scale", fr(sid, t) + 4, fr(sid, t) + 9, (1.3, 1, 1), (1.3, .001, .001), "in")
    return ob


def fly(ob, f0, f1, p1, s1=None, kind="inout"):
    p0 = tuple(ob.location)
    key(ob, "location", 1, p0)
    anim(ob, "location", f0, f1, p0, p1, kind)
    if s1 is not None:
        s0 = tuple(ob.scale)
        key(ob, "scale", f0, s0)
        anim(ob, "scale", f0, f1, s0, (s1,) * 3, kind)


def van_icon(name, loc, s=.55, livery="van_or"):
    v = GK.blind_van(name, livery, "KURIR", loc=loc, rot_z=0.0, s=s)
    return v


def neon_cam(sid, t0, t1, z=2.6, d=13.4, sweep=(-84, -96), el=7):
    camera(sid, [(t0, (0, 0, z), sweep[0], el, d), ((t0 + t1) / 2, (0, 0, z), (sweep[0] + sweep[1]) / 2, el, d - .5),
                 (t1, (0, 0, z), sweep[1], el, d - .8)], lens=24)


# ================================================================== KORBAN
def o01(n, A_):
    """12 Desember nanti, kamu checkout, ongkirnya nol: dari udara kota diorama raksasa (billboard 12.12, gudang &
    toko Dobujack, distrik marketplace), kamera menukik ke menara oranye; HP raksasa layar checkout muncul, pelat
    ONGKIR Rp0 menghentak."""
    sid = "O01"
    info = kota(n)
    mp = info["mp"]
    sx, sy, _ = mp["shp"]
    ph = SO.phone("ph", "scr_co", 26.0, (sx - 16, sy - 30, G0 + 2), face(-100), sid, 1.75, n, .0)
    r0 = gold("r0", "ONGKIR Rp0", (sx - 16, sy - 33, G0 + 30.5), 2.2, face(-100))
    stamp_in(r0, fr(sid, 2.89), 1.0, 6)
    t12 = bs("t12", "12.12", (sx - 33, sy - 26, G0 + 22), 4.0, "gk_org", rot_z=face(-100))
    pop_in(t12, fr(sid, .35), 1.0, 8)
    camera(sid, [(0.0, (90, -5, 2), -118, 46, 470), (1.6, (sx - 18, sy - 24, 14.0), -104, 26, 120),
                 (3.50, (sx - 18, sy - 28, 16.0), -100, 16, 96)], lens=24)
    A_["PH"] = (ph["root"], (0, 0, 13))


def o02(n, A_):
    """Kurirnya tetap dibayar: blind van keluar gerbang GUDANG DOBUJACK, belok ke boulevard; kurir melambai, koin
    melengkung ke van; pelat KURIR TETAP DIBAYAR."""
    sid = "O02"
    info = kota(n)
    gx, gy, _ = info["wh"]["gate"]
    v = GK.blind_van("van", "van_or", "KURIR", loc=(gx, gy + 14, G0), rot_z=-math.pi / 2)
    key(v, "location", 1, (gx, gy + 14, G0))
    anim(v, "location", fr(sid, 3.5), fr(sid, 4.55), (gx, gy + 14, G0), (gx, gy - 6.5, G0), "out")
    anim(v, "location", fr(sid, 4.55), fr(sid, 5.95), (gx, gy - 6.5, G0), (gx + 5, gy - 9.0, G0), "in")
    key(v, "rotation_euler", fr(sid, 4.35), (0, 0, -math.pi / 2))
    anim(v, "rotation_euler", fr(sid, 4.35), fr(sid, 5.2), (0, 0, -math.pi / 2), (0, 0, 0))
    kr = L.character("kr", dict(skin="skin2", top="van_or", sleeve="van_or", bottom="wk_pants", shoe="shoe_dk",
                                hair="cap", hair_col="van_or", acc=()), (gx - 4.5, gy + 1.5, G0 + .12), math.pi - .6)
    L.pose(kr, "wave", fr(sid, 3.9))
    sg = bs("sg", "KURIR TETAP DIBAYAR", (gx + 5, gy + 2, G0 + 12.0), .9, "hd_green", rot_z=face(-72))
    stamp_in(sg, fr(sid, 4.81), 1.0, 6)
    coin_arc("ca", sid, 4.85, 8, (gx - 6, gy - 6, G0 + 7), (gx + 6, gy - 9, G0 + 3), .06, 1.4, 4.0, 4, 14)
    camera(sid, [(3.50, (gx + 1, gy + 4, 4.0), -66, 36, 46), (4.8, (gx + 4, gy + 1, 4.0), -71, 41, 46),
                 (5.95, (gx + 7, gy - 3, 4.0), -76, 46, 47)], lens=24)
    A_["VAN"] = (v, (0, 0, 3.0))


def o03(n, A_):
    """Duitnya dari mana? Kita ikutin satu kaos Rp100.000: interior toko Dobujack (dinding jaring, rel kaos, tag 90K
    /150K), tanda tanya emas; kaos hitam terangkat dari meja bundar dan berputar, label Rp100.000 menghentak."""
    sid = "O03"
    V.setup_day_light()
    si = GK.store_interior()
    fill("fl", (0, -14, 9), (0, 0, 1.5), 9000, 18)
    qm = V.qmark("qm", (0, -1.6, 3.0), .75, "hd_gold", 1.2)
    pop_in(qm, fr(sid, 6.05), 1.0, 7)
    vanish(qm, fr(sid, 7.4))
    ks = kaos("ks", 1.05, "gk_shirt", (0, -1.9, 1.0))
    key(ks, "scale", 1, (.001,) * 3)
    key(ks, "scale", fr(sid, 7.75), (.001,) * 3)
    anim(ks, "scale", fr(sid, 7.75), fr(sid, 8.15), (.001,) * 3, (1, 1, 1), "out")
    anim(ks, "location", fr(sid, 7.75), fr(sid, 8.5), (0, -1.9, 1.0), (0, -1.9, 1.35), "out")
    spin(ks, fr(sid, 8.0), fr(sid, 9.68) + TAIL, .5)
    tg = bs("tg", "Rp100.000", (0, -2.4, 3.25), .42, "gk_org")
    stamp_in(tg, fr(sid, 8.47), 1.0, 6)
    camera(sid, [(5.95, (0, 0, 1.9), -88, 16, 15.5), (7.6, (0, -1.0, 1.9), -92, 14, 11.0),
                 (9.68, (0, -1.6, 2.1), -96, 12, 8.6)], lens=24)
    A_["KS"] = (ks, (0, 0, 1.0))


def o04(n, A_):
    """kamu bayar Rp100.000 pas: HP layar checkout di kiri, kaos di cakram kanan; koin mengalir ke HP; pelat
    BAYAR Rp100.000 + centang hijau."""
    sid = "O04"
    neon(rig_c=(0, 0, 3.0), rig_s=1.5)
    ph = SO.phone("ph", "scr_co", 4.6, (-1.25, 0, .2), .12, sid, 9.72, n, .0)
    V.disc_ped("pd", 1.2, "hd_blue", (1.55, .2, 0), em=2.0, h=.45)
    ks = kaos("ks", 1.1, "gk_shirt2", (1.55, .2, .45), -.2)
    pop_in(ks, fr(sid, 9.85), 1.0, 8)
    spin(ks, fr(sid, 10.0), n_all(n), .35)
    p1 = bs("p1", "Rp100.000", (.55, -.9, 3.0), .42, "gk_org")
    stamp_in(p1, fr(sid, 10.5), 1.0, 6)
    ok = L.checkmark("ok", (.35, -.9, 5.4), .6)
    pop_in(ok, fr(sid, 11.39), .7, 7)
    p2 = gold("p2", "PAS", (-1.25, -.8, 5.25), .5)
    stamp_in(p2, fr(sid, 11.39), 1.0, 6)
    neon_cam(sid, 9.68, 12.25, 2.6, 13.2, (-96, -86))
    A_["PH"] = (ph["root"], (0, 0, 3.8))


def o05(n, A_):
    """Yang masuk ke penjual nggak sampai segitu: dari menara marketplace koin mengalir ke GUDANG DOBUJACK, tapi
    sebagian rontok di jalan; pelat Rp100.000 di menara, KE PENJUAL? di gudang."""
    sid = "O05"
    info = kota(n)
    sx, sy, _ = info["mp"]["shp"]
    wx, wy, _ = info["wh"]["face"]
    p1 = org("p1", "Rp100.000", (sx - 15, sy - 18, G0 + 40), 4.4, face(-100))
    stamp_in(p1, fr(sid, 12.3), 1.0, 6)
    coin_arc("ca", sid, 12.6, 22, (sx - 8, sy - 14, G0 + 34), (wx + 6, wy - 8, G0 + 8), .07, 3.2, 26.0, 5, 22)
    coin_arc("cb", sid, 13.4, 9, (sx - 20, sy - 18, G0 + 30), (sx - 34, sy - 30, G0 + 1), .09, 3.0, 6.0, 7, 16)
    p2 = bs("p2", "KE PENJUAL", (wx + 5, wy - 10, G0 + 21), 4.8, "hd_navy", rot_z=face(-100))
    pop_in(p2, fr(sid, 12.97), 1.0, 7)
    p3 = bs("p3", "NGGAK SEGITU", (wx + 5, wy - 10, G0 + 29.5), 4.8, "hd_red", rot_z=face(-100))
    stamp_in(p3, fr(sid, 13.6), 1.0, 6)
    mx = (sx + wx) / 2 - 10
    camera(sid, [(12.25, (mx, 20, 18), -96, 18, 178), (13.8, (mx, 22, 18), -100, 20, 172),
                 (15.10, (mx, 24, 18), -104, 22, 166)], lens=24)
    A_["SHP"] = (info["mp"]["logo_s"], (0, 0, 4))
    A_["WH"] = (info["wh"]["logo"], (0, 0, 3))


# ================================================================== KEJUTAN 1: potongan
def o06(n, A_):
    """Admin fashion dipotong sampai Rp10.000: batang uang merah 10 ruas (Rp100.000) di kiri; garis potong menyala,
    ruas teratas terbang ke plakat logo Shopee di kanan; pelat ADMIN FASHION + -Rp10.000."""
    sid = "O06"
    neon(rig_c=(0, 0, 3.0), rig_s=1.6)
    V.disc_ped("pdL", 1.25, "hd_red", (-1.6, 0, 0), em=2.0, h=.5)
    segs = money_bar("sg", -1.6, 10, .36, .5)
    for k, s in enumerate(segs):
        pop_in(s, fr(sid, 15.12) + k, 1.0, 5)
    p0 = bs("p0", "Rp100.000", (-1.6, -.9, 4.4), .4, "gk_org")
    pop_in(p0, fr(sid, 15.3), 1.0, 6)
    lg = P.logo_card("lg", "lg_shopee", 1.9, (1.75, .3, .6), 0.0, pad=.18, em=1.0, plate_em=.5)
    pop_in(lg, fr(sid, 15.42), 1.0, 8)
    pa = bs("pa", "ADMIN FASHION", (1.75, -.6, 3.25), .34, "hd_navy")
    pop_in(pa, fr(sid, 15.42), 1.0, 6)
    cut_flash("cut", (-1.6, 0, .5 + 9 * .36), 2.2, sid, 15.82)
    top = segs[-1]
    fly(top, fr(sid, 16.0), fr(sid, 16.9), (1.75, -.3, 2.6), .8, "inout")
    anim(top, "rotation_euler", fr(sid, 16.0), fr(sid, 16.9), (0, 0, 0), (0, .5, 1.2))
    pm = bs("pm", "-Rp10.000", (1.4, -.9, 4.15), .45, "hd_red")
    stamp_in(pm, fr(sid, 17.02), 1.0, 6)
    neon_cam(sid, 15.10, 18.55, 2.6, 13.6, (-84, -95))
    A_["BAR"] = (segs[5], (0, 0, 0))


def o07(n, A_):
    """Ikut program gratis ongkir, dipotong lagi sampai Rp8.000: batang tinggal 9 ruas; blind van kecil di cakram
    kanan + pelat GRATIS ONGKIR; potongan kedua (8 per 10 ruas) terbang ke van; pelat -Rp8.000."""
    sid = "O07"
    neon(rig_c=(0, 0, 3.0), rig_s=1.6)
    V.disc_ped("pdL", 1.25, "hd_red", (-1.6, 0, 0), em=2.0, h=.5)
    segs = money_bar("sg", -1.6, 9, .36, .5)
    p0 = bs("p0", "SISA Rp90.000", (-1.6, -.9, 4.1), .34, "gk_org")
    pop_in(p0, fr(sid, 18.6), 1.0, 6)
    V.disc_ped("pdR", 1.35, "hd_blue", (1.7, .2, 0), em=2.0, h=.45)
    vn = van_icon("vn", (1.7, .2, .45), .5)
    pop_in(vn, fr(sid, 19.37), .5, 8)
    pg = bs("pg", "GRATIS ONGKIR", (1.7, -.7, 2.15), .36, "hd_green")
    stamp_in(pg, fr(sid, 19.77), 1.0, 6)
    cut_flash("cut", (-1.6, 0, .5 + 8.2 * .36), 2.2, sid, 20.59)
    top = segs[-1]
    top.scale = (1, 1, .8)
    fly(top, fr(sid, 20.75), fr(sid, 21.6), (1.7, -.1, 1.4), .7, "inout")
    anim(top, "rotation_euler", fr(sid, 20.75), fr(sid, 21.6), (0, 0, 0), (0, -.4, -1.0))
    pm = bs("pm", "-Rp8.000", (1.45, -.9, 3.25), .48, "hd_red")
    stamp_in(pm, fr(sid, 21.91), 1.0, 6)
    neon_cam(sid, 18.55, 23.10, 2.5, 13.6, (-96, -84))
    A_["VN"] = (vn, (0, 0, 1.2))


def o08(n, A_):
    """Plus biaya proses pesanan Rp1.250: GUDANG DOBUJACK dari pojok atas — pekerja packing di meja putih, keranjang
    biru/hijau/kuning, troli jaring paket, pengambil baju di rak; pemindai menembak sinar merah ke paket; label
    Rp1.250 muncul di atas tiap paket."""
    sid = "O08"
    V.setup_day_light()
    gi = GK.gudang_interior(n_all(n))
    az = -128
    p1 = bs("p1", "PROSES PESANAN", (6.0, -4.0, 6.4), .62, "hd_navy", rot_z=face(az))
    pop_in(p1, fr(sid, 23.84), 1.0, 7)
    p2 = bs("p2", "Rp1.250", (6.0, -4.0, 5.2), .7, "hd_red", rot_z=face(az))
    stamp_in(p2, fr(sid, 24.57), 1.0, 6)
    for k, (x, y) in enumerate(((1.0, -8.4), (5.5, -4.4), (10.0, -.4), (13.0, -8.4))):
        t = tag_pop(f"t{k}", "Rp1.250", sid, 24.9 + k * .22, (x, y - .4, 1.9), .3, "gk_org", rot_z=face(az))
        if k == 3:
            A_["TG"] = (t, (0, 0, .5))
    pk = W.MB("pk")
    GK.parcel(pk, 0, 0, 0, .6, .45, .2)
    po = pk.build((14.9, -4.6, 1.0))
    key(po, "location", 1, (13.4, -4.6, 1.0))
    anim(po, "location", fr(sid, 23.3), fr(sid, 24.3), (13.4, -4.6, 1.0), (14.9, -4.9, 1.0))
    camera(sid, [(23.10, (4.0, -1.0, 1.0), az + 6, 38, 36), (25.0, (5.0, -2.0, 1.4), az, 36, 32),
                 (26.65, (6.0, -3.0, 1.8), az - 6, 34, 29)], lens=24)
    A_["SCAN"] = (gi["scanner"]["body"], (0, 0, 2.4))


def o09(n, A_):
    """Totalnya Rp19.000 lebih: struk potongan (kartu) menghentak di tengah; tiga ruas potongan bertumpuk di cakram
    merah kanan; pelat TOTAL Rp19.250 emas."""
    sid = "O09"
    neon(rig_c=(0, 0, 3.0), rig_s=1.6)
    cd = card("cd", "fee_card", 4.4, (-1.3, .3, .45), .1, 1.0)
    slam(cd, fr(sid, 26.75), 6.0, .45, 6, 1.0)
    V.disc_ped("pdR", 1.1, "hd_red", (1.75, 0, 0), em=2.0, h=.45)
    for k, hh in enumerate((.36, .29, .1)):
        sg = bar_seg(f"sg{k}", (1.75, 0, .45 + sum((.36, .29, .1)[:k])), 1.5, 1.0, hh)
        slam(sg, fr(sid, 27.0) + k * 3, 4.0 + k, .45 + sum((.36, .29, .1)[:k]), 5, 1.0)
    pt = gold("pt", "Rp19.250", (1.75, -.8, 3.2), .34)
    stamp_in(pt, fr(sid, 27.53), 1.0, 6)
    pl = bs("pl", "LEBIH!", (1.75, -.8, 3.95), .32, "hd_red")
    pop_in(pl, fr(sid, 28.45), 1.0, 6)
    neon_cam(sid, 26.65, 29.20, 2.5, 13.0, (-86, -94))
    A_["CD"] = (cd, (0, 0, 3.2))


def o10(n, A_):
    """Lebih gede dari cukai sebungkus rokok: jungkat-jungkit — kiri tumpukan potongan Rp19.250 (berat, turun), kanan
    bungkus rokok generik Rp14.772 (naik)."""
    sid = "O10"
    neon(rig_c=(0, 0, 2.8), rig_s=1.6)
    mb = W.MB("base")
    mb.prism_y([(-.7, 0), (.7, 0), (0, 1.6)], -.5, .5, "bd_dark2")
    mb.build((0, 0, 0))
    bm = bpy.data.objects.new("beam", None)
    lp._link(bm)
    bm.location = (0, 0, 1.6)
    bb = W.MB("beam_m")
    bb.box(-3.0, -.35, -.06, 3.0, .35, .1, "hd_gold")
    bbo = bb.build(parent=bm)
    V.glow(bbo, {"hd_gold": .4})
    lft = []
    for k in range(3):
        s = bar_seg(f"sg{k}", (0, 0, 0), 1.4, 1.0, .34)
        s.parent = bm
        s.location = (-2.1, 0, .1 + k * .34)
        lft.append(s)
    pk = GG.pack3d("pk", 1.6, (0, 0, 0), .2)
    pk.parent = bm
    pk.location = (2.2, 0, .1)
    key(bm, "rotation_euler", 1, (0, 0, 0))
    key(bm, "rotation_euler", fr(sid, 29.9), (0, 0, 0))
    anim(bm, "rotation_euler", fr(sid, 29.9), fr(sid, 30.5), (0, 0, 0), (0, -.24, 0), "out")
    p1 = gold("p1", "Rp19.250", (-1.9, -.9, 2.75), .36)
    pop_in(p1, fr(sid, 29.3), 1.0, 6)
    p2 = bs("p2", "CUKAI Rp14.772", (1.65, -.9, 3.6), .3, "hd_navy")
    pop_in(p2, fr(sid, 30.25), 1.0, 6)
    p3 = bs("p3", "LEBIH GEDE", (0, -.9, 4.9), .5, "hd_red")
    stamp_in(p3, fr(sid, 30.66), 1.0, 6)
    neon_cam(sid, 29.20, 31.90, 2.7, 15.2, (-93, -87))
    A_["PK"] = (pk, (0, 0, 1.0))


def o11(n, A_):
    """Itu belum iklan dan belum afiliator: dua balok tambahan jatuh di atas tumpukan potongan — IKLAN (megafon)
    dan AFILIATOR (HP) — tiap balok bertanda tanya; stempel BELUM TERMASUK."""
    sid = "O11"
    neon(rig_c=(0, 0, 3.0), rig_s=1.6)
    V.disc_ped("pd", 1.4, "hd_red", (0, 0, 0), em=2.0, h=.45)
    for k in range(3):
        bar_seg(f"sg{k}", (0, 0, .45 + k * .36), 1.7, 1.1, .36)
    b1 = bs("b1", "+ IKLAN", (-1.15, -.4, 1.6), .42, "hd_blue")
    slam(b1, fr(sid, 32.51), 7.0, 1.6, 6, 1.0)
    b2 = bs("b2", "+ AFILIATOR", (1.05, -.4, 2.55), .42, "hd_green")
    slam(b2, fr(sid, 33.34), 8.0, 2.55, 6, 1.0)
    for k, (x, z, t) in enumerate(((-2.45, 1.75, 32.7), (2.95, 2.7, 33.5))):
        q = V.qmark(f"q{k}", (x, -.5, z), .3, "hd_gold", .8)
        pop_in(q, fr(sid, t), 1.0, 6)
    st = gold("st", "BELUM TERMASUK", (0, -.9, 4.4), .42)
    stamp_in(st, fr(sid, 32.24), 1.0, 6)
    neon_cam(sid, 31.90, 34.35, 2.6, 13.4, (-86, -95))
    A_["B2"] = (b2, (0, 0, .8))


# ================================================================== KEJUTAN 2: pindah ke harga
def o12(n, A_):
    """Terus penjualnya rela rugi? Nggak juga: TOKO OFFLINE DOBUJACK (muka seng abu, logo merah, kaca, karangan
    bunga) — pemilik di depan toko mengangkat bahu; pelat RELA RUGI? lalu silang merah dan NGGAK JUGA."""
    sid = "O12"
    info = kota(n)
    st = info["store"]
    cx, fy = GK.STORE_C
    fill("fl", (cx, fy + 26, 14), (cx, fy, 4), 60000, 30)
    ow = L.character("ow", dict(skin="skin2", top="wk_tee", sleeve="wk_tee", bottom="wk_jeans", shoe="shoe_w",
                                hair="short", hair_col="hair_blk", acc=()), (cx + 1.0, fy + 3.2, G0 + .14), math.pi)
    L.pose(ow, "stand", 1)
    L.pose(ow, "stand", fr(sid, 36.0))
    L.pose(ow, "shrug", fr(sid, 36.4))
    az = 84
    p1 = bs("p1", "RELA RUGI?", (cx + 1, fy + 2.4, G0 + 5.4), .9, "hd_red", rot_z=face(az))
    stamp_in(p1, fr(sid, 35.4), 1.0, 6)
    x1 = B.cross_x("x1", (cx + 1, fy + 3.2, G0 + 5.4), 1.4, 2.5)
    x1.rotation_euler.z = face(az)
    pop_in(x1, fr(sid, 36.27), 1.4, 6)
    p2 = gold("p2", "NGGAK JUGA", (cx + 1, fy + 2.6, G0 + 7.2), .9, face(az))
    stamp_in(p2, fr(sid, 36.42), 1.0, 6)
    camera(sid, [(34.35, (cx, fy, 5.0), 74, 18, 34), (35.9, (cx + .5, fy + 1, 4.6), 82, 13, 26),
                 (37.30, (cx + 1, fy + 2, 4.4), 90, 11, 22)], lens=24)
    A_["OW"] = (ow["body"], (0, 0, 2.6))
    A_["ST"] = (st["logo"], (0, 0, 1.0))


def o13(n, A_):
    """Banyak yang pasang harga di marketplace lebih mahal daripada di Instagram/website: laptop di kiri (website toko
    Rp90.000) vs HP di kanan (halaman marketplace Rp100.000); panah naik oranye; pelat WEBSITE vs MARKETPLACE."""
    sid = "O13"
    neon(rig_c=(0, 0, 2.6), rig_s=1.6)
    lt, lid = HP.laptop("lt", (-1.45, .1, .4), .62, 1.85, .95, "web_dbj")
    lt.rotation_euler.z = .14
    pop_in(lt, fr(sid, 37.42), 1.0, 9)
    B_ = V.disc_ped("pdL", 1.55, "hd_green", (-1.45, .1, 0), em=1.8, h=.4)
    V.disc_ped("pdR", 1.15, "gk_org", (1.65, .1, 0), em=1.8, h=.4)
    ph = SO.phone("ph", "scr_mp", 3.9, (1.65, .1, .4), -.14, sid, 38.24, n, .0)
    p1 = bs("p1", "MARKETPLACE", (1.6, -.8, 4.6), .34, "gk_org")
    pop_in(p1, fr(sid, 38.57), 1.0, 6)
    p2 = bs("p2", "WEBSITE / IG", (-1.2, -.8, 2.95), .3, "hd_green")
    pop_in(p2, fr(sid, 40.04), 1.0, 6)
    ar = C.arrow_up("ar", .45, "gk_org")
    ar.location = (2.95, -.4, 2.0)
    pop_in(ar, fr(sid, 39.51), 1.0, 7)
    p3 = bs("p3", "LEBIH MAHAL", (1.6, -.8, 5.35), .34, "hd_red")
    stamp_in(p3, fr(sid, 39.51), 1.0, 6)
    il = gold("il", "ILUSTRASI", (-1.2, -.8, 3.65), .24)
    pop_in(il, fr(sid, 40.3), 1.0, 6)
    neon_cam(sid, 37.30, 41.10, 2.7, 13.6, (-90, -90), el=8)
    A_["LT"] = (lt, (0, 0, 2.2))
    del B_


def o14(n, A_):
    """Jadi ongkirnya tetap kamu yang bayar, cuma sekarang namanya harga: blind van melaju dari gudang ke perumahan
    pembeli; label ONGKIR di atap van berganti jadi HARGA; pembeli keluar rumah menerima paket."""
    sid = "O14"
    info = kota(n)
    tx, ty, _ = info["home"]["target"]
    lane = Q_lane = GK.Q.BLV[0][0] + 2.2
    for tv in info["vans"]:                            # lalu lintas di lajur van kurir disembunyikan (tidak menutupi)
        if abs(tv.location.y - lane) < 1.5:
            tv.hide_render = True
            for c in tv.children_recursive:
                c.hide_render = True
    v = GK.blind_van("van", "van_or", "KURIR", loc=(255.0, lane, G0), rot_z=0.0)
    key(v, "location", 1, (255.0, lane, G0))
    anim(v, "location", fr(sid, 41.1), fr(sid, 43.6), (255.0, lane, G0), (tx - 2.0, lane, G0), "out")
    t1 = bs("t1", "ONGKIR", (0, 0, 4.2), .8, "hd_red", rot_z=0.0)
    t1.parent = v
    pop_in(t1, fr(sid, 41.73), 1.0, 6)
    vanish(t1, fr(sid, 44.3), 4)
    t2 = bs("t2", "HARGA", (0, 0, 4.2), .9, "gk_org", rot_z=0.0)
    t2.parent = v
    stamp_in(t2, fr(sid, 44.49), 1.0, 6)
    by = L.character("by", "cewek", (tx, ty - 1.5, G0 + .1), math.pi)
    key(by["body"], "location", 1, (tx, ty - 1.5, G0 + .1))
    L.walk_to(by, [(tx, ty - 1.5), (tx, lane - 3.0)], fr(sid, 42.6), speed=1.6)
    L.pose(by, "wave", fr(sid, 44.0))
    pk = W.MB("pk")
    GK.parcel(pk, 0, 0, 0, .9, .6, .3)
    po = pk.build((tx - 1.2, lane - 1.6, G0 + 1.3))
    pop_in(po, fr(sid, 44.2), 1.0, 6)
    p3 = gold("p3", "KAMU YANG BAYAR", (tx - 2, lane + 4, G0 + 10.0), .9, 0.0)
    pop_in(p3, fr(sid, 42.71), 1.0, 6)
    # kamera mengekor van: target = posisi van (easing sama), dari selatan agak tinggi, sampai rumah pembeli
    ks_ = []
    for k in range(0, 23):
        t = 41.1 + k * .2
        u = min(1.0, max(0.0, (t - 41.1) / 2.5))
        vx = 255.0 + (tx - 2.0 - 255.0) * K.ease(u, "out")
        ks_.append((t, (vx + 1.5, lane - 3, 2.5), -96 + 6 * u, 48 - 10 * u, 30 - 1.5 * u))
    ks_.append((45.55, (tx - 1, lane - 6, 3.0), -90, 38, 29))
    camera(sid, ks_, lens=24)
    A_["VAN"] = (v, (0, 0, 2.6))
    del Q_lane


def o15(n, A_):
    """Yang nggak berani naikin harga, untungnya yang kepotong: label harga Rp100.000 digembok emas (tetap), pilar
    hijau UNTUNG di sebelahnya menyusut dari atas sementara garis potong berkedip."""
    sid = "O15"
    neon(rig_c=(0, 0, 2.8), rig_s=1.6)
    V.disc_ped("pdL", 1.2, "gk_org", (-1.6, 0, 0), em=1.8, h=.45)
    ks = kaos("ks", 1.0, "gk_shirt2", (-1.6, 0, .45), .15)
    pop_in(ks, fr(sid, 45.6), 1.0, 7)
    tg = org("tg", "Rp100.000", (-1.6, -.8, 2.35), .38)
    pop_in(tg, fr(sid, 45.73), 1.0, 6)
    lk = W.MB("lock")
    lk.box(-.32, -.15, 0, .32, .15, .5, "gk_lock")
    for k in range(9):
        a = math.pi * k / 8
        lk.box(-.22 * math.cos(a) - .05, -.05, .5 + .28 * math.sin(a) - .05, -.22 * math.cos(a) + .05, .05,
               .5 + .28 * math.sin(a) + .05, "gk_lock")
    lko = lk.build((-1.6, -.7, 3.2))
    V.glow(lko, {"gk_lock": .5})
    pop_in(lko, fr(sid, 46.19), 1.0, 7)
    ph = bs("ph", "HARGA TETAP", (-1.6, -.8, 4.15), .32, "hd_navy")
    pop_in(ph, fr(sid, 46.55), 1.0, 6)
    pl = V.pillar("pl", 3.2, 1.3, 1.3, "hd_green", 1.0, 2.5, (1.6, 0, 0), cap=True)
    key(pl, "scale", 1, (1, 1, 1))
    key(pl, "scale", fr(sid, 47.3), (1, 1, 1))
    anim(pl, "scale", fr(sid, 47.35), fr(sid, 48.3), (1, 1, 1), (1, 1, .45), "inout")
    cut_flash("cut", (1.6, 0, 1.6), 1.8, sid, 47.91)
    pu = bs("pu", "UNTUNG", (1.6, -.9, 3.55), .34, "hd_green")
    pop_in(pu, fr(sid, 47.35), 1.0, 6)
    anim(pu, "location", fr(sid, 47.35), fr(sid, 48.3), (1.6, -.9, 3.55), (1.6, -.9, 1.95))
    pk = bs("pk", "KEPOTONG", (1.6, -.9, 4.3), .4, "hd_red")
    stamp_in(pk, fr(sid, 48.13), 1.0, 6)
    neon_cam(sid, 45.55, 48.85, 2.5, 13.2, (-95, -85))
    A_["PL"] = (pl, (0, 0, 2.0))


def o16(n, A_):
    """Ada seller baju yang untungnya turun dari 50% jadi 25%: gudang dari pojok lain (rak plastik hitam, mezanin
    pagar merah); kartu berita Kontan lalu kartu UNTUNG SELLER BAJU melayang; pelat 50% hijau -> 25% merah."""
    sid = "O16"
    V.setup_day_light()
    GK.gudang_interior(n_all(n))
    az = -58
    rz = face(az)
    tx, ty = -2.0, -1.0
    cx_, cy_ = tx + math.cos(math.radians(az)) * 7, ty + math.sin(math.radians(az)) * 7
    rx, ry = -math.sin(math.radians(az)), math.cos(math.radians(az))
    cx_, cy_ = cx_ + 1.1 * rx, cy_ + 1.1 * ry          # geser ke tengah bingkai (sumbu kanan kamera)
    fx_, fy_ = math.cos(math.radians(az)), math.sin(math.radians(az))      # arah ke kamera
    nw = card("nw", "art_kontan", 2.6, (cx_ - .7 * rx, cy_ - .7 * ry, 5.6), rz, 1.0, 49.77, sid)
    vanish(nw, fr(sid, 51.1))
    mc = card("mc", "margin_card", 4.4, (cx_, cy_, 3.2), rz, 1.0, 50.84, sid)
    p1 = bs("p1", "50%", (cx_ - 1.7 * rx + .3 * fx_, cy_ - 1.7 * ry + .3 * fy_, 8.3), .7, "hd_green", rot_z=rz)
    pop_in(p1, fr(sid, 51.73), 1.0, 6)
    x1 = B.cross_x("x1", (cx_ - 1.7 * rx + .9 * fx_, cy_ - 1.7 * ry + .9 * fy_, 8.75), .7, 2.5)
    x1.rotation_euler.z = rz
    pop_in(x1, fr(sid, 52.68), .9, 6)
    p2 = bs("p2", "25%", (cx_ + 1.6 * rx + .3 * fx_, cy_ + 1.6 * ry + .3 * fy_, 8.3), .85, "hd_red", rot_z=rz)
    stamp_in(p2, fr(sid, 52.9), 1.0, 6)
    camera(sid, [(48.85, (tx, ty, 3.0), az - 8, 30, 34), (51.0, (tx + .5, ty - .5, 4.0), az - 2, 24, 27),
                 (54.10, (tx + 1, ty - 1, 4.4), az + 2, 20, 25)], lens=24)
    A_["MC"] = (mc, (0, 0, 4.4))


# ================================================================== CTA
def o17(n, A_):
    """Buat kamu yang jualan, masukin semua potongan tadi ke HPP sebelum ikut 12.12: meja kerja di pojok gudang,
    admin di depan laptop (Kalkulator HPP); tiga pelat potongan terbang masuk ke laptop; pelat HPP emas."""
    sid = "O17"
    V.setup_day_light()
    gi = GK.gudang_interior(n_all(n))
    dx, dy, _ = gi["desk"]
    lt, lid = HP.laptop("lt", (dx, dy - .2, .98), .3, 1.85, 1.0, "scr_sheet")
    az = -78
    rz = face(az)
    for k, (body, col, t) in enumerate((("ADMIN", "hd_navy", 55.45), ("ONGKIR", "hd_green", 55.73),
                                        ("PROSES", "gk_org", 55.95))):
        p = bs(f"f{k}", body, (dx - 1.7 + k * .9, dy - 2.6, 3.1 + k * .55), .28, col, rot_z=rz)
        pop_in(p, fr(sid, t), 1.0, 5)
        fly(p, fr(sid, 56.4) + k * 3, fr(sid, 56.4) + k * 3 + 9, (dx, dy - .3, 1.6), .05, "in")
    ph = gold("ph", "HPP", (dx - 1.4, dy - .8, 3.1), .6, rz)
    stamp_in(ph, fr(sid, 56.84), 1.0, 6)
    p2 = bs("p2", "SEBELUM 12.12", (dx - 1.0, dy - .9, 4.1), .4, "hd_red", rot_z=rz)
    pop_in(p2, fr(sid, 57.49), 1.0, 6)
    camera(sid, [(54.10, (dx - 2.0, dy, 2.0), az - 10, 24, 14), (56.3, (dx - 1.0, dy, 2.2), az, 18, 10.5),
                 (58.90, (dx - .5, dy - .3, 2.4), az + 4, 14, 9.0)], lens=24)
    A_["LT"] = (lt, (0, 0, 1.2))


def o18(n, A_):
    """Kalkulatornya ada di link bio: HP layar Kalkulator HPP di tengah + lencana; pelat LINK DI BIO emas + panah."""
    sid = "O18"
    neon(rig_c=(0, 0, 2.8), rig_s=1.4)
    V.disc_ped("pd", 1.3, "hd_gold", (0, .2, 0), em=1.8, h=.45)
    ph = SO.phone("ph", "scr_sheet", 4.3, (0, .2, .45), 0.0, sid, 59.02, n, .25)
    bd = HP.badge("bd", (1.6, -.4, 4.0), .55)
    pop_in(bd, fr(sid, 59.3), 1.0, 7)
    lb = gold("lb", "LINK DI BIO", (0, -.9, 5.2), .5)
    stamp_in(lb, fr(sid, 59.86), 1.0, 6)
    neon_cam(sid, 58.90, 60.80, 2.8, 12.4, (-92, -88))
    A_["PH"] = (ph["root"], (0, 0, 3.6))


def o19(n, A_):
    """Jadi gratis ongkir itu cuma ongkir yang dipindah ke harga: dari udara distrik timur — pelat raksasa ONGKIR di
    atas gudang meluncur ke menara marketplace dan berubah jadi HARGA; arus koin."""
    sid = "O19"
    info = kota(n)
    wx, wy, _ = info["wh"]["face"]
    sx, sy, _ = info["mp"]["shp"]
    az = -112
    rz = face(az)
    p1 = bs("p1", "ONGKIR", (wx, wy - 6, G0 + 36), 10.0, "hd_red", rot_z=rz)
    pop_in(p1, fr(sid, 61.66), 1.0, 7)
    fly(p1, fr(sid, 62.5), fr(sid, 63.3), (sx - 6, sy - 14, G0 + 78), .6, "inout")
    vanish(p1, fr(sid, 63.3), 3)
    p2 = org("p2", "HARGA", (sx - 6, sy - 14, G0 + 78), 11.0, rz)
    stamp_in(p2, fr(sid, 63.55), 1.0, 6)
    coin_arc("ca", sid, 62.5, 14, (wx, wy - 6, G0 + 30), (sx - 6, sy - 14, G0 + 70), .05, 4.0, 14.0, 9, 16)
    camera(sid, [(60.80, (240, 10, 20), az + 6, 32, 250), (62.6, (245, 15, 26), az, 30, 235),
                 (64.40, (250, 18, 32), az - 6, 28, 222)], lens=24)
    A_["P2"] = (p2, (0, 0, 8))


# ================================================================== KAIL
def o20(n, A_):
    """Setuju atau nggak? Tulis di komen: dua tombol besar SETUJU (hijau) & NGGAK (merah) di atas cakram; pelat
    pertanyaan; kaos kecil di tengah."""
    sid = "O20"
    neon(rig_c=(0, 0, 2.6), rig_s=1.5)
    q = gold("q", "ONGKIR = HARGA?", (0, -.4, 4.75), .46)
    stamp_in(q, fr(sid, 64.48), 1.0, 6)
    V.disc_ped("pdL", 1.2, "hd_green", (-1.6, 0, 0), em=1.8, h=.5)
    V.disc_ped("pdR", 1.2, "hd_red", (1.6, 0, 0), em=1.8, h=.5)
    b1 = bs("b1", "SETUJU", (-1.6, -.9, 1.0), .5, "hd_green")
    b2 = bs("b2", "NGGAK", (1.6, -.9, 1.0), .5, "hd_red")
    stamp_in(b1, fr(sid, 64.6), 1.0, 6)
    stamp_in(b2, fr(sid, 64.95), 1.0, 6)
    pulse(b1, fr(sid, 65.1), n_all(n), .05, 18)
    pulse(b2, fr(sid, 65.4), n_all(n), .05, 18)
    cm = bs("cm", "TULIS DI KOMEN", (0, -.6, 3.45), .34, "hd_navy")
    pop_in(cm, fr(sid, 65.22), 1.0, 6)
    neon_cam(sid, 64.40, 66.20, 2.6, 12.6, (-96, -88))
    A_["B1"] = (b1, (0, 0, 1.0))


def o21(n, A_):
    """Besok part 2, harga coret 12.12: label harga raksasa Rp150.000 dicoret garis merah, di bawahnya Rp99.000;
    tanda tanya; stempel PART 2 emas."""
    sid = "O21"
    neon(rig_c=(0, 0, 2.8), rig_s=1.5)
    V.disc_ped("pd", 1.5, "gk_org", (-.4, 0, 0), em=1.8, h=.45)
    ks = kaos("ks", 1.2, "gk_shirt2", (-.4, .2, .45), .2)
    pop_in(ks, fr(sid, 66.3), 1.0, 7)
    p1 = bs("p1", "Rp150.000", (-.3, -.9, 3.95), .5, "hd_navy")
    pop_in(p1, fr(sid, 67.41), 1.0, 6)
    ln = W.MB("ln")
    ln.box(-1.6, -.2, -.07, 1.6, .2, .07, "hd_red")
    lno = ln.build((-.3, -1.25, 4.3))
    lno.rotation_euler.y = .12
    V.glow(lno, {"hd_red": 1.0})
    key(lno, "scale", 1, (.001, 1, 1))
    key(lno, "scale", fr(sid, 67.55), (.001, 1, 1))
    anim(lno, "scale", fr(sid, 67.55), fr(sid, 67.55) + 5, (.001, 1, 1), (1, 1, 1), "out")
    p2 = bs("p2", "Rp99.000", (-.3, -.9, 2.85), .46, "hd_red")
    stamp_in(p2, fr(sid, 67.93), 1.0, 6)
    q = V.qmark("q", (1.85, -.4, 2.6), .55, "hd_gold", .9)
    pop_in(q, fr(sid, 68.2), 1.0, 6)
    pt = gold("pt", "PART 2", (1.3, -1.2, 5.0), .6)
    stamp_in(pt, fr(sid, 66.73), 1.0, 6)
    neon_cam(sid, 66.20, 69.30, 2.9, 13.2, (-86, -96))
    A_["PT"] = (pt, (0, 0, .8))


def o22(n, A_):
    """Follow biar nggak ketinggalan: dari toko offline Dobujack kamera naik mundur jauh sampai seluruh kota luas
    (gudang, distrik marketplace, Jalan UMKM, perumahan) terlihat."""
    sid = "O22"
    info = kota(n)
    cx, fy = GK.STORE_C
    fl = fill("fl", (cx, fy + 26, 14), (cx, fy, 4), 60000, 30)
    for t, e in ((69.50, 60000.0), (69.80, 0.0)):    # padamkan saat kamera naik: halaman gudang jangan silau putih
        fl.data.energy = e
        fl.data.keyframe_insert("energy", frame=fr(sid, t))
    camera(sid, [(69.30, (cx, fy, 5.0), 86, 16, 30), (70.5, (cx + 10, fy + 10, 8.0), 70, 34, 150),
                 (71.6, (110, 0, 4.0), -110, 44, 460)], lens=24)
    A_["ST"] = (info["store"]["logo"], (0, 0, 1.0))


SCENES = {f"O{i:02d}": globals()[f"o{i:02d}"] for i in range(1, 23)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
