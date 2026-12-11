"""Dunia video "Gorengan, tepung & bisnis yang dekat kekuasaan" (TPG).
Kota diorama TERLUAS sejauh ini (412 x 374 m), BOLD non-neon (bingkai tanah tebal, latar gelap hangat):
  - Selatan : LAUT + PELABUHAN GANDUM (kapal curah, crane, silo, PABRIK TEPUNG dengan papan teks BOGASARI);
              garis pelampung impor dengan SATU gerbang berpapan teks BULOG; kapal-kapal lain menunggu di luar;
              GUDANG BULOG di tepi dermaga.
  - Tengah  : Jalan UMKM (toko tepung & sembako + pangkalan GEROBAK GORENGAN), ISTANA (ilustrasi generik
              neoklasik), BURSA (papan LED), menara BANK (papan teks BCA), gedung BPPN, CBD padat.
  - Timur   : kampung dengan POS RONDA (bapak-bapak duduk, asap rokok kretek), lahan industri kosong (tempat pabrik
              tepung lain bermunculan) + PABRIK ROKOK KRETEK bercerobong.
  - Utara   : bukit TERASERING KEBUN CENGKEH, lapak jemur cengkeh di terpal biru, petani bercaping, kompleks BPPC.
Gerobak gorengan mengikuti referensi umum gerobak kaki lima: kabinet aluminium + etalase kaca bertulisan GORENGAN,
dua roda + kaki, sayap samping berisi kompor + wajan besar + tirisan kawat, tabung gas melon hijau di bawah, payung
besar. Nama lembaga/perusahaan hanya teks biasa; tokoh nyata TIDAK digambarkan (hanya teks pada pelat di adegan).
"""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_ctd as C  # noqa: E402
import world_gta as G  # noqa: E402
import world_hotel as H  # noqa: E402
import world_laundry as L  # noqa: E402
import world_prk as R  # noqa: E402
import world_tahu as T  # noqa: E402
import world_vap as V  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_ggm as GG  # noqa: E402
import world_amdk as A  # noqa: E402
import world_idm as I  # noqa: E402
import world_kcf as WK  # noqa: E402

G0 = Q.G0
X0, XE = Q.X0, GG.XE
YS, QUAY_Y, Y1, YN = I.YS, I.QUAY_Y, Q.Y1, 196.0
NROAD = (104.0, 110.0)                               # jalan utara (sumbu x) di kaki bukit cengkeh
ISTANA_C = (-40.0, 42.0)                             # muka istana di y=34 (menghadap -y)
BURSA_C = (34.0, 30.0)                               # muka bursa y=23
BCA_C = (70.0, 50.0)
BPPN_C = (124.0, 30.0)
BULOG = (110.0, 150.0, -116.0, -100.0)               # gudang bulog (x0, x1, y0, y1)
BUOY_X = 152.0                                       # garis pelampung impor (sumbu y di laut)
GATE_Y = (-148.0, -134.0)                            # bukaan gerbang BULOG
POS_C = (166.0, -36.0)                               # pos ronda (muka menghadap -x ke avenue timur)
BPPC_C = (46.0, 120.0)
KRETEK_C = (222.0, 88.0)
MILL_SPOTS = [(184.0, 34.0), (210.0, 34.0), (236.0, 34.0), (197.0, 56.0), (223.0, 56.0)]
HERO_IDX = 3                                         # deret utara Jalan UMKM: toko tepung + pangkalan gorengan

lp.PAL.update({
    # gorengan & gerobak
    "gr_bakwan": "#C98A3A", "gr_bakwan2": "#A86A25", "gr_tempe": "#D9A04E", "gr_tahu": "#D7A548", "gr_pisang": "#E2A947",
    "gr_alu": "#C9CED6", "gr_alu2": "#9CA3AD", "gr_panel": "#F2F4F6", "gr_stripe": "#1F6FD1", "gr_stripe2": "#E23A2C",
    "gr_glass": "#CFE6F2", "gr_wok": "#2B2D31", "gr_oil": "#E8B341", "gr_gas": "#3FA34D", "gr_wheel": "#1E1F22",
    "gr_umb": "#D9352B", "gr_umb2": "#F6F1E7", "gr_wood": "#9A6A3E", "gr_tray": "#DADFE5", "gr_sign": "#FFF6DC",
    "gr_chair_r": "#D8342A", "gr_chair_b": "#2765C9", "gr_chair_g": "#2E9A55", "caping": "#D9B56A", "peci": "#16161A",
    "sarung1": "#6B2E3A", "sarung2": "#2F4F7A", "sarung3": "#3E6B3A", "smoke": "#E4E4E4",
    # istana, bursa, bank, bppn
    "is_white": "#F6F3EC", "is_cream": "#E9E0CC", "is_base": "#D6CBB4", "is_roof": "#8C8577", "is_gold": "#C9A043",
    "is_lawn": "#5FA548", "is_lawn2": "#4E9440", "is_path": "#E6DCC6", "is_fence": "#2A2C30", "is_water": "#4C8FD0",
    "bs_glass": "#2E5A86", "bs_frame": "#E1E3E6", "bs_led": "#0B0F1B", "bk_glass": "#22508C", "bk_band": "#F2F3F5",
    "bp_wall": "#B8BCC2", "bp_dark": "#4A4F57",
    # bulog, pelampung
    "bl_wall": "#EDE2BF", "bl_roof": "#5E7B6A", "bl_door": "#7A6A52", "buoy": "#F0602A", "buoy2": "#F6F6F2",
    "gate_r": "#B22A2A",
    # cengkeh & kretek
    "fm_terr1": "#6FAA4C", "fm_terr2": "#5E9A42", "fm_soil": "#8A6A45", "cl_leaf": "#2F6E3A", "cl_leaf2": "#3D7F44",
    "cl_trunk": "#6B4A2E", "clove": "#8E3A22", "clove2": "#B9542E", "tarp": "#2F6FC4", "kr_wall": "#E7D9C0",
    "kr_roof": "#8B3A2A", "kr_chim": "#B7553A", "bppc_wall": "#E4E0D4", "bppc_band": "#2E5A3A",
    # pabrik tepung lain
    "ml_wall": "#F1EFEA", "ml_band1": "#2E6FC4", "ml_band2": "#2E9A55", "ml_band3": "#E08A1E", "ml_band4": "#7A4FB8",
    "ml_band5": "#D23A3A",
    # latar
    "tp_ground": "#22160F", "dio_soil": "#7A5638", "dio_soil2": "#5E412A", "dio_base": "#3A2819", "dio_edge": "#2A1C12",
})

LOOK_SELLER = [
    dict(skin="skin2", top="c_white", sleeve="c_white", bottom="c_navy", shoe="shoe_dk", hair="cap", hair_col="peci",
         acc=()),
    dict(skin="skin3", top="c_olive", sleeve="c_olive", bottom="c_grey", shoe="shoe_dk", hair="short",
         hair_col="hair_blk", acc=()),
    dict(skin="skin1", top="c_coral", sleeve="c_coral", bottom="c_black", shoe="shoe_dk", hair="hijab",
         hair_col="hij_navy", acc=()),
]
BUYERS = ["mahasiswa", "hijab", "cewek", "cowok", "hijab2", "bapak", "staf", "pekerja"]


def _text(name, body, loc, size, key="hd_white", em=0.0, rot=(math.pi / 2, 0, 0), depth=.1):
    return H.text(name, body, size, key, depth=depth, loc=loc, rot=rot, emission=em)


def _root(name, loc=(0, 0, 0), rot_z=0.0):
    r = bpy.data.objects.new(name, None)
    lp._link(r)
    r.location = loc
    r.rotation_euler.z = rot_z
    return r


# ================================================================== GORENGAN & GEROBAK
def gorengan_pile(mb, x0, x1, y0, y1, z, rnd, n=14):
    """tumpukan gorengan campur di nampan: bakwan (cakram bergerigi), tempe (persegi), tahu isi, pisang goreng."""
    for k in range(n):
        x = rnd.uniform(x0, x1)
        y = rnd.uniform(y0, y1)
        zz = z + rnd.uniform(0, .05)
        kind = k % 4
        if kind == 0:
            mb.cyl(x, y, zz, zz + .035, .075, "gr_bakwan" if k % 8 else "gr_bakwan2", n=7)
        elif kind == 1:
            mb.box(x - .06, y - .045, zz, x + .06, y + .045, zz + .028, "gr_tempe")
        elif kind == 2:
            mb.box(x - .045, y - .04, zz, x + .045, y + .04, zz + .055, "gr_tahu")
        else:
            mb.box(x - .085, y - .03, zz, x + .085, y + .03, zz + .035, "gr_pisang")


