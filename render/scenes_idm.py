"""Adegan "Indomie Rp4.000: kok untung Indofood malah turun?" (IDM).
Rumus 3K: KAIL (Indomie Rp4.000, dulu Rp2.000 -> harusnya panen untung -> SALAH) -> KEJUTAN 1 (laporan keuangan:
penjualan naik 14% jadi 64 T, laba bersih turun; dari Rp100 cuma Rp9 jadi untung; Rp4.000 -> maks Rp380) ->
KEJUTAN 2 (sisanya ke gandum, 100% impor, 11 juta ton, bayar dolar; kurs 18.200; rupiah -1.000 = tagihan +3 T;
utang dolar ikut bengkak; 2 bungkus/hari = ~3 juta/tahun, dulu 1,5 juta) -> PELAJARAN (bahan baku nyambung ke dolar
— terigu, gula, susu — HPP naik diam-diam; cek tiap bulan; kalkulator di link bio) -> CTA (salah dolar, pabrik, atau
kita? tulis di komen, follow).
Dunia: kota diorama PALING LUAS (laut + pelabuhan gandum + pabrik mi + papan kurs), set senja jalan warmindo, lorong
minimarket, dapur rumah; panggung neon dengan PELAT SOLID TEBAL (tanpa garis tepi menyala, emisi rendah).

  PSB_TEX=DIR python3 render/scenes_idm.py -- --scene I01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import math
import os
import random
import sys

import bpy  # noqa: F401

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_gok as SG  # noqa: E402
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_psb as P  # noqa: E402
import world_laundry as L  # noqa: E402
import world_vap as V  # noqa: E402
import world_ctd as C  # noqa: E402
import world_bdg as B  # noqa: E402
import world_hpp as HP  # noqa: E402
import world_hdh as D  # noqa: E402
import world_gta as G  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_ggm as GG  # noqa: E402
import world_idm as WI  # noqa: E402
import scenes_nkh as K  # noqa: E402
import scenes_ojl as SO  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in, arc_move  # noqa: E402

TIMELINE = [("I01", 0.00), ("I02", 2.05), ("I03", 4.08), ("I04", 6.55), ("I05", 7.30), ("I06", 11.05),
            ("I07", 13.33), ("I08", 15.40), ("I09", 20.05), ("I10", 24.55), ("I11", 27.08), ("I12", 30.80),
            ("I13", 34.72), ("I14", 38.50), ("I15", 41.10), ("I16", 44.55), ("I17", 46.25), ("I18", 50.60),
            ("I19", 55.62), ("I20", 57.10), ("I21", 58.52), ("I22", 64.05), ("I23", 65.52), ("I24", 67.70),
            ("I25", 73.12), ("I26", 74.40)]
END_T = 76.6
CITY = {"I01", "I03", "I09", "I11", "I12", "I13", "I18", "I19", "I26"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
G0 = WI.G0
stamp_in, pulse, vanish, spin, face, fly, slam = (SG.stamp_in, SG.pulse, SG.vanish, SG.spin, SG.face, SG.fly,
                                                   SG.slam)
neon, fill = SG.neon, SG.fill

lp.PAL.update({"usd": "#1E9E57", "usd2": "#13703C", "usd_t": "#EFFFF4", "sack": "#EDE6D6", "sack2": "#D8CDB6",
               "sugar": "#FAFAFA", "milk_b": "#2E7DE0", "milk_w": "#F7FAFF", "loan": "#D8262F", "loan2": "#A5161E",
               "hd_ink": "#14161C", "pl_red2": "#8E141B", "pl_gold2": "#B68512", "pl_blue2": "#163F9C",
               "pl_green2": "#0F7A3B", "pl_navy2": "#0B1638"})


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def kota(n):
    return WI.city_idm(n_all(n))


def neon_cam(sid, t0, t1, z=2.6, d=13.4, sweep=(-84, -96), el=7):
    camera(sid, [(t0, (0, 0, z), sweep[0], el, d), ((t0 + t1) / 2, (0, 0, z), (sweep[0] + sweep[1]) / 2, el, d - .5),
                 (t1, (0, 0, z), sweep[1], el, d - .8)], lens=24)


# ------------------------------------------------------------------ PELAT SOLID TEBAL (permintaan: balok neon diganti
# yang lebih solid & bold, nyaman dilihat): balok tebal berwarna padat, tanpa strip tepi menyala, emisi rendah,
# bibir bawah lebih gelap + bayangan huruf gelap di belakang tulisan + bingkai belakang hitam tebal.
DARK = {"hd_red": "pl_red2", "hd_gold": "pl_gold2", "hd_blue": "pl_blue2", "hd_green": "pl_green2",
        "hd_navy": "pl_navy2"}


def sb(name, body, loc, size=.5, fill_="hd_red", txt="hd_white", rot_z=0.0, em=.2, txt_em=.35):
    if fill_ in ("hd_green", "hd_gold"):
        txt, txt_em = "hd_ink", 0.0
    pad = .42 * size
    w = D.text_w(body, size) + 2 * pad
    h = size * 1.08 + 2 * pad * .8
    dep = .3 + .35 * size
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_pl")
    c = min(.3, h * .18)
    L.rbox(mb, -w / 2, 0, 0, w / 2, dep, h, fill_, c=c)
    lip = DARK.get(fill_, "hd_ink")
    po = mb.build(parent=root)
    V.glow(po, {fill_: em})
    o = .14 * max(size, .35)
    bk = W.MB(name + "_bk")
    L.rbox(bk, -w / 2 - o, dep * .6, -o, w / 2 + o, dep + .14, h + o, "hd_ink", c=min(.35, (h + 2 * o) * .2))
    bo = bk.build(parent=root)
    bo.visible_shadow = False
    tz = h / 2 - size * .43
    sh = D._text(name + "_s", body, (.035 * size, -.02, tz - .05 * size), size, "hd_ink" if txt != "hd_ink" else lip,
                 0.0, depth=.04)
    sh.parent = root
    tx = D._text(name + "_t", body, (0, -.07, tz), size, txt, txt_em, depth=.09)
    tx.parent = root
    root.location = loc
    root.rotation_euler.z = rot_z
    root["w"], root["h"] = w, h
    return root


def gold(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "hd_gold", rot_z=rot_z, em=.25)


def blue(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "hd_blue", rot_z=rot_z)


def red(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "hd_red", rot_z=rot_z)


def green(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "hd_green", rot_z=rot_z)


def navy(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "hd_navy", rot_z=rot_z)


def ped(name, r, key_, loc, h=.45):
    """alas cakram solid: emisi rendah (tidak silau)."""
    return V.disc_ped(name, r, key_, loc, em=.55, h=h)


def card(name, img, h, loc, rot_z=0.0, em=.9, sid=None, t=None, w=None):
    """kartu berita/laporan: foto berbingkai putih + bayangan gelap tebal di belakang."""
    ob = P.photo(name, img, h, loc, rot_z, em=em, border=.08) if w is None else G.img_plane(name, img, w=w, loc=loc,
                                                                                           rot_z=rot_z, em=em)
    if t is not None:
        pop_in(ob, fr(sid, t), 1.0, 9)
    return ob


def usd_coin(name, loc, s=1.0):
    """koin dolar hijau tebal dengan tanda $ (berdiri menghadap -Y)."""
    mb = W.MB(name)
    mb.disc_y(0, .1 * s, 0, .6 * s, .2 * s, "usd", n=24)
    mb.disc_y(0, -.11 * s, 0, .5 * s, .02 * s, "usd2", n=24)
    ob = mb.build(loc)
    V.glow(ob, {"usd": .3})
    t = D._text(name + "_t", "$", (0, -.13 * s, -.33 * s), .7 * s, "usd_t", .3, depth=.04)
    t.parent = ob
    return ob


def usd_arc(prefix, sid, t, n, p0, p1, dt=.06, s=.8, arc=4.0, seed=1, dur=18):
    rnd = random.Random(seed)
    for i in range(n):
        f0 = fr(sid, t + dt * i)
        c = usd_coin(f"{prefix}{i}", p0, s)
        q0 = (p0[0] + rnd.uniform(-1, 1), p0[1] + rnd.uniform(-1, 1), p0[2])
        q1 = (p1[0] + rnd.uniform(-1.2, 1.2), p1[1] + rnd.uniform(-1, 1), p1[2] + rnd.uniform(-.5, .5))
        arc_move(c, f0, f0 + dur, q0, q1, arc, "inout")
        key(c, "scale", 1, (.001,) * 3)
        key(c, "scale", max(1, f0 - 1), (.001,) * 3)
        key(c, "scale", f0 + 2, (s, s, s))
        key(c, "scale", f0 + dur - 2, (s, s, s))
        key(c, "scale", f0 + dur + 2, (.001,) * 3)
        c.rotation_euler = (0, 0, rnd.uniform(-.5, .5))


def bar(name, loc, h, key_, w=1.2):
    mb = W.MB(name)
    L.rbox(mb, -w / 2, -w / 2, 0, w / 2, w / 2, h, key_, c=.08)
    ob = mb.build(loc)
    V.glow(ob, {key_: .25})
    return ob


def grow(ob, f0, f1, s=1.0):
    key(ob, "scale", 1, (s, s, .001))
    key(ob, "scale", f0, (s, s, .001))
    anim(ob, "scale", f0, f1, (s, s, .001), (s, s, s), "out")


def sack(name, loc, label, key_="sack", s=1.0, rot_z=0.0):
    """karung bahan baku (terigu/gula): badan membulat + ikatan + tulisan."""
    mb = W.MB(name)
    L.rbox(mb, -.7 * s, -.45 * s, 0, .7 * s, .45 * s, 1.7 * s, key_, c=.25 * s)
    mb.box(-.55 * s, -.3 * s, 1.7 * s, .55 * s, .3 * s, 1.95 * s, key_)
    mb.box(-.6 * s, -.36 * s, 1.68 * s, .6 * s, .36 * s, 1.76 * s, "sack2")
    ob = mb.build(loc, rot_z)
    t = D._text(name + "_t", label, (0, -.47 * s, .7 * s), .3 * s, "hd_red", 0.0, depth=.03)
    t.parent = ob
    return ob


def milk_box(name, loc, s=1.0, rot_z=0.0):
    mb = W.MB(name)
    mb.box(-.5 * s, -.4 * s, 0, .5 * s, .4 * s, 1.6 * s, "milk_w")
    mb.box(-.5 * s, -.41 * s, 0, .5 * s, .41 * s, .55 * s, "milk_b")
    mb.prism_x([(-.4 * s, 1.6 * s), (.4 * s, 1.6 * s), (0, 2.0 * s)], -.5 * s, .5 * s, "milk_w")
    ob = mb.build(loc, rot_z)
    t = D._text(name + "_t", "SUSU", (0, -.42 * s, .95 * s), .3 * s, "milk_b", 0.0, depth=.03)
    t.parent = ob
    return ob


def tag_usd(name, loc, s=.5):
    """label harga dolar kecil (pelat hijau solid US$)."""
    return sb(name, "US$", loc, s, "hd_green")


def loan_balloon(name, loc, r=1.0):
    """balon UTANG US$: bola merah + tali + tulisan."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_b")
    mb.cyl(0, 0, -.05, .12, .18, "loan2", n=10, r_top=.08)
    ob = mb.build(parent=root)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=40, ring_count=20, location=(0, 0, r * 1.05))
    sp = bpy.context.active_object
    sp.name = name + "_sp"
    bpy.ops.object.shade_smooth()
    sp.data.materials.append(lp.mat("loan", emission=.2))
    sp.parent = root
    t1 = D._text(name + "_t1", "UTANG", (0, -r - .02, r + .08), .36 * r, "hd_white", .3, depth=.05)
    t2 = D._text(name + "_t2", "US$", (0, -r - .02, r - .42 * r), .44 * r, "hd_white", .3, depth=.05)
    for t in (t1, t2):
        t.parent = root
    root.location = loc
    return root


