"""Iklan story IG (hard selling) "Kalkulator HPP / COGS" — Bedah Angka Usaha. 9:16, 26,9 detik.
Studio krem-emas ala katalog produk: es teh jumbo Rp5.000 laku keras -> modal per gelas Rp1.800 -> untung Rp3.200
-> tapi ada sewa, gaji, listrik (Rp125rb/hari) -> harus jual 39 gelas cuma buat balik nol -> laptop berisi template
-> CTA ketuk link.

  PSB_TEX=DIR python3 render/scenes_hpp.py -- --scene H01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import math
import os
import random
import sys

import bpy  # noqa: F401

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lowpoly as lp  # noqa: E402,F401
import world as W  # noqa: E402
import world_psb as P  # noqa: E402,F401   (set G.TEX dari PSB_TEX)
import world_gta as G  # noqa: E402,F401
import world_laundry as L  # noqa: E402
import world_vap as V  # noqa: E402
import world_ctd as C  # noqa: E402
import world_hdh as D  # noqa: E402
import world_hotel as H_  # noqa: E402
import world_hpp as HP  # noqa: E402
import scenes_nkh as K  # noqa: E402
from scenes_nkh import TAIL, anim, arc_move, key, pop_in  # noqa: E402,F401

TIMELINE = [("H01", 0.00), ("H02", 4.30), ("H03", 7.40), ("H04", 11.05), ("H05", 14.10), ("H06", 19.95),
            ("H07", 23.35)]
END_T = 26.9
CITY = {s for s, _ in TIMELINE}          # semua adegan pakai lampu siang (bukan neon)
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def sign(name, body, loc, size=.4, fill="hp_gold", txt="hd_white", em=.35, txt_em=.8, **kw):
    kw.setdefault("edge", "hp_white")
    return D.plate_sign(name, body, loc, size, fill, txt, em=em, txt_em=txt_em, **kw)


def set_(rig=True):
    HP.setup_light()
    HP.studio()
    H_.glassy("hp_cupg", .22)
    H_.glassy("hp_ice", .55)


def slam(ob, f, s=1.0, dur=6):
    key(ob, "scale", 1, (.001,) * 3)
    key(ob, "scale", f - 1, (.001,) * 3)
    key(ob, "scale", f, (2.2 * s,) * 3)
    anim(ob, "scale", f, f + dur, (2.2 * s,) * 3, (s, s, s), "in")


def drop(ob, f, z_from, z_to, dur=8):
    x, y = ob.location.x, ob.location.y
    s = ob.scale.x
    key(ob, "scale", 1, (.001,) * 3)
    key(ob, "scale", f - 1, (.001,) * 3)
    key(ob, "scale", f, (s, s, s))
    key(ob, "location", 1, (x, y, z_from))
    key(ob, "location", f, (x, y, z_from))
    anim(ob, "location", f, f + dur, (x, y, z_from), (x, y, z_to), "in")
    key(ob, "scale", f + dur, (s * 1.12, s * 1.12, s * .82))
    key(ob, "scale", f + dur + 4, (s, s, s))


def bob(ob, f0, f1, amp=.08, period=40):
    z0 = ob.location.z
    for f in range(f0, f1 + 1, 4):
        key(ob, "location", f, (ob.location.x, ob.location.y, z0 + amp * math.sin(2 * math.pi * (f - f0) / period)))


def spin(ob, f0, f1, turns=1.0):
    key(ob, "rotation_euler", f0, (ob.rotation_euler.x, 0, 0))
    key(ob, "rotation_euler", f1, (ob.rotation_euler.x, 0, 2 * math.pi * turns))


def ring_pulse(name, loc, f0, n, r=1.4, key_="hp_gold", period=20):
    """cincin tipis mengembang lalu hilang berulang (dekor 'tap')."""
    for k in range(3):
        rg = V.ring_obj(f"{name}{k}", loc, r, .06, key_, 1.6)
        for c in range(0, 6):
            a = f0 + k * period // 3 + c * period
            if a > n:
                break
            key(rg, "scale", 1, (.001,) * 3)
            key(rg, "scale", a, (.3, .3, .3))
            key(rg, "scale", a + period - 1, (1.4, 1.4, 1.4))
            key(rg, "scale", a + period, (.001,) * 3)


# ================================================================== H01: es teh jumbo laku keras
def h01(n, A):
    """Es teh jumbo Rp5.000, laku keras di mana-mana: gerobak + antrean; gerobak lain bermunculan di belakang."""
    sid = "H01"
    set_()
    HP.booth("bt", (0, 0, 0), 0.0, 1.0)
    looks = ["mahasiswa", "hijab", "cowok", "cewek", "pekerja", "hijab2"]
    for k, (x, y, r) in enumerate(((-.6, -2.3, 0), (.5, -3.3, .2), (-.3, -4.3, -.1), (1.0, -5.0, .3))):
        p = L.character(f"cu{k}", looks[k], (x, y, 0), r + math.pi, 1.25, "phone" if k % 2 else None)
        L.pose(p, "stand")
    pr = sign("pr", "Rp5.000", (1.7, -1.4, 4.3), .55, "hp_gold", "hp_ink", txt_em=.2)
    slam(pr, fr(sid, 1.35))
    rnd = random.Random(4)
    spots = [(-7.5, 7, .9, .25), (7.2, 6.5, .9, -.25), (-13, 3, .85, .45), (13, 2.5, .85, -.45), (-3.5, 13, .8, .1),
             (4.5, 14, .8, -.1)]
    for k, (x, y, s, rz) in enumerate(spots):
        b = HP.booth(f"bb{k}", (x, y, 0), rz, s, cups=2)
        pop_in(b, fr(sid, 2.9 + .18 * k), s, 7)
        for j in range(2):
            q = L.character(f"bq{k}_{j}", looks[(k + j) % 6], (x + rnd.uniform(-.8, .8), y - 2.2 - 1.1 * j, 0),
                            rz + math.pi + rnd.uniform(-.3, .3), 1.2 * s)
            pop_in(q["body"], fr(sid, 3.0 + .18 * k), 1.2 * s, 7)
    camera(sid, [(0.0, (0, -1, 2.6), -104, 16, 15.5), (1.6, (0, -1, 3.0), -92, 9, 12.4),
                 (2.9, (0, 0, 3.0), -90, 11, 14.0), (4.3, (0, 2, 3.4), -86, 17, 22.0)], lens=24)


# ================================================================== H02: modal Rp1.800
def h02(n, A):
    """Modal per gelasnya cuma Rp1.800: gelas jumbo di alas; rincian biaya muncul satu per satu; total MODAL."""
    sid = "H02"
    set_()
    HP.pedestal("pd", 1.7, (-1.45, 0, 0))
    c = HP.cup("cup", 1.45, (-1.45, 0, .45))
    pop_in(c, 1, 1.0, 8)
    key(c, "rotation_euler", 1, (0, 0, -.3))
    key(c, "rotation_euler", n_all(n), (0, 0, .35))
    items = [("Teh Rp200", 4.7, 4.6), ("Gula Rp400", 3.85, 4.85), ("Es Rp300", 3.0, 5.1), ("Cup+tutup Rp900", 2.15, 5.35)]
    for k, (body, z, t) in enumerate(items):
        tg = sign(f"it{k}", body, (1.4, -.9, z), .3, "hp_white", "hp_ink", em=.15, txt_em=.1, edge="hp_gold")
        f0 = fr(sid, t)
        key(tg, "scale", 1, (.001,) * 3)
        key(tg, "scale", f0 - 1, (.001,) * 3)
        arc_move(tg, f0, f0 + 6, (-1.45, -.9, 3.0), (1.4, -.9, z), .6, "out")
        key(tg, "scale", f0, (.4, .4, .4))
        key(tg, "scale", f0 + 6, (1, 1, 1))
    tot = sign("tot", "MODAL Rp1.800", (0, -1.3, 5.6), .46, "hp_green", "hd_white", em=.3, txt_em=.9)
    slam(tot, fr(sid, 5.8))
    camera(sid, [(4.30, (0, 0, 3.5), -82, 7, 13.4), (5.8, (0, 0, 3.5), -90, 6, 13.2), (7.4, (0, 0, 3.5), -93, 6, 13.2)],
           lens=24)


# ================================================================== H03: untung Rp3.200
def h03(n, A):
    """Untung Rp3.000-an, kelihatan gede kan?: tumpukan koin tumbuh, panah naik hijau, pemilik bersorak."""
    sid = "H03"
    set_()
    HP.pedestal("pd", 1.6, (0, .3, 0))
    st = HP.coin_stack("cs", 13, (0, .3, .45), 1.45)
    cs = list(st.children)
    for i, c in enumerate(sorted(cs, key=lambda o: o.location.z)):
        f0 = fr(sid, 7.55) + i * 2
        z = c.location.z
        key(c, "location", 1, (0, 0, z + 6))
        key(c, "location", f0, (0, 0, z + 6))
        key(c, "scale", 1, (.001,) * 3)
        key(c, "scale", f0 - 1, (.001,) * 3)
        key(c, "scale", f0, (1, 1, 1))
        anim(c, "location", f0, f0 + 5, (0, 0, z + 6), (0, 0, z), "in")
    ar = C.arrow_up("ar", 1.1, "hp_green2")
    ar.location = (2.25, .2, .3)
    pop_in(ar, fr(sid, 8.5), 1.0, 7)
    bob(ar, fr(sid, 8.8), n_all(n), .12, 30)
    up = sign("up", "UNTUNG Rp3.200", (0, -1.2, 4.75), .42, "hp_green2", "hd_white", em=.3, txt_em=.9)
    slam(up, fr(sid, 8.45))
    sub = sign("sb", "per gelas", (0, -1.25, 4.15), .26, "hp_white", "hp_ink", em=.1, txt_em=.1, edge="hp_gold")
    pop_in(sub, fr(sid, 8.9), 1.0, 6)
    ow = L.character("ow", "owner", (-2.35, .2, 0), .25, 1.35)
    L.pose(ow, "stand")
    L.pose(ow, "stand", fr(sid, 9.4))
    L.pose(ow, "cheer", fr(sid, 9.7))
    camera(sid, [(7.40, (0, 0, 3.0), -98, 9, 13.6), (9.5, (0, 0, 3.1), -90, 7, 12.6), (11.05, (0, 0, 3.1), -84, 6, 11.6)],
           lens=24)


# ================================================================== H04: sewa, gaji, listrik
def h04(n, A):
    """Tapi ada sewa, gaji, dan listrik: tiga beban jatuh menghantam; koin menyusut; label biaya merah per hari."""
    sid = "H04"
    set_()
    HP.pedestal("pd", 1.5, (0, 2.2, 0))
    st = HP.coin_stack("cs", 13, (0, 2.2, .45), 1.3)
    hits = [11.75, 12.45, 13.15]
    sz = [1.0, .72, .48, .26]
    key(st, "scale", 1, (1, 1, 1))
    for k, t in enumerate(hits):
        f = fr(sid, t) + 7
        key(st, "scale", f, (1, 1, sz[k]))
        key(st, "scale", f + 3, (1.06, 1.06, sz[k + 1] * .9))
        key(st, "scale", f + 6, (1, 1, sz[k + 1]))
    sh = HP.mini_shop("sw", (-2.0, -.3, 0), 1.0)
    drop(sh, fr(sid, hits[0]), 9, 0)
    wk = L.character("wk", "pekerja", (0, -.6, 0), 0.0, 1.3)
    L.pose(wk, "stand")
    drop(wk["body"], fr(sid, hits[1]), 9, 0)
    bl = HP.bulb("lb", (2.0, -.3, 0), 1.0, 2.6)
    drop(bl, fr(sid, hits[2]), 9, 0)
    for k, (body, x, z) in enumerate((("SEWA Rp50rb", 0, 4.45), ("GAJI Rp60rb", 0, 3.75),
                                       ("LISTRIK Rp15rb", 0, 3.05))):
        tg = sign(f"tg{k}", body, (x, -1.4, z), .36, "hp_red", "hd_white", em=.3, txt_em=.9)
        pop_in(tg, fr(sid, hits[k]) + 8, 1.0, 6)
    tot = sign("tot", "Rp125rb / hari", (0, -1.5, 5.3), .44, "hp_ink", "hd_white", em=.2, txt_em=.9,
               edge="hp_gold")
    slam(tot, fr(sid, 13.55))
    camera(sid, [(11.05, (0, 0, 3.0), -86, 8, 12.8), (12.4, (0, 0, 3.0), -90, 7, 12.8), (14.1, (0, 0, 3.1), -94, 7, 13.2)],
           lens=24)


# ================================================================== H05: 39 gelas buat balik nol
def h05(n, A):
    """Kamu harus jual 39 gelas sehari, cuma buat balik nol: 39 gelas muncul berbaris; plat UNTUNG Rp0."""
    sid = "H05"
    set_()
    mb = W.MB("tbl")
    L.rbox(mb, -3.3, -2.6, 0, 3.3, 3.2, .35, "hp_white", c=.3)
    mb.box(-3.36, -2.66, .28, 3.36, 3.26, .38, "hp_gold")
    mb.build()
    cols, f0, f1 = 7, fr(sid, 15.45), fr(sid, 17.05)
    rnd = random.Random(9)
    for i in range(39):
        r, c = divmod(i, cols)
        x = (c - (cols - 1) / 2) * .9
        y = 2.5 - r * .95
        cp = HP.cup(f"g{i}", .46, (x, y, .38), label=False, rnd=rnd)
        f = f0 + int((f1 - f0) * i / 38)
        key(cp, "scale", 1, (.001,) * 3)
        key(cp, "scale", f - 1, (.001,) * 3)
        key(cp, "scale", f, (1.35, 1.35, 1.35))
        key(cp, "scale", f + 4, (1, 1, 1))
    z0 = sign("z0", "UNTUNG = Rp0", (0, -2.4, 3.05), .46, "hp_red", "hd_white", em=.35, txt_em=.9)
    slam(z0, fr(sid, 19.15))
    camera(sid, [(14.10, (0, .6, 2.2), -90, 30, 13.0), (16.2, (0, .4, 2.3), -90, 26, 11.8),
                 (18.3, (0, .2, 2.5), -90, 22, 12.8), (19.95, (0, .0, 2.7), -90, 18, 13.4)], lens=24)


# ================================================================== H06: template
def h06(n, A):
    """Saya hitung pakai template ini: laptop terbuka di alas tinggi, layar sheet asli; badge Google Sheets."""
    sid = "H06"
    set_()
    mb = W.MB("pd")
    mb.cyl(0, 0, 0, 1.2, 3.1, "hp_white", n=56)
    mb.cyl(0, 0, 1.14, 1.24, 3.16, "hp_gold", n=56)
    mb.build((0, .3, 0))
    lap, lid = HP.laptop("lap", (0, .3, 1.24), 1.0, em=1.0, img="scr_esteh")
    f0 = fr(sid, 20.15)
    key(lid, "rotation_euler", 1, (math.pi / 2 - .02, 0, 0))
    key(lid, "rotation_euler", f0, (math.pi / 2 - .02, 0, 0))
    anim(lid, "rotation_euler", f0, f0 + 16, (math.pi / 2 - .02, 0, 0), (-(1.83 - math.pi / 2), 0, 0), "out")
    bd = HP.badge("gs", (1.75, -.9, 4.85), .62, .55)
    pop_in(bd, fr(sid, 21.0), 1.0, 8)
    bob(bd, fr(sid, 21.3), n_all(n), .1, 44)
    tt = sign("tt", "KALKULATOR HPP", (-.7, -.9, 4.6), .34, "hp_gold", "hp_ink", em=.3, txt_em=.2)
    pop_in(tt, fr(sid, 21.6), 1.0, 7)
    camera(sid, [(19.95, (0, .3, 3.1), -80, 14, 12.0), (21.4, (0, .5, 3.25), -90, 9, 11.4),
                 (23.35, (0, .6, 3.3), -93, 7, 10.8)], lens=24)


# ================================================================== H07: CTA
def h07(n, A):
    """Ketuk linknya, hitung punyamu: laptop berisi template di alas tinggi; tombol KETUK LINK berdenyut,
    panah turun memantul (ke tombol CTA iklan di bawah)."""
    sid = "H07"
    set_()
    mb = W.MB("pd")
    mb.cyl(0, 0, 0, 2.3, 3.1, "hp_white", n=56)
    mb.cyl(0, 0, 2.24, 2.34, 3.16, "hp_gold", n=56)
    mb.build((0, 1.6, 0))
    HP.laptop("lap", (0, 1.6, 2.34), .95, em=1.0)
    bd = HP.badge("gs", (2.0, .2, 5.55), .55, .55)
    bob(bd, 1, n_all(n), .08, 44)
    bt = sign("bt", "KETUK LINK", (0, -1.6, 1.75), .55, "hp_green2", "hd_white", em=.35, txt_em=1.0)
    slam(bt, fr(sid, 23.5))
    for f in range(fr(sid, 23.5) + 8, n_all(n), 16):
        key(bt, "scale", f, (1, 1, 1))
        key(bt, "scale", f + 5, (1.07, 1.07, 1.07))
        key(bt, "scale", f + 10, (1, 1, 1))
    am = W.MB("arw")
    am.prism_y([(-.3, .5), (.3, .5), (.3, 0), (.65, 0), (0, -.65), (-.65, 0), (-.3, 0)], -.12, .12, "hp_gold")
    aw = am.build()
    aw.location = (0, -1.7, 1.15)
    pop_in(aw, fr(sid, 23.9), 1.0, 6)
    for f in range(fr(sid, 23.9) + 6, n_all(n), 14):
        key(aw, "location", f, (0, -1.7, 1.15))
        key(aw, "location", f + 7, (0, -1.7, .85))
    camera(sid, [(23.35, (0, .8, 3.3), -88, 9, 12.8), (26.9, (0, .8, 3.3), -92, 8, 12.2)], lens=24)


SCENES = {f"H{i:02d}": globals()[f"h{i:02d}"] for i in range(1, 8)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