def gorengan_big(name, loc=(0, 0, 0), s=1.0, kind="bakwan", rot=(0, 0, 0)):
    """gorengan raksasa untuk hentakan (bakwan bergerigi berisi sayur / pisang goreng / tempe)."""
    mb = W.MB(name)
    if kind == "bakwan":
        mb.cyl(0, 0, 0, .32 * s, 1.0 * s, "gr_bakwan", n=11)
        for k in range(11):                                       # gerigi pinggir
            a = k * 2 * math.pi / 11 + .2
            mb.sphere(math.cos(a) * .95 * s, math.sin(a) * .95 * s, .16 * s, .2 * s, "gr_bakwan2", sz=.13 * s)
        for k in range(9):                                        # irisan kol & wortel
            a = k * 2.3
            r = .25 + .55 * ((k * 37) % 10) / 10
            mb.box(math.cos(a) * r * s - .1 * s, math.sin(a) * r * s - .03 * s, .3 * s, math.cos(a) * r * s + .1 * s,
                   math.sin(a) * r * s + .03 * s, .35 * s, "q_food3" if k % 3 else "q_orange")
    elif kind == "pisang":
        for k in range(5):
            mb.sphere((k - 2) * .38 * s, 0, .25 * s * (1 - abs(k - 2) * .12), .36 * s, "gr_pisang", sz=.24 * s)
    else:
        L.rbox(mb, -.8 * s, -.5 * s, 0, .8 * s, .5 * s, .22 * s, "gr_tempe", c=.1 * s)
        for k in range(14):
            mb.sphere(-.65 * s + (k % 7) * .22 * s, -.25 * s + (k // 7) * .5 * s, .22 * s, .07 * s, "gr_bakwan", sz=.03 * s)
    ob = mb.build(loc)
    ob.rotation_euler = rot
    V.glow(ob, {"gr_bakwan": .08})
    return ob


def gerobak(name, loc=(0, 0, 0), rot_z=0.0, seed=1, umbrella=True, sign=True):
    """gerobak gorengan (muka pembeli menghadap -y lokal). Return dict root, wok (x,y,z dunia lokal), front."""
    rnd = random.Random(seed)
    root = _root(name + "_root", loc, rot_z)
    mb = W.MB(name)
    w, d = 1.9, .72
    # roda sepeda (kiri) + kaki (kanan) + pegangan dorong
    for sy in (-d / 2 - .06, d / 2 + .06):
        mb.disc_y(-.55, sy + .04, .34, .34, .05, "gr_wheel", n=16)
        mb.disc_y(-.55, sy + .045, .34, .1, .07, "gr_alu2", n=8)
    mb.box(-.6, -d / 2 - .06, .3, -.5, d / 2 + .06, .38, "gr_alu2")
    for sy in (-d / 2 + .05, d / 2 - .05):
        mb.box(.75, sy - .03, 0, .81, sy + .03, .45, "gr_alu2")
    for sy in (-.22, .22):
        mb.box(-w / 2 - .6, sy - .02, .86, -w / 2, sy + .02, .9, "gr_alu2")
    # kabinet bawah: rangka aluminium + panel putih berstrip biru/merah
    mb.box(-w / 2, -d / 2, .45, w / 2, d / 2, 1.0, "gr_panel")
    mb.box(-w / 2 - .01, -d / 2 - .01, .62, w / 2 + .01, d / 2 + .01, .7, "gr_stripe")
    mb.box(-w / 2 - .01, -d / 2 - .01, .72, w / 2 + .01, d / 2 + .01, .76, "gr_stripe2")
    for x in (-w / 2, w / 2):
        for y in (-d / 2, d / 2):
            mb.box(x - .025, y - .025, .45, x + .025, y + .025, 1.68, "gr_alu")
    mb.box(-w / 2, -d / 2, .98, w / 2, d / 2, 1.02, "gr_alu")
    # etalase kaca (3 sisi + atap) + dua nampan gorengan
    mb.box(-w / 2 + .03, -d / 2, 1.02, w / 2 - .03, -d / 2 + .02, 1.6, "gr_glass")
    mb.box(-w / 2, -d / 2, 1.02, -w / 2 + .02, d / 2, 1.6, "gr_glass")
    mb.box(w / 2 - .02, -d / 2, 1.02, w / 2, d / 2, 1.6, "gr_glass")
    mb.box(-w / 2, -d / 2, 1.6, w / 2, d / 2, 1.66, "gr_alu")
    for (z, y0, y1) in ((1.02, -d / 2 + .06, d / 2 - .06), (1.3, -.05, d / 2 - .06)):
        mb.box(-w / 2 + .08, y0, z, w / 2 - .08, y1, z + .03, "gr_tray")
        gorengan_pile(mb, -w / 2 + .15, w / 2 - .15, y0 + .06, y1 - .06, z + .03, rnd, 20 if z < 1.2 else 14)
    # papan nama di atas etalase (krem, tulisan merah)
    if sign:
        mb.box(-w / 2, -d / 2 - .03, 1.66, w / 2, -d / 2 + .02, 2.0, "gr_sign")
    # sayap kanan: meja kompor + wajan + tirisan + tabung gas melon
    wx = w / 2 + .45
    mb.box(w / 2, -d / 2, .86, w / 2 + .9, d / 2, .92, "gr_alu")
    for (x, y) in ((w / 2 + .86, -d / 2 + .04), (w / 2 + .86, d / 2 - .04)):
        mb.box(x - .025, y - .025, 0, x + .025, y + .025, .86, "gr_alu2")
    mb.cyl(wx, 0, .92, 1.02, .22, "gr_wok", n=10)                         # kompor
    A.lathe(mb, wx, 0, 1.02, [(.12, 0), (.32, .1), (.4, .22)], "gr_wok", n=18)   # wajan
    mb.cyl(wx, 0, 1.16, 1.18, .33, "gr_oil", n=18)
    gorengan_pile(mb, wx - .18, wx + .18, -.15, .15, 1.18, rnd, 6)
    for k in range(7):                                                   # tirisan kawat setengah lingkar
        a = math.pi * k / 6
        x, y = wx + .25 * math.cos(a), .38 + .18 * math.sin(a) - .18
        mb.box(x - .012, y - .012, 1.24, x + .012, y + .012, 1.34, "gr_alu2")
    mb.box(wx - .25, .2, 1.24, wx + .25, .38, 1.26, "gr_alu")
    mb.sphere(wx, .05, .3, .2, "gr_gas", sz=.26)                          # tabung gas 3 kg
    mb.cyl(wx, .05, .54, .6, .06, "gr_alu2", n=8)
    for k in range(3):                                                    # botol saus/cabai + kantong plastik
        mb.cyl(-w / 2 + .2 + k * .14, -d / 2 + .15, 1.66, 1.82, .04, ("q_red", "q_orange", "q_green")[k], n=6)
    # payung besar
    if umbrella:
        mb.cyl(.2, d / 2 + .05, .45, 3.0, .03, "gr_umb2", n=6)
        A.lathe(mb, .2, d / 2 + .05, 2.55, [(1.75, 0), (0, .62)], "gr_umb", n=12)
        A.lathe(mb, .2, d / 2 + .05, 2.53, [(1.78, 0), (1.75, .02)], "gr_umb2", n=12)
    ob = mb.build(parent=root)
    V.glow(ob, {"gr_sign": .25, "gr_oil": .2, "gr_umb": .05})
    out = {"root": root, "body": ob, "wok_l": (wx, 0, 1.2), "front_l": (0, -d / 2 - .1, 1.3)}
    if sign:
        t = _text(name + "_tx", "GORENGAN", (0, -d / 2 - .05, 1.74), .19, "gr_stripe2", .15, depth=.03)
        t.parent = root
        out["sign"] = t
    return out


def _wp(root, lx, ly, lz):
    c, s = math.cos(root.rotation_euler.z), math.sin(root.rotation_euler.z)
    x0, y0, z0 = root.location
    return (x0 + lx * c - ly * s, y0 + lx * s + ly * c, z0 + lz)


def cart_stall(name, loc, rot_z=0.0, seed=1, n_frames=120, buyers=2, walkers=0, steam=True, umbrella=True):
    """gerobak + penjual menggoreng (lengan mengaduk) + pembeli + uap wajan. Muka pembeli menghadap -y lokal."""
    rnd = random.Random(seed)
    g = gerobak(name, loc, rot_z, seed, umbrella)
    root = g["root"]
    rz = root.rotation_euler.z
    sx, sy, _ = _wp(root, 1.05, .95, 0)
    s = L.character(f"{name}_sl", LOOK_SELLER[seed % 3], (sx, sy, loc[2]), rz + math.pi)
    L.pose(s, "arms_fwd")
    for f in range(1, n_frames + 1, 5):                                  # mengaduk wajan dengan serok
        s["armR"].rotation_euler = (-1.05 - .3 * math.sin(f * .45 + seed), 0, .25 * math.sin(f * .3 + seed))
        s["armR"].keyframe_insert("rotation_euler", frame=f)
        s["armL"].rotation_euler = (-1.0 - .15 * math.sin(f * .3 + seed + 1), 0, 0)
        s["armL"].keyframe_insert("rotation_euler", frame=f)
    g["seller"] = s
    if steam:
        g["steam"] = I.steam_puffs(f"{name}_st", _wp(root, 1.4, 0, 1.4), n_frames, .7, 4, seed)
    bs = []
    for k in range(buyers):
        bx, by, _ = _wp(root, -1.55 - k * .75 + rnd.uniform(-.1, .1), -.95 - .25 * k, 0)
        p = L.character(f"{name}_b{k}", BUYERS[(seed + k) % len(BUYERS)], (bx, by, loc[2]),
                        rz - .6 + rnd.uniform(-.2, .2), hold="phone" if k % 2 else None)
        if k % 2 == 0:
            L.pose(p, "point")
        bs.append(p)
    for k in range(walkers):                                             # pembeli datang berjalan ke gerobak
        a0 = _wp(root, -7.0 - 3 * k, -2.0 - k * .6, 0)
        a1 = _wp(root, -2.9 - k * .8, -1.5 - k * .3, 0)
        p = L.character(f"{name}_w{k}", BUYERS[(seed + k + 3) % len(BUYERS)], (a0[0], a0[1], loc[2]), rz)
        L.walk_to(p, [a0[:2], a1[:2]], 1 + 12 * k, speed=1.25)
        bs.append(p)
    g["buyers"] = bs
    g["front"] = _wp(root, 0, -1.6, 1.4)
    return g


def accessory(parts, kind, key_=None):
    """caping (petani) atau peci (bapak ronda) menempel di kepala karakter."""
    mb = W.MB(parts["body"].name + "_" + kind)
    if kind == "caping":
        mb.cyl(0, 0, 1.86, 2.12, .55, key_ or "caping", n=12, r_top=0)
    else:
        mb.cyl(0, 0, 1.83, 2.0, .26, key_ or "peci", n=12)
    ob = mb.build()
    ob.parent = parts["body"]
    return ob


def smoke_puffs(name, loc, n_frames, n=4, seed=1, s=.5):
    """asap rokok: bola abu-abu kecil naik pelan + membesar + hilang."""
    rnd = random.Random(seed)
    out = []
    for k in range(n):
        mb = W.MB(f"{name}{k}")
        mb.sphere(0, 0, 0, .18 * s, "smoke")
        ob = mb.build(loc)
        V.glow(ob, {"smoke": .3})
        per = 54
        off = k * per // n + rnd.randrange(6)
        for f in range(1, n_frames + 1, 3):
            u = ((f + off) % per) / per
            ob.location = (loc[0] + .3 * s * math.sin(u * 4 + k), loc[1] + .2 * s * u, loc[2] + u * 1.8 * s)
            sc = (.3 + u * 1.6) * (1 - u) * 1.8 + .001
            ob.scale = (sc, sc, sc)
            ob.keyframe_insert("location", frame=f)
            ob.keyframe_insert("scale", frame=f)
        out.append(ob)
    return out


# ================================================================== KOTA: DASAR
def base_plate():
    """dasar diorama: laut selatan + darat kota + bukit utara; bingkai tanah tebal SOLID (tanpa neon)."""
    g = W.MB("t_ground")
    g.box(X0, QUAY_Y, -3.6, XE, YN, -.3, "dio_soil")
    g.box(X0, YS, -3.6, XE, QUAY_Y, -1.0, "dio_soil")
    for z in (-1.3, -2.5):
        g.box(X0 - .02, YS - .02, z - .2, XE + .02, YN + .02, z, "dio_soil2")
    g.box(X0 + .5, YS + .5, -4.6, XE - .5, YN - .5, -3.6, "dio_base")
    g.box(X0 - 1.2, YS - 1.2, -5.4, XE + 1.2, YN + 1.2, -4.6, "dio_edge")
    g.box(X0, QUAY_Y, -.3, XE, YN, 0, "pk_ground")
    g.box(X0, QUAY_Y, 0, XE, YN, G0 - .02, "pk_grass")
    g.box(X0, YS, -1.0, XE, QUAY_Y - .6, -.88, "sea")
    g.box(X0, QUAY_Y - .6, -1.0, XE, QUAY_Y, G0, "quay2")                      # dinding dermaga
    for (b0, b1) in Q.BLV + (NROAD,):
        g.box(X0, b0, G0 - .02, XE, b1, G0, "pk_asph")
        for xx in range(int(X0), int(XE), 7):
            if not any(a0 - 1 < xx < a1 + 1 for a0, a1 in Q.AVE):
                g.box(xx, (b0 + b1) / 2 - .12, G0, xx + 3.5, (b0 + b1) / 2 + .12, G0 + .015, "pk_line")
        for yy in (b0 - 2.2, b1):
            g.box(X0, yy, G0 - .02, XE, yy + 2.2, G0 + .12, "pk_walk")
    for (a0, a1) in Q.AVE:
        g.box(a0, QUAY_Y, G0 - .02, a1, NROAD[1], G0, "pk_asph")
        for yy in range(int(QUAY_Y), int(NROAD[1]), 7):
            if not any(b0 - 1 < yy < b1 + 1 for b0, b1 in Q.BLV + (NROAD,)):
                g.box((a0 + a1) / 2 - .12, yy, G0, (a0 + a1) / 2 + .12, yy + 3.5, G0 + .015, "pk_line")
        for xx in (a0 - 2.2, a1):
            g.box(xx, QUAY_Y, G0 - .02, xx + 2.2, NROAD[0], G0 + .12, "pk_walk")
        for (b0, b1) in Q.BLV:                                               # zebra cross
            for k in range(7):
                xx = a0 + .5 + k * (a1 - a0 - 1) / 7
                for yy in (b0 - 3.6, b1 + .6):
                    g.box(xx, yy, G0, xx + .55, yy + 3.0, G0 + .02, "pk_line")
    u0, u1 = Q.UMKM
    g.box(Q.UX[0], u0, G0 - .015, Q.UX[1], u1, G0 + .005, "pk_asph")
    g.box(Q.UX[0], u1, G0 - .015, Q.UX[1], Q.ROW_N, G0 + .1, "tw_plaza")
    g.box(Q.UX[0], Q.ROW_S, G0 - .015, Q.UX[1], u0, G0 + .1, "tw_plaza")
    for xx in range(int(Q.UX[0]) + 2, int(Q.UX[1]), 6):
        if not (Q.AVE[0][0] - 2 < xx < Q.AVE[0][1] + 2):
            g.box(xx, (u0 + u1) / 2 - .1, G0 + .005, xx + 3, (u0 + u1) / 2 + .1, G0 + .02, "pk_line")
    g.box(GG.FAC_X0, GG.FAC_Y0, G0 - .015, GG.FAC_X1, GG.FAC_Y1, G0 + .02, "if_yard")
    g.box(I.PORT_X0, QUAY_Y, G0 - .015, I.PORT_X1, -64.0, G0 + .03, "quay")
    g.box(BULOG[0] - 4, QUAY_Y, G0 - .015, BULOG[1] + 4, BULOG[3] + 4, G0 + .03, "quay")
    for xx in range(int(BULOG[0]) - 2, int(I.PORT_X1), 6):
        g.box(xx, QUAY_Y + .5, G0 + .03, xx + 3, QUAY_Y + .8, G0 + .05, "bollard")
    g.build()
    sea = W.MB("t_sea_hi")                                                    # riak putih tipis
    rnd = random.Random(2)
    for k in range(200):
        x = rnd.uniform(X0 + 4, XE - 4)
        y = rnd.uniform(YS + 4, QUAY_Y - 4)
        sea.box(x, y, -.88, x + rnd.uniform(2, 6), y + .18, -.86, "foam_w")
    V.glow(sea.build(), {"foam_w": .3})
    fl = W.MB("t_floor")
    fl.box(-1200, -1200, -40.2, 1200, 1200, -40.0, "tp_ground")
    fl.build()


def set_bg(col="#24170F", strength=.8):
    sc = bpy.context.scene
    for bg in sc.world.node_tree.nodes:
        if bg.type == "BACKGROUND":
            bg.inputs["Color"].default_value = lp.hex_rgba(col)
            bg.inputs["Strength"].default_value = strength


# ================================================================== KOTA: GEDUNG PENTING
def istana():
    """istana (ilustrasi generik neoklasik): podium, gedung putih + 2 sayap, serambi 8 pilar + pedimen, taman
    rumput + air mancur + jalan setapak, pagar hitam + gerbang, 2 tiang bendera, papan teks ISTANA."""
    cx, cy = ISTANA_C
    fy = cy - 8.0                                                          # muka gedung utama
    mb = W.MB("is")
    mb.box(cx - 22, fy - 1.5, G0, cx + 22, cy + 9, G0 + 1.2, "is_base")
    mb.box(cx - 14, fy, G0 + 1.2, cx + 14, cy + 7, G0 + 10.5, "is_white")
    for sx in (-1, 1):                                                    # sayap
        mb.box(cx + sx * 14, fy + 1.5, G0 + 1.2, cx + sx * 21, cy + 6, G0 + 8.0, "is_white")
        mb.box(cx + sx * 14 - .2 * (sx < 0), fy + 1.3, G0 + 8.0, cx + sx * 21.2, cy + 6.2, G0 + 8.6, "is_cream")
        for k in range(3):
            x = cx + sx * (15.5 + k * 2.1)
            mb.box(x - .5, fy + 1.45, G0 + 2.6, x + .5, fy + 1.5, G0 + 6.4, "q_win")
    mb.box(cx - 14.3, fy - .3, G0 + 10.5, cx + 14.3, cy + 7.3, G0 + 11.2, "is_cream")
    for k in range(29):                                                   # balustrade atap
        x = cx - 14 + k
        mb.box(x - .12, fy - .2, G0 + 11.2, x + .12, fy, G0 + 12.0, "is_white")
    mb.box(cx - 14.3, fy - .3, G0 + 12.0, cx + 14.3, fy, G0 + 12.25, "is_cream")
    for k in range(6):                                                    # jendela gedung utama
        for sx in (-1, 1):
            x = cx + sx * (9.0 + k * .8) if k < 2 else None
            if x is None:
                continue
            mb.box(x - .5, fy - .05, G0 + 3, x + .5, fy, G0 + 8.4, "q_win")
    # serambi: lantai, 8 pilar, entablature, pedimen
    py0 = fy - 6.0
    mb.box(cx - 8.5, py0, G0 + 1.2, cx + 8.5, fy, G0 + 1.5, "is_cream")
    for k in range(5):                                                    # tangga
        mb.box(cx - 6 - k * .2, py0 - 1.0 - k * .55, G0, cx + 6 + k * .2, py0 - k * .55, G0 + 1.2 - k * .24, "is_base")
    for k in range(8):
        x = cx - 7.0 + k * 2.0
        mb.cyl(x, py0 + .8, G0 + 1.5, G0 + 9.6, .42, "is_white", n=12)
        mb.box(x - .55, py0 + .25, G0 + 9.6, x + .55, py0 + 1.35, G0 + 9.9, "is_cream")
    mb.box(cx - 8.4, py0, G0 + 9.9, cx + 8.4, fy, G0 + 11.0, "is_white")
    mb.box(cx - 8.6, py0 - .2, G0 + 10.9, cx + 8.6, fy, G0 + 11.3, "is_cream")
    mb.prism_y([(cx - 8.6, G0 + 11.3), (cx + 8.6, G0 + 11.3), (cx, G0 + 14.6)], py0 - .2, fy, "is_white")
    mb.prism_y([(cx - 7.4, G0 + 11.6), (cx + 7.4, G0 + 11.6), (cx, G0 + 14.0)], py0 - .25, py0 - .2, "is_cream")
    mb.cyl(cx, py0 - .3, G0 + 12.3, G0 + 12.5, .7, "is_gold", n=14)
    for sx in (-1, 1):                                                    # pintu besar
        pass
    mb.box(cx - 1.6, fy - .06, G0 + 1.5, cx + 1.6, fy, G0 + 6.4, "bl_door")
    # taman depan: rumput, setapak, air mancur, pagar + gerbang, tiang bendera
    ly0 = 12.6
    mb.box(cx - 24, ly0, G0 - .01, cx + 24, py0 - 3.5, G0 + .08, "is_lawn")
    for k in range(6):
        x = cx - 21 + k * 8.4
        mb.box(x, ly0 + .5, G0 + .08, x + 4, py0 - 4, G0 + .1, "is_lawn2")
    mb.box(cx - 2.2, ly0, G0, cx + 2.2, py0 - 3.4, G0 + .12, "is_path")
    mb.box(cx - 24, py0 - 3.6, G0, cx + 24, py0 - 1.0, G0 + .12, "is_path")
    fy_ = (ly0 + py0 - 3.5) / 2
    mb.cyl(cx, fy_, G0, G0 + .7, 3.4, "is_base", n=24)
    mb.cyl(cx, fy_, G0 + .7, G0 + .75, 3.0, "is_water", n=24)
    mb.cyl(cx, fy_, G0 + .7, G0 + 2.4, .35, "is_white", n=10)
    for x in range(int(cx - 24), int(cx + 24)):                           # pagar besi hitam
        if abs(x - cx) < 3.5:
            continue
        mb.box(x, ly0 - .1, G0, x + .08, ly0, G0 + 2.0, "is_fence")
    mb.box(cx - 24, ly0 - .1, G0 + 1.75, cx - 3.5, ly0, G0 + 1.9, "is_fence")
    mb.box(cx + 3.5, ly0 - .1, G0 + 1.75, cx + 24, ly0, G0 + 1.9, "is_fence")
    for gx in (cx - 3.6, cx + 3.6):
        mb.box(gx - .55, ly0 - .6, G0, gx + .55, ly0 + .5, G0 + 3.2, "is_white")
        mb.box(gx - .7, ly0 - .75, G0 + 3.2, gx + .7, ly0 + .65, G0 + 3.5, "is_cream")
    mb.box(cx - 13, ly0 - .7, G0, cx - 5.5, ly0 - .2, G0 + 1.4, "is_cream")       # dinding papan nama
    for x in (cx - 16, cx + 16):
        mb.box(x - .1, fy_ - .1, G0, x + .1, fy_ + .1, G0 + 13, "kp_pole")
        mb.box(x + .1, fy_ - .05, G0 + 11.4, x + 3.2, fy_, G0 + 12.2, "flag_red")
        mb.box(x + .1, fy_ - .05, G0 + 10.6, x + 3.2, fy_, G0 + 11.4, "tee")
    for k in range(10):                                                   # pohon taman berjajar
        C.street_tree(mb, cx - 22 + (k % 5) * 2.6 if k < 5 else cx + 11.6 + (k % 5) * 2.6, py0 - 2.2, 1.2,
                      random.Random(k))
    ob = mb.build()
    V.glow(ob, {"is_gold": .4, "is_water": .2})
    tx = _text("is_tx", "ISTANA", (cx - 9.25, ly0 - .75, G0 + .3), .85, "is_gold", .5, depth=.06)
    return {"face": (cx, py0, G0 + 8), "gate": (cx, ly0, G0 + 1.5), "lawn": (cx, fy_, G0), "text": tx,
            "top": (cx, py0, G0 + 14.6)}


def bursa():
    """gedung bursa: kaca biru berangka putih, papan LED besar di muka (indeks turun), tulisan BURSA EFEK."""
    cx, cy = BURSA_C
    fy = cy - 7.0
    mb = W.MB("bs")
    mb.box(cx - 17, cy - 14, G0 - .01, cx + 17, cy + 10, G0 + .08, "tw_plaza")
    mb.box(cx - 13, fy, G0, cx + 13, cy + 7, G0 + 20, "bs_glass")
    for z in range(3, 20, 3):
        mb.box(cx - 13.05, fy - .08, G0 + z, cx + 13.05, cy + 7.05, G0 + z + .3, "bs_frame")
    for x in range(-13, 14, 4):
        mb.box(cx + x - .15, fy - .1, G0, cx + x + .15, fy, G0 + 20, "bs_frame")
    mb.box(cx - 13.4, fy - .4, G0 + 20, cx + 13.4, cy + 7.4, G0 + 21.4, "bs_frame")
    mb.box(cx - 10, fy - 1.2, G0 + 2.6, cx + 10, fy - .2, G0 + 14.0, "bs_led")
    mb.box(cx - 5, fy - 3.5, G0, cx + 5, fy, G0 + .3, "is_base")
    for k in range(6):                                                    # pilar kanopi
        mb.box(cx - 5 + k * 2 - .1, fy - 3.4, G0, cx - 5 + k * 2 + .1, fy - 3.2, G0 + 2.4, "bs_frame")
    mb.box(cx - 5.4, fy - 3.6, G0 + 2.4, cx + 5.4, fy, G0 + 2.6, "bs_frame")
    ob = mb.build()
    V.glow(ob, {"bs_glass": .1})
    led = G.img_plane("bs_led_im", "led_bursa", w=19.2, loc=(cx, fy - 1.25, G0 + 3.0), em=.85)
    tx = _text("bs_tx", "BURSA EFEK", (cx, fy - .45, G0 + 17.0), 1.9, "hd_white", .4, depth=.04)
    return {"face": (cx, fy - 1.3, G0 + 8.5), "led": led, "text": tx, "top": (cx, fy, G0 + 21.4), "plaza": (cx, cy - 12)}


def bank_tower():
    """menara bank tinggi berpita putih, mahkota papan teks BCA (4 sisi, teks biasa)."""
    cx, cy = BCA_C
    mb = W.MB("bk")
    h = 66.0
    mb.box(cx - 7, cy - 7, G0, cx + 7, cy + 7, G0 + h, "bk_glass")
    for z in range(4, int(h), 4):
        mb.box(cx - 7.08, cy - 7.08, G0 + z, cx + 7.08, cy + 7.08, G0 + z + .35, "bk_band")
    mb.box(cx - 7.3, cy - 7.3, G0 + h, cx + 7.3, cy + 7.3, G0 + h + 5.5, "bk_band")
    mb.box(cx - 5, cy - 5, G0 + h + 5.5, cx + 5, cy + 5, G0 + h + 7.5, "bk_glass")
    mb.box(cx - 11, cy - 13, G0 - .01, cx + 11, cy - 7, G0 + .08, "tw_plaza")
    ob = mb.build()
    V.glow(ob, {"bk_glass": .08})
    t1 = _text("bk_tx", "BCA", (cx, cy - 7.4, G0 + h + 1.2), 3.6, "bk_glass", .2, depth=.2)
    t2 = _text("bk_tx2", "BCA", (cx - 7.4, cy, G0 + h + 1.2), 3.6, "bk_glass", .2, rot=(math.pi / 2, 0, -math.pi / 2),
               depth=.2)
    return {"face": (cx, cy - 7, G0 + h + 3), "top": (cx, cy, G0 + h + 7.5), "texts": (t1, t2), "h": h}


def bppn():
    cx, cy = BPPN_C
    mb = W.MB("bp")
    mb.box(cx - 11, cy - 6, G0, cx + 11, cy + 6, G0 + 15, "bp_wall")
    for z in range(2, 14, 3):
        mb.box(cx - 10, cy - 6.06, G0 + z, cx + 10, cy - 6.0, G0 + z + 1.8, "q_win")
    mb.box(cx - 11.3, cy - 6.3, G0 + 15, cx + 11.3, cy + 6.3, G0 + 16.2, "bp_dark")
    mb.box(cx - 8, cy - 9, G0 - .01, cx + 8, cy - 6, G0 + .1, "tw_plaza")
    mb.build()
    tx = _text("bp_tx", "BPPN", (cx, cy - 6.4, G0 + 15.1), 1.0, "hd_white", .3, depth=.08)
    return {"face": (cx, cy - 6, G0 + 10), "text": tx, "top": (cx, cy, G0 + 16)}


def cbd_tpg(seed=5):
    """CBD padat; zona gedung penting dikosongkan. Return daftar menara (x, y, tinggi) untuk tag 'grup usaha'."""
    rnd = random.Random(seed)
    b = W.MB("t_cbd")
    keep = [(ISTANA_C[0] - 26, 10, ISTANA_C[0] + 26, 58), (BURSA_C[0] - 18, 15, BURSA_C[0] + 18, 42),
            (BCA_C[0] - 9, BCA_C[1] - 14, BCA_C[0] + 9, BCA_C[1] + 9), (BPPN_C[0] - 13, 20, BPPN_C[0] + 13, 38)]
    spots = [(x, y) for x in range(-140, 146, 12) for y in (18, 32, 46, 60, 76, 92)]
    spots += [(x, y) for x in list(range(-146, -108, 12)) + list(range(108, 148, 12)) for y in (-16, -30, -44)]
    towers = []
    for (x, y) in spots:
        if any(a0 < x < a1 and b0 < y < b1 for a0, b0, a1, b1 in keep):
            continue
        if any(a0 - 5 < x < a1 + 5 for a0, a1 in Q.AVE) or (x >= 130 and y <= -30):
            continue
        w, d = rnd.uniform(7, 10), rnd.uniform(7, 10)
        h = rnd.uniform(7, 13) if y >= 60 else (rnd.uniform(16, 48) if y > 40 else rnd.uniform(9, 26))
        b.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + h,
              rnd.choice(("ct_glass", "ct_glass2", "ct_glass3", "ct_con", "ct_white")))
        b.box(x - w / 2 - .2, y - d / 2 - .2, G0 + h, x + w / 2 + .2, y + d / 2 + .2, G0 + h + .5, "ct_con")
        for z in range(4, int(h) - 2, 4):
            b.box(x - w / 2 - .05, y - d / 2 - .05, G0 + z, x + w / 2 + .05, y - d / 2, G0 + z + .25, "ct_con")
        towers.append((x, y, h))
    b.build()
    return towers


# ================================================================== PELABUHAN, BULOG, KAPAL
def port_tpg(n_frames, people=True):
    out = I.port(n_frames, people=people)
    mx, my = I.MILL_C
    pl = W.MB("t_mill_sign")
    pl.box(mx - 8.6, my - 12.6, G0 + 24.0, mx + 8.6, my - 12.35, G0 + 28.0, "hd_navy")
    V.glow(pl.build(), {"hd_navy": .15})
    out["mill_sign"] = _text("t_mill_tx", "BOGASARI", (mx, my - 12.7, G0 + 24.9), 2.2, "hd_white", .5, depth=.1)
    out["mill_face"] = (mx, my - 12.5, G0 + 20)
    return out


def bulog():
    x0, x1, y0, y1 = BULOG
    mb = W.MB("bl")
    for k, (ya, yb) in enumerate(((y0, y0 + 7), (y0 + 9, y1))):
        mb.box(x0, ya, G0, x1, yb, G0 + 5.0, "bl_wall")
        prof = [((ya + yb) / 2 + (yb - ya) / 2 * math.cos(a), G0 + 5.0 + 2.6 * math.sin(a))
                for a in [i * math.pi / 8 for i in range(9)]]
        mb.prism_x(prof, x0 - .3, x1 + .3, "bl_roof")
        for xx in range(int(x0) + 3, int(x1) - 2, 7):
            mb.box(xx, ya - .06, G0, xx + 3.2, ya, G0 + 3.8, "bl_door")
    mb.box(x0 + 4, y0 - 2.6, G0 + 5.4, x1 - 4, y0 - 2.3, G0 + 8.4, "hd_green")
    for xx in (x0 + 5, x1 - 5):
        mb.box(xx - .15, y0 - 2.6, G0, xx + .15, y0 - 2.3, G0 + 5.4, "kp_pole")
    for i in range(6):                                                     # karung gandum bertumpuk di halaman
        for j in range(3):
            mb.box(x0 + 2 + i * 1.6, y0 - 1.9 + j * .1, G0 + j * .55, x0 + 3.4 + i * 1.6, y0 - .9, G0 + .5 + j * .55,
                   "q_cream")
    ob = mb.build()
    V.glow(ob, {"hd_green": .2})
    tx = _text("bl_tx", "GUDANG BULOG", ((x0 + x1) / 2, y0 - 2.65, G0 + 6.15), 1.6, "hd_white", .5, depth=.1)
    return {"face": ((x0 + x1) / 2, y0 - 2.5, G0 + 6.5), "text": tx}


def buoy_gate():
    """garis pelampung impor di laut (sumbu y, x=BUOY_X) dengan SATU gerbang berpapan BULOG."""
    mb = W.MB("t_buoy")
    for y in range(int(YS) + 2, int(QUAY_Y) - 1, 4):
        if GATE_Y[0] - 1 < y < GATE_Y[1] + 1:
            continue
        mb.cyl(BUOY_X, y, -1.0, -.3, .55, "buoy" if (y // 4) % 2 else "buoy2", n=10)
        mb.sphere(BUOY_X, y, -.25, .45, "buoy")
        mb.box(BUOY_X - .06, y, -.4, BUOY_X + .06, y + 4, -.3, "gr_wheel")
    for gy in GATE_Y:
        mb.box(BUOY_X - 1.4, gy - 1.4, -1.0, BUOY_X + 1.4, gy + 1.4, 16.0, "gate_r")
        mb.box(BUOY_X - 1.6, gy - 1.6, 16.0, BUOY_X + 1.6, gy + 1.6, 16.8, "bs_frame")
    mb.box(BUOY_X - 1.0, GATE_Y[0], 12.0, BUOY_X + 1.0, GATE_Y[1], 16.0, "gate_r")
    ob = mb.build()
    V.glow(ob, {"buoy": .3, "gate_r": .15})
    gy = (GATE_Y[0] + GATE_Y[1]) / 2
    t1 = _text("t_gate_tx", "BULOG", (BUOY_X - 1.05, gy, 12.9), 2.3, "hd_white", .6, rot=(math.pi / 2, 0, -math.pi / 2),
               depth=.1)
    t2 = _text("t_gate_tx2", "BULOG", (BUOY_X + 1.05, gy, 12.9), 2.3, "hd_white", .6, rot=(math.pi / 2, 0, math.pi / 2),
               depth=.1)
    return {"gate": (BUOY_X, gy, 14.0), "texts": (t1, t2)}


def waiting_ships():
    out = []
    for k, (x, y, rz) in enumerate(((118.0, -153.0, .08), (92.0, -164.0, -.05), (62.0, -150.0, .12), (-40.0, -158.0, 0))):
        s = I.bulk_ship(f"t_ws{k}", (x, y, -.9), 56.0, 11.0, rz, True)
        s.scale = (.85, .85, .85)
        out.append(s)
    return out


# ================================================================== KAMPUNG, POS RONDA
def kampung_s(seed=17):
    rnd = random.Random(seed)
    walls = ("wall_cream2", "wall_peach", "wall_beige", "laundry_wall")
    roofs = ("roof_orange", "roof_brown")
    k = 0
    for y in range(-112, -68, 9):
        for x in range(-146, 148, 8):
            if any(a0 - 3 < x < a1 + 3 for a0, a1 in Q.AVE) or rnd.random() < .08:
                continue
            if x > BULOG[0] - 6 and y < BULOG[3] + 6:
                continue
            mb, h = T.house(f"tk{k}", rnd.uniform(5.2, 6.4), rnd.uniform(5.4, 6.4), rnd, rnd.choice(walls),
                            rnd.choice(roofs))
            mb.build((x + rnd.uniform(-.5, .5), y + rnd.uniform(-.5, .5), G0 - T.Z))
            k += 1
    for y in range(-44, -16, 9):
        for x in list(range(-146, -108, 8)) + list(range(110, 148, 8)):
            if rnd.random() < .1 or (x >= 134 and y <= -26):          # koridor pandang ke pos ronda
                continue
            mb, h = T.house(f"tk{k}", rnd.uniform(5.2, 6.4), rnd.uniform(5.4, 6.4), rnd, rnd.choice(walls),
                            rnd.choice(roofs))
            mb.build((x, y, G0 - T.Z))
            k += 1


def kampung_e(seed=23):
    rnd = random.Random(seed)
    walls = ("wall_cream2", "wall_peach", "wall_beige", "laundry_wall")
    roofs = ("roof_orange", "roof_brown")
    x0, y0, x1, y1 = GG.KAMPUNG_E
    px, py = POS_C
    k = 0
    for y in range(int(y0) + 4, int(y1) - 2, 9):
        for x in range(int(x0) + 4, int(x1) - 2, 8):
            if x < px + 12 and py - 9 < y < py + 9:
                continue
            if rnd.random() < .1:
                continue
            mb, h = T.house(f"te{k}", rnd.uniform(5.2, 6.4), rnd.uniform(5.4, 6.4), rnd, rnd.choice(walls),
                            rnd.choice(roofs))
            mb.build((x + rnd.uniform(-.5, .5), y + rnd.uniform(-.5, .5), G0 - T.Z))
            k += 1
    b = W.MB("t_cbd_e")
    for x in range(166, 256, 12):
        w_, d_ = rnd.uniform(7, 9), rnd.uniform(5, 6)
        b.box(x - w_ / 2, -12 - d_ / 2, G0, x + w_ / 2, -12 + d_ / 2, G0 + rnd.uniform(8, 16),
              rnd.choice(("ct_white", "ct_con", "ct_glass2")))
    b.build()


def pos_ronda(n_frames, people=True):
    """pos ronda kayu berpanggung (muka ke -x): atap seng, kentongan, 4 bapak bersarung & berpeci duduk, gelas kopi,
    asap rokok kretek mengepul; papan kecil 'POS RONDA'."""
    px, py = POS_C
    mb = W.MB("t_pos")
    mb.box(px - 2.0, py - 3.0, G0, px + 2.0, py + 3.0, G0 + .08, "is_path")
    for (x, y) in ((px - 1.8, py - 2.6), (px - 1.8, py + 2.6), (px + 1.6, py - 2.6), (px + 1.6, py + 2.6)):
        mb.box(x - .12, y - .12, G0, x + .12, y + .12, G0 + 3.0, "gr_wood")
    mb.box(px - 1.9, py - 2.7, G0 + .55, px + 1.7, py + 2.7, G0 + .72, "q_wood2")       # lantai panggung
    mb.box(px + 1.5, py - 2.7, G0 + .72, px + 1.7, py + 2.7, G0 + 1.6, "q_wood")         # sandaran belakang
    for (x, y) in ((px - 1.8, py - 2.6), (px - 1.8, py + 2.6), (px + 1.6, py - 2.6), (px + 1.6, py + 2.6)):
        mb.box(x - .12, y - .12, G0 + 3.0, x + .12, y + .12, G0 + 3.5, "gr_wood")
    mb.prism_y([(px - 2.7, G0 + 3.5), (px + 2.4, G0 + 3.5), (px - .15, G0 + 4.4)], py - 3.2, py + 3.2, "roof_brown")
    mb.cyl(px - .2, py, G0 + 3.2, G0 + 3.5, .1, "q_cream", n=8)                          # lampu bohlam
    mb.cyl(px - 1.8, py - 2.75, G0 + 1.4, G0 + 2.4, .14, "gr_wood", n=8)                 # kentongan
    for k in range(3):
        mb.cyl(px - .9, py - 1.2 + k * 1.1, G0 + .72, G0 + .86, .06, "q_cream", n=8)     # gelas kopi
    mb.box(px - 2.05, py + .8, G0 + 2.2, px - 1.95, py + 2.4, G0 + 2.7, "q_cream")       # papan nama
    mb.build()
    _text("t_pos_tx", "POS RONDA", (px - 2.1, py + 1.6, G0 + 2.32), .26, "q_red2", .1,
          rot=(math.pi / 2, 0, -math.pi / 2), depth=.02)
    V.area("t_pos_lamp", (px - 3.5, py, G0 + 3.2), (px + .5, py, G0 + 1.2), 260.0, 2.5, (1.0, .86, .62))
    out = {"front": (px - 2.0, py, G0 + 1.6), "men": [], "smoke": []}
    if people:
        sar = ("sarung1", "sarung2", "sarung3", "sarung1")
        for k, y in enumerate((py - 1.9, py - .7, py + .5, py + 1.7)):
            look = dict(skin=("skin2", "skin3", "skin2", "skin1")[k], top=("c_white", "c_olive", "c_grey", "c_navy")[k],
                        sleeve=("c_white", "c_olive", "c_grey", "c_navy")[k], bottom=sar[k], shoe="shoe_dk",
                        hair="short", hair_col="hair_blk", acc=())
            p = L.character(f"t_rd{k}", look, (px + .5, y, G0 + .72 - .2), -math.pi / 2 + (.15 if k % 2 else -.15))
            L.pose(p, "sit")
            accessory(p, "peci")
            if k % 2 == 0:                                                         # mengisap rokok
                for f in range(1, n_frames + 1, 6):
                    p["armR"].rotation_euler = (-1.8 - .5 * max(0, math.sin(f * .12 + k)), -.4, 0)
                    p["armR"].keyframe_insert("rotation_euler", frame=f)
                out["smoke"] += smoke_puffs(f"t_sm{k}", (px - .1, y, G0 + 2.5), n_frames, 4, k, .55)
            else:                                                                  # mengobrol: tangan bergerak
                for f in range(1, n_frames + 1, 8):
                    p["armL"].rotation_euler = (-.6 - .5 * math.sin(f * .2 + k), .3, 0)
                    p["armL"].keyframe_insert("rotation_euler", frame=f)
            out["men"].append(p)
    return out


# ================================================================== UTARA: KEBUN CENGKEH, BPPC, KRETEK
def clove_tree(mb, x, y, z, s=1.0, rnd=None):
    mb.cyl(x, y, z, z + 1.2 * s, .14 * s, "cl_trunk", n=6)
    mb.cyl(x, y, z + .9 * s, z + 3.6 * s, 1.0 * s, "cl_leaf" if rnd is None or rnd.random() < .6 else "cl_leaf2", n=8,
           r_top=.05)
    mb.sphere(x, y, z + 2.0 * s, .85 * s, "cl_leaf2", sz=.9 * s)
    for k in range(4):                                                     # tangkai bunga cengkeh kemerahan
        a = k * 1.57 + (rnd.random() if rnd else 0)
        mb.sphere(x + .6 * s * math.cos(a), y + .6 * s * math.sin(a), z + 2.6 * s, .16 * s, "clove2")


def clove_hills(n_frames, people=True, seed=13):
    """terasering bukit cengkeh di utara + lapak jemur cengkeh di terpal biru + petani bercaping."""
    rnd = random.Random(seed)
    mb = W.MB("t_hills")
    tiers = [(126.0, 146.0, 2.2), (146.0, 164.0, 4.8), (164.0, 180.0, 7.4), (180.0, YN, 10.0)]
    for k, (ya, yb, h) in enumerate(tiers):
        mb.box(X0, ya, G0 - .02, XE, yb, G0 + h, "fm_terr1" if k % 2 == 0 else "fm_terr2")
        mb.box(X0, ya - .3, G0 + h - .25, XE, ya, G0 + h, "fm_soil")
        for row in range(2):
            yy = ya + 4 + row * (yb - ya - 7)
            for x in range(int(X0) + 3, int(XE) - 2, 6):
                if abs(x - BPPC_C[0]) < 18 and k == 0:
                    continue
                clove_tree(mb, x + rnd.uniform(-1, 1), yy + rnd.uniform(-1, 1), G0 + h, rnd.uniform(.9, 1.25), rnd)
    # lapak jemur: deret terpal biru berisi cengkeh di dataran kaki bukit
    tarps = []
    for k in range(14):
        x = -130 + k * 26 + rnd.uniform(-3, 3)
        if abs(x - BPPC_C[0]) < 20:
            continue
        y = 116.0 + rnd.uniform(-1, 2)
        mb.box(x - 4, y - 3, G0, x + 4, y + 3, G0 + .05, "tarp")
        for j in range(40):
            cx_, cy_ = x + rnd.uniform(-3.6, 3.6), y + rnd.uniform(-2.6, 2.6)
            mb.box(cx_ - .25, cy_ - .25, G0 + .05, cx_ + .25, cy_ + .25, G0 + .14, "clove" if j % 3 else "clove2")
        tarps.append((x, y, G0))
    for k in range(6):                                                    # rumah petani
        x = -110 + k * 70
        if abs(x - BPPC_C[0]) < 22:
            continue
        hm, _ = T.house(f"t_fh{k}", 5.6, 5.8, rnd, rnd.choice(("wall_cream2", "wall_beige")), "roof_brown")
        hm.build((x, 123.0, G0 - T.Z))
    ob = mb.build()
    out = {"tarps": tarps, "farmers": []}
    if people:
        for k, (x, y, z) in enumerate(tarps[:10]):
            look = dict(skin=("skin3", "skin2")[k % 2], top=("c_olive", "c_navy", "c_white")[k % 3],
                        sleeve=("c_olive", "c_navy", "c_white")[k % 3], bottom="c_grey", shoe="shoe_dk", hair="short",
                        hair_col="hair_blk", acc=())
            p = L.character(f"t_fm{k}", look, (x + rnd.uniform(-2, 2), y - 3.6, G0), rnd.uniform(-.5, .5) + math.pi)
            accessory(p, "caping")
            for f in range(1, n_frames + 1, 6):                               # menyapu/meratakan cengkeh
                p["armR"].rotation_euler = (-1.0 - .45 * math.sin(f * .22 + k), 0, .2 * math.sin(f * .15 + k))
                p["armR"].keyframe_insert("rotation_euler", frame=f)
                p["armL"].rotation_euler = (-.9 - .35 * math.sin(f * .22 + k + .6), 0, 0)
                p["armL"].keyframe_insert("rotation_euler", frame=f)
            out["farmers"].append(p)
    return out, ob


def bppc():
    """kompleks BPPC di kaki bukit: gudang besar + kantor + gerbang palang di jalan kebun; papan teks BPPC."""
    cx, cy = BPPC_C
    mb = W.MB("t_bppc")
    mb.box(cx - 16, cy - 8, G0 - .01, cx + 16, cy + 8, G0 + .06, "quay")
    mb.box(cx - 13, cy - 2, G0, cx + 13, cy + 6, G0 + 7.0, "bppc_wall")
    mb.prism_x([(cy - 2.6, G0 + 7.0), (cy + 6.6, G0 + 7.0), (cy + 2, G0 + 9.6)], cx - 13.5, cx + 13.5, "kr_roof")
    mb.box(cx - 13.05, cy - 2.06, G0 + 4.8, cx + 13.05, cy - 2.0, G0 + 5.6, "bppc_band")
    for xx in range(int(cx - 11), int(cx + 11), 6):
        mb.box(xx, cy - 2.08, G0, xx + 3.4, cy - 2.0, G0 + 4.2, "bl_door")
    for i in range(8):                                                     # karung cengkeh di halaman
        for j in range(2):
            mb.box(cx - 12 + i * 1.5, cy - 6.5 + j * .1, G0 + j * .55, cx - 10.8 + i * 1.5, cy - 5.6, G0 + .5 + j * .55,
                   "q_brown2")
    gx = cx + 18.0                                                          # gerbang palang di jalan kebun (sumbu y)
    mb.box(gx - 3.4, cy - 7, G0 - .01, gx + 3.4, YN - 70, G0 + .02, "pk_asph")
    mb.box(gx - 4.2, cy - 2.5, G0, gx - 3.2, cy - 1.5, G0 + 2.6, "bppc_wall")
    mb.box(gx - 4.0, cy - 2.2, G0 + 1.1, gx + 3.4, cy - 1.9, G0 + 1.35, "gate_r")
    ob = mb.build()
    V.glow(ob, {"bppc_band": .2})
    tx = _text("t_bppc_tx", "BPPC", (cx, cy - 2.2, G0 + 7.6), 1.8, "bppc_band", .1, depth=.1)
    return {"face": (cx, cy - 2, G0 + 6), "gate": (gx, cy - 2, G0 + 1.2), "text": tx}


def kretek_factory():
    cx, cy = KRETEK_C
    mb = W.MB("t_kretek")
    for k in range(3):
        x = cx - 20 + k * 20
        mb.box(x - 8.5, cy - 9, G0, x + 8.5, cy + 9, G0 + 8, "kr_wall")
        mb.prism_x([(cy - 9.5, G0 + 8), (cy + 9.5, G0 + 8), (cy, G0 + 11.5)], x - 9, x + 9, "kr_roof")
        for xx in range(int(x - 7), int(x + 7), 4):
            mb.box(xx, cy - 9.06, G0 + 3, xx + 2.2, cy - 9.0, G0 + 6, "q_win")
    mb.cyl(cx + 28, cy + 4, G0, G0 + 30, 1.8, "kr_chim", n=14, r_top=1.3)
    mb.cyl(cx + 28, cy + 4, G0 + 26, G0 + 27, 1.5, "hd_white", n=14)
    mb.box(cx - 14, cy - 10.2, G0 + 6.2, cx + 14, cy - 9.9, G0 + 8.0, "kr_roof")
    ob = mb.build()
    tx = _text("t_kr_tx", "PABRIK ROKOK KRETEK", (cx, cy - 10.3, G0 + 6.55), 1.15, "hd_white", .3, depth=.06)
    return {"face": (cx, cy - 10, G0 + 7), "chim": (cx + 28, cy + 4, G0 + 30), "text": tx}


def new_mill(name, loc, band="ml_band1", s=1.0):
    """pabrik tepung pesaing (muncul di adegan): gedung tinggi + 3 silo + pita warna. Pivot di tanah."""
    mb = W.MB(name)
    mb.box(-5 * s, -4 * s, 0, 5 * s, 4 * s, 16 * s, "ml_wall")
    mb.box(-5.05 * s, -4.05 * s, 12 * s, 5.05 * s, 4.05 * s, 13.6 * s, band)
    for k in range(3):
        mb.cyl(-3.5 * s + k * 3.5 * s, 7 * s, 0, 14 * s, 1.7 * s, "silo", n=16)
        mb.cyl(-3.5 * s + k * 3.5 * s, 7 * s, 14 * s, 15.2 * s, 1.7 * s, "silo2", n=16, r_top=.4 * s)
    for z in range(2, 11, 3):
        mb.box(-4 * s, -4.06 * s, z * s, 4 * s, -4.0 * s, (z + 1.5) * s, "q_win")
    ob = mb.build(loc)
    V.glow(ob, {band: .25})
    return ob


# ================================================================== JALAN UMKM: TOKO TEPUNG + PANGKALAN GORENGAN
def hero_shop(name, cx, rnd):
    s = Q.shop(name, "tepung", cx, -1, rnd, floors=2)
    s["kind"] = "tepung_hero"
    mb = W.MB(name + "_sacks")                                               # karung tepung di teras toko
    for i in range(4):
        for j in range(2):
            mb.box(cx - 4.2 + i * .9, Q.ROW_N - 1.6 + j * .05, G0 + .14 + j * .62, cx - 3.45 + i * .9, Q.ROW_N - .9,
                   G0 + .72 + j * .62, "q_cream")
    mb.build()
    return s


def gorengan_corner(hero, n_frames, people=True):
    """pangkalan gorengan di trotoar depan toko tepung: 2 gerobak + antrean + plaza lesehan di seberang."""
    cx = hero["cx"]
    y = Q.ROW_N - 4.4
    out = {"carts": []}
    out["carts"].append(cart_stall("hg0", (cx - 2.6, y, G0 + .1), 0.0, 3, n_frames, 2 if people else 0,
                                   2 if people else 0))
    out["carts"].append(cart_stall("hg1", (cx + 3.4, y - .2, G0 + .1), .12, 4, n_frames, 2 if people else 0, 0))
    out["front"] = (cx, y - 1.4, G0 + 1.5)
    return out


def lesehan_plaza(shops, hero, people=True):
    """toko di seberang (deret selatan) diganti plaza makan terbuka rendah: kursi plastik + meja, orang makan
    gorengan, satu gerobak lagi — koridor pandang kamera dari selatan ke pangkalan gorengan."""
    cx = hero["cx"]
    for s in list(shops):
        if s.get("facing") == 1 and abs(s["cx"] - cx) < 1:
            for k in ("buyer", "seller"):
                if s.get(k):
                    WK._remove_tree(s[k]["body"])
            WK._remove_tree(s["root"])
            shops.remove(s)
    mb = W.MB("t_lesehan")
    y0, y1 = Q.ROW_S - 9.0, Q.ROW_S
    mb.box(cx - 6.2, y0, G0, cx + 6.2, y1 + .6, G0 + .14, "is_path")
    rnd = random.Random(12)
    tables = [(cx - 3.4, y1 - 2.4), (cx + 2.8, y1 - 2.8), (cx - .4, y1 - 6.4)]
    for (x, y) in tables:
        mb.box(x - .7, y - .45, G0 + .14, x + .7, y + .45, G0 + .9, "gr_panel")
        for k, (dx, dy) in enumerate(((-1.05, 0), (1.05, 0), (0, -.8))):
            col = ("gr_chair_r", "gr_chair_b", "gr_chair_g")[k]
            mb.box(x + dx - .25, y + dy - .25, G0 + .14, x + dx + .25, y + dy + .25, G0 + .55, col)
        gorengan_pile(mb, x - .4, x + .4, y - .2, y + .2, G0 + .9, rnd, 6)
    for x in (cx - 6.0, cx + 6.0):
        mb.cyl(x, y0 + 1.0, G0 + .14, G0 + .8, .45, "kc_pot", n=10)
        mb.sphere(x, y0 + 1.0, G0 + 1.3, .7, "kc_plant")
    mb.build()
    if people:
        for k, (x, y) in enumerate(tables):
            for j, dx in enumerate((-1.05, 1.05)):
                p = L.character(f"t_ls{k}{j}", BUYERS[(k * 2 + j) % len(BUYERS)], (x + dx, y, G0 + .14),
                                -math.pi / 2 if dx < 0 else math.pi / 2)
                L.pose(p, "sit")
                p["body"].location.z = G0 + .14 - .2
                for f in range(1, 200, 10):                                 # makan: tangan naik turun
                    p["armR"].rotation_euler = (-1.0 - .6 * max(0, math.sin(f * .1 + k + j)), 0, 0)
                    p["armR"].keyframe_insert("rotation_euler", frame=f)


def city_carts(n_frames, people=True):
    """gerobak gorengan lain tersebar di kota (trotoar, dekat istana, bursa, pelabuhan, kampung)."""
    spots = [((-75.0, Q.UMKM[0] - 2.3, G0 + .1), math.pi, 11), ((20.0, Q.UMKM[0] - 2.3, G0 + .1), math.pi, 12),
             ((ISTANA_C[0] + 18, 10.2, G0 + .1), 0.0, 13), ((BURSA_C[0] - 12, 13.6, G0 + .1), 0.0, 14),
             ((BULOG[0] - 3, BULOG[3] + 6.5, G0 + .1), math.pi, 15), ((158.0 - 4.8, -30.0, G0 + .1), math.pi / 2, 16),
             ((60.0, 8.6, G0 + .1), math.pi, 17), ((-120.0, -6.4, G0 + .1), 0.0, 18)]
    return [cart_stall(f"cc{k}", loc, rz, sd, n_frames, 1 if people else 0, 1 if people and k % 2 == 0 else 0,
                       steam=k < 4) for k, (loc, rz, sd) in enumerate(spots)]


def crowd(n_frames, people=True, seed=31):
    """orang-orang aktif: pejalan di taman istana & plaza bursa, anak berlari di kampung, pekerja pelabuhan."""
    if not people:
        return []
    rnd = random.Random(seed)
    out = []
    paths = [[(ISTANA_C[0] - 20, 14.5), (ISTANA_C[0] + 20, 14.5)], [(ISTANA_C[0] + 18, 16.0), (ISTANA_C[0] - 18, 16.0)],
             [(BURSA_C[0] - 14, 18.5), (BURSA_C[0] + 14, 18.5)], [(BURSA_C[0] + 12, 20.0), (BURSA_C[0] - 12, 20.0)],
             [(BURSA_C[0] - 8, 15.2), (BURSA_C[0] + 10, 21.0)], [(BCA_C[0] - 8, BCA_C[1] - 11), (BCA_C[0] + 9, BCA_C[1] - 9)],
             [(-90.0, -66.5), (-60.0, -66.5)], [(40.0, -66.5), (10.0, -66.5)], [(120.0, -66.5), (90.0, -66.5)],
             [(BULOG[0] + 2, BULOG[3] + 3), (BULOG[1] - 2, BULOG[3] + 3)], [(170.0, -110.0), (240.0, -110.0)],
             [(200.0, -108.0), (168.0, -108.0)], [(-140.0, 7.6), (-100.0, 7.6)], [(100.0, -2.2), (130.0, -2.2)]]
    for k, pts in enumerate(paths):
        look = BUYERS[k % len(BUYERS)] if k < 10 else None
        if look:
            p = L.character(f"t_cr{k}", look, (pts[0][0], pts[0][1], G0 + .1), 0.0, hold="phone" if k % 3 == 0 else None)
        else:
            p = A.worker(f"t_cr{k}", ("buruh", "operator")[k % 2], (pts[0][0], pts[0][1], G0), 0.0)
        L.walk_to(p, pts, 1 + rnd.randrange(20), speed=rnd.uniform(1.1, 1.6))
        out.append(p)
    for k in range(6):                                                    # anak-anak berlari di gang kampung
        x0 = -130 + k * 44
        y = -75.5 if k % 2 else -84.5
        p = L.character(f"t_kid{k}", BUYERS[k % 4], (x0, y, G0 + .1), 0.0, s=L.CH_S * .72)
        L.walk_to(p, [(x0, y), (x0 + 16, y), (x0 + 4, y)], 1 + 7 * k, speed=3.2, period=12)
        out.append(p)
    return out


def flour_trucks(n_frames, seed=5):
    """truk karung tepung keluar pabrik melaju ke kota di boulevard selatan & avenue timur."""
    rnd = random.Random(seed)
    out = []
    b0, b1 = Q.BLV[1]
    for k in range(5):
        tr = A.tronton(f"t_ft{k}", "box", livery=False)
        tr.scale = (.62, .62, .62)
        lane = b1 - 2.0 if k % 2 == 0 else b0 + 2.0
        dirn = -1 if k % 2 == 0 else 1
        tr.rotation_euler.z = math.pi if dirn < 0 else 0
        xs = rnd.uniform(-120, XE - 20)
        for fk in (1, n_frames):
            tr.location = (xs + dirn * 8.0 * (fk - 1) / 30, lane, G0)
            tr.keyframe_insert("location", frame=fk)
        out.append(tr)
    return out


def _clear_lamps(cx, r=10.0):
    """buang tiang lampu jalan di depan pangkalan gorengan (menghalangi kamera close-up)."""
    import bmesh
    ob = bpy.data.objects.get("q_lamps")
    if not ob:
        return
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    mw = ob.matrix_world
    dead = [v for v in bm.verts if abs((mw @ v.co).x - cx) < r]
    bmesh.ops.delete(bm, geom=dead, context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()


def city_tpg(n_frames, seed=3, people=True):
    """kota lengkap (lihat docstring modul). Q diperluas ke timur sebelum memanggil pembangun Q."""
    Q.X1 = XE
    if GG.AVE_E not in Q.AVE:
        Q.AVE = tuple(Q.AVE) + (GG.AVE_E,)
    Q.KINDS["tepung"] = ("TOKO TEPUNG & SEMBAKO", "q_blue", "q_white")
    Q.ROW_N_KINDS[HERO_IDX] = "kopikenangan"
    Q.kk_outlet = hero_shop
    V.setup_day_light()
    base_plate()
    info = {"istana": istana(), "bursa": bursa(), "bank": bank_tower(), "bppn": bppn()}
    info["shops"] = Q.umkm_street(n_frames, people=people)
    info["hero"] = [s for s in info["shops"] if s.get("kind") == "tepung_hero"][0]
    lesehan_plaza(info["shops"], info["hero"], people)
    WK.ruko_back(info["hero"]["cx"])
    info["towers"] = cbd_tpg()
    kampung_s()
    kampung_e()
    info["corner"] = gorengan_corner(info["hero"], n_frames, people)
    info["carts"] = city_carts(n_frames, people)
    info["port"] = port_tpg(n_frames, people)
    info["bulog"] = bulog()
    info["buoy"] = buoy_gate()
    info["ships_wait"] = waiting_ships()
    info["tugs"] = I.tugboats(n_frames)
    info["pos"] = pos_ronda(n_frames, people)
    info["hills"], _ = clove_hills(n_frames, people)
    info["bppc"] = bppc()
    info["kretek"] = kretek_factory()
    info["cars"] = Q.dressing(n_frames)
    _clear_lamps(info["hero"]["cx"])
    for ob in [o for o in bpy.data.objects if o.name.startswith("q_pm") and o.parent is None]:
        if abs(ob.location.x - info["hero"]["cx"]) < 10 and ob.location.y < -30:
            WK._remove_tree(ob)
    info["ojol"] = WK.ojol_traffic(n_frames, n=24)
    info["trucks"] = flour_trucks(n_frames)
    info["crowd"] = crowd(n_frames, people)
    set_bg()
    return info


# ================================================================== SET PANGGUNG
def studio(c=(0, 0, 2.4), s=1.5, plat_r=6.8, theme="wheat"):
    """panggung TEBAL non-neon bertema: 'wheat' (gandum emas + krem + marun), 'clove' (cengkeh merah-cokelat +
    hijau daun), 'power' (navy + emas + merah). Lantai gelap matte, cakram krem rim tebal, blok warna solid."""
    pal = {"wheat": ("#E3A93C", "#8C2F2A", "#F2E6CC", "#5A3A22", "#C77A2E"),
           "clove": ("#B9542E", "#2F6E3A", "#F1E4CC", "#5A2A1C", "#D9A04E"),
           "power": ("#1E3266", "#C9A043", "#F2EBDD", "#7A1F28", "#2E4C8C")}[theme]
    lp.PAL.update({"ts_b1": pal[0], "ts_b2": pal[1], "ts_b3": pal[2], "ts_b4": pal[3], "ts_rim": pal[4],
                   "ts_rim2": "#3A2618", "ts_plat": "#F4E9D4", "ts_ground": "#1C130D"})
    fl = W.MB("ts_floor")
    fl.box(-120, -120, -.21, 120, 120, -.2, "ts_ground")
    fl.cyl(0, 0, -.2, .12, plat_r + .6, "ts_rim2", n=64)
    fl.cyl(0, 0, .12, .2, plat_r + .3, "ts_rim", n=64)
    fl.cyl(0, 0, .2, .26, plat_r, "ts_plat", n=64)
    for k in range(24):
        a = k * math.pi / 12
        x, y = math.cos(a) * (plat_r + .15), math.sin(a) * (plat_r + .15)
        fl.box(x - .1, y - .1, .2, x + .1, y + .1, .215, "ts_rim2")
    flo = fl.build()
    bk = W.MB("ts_back")
    blocks = [(-17, 12, 8.5, 17, "ts_b4"), (-9, 13, 7.0, 22, "ts_b1"), (-2.5, 15, 6.5, 13, "ts_b3"),
              (4.0, 13.5, 7.5, 20, "ts_b2"), (11.5, 12, 8.0, 15, "ts_b1"), (18.5, 13, 7.0, 22, "ts_b4")]
    for (x, y, w, h, k) in blocks:
        L.rbox(bk, x - w / 2, y, -.2, x + w / 2, y + 1.2, h, k, c=1.2)
    bk.disc_y(1.0, 16.4, 9.0, 7.0, .4, "ts_rim", n=48)
    bko = bk.build()
    V.glow(bko, {"ts_b1": .16, "ts_b2": .12, "ts_b3": .12, "ts_b4": .08, "ts_rim": .15})
    set_bg("#22160F", .55)
    x, y, z = c
    V.area("st_key", (x + 4 * s, y - 9 * s, z + 12 * s), (x, y, z), 5200.0, 9 * s, (1.0, .93, .84))
    V.area("st_fill", (x - 10 * s, y - 6 * s, z + 4 * s), (x, y, z + 1), 1400.0, 10 * s, (1.0, .9, .8))
    V.area("st_rim", (x + 8 * s, y + 6 * s, z + 7 * s), (x, y, z + 1), 1600.0, 6 * s, (1.0, .62, .3))
    V.area("st_back", (x, y + 4, z + 14), (x, y + 14, z + 4), 1800.0, 14, (1.0, .82, .6))
    sun = bpy.data.objects.get("sun")
    if sun:
        sun.data.energy = 0.0
    return {"floor": flo, "back": bko}