def mini_factory(name, loc, s=1.0):
    mb = W.MB(name)
    mb.box(-1.0 * s, -.6 * s, 0, 1.0 * s, .6 * s, .9 * s, "if_wall")
    mb.prism_y([(-1.1 * s, .9 * s), (1.1 * s, .9 * s), (0, 1.3 * s)], -.65 * s, .65 * s, "if_red2")
    mb.cyl(.6 * s, .2 * s, .9 * s, 2.1 * s, .16 * s, "if_steel", n=10)
    mb.box(-.4 * s, -.62 * s, 0, .1 * s, -.58 * s, .55 * s, "if_red")
    return mb.build(loc)


# ================================================================== KAIL
def i01(n, A_):
    """Indomie sekarang Rp4.000 sebungkus: dari udara kota diorama raksasa (laut, pelabuhan gandum, pabrik), kamera
    menukik ke WARMINDO di Jalan UMKM; bungkus mi raksasa menghentak di jalan, pelat Rp4.000 + SEBUNGKUS."""
    sid = "I01"
    info = kota(n)
    wm = [s for s in info["shops"] if s["kind"] == "warung"][0]
    cx, cy = wm["cx"], Q.ROW_N
    az = -96
    pk = WI.pack3d("pk", 7.0, (cx + 7, cy - 9, G0), face(az), "pk_mie", em=.8)
    slam(pk, fr(sid, .35), 26.0, G0, 7, 1.0)
    p1 = gold("p1", "Rp4.000", (cx + 7, cy - 10, G0 + 8.6), 2.6, face(az))
    stamp_in(p1, fr(sid, .62), 1.0, 6)
    p2 = blue("p2", "SEBUNGKUS", (cx + 7, cy - 10, G0 + 6.4), 1.35, face(az))
    pop_in(p2, fr(sid, 1.2), 1.0, 6)
    camera(sid, [(0.0, (40, -60, 0), -100, 50, 520), (1.0, (cx + 4, cy - 14, 6), -98, 30, 120),
                 (2.05, (cx + 6, cy - 11, 7), -96, 30, 46)], lens=24)
    A_["PK"] = (pk, (0, 0, 4))


