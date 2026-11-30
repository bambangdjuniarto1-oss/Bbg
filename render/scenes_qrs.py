"""Adegan "Bedah Bisnis: QRIS — 800 transaksi per detik, bisnisnya dari mana?".
Dua dunia: KOTA diorama besar (Bank Indonesia, billboard QRIS, Jalan UMKM berisi 28 usaha yang semuanya menerima
QRIS: bengkel, minimarket, warung, kedai kopi, apotek, laundry, barbershop, kelontong, bakso, pulsa, roti, buah, sate,
fotokopi, toko baju, martabak, sayur, nasi padang, es teh, salon, ayam geprek, elektronik) + panggung edukasi neon
berpalet tegas (merah QRIS, biru, emas, hijau, putih).

  PSB_TEX=DIR python3 render/scenes_qrs.py -- --scene Q01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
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
import world_fom as F  # noqa: E402
import world_gta as G  # noqa: E402
import world_laundry as L  # noqa: E402
import world_prk as R  # noqa: E402
import world_vap as V  # noqa: E402
import world_ctd as C  # noqa: E402
import world_bdg as B  # noqa: E402
import world_hdh as D  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_hotel as H_  # noqa: E402
import scenes_nkh as K  # noqa: E402
import scenes_ojl as SO  # noqa: E402
from scenes_nkh import TAIL, anim, arc_move, key, pop_in  # noqa: E402

TIMELINE = [("Q01", 0.00), ("Q02", 2.62), ("Q03", 4.42), ("Q04", 7.30), ("Q05", 10.03), ("Q06", 13.87),
            ("Q07", 18.71), ("Q08", 20.79), ("Q09", 25.45), ("Q10", 30.96), ("Q11", 35.64), ("Q12", 39.24),
            ("Q13", 44.42), ("Q14", 49.61), ("Q15", 52.34), ("Q16", 58.95), ("Q17", 63.55), ("Q18", 70.77),
            ("Q19", 73.44), ("Q20", 77.88), ("Q21", 80.94), ("Q22", 84.43), ("Q23", 91.13), ("Q24", 94.92)]
END_T = 102.4
CITY = {"Q02", "Q03", "Q08", "Q09", "Q21", "Q24"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
G0 = Q.G0
phone, float_bob, coin_arc = SO.phone, SO.float_bob, SO.coin_arc


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def kota(n, people=True):
    H_.glassy("q_glass", .3)
    return Q.city_qrs(n + TAIL, people=people)


def neon(**kw):
    kw.setdefault("grid", "hd_grid")
    kw.setdefault("em", 1.3)
    H_.glassy("q_glass", .22)
    return K.neon(**kw)


def sign(name, body, loc, size=.6, fill="hd_blue", txt="hd_white", **kw):
    return D.plate_sign(name, body, loc, size, fill, txt, **kw)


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


def pulse(ob, f0, f1, amp=.06, period=24):
    s0 = ob.scale.x
    for f in range(f0, f1 + 1, 3):
        v = s0 * (1 + amp * math.sin(2 * math.pi * (f - f0) / period))
        key(ob, "scale", f, (v, v, v))


def stamp_in(ob, f, s=1.0, dur=6):
    key(ob, "scale", 1, (.001,) * 3)
    key(ob, "scale", f - 1, (.001,) * 3)
    key(ob, "scale", f, (2.4 * s,) * 3)
    anim(ob, "scale", f, f + dur, (2.4 * s,) * 3, (s, s, s), "in")


def vanish(ob, f, dur=5):
    s = ob.scale.x
    key(ob, "scale", f, (s, s, s))
    key(ob, "scale", f + dur, (.001,) * 3)


def ring_fly(name, sid, t, p0, p1, r=.5, dur=8):
    """gelombang scan: cincin hijau terbang dari HP ke kode QR lalu lenyap."""
    rg = Q.scan_ring(name, p0, r)
    f0 = fr(sid, t)
    key(rg, "scale", 1, (.001,) * 3)
    key(rg, "scale", f0 - 1, (.001,) * 3)
    key(rg, "scale", f0, (1, 1, 1))
    anim(rg, "location", f0, f0 + dur, p0, p1, "inout")
    key(rg, "scale", f0 + dur - 1, (1.4, 1.4, 1.4))
    key(rg, "scale", f0 + dur + 2, (.001,) * 3)
    return rg


def badge_pop(name, sid, t, loc, s=1.0, hold=1.2):
    """lencana centang hijau 'berhasil' muncul lalu mengecil."""
    b = Q.check_badge(name, loc, s)
    f0 = fr(sid, t)
    key(b, "scale", 1, (.001,) * 3)
    key(b, "scale", f0 - 1, (.001,) * 3)
    key(b, "scale", f0 + 3, (1.25, 1.25, 1.25))
    key(b, "scale", f0 + 6, (1, 1, 1))
    f1 = f0 + int(hold * 30)
    key(b, "scale", f1, (1, 1, 1))
    key(b, "scale", f1 + 4, (.001,) * 3)
    return b


# ================================================================== KORBAN / PEMBUKA
def q01(n, A):
    """800 kali setiap detik: standee QRIS raksasa di tengah; 8 HP melingkar, gelombang scan beruntun menghantam
    kode QR, lencana centang hijau meletup terus-menerus."""
    sid = "Q01"
    neon(rig_c=(0, 0, 3.6), rig_s=1.5)
    V.disc_ped("pd", 1.9, "n_red", (0, .4, 0), h=.5)
    st = Q.standee3d("st", "qstand_big", 4.4, (0, .4, .5))
    pop_in(st, 1, 1.0, 7)
    pulse(st, 8, n_all(n), .025, 14)
    spots = [(-3.0, -1.4, 1.2), (-3.1, -1.0, 3.4), (-2.7, -.6, 5.6), (3.0, -1.4, 1.2), (3.1, -1.0, 3.4), (2.7, -.6, 5.6)]
    qr = (0, -.2, 2.9)
    rnd = random.Random(3)
    for k, (x, y, z) in enumerate(spots):
        ph = F.article_phone(f"ph{k}", "scr_scan", 1.7, (x, y, z - .85), (.5 if x < 0 else -.5))
        pop_in(ph["root"], 2 + 2 * k, 1.0, 6)
        float_bob(ph["root"], 2, n_all(n), .08, 50, k)
    t = .25
    k = 0
    while t < 2.6:
        x, y, z = spots[k % len(spots)]
        ring_fly(f"rg{k}", sid, t, (x * .85, y, z), qr, .45, 6)
        badge_pop(f"bd{k}", sid, t + .2, (x * .78, y - .2, z + 1.05), .62, .45)
        k += 1
        t += .12 + rnd.uniform(0, .05)
    camera(sid, [(0.0, (0, 0, 3.4), -80, 8, 16.5), (1.3, (0, 0, 3.4), -88, 7, 15.2), (2.62, (0, 0, 3.4), -95, 7, 14.6)],
           lens=24)


def q02(n, A):
    """orang Indonesia scan QRIS: kamera menyapu Jalan UMKM dari atas — lencana centang meletup di atas tiap kasir."""
    sid = "Q02"
    info = kota(n)
    rnd = random.Random(5)
    for k, s in enumerate(info["shops"]):
        x, y, z = s["stand"]
        badge_pop(f"bd{k}", sid, 2.7 + rnd.uniform(0, 1.6), (x, y + (-1.3 if s["facing"] < 0 else 1.3), z + 2.3),
                  1.2, 1.0)
    camera(sid, [(2.62, (-46, -30, 2.0), 186, 24, 44), (4.42, (-22, -30, 2.0), 176, 20, 40)], lens=24)
    A["UMKM"] = ((-40.0, -30.0, 9.0))


def q03(n, A):
    """dan sistem pembayaran buatan Bank Indonesia ini: kamera naik dari plaza bendera ke muka menara BI (logo)."""
    sid = "Q03"
    info = kota(n)
    cx, cy = Q.BI_C
    camera(sid, [(4.42, (cx, cy - 14, 10.0), -90, 8, 46), (5.9, (cx, cy - 6, 26.0), -92, 6, 52),
                 (7.30, (cx, cy - 6, 34.0), -94, 4, 52)], lens=24)
    A["BI"] = (info["bi"]["logo"], (0, 0, 0))


def q04(n, A):
    """sempat bikin Amerika protes: kartu bendera AS (kiri) berhadapan dengan plakat QRIS (kanan); tanda seru merah
    berdenyut, pelat PROTES menghentak."""
    sid = "Q04"
    neon(rig_c=(0, 0, 3.5), rig_s=1.5)
    V.disc_ped("pdL", 1.3, "n_blue", (-1.75, 0, 0), h=2.0)
    V.disc_ped("pdR", 1.3, "n_red", (1.75, 0, 0), h=2.0)
    us = P.photo("us", "flag_us", 1.75, (-1.75, 0, 2.2), .18, em=1.1, border=.1)
    qr = P.logo_card("qr", "lg_qris_r", 1.05, (1.75, 0, 2.35), -.18, pad=.3, em=1.1, plate_em=3.2)
    pop_in(us, fr(sid, 7.35), 1.0, 7)
    pop_in(qr, fr(sid, 7.5), 1.0, 7)
    vs = sign("vs", "VS", (0, -.8, 2.8), .55, "hd_gold", "hd_ink", em=1.0, txt_em=.3)
    pop_in(vs, fr(sid, 7.9), 1.0, 6)
    for k, x in enumerate((-2.35, -1.75, -1.15)):
        ex = D._text(f"ex{k}", "!", (x, -.3, 4.75), 1.1, "n_red", 5.0, depth=.15)
        pop_in(ex, fr(sid, 8.3 + .12 * k), 1.0, 5)
        pulse(ex, fr(sid, 8.5), n_all(n), .14, 10)
    pr = sign("pr", "PROTES!", (0, -1.0, 6.25), .66, "hd_red", em=1.25)
    stamp_in(pr, fr(sid, 8.72), 1.0, 6)
    camera(sid, [(7.30, (0, 0, 3.9), -84, 6, 14.0), (8.7, (0, 0, 3.9), -90, 6, 13.4), (10.03, (0, 0, 3.9), -95, 6, 13.0)],
           lens=24)


# ================================================================== ANGKA
def q05(n, A):
    """dihitung dari data semester pertama tahun ini: 6 ubin bulan JAN-JUN menyala berurutan (kiri) + HP berita
    ANTARA (kanan), pelat SEMESTER I 2026."""
    sid = "Q05"
    neon(rig_c=(0, 0, 3.4), rig_s=1.5)
    months = ["JAN", "FEB", "MAR", "APR", "MEI", "JUN"]
    for k, m in enumerate(months):
        col, row = k % 2, k // 2
        x = -2.55 + col * 1.4
        z = 4.5 - row * 1.4
        tl = sign(f"m{k}", m, (x, -.5, z), .46, "hd_navy", em=.8)
        pop_in(tl, fr(sid, 10.1 + .08 * k), 1.0, 6)
        hi = sign(f"mh{k}", m, (x, -.56, z), .46, "hd_blue", em=1.4)
        f0 = fr(sid, 11.9 + .16 * k)
        key(hi, "scale", 1, (.001,) * 3)
        key(hi, "scale", f0 - 1, (.001,) * 3)
        anim(hi, "scale", f0, f0 + 5, (.6, .6, .6), (1.04, 1.04, 1.04), "out")
    sm = sign("sm", "SEMESTER I 2026", (-1.6, -.9, 6.1), .4, "hd_gold", "hd_ink", em=1.0, txt_em=.3)
    pop_in(sm, fr(sid, 12.0), 1.0, 7)
    ph = phone("ph", "art_antara", 5.4, (1.55, -.2, .55), -.14, sid, 10.6, n, span=.32, t_scroll=11.6)
    float_bob(ph["root"], fr(sid, 11.0), n_all(n), .08, 60)
    camera(sid, [(10.03, (0, 0, 3.5), -86, 6, 14.0), (13.87, (0, 0, 3.5), -94, 6, 13.2)], lens=24)


def q06(n, A):
    """ada sekitar Rp3,3 triliun yang lewat QRIS setiap hari: gerbang QRIS raksasa; aliran ikat uang tanpa henti
    lewat di bawahnya dari kiri ke kanan; pelat SETIAP HARI."""
    sid = "Q06"
    neon(rig_c=(0, 0, 3.4), rig_s=1.6)
    gate = W.MB("gate")
    for x in (-2.3, 2.3):
        L.rbox(gate, x - .35, -.35, 0, x + .35, .35, 4.6, "q_red", c=.1)
    L.rbox(gate, -2.7, -.4, 4.6, 2.7, .4, 6.0, "q_red", c=.12)
    go = gate.build()
    V.glow(go, {"q_red": 1.1})
    pop_in(go, fr(sid, 13.9), 1.0, 8)
    lg = G.img_plane("glg", "lg_qris_w", w=3.6, loc=(0, -.42, 4.82), em=2.4)
    pop_in(lg, fr(sid, 14.0), 1.0, 8)
    belt = W.MB("belt")
    belt.box(-6.5, -.9, .55, 6.5, .9, .7, "q_grey2")
    for x in range(-6, 7):
        belt.box(x - .04, -.95, .7, x + .04, .95, .74, "q_steel")
    bo = belt.build()
    pop_in(bo, fr(sid, 13.9), 1.0, 6)
    spd = 3.6
    for k in range(14):
        ob, h = R.money_stack(f"ms{k}", 2, (0, 0, 0), "money_red", 2, 1, .45)
        x0 = -6.4 + k * .95
        f0, f1 = fr(sid, 14.1), n_all(n)
        for f in range(f0, f1 + 1, 6):
            x = x0 + spd * (f - f0) / 30
            while x > 6.2:
                x -= 13.3
            ob.location = (x, 0, .74)
            ob.keyframe_insert("location", frame=f)
        key(ob, "scale", 1, (.001,) * 3)
        key(ob, "scale", f0 + k % 4, (.001,) * 3)
        key(ob, "scale", f0 + k % 4 + 4, (1, 1, 1))
    sh = sign("sh", "SETIAP HARI", (0, -1.2, 6.55), .42, "hd_gold", "hd_ink", em=1.0, txt_em=.3)
    pop_in(sh, fr(sid, 17.3), 1.0, 7)
    camera(sid, [(13.87, (0, 0, 2.7), -74, 10, 14.6), (16.0, (0, 0, 2.8), -86, 7, 13.8), (18.71, (0, 0, 2.8), -97, 6,
                                                                                         13.4)], lens=24)


def q07(n, A):
    """Penggunanya hampir 72 juta orang: lautan orang mini (banyak memegang HP) muncul bergelombang di atas cakram."""
    sid = "Q07"
    neon(rig_c=(0, 0, 2.5), rig_s=1.6)
    V.disc_ped("pd", 4.2, "n_cyan", (0, 1.0, 0), h=.4)
    for k in range(4):
        cr = C.crowd(f"cr{k}", 70, -3.4, -1.6 + k * 1.3, 3.4, -.5 + k * 1.3, seed=k + 3, s=.95, card_frac=.6)
        cr.location.z = .4
        f0 = fr(sid, 18.75 + .12 * k)
        key(cr, "scale", 1, (1, 1, .001))
        key(cr, "scale", f0, (1, 1, .001))
        anim(cr, "scale", f0, f0 + 6, (1, 1, .001), (1, 1, 1), "out")
    pg = sign("pg", "PENGGUNA QRIS", (0, 1.6, 4.6), .48, "hd_red", em=1.25)
    pop_in(pg, fr(sid, 19.0), 1.0, 7)
    camera(sid, [(18.71, (0, .6, 1.6), -90, 30, 14.5), (20.79, (0, .6, 1.8), -94, 24, 13.0)], lens=24)


def q08(n, A):
    """dan merchantnya sudah 51 juta: kamera menyusuri deret utara Jalan UMKM (bengkel, minimarket, warung, kopi,
    apotek, laundry, barbershop) — tiap standee QRIS diberi lencana centang bergiliran."""
    sid = "Q08"
    info = kota(n)
    shops = [s for s in info["shops"] if s["facing"] < 0][:7]
    for k, s in enumerate(shops):
        x, y, z = s["stand"]
        badge_pop(f"bd{k}", sid, 21.0 + .55 * k, (x - 1.0, y - 1.0, z + 3.6), 1.3, 3.0)
    camera(sid, [(20.79, (-76, -20, 2.8), 206, 15, 21), (23.0, (-58, -20, 2.8), 204, 15, 21),
                 (25.45, (-38, -20, 2.8), 200, 15, 21)], lens=24)
    A["SHOP0"] = (shops[1]["sign"])


def q09(n, A):
    """rata-rata sekali transaksi QRIS cuma sekitar 48 ribu: close-up warung makan — pembeli scan, layar HP besar
    melayang 'Pembayaran Berhasil Rp48.000'."""
    sid = "Q09"
    info = kota(n)
    s = [s for s in info["shops"] if s["kind"] == "warung" and s["facing"] < 0][0]
    x, y, z = s["stand"]
    qm = V.qmark("qm", (x - 2.2, y - 2.2, z + 1.4), .55, "n_red", 5.0)
    pop_in(qm, fr(sid, 25.6), 1.0, 6)
    vanish(qm, fr(sid, 26.7))
    ring_fly("rg", sid, 27.3, (x, y - 1.1, z - .1), (x, y - .1, z - .1), .25, 7)
    sc = G.img_plane("sc", "scr_pay", h=2.6, loc=(x - 1.5, y - 2.4, z + 1.3), em=1.15)
    pop_in(sc, fr(sid, 27.6), 1.0, 8)
    float_bob(sc, fr(sid, 28.0), n_all(n), .06, 50)
    badge_pop("bd", sid, 27.5, (x + .5, y - 1.6, z + 1.7), .7, 3.0)
    camera(sid, [(25.45, (x - 1.4, y - .6, z + 1.1), -104, 22, 13.0), (27.4, (x - 1.4, y - 1.0, z + 1.3), -96, 20,
                                                                            11.6),
                 (30.96, (x - 1.4, y - 1.2, z + 1.4), -90, 19, 11.2)], lens=24)


def q10(n, A):
    """sejak Oktober, semua transaksi sampai 100 ribu potongannya 0%: kalender 1 OKT 2026 (kiri), struk QRIS
    Rp48.000 'Potongan Rp0' (kanan), angka 0% hijau raksasa menghentak."""
    sid = "Q10"
    neon(rig_c=(0, 0, 3.4), rig_s=1.5)
    cal = G.img_plane("cal", "cal_okt", h=3.3, loc=(-1.6, 0, .9), rot_z=.12, em=1.1)
    pop_in(cal, fr(sid, 31.4), 1.0, 8)
    rc = G.img_plane("rc", "rc_small", h=4.2, loc=(1.5, 0, .5), rot_z=-.12, em=1.1)
    pop_in(rc, fr(sid, 32.4), 1.0, 8)
    lim = sign("lim", "S.D. Rp100 RIBU", (1.35, -.8, 4.95), .34, "hd_blue", em=1.15)
    pop_in(lim, fr(sid, 33.4), 1.0, 7)
    z = D._text("zero", "0%", (0, -1.6, 5.9), 1.9, "hd_green", 2.6, depth=.3)
    slam(z, fr(sid, 34.75), 8.0, 5.9, 6)
    camera(sid, [(30.96, (0, 0, 3.4), -84, 6, 13.8), (33.0, (0, 0, 3.4), -90, 6, 13.2), (35.64, (0, 0, 3.6), -95, 6,
                                                                                         13.0)], lens=24)


def q11(n, A):
    """Jadi kalau kebanyakan gratis, bisnisnya dari mana?: standee QRIS dicap GRATIS; tanda tanya merah raksasa +
    koin berputar mengelilinginya."""
    sid = "Q11"
    neon(rig_c=(0, 0, 3.4), rig_s=1.5)
    V.disc_ped("pd", 1.7, "n_red", (-1.3, .4, 0), h=.5)
    st = Q.standee3d("st", "qstand_big", 4.4, (-1.3, .4, .5))
    pop_in(st, 1, 1.0, 5)
    gr = C.stamp("gr", "GRATIS", .75, "hd_green")
    gr.location = (-1.3, -.4, 4.1)
    gr.rotation_euler.y = -.18
    V.glow(gr, {"hd_green": 2.0})
    stamp_in(gr, fr(sid, 36.9), 1.0, 6)
    qm = V.qmark("qm", (1.85, -.3, 1.4), 1.5, "n_red", 5.5)
    pop_in(qm, fr(sid, 37.8), 1.0, 7)
    pulse(qm, fr(sid, 38.1), n_all(n), .05, 16)
    orb = bpy.data.objects.new("orb", None)
    lp._link(orb)
    orb.location = (1.85, 0, 3.4)
    for k in range(8):
        a = 2 * math.pi * k / 8
        c = P.coin(f"c{k}", (math.cos(a) * 1.9, math.sin(a) * .9, .25 * math.sin(2 * a)), .42)
        c.rotation_euler = (math.pi / 2, 0, a)
        c.parent = orb
    pop_in(orb, fr(sid, 37.9), 1.0, 8)
    key(orb, "rotation_euler", fr(sid, 37.9), (0, 0, 0))
    key(orb, "rotation_euler", n_all(n), (0, 0, 2.4))
    camera(sid, [(35.64, (0, 0, 3.3), -84, 7, 13.6), (37.6, (0, 0, 3.3), -90, 6, 13.0), (39.24, (0, 0, 3.3), -96, 6,
                                                                                          12.8)], lens=24)


# ================================================================== KEJUTAN: MDR
def q12(n, A):
    """MDR baru berlaku di transaksi yang lebih besar, 0,3 sampai 0,7%: struk kecil (MDR 0%) vs struk besar
    Rp500.000 (MDR 0,7%); pelat MDR, lalu pelat 0,3% - 0,7%."""
    sid = "Q12"
    neon(rig_c=(0, 0, 3.4), rig_s=1.5)
    a = G.img_plane("a", "rc_small", h=3.2, loc=(-1.65, 0, .7), rot_z=.12, em=1.05)
    pop_in(a, fr(sid, 39.3), 1.0, 7)
    b = G.img_plane("b", "rc_big", h=4.7, loc=(1.45, 0, .5), rot_z=-.12, em=1.1)
    pop_in(b, fr(sid, 41.6), 1.0, 8)
    md = sign("md", "MDR", (-1.65, -.6, 4.4), .56, "hd_blue", em=1.2)
    pop_in(md, fr(sid, 40.0), 1.0, 7)
    rg = sign("rg", "0,3% - 0,7%", (0, -1.3, 6.0), .58, "hd_red", em=1.25)
    stamp_in(rg, fr(sid, 42.55), 1.0, 6)
    camera(sid, [(39.24, (0, 0, 3.3), -84, 6, 13.6), (41.5, (0, 0, 3.3), -90, 6, 13.2), (44.42, (0, 0, 3.4), -96, 6,
                                                                                          12.9)], lens=24)


def q13(n, A):
    """dibagi ke bank penerbit, bank penerima, lembaga switching, sampai asosiasi: pot MDR emas di tengah, koin
    melompat ke 4 tabung kaca bercahaya berlabel tepat saat namanya disebut."""
    sid = "Q13"
    neon(rig_c=(0, 0, 3.2), rig_s=1.5)
    pot = W.MB("pot")
    pot.cyl(0, 0, 0, .8, .62, "coin_g", n=20, r_top=.72)
    for j in range(4):
        pot.cyl(0, 0, .8 + j * .1, .88 + j * .1, .6 - .1 * j, "coin_g", n=20)
    po = pot.build((0, -.2, 2.35))
    P.metal(po, .3)
    pop_in(po, fr(sid, 44.5), 1.0, 6)
    ms = sign("ms", "MDR", (0, -1.0, 1.55), .36, "hd_gold", "hd_ink", em=1.0, txt_em=.3)
    pop_in(ms, fr(sid, 44.6), 1.0, 6)
    tg = [("PENERBIT", (-1.6, 0, 4.15), 46.09, "hd_blue", "n_blue"), ("PENERIMA", (1.6, 0, 4.15), 46.79, "hd_blue",
                                                                     "n_blue"),
          ("SWITCHING", (-1.6, 0, .55), 47.57, "hd_red", "n_red"), ("ASOSIASI", (1.6, 0, .55), 48.68, "hd_green",
                                                                     "n_green")]
    for k, (lb, (x, y, z), t, col, nk) in enumerate(tg):
        bx = V.pillar(f"bx{k}", 1.3, 1.3, 1.3, nk, .5, 4.0, (x, y, z))
        pop_in(bx, fr(sid, t - .35), 1.0, 6)
        sg = sign(f"sg{k}", lb, (x, y - 1.0, z - .1), .32, col, em=1.2)
        pop_in(sg, fr(sid, t - .3), 1.0, 6)
        for j in range(4):
            c = P.coin(f"c{k}_{j}", (0, 0, 3.2), .3)
            f0 = fr(sid, t - .2 + .08 * j)
            arc_move(c, f0, f0 + 12, (0, -.3, 3.3), (x + .2 * (j % 2) - .1, y - .1, z + .25 + .14 * j), 1.3, "inout")
            key(c, "scale", 1, (.001,) * 3)
            key(c, "scale", f0 - 1, (.001,) * 3)
            key(c, "scale", f0 + 1, (1, 1, 1))
    camera(sid, [(44.42, (0, 0, 2.9), -86, 6, 13.2), (47.0, (0, 0, 2.9), -90, 6, 12.8), (49.61, (0, 0, 2.9), -95, 6,
                                                                                          12.6)], lens=24)


def q14(n, A):
    """Bank Indonesia sendiri nggak ambil sepeser pun: plakat logo BI di atas tabung kaca kosong; koin yang datang
    terpental keluar; pelat Rp0."""
    sid = "Q14"
    neon(rig_c=(0, 0, 3.4), rig_s=1.5)
    lg = P.logo_card("lg", "lg_bi", 1.3, (0, 0, 4.55), 0.0, pad=.3, em=1.1, plate_em=3.2)
    pop_in(lg, fr(sid, 49.65), 1.0, 8)
    bx = V.pillar("bx", 2.4, 2.4, 1.8, "n_blue", .4, 4.0, (0, .2, 1.4))
    pop_in(bx, fr(sid, 49.7), 1.0, 7)
    V.disc_ped("pd", 1.8, "n_blue", (0, .2, 0), h=1.4)
    c = P.coin("c", (0, 0, 0), .55)
    f0 = fr(sid, 50.6)
    arc_move(c, f0, f0 + 10, (-3.4, -.8, 5.8), (-.5, -.9, 3.9), 1.2, "in")
    arc_move(c, f0 + 10, f0 + 22, (-.5, -.9, 3.9), (3.8, -1.2, 6.6), 1.6, "out")
    key(c, "rotation_euler", f0, (0, 0, 0))
    key(c, "rotation_euler", f0 + 22, (0, 6.0, 0))
    r0 = sign("r0", "Rp0", (0, -1.3, 2.2), .95, "hd_gold", "hd_ink", em=1.1, txt_em=.3)
    stamp_in(r0, fr(sid, 51.05), 1.0, 6)
    camera(sid, [(49.61, (0, 0, 3.4), -86, 6, 13.4), (52.34, (0, 0, 3.4), -94, 6, 12.8)], lens=24)


def q15(n, A):
    """Uang yang lebih besar justru datang dari belakang: kamera memutari standee QRIS ke balik panggung — dua tabung
    kaca bercahaya DOMPET DIGITAL & REKENING; koin berjatuhan lalu MENGENDAP di dasar; pelat SALDO MENGENDAP."""
    sid = "Q15"
    neon(rig_c=(0, 1.5, 3.4), rig_s=1.7)
    st = Q.standee3d("st", "qstand_big", 4.0, (0, -1.6, .2))
    pop_in(st, 1, 1.0, 5)
    for k, (lb, x, col, nk) in enumerate((("DOMPET DIGITAL", -1.7, "hd_blue", "n_blue"),
                                          ("REKENING", 1.7, "hd_green", "n_green"))):
        tk = V.pillar(f"tk{k}", 4.0, 2.3, 2.0, nk, .35, 4.5, (x, 3.0, .25))
        pop_in(tk, fr(sid, 53.4 + .2 * k), 1.0, 7)
        V.disc_ped(f"dp{k}", 1.45, nk, (x, 3.0, 0), h=.25)
        sg = sign(f"sg{k}", lb, (x, 4.35, 4.7), .34, col, em=1.2, rot_z=math.pi)
        pop_in(sg, fr(sid, 56.66 if k == 0 else 57.75), 1.0, 7)
        rnd = random.Random(k + 4)
        for j in range(21):
            c = P.coin(f"c{k}_{j}", (0, 0, 0), .34)
            f0 = fr(sid, 55.1 + .08 * j + .15 * k)
            zz = .45 + .11 * (j // 3)
            p0 = (x + rnd.uniform(-.6, .6), 3.0 + rnd.uniform(-.5, .5), 6.4)
            p1 = (x + rnd.uniform(-.7, .7), 3.0 + rnd.uniform(-.55, .55), zz)
            key(c, "scale", 1, (.001,) * 3)
            key(c, "scale", f0 - 1, (.001,) * 3)
            key(c, "scale", f0, (1, 1, 1))
            anim(c, "location", f0, f0 + 14, p0, p1, "in")
            key(c, "rotation_euler", f0, (rnd.uniform(1, 3), rnd.uniform(0, 2), 0))
            key(c, "rotation_euler", f0 + 14, (math.pi / 2, 0, rnd.uniform(0, 3)))
    ph = G.img_plane("phs", "scr_saldo", h=2.4, loc=(-1.7, 4.15, 1.4), rot_z=math.pi, em=1.1)
    pop_in(ph, fr(sid, 56.7), 1.0, 7)
    sm = sign("sm", "SALDO MENGENDAP", (0, 4.6, 6.05), .44, "hd_gold", "hd_ink", em=1.0, txt_em=.3, rot_z=math.pi)
    pop_in(sm, fr(sid, 56.0), 1.0, 7)
    camera(sid, [(52.34, (0, .5, 3.0), -90, 8, 14.0), (53.4, (0, .8, 3.0), -40, 14, 14.5), (54.5, (0, 1.8, 3.4), 40, 10,
                                                                                          14.5),
                 (55.6, (0, 2.6, 3.2), 84, 7, 13.4), (58.95, (0, 2.8, 3.2), 94, 7, 13.0)], lens=24)


def q16(n, A):
    """sampai data transaksi yang bisa dipakai untuk menawarkan pinjaman: 3 HP (kiri) memancarkan kubus data ke
    server DATA, lalu HP besar 'Penawaran khusus: limit pinjaman Rp5.000.000' muncul (kanan)."""
    sid = "Q16"
    neon(rig_c=(0, 0, 3.4), rig_s=1.5)
    srv = W.MB("srv")
    L.rbox(srv, -.8, -.7, 0, .8, .7, 3.6, "q_navy", c=.1)
    for z in range(5):
        srv.box(-.66, -.72, .4 + z * .62, .66, -.7, .6 + z * .62, "q_cyan")
    so = srv.build((-.55, .4, .3))
    V.glow(so, {"q_cyan": 3.0})
    pop_in(so, fr(sid, 59.0), 1.0, 7)
    dt = sign("dt", "DATA", (-.55, -.5, 4.3), .44, "hd_blue", em=1.2)
    pop_in(dt, fr(sid, 59.2), 1.0, 6)
    rnd = random.Random(2)
    for k, z in enumerate((.5, 2.3, 4.1)):
        ph = F.article_phone(f"sp{k}", "scr_pay" if k != 1 else "scr_saldo", 1.65, (-2.45, -.3, z), .35)
        pop_in(ph["root"], fr(sid, 59.0 + .1 * k), 1.0, 6)
        for j in range(5):
            cb = W.MB(f"cb{k}_{j}")
            cb.box(-.13, -.13, -.13, .13, .13, .13, "q_cyan")
            co = cb.build((0, 0, 0))
            V.glow(co, {"q_cyan": 4.0})
            f0 = fr(sid, 59.4 + .22 * j + .07 * k)
            key(co, "scale", 1, (.001,) * 3)
            key(co, "scale", f0 - 1, (.001,) * 3)
            key(co, "scale", f0, (1, 1, 1))
            anim(co, "location", f0, f0 + 12, (-2.0, -.6, z + .85), (-1.0, -.3, 1.0 + rnd.uniform(.3, 2.6)), "inout")
            key(co, "scale", f0 + 11, (1, 1, 1))
            key(co, "scale", f0 + 13, (.001,) * 3)
    lo = F.article_phone("lo", "scr_loan", 4.6, (1.75, -.5, .6), -.2)
    pop_in(lo["root"], fr(sid, 61.65), 1.0, 9)
    float_bob(lo["root"], fr(sid, 62.0), n_all(n), .06, 55)
    pj = sign("pj", "PINJAMAN", (1.6, -1.1, 5.85), .42, "hd_gold", "hd_ink", em=1.0, txt_em=.3)
    pop_in(pj, fr(sid, 62.25), 1.0, 7)
    camera(sid, [(58.95, (0, 0, 3.3), -84, 6, 13.6), (61.0, (0, 0, 3.3), -90, 6, 13.0), (63.55, (0, 0, 3.3), -96, 6,
                                                                                          12.8)], lens=24)


def q17(n, A):
    """Dalam bisnis, ini namanya loss leader: pelat LOSS LEADER menghentak; gerbang 'MURAH' di depan kubah kaca
    EKOSISTEM; orang berjalan masuk lewat gerbang ke dalam kubah yang dikelilingi ikon SALDO / DATA / PINJAMAN."""
    sid = "Q17"
    neon(rig_c=(0, 1, 3.4), rig_s=1.7)
    ll = sign("ll", "LOSS LEADER", (0, -1.0, 6.6), .7, "hd_red", em=1.3)
    stamp_in(ll, fr(sid, 64.95), 1.0, 6)
    gate = W.MB("gate")
    for x in (-1.5, 1.5):
        L.rbox(gate, x - .25, -.25, 0, x + .25, .25, 3.0, "q_red", c=.08)
    L.rbox(gate, -1.8, -.3, 3.0, 1.8, .3, 3.8, "q_red", c=.1)
    go = gate.build((0, -1.0, 0))
    V.glow(go, {"q_red": 1.1})
    pop_in(go, fr(sid, 66.0), 1.0, 8)
    mr = sign("mr", "MURAH", (0, -1.35, 3.12), .32, "hd_green", em=1.25)
    pop_in(mr, fr(sid, 67.05), 1.0, 6)
    dome = W.MB("dome")
    dome.sphere(0, 0, 0, 2.7, "q_glass", sz=2.0)
    do = dome.build((0, 3.6, 0))
    pop_in(do, fr(sid, 66.2), 1.0, 8)
    V.disc_ped("dp", 2.9, "n_cyan", (0, 3.6, -.25), h=.28)
    for k, (zz, rr) in enumerate(((.9, 2.41), (1.55, 1.68))):
        rg = V.ring_obj(f"dr{k}", (0, 3.6, zz), rr, .06, "n_cyan", 4.0, flat=True)
        pop_in(rg, fr(sid, 66.3 + .1 * k), 1.0, 7)
    for k in range(4):
        a = math.pi * k / 4
        arc = W.MB(f"da{k}")
        pts = [(2.7 * math.cos(u) , 2.0 * math.sin(u)) for u in [i * math.pi / 16 for i in range(17)]]
        for (r0, z0), (r1, z1) in zip(pts[:-1], pts[1:]):
            for sgn in (1,):
                xa, ya, xb, yb = r0 * math.cos(a) * sgn, r0 * math.sin(a) * sgn, r1 * math.cos(a) * sgn, r1 * math.sin(a) * sgn
                arc.box(min(xa, xb) - .04, min(ya, yb) - .04, min(z0, z1), max(xa, xb) + .04, max(ya, yb) + .04,
                        max(z0, z1) + .04, "n_cyan")
        ao = arc.build((0, 3.6, 0))
        V.glow(ao, {"n_cyan": 3.0})
        pop_in(ao, fr(sid, 66.4 + .08 * k), 1.0, 7)
    es = sign("es", "EKOSISTEM", (0, 1.0, 4.6), .4, "hd_blue", em=1.2)
    pop_in(es, fr(sid, 69.1), 1.0, 7)
    orb = bpy.data.objects.new("orb", None)
    lp._link(orb)
    orb.location = (0, 3.6, 2.4)
    for k, (lb, col) in enumerate((("SALDO", "hd_gold"), ("DATA", "hd_blue"), ("PINJAMAN", "hd_green"))):
        a = 2 * math.pi * k / 3 - math.pi / 2
        sg = sign(f"ic{k}", lb, (math.cos(a) * 3.2, math.sin(a) * 1.6, .3 * k), .28, col,
                  "hd_ink" if col == "hd_gold" else "hd_white", em=1.1, txt_em=.3 if col == "hd_gold" else 2.6)
        sg.parent = orb
    pop_in(orb, fr(sid, 68.9), 1.0, 8)
    key(orb, "rotation_euler", fr(sid, 68.9), (0, 0, 0))
    key(orb, "rotation_euler", n_all(n), (0, 0, .9))
    looks = ["mahasiswa", "hijab", "cowok", "cewek", "bapak", "hijab2", "staf", "pekerja"]
    for k in range(8):
        x0 = -1.0 + .65 * (k % 4) + (.3 if k >= 4 else 0)
        p = L.character(f"pp{k}", looks[k], (x0, -4.4 - .9 * (k // 4), 0), math.pi, s=.8)
        L.walk_to(p, [(x0, -4.4 - .9 * (k // 4)), (x0 * .5, -1.0), (x0 * .4, 3.2)], fr(sid, 67.3 + .22 * k), speed=2.2)
    camera(sid, [(63.55, (0, 0, 4.4), -90, 6, 14.0), (66.0, (0, .3, 3.2), -88, 18, 14.6), (68.2, (0, .6, 2.6), -94,
                                                                                         26, 15.0),
                 (70.77, (0, .8, 2.6), -100, 28, 15.0)], lens=24)


# ================================================================== KAIL: protes Amerika
def q18(n, A):
    """Dan ini alasan Amerika sempat protes: kartu bendera AS di tengah; HP berita CNN Indonesia & CNBC Indonesia
    (2025) menyembul kiri-kanan; pelat PROTES."""
    sid = "Q18"
    neon(rig_c=(0, 0, 3.4), rig_s=1.5)
    us = P.photo("us", "flag_us", 1.3, (0, .4, 4.75), 0.0, em=1.1, border=.09)
    pop_in(us, fr(sid, 71.85), 1.0, 7)
    for k, (img, x, rz) in enumerate((("art_cnn", -1.65, .16), ("art_cnbc", 1.65, -.16))):
        ph = phone(f"ph{k}", img, 4.8, (x, -.3, .45), rz, sid, 70.85 + .2 * k, n, span=.28, t_scroll=71.8)
        float_bob(ph["root"], fr(sid, 71.2), n_all(n), .06, 60, k)
    pr = sign("pr", "PROTES", (0, -1.3, 3.95), .42, "hd_red", em=1.25)
    stamp_in(pr, fr(sid, 72.8), 1.0, 6)
    camera(sid, [(70.77, (0, 0, 3.3), -86, 6, 13.4), (73.44, (0, 0, 3.3), -94, 6, 12.8)], lens=24)


def q19(n, A):
    """Pembayaran lewat jaringan kartu bisa kena biaya 1 sampai 3%: kartu kredit terbang masuk; tumpukan uang
    pedagang dipotong laser — sepotong ikat uang terlempar ke pelat BIAYA 1-3%."""
    sid = "Q19"
    neon(rig_c=(0, 0, 3.4), rig_s=1.5)
    cd = Q.card3d("cd", "card", 3.2, (0, 0, 0), (0, 0, 0))
    arc_move(cd, fr(sid, 73.5), fr(sid, 74.4), (-5.5, -1.0, 6.2), (-1.3, -.6, 5.0), 1.0, "out")
    key(cd, "rotation_euler", fr(sid, 73.5), (0, .5, -.4))
    key(cd, "rotation_euler", fr(sid, 74.4), (0, -.12, .12))
    V.disc_ped("pd", 1.6, "n_gold", (1.5, 0, 0), h=.5)
    ob, h = R.money_stack("ms", 12, (1.5, 0, .5), "money_red", 2, 1, .75)
    pop_in(ob, fr(sid, 73.6), 1.0, 7)
    cut, _ = R.money_stack("cut", 2, (0, 0, 0), "money_red", 2, 1, .75)
    f0 = fr(sid, 76.0)
    key(cut, "location", 1, (1.5, 0, .5 + h))
    key(cut, "location", f0, (1.5, 0, .5 + h))
    arc_move(cut, f0, f0 + 14, (1.5, 0, .5 + h), (-1.5, -.6, 1.2), 2.2, "inout")
    key(cut, "scale", 1, (.001,) * 3)
    key(cut, "scale", fr(sid, 73.6), (.001,) * 3)
    key(cut, "scale", fr(sid, 73.6) + 7, (1, 1, 1))
    lz = W.MB("lz")
    lz.box(-1.4, -.05, -.025, 1.4, .05, .025, "n_red")
    lo = lz.build((1.5, -1.0, .5 + h - .05))
    V.glow(lo, {"n_red": 8.0})
    key(lo, "scale", 1, (.001,) * 3)
    key(lo, "scale", f0 - 4, (.001,) * 3)
    key(lo, "scale", f0 - 1, (1, 1, 1))
    key(lo, "scale", f0 + 2, (.001,) * 3)
    bi = sign("bi", "BIAYA 1-3%", (-1.45, -1.3, 2.75), .46, "hd_red", em=1.25)
    stamp_in(bi, fr(sid, 77.3), 1.0, 6)
    camera(sid, [(73.44, (0, 0, 3.3), -84, 6, 13.6), (75.8, (0, 0, 3.3), -90, 6, 13.0), (77.88, (0, 0, 3.3), -95, 6,
                                                                                          12.8)], lens=24)


def q20(n, A):
    """ditambah mesin EDC 3 sampai 5 juta: mesin EDC raksasa menghentak, kartu masuk ke slot; label harga
    Rp3-5 JUTA."""
    sid = "Q20"
    neon(rig_c=(0, 0, 3.4), rig_s=1.5)
    V.disc_ped("pd", 1.7, "n_blue", (-.9, 0, 0), h=.5)
    ed = Q.edc("ed", (-.9, 0, .5), 1.5)
    slam(ed, fr(sid, 78.4), 6.0, .5, 7)
    cd = Q.card3d("cd", "card", 2.0, (0, 0, 0), (0, 0, 0))
    key(cd, "location", 1, (-.9, -.1, 7.0))
    key(cd, "location", fr(sid, 78.9), (-.9, -.1, 7.0))
    anim(cd, "location", fr(sid, 78.9), fr(sid, 79.5), (-.9, -.1, 7.0), (-.9, -.1, 5.4), "in")
    key(cd, "rotation_euler", 1, (math.pi / 2, 0, 0))
    key(cd, "scale", 1, (.001,) * 3)
    key(cd, "scale", fr(sid, 78.8), (.001,) * 3)
    key(cd, "scale", fr(sid, 78.9), (1, 1, 1))
    tag = sign("tag", "Rp3-5 JUTA", (1.55, -1.0, 2.6), .44, "hd_gold", "hd_ink", em=1.0, txt_em=.3, rot_z=-.1)
    stamp_in(tag, fr(sid, 80.2), 1.0, 6)
    camera(sid, [(77.88, (0, 0, 3.4), -82, 8, 13.8), (79.4, (0, 0, 3.4), -90, 6, 13.2), (80.94, (0, 0, 3.4), -96, 6,
                                                                                          12.8)], lens=24)


def q21(n, A):
    """sementara pedagang QRIS cukup tempel stiker: close-up gerobak bakso — stiker QRIS raksasa terbang lalu
    menempel di gerobak (tanpa mesin); lencana centang."""
    sid = "Q21"
    info = kota(n)
    s = [s for s in info["shops"] if s["kind"] == "bakso" and s["facing"] < 0][0]
    cx = s["cx"]
    y0 = Q.ROW_N
    gx, gy, gz = cx - 1.6, y0 - 1.95, G0 + 1.0
    stk = G.img_plane("stk", "qstick1", h=1.2, loc=(0, 0, 0), em=.95, center=True)
    f0 = fr(sid, 83.1)
    key(stk, "location", 1, (gx + 2.4, gy - 6.0, gz + 3.6))
    key(stk, "location", fr(sid, 82.3), (gx + 2.4, gy - 6.0, gz + 3.6))
    anim(stk, "location", fr(sid, 82.3), f0, (gx + 2.4, gy - 6.0, gz + 3.6), (gx + .45, gy - .03, gz + .2), "in")
    key(stk, "rotation_euler", fr(sid, 82.3), (.4, .6, .8))
    key(stk, "rotation_euler", f0, (0, 0, 0))
    key(stk, "scale", 1, (.001,) * 3)
    key(stk, "scale", fr(sid, 82.2), (.001,) * 3)
    key(stk, "scale", fr(sid, 82.3), (1.6, 1.6, 1.6))
    anim(stk, "scale", f0, f0 + 4, (1.15, 1.15, 1.15), (.7, .7, .7), "out")
    badge_pop("bd", sid, 83.6, (gx + 1.4, gy - .6, gz + 1.7), .7, 2.0)
    camera(sid, [(80.94, (gx + .8, gy, gz + 1.0), -76, 18, 13.0), (82.6, (gx + .5, gy, gz + .8), -86, 15, 9.8),
                 (84.43, (gx + .5, gy, gz + .8), -92, 14, 9.0)], lens=24)


def q22(n, A):
    """Kalau transaksi semester pertama lewat kartu, biayanya 6 sampai 18 triliun dalam 6 bulan: menara uang
    Rp600,7 T (kiri); dua kolom biaya merah tumbuh: Rp6 T (1%) & Rp18 T (3%); pelat 6 BULAN."""
    sid = "Q22"
    neon(rig_c=(0, 0, 3.4), rig_s=1.6)
    V.disc_ped("pd", 1.6, "n_gold", (-1.65, 0, 0), h=.4)
    tw = W.MB("tw")
    for j in range(12):
        tw.box(-1.0, -.6, .4 + j * .42, 1.0, .6, .4 + j * .42 + .38, "money_red")
        tw.box(-1.02, -.62, .4 + j * .42 + .14, 1.02, .62, .4 + j * .42 + .24, "money_band")
    to = tw.build((-1.65, 0, 0))
    key(to, "scale", 1, (1, 1, .001))
    key(to, "scale", fr(sid, 84.5), (1, 1, .001))
    anim(to, "scale", fr(sid, 84.5), fr(sid, 85.6), (1, 1, .001), (1, 1, 1), "out")
    sx = sign("sx", "Rp600,7 T", (-1.65, -1.0, 5.75), .42, "hd_gold", "hd_ink", em=1.0, txt_em=.3)
    pop_in(sx, fr(sid, 85.2), 1.0, 7)
    sm = sign("sm", "SEMESTER I", (-1.65, -1.15, .5), .3, "hd_navy", em=1.0)
    pop_in(sm, fr(sid, 85.3), 1.0, 6)
    cd = Q.card3d("cd", "card", 1.7, (0, 0, 0), (0, 0, 0))
    arc_move(cd, fr(sid, 86.2), fr(sid, 86.9), (-6, -1.5, 7.0), (-1.65, -1.0, 6.7), 1.0, "out")
    key(cd, "rotation_euler", fr(sid, 86.2), (0, .6, -.5))
    key(cd, "rotation_euler", fr(sid, 86.9), (0, -.1, .1))
    vanish(cd, fr(sid, 87.6), 6)
    for k, (x, hh, lb, pc, t) in enumerate(((.85, 1.2, "Rp6 T", "1%", 87.78), (2.35, 4.0, "Rp18 T", "3%", 88.76))):
        col = W.MB(f"fc{k}")
        L.rbox(col, -.6, -.6, 0, .6, .6, hh, "hd_red", c=.06)
        co = col.build((x, 0, .1))
        V.glow(co, {"hd_red": 1.2})
        f0 = fr(sid, t)
        key(co, "scale", 1, (1, 1, .001))
        key(co, "scale", f0, (1, 1, .001))
        anim(co, "scale", f0, f0 + 12, (1, 1, .001), (1, 1, 1), "out")
        sg = sign(f"fs{k}", lb, (x, -.85, hh + .4), .34, "hd_red", em=1.25)
        pop_in(sg, f0 + 10, 1.0, 6)
        pt = sign(f"fp{k}", pc, (x, -.85, .25), .3, "hd_navy", em=1.0)
        pop_in(pt, f0 + 4, 1.0, 6)
    bl = sign("bl", "6 BULAN", (1.6, -1.3, 6.15), .36, "hd_blue", em=1.2)
    pop_in(bl, fr(sid, 89.8), 1.0, 7)
    camera(sid, [(84.43, (0, 0, 3.2), -84, 7, 13.8), (87.5, (0, 0, 3.2), -90, 6, 13.2), (91.13, (0, 0, 3.2), -96, 6,
                                                                                          12.9)], lens=24)


# ================================================================== CTA
def q23(n, A):
    """Kamu lebih sering bayar pakai QRIS atau cash? Dua tombol: QRIS (merah) & CASH (hijau, tumpukan uang)."""
    sid = "Q23"
    neon(rig_c=(0, 0, 2.5), rig_s=1.5)
    for k, (body, x, col, t) in enumerate((("QRIS", -1.95, "hd_red", 92.86), ("CASH", 1.95, "hd_green", 93.6))):
        bt = D.button(f"bt{k}", body, (x, 0, 0), col, .64)
        pop_in(bt, fr(sid, 91.2 + .15 * k), 1.0, 8)
        f0 = fr(sid, t)
        key(bt, "scale", f0, (1, 1, 1))
        key(bt, "scale", f0 + 3, (1.06, 1.06, .7))
        key(bt, "scale", f0 + 8, (1, 1, 1))
    ms, h = R.money_stack("ms", 3, (1.95, 0, .8), "money_red", 2, 1, .5)
    pop_in(ms, fr(sid, 91.7), 1.0, 7)
    camera(sid, [(91.13, (0, 0, 1.6), -84, 12, 11.8), (94.92, (0, 0, 1.6), -95, 11, 11.0)], lens=24)


def q24(n, A):
    """Terus follow... video berikutnya kita bedah dompet digital yang bagi-bagi cashback: kamera dari billboard QRIS
    mundur tinggi sampai seluruh kota terlihat; HP dompet digital raksasa melayang di atas kota menghujani koin."""
    sid = "Q24"
    info = kota(n)
    cx, cy, cz = info["bb"]["center"]
    ph = G.img_plane("ph", "scr_saldo", h=34.0, loc=(0, -20, 52), em=1.15, center=True)
    key(ph, "scale", 1, (.001,) * 3)
    key(ph, "scale", fr(sid, 97.4), (.001,) * 3)
    anim(ph, "scale", fr(sid, 97.4), fr(sid, 98.2), (.001,) * 3, (1, 1, 1), "out")
    rnd = random.Random(9)
    for k in range(36):
        c = P.coin(f"c{k}", (0, 0, 0), 2.2)
        f0 = fr(sid, 98.6 + .06 * k)
        x0 = rnd.uniform(-14, 14)
        p0 = (x0, -21.5, 38 + rnd.uniform(-3, 3))
        p1 = (x0 * 3.2 + rnd.uniform(-20, 20), -30 + rnd.uniform(-30, 30), G0 + 1.0)
        key(c, "scale", 1, (.001,) * 3)
        key(c, "scale", f0 - 1, (.001,) * 3)
        key(c, "scale", f0, (1, 1, 1))
        anim(c, "location", f0, f0 + 40, p0, p1, "in")
        c.rotation_euler = (rnd.uniform(0, 3), rnd.uniform(0, 3), 0)
        key(c, "rotation_euler", f0 + 40, (rnd.uniform(3, 8), rnd.uniform(3, 8), 0))
    camera(sid, [(94.92, (cx, cy, cz), -92, 6, 36), (96.8, (cx - 10, cy - 20, 16.0), -100, 18, 90),
                 (99.0, (0, -14, 20.0), -104, 26, 190), (102.4, (0, -12, 24.0), -108, 32, 250)], lens=24)
    A["BB"] = (info["bb"]["lg"], (0, 0, 3.0))


SCENES = {f"Q{i:02d}": globals()[f"q{i:02d}"] for i in range(1, 25)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
