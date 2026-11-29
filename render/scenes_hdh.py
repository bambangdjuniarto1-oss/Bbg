"""Adegan "Bedah Bisnis: Hadiah juara Persib Rp10,5 miliar belum dibayar" (lanjutan seri Persib).
Dua dunia: kota BANDUNG diorama yang DIPERLUAS (pawai juara di Jl. Asia Afrika, Kantor I.League, Menara BRI,
GBLA, Bursa Efek) + panggung edukasi bisnis berpalet tegas biru Persib / emas / putih (papan pelat solid, huruf
putih tebal). Dokumentasi juara 2025/26 (foto berita), daftar headline berita tunggakan I.League, foto Ferry Paulus
(grafis klarifikasi resmi I.League), kutipan pernyataan soal BRI, mockup jersey 2026/27.

  PSB_TEX=DIR python3 render/scenes_hdh.py -- --scene H01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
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
import world_nkh as N  # noqa: E402
import world_brd as BR  # noqa: E402
import world_bdg as B  # noqa: E402
import world_hdh as D  # noqa: E402
import scenes_nkh as K  # noqa: E402
import scenes_ojl as SO  # noqa: E402
import scenes_vap as SV  # noqa: E402
from scenes_nkh import TAIL, anim, arc_move, key, pop_in, pop_out  # noqa: E402

TIMELINE = [("H01", 0.00), ("H02", 2.65), ("H03", 7.08), ("H04", 12.37), ("H05", 15.09), ("H06", 17.73),
            ("H07", 19.32), ("H08", 21.95), ("H09", 24.15), ("H10", 29.91), ("H11", 33.28), ("H12", 36.70),
            ("H13", 40.43), ("H14", 46.15), ("H15", 49.38), ("H16", 53.88), ("H17", 59.34), ("H18", 64.29),
            ("H19", 67.94), ("H20", 70.37)]
END_T = 77.6
CITY = {"H03", "H04", "H07", "H18", "H20"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
G0 = B.G0
phone, float_bob, coin_arc = SO.phone, SO.float_bob, SO.coin_arc
JR = [f"jr{k:02d}" for k in range(1, 13)]          # foto dokumentasi juara 2025/26


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def kota(n, parade=True, jump=True):
    info = D.city_hdh(n + TAIL, parade)
    if jump:
        P.crowd_jump(info["gbla"]["fans"], 1, n_all(n), .12, 13)
    return info


def neon(**kw):
    kw.setdefault("grid", "hd_grid")
    kw.setdefault("em", 1.3)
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


def face(x, y, cam_y=-16.0):
    """rot_z supaya kartu di (x, y) menghadap kamera di (0, cam_y)."""
    return -math.atan2(x, y - cam_y)


def pulse(ob, f0, f1, amp=.06, period=24):
    s0 = ob.scale.x
    for f in range(f0, f1 + 1, 3):
        v = s0 * (1 + amp * math.sin(2 * math.pi * (f - f0) / period))
        key(ob, "scale", f, (v, v, v))


def show_between(ob, fa, fb):
    """terlihat hanya pada frame [fa, fb) (fb > n = tetap terlihat sampai akhir)."""
    for o in [ob] + list(ob.children_recursive):
        o.hide_render = fa > 1
        o.keyframe_insert("hide_render", frame=1)
        o.hide_render = False
        o.keyframe_insert("hide_render", frame=max(1, fa))
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=max(fa + 1, fb))


def stamp_in(ob, f, s=1.0, dur=6):
    """cap menghentak: besar -> pas, sedikit miring."""
    key(ob, "scale", 1, (.001,) * 3)
    key(ob, "scale", f - 1, (.001,) * 3)
    key(ob, "scale", f, (2.4 * s,) * 3)
    anim(ob, "scale", f, f + dur, (2.4 * s,) * 3, (s, s, s), "in")


# ================================================================== KORBAN
def h01(n, A):
    """Rp10,5 miliar: trofi emas raksasa di panggung, konfeti jatuh, 8 foto dokumentasi juara 2025/26
    bermunculan dua baris di belakangnya."""
    sid = "H01"
    neon(rig_c=(0, 0, 4), rig_s=1.6)
    V.disc_ped("pd", 2.0, "n_gold", (0, 0, 0))
    tr = P.trophy("tr", 2.0, (0, 0, .5))
    pop_in(tr, 1, 1.0, 8)
    pulse(tr, 9, n_all(n), .03, 30)
    for k in range(8):
        row, col = k // 4, k % 4
        x = -3.45 + col * 2.3
        y = 2.6 + .1 * x * x
        z = 4.3 + row * 2.05
        ph = P.photo(f"ph{k}", JR[k], 1.55, (x, y, z), face(x, y, -17), em=1.05, border=.09)
        pop_in(ph, 2 + 3 * k, 1.0, 8)
        float_bob(ph, 2 + 3 * k, n_all(n), .1, 64, k)
    D.confetti("cf", 70, (-5, -3, 5, 4), .5, 10, n_all(n), 3)
    camera(sid, [(0.0, (0, 0, 4.4), -80, 6, 17), (1.4, (0, 0, 4.3), -88, 6, 15.5), (2.65, (0, 0, 4.3), -96, 6, 14.8)],
           lens=24)


def h02(n, A):
    """...hadiah juara yang udah lebih dari 180 hari belum juga dibayar: umpan berita (6 headline media) turun satu
    per satu seperti linimasa; cap merah BELUM DIBAYAR menghentak di atasnya."""
    sid = "H02"
    neon(rig_c=(0, 0, 4), rig_s=1.5)
    w = 5.6
    hh = w * 370 / 1200
    pitch = hh + .28
    z_top = 6.35
    times = [2.70, 3.30, 3.90, 4.55, 5.20, 5.85]
    cards = []
    for k, t in enumerate(times):
        c = G.img_plane(f"nw{k}", f"news{k + 1:02d}", w=w, loc=(0, -.3, z_top), em=1.0)
        cards.append((c, t))
    for k, (c, t) in enumerate(cards):
        f0 = fr(sid, t)
        key(c, "scale", 1, (.001,) * 3)
        key(c, "scale", f0 - 1, (.001,) * 3)
        anim(c, "scale", f0, f0 + 6, (.6, .6, .6), (1, 1, 1), "out")
        key(c, "location", 1, (0, -.3, z_top + 1.2))
        key(c, "location", f0 - 1, (0, -.3, z_top + 1.2))
        anim(c, "location", f0, f0 + 6, (0, -.3, z_top + 1.2), (0, -.3, z_top), "out")
        z = z_top
        later = [tt for (_, tt) in cards[k + 1:]]
        for j, tt in enumerate(later):
            g0 = fr(sid, tt)
            z_new = z_top - pitch * (j + 1)
            anim(c, "location", g0, g0 + 6, (0, -.3, z), (0, -.3, z_new), "inout")
            if j + 1 == 2:                                   # slot ke-3: mengecil & hilang (zona subtitle)
                anim(c, "scale", g0, g0 + 6, (1, 1, 1), (.001, .001, .001), "in")
                break
            z = z_new
    camera(sid, [(2.65, (0, 0, 5.2), -88, 4, 15.5), (5.0, (0, 0, 5.1), -92, 4, 15.0), (7.08, (0, 0, 5.0), -96, 5, 14.6)],
           lens=24)


def h03(n, A):
    """padahal kamu, bobotoh, bayar Persib lebih besar dari 16 sponsornya digabung: pawai juara di Jl. Asia Afrika —
    bus atap terbuka CHAMPIONS membawa trofi melintasi deret papan 16 sponsor, bobotoh memadati trotoar, konfeti.
    Kamera di sumbu jalan (tidak menembus gedung)."""
    sid = "H03"
    info = kota(n)
    bus = info["bus"]["root"]
    x0, x1 = 4.0, 20.0
    key(bus, "location", 1, (x0, D.PARADE_Y, G0))
    key(bus, "location", n_all(n), (x1 + 3.0 * TAIL / 30, D.PARADE_Y, G0))
    b0, b1 = B.BLV[0]
    for k, (yy0, yy1) in enumerate(((b0 - 2.3, b0 - .2), (b1 + .2, b1 + 2.3))):
        B.crowd_patch(f"cr{k}", -10, yy0, 64, yy1, 300, 7 + k, G0 + .12, .62)
    D.confetti("cf", 80, (2, -3, 34, 5), G0 + 1, G0 + 12, n_all(n), 4)
    P.flares("fl", 24, (0, b0 - 2.2, 44, b0 - 1.0), G0 + 1.2, 5)
    camera(sid, [(7.08, (6.0, 1.0, 3.2), 196, 22, 24), (9.7, (11.0, 1.0, 3.2), 186, 20, 21),
                 (12.37, (17.0, 1.0, 3.2), 172, 19, 19)], lens=24)
    A["BUS"] = (bus, (0, 0, 7.6))


def h04(n, A):
    """Alasan operator liga, I.League: kamera melaju di plaza utara menuju Kantor I.League (logo di fasad); kartu foto
    Ferry Paulus (Direktur Utama I.League, dari grafis klarifikasi resmi) melayang di depan gedung."""
    sid = "H04"
    info = kota(n, parade=False)
    cx, cy = D.ILG_C
    fe = P.photo("fe", "ferry", 6.4, (cx + 3.6, cy - 12.0, G0 + 9.4), -.08, em=1.05, border=.16)
    pop_in(fe, fr(sid, 12.9), 1.0, 9)
    float_bob(fe, fr(sid, 12.9), n_all(n), .15, 70)
    camera(sid, [(12.37, (cx + .5, cy - 9, 12.0), -84, 16, 40), (13.8, (cx + .5, cy - 9, 12.8), -90, 9, 27),
                 (15.09, (cx + .6, cy - 9, 13.0), -93, 6, 23)], lens=24)
    A["FE"] = (fe, (0, 0, 7.4))


def h05(n, A):
    """ada sponsor yang belum menyetor dana hadiah: kartu SPONSOR ? di kiri tersambung pipa ke kotak kaca DANA HADIAH
    (logo I.League) yang kosong; koin berhenti mengalir, silang merah di pipa."""
    sid = "H05"
    neon(rig_c=(0, 0, 3.5), rig_s=1.5)
    mc = D.mystery_card("mc", (-2.35, 0, 1.6), .7)
    pop_in(mc, fr(sid, 15.12), 1.0, 8)
    box = V.pillar("bx", 2.8, 2.0, 2.0, "n_cyan", .7, 4.0, (2.3, .3, 1.0))
    pop_in(box, fr(sid, 15.2), 1.0, 8)
    lg = P.logo_card("lg", "lg_ileague", 1.4, (2.3, -1.0, 4.0), 0.0, pad=.2, em=1.1, plate_em=3.2)
    pop_in(lg, fr(sid, 15.4), 1.0, 8)
    pp = D.pipe("pp", (-1.05, -.2, 3.1), (1.3, -.2, 3.1), .22)
    pop_in(pp, fr(sid, 15.3), 1.0, 6)
    sg = sign("sg", "DANA HADIAH", (2.25, -1.4, .15), .3, "hd_gold", "hd_ink", em=1.0, txt_em=.3)
    pop_in(sg, fr(sid, 15.5), 1.0, 7)
    for k in range(3):
        c = P.coin(f"cn{k}", (-.8, -.2, 3.1), .38)
        c.rotation_euler = (0, math.pi / 2, 0)
        f0 = fr(sid, 15.5 + .18 * k)
        key(c, "location", f0, (-.9, -.2, 3.1))
        key(c, "location", f0 + 14, (.4, -.2, 3.1))
        key(c, "scale", 1, (.001,) * 3)
        key(c, "scale", f0, (.001,) * 3)
        key(c, "scale", f0 + 2, (1, 1, 1))
        key(c, "scale", f0 + 13, (1, 1, 1))
        key(c, "scale", f0 + 15, (.001,) * 3)
    x = B.cross_x("x", (.1, -.75, 3.15), .75)
    pop_in(x, fr(sid, 16.6), 1.0, 6)
    bs = sign("bs", "BELUM SETOR", (0, -1.1, 6.1), .48, "hd_red", em=1.2)
    pop_in(bs, fr(sid, 16.75), 1.0, 7)
    camera(sid, [(15.09, (0, 0, 3.8), -84, 6, 16.5), (16.4, (0, 0, 3.8), -90, 6, 16), (17.73, (0, 0, 3.8), -95, 6, 15.6)],
           lens=24)


def h06(n, A):
    """dan mereka udah kirim somasi: amplop surat somasi terbang dari plakat I.League ke kartu SPONSOR ?; cap merah
    SOMASI menghentak."""
    sid = "H06"
    neon(rig_c=(0, 0, 3.5), rig_s=1.4)
    lg = P.logo_card("lg", "lg_ileague", 1.7, (2.3, 0, 1.8), -.12, pad=.22, em=1.1, plate_em=3.2)
    mc = D.mystery_card("mc", (-2.3, 0, 1.3), .72)
    mc.rotation_euler.z = .12
    pop_in(lg, 1, 1.0, 4)
    pop_in(mc, 1, 1.0, 4)
    ev = N.envelope("ev", (0, 0, 0), 2.0, upright=True)
    arc_move(ev, fr(sid, 17.8), fr(sid, 18.55), (2.1, -1.2, 3.6), (-1.2, -1.6, 4.0), 1.5, "inout")
    key(ev, "rotation_euler", fr(sid, 17.8), (0, 0, .3))
    key(ev, "rotation_euler", fr(sid, 18.55), (0, -.1, -.08))
    pop_in(ev, fr(sid, 17.78), 1.0, 4)
    st = C.stamp("st", "SOMASI", .62, "n_red")
    V.glow(st, {"n_red": 3.0})
    for ch in st.children:
        V.glow(ch, {"n_red": 3.6})
    st.location = (0, -2.3, 5.3)
    st.rotation_euler.y = .08
    stamp_in(st, fr(sid, 18.62), 1.0)
    camera(sid, [(17.73, (0, 0, 3.7), -84, 6, 14.5), (19.32, (0, 0, 3.7), -94, 6, 13.6)], lens=24)


def h07(n, A):
    """Padahal sponsor utama liganya, BRI, udah melunasi seluruh kewajibannya: kamera naik di depan Menara BRI dari
    lobi sampai logo di puncak; plat hijau LUNAS + centang menyala di bawah logo."""
    sid = "H07"
    info = kota(n, parade=False)
    cx, cy = D.BRI_C
    lu = D.plate_sign("lu", "LUNAS", (cx - .8, cy - 8.4, G0 + 33.4), .95, "hd_green", em=1.2)
    pop_in(lu, fr(sid, 21.2), 1.0, 7)
    ck = F.check("ck", (cx + 3.4, cy - 8.4, G0 + 34.7), 1.1, "n_green", 6.0)
    pop_in(ck, fr(sid, 21.35), 1.0, 7)
    camera(sid, [(19.32, (cx, cy - 10, 9), -104, 10, 34), (20.7, (cx, cy - 9, 25), -96, 9, 32),
                 (21.95, (cx + .5, cy - 8, 37.0), -91, 8, 27)], lens=24)
    A["BRI"] = (info["bri"]["logo"], (0, 0, 4.4))


def h08(n, A):
    """...udah melunasi seluruh kewajibannya: kartu kutipan klarifikasi resmi I.League tentang BRI + cap hijau LUNAS."""
    sid = "H08"
    neon(rig_c=(0, 0, 4), rig_s=1.5)
    q = G.img_plane("q", "quote_bri", w=7.0, loc=(0, 0, 3.8), em=1.0)
    pop_in(q, fr(sid, 21.98), 1.0, 8)
    st = C.stamp("st", "LUNAS", .8, "n_green")
    V.glow(st, {"n_green": 2.6})
    for ch in st.children:
        V.glow(ch, {"n_green": 3.2})
    st.location = (1.4, -.6, 3.35)
    st.rotation_euler.y = -.1
    stamp_in(st, fr(sid, 22.95), 1.0)
    camera(sid, [(21.95, (0, 0, 5.9), -84, 3, 13.5), (24.15, (0, 0, 5.9), -94, 3, 12.8)], lens=24)


def h09(n, A):
    """Di dunia bisnis, kondisi ini namanya counterparty risk, risiko gagal bayar mitra: tiga plakat SPONSOR ? —
    I.League — PERSIB dirantai; rantai sponsor putus (mata rantai terpental, silang merah)."""
    sid = "H09"
    neon(rig_c=(0, 0, 4), rig_s=1.6)
    tt = sign("tt", "COUNTERPARTY RISK", (0, -.4, 7.4), .5, "hd_gold", "hd_ink", em=1.1, txt_em=.3)
    pop_in(tt, fr(sid, 25.7), 1.0, 8)
    mc = D.mystery_card("mc", (-2.85, 0, 3.0), .5)
    il = P.logo_card("il", "lg_ileague", 1.5, (0, -.4, 3.0), 0.0, pad=.18, em=1.5, plate_em=3.2)
    ps = P.logo_card("ps", "lg_persib", 1.5, (2.85, -.4, 3.0), 0.0, pad=.18, em=1.5, plate_em=3.2)
    for k, ob in enumerate((mc, il, ps)):
        pop_in(ob, fr(sid, 24.2 + .3 * k), 1.0, 8)
    chL = D.chain_link("cl", (-1.95, -.2, 3.95), (-.75, -.2, 3.95), 4, .32)
    chR = D.chain_link("cr", (.75, -.2, 3.95), (1.95, -.2, 3.95), 4, .32)
    for k, ob in enumerate(chL + chR):
        pop_in(ob, fr(sid, 24.9 + .04 * k), 1.0, 5)
    rnd = random.Random(4)
    fb = fr(sid, 28.15)
    for ob in chL:
        p0 = tuple(ob.location)
        p1 = (p0[0] + rnd.uniform(-.8, .8), p0[1] - rnd.uniform(.5, 1.5), p0[2] - rnd.uniform(2.5, 3.5))
        arc_move(ob, fb, fb + 16, p0, p1, 1.0, "in")
        key(ob, "rotation_euler", fb, tuple(ob.rotation_euler))
        key(ob, "rotation_euler", fb + 16, (rnd.uniform(-3, 3), rnd.uniform(-3, 3), rnd.uniform(-3, 3)))
    x = B.cross_x("x", (-1.38, -.9, 3.95), .42)
    pop_in(x, fr(sid, 28.2), 1.0, 5)
    camera(sid, [(24.15, (0, 0, 4.8), -80, 5, 15), (27.0, (0, 0, 4.8), -88, 5, 14.2), (29.91, (-.3, 0, 4.8), -95, 5, 13.6)],
           lens=24)


def h10(n, A):
    """Yang tanda tangan kontrak sama sponsor itu operator liga: lembar KONTRAK SPONSOR, tanda tangan I.LEAGUE lalu
    SPONSOR X tergores."""
    sid = "H10"
    neon(rig_c=(0, 0, 4.5), rig_s=1.5)
    ct = D.contract("ct", (0, 0, 2.6), 1.0)
    pop_in(ct["root"], fr(sid, 29.95), 1.0, 8)
    for side, t in (("l", 30.7), ("r", 31.9)):
        so = ct["sig_" + side]
        f0 = fr(sid, t)
        key(so, "scale", 1, (.001, 1, 1))
        key(so, "scale", f0, (.001, 1, 1))
        anim(so, "scale", f0, f0 + 14, (.001, 1, 1), (1, 1, 1), "out")
    pen = W.MB("pen")
    pen.box(-.07, -.07, 0, .07, .07, 1.5, "hd_ink")
    pen.box(-.09, -.09, 1.1, .09, .09, 1.5, "hd_gold")
    po = pen.build()
    V.glow(po, {"hd_gold": 2.0})
    po.rotation_euler = (0, .5, 0)
    for t, x0, x1 in ((30.7, -2.2, -.5), (31.9, .4, 2.1)):
        f0 = fr(sid, t)
        key(po, "location", f0, (x0, -.25, 2.6 + 1.25))
        key(po, "location", f0 + 14, (x1, -.25, 2.6 + 1.45))
    key(po, "scale", 1, (.001,) * 3)
    key(po, "scale", fr(sid, 30.6), (1, 1, 1))
    camera(sid, [(29.91, (0, 0, 6.1), -80, 4, 15.5), (31.6, (0, 0, 6.0), -88, 3, 14.5), (33.28, (0, 0, 6.0), -96, 4, 14.0)],
           lens=24)


def h11(n, A):
    """...bukan Persib, jadi risikonya harusnya ditanggung yang tanda tangan: timbangan — piring kiri I.League, piring
    kanan PERSIB (silang merah: bukan penanda tangan); beban RISIKO jatuh ke piring I.League."""
    sid = "H11"
    neon(rig_c=(0, 0, 4), rig_s=1.6)
    bl = B.balance("bl", (0, .6, 0), 2.55, 6.0, 1.15)
    pop_in(bl["root"], 1, 1.0, 6)
    il = P.logo_card("il", "lg_ileague", 1.2, (0, 0, 0), 0.0, pad=.16, em=1.2, plate_em=3.2)
    il.parent = bl["pans"][0]
    il.location = (0, -.5, .05)
    ps = P.logo_card("ps", "lg_persib", 1.2, (0, 0, 0), 0.0, pad=.16, em=1.2, plate_em=3.2)
    ps.parent = bl["pans"][1]
    ps.location = (0, -.5, .05)
    x = B.cross_x("x", (0, 0, 0), .6)
    x.parent = bl["pans"][1]
    x.location = (0, -.9, .85)
    pop_in(x, fr(sid, 33.4), 1.0, 6)
    wt = D.weight("wt", "RISIKO", (0, 0, 0), .45, "n_red")
    wt.parent = bl["pans"][0]
    f_drop = fr(sid, 35.0)
    key(wt, "location", 1, (0, .4, 8.0))
    key(wt, "location", f_drop, (0, .4, 8.0))
    anim(wt, "location", f_drop, f_drop + 7, (0, .4, 8.0), (0, .4, .05), "in")
    key(wt, "scale", 1, (.001,) * 3)
    key(wt, "scale", f_drop - 1, (.001,) * 3)
    key(wt, "scale", f_drop, (1, 1, 1))
    bl["set"](f_drop + 6, 0.0)
    bl["set"](f_drop + 12, -.3)
    bl["set"](f_drop + 16, -.26)
    bp = sign("bp", "BUKAN PERSIB", (1.7, -1.4, 6.5), .27, "hd_red", em=1.2, pad=.22)
    pop_in(bp, fr(sid, 33.5), 1.0, 7)
    tg = sign("tg", "YANG TANDA TANGAN", (-1.0, -1.6, 7.25), .27, "hd_gold", "hd_ink", em=1.0, txt_em=.3, pad=.22)
    pop_in(tg, fr(sid, 35.3), 1.0, 7)
    camera(sid, [(33.28, (0, 0, 4.6), -82, 5, 15.5), (35.0, (0, 0, 4.6), -90, 5, 14.8), (36.70, (0, 0, 4.4), -96, 6, 14.6)],
           lens=24)


def h12(n, A):
    """Masalah keduanya, janji hadiahnya pasti, tapi sumber uangnya nggak pasti: kiri trofi + plat hijau PASTI;
    kanan kotak SUMBER DANA dengan tanda tanya merah berkedip + plat merah TIDAK PASTI."""
    sid = "H12"
    neon(rig_c=(0, 0, 4), rig_s=1.6)
    V.disc_ped("pd", 1.25, "n_gold", (-2.1, 0, 0))
    tr = P.trophy("tr", 1.45, (-2.1, 0, .5))
    pop_in(tr, fr(sid, 36.75), 1.0, 8)
    ok = sign("ok", "PASTI", (-2.1, -1.2, 4.6), .46, "hd_green", em=1.2)
    pop_in(ok, fr(sid, 37.75), 1.0, 7)
    src = V.pillar("src", 2.4, 1.9, 1.9, "n_red", .5, 4.0, (2.1, .2, 0))
    pop_in(src, fr(sid, 38.9), 1.0, 7)
    q = V.qmark("q", (2.1, -1.0, 2.6), .55, "n_red", 7.0)
    pop_in(q, fr(sid, 39.1), 1.0, 7)
    for f in range(fr(sid, 39.4), n_all(n), 6):
        key(q, "scale", f, (1, 1, 1))
        key(q, "scale", f + 3, (.86, .86, .86))
    no = sign("no", "TIDAK PASTI", (1.85, -1.4, 5.6), .33, "hd_red", em=1.2)
    pop_in(no, fr(sid, 39.2), 1.0, 7)
    sd = sign("sd", "SUMBER DANA", (2.1, -1.4, .15), .3, "hd_gold", "hd_ink", em=1.0, txt_em=.3)
    pop_in(sd, fr(sid, 38.95), 1.0, 7)
    camera(sid, [(36.70, (0, 0, 3.9), -82, 6, 14.6), (38.6, (0, 0, 3.9), -90, 5, 14.0), (40.43, (.3, 0, 3.9), -97, 6, 13.6)],
           lens=24)


def h13(n, A):
    """Di liga yang dikelola profesional, uang hadiah dikunci di rekening khusus sejak awal musim: brankas REKENING
    KHUSUS terbuka, ikat uang terbang masuk (label AWAL MUSIM), pintu menutup, gembok emas mengunci."""
    sid = "H13"
    neon(rig_c=(0, 0, 4), rig_s=1.6)
    V.disc_ped("pd", 2.8, "n_cyan", (0, 0, 0), h=.6)
    sf = D.safe("sf", (0, .4, .6), .95)
    pop_in(sf["root"], fr(sid, 40.48), 1.0, 8)
    door = sf["door"]
    key(door, "rotation_euler", 1, (0, 0, -1.9))
    key(door, "rotation_euler", fr(sid, 43.6), (0, 0, -1.9))
    anim(door, "rotation_euler", fr(sid, 43.6), fr(sid, 44.2), (0, 0, -1.9), (0, 0, 0), "in")
    am = sign("am", "AWAL MUSIM", (-1.45, -1.6, 6.55), .32, "hd_blue", em=1.1)
    pop_in(am, fr(sid, 41.0), 1.0, 7)
    for k in range(5):
        ob, h = R.money_stack(f"ms{k}", 3, (0, 0, 0), "money_red", 2, 1, .5)
        f0 = fr(sid, 41.6 + .3 * k)
        arc_move(ob, f0, f0 + 16, (-3.2, -1.2, 6.2 - .2 * k), (0, .4, 1.4 + .35 * k), 1.6, "inout")
        key(ob, "scale", 1, (.001,) * 3)
        key(ob, "scale", f0 - 1, (.001,) * 3)
        key(ob, "scale", f0 + 2, (1, 1, 1))
    pl = G.padlock("pl", (0, -2.3, 2.1), .85, "n_gold", 4.0)
    pop_in(pl, fr(sid, 44.5), 1.0, 7)
    camera(sid, [(40.43, (0, 0, 4.3), -70, 9, 16), (43.0, (0, 0, 4.2), -84, 8, 15), (46.15, (0, 0, 4.2), -96, 7, 14.4)],
           lens=24)


def h14(n, A):
    """Dan ini bukan pertama kali. 8 tahun lalu...: angka tahun besar berputar mundur 2026 -> 2018 di dalam panah
    lingkar yang berputar balik."""
    sid = "H14"
    neon(rig_c=(0, 0, 4), rig_s=1.5)
    la = BR.loop_arrow("la", (0, .3, 4.6), 3.3, "n_cyan", 5.0, .3)
    pop_in(la, fr(sid, 46.2), 1.0, 8)
    key(la, "rotation_euler", fr(sid, 46.2), (0, 0, 0))
    key(la, "rotation_euler", n_all(n), (0, 2 * math.pi * 1.6, 0))
    years = list(range(2026, 2017, -1))
    t0, t1 = 47.0, 48.4
    for k, y in enumerate(years):
        sg = sign(f"y{y}", str(y), (0, -.4, 3.75), 1.15, "hd_red" if y == 2018 else "hd_blue", em=1.15)
        fa = fr(sid, 46.2) if k == 0 else fr(sid, t0 + (t1 - t0) * k / (len(years) - 1))
        fb = fr(sid, t0 + (t1 - t0) * (k + 1) / (len(years) - 1)) if y != 2018 else n_all(n) + 5
        show_between(sg, fa, fb)
        if k == 0:
            pop_in(sg, fa, 1.0, 7)
    lb = sign("lb", "8 TAHUN LALU", (0, -.6, 6.95), .42, "hd_gold", "hd_ink", em=1.0, txt_em=.3)
    pop_in(lb, fr(sid, 48.3), 1.0, 7)
    camera(sid, [(46.15, (0, 0, 4.6), -84, 4, 14), (49.38, (0, 0, 4.6), -96, 4, 12.8)], lens=24)


def h15(n, A):
    """...operator liga juga telat bayar subsidi klub dengan alasan yang sama, ada mitra yang belum bayar: dua ponsel
    berita — 2018 (Bola.com: PT LIB lunasi utang subsidi) & 2026 (Suara.com: ada sponsor belum bayar) — tanda sama
    dengan di tengah; plat ALASAN SAMA."""
    sid = "H15"
    neon(rig_c=(0, 0, 4), rig_s=1.5)
    a = phone("a", "art_bola18", 5.2, (-1.85, 0, 1.2), .12, sid, 49.45, n, .3)
    b = phone("b", "art_suara", 5.2, (1.85, 0, 1.2), -.12, sid, 49.9, n, .3)
    ya = sign("ya", "2018", (-1.85, -1.2, 6.9), .44, "hd_red", em=1.2)
    yb = sign("yb", "2026", (1.85, -1.2, 6.9), .44, "hd_blue", em=1.2)
    pop_in(ya, fr(sid, 49.6), 1.0, 7)
    pop_in(yb, fr(sid, 50.05), 1.0, 7)
    eq = sign("eq", "=", (0, -1.5, 3.7), .7, "hd_gold", "hd_ink", em=1.0, txt_em=.3)
    pop_in(eq, fr(sid, 51.6), 1.0, 7)
    al = sign("al", "ALASAN SAMA", (0, -1.8, 7.75), .38, "hd_gold", "hd_ink", em=1.0, txt_em=.3)
    pop_in(al, fr(sid, 52.25), 1.0, 7)
    camera(sid, [(49.38, (0, 0, 5.4), -84, 4, 14.8), (51.5, (0, 0, 5.4), -90, 4, 14.3), (53.88, (0, 0, 5.4), -96, 4, 14.0)],
           lens=24)
    A["AB"] = (a["root"], (0, 0, 5.4))
    A["AS"] = (b["root"], (0, 0, 5.4))


def h16(n, A):
    """Kalau Rp10,5 miliar itu diparkir dengan bunga 6%, selama 6 bulan nilainya sekitar Rp300 juta: tumpukan uang
    besar diparkir di petak parkir berambu P di atas panggung; tumpukan koin bunga tumbuh di sampingnya."""
    sid = "H16"
    neon(rig_c=(0, 0, 3.5), rig_s=1.5)
    V.disc_ped("pd1", 2.0, "n_cyan", (-1.9, 0, 0), h=1.2)
    V.disc_ped("pd2", 1.3, "n_gold", (2.0, 0, 0), h=1.2)
    lot = W.MB("lot")
    for x in (-3.4, -.4):
        lot.box(x - .07, -1.4, 1.21, x + .07, 1.4, 1.24, "hd_white")
    lo = lot.build()
    V.glow(lo, {"hd_white": 1.8})
    ms, h = R.money_stack("ms", 8, (-1.9, .1, 1.22), "money_red", 3, 2, .75)
    pop_in(ms, fr(sid, 53.95), 1.0, 8)
    pk = sign("pk", "P", (-1.9, .4, 4.1), .7, "hd_blue", em=1.2)
    pop_in(pk, fr(sid, 54.4), 1.0, 7)
    bg = sign("bg", "BUNGA 6%", (1.2, -1.4, 5.05), .4, "hd_gold", "hd_ink", em=1.0, txt_em=.3)
    pop_in(bg, fr(sid, 55.9), 1.0, 7)
    col = W.MB("coins")
    for k in range(16):
        col.cyl(2.0, 0, 1.2 + k * .2, 1.2 + k * .2 + .17, .8, "coin_g", n=24)
    co = col.build()
    P.metal(co, .3)
    f0, f1 = fr(sid, 56.6), fr(sid, 58.9)
    co.location = (0, 0, 0)
    key(co, "scale", 1, (1, 1, .001))
    key(co, "scale", f0, (1, 1, .001))
    anim(co, "scale", f0, f1, (1, 1, .001), (1, 1, 1), "out")
    coin_arc("ca", sid, 56.6, 10, (-1.6, .2, 4.0), (2.0, 0, 4.4), .1, .5, 2.0, 3, 14)
    camera(sid, [(53.88, (0, 0, 2.6), -74, 6, 14.6), (56.5, (0, 0, 2.6), -86, 5, 13.8), (59.34, (0, 0, 2.6), -96, 5, 13.4)],
           lens=24)


def h17(n, A):
    """...setara 250 jersey versi pemain yang hilang begitu aja: mockup jersey 2026/27 menghentak di tengah lalu naik ke
    atas; 250 jersey mini (25 x 10) muncul bergelombang di bawahnya, kemudian lenyap satu per satu menguap ke atas."""
    sid = "H17"
    neon(rig_c=(0, 0, 4), rig_s=1.6)
    js = D.mock_jersey("js", 3.4, (0, -1.0, 3.4), 0.0, 1.0)
    slam(js, fr(sid, 59.38), 9, 3.4, 7)
    f_up = fr(sid, 60.2)
    anim(js, "location", f_up, f_up + 10, (0, -1.0, 3.4), (0, -1.0, 5.95), "inout")
    key(js, "scale", f_up, (1, 1, 1))
    anim(js, "scale", f_up, f_up + 10, (1, 1, 1), (.55, .55, .55), "inout")
    rnd = random.Random(7)
    k = 0
    for r in range(10):
        for c in range(25):
            x = (c - 12) * .33
            z = .55 + r * .5
            y = .8 + r * .04
            ob = D.mock_jersey(f"m{k}", .42, (x, y, z), 0.0, .95)
            f_on = fr(sid, 60.4 + .012 * (c + r * 2.5))
            key(ob, "scale", 1, (.001,) * 3)
            key(ob, "scale", f_on - 1, (.001,) * 3)
            anim(ob, "scale", f_on, f_on + 5, (.001,) * 3, (1, 1, 1), "out")
            f_off = fr(sid, 62.7 + rnd.uniform(0, 1.4))
            key(ob, "scale", f_off, (1, 1, 1))
            anim(ob, "scale", f_off, f_off + 8, (1, 1, 1), (.001,) * 3, "in")
            key(ob, "location", f_off, (x, y, z))
            key(ob, "location", f_off + 8, (x, y, z + 1.2))
            k += 1
    hl = sign("hl", "HILANG", (0, -1.8, 3.9), .55, "hd_red", em=1.3)
    pop_in(hl, fr(sid, 62.8), 1.0, 7)
    camera(sid, [(59.34, (0, 0, 3.8), -86, 4, 12.5), (61.0, (0, 0, 4.4), -90, 4, 14.2), (64.29, (0, 0, 4.4), -95, 5, 13.8)],
           lens=24)


def h18(n, A):
    """Menurut kamu, uang hadiah liga harus dikunci di rekening khusus dari awal musim?: di plaza GBLA yang
    bergemuruh, brankas raksasa berdiri dengan tanda tanya emas; kamera memutar dari atas."""
    sid = "H18"
    info = kota(n, parade=False)
    cx, cy = B.GBLA_C
    sx, sy = cx - 14.0, cy - 36.0
    sf = D.safe("sf", (sx, sy, G0), 1.8, "REKENING KHUSUS?")
    pop_in(sf["root"], fr(sid, 64.35), 1.0, 9)
    q = V.qmark("q", (sx + 5.4, sy - 1.6, G0 + 3.2), .9, "n_gold", 7.0)
    pop_in(q, fr(sid, 66.4), 1.0, 8)
    P.flares("fl", 30, (cx - 14, cy - 22, cx + 14, cy - 18), G0 + 3.0, 5)
    camera(sid, [(64.29, (sx, sy, 5.0), -66, 38, 36), (66.0, (sx, sy, 5.0), -80, 33, 30),
                 (67.94, (sx + .5, sy, 5.0), -94, 30, 27)], lens=24)
    for o in [info["gbla"]["sign"]] + list(info["gbla"]["sign"].children):
        o.hide_render = True
    _ = info


def h19(n, A):
    """Tulis SETUJU atau NGGAK di komentar: dua tombol raksasa — hijau SETUJU, merah NGGAK — ditekan bergantian."""
    sid = "H19"
    neon(rig_c=(0, 0, 3), rig_s=1.4)
    b1 = D.button("b1", "SETUJU", (-1.95, 0, 0), "hd_green", .64)
    b2 = D.button("b2", "NGGAK", (1.95, 0, 0), "hd_red", .64)
    pop_in(b1, fr(sid, 67.98), 1.0, 8)
    pop_in(b2, fr(sid, 68.2), 1.0, 8)
    for ob, t in ((b1, 68.5), (b2, 69.35)):
        f0 = fr(sid, t)
        key(ob, "scale", f0, (1, 1, 1))
        key(ob, "scale", f0 + 3, (1.06, 1.06, .7))
        key(ob, "scale", f0 + 8, (1, 1, 1))
    camera(sid, [(67.94, (0, 0, 1.0), -84, 14, 13.5), (70.37, (0, 0, 1.0), -95, 12, 12.6)], lens=24)


def h20(n, A):
    """Terus follow, karena di part 3 kita bedah rencana Persib melantai di bursa: kamera dari papan BURSA EFEK
    (plat PERSIB? emas menyala) mundur tinggi sampai seluruh kota Bandung yang diperluas terlihat."""
    sid = "H20"
    info = kota(n, parade=True)
    cx, cy = D.IDX_C
    bus = info["bus"]["root"]
    key(bus, "location", 1, (-60.0, D.PARADE_Y, G0))
    key(bus, "location", n_all(n), (-60.0 + 3.0 * n_all(n) / 30, D.PARADE_Y, G0))
    ps = D.plate_sign("ps", "PERSIB ?", (cx, cy - 9.2, G0 + 12.0), 1.3, "hd_gold", "hd_ink", em=1.2, txt_em=.3)
    pop_in(ps, fr(sid, 72.0), 1.0, 9)
    lg = P.logo_card("lg", "lg_persib", 3.2, (cx, cy - 9.0, G0 + 15.6), 0.0, pad=.35, em=1.1, plate_em=3.2)
    pop_in(lg, fr(sid, 71.7), 1.0, 9)
    camera(sid, [(70.37, (cx, cy - 8, 9.0), -96, 6, 34), (73.0, (cx, cy - 8, 9.5), -100, 12, 46),
                 (75.0, (cx - 40, cy + 10, 8.0), -112, 32, 150), (77.6, (0, 0, 6.0), -118, 42, 330)], lens=24)
    A["IDX"] = (info["idx"]["sign"], (0, 0, 3.2))


SCENES = {f"H{i:02d}": globals()[f"h{i:02d}"] for i in range(1, 21)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