def i02(n, A_):
    """Sepuluh tahun lalu masih Rp2.000: dua cakram — kiri bungkus kecil 2016 Rp2.000, kanan bungkus besar 2026
    Rp4.000; pelat x2 merah menghentak."""
    sid = "I02"
    neon(rig_c=(0, 0, 2.4), rig_s=1.5)
    ped("pdL", 1.05, "hd_blue", (-1.5, 0, 0))
    ped("pdR", 1.2, "hd_red", (1.5, 0, 0))
    a = WI.pack3d("pa", 1.4, (-1.5, -.1, .45), 0.0, "pk_mie")
    pop_in(a, fr(sid, 2.3), 1.0, 7)
    b = WI.pack3d("pb", 2.3, (1.5, -.1, .45), 0.0, "pk_mie")
    pop_in(b, fr(sid, 2.1), 1.0, 7)
    t0 = navy("t0", "10 TAHUN LALU", (-1.5, -.9, 2.15), .3)
    pop_in(t0, fr(sid, 2.4), 1.0, 6)
    pA = blue("pA", "Rp2.000", (-1.5, -.9, 2.85), .42)
    stamp_in(pA, fr(sid, 3.25), 1.0, 6)
    pB = gold("pB", "Rp4.000", (1.5, -.9, 2.75), .48)
    pop_in(pB, fr(sid, 2.15), 1.0, 6)
    x2 = red("x2", "x2", (0, -1.2, 4.1), .6)
    stamp_in(x2, fr(sid, 3.55), 1.0, 6)
    neon_cam(sid, 2.05, 4.08, 2.3, 12.6, (-86, -94))
    A_["PB"] = (b, (0, 0, 1.6))


def i03(n, A_):
    """Harusnya Indofood panen untung, kan?: kawasan pabrik mi dari udara — gedung produksi beratap merah, kantor
    INDOFOOD, silo tepung, tronton keluar gerbang; koin emas mengalir ke kantor; pelat PANEN UNTUNG?"""
    sid = "I03"
    info = kota(n)
    ox, oy, oz = info["fac"]["office"]
    az = -118
    p1 = gold("p1", "PANEN UNTUNG?", (ox + 2, oy - 8, oz + 14), 3.4, face(az))
    stamp_in(p1, fr(sid, 5.0), 1.0, 7)
    SO.coin_arc("c", sid, 4.3, 14, (ox - 60, oy - 40, G0 + 4), (ox, oy + 2, oz + 2), .06, 1.6, 22.0, 3, 22)
    for k, tr in enumerate(info["fac"]["trucks"][:2]):
        x0 = tr.location.x
        anim(tr, "location", fr(sid, 4.2), fr(sid, 6.55), tuple(tr.location), (x0, tr.location.y - 10, G0), "inout")
    camera(sid, [(4.08, (ox + 14, oy + 14, 4), -126, 42, 150), (5.3, (ox + 8, oy + 8, 8), -120, 30, 96),
                 (6.55, (ox + 4, oy + 2, 10), -116, 24, 78)], lens=24)
    A_["OF"] = (p1, (0, 0, 0))


def i04(n, A_):
    """Salah.: X merah raksasa menghentak di tengah panggung, sirene berkedip; pelat SALAH!"""
    sid = "I04"
    neon(rig_c=(0, 0, 2.4), rig_s=1.5)
    ped("pd", 1.4, "hd_red", (0, 0, 0))
    xm = V.xmark("xm", (0, -.2, 2.3), 1.3, "hd_red", 1.2)
    stamp_in(xm, fr(sid, 6.62), 1.0, 5)
    sr, li = V.siren("sr", (1.9, .4, .45), .6)
    V.flash_siren(sr, li, 1, n_all(n), 8)
    p = red("p", "SALAH!", (0, -1.3, 4.3), .8)
    stamp_in(p, fr(sid, 6.66), 1.0, 5)
    camera(sid, [(6.55, (0, 0, 2.4), -90, 7, 11.0), (7.30, (0, 0, 2.4), -90, 7, 10.2)], lens=24)
    A_["X"] = (xm, (0, 0, 0))


# ================================================================== KEJUTAN 1
def i05(n, A_):
    """Laporan keuangan produsen Indomie: penjualan naik 14%: kartu berita IDX Channel di belakang, kartu ringkasan
    laporan keuangan di tengah; panah hijau naik; pelat PENJUALAN NAIK 14,5%."""
    sid = "I05"
    neon(rig_c=(0, 0, 2.6), rig_s=1.6)
    nw = card("nw", "nw_icbp", 2.0, (0, -.6, 2.9), .06, .95, sid, 7.36)   # berita dulu, lalu laporan menimpanya
    vanish(nw, fr(sid, 8.05), 5)
    lk = card("lk", "lapkeu", 4.3, (.2, 0, 1.75), -.05, .95)
    slam(lk, fr(sid, 8.1), 9.0, 1.75, 7, 1.0)
    p1 = green("p1", "PENJUALAN NAIK 14,5%", (.2, -.9, 6.25), .34)
    stamp_in(p1, fr(sid, 10.23), 1.0, 6)
    camera(sid, [(7.30, (0, 0, 3.7), -94, 5, 14.2), (9.2, (0, 0, 3.7), -91, 5, 13.7),
                 (11.05, (0, 0, 3.7), -88, 5, 13.5)], lens=24)
    A_["LK"] = (lk, (0, 0, 3.0))


def i06(n, A_):
    """jadi 64 triliun: dua batang 3D — 9M 2025 Rp56,3 T dan 9M 2026 Rp64,4 T tumbuh; pelat emas Rp64,4 T."""
    sid = "I06"
    neon(rig_c=(0, 0, 2.4), rig_s=1.5)
    ped("pdL", 1.0, "hd_blue", (-1.3, 0, 0))
    ped("pdR", 1.0, "hd_green", (1.3, 0, 0))
    b0 = bar("b0", (-1.3, 0, .45), 2.6, "hd_blue")
    grow(b0, fr(sid, 11.1), fr(sid, 11.1) + 10)
    b1 = bar("b1", (1.3, 0, .45), 3.0, "hd_green")
    grow(b1, fr(sid, 11.32), fr(sid, 11.32) + 12)
    l0 = navy("l0", "9 BLN 2025", (-1.3, -.9, .55), .26)
    l1 = navy("l1", "9 BLN 2026", (1.3, -.9, .55), .26)
    for o in (l0, l1):
        pop_in(o, fr(sid, 11.2), 1.0, 6)
    v0 = blue("v0", "Rp56,3 T", (-1.3, -.8, 3.3), .36)
    pop_in(v0, fr(sid, 11.6), 1.0, 6)
    v1 = gold("v1", "Rp64,4 T", (1.3, -.8, 3.75), .44)
    stamp_in(v1, fr(sid, 11.9), 1.0, 6)
    ar = sb("ar", "PENJUALAN", (0, -1.0, 5.0), .34, "hd_navy")
    pop_in(ar, fr(sid, 11.3), 1.0, 6)
    neon_cam(sid, 11.05, 13.33, 2.6, 12.4, (-86, -93))
    A_["B1"] = (b1, (0, 0, 3.0))


def i07(n, A_):
    """tapi laba bersihnya turun 13%: batang laba Rp7,1 T menyusut jadi Rp6,1 T merah; panah turun; pelat LABA
    BERSIH TURUN + Rp7,1 T -> Rp6,1 T."""
    sid = "I07"
    neon(rig_c=(0, 0, 2.4), rig_s=1.5)
    ped("pd", 1.2, "hd_red", (0, 0, 0))
    b = bar("b", (0, 0, .45), 2.8, "hd_green", 1.4)
    pop_in(b, fr(sid, 13.4), 1.0, 6)
    anim(b, "scale", fr(sid, 14.34), fr(sid, 14.34) + 10, (1, 1, 1), (1, 1, .86), "back")
    br = bar("br", (0, 0, .45), 2.8 * .86, "hd_red", 1.42)
    key(br, "scale", 1, (.001,) * 3)
    key(br, "scale", fr(sid, 14.34) + 9, (.001,) * 3)
    key(br, "scale", fr(sid, 14.34) + 10, (1, 1, 1))
    p1 = red("p1", "UNTUNG BERSIH TURUN", (0, -1.0, 4.55), .38)
    stamp_in(p1, fr(sid, 14.34), 1.0, 6)
    p2 = sb("p2", "Rp7,1 T > Rp6,1 T", (0, -1.0, 3.6), .36, "hd_navy")
    pop_in(p2, fr(sid, 14.6), 1.0, 6)
    neon_cam(sid, 13.33, 15.40, 2.6, 12.0, (-94, -87))
    A_["B"] = (b, (0, 0, 2.0))


def i08(n, A_):
    """dari setiap Rp100 yang kamu bayar, yang jadi untung cuma Rp9: 100 koin emas tersusun 10x10 di cakram;
    91 koin terbang pergi, tinggal 9 koin menyala; pelat DARI Rp100 -> UNTUNG CUMA Rp9."""
    sid = "I08"
    neon(rig_c=(0, 0, 2.4), rig_s=1.5)
    ped("pd", 2.0, "hd_gold", (0, .6, 0), h=.35)
    coins = []
    keep = {(4, 4), (4, 5), (5, 4), (5, 5), (3, 4), (6, 5), (4, 3), (5, 6), (4, 6)}
    rnd = random.Random(4)
    for i in range(10):
        for j in range(10):
            mb = W.MB(f"c{i}_{j}")
            mb.cyl(0, 0, 0, .12, .15, "coin_g", n=14)
            ob = mb.build(((i - 4.5) * .34, .6 + (j - 4.5) * .34, .35))
            V.glow(ob, {"coin_g": .3})
            pop_in(ob, fr(sid, 15.5) + (i + j) // 2, 1.0, 5)
            if (i, j) not in keep:
                f0 = fr(sid, 18.72) + rnd.randint(0, 8)
                arc_move(ob, f0, f0 + 16, tuple(ob.location),
                         (ob.location.x * 3 + rnd.uniform(-4, 4), 6 + rnd.uniform(0, 4), rnd.uniform(3, 7)), 3.0, "in")
                key(ob, "scale", f0 + 12, (1, 1, 1))
                key(ob, "scale", f0 + 17, (.001,) * 3)
            else:
                coins.append(ob)
                anim(ob, "location", fr(sid, 19.0), fr(sid, 19.0) + 8, tuple(ob.location),
                     (ob.location.x * 1.8, ob.location.y - .6, .9), "back")
                key(ob, "scale", fr(sid, 19.0), (1, 1, 1))
                key(ob, "scale", fr(sid, 19.0) + 8, (2.2, 2.2, 2.2))
    p1 = blue("p1", "DARI Rp100", (0, -1.2, 4.2), .46)
    stamp_in(p1, fr(sid, 16.14), 1.0, 6)
    p2 = gold("p2", "UNTUNG CUMA Rp9", (0, -1.4, 3.0), .48)
    stamp_in(p2, fr(sid, 18.72), 1.0, 6)
    camera(sid, [(15.40, (0, .4, 1.4), -90, 32, 11.5), (17.5, (0, .4, 1.6), -92, 28, 11.2),
                 (20.05, (0, .2, 2.0), -88, 20, 11.8)], lens=24)
    A_["C"] = (coins[0], (0, 0, .3))


def i09(n, A_):
    """Satu bungkus Rp4.000, untungnya paling banyak Rp380: lorong minimarket — rak penuh bungkus mi, pembeli
    mengambil satu; label Rp4.000 lalu pelat emas UNTUNG MAKS Rp380."""
    sid = "I09"
    ma = WI.mm_aisle(n_frames=n_all(n))
    az = -72
    rz = face(az)
    pk = WI.pack3d("pk", 1.6, (-2.6, -3.2, 2.2), rz, "pk_mie", em=.8)
    pop_in(pk, fr(sid, 21.6), 1.0, 7)
    anim(pk, "location", fr(sid, 21.6), fr(sid, 22.6), (-2.6, -1.6, 1.4), (-2.6, -3.4, 2.4), "out")
    p1 = gold("p1", "Rp4.000", (-1.7, -3.8, 5.2), .62, rz)
    stamp_in(p1, fr(sid, 21.98), 1.0, 6)
    p2 = red("p2", "UNTUNG MAKS Rp380", (-1.7, -3.9, 6.45), .4, rz)
    stamp_in(p2, fr(sid, 23.16), 1.0, 6)
    camera(sid, [(20.05, (-4.0, -2.0, 2.4), -64, 10, 13.0), (22.4, (-2.8, -2.4, 3.2), -70, 12, 12.6),
                 (24.55, (-1.6, -2.8, 4.0), -76, 13, 13.0)], lens=24)
    A_["PK"] = (pk, (0, 0, 1.0))


# ================================================================== KEJUTAN 2
def i10(n, A_):
    """Sisanya ke mana? Ke gandum: bungkus mi di tengah meledak jadi butir; tanda tanya; seikat gandum raksasa
    tumbuh dari cakram emas; pelat KE MANA? -> GANDUM."""
    sid = "I10"
    neon(rig_c=(0, 0, 2.4), rig_s=1.5)
    ped("pd", 1.3, "hd_gold", (0, 0, 0))
    pk = WI.pack3d("pk", 2.2, (0, -.1, .45), 0.0, "pk_mie")
    pop_in(pk, fr(sid, 24.6), 1.0, 6)
    vanish(pk, fr(sid, 25.9))
    q = V.qmark("q", (1.9, -.3, 2.2), .7, "hd_gold", .8)
    pop_in(q, fr(sid, 25.0), 1.0, 6)
    vanish(q, fr(sid, 26.0))
    wh = WI.wheat_bundle("wh", (0, 0, .45), 1.25, 13, 4)
    grow(wh, fr(sid, 26.0), fr(sid, 26.0) + 10, 1.0)
    p1 = blue("p1", "KE MANA?", (0, -1.0, 4.6), .5)
    pop_in(p1, fr(sid, 24.7), 1.0, 6)
    vanish(p1, fr(sid, 25.95))
    p2 = gold("p2", "GANDUM", (0, -1.2, 4.6), .72)
    stamp_in(p2, fr(sid, 26.09), 1.0, 6)
    neon_cam(sid, 24.55, 27.08, 2.6, 12.0, (-95, -86))
    A_["WH"] = (wh, (0, 0, 3.0))


def i11(n, A_):
    """Gandumnya 100% impor: dari atas laut — kapal curah raksasa merapat di dermaga, crane portal membongkar,
    kapal tunda; pelat merah 100% IMPOR; kartu berita Databoks muncul di atas kapal."""
    sid = "I11"
    info = kota(n)
    sx, sy = WI.SHIP_C
    az = -132
    p1 = red("p1", "100% IMPOR", (sx - 8, sy - 6, 26), 4.2, face(az))
    stamp_in(p1, fr(sid, 28.82), 1.0, 7)
    nw = G.img_plane("nw", "nw_gandum", w=34.0, loc=(sx - 8, sy - 6, 34.5), rot_z=face(az), em=.95)
    pop_in(nw, fr(sid, 29.6), 1.0, 9)
    for k, (gx, gy, gz) in enumerate(info["port"]["grab"]):
        gr = W.MB(f"gr{k}")
        gr.box(-1.1, -1.1, 0, 1.1, 1.1, 1.8, "crane_y2")
        go = gr.build((gx, gy, gz))
        for c in range(3):
            f0 = fr(sid, 27.2 + k * .6 + c * 1.2)
            anim(go, "location", f0, f0 + 10, (gx, gy, gz), (gx, gy + 18, gz + 6), "inout")
            anim(go, "location", f0 + 10, f0 + 18, (gx, gy + 18, gz + 6), (gx, gy, gz), "inout")
    camera(sid, [(27.08, (sx - 20, sy - 20, 0), -150, 30, 190), (29.0, (sx - 10, sy - 8, 8), -138, 24, 120),
                 (30.80, (sx - 6, sy - 2, 12), -130, 20, 96)], lens=24)
    A_["SH"] = (info["port"]["ship"], (0, 0, 10))


def i12(n, A_):
    """11 juta ton setahun, dibayar pakai dolar: deret SILO GANDUM + pabrik tepung dari dekat; koin dolar hijau
    mengalir dari silo ke kapal; pelat 11 JUTA TON / TAHUN + BAYAR PAKAI DOLAR."""
    sid = "I12"
    info = kota(n)
    px, py, pz = info["port"]["silos"]
    az = -104
    p1 = gold("p1", "11 JUTA TON / TAHUN", (px - 4, py - 22, pz + 10), 3.0, face(az))
    stamp_in(p1, fr(sid, 31.80), 1.0, 7)
    p2 = green("p2", "BAYAR PAKAI DOLAR", (px - 4, py - 22, pz + 4), 2.6, face(az))
    stamp_in(p2, fr(sid, 33.82), 1.0, 7)
    usd_arc("u", sid, 33.9, 14, (px, py - 8, pz - 6), (WI.SHIP_C[0] - 10, WI.SHIP_C[1], 12), .06, 3.2, 18.0, 5, 22)
    camera(sid, [(30.80, (px - 10, py - 20, 10), -112, 22, 120), (32.8, (px - 6, py - 22, 14), -106, 18, 96),
                 (34.72, (px - 4, py - 24, 16), -100, 16, 84)], lens=24)
    A_["SI"] = (p1, (0, 0, 0))


def i13(n, A_):
    """Kurs sekarang 18.200: papan LED KURS USD/IDR raksasa di plaza (dekat gedung BI); kartu berita KONTAN rekor
    rupiah; pelat merah RUPIAH MELEMAH."""
    sid = "I13"
    info = kota(n)
    cx, cy, cz = info["kurs"]["center"]
    az = -98
    nw = G.img_plane("nw", "nw_kurs", w=22.0, loc=(cx + 2, cy - 14, G0 + 1.0), rot_z=face(az) - .12, em=.95)
    pop_in(nw, fr(sid, 36.8), 1.0, 9)
    p1 = red("p1", "US$1 = Rp18.200+", (cx, cy - 6, cz + 11.5), 2.2, face(az))
    stamp_in(p1, fr(sid, 36.33), 1.0, 7)
    camera(sid, [(34.72, (cx - 20, cy - 10, 10), -112, 22, 110), (36.4, (cx, cy - 6, 14), -100, 10, 64),
                 (38.50, (cx + 1, cy - 6, 13), -96, 8, 56)], lens=24)
    A_["KB"] = (info["kurs"]["img"], (0, 0, 7.5))


def i14(n, A_):
    """setiap rupiah melemah seribu: timbangan solid — piring kiri tumpukan koin rupiah, kanan koin dolar; piring
    dolar turun berat; pelat RUPIAH -Rp1.000."""
    sid = "I14"
    neon(rig_c=(0, 0, 2.8), rig_s=1.6)
    bl = B.balance("bl", (0, .4, 0), 2.1, 3.6, .9)
    for ob in bl["root"].children_recursive:
        if ob.type == "MESH":
            V.glow(ob, {"n_gold": .35, "n_cyan": .3})
    bl["set"](fr(sid, 39.6), 0.0)
    bl["set"](fr(sid, 40.21) + 8, .22)
    lc = W.MB("rp")
    for k in range(4):
        lc.cyl(0, 0, k * .16, k * .16 + .14, .55, "coin_g", n=16)
    lo = lc.build((0, 0, 0))
    lo.parent = bl["pans"][0]
    lo.location = (0, 0, .02)
    uc = W.MB("us")
    for k in range(7):
        uc.cyl(0, 0, k * .16, k * .16 + .14, .55, "usd", n=16)
    uo = uc.build((0, 0, 0))
    uo.parent = bl["pans"][1]
    uo.location = (0, 0, .02)
    tL = blue("tL", "Rp", (-2.1, -.6, 4.4), .34)
    tR = green("tR", "US$", (2.1, -.6, 4.4), .34)
    for o in (tL, tR):
        pop_in(o, fr(sid, 38.7), 1.0, 6)
    p1 = red("p1", "RUPIAH -Rp1.000", (0, -1.0, 5.4), .44)
    stamp_in(p1, fr(sid, 40.21), 1.0, 6)
    neon_cam(sid, 38.50, 41.10, 2.8, 12.6, (-86, -94))
    A_["BL"] = (bl["beam"], (0, 0, .5))


def i15(n, A_):
    """tagihan gandum nambah Rp3 triliun: kartu TAGIHAN GANDUM menghentak di tengah, tumpukan uang merah tumbuh di
    samping; pelat +Rp3 TRILIUN."""
    sid = "I15"
    neon(rig_c=(0, 0, 2.6), rig_s=1.6)
    tg = card("tg", "tagihan", 3.4, (-.6, .2, .3), .1, .95)
    slam(tg, fr(sid, 41.19), 6.0, .3, 7, 1.0)
    ped("pd", .9, "hd_red", (1.8, -.2, 0))
    segs = SG.money_bar("mb", 1.8, 8, .34, .45, 1.2)
    for k, s in enumerate(segs):
        s.location.y -= .2
        pop_in(s, fr(sid, 42.2) + 2 * k, 1.0, 5)
    p1 = red("p1", "+Rp3 TRILIUN", (.5, -1.2, 4.35), .5)
    stamp_in(p1, fr(sid, 43.03), 1.0, 6)
    neon_cam(sid, 41.10, 44.55, 2.6, 12.6, (-93, -87))
    A_["TG"] = (tg, (0, 0, 3.0))


def i16(n, A_):
    """Belum selesai: sirene merah berputar, pelat BELUM SELESAI menghentak, panggung bergetar."""
    sid = "I16"
    neon(rig_c=(0, 0, 2.4), rig_s=1.5)
    ped("pd", 1.1, "hd_red", (0, 0, 0))
    sr, li = V.siren("sr", (0, 0, .45), 1.3)
    pop_in(sr, fr(sid, 44.6), 1.0, 5)
    V.flash_siren(sr, li, 1, n_all(n), 8)
    p = red("p", "BELUM SELESAI", (0, -1.2, 3.5), .6)
    stamp_in(p, fr(sid, 44.61), 1.0, 5)
    camera(sid, [(44.55, (0, 0, 2.2), -96, 9, 10.8), (46.25, (0, 0, 2.4), -84, 9, 10.0)], lens=24)
    A_["SR"] = (sr, (0, 0, 1.0))


def i17(n, A_):
    """Indofood punya utang dalam dolar, yang ikut bengkak: balon UTANG US$ di tengah mengembang besar; kartu
    obligasi kiri, berita KONTAN kanan; pelat UTANG DOLAR -> IKUT BENGKAK."""
    sid = "I17"
    neon(rig_c=(0, 0, 2.6), rig_s=1.6)
    ob = card("ob", "obligasi", 1.5, (-2.0, 1.0, 3.6), .3, .9, sid, 46.5)
    nw = card("nw", "nw_indf", 1.0, (1.5, 1.2, 5.2), -.2, .95, sid, 48.6)
    ped("pd", .9, "hd_red", (0, 0, 0))
    lb = loan_balloon("lb", (0, -.2, .45), .55)
    pop_in(lb, fr(sid, 47.17), 1.0, 7)
    sc0 = 1.0
    for t, s1 in ((48.2, 1.25), (49.2, 1.5), (50.23, 2.05)):
        anim(lb, "scale", fr(sid, t), fr(sid, t) + 8, (sc0,) * 3, (s1,) * 3, "back")
        sc0 = s1
    p1 = red("p1", "UTANG DOLAR", (0, -1.2, 5.45), .46)
    stamp_in(p1, fr(sid, 47.17), 1.0, 6)
    p2 = gold("p2", "IKUT BENGKAK", (0, -1.3, 4.45), .44)
    stamp_in(p2, fr(sid, 50.23), 1.0, 6)
    neon_cam(sid, 46.25, 50.60, 2.6, 13.2, (-86, -94))
    A_["LB"] = (lb, (0, 0, 1.2))


def i18(n, A_):
    """Kalau kamu makan 2 bungkus sehari, setahun hampir Rp3 juta: dapur rumah — ibu memasak, panci mengepul, dua
    mangkuk mi di meja; pelat 2 BUNGKUS / HARI -> Rp2,9 JUTA / TAHUN."""
    sid = "I18"
    dp = WI.dapur(n_frames=n_all(n))
    az = -70
    rz = face(az)
    pk = [WI.pack3d(f"pk{k}", .9, (-1.0 + k * 1.3, -2.4, 3.0), rz, "pk_mie") for k in range(2)]
    for k, o in enumerate(pk):
        pop_in(o, fr(sid, 52.22) + k * 3, 1.0, 6)
    p1 = blue("p1", "2 BUNGKUS / HARI", (-.4, -2.6, 4.4), .42, rz)
    stamp_in(p1, fr(sid, 52.22), 1.0, 6)
    p2 = gold("p2", "Rp2,9 JUTA / TAHUN", (.2, -3.0, 5.5), .5, rz)
    stamp_in(p2, fr(sid, 54.44), 1.0, 6)
    camera(sid, [(50.60, (-2.4, 2.4, 1.8), -64, 24, 16.5), (53.0, (-1.4, 1.0, 2.6), -70, 21, 15.8),
                 (55.62, (-.6, -.4, 3.2), -76, 18, 15.6)], lens=24)
    A_["BW"] = (dp["bowls"][0], (0, 0, .6))


def i19(n, A_):
    """Dulu cuma Rp1,5 juta: jalan senja — warung kelontong (renceng mi, papan harga kapur 2016 Rp2.000) di samping
    warmindo; kartu berita Kompas; pelat DULU Rp1,5 JUTA."""
    sid = "I19"
    ms = WI.mie_street(n_frames=n_all(n))
    az = -78
    rz = face(az)
    p1 = blue("p1", "DULU Rp1,5 JUTA", (-6.5, -5.0, 6.4), .7, rz)
    stamp_in(p1, fr(sid, 56.03), 1.0, 6)
    nw = G.img_plane("nw", "nw_dapur", w=8.4, loc=(-6.5, -5.2, 7.9), rot_z=rz, em=.95)
    pop_in(nw, fr(sid, 55.7), 1.0, 8)
    camera(sid, [(55.62, (-10.0, -1.0, 3.4), -72, 11, 25.0), (57.10, (-6.0, -1.5, 4.4), -84, 12, 27.0)], lens=24)
    A_["KL"] = (ms["kl"]["board"], (0, 0, 1.0))


# ================================================================== PELAJARAN
def i20(n, A_):
    """Pelajarannya: pelat emas PELAJARAN menghentak di atas cakram, lencana berputar."""
    sid = "I20"
    neon(rig_c=(0, 0, 2.4), rig_s=1.5)
    ped("pd", 1.2, "hd_gold", (0, 0, 0))
    bl = W.MB("bl")                                       # bohlam ide (emisi lembut, tidak silau)
    bl.cyl(0, 0, 1.0, 1.55, .42, "il_chrome", n=14, r_top=.52)
    for k in range(3):
        bl.cyl(0, 0, 1.05 + k * .16, 1.13 + k * .16, .46, "il_steel", n=14)
    bd = bl.build((0, 0, .45))
    pop_in(bd, fr(sid, 57.2), 1.0, 7)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=32, ring_count=16, location=(0, 0, 3.15))
    lo = bpy.context.active_object
    lo.name = "bl_on"
    bpy.ops.object.shade_smooth()
    lo.data.materials.append(lp.mat("n_gold", emission=1.6))
    pop_in(lo, fr(sid, 57.25), 1.0, 6)
    p = gold("p", "PELAJARAN", (0, -1.2, 3.65), .66)
    stamp_in(p, fr(sid, 57.16), 1.0, 6)
    p2 = navy("p2", "BUAT YANG JUALAN", (0, -1.2, .7), .34)
    pop_in(p2, fr(sid, 57.78), 1.0, 6)
    camera(sid, [(57.10, (0, 0, 2.4), -96, 8, 11.0), (58.52, (0, 0, 2.6), -86, 8, 10.4)], lens=24)
    A_["BD"] = (bd, (0, 0, 0))


def i21(n, A_):
    """bahan baku nyambung ke dolar — terigu, gula, susu — HPP naik diam-diam: tiga cakram (karung terigu, karung
    gula, kotak susu), label US$ menempel; batang HPP merayap naik di belakang; pelat HPP NAIK + DIAM-DIAM."""
    sid = "I21"
    neon(rig_c=(0, 0, 2.6), rig_s=1.6)
    items = []
    for k, (x, t, lab, col) in enumerate(((-2.0, 59.78, "TERIGU", "hd_blue"), (0, 60.16, "GULA", "hd_navy"),
                                          (2.0, 60.63, "SUSU", "hd_blue"))):
        ped(f"pd{k}", .8, "hd_green", (x, 0, 0))
        it = sack(f"it{k}", (x, 0, .45), lab, "sack" if k == 0 else "sugar", .75) if k < 2 else milk_box(
            f"it{k}", (x, 0, .45), .75)
        pop_in(it, fr(sid, t), 1.0, 6)
        items.append(it)
        tg = tag_usd(f"tg{k}", (x + .45, -.75, 1.55), .26)
        stamp_in(tg, fr(sid, 59.3 + k * .12) if k == 0 else fr(sid, t + .15), 1.0, 5)
        pl = sb(f"lb{k}", lab, (x, -.9, 2.35), .27, col)
        pop_in(pl, fr(sid, t), 1.0, 5)
    hb = bar("hb", (0, 2.6, 0), 4.4, "hd_red", 1.2)
    grow(hb, fr(sid, 61.73), fr(sid, 61.73) + 40)
    p1 = red("p1", "HPP NAIK", (0, -1.2, 4.4), .58)
    stamp_in(p1, fr(sid, 61.73), 1.0, 6)
    p2 = navy("p2", "DIAM-DIAM", (0, -1.2, 3.45), .4)
    stamp_in(p2, fr(sid, 62.87), 1.0, 6)
    p0 = green("p0", "IKUT DOLAR", (0, -1.0, 5.4), .4)
    pop_in(p0, fr(sid, 59.2), 1.0, 6)
    vanish(p0, fr(sid, 61.6))
    neon_cam(sid, 58.52, 64.05, 2.6, 13.6, (-84, -96))
    A_["IT"] = (items[1], (0, 0, 1.0))


def i22(n, A_):
    """Cek tiap bulan: kalender 12 bulan di tengah (centang); pelat hijau CEK TIAP BULAN."""
    sid = "I22"
    neon(rig_c=(0, 0, 2.6), rig_s=1.5)
    cl = card("cl", "cal12", 3.6, (0, .2, .4), 0.0, .95)
    slam(cl, fr(sid, 64.13), 6.0, .4, 7, 1.0)
    ok = L.checkmark("ok", (1.9, -.5, 3.6), .55)
    pop_in(ok, fr(sid, 64.6), .7, 7)
    p = green("p", "CEK TIAP BULAN", (0, -1.2, 4.6), .46)
    stamp_in(p, fr(sid, 64.13), 1.0, 6)
    camera(sid, [(64.05, (0, 0, 2.6), -94, 7, 11.6), (65.52, (0, 0, 2.6), -86, 7, 11.0)], lens=24)
    A_["CL"] = (cl, (0, 0, 2.0))


def i23(n, A_):
    """Kalkulatornya ada di link bio: HP layar kalkulator HPP di cakram emas, lencana; pelat LINK DI BIO."""
    sid = "I23"
    neon(rig_c=(0, 0, 2.6), rig_s=1.5)
    ped("pd", 1.3, "hd_gold", (0, .2, 0))
    ph = SO.phone("ph", "scr_sheet", 4.3, (0, .2, .45), 0.0, sid, 65.6, n, .25)
    bd = HP.badge("bd", (1.6, -.4, 4.0), .55)
    pop_in(bd, fr(sid, 66.2), 1.0, 7)
    p0 = blue("p0", "KALKULATOR HPP", (0, -.9, 5.3), .42)
    stamp_in(p0, fr(sid, 65.6), 1.0, 6)
    lb = gold("lb", "LINK DI BIO", (0, -.9, 1.1), .5)
    stamp_in(lb, fr(sid, 66.64), 1.0, 6)
    neon_cam(sid, 65.52, 67.70, 2.8, 12.4, (-92, -88))
    A_["PH"] = (ph["root"], (0, 0, 3.6))


# ================================================================== CTA
def i24(n, A_):
    """Menurutmu salah dolar, salah pabrik, atau salah kita yang tiap hari makan gandum?: tiga podium — koin dolar
    raksasa, pabrik mini, semangkuk mi + seikat gandum; pelat DOLAR? / PABRIK? / KITA?"""
    sid = "I24"
    neon(rig_c=(0, 0, 2.4), rig_s=1.6)
    objs = []
    for k, (x, col) in enumerate(((-2.1, "hd_green"), (0, "hd_blue"), (2.1, "hd_gold"))):
        ped(f"pd{k}", .85, col, (x, 0, 0))
    uc = usd_coin("uc", (-2.1, 0, 1.25), 1.2)
    pop_in(uc, fr(sid, 69.2), 1.0, 6)
    spin(uc, fr(sid, 69.2), n_all(n), 1.0)
    mf = mini_factory("mf", (0, 0, .45), .8)
    pop_in(mf, fr(sid, 69.97), 1.0, 6)
    so = W.MB("so")                                  # petak tanah kosong: belum bisa nanem gandum sendiri
    so.cyl(0, 0, 0, .35, .75, "dio_soil", n=20, r_top=.6)
    for k in range(5):
        so.box(-.5 + k * .25, -.5, .33, -.42 + k * .25, .5, .38, "dio_soil2")
    bw = so.build((2.1, 0, .45))
    pop_in(bw, fr(sid, 70.95), 1.0, 6)
    wh = WI.wheat_bundle("wh", (2.1, 0, .8), .55, 9, 7)
    grow(wh, fr(sid, 72.06), fr(sid, 72.06) + 12, 1.0)
    qk = V.qmark("qk", (2.9, -.3, 1.6), .45, "hd_gold", .6)
    pop_in(qk, fr(sid, 72.3), 1.0, 6)
    objs = [uc, mf, bw]
    for k, (x, body, t, f_) in enumerate(((-2.1, "DOLAR?", 69.20, green), (0, "PABRIK?", 69.97, blue),
                                          (2.1, "KITA?", 70.95, gold))):
        p = f_(f"p{k}", body, (x, -.9, 2.75), .34)
        stamp_in(p, fr(sid, t), 1.0, 6)
    p0 = red("p0", "SALAH SIAPA?", (0, -1.1, 4.3), .52)
    pop_in(p0, fr(sid, 68.4), 1.0, 6)
    neon_cam(sid, 67.70, 73.12, 2.4, 13.6, (-84, -96))
    A_["MF"] = (objs[1], (0, 0, 1.0))


def i25(n, A_):
    """Tulis di komen: HP raksasa dengan gelembung komentar menumpuk; pelat TULIS DI KOMEN."""
    sid = "I25"
    neon(rig_c=(0, 0, 2.6), rig_s=1.5)
    ped("pd", 1.2, "hd_blue", (0, .3, 0))
    bb = W.MB("bb")                                       # gelembung komentar 3D putih + titik-titik
    L.rbox(bb, -1.1, -.25, .9, 1.1, .25, 2.3, "c_white", c=.4)
    bb.prism_y([(-.6, .95), (-.1, .95), (-.75, .45)], -.2, .2, "c_white")
    for k in range(3):
        bb.box(-.55 + k * .5, -.3, 1.48, -.35 + k * .5, -.24, 1.68, "hd_ink")
    bo = bb.build((0, .3, .45 - .45))
    pop_in(bo, fr(sid, 73.15), 1.0, 6)
    for k, (body, col, x, z) in enumerate((("DOLAR!", "hd_green", -1.9, 3.3), ("PABRIK!", "hd_blue", 1.9, 2.7),
                                           ("KITA!", "hd_gold", -1.7, .9))):
        b = sb(f"b{k}", body, (x, -.4, z), .34, col)
        pop_in(b, fr(sid, 73.3) + 4 * k, 1.0, 6)
    p = blue("p", "TULIS DI KOMEN", (0, -1.2, 4.5), .5)
    stamp_in(p, fr(sid, 73.20), 1.0, 6)
    camera(sid, [(73.12, (0, 0, 2.6), -94, 8, 11.4), (74.40, (0, 0, 2.6), -88, 8, 10.8)], lens=24)
    A_["P"] = (p, (0, 0, .4))


def i26(n, A_):
    """Follow, fren: dari warmindo di Jalan UMKM kamera naik mundur jauh sampai seluruh kota + laut + pelabuhan
    gandum + pabrik terlihat."""
    sid = "I26"
    info = kota(n)
    wm = [s for s in info["shops"] if s["kind"] == "warung"][0]
    cx, cy = wm["cx"], Q.ROW_N
    camera(sid, [(74.40, (cx, cy - 4, 4.0), -94, 14, 34), (75.4, (cx + 30, cy - 30, 8.0), -100, 34, 180),
                 (76.6, (50, -40, 4.0), -104, 46, 600)], lens=24)
    an = bpy.data.objects.new("wm_anchor", None)
    lp._link(an)
    an.location = (cx, cy, G0 + 4.0)
    A_["WM"] = (an, (0, 0, 0))


SCENES = {f"I{i:02d}": globals()[f"i{i:02d}"] for i in range(1, 27)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
