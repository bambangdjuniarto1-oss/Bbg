"""Dunia video "Indomie Rp4.000: kok untung Indofood malah turun?" (IDM).
Kota diorama PALING LUAS sejauh ini (412 x 280 m): kota GGM (Jalan UMKM + kompleks BI + CBD + kampung) dengan
  - Timur   : KAWASAN PABRIK MI INSTAN PT Indofood CBP Sukses Makmur Tbk — deret gedung produksi putih beratap merah,
              kantor pusat dengan papan nama (teks biasa, bukan logo), silo tepung, jembatan konveyor, tumpukan karton,
              tronton muat.
  - Selatan : LAUT + PELABUHAN GANDUM — dermaga beton, kapal curah besar (palka terbuka berisi gandum), crane
              pembongkar, galeri konveyor ke deret SILO GANDUM + gedung PABRIK TEPUNG TERIGU.
  - Plaza   : papan LED KURS USD/IDR raksasa (menggantikan billboard).
  - Jalan UMKM: salah satu warung jadi WARMINDO (papan kuning), minimarket & toko kelontong tetap ada.
Set berdiri sendiri (diorama terpotong, lantai z=0):
  - mie_street : senja — WARMINDO (papan kuning, kompor + panci mengepul, renceng mi, rak, meja panjang + pembeli
                 makan), WARUNG KELONTONG (renceng, papan harga kapur), MINIMARKET; jalan + motor.
  - mm_aisle   : interior minimarket — dua rak panjang penuh bungkus mi, label harga, kasir + pembeli.
  - dapur      : dapur rumah (potongan diorama) — kompor + panci, orang memasak, meja makan 2 mangkuk, kalender.
  - port_close : dermaga dekat — kapal curah, crane, gandum mengalir ke silo.
Bungkus mi GENERIK (tanpa merek)."""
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
import world_ekp as E  # noqa: E402

G0 = Q.G0
XE = GG.XE
YS = -178.0                                    # tepi selatan laut (diorama diperluas)
QUAY_Y = -118.0                                # garis dermaga = tepi darat lama
PORT_X0, PORT_X1 = 160.0, XE                   # darat pelabuhan (bekas kebun tembakau GGM)
SHIP_C = (196.0, -140.0)
SILO_X = [176.0, 186.0, 196.0, 206.0, 216.0, 226.0]
SILO_Y = (-96.0, -84.0)
MILL_C = (244.0, -88.0)
FAC = (GG.FAC_X0, GG.FAC_X1, GG.FAC_Y0, GG.FAC_Y1)
OFFICE_C = GG.OFFICE_C

lp.PAL.update({
    "if_wall": "#F4F4F1", "if_wall2": "#E6E8EB", "if_red": "#D7262F", "if_red2": "#A8141D", "if_blue": "#1D4FB8",
    "if_glass": "#3E5D82", "if_steel": "#C8CED6", "if_dark": "#2B2F36", "if_yard": "#A3A8AE",
    "sea": "#1C4F8C", "sea2": "#2A6BB0", "foam_w": "#E8F2FA", "quay": "#B9BBBE", "quay2": "#8D9096", "bollard": "#F2C21B",
    "hull_r": "#9E1B22", "hull_n": "#14254F", "deck": "#6F7F72", "hatch": "#E2B23A", "wheat": "#E7B44C",
    "wheat2": "#C9922F", "wheat3": "#F2CE6A", "bridge_w": "#F2F2EF", "crane_y": "#F2B31B", "crane_y2": "#D9971A",
    "silo": "#E9EBEE", "silo2": "#CED3DA", "mill": "#F0EEE8",
    "mie_y": "#F7C21E", "mie_r": "#D82A2A", "mie_b": "#2A63D0", "mie_n": "#F2CE6A", "mie_n2": "#E3A93C",
    "bowl": "#F7F7F4", "bowl2": "#D9DEE7", "egg_w": "#FFFFFF", "egg_y": "#FFB81E", "scallion": "#3FA34D",
    "steam": "#F3F6FA", "stove": "#2A2C31", "stove2": "#9AA0A8", "pot": "#B8BEC7", "pot2": "#8C939C",
    "fire": "#3F8CFF", "tile": "#E8EEF2", "tile2": "#D2DCE4", "cab": "#C9874F", "cab2": "#A9693A",
    "wd_floor": "#BFA27E", "carton": "#C79A62", "carton2": "#A97C48", "shelf_w": "#ECEFF2", "shelf_e": "#2A63D0",
    "tag_y": "#F7D21E", "wm_floor": "#C8C1B4", "wm_wall": "#F3E9D4", "wm_tile": "#E8DCC4", "stool": "#D82A2A",
})


def _text(name, body, loc, size, key="hd_white", em=0.0, rot=(math.pi / 2, 0, 0), depth=.1, align="CENTER"):
    return H.text(name, body, size, key, depth=depth, loc=loc, rot=rot, emission=em, align=align)


# ================================================================== PROPS
def pack3d(name, s=1.0, loc=(0, 0, 0), rot_z=0.0, tex="pk_mie", body="mie_y", em=.9):
    """bungkus mi bantal: badan membulat + sambungan bergerigi atas-bawah + muka bergambar.
    Pivot bawah-tengah, menghadap -Y. Ukuran dasar 1.2 x .26 x .8 (dikali s)."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    w, d, h = 1.2 * s, .26 * s, .8 * s
    mb = W.MB(name + "_b")
    L.rbox(mb, -w / 2, -d / 2, .06 * s, w / 2, d / 2, h - .06 * s, body, c=.09 * s)
    mb.box(-w / 2, -.02 * s, 0, w / 2, .02 * s, .07 * s, body)                     # sambungan bawah
    mb.box(-w / 2, -.02 * s, h - .07 * s, w / 2, .02 * s, h, body)                 # sambungan atas
    mb.build(parent=root)
    im = G.img_plane(name + "_f", tex, w=w * .98, loc=(0, -d / 2 - .012 * s, .065 * s), em=em)
    im.scale.z = (h - .13 * s) / (im["h"])
    im.parent = root
    root.location = loc
    root.rotation_euler.z = rot_z
    return root


def bowl3d(name, loc=(0, 0, 0), s=1.0, egg=True):
    """mangkuk mi: mangkuk putih + mi keriting kuning + telur + daun bawang."""
    mb = W.MB(name)
    mb.cyl(0, 0, 0, .12 * s, .32 * s, "bowl2", n=18, r_top=.4 * s)
    mb.cyl(0, 0, .12 * s, .5 * s, .4 * s, "bowl", n=22, r_top=.62 * s)
    mb.cyl(0, 0, .42 * s, .47 * s, .56 * s, "mie_n2", n=22)
    rnd = random.Random(hash(name) & 0xffff)
    for k in range(16):
        a = rnd.uniform(0, 6.28)
        r = rnd.uniform(0, .42 * s)
        mb.sphere(math.cos(a) * r, math.sin(a) * r, .48 * s, .09 * s, "mie_n" if k % 3 else "mie_n2", sz=.05 * s)
    if egg:
        mb.sphere(.18 * s, -.1 * s, .5 * s, .2 * s, "egg_w", sz=.06 * s)
        mb.sphere(.18 * s, -.1 * s, .53 * s, .09 * s, "egg_y", sz=.05 * s)
    for k in range(6):
        mb.sphere(-.22 * s + k * .06 * s, .15 * s, .52 * s, .035 * s, "scallion")
    return mb.build(loc)


def steam_puffs(name, loc, n_frames, s=1.0, n=5, seed=3):
    """uap mengepul: bola putih naik + membesar + memudar (skala)."""
    rnd = random.Random(seed)
    out = []
    for k in range(n):
        mb = W.MB(f"{name}{k}")
        mb.sphere(0, 0, 0, .22 * s, "steam", sz=.18 * s)
        ob = mb.build(loc)
        V.glow(ob, {"steam": .6})
        per = 36
        off = k * per // n
        for f in range(1, n_frames + 1, 3):
            u = ((f + off) % per) / per
            ob.location = (loc[0] + .25 * s * math.sin(u * 5 + k), loc[1], loc[2] + u * 1.6 * s)
            sc = (.4 + u * 1.4) * (1 - u) * 1.6 + .001
            ob.scale = (sc, sc, sc)
            ob.keyframe_insert("location", frame=f)
            ob.keyframe_insert("scale", frame=f)
        out.append(ob)
    return out


def stove_pot(mb, x, y, z, s=1.0):
    """kompor gas 1 tungku + panci (di atas mb)."""
    mb.box(x - .45 * s, y - .35 * s, z, x + .45 * s, y + .35 * s, z + .16 * s, "stove")
    mb.cyl(x, y, z + .16 * s, z + .2 * s, .2 * s, "stove2", n=12)
    mb.cyl(x, y, z + .2 * s, z + .62 * s, .36 * s, "pot", n=16)
    mb.cyl(x, y, z + .6 * s, z + .64 * s, .38 * s, "pot2", n=16)
    for sx in (-1, 1):
        mb.box(x + sx * .36 * s, y - .04 * s, z + .5 * s, x + sx * .5 * s, y + .04 * s, z + .56 * s, "pot2")


def wheat_stalk(mb, x, y, z, h=1.6, s=1.0, lean=0.0, key_="wheat"):
    """batang gandum: tangkai + bulir (butir elips berselang) + janggut."""
    tx = x + lean * h
    T.beam(mb, (x, y, z), (tx, y, z + h), .03 * s, "wheat2")
    for k in range(10):
        zz = z + h + k * .11 * s
        for side in (-1, 1):
            mb.sphere(tx + side * .07 * s + lean * k * .11 * s, y + side * .02 * s, zz, .085 * s, key_, sz=.12 * s)
    T.beam(mb, (tx + lean * .9 * s, y, z + h + .9 * s), (tx + lean * 1.3 * s, y, z + h + 1.4 * s), .01 * s, "wheat3")


def wheat_bundle(name, loc=(0, 0, 0), s=1.0, n=9, seed=4):
    rnd = random.Random(seed)
    mb = W.MB(name)
    for k in range(n):
        lean = (k - n / 2) / n * .35 + rnd.uniform(-.04, .04)
        wheat_stalk(mb, rnd.uniform(-.1, .1) * s, rnd.uniform(-.12, .12) * s, 0, rnd.uniform(1.6, 2.1) * s, s, lean,
                    rnd.choice(("wheat", "wheat3")))
    mb.cyl(0, 0, .5 * s, .72 * s, .2 * s, "hd_gold", n=10)                         # ikatan
    return mb.build(loc)


def grain_pile(mb, x, y, z, r, h, key_="wheat"):
    mb.cyl(x, y, z, z + h, r, key_, n=18, r_top=.05)


def renceng(mb, x, y, z, n=6, s=1.0, keys=("mie_y", "mie_r", "mie_y", "mie_b")):
    """renceng bungkus mi tergantung (strip vertikal)."""
    for j in range(n):
        mb.box(x - .22 * s, y - .04 * s, z - (j + 1) * .3 * s, x + .22 * s, y + .04 * s, z - j * .3 * s - .03 * s,
               keys[j % len(keys)])


# ================================================================== KOTA
def base_plate():
    """dasar GGM diperluas: laut di selatan (YS..QUAY_Y) + darat pelabuhan beton di tenggara."""
    X0, Y0, X1, Y1 = Q.X0, QUAY_Y, XE, Q.Y1
    g = W.MB("i_ground")
    g.box(X0, Y0, -3.6, X1, Y1, -.3, "dio_soil")
    g.box(X0, YS, -3.6, X1, Y0, -1.6, "dio_soil")                                  # dasar laut
    for z in (-1.3, -2.5):
        g.box(X0 - .02, YS - .02, z - .2, X1 + .02, Y1 + .02, z, "dio_soil2")
    g.box(X0 + .5, YS + .5, -4.6, X1 - .5, Y1 - .5, -3.6, "dio_base")
    g.box(X0, Y0, -.3, X1, Y1, 0, "pk_ground")
    g.box(X0, Y0, 0, X1, Y1, G0 - .02, "pk_grass")
    g.box(X0, YS, -1.6, X1, Y0 - .6, -.9, "sea")                                  # laut (lebih rendah dari darat)
    g.box(X0, Y0 - .6, -1.6, X1, Y0, G0, "quay2")                                  # dinding dermaga
    for (b0, b1) in Q.BLV:
        g.box(X0, b0, G0 - .02, X1, b1, G0, "pk_asph")
        for xx in range(int(X0), int(X1), 7):
            if not any(a0 - 1 < xx < a1 + 1 for a0, a1 in Q.AVE):
                g.box(xx, (b0 + b1) / 2 - .12, G0, xx + 3.5, (b0 + b1) / 2 + .12, G0 + .015, "pk_line")
        for yy in (b0 - 2.2, b1):
            g.box(X0, yy, G0 - .02, X1, yy + 2.2, G0 + .12, "pk_walk")
    for (a0, a1) in Q.AVE:
        g.box(a0, Y0, G0 - .02, a1, Y1, G0, "pk_asph")
        for yy in range(int(Y0), int(Y1), 7):
            if not any(b0 - 1 < yy < b1 + 1 for b0, b1 in Q.BLV):
                g.box((a0 + a1) / 2 - .12, yy, G0, (a0 + a1) / 2 + .12, yy + 3.5, G0 + .015, "pk_line")
        for xx in (a0 - 2.2, a1):
            g.box(xx, Y0, G0 - .02, xx + 2.2, Y1, G0 + .12, "pk_walk")
    u0, u1 = Q.UMKM
    g.box(Q.UX[0], u0, G0 - .015, Q.UX[1], u1, G0 + .005, "pk_asph")
    g.box(Q.UX[0], u1, G0 - .015, Q.UX[1], Q.ROW_N, G0 + .1, "tw_plaza")
    g.box(Q.UX[0], Q.ROW_S, G0 - .015, Q.UX[1], u0, G0 + .1, "tw_plaza")
    for xx in range(int(Q.UX[0]) + 2, int(Q.UX[1]), 6):
        if not (Q.AVE[0][0] - 2 < xx < Q.AVE[0][1] + 2):
            g.box(xx, (u0 + u1) / 2 - .1, G0 + .005, xx + 3, (u0 + u1) / 2 + .1, G0 + .02, "pk_line")
    g.box(FAC[0], FAC[2], G0 - .015, FAC[1], FAC[3], G0 + .02, "if_yard")             # halaman pabrik
    g.box(PORT_X0, QUAY_Y, G0 - .015, PORT_X1, -64.0, G0 + .03, "quay")                # darat pelabuhan
    for xx in range(int(PORT_X0) + 2, int(PORT_X1), 6):
        g.box(xx, QUAY_Y + .5, G0 + .03, xx + 3, QUAY_Y + .8, G0 + .05, "bollard")
    g.build()
    sea = W.MB("i_sea_hi")                                                          # riak putih tipis
    rnd = random.Random(2)
    for k in range(160):
        x = rnd.uniform(Q.X0 + 4, XE - 4)
        y = rnd.uniform(YS + 4, QUAY_Y - 4)
        sea.box(x, y, -.9, x + rnd.uniform(2, 6), y + .18, -.88, "foam_w")
    V.glow(sea.build(), {"foam_w": .4})
    rim = W.MB("i_rim")
    t = .14
    for (ax, ay, bx, by) in ((X0, YS, X1, YS), (X0, Y1, X1, Y1), (X0, YS, X0, Y1), (X1, YS, X1, Y1)):
        rim.box(min(ax, bx) - t, min(ay, by) - t, -3.7, max(ax, bx) + t, max(ay, by) + t, -3.5, "n_cyan")
    V.glow(rim.build(), {"n_cyan": 5.0})
    for k, (bx, by) in enumerate(((X0, YS), (X1, YS), (X0, Y1), (X1, Y1))):
        mb_ = W.MB(f"i_beam{k}")
        mb_.box(bx - .2, by - .2, -14, bx + .2, by + .2, -4.6, "n_red")
        V.glow(mb_.build(), {"n_red": 4.0})
    st = V.stage(center=((X0 + X1) / 2, -30), size=620, sp=6.0, grid_key="hd_grid", grid_em=2.0, fade=(170, 500),
                 dome_r=760, dome_h=860)
    for ob in st.values():
        ob.location.z = -14.0


def kurs_board():
    """papan LED kurs raksasa di plaza (posisi billboard QRIS/GGM)."""
    cx, cy = Q.BB_C
    pz = W.MB("i_kplaza")
    pz.box(cx - 15, cy - 12, G0 - .01, cx + 15, cy + 8, G0 + .06, "tw_plaza")
    for xx in (cx - 10, cx + 10):
        pz.box(xx - .6, cy - .6, G0, xx + .6, cy + .6, G0 + 12, "kp_pole")
    pz.box(cx - 13.4, cy - .9, G0 + 11.5, cx + 13.4, cy + .8, G0 + 27.0, "q_led")
    pz.build()
    im = G.img_plane("i_kurs", "kurs_idm", w=26.0, loc=(cx, cy - 1.0, G0 + 12.0), em=1.4)
    return {"img": im, "center": (cx, cy - 1.0, G0 + 19.5)}


def _hall_idf(mb, x, w, y0, y1, h=8.0):
    """gedung produksi mi: dinding putih, pita merah, atap pelana merah memanjang, ventilasi atap, pintu muat."""
    mb.box(x - w / 2, y0, G0, x + w / 2, y1, G0 + h, "if_wall")
    mb.box(x - w / 2 - .05, y0 - .05, G0 + h - 1.0, x + w / 2 + .05, y1 + .05, G0 + h - .4, "if_red")
    mb.prism_y([(x - w / 2 - .5, G0 + h), (x + w / 2 + .5, G0 + h), (x, G0 + h + 3.2)], y0 - .4, y1 + .4, "if_red2")
    for k in range(int((y1 - y0) / 6)):
        yy = y0 + 3 + k * 6
        mb.box(x - .8, yy, G0 + h + 2.6, x + .8, yy + 2.0, G0 + h + 3.6, "if_steel")
    mb.box(x - 2.4, y0 - .1, G0, x + 2.4, y0 + .02, G0 + 4.8, "wr_shutter")
    for k in range(int((y1 - y0) / 4)):
        yy = y0 + 2 + k * 4
        for sx in (-1, 1):
            mb.box(x + sx * (w / 2 + .02) - .03, yy, G0 + 3.0, x + sx * (w / 2 + .02) + .03, yy + 2.6, G0 + 5.2,
                   "if_glass")


def factory_idf(n_frames, seed=7, people=True):
    """kawasan pabrik mi instan (menempati area pabrik GGM)."""
    rnd = random.Random(seed)
    x0, x1, y0, y1 = FAC
    out = {}
    mb = W.MB("if_fac")
    for x in range(int(x0), int(x1), 2):                                          # pagar + gerbang
        if 170 < x < 182:
            continue
        mb.box(x, y0, G0, x + .1, y0 + .15, G0 + 1.8, "if_dark")
    mb.box(x0, y0, G0 + 1.6, 170.0, y0 + .15, G0 + 1.75, "if_dark")
    mb.box(182.0, y0, G0 + 1.6, x1, y0 + .15, G0 + 1.75, "if_dark")
    for gx in (170.2, 181.8):
        mb.box(gx - .5, y0 - .5, G0, gx + .5, y0 + .5, G0 + 6.4, "if_red")
    mb.box(169.6, y0 - .5, G0 + 6.4, 182.4, y0 + .5, G0 + 7.8, "if_red")
    ox, oy = OFFICE_C                                                             # kantor pusat 7 lantai
    ow, od, oh = 22.0, 12.0, 25.0
    mb.box(ox - ow / 2, oy - od / 2, G0, ox + ow / 2, oy + od / 2, G0 + oh, "if_wall")
    for fl in range(7):
        z = G0 + 1.2 + fl * 3.4
        mb.box(ox - ow / 2 + .6, oy - od / 2 - .08, z, ox + ow / 2 - .6, oy - od / 2 + .02, z + 2.4, "if_glass")
        mb.box(ox - ow / 2, oy - od / 2 - .3, z + 2.45, ox + ow / 2, oy - od / 2, z + 2.7, "if_steel")
    mb.box(ox - ow / 2 - .2, oy - od / 2 - .2, G0 + oh, ox + ow / 2 + .2, oy + od / 2 + .2, G0 + oh + .6, "if_red")
    mb.box(ox - 9.5, oy - od / 2 - .35, G0 + oh + .6, ox + 9.5, oy - od / 2 + .4, G0 + oh + 4.6, "if_wall")
    mb.box(ox - 9.5, oy - od / 2 - .45, G0 + oh + .6, ox + 9.5, oy - od / 2 - .3, G0 + oh + 1.0, "if_red")
    mb.box(ox - 4, oy - od / 2 - 3, G0 + 3.2, ox + 4, oy - od / 2, G0 + 3.5, "if_red")
    for x in (ox - 3.7, ox + 3.7):
        mb.box(x - .15, oy - od / 2 - 2.9, G0, x + .15, oy - od / 2 - 2.6, G0 + 3.2, "if_steel")
    for x in GG.HALLS_X:                                                          # deret gedung produksi
        _hall_idf(mb, x, 10.0, GG.HALL_Y0, GG.HALL_Y1, 8.0)
    # silo tepung (4) + jembatan konveyor ke gedung produksi
    for k, (sx, sy) in enumerate(((172.0, 60.0), (172.0, 72.0), (182.0, 60.0), (182.0, 72.0))):
        mb.cyl(sx, sy, G0, G0 + 20.0, 4.0, "silo", n=24)
        mb.cyl(sx, sy, G0 + 20.0, G0 + 23.0, 4.0, "silo2", n=24, r_top=.8)
        for z in range(3, 20, 4):
            mb.cyl(sx, sy, G0 + z, G0 + z + .25, 4.08, "silo2", n=24)
    mb.box(171.0, 64.5, G0 + 24.0, 183.0, 67.5, G0 + 26.0, "if_steel")
    mb.box(183.0, 65.0, G0 + 22.0, 196.0, 67.0, G0 + 23.6, "if_steel")
    # tumpukan karton mi di halaman muat
    for i in range(6):
        for j in range(2):
            for k in range(3):
                mb.box(190.0 + i * 1.5, 15.0 + j * 1.3, G0 + k * .9, 191.3 + i * 1.5, 16.2 + j * 1.3, G0 + .85 + k * .9,
                       "carton" if (i + j + k) % 2 else "carton2")
    for k in range(6):
        mb.box(196.0 + k * 9, 14.5, G0 + .02, 196.2 + k * 9, 21.5, G0 + .05, "pk_line")
    fac = mb.build()
    V.glow(fac, {"if_glass": .25})
    _text("if_logo", "INDOFOOD", (ox, oy - od / 2 - .5, G0 + oh + 1.45), 2.6, "if_red", .4, depth=.25)
    _text("if_gate", "PT INDOFOOD CBP SUKSES MAKMUR Tbk", (176.0, y0 - .55, G0 + 6.75), .62, "if_wall", .6, depth=.06)
    _text("if_hall", "PABRIK MI INSTAN", (GG.HALLS_X[2], GG.HALL_Y0 - .55, G0 + 5.9), 1.2, "if_red", 0.0, depth=.06)
    _text("if_silo", "TEPUNG TERIGU", (177.0, 60.0 - 4.15, G0 + 16.0), 1.0, "if_red", 0.0, depth=.05)
    out["office"] = (ox, oy - od / 2, G0 + oh)
    out["gate"] = (176.0, y0, G0)
    out["halls"] = [(x, GG.HALL_Y0, G0 + 8.0) for x in GG.HALLS_X]
    out["silos"] = (177.0, 66.0, G0 + 22.0)
    out["trucks"] = []
    for k in range(4):
        tr = A.tronton(f"if_tp{k}", "carton", livery=False)
        tr.location = (200.0 + k * 9 - 4.5, 18.0, G0)
        tr.rotation_euler.z = math.pi / 2
        tr.scale = (.62, .62, .62)
        out["trucks"].append(tr)
    if people:
        wk = []
        for k in range(10):
            x = rnd.uniform(188, 248)
            y = rnd.uniform(14.5, 22.5)
            p = A.worker(f"if_w{k}", ("buruh", "operator", "qc")[k % 3], (x, y, G0), rnd.uniform(0, 6.28))
            if k % 2 == 0:
                L.walk_to(p, [(x, y), (x + rnd.choice((-1, 1)) * 8, y)], 1, speed=1.2)
            wk.append(p)
        out["workers"] = wk
    return out


def bulk_ship(name, loc=(0, 0, 0), L_=86.0, B_=14.0, rot_z=0.0, cargo=True):
    """kapal curah: lambung merah-navy, haluan meruncing, 6 palka (terbuka berisi gandum), 4 crane dek,
    anjungan + cerobong di buritan. Pivot = tengah lambung di garis air, haluan ke +X."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_h")
    hb = B_ / 2
    xs, xb = -L_ / 2, L_ / 2 - 10
    for (z0, z1, key_) in ((-2.0, 1.2, "hull_r"), (1.2, 6.0, "hull_n")):
        mb.box(xs, -hb, z0, xb, hb, z1, key_)
        mb.poly([(xb, -hb, z0), (xb + 10, 0, z0 + .6), (xb, hb, z0), (xb, -hb, z1), (xb + 11, 0, z1 + .4),
                 (xb, hb, z1)], [(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 5)], key_)
    mb.box(xs, -hb, 6.0, xb, hb, 6.2, "deck")
    mb.box(xs - 1.2, -hb + .3, -1.0, xs, hb - .3, 6.0, "hull_n")                   # buritan
    for k in range(6):                                                           # palka
        px = xs + 18 + k * 10.6
        mb.box(px - 4.0, -hb + 1.6, 6.2, px + 4.0, hb - 1.6, 7.2, "hatch")
        if cargo:
            mb.box(px - 3.5, -hb + 2.1, 7.0, px + 3.5, hb - 2.1, 7.25, "wheat")
            mb.cyl(px, 0, 7.2, 8.6, 3.0, "wheat", n=14, r_top=.4)
        else:
            mb.box(px - 3.5, -hb + 2.1, 7.2, px + 3.5, hb - 2.1, 7.3, "hull_n")
    for k in range(4):                                                           # crane dek
        cx_ = xs + 23.3 + k * 10.6
        mb.cyl(cx_, hb - 1.2, 6.2, 14.0, .55, "crane_y", n=10)
        T.beam(mb, (cx_, hb - 1.2, 13.0), (cx_ + 7.0, hb - 3.5, 17.0), .3, "crane_y2")
    mb.box(xs, -hb, 6.2, xs + 12, hb, 16.0, "bridge_w")                           # anjungan
    for z in (8.0, 11.0, 14.0):
        mb.box(xs + 11.95, -hb + .8, z, xs + 12.05, hb - .8, z + 1.4, "if_glass")
    mb.box(xs - .5, -hb - 1.5, 15.0, xs + 7.0, hb + 1.5, 16.4, "bridge_w")
    mb.cyl(xs + 3.0, 0, 16.0, 21.0, 1.6, "if_red", n=12)
    mb.cyl(xs + 3.0, 0, 21.0, 21.6, 1.7, "hull_n", n=12)
    mb.build(parent=root)
    _text(name + "_nm", "KAPAL GANDUM", (xs + 30, -hb - .05, 3.4), 1.6, "hd_white", .3, depth=.08)
    root.location = loc
    root.rotation_euler.z = rot_z
    return root


def port(n_frames, seed=5, people=True):
    """dermaga gandum: kapal curah sandar, 2 crane pembongkar (portal kuning) di dermaga, hopper + galeri
    konveyor ke deret silo gandum, pabrik tepung terigu, truk curah."""
    rnd = random.Random(seed)
    out = {}
    sx, sy = SHIP_C
    out["ship"] = bulk_ship("i_ship", (sx, sy, -.9), 86.0, 15.0, 0.0, True)
    mb = W.MB("i_port")
    for k, cx_ in enumerate((sx - 12, sx + 16)):                                   # crane portal pembongkar
        for lx in (-4, 4):
            for ly in (QUAY_Y + 1.0, QUAY_Y + 9.0):
                mb.box(cx_ + lx - .5, ly - .5, G0, cx_ + lx + .5, ly + .5, G0 + 22, "crane_y")
        mb.box(cx_ - 5, QUAY_Y + .5, G0 + 22, cx_ + 5, QUAY_Y + 9.5, G0 + 25, "crane_y2")
        mb.box(cx_ - 1.0, QUAY_Y - 26, G0 + 23.2, cx_ + 1.0, QUAY_Y + 14, G0 + 24.6, "crane_y")
        mb.box(cx_ - 2.5, QUAY_Y + 1, G0 + 25, cx_ + 2.5, QUAY_Y + 6, G0 + 29, "bridge_w")
        mb.box(cx_ - .15, QUAY_Y - 21.15, G0 + 13.0, cx_ + .15, QUAY_Y - 20.85, G0 + 23.2, "if_dark")   # tali
        mb.box(cx_ - 1.2, QUAY_Y - 22.2, G0 + 11.0, cx_ + 1.2, QUAY_Y - 19.8, G0 + 13.0, "crane_y2")   # grab
        mb.box(cx_ - 3.0, QUAY_Y + 10.5, G0, cx_ + 3.0, QUAY_Y + 15.5, G0 + 6.0, "if_steel")         # hopper
        mb.cyl(cx_, QUAY_Y + 13.0, G0 + 6.0, G0 + 9.0, 3.4, "if_steel", n=4, r_top=1.0)
    # galeri konveyor dari hopper ke silo (naik miring lalu mendatar di atas silo)
    T.beam(mb, (sx - 12, QUAY_Y + 14, G0 + 6), (SILO_X[0], SILO_Y[0] - 4, G0 + 31), 1.0, "if_steel")
    T.beam(mb, (sx + 16, QUAY_Y + 14, G0 + 6), (SILO_X[-1], SILO_Y[0] - 4, G0 + 31), 1.0, "if_steel")
    mb.box(SILO_X[0] - 2, SILO_Y[0] - 5, G0 + 30.5, SILO_X[-1] + 2, SILO_Y[1] + 5, G0 + 32.5, "if_steel")
    for x in SILO_X:                                                               # silo gandum 2 baris
        for y in SILO_Y:
            mb.cyl(x, y, G0, G0 + 28.0, 5.0, "silo", n=26)
            mb.cyl(x, y, G0 + 28.0, G0 + 30.5, 5.0, "silo2", n=26, r_top=1.0)
            for z in range(4, 28, 5):
                mb.cyl(x, y, G0 + z, G0 + z + .3, 5.08, "silo2", n=26)
    mx, my = MILL_C                                                                 # pabrik tepung
    mb.box(mx - 9, my - 12, G0, mx + 9, my + 12, G0 + 34, "mill")
    for z in range(3, 33, 4):
        for k in range(5):
            mb.box(mx - 7.5 + k * 3.2, my - 12.08, G0 + z, mx - 5.6 + k * 3.2, my - 11.98, G0 + z + 1.8, "if_glass")
    mb.box(mx - 9.3, my - 12.3, G0 + 34, mx + 9.3, my + 12.3, G0 + 35.5, "if_red")
    # truk curah antre di darat pelabuhan
    mb.build()
    _text("i_silo_t", "SILO GANDUM", (196.0, SILO_Y[0] - 5.2, G0 + 22.0), 2.6, "if_red", .3, depth=.12)
    _text("i_mill_t", "PABRIK TEPUNG TERIGU", (mx, my - 12.45, G0 + 31.6), 1.25, "if_red", .3, depth=.08)
    out["silos"] = (196.0, (SILO_Y[0] + SILO_Y[1]) / 2, G0 + 30)
    out["mill"] = (mx, my - 12, G0 + 30)
    out["grab"] = [(sx - 12, QUAY_Y - 21, G0 + 11), (sx + 16, QUAY_Y - 21, G0 + 11)]
    out["trucks"] = []
    for k, x in enumerate((166.0, 196.0, 236.0, 250.0)):
        tr = A.tronton(f"i_bt{k}", "box", livery=False)
        tr.location = (x - 4.0, -112.5, G0)
        tr.scale = (.62, .62, .62)
        out["trucks"].append(tr)
    if people:
        for k in range(8):
            A.worker(f"i_pw{k}", ("buruh", "operator")[k % 2], (rnd.uniform(164, 240), rnd.uniform(-115, -104), G0),
                     rnd.uniform(0, 6.28))
    return out


def tugboats(n_frames):
    out = []
    for k, (x0, y0, dx) in enumerate(((120.0, -150.0, 5.0), (60.0, -160.0, -4.0), (0.0, -140.0, 3.0))):
        mb = W.MB(f"i_tug{k}")
        mb.box(-5, -1.8, -.6, 5, 1.8, 1.6, "if_red")
        mb.box(-2.5, -1.2, 1.6, 1.5, 1.2, 3.6, "bridge_w")
        mb.cyl(-1.2, 0, 3.6, 5.0, .4, "hull_n", n=8)
        ob = mb.build((x0, y0, -.9))
        ob.rotation_euler.z = 0 if dx > 0 else math.pi
        for fk in (1, n_frames):
            ob.location.x = x0 + dx * (fk - 1) / 30
            ob.keyframe_insert("location", frame=fk)
        out.append(ob)
    return out


def city_idm(n_frames, seed=3, people=True):
    """kota lengkap (lihat docstring modul)."""
    Q.X1 = XE
    if GG.AVE_E not in Q.AVE:
        Q.AVE = tuple(Q.AVE) + (GG.AVE_E,)
    Q.KINDS["warung"] = ("WARMINDO", "mie_y", "mie_r")                     # warung makan -> warmindo
    V.setup_day_light()
    base_plate()
    info = {"bi": Q.bi_ext(), "kurs": kurs_board()}
    info["shops"] = Q.umkm_street(n_frames, people=people)
    info["warmindo"] = [s for s in info["shops"] if s.get("kind") == "warung"]
    info["mm"] = [s for s in info["shops"] if s.get("kind") == "minimarket"]
    Q.ruko_back()
    Q.cbd()
    Q.kampung()
    GG.kampung_buruh()
    info["fac"] = factory_idf(n_frames, people=people)
    info["port"] = port(n_frames, people=people)
    info["tugs"] = tugboats(n_frames)
    info["cars"] = Q.dressing(n_frames)
    info["rtrucks"] = GG.road_trucks(n_frames)
    sc = bpy.context.scene
    for bg in sc.world.node_tree.nodes:
        if bg.type == "BACKGROUND" and bg.name == "Background":
            bg.inputs["Color"].default_value = lp.hex_rgba("#14204A")
            bg.inputs["Strength"].default_value = .8
    return info


# ================================================================== SET: jalan warmindo (senja)
def warmindo(name="wm", x0=0.0, people=True, n_frames=120):
    """warmindo: kios terbuka, papan kuning, dapur depan (2 kompor + panci mengepul), renceng mi tergantung,
    rak bungkus, meja panjang + bangku merah, pembeli makan mi; pemilik memasak."""
    mb = W.MB(name)
    w, d, h = 9.0, 6.0, 4.4
    mb.box(x0 - w / 2, 0, 0, x0 + w / 2, d, .2, "wm_floor")
    mb.box(x0 - w / 2, d - .3, 0, x0 + w / 2, d, h, "wm_wall")
    mb.box(x0 - w / 2, 0, 0, x0 - w / 2 + .3, d, h, "wm_wall")
    mb.box(x0 + w / 2 - .3, 0, 0, x0 + w / 2, d, h, "wm_wall")
    mb.box(x0 - w / 2, d - .35, .2, x0 + w / 2, d - .3, 1.6, "wm_tile")
    mb.box(x0 - w / 2 - .2, -1.6, h, x0 + w / 2 + .2, d, h + .3, "if_red")          # atap + kanopi
    mb.box(x0 - w / 2 - .2, -1.7, h - .5, x0 + w / 2 + .2, -1.5, h + .3, "mie_y")
    for sx in (-w / 2, w / 2):
        mb.box(x0 + sx - .1, -1.6, 0, x0 + sx + .1, -1.4, h, "if_dark")
    # rak belakang penuh bungkus + renceng
    for r in range(3):
        z = 1.8 + r * .7
        mb.box(x0 - 3.8, d - 1.0, z, x0 + 3.8, d - .35, z + .06, "cab2")
        for k in range(14):
            mb.box(x0 - 3.7 + k * .53, d - .95, z + .06, x0 - 3.25 + k * .53, d - .55, z + .5,
                   ("mie_y", "mie_r", "mie_b", "mie_y")[(k + r) % 4])
    for k in range(10):
        renceng(mb, x0 - 4.0 + k * .9, -1.3, h - .55, 6, 1.0)
    # dapur depan: meja kompor stainless + 2 kompor + panci
    mb.box(x0 - 4.2, .4, 0, x0 - .8, 1.5, 1.0, "q_steel")
    stove_pot(mb, x0 - 3.3, .95, 1.0, 1.0)
    stove_pot(mb, x0 - 1.8, .95, 1.0, .9)
    # meja panjang + bangku + mangkuk
    mb.box(x0 - .2, .2, .9, x0 + 4.2, 1.2, 1.0, "cab")
    for sx in (.1, 3.9):
        mb.box(x0 + sx - .06, .3, 0, x0 + sx + .06, 1.1, .9, "cab2")
    mb.box(x0 - .2, -.9, .5, x0 + 4.2, -.4, .58, "stool")
    for sx in (.0, 4.0):
        mb.box(x0 + sx - .05, -.8, 0, x0 + sx + .05, -.5, .5, "stool")
    ob = mb.build()
    for k in range(3):
        bowl3d(f"{name}_bw{k}", (x0 + .7 + k * 1.4, .55, 1.0), .55)
    sg = G.img_plane(name + "_sg", "sg_warmindo", w=w + .2, loc=(x0, -1.75, h - .45), em=1.2)
    sg.scale = (1, 1, 1)
    steam = steam_puffs(name + "_st", (x0 - 3.3, .95, 1.7), n_frames, 1.0, 5, 3)
    steam += steam_puffs(name + "_su", (x0 - 1.8, .95, 1.62), n_frames, .9, 4, 5)
    E.point(name + "_l", (x0, .5, 3.6), 260, (1, .88, .66), .8)
    people_ = []
    if people:
        own = L.character(name + "_own", dict(skin="skin2", top="c_white", sleeve="c_white", bottom="c_black",
                                                shoe="shoe_dk", hair="cap", hair_col="hair_blk", acc=()),
                          (x0 - 2.5, 2.1, .2), math.pi)
        L.pose(own, "arms_fwd")
        people_.append(own)
        for k in range(3):
            p = L.character(f"{name}_c{k}", ("mahasiswa", "cowok", "hijab2")[k], (x0 + .7 + k * 1.4, -.65, 0), 0.0)
            C.sit(p, .55)
            people_.append(p)
    return {"root": ob, "sign": sg, "people": people_, "x0": x0, "steam": steam, "pot": (x0 - 3.3, .95, 1.6),
            "bowls": (x0 + 2.1, .55, 1.4)}


def kelontong(name="kl", x0=0.0, people=True):
    """warung kelontong: kios kayu, renceng mi + sachet, etalase kaca, papan harga kapur, ibu penjual."""
    mb = W.MB(name)
    w, d, h = 7.0, 2.4, 4.0
    mb.box(x0 - w / 2, 0, 0, x0 + w / 2, d, .15, "wk_wood")                       # lantai
    mb.box(x0 - w / 2, d - .3, 0, x0 + w / 2, d, h, "wall_cream2")                 # dinding belakang
    mb.box(x0 - w / 2, 0, 0, x0 - w / 2 + .3, d, h, "wall_cream2")
    mb.box(x0 + w / 2 - .3, 0, 0, x0 + w / 2, d, h, "wall_cream2")
    mb.box(x0 - w / 2, 0, h - .25, x0 + w / 2, d, h, "wall_cream2")
    for r in range(4):                                                            # rak penuh bungkus mi
        z = .9 + r * .68
        mb.box(x0 - w / 2 + .3, d - .8, z, x0 + w / 2 - .3, d - .3, z + .05, "wk_shelf")
        for k in range(11):
            mb.box(x0 - w / 2 + .4 + k * .56, d - .75, z + .05, x0 - w / 2 + .85 + k * .56, d - .38, z + .5,
                   ("mie_y", "mie_r", "mie_b", "carton", "mie_y")[(k + r) % 5])
    mb.box(x0 - w / 2 + .3, -.7, 0, x0 + w / 2 - .3, .1, 1.0, "wk_wood")           # etalase
    mb.box(x0 - w / 2 + .4, -.75, 1.0, x0 + w / 2 - .4, -.15, 1.5, "pkl_glass")
    for k in range(9):
        renceng(mb, x0 - w / 2 + .6 + k * .72, -.25, 3.55, 6, .9)
    mb.poly([(x0 - w / 2 - .4, 0, h - .2), (x0 + w / 2 + .4, 0, h - .2), (x0 + w / 2 + .4, -3.0, 3.1),
             (x0 - w / 2 - .4, -3.0, 3.1)], [(0, 1, 2, 3)], "wk_tarp")
    for sx in (-w / 2 - .3, w / 2 + .3):
        mb.box(x0 + sx - .05, -3.0, 0, x0 + sx + .05, -2.9, 3.1, "kp_pole")
    ob = mb.build()
    bd = G.img_plane(name + "_bd", "board_mie", h=1.9, loc=(x0 + w / 2 + .5, -1.2, .2), rot_z=-.25, em=.9)
    _text(name + "_s", "WARUNG", (x0, -3.05, 2.65), .42, "hd_white", depth=.04)
    E.point(name + "_l", (x0, -1.0, 3.0), 320, (1, .9, .72), .8)
    people_ = []
    if people:
        own = L.character(name + "_own", "hijab2", (x0 + .5, .9, .15), math.pi)
        L.pose(own, "arms_fwd")
        people_.append(own)
        buyer = L.character(name + "_b", "cowok", (x0 - 1.0, -1.6, 0), 0.0)
        people_.append(buyer)
    return {"root": ob, "board": bd, "people": people_, "x0": x0}


def mie_street(people=True, n_frames=120, seed=8):
    """senja: kelontong (x -15) | WARMINDO (x 0) | minimarket (x 17). Jalan y -14..-6."""
    rnd = random.Random(seed)
    V.setup_day_light()
    E.night(bg="#3A3F78", strength=.75, moon=1.8)
    for ob in bpy.data.objects:                                                    # matahari senja hangat
        if ob.type == "LIGHT" and ob.data.type == "SUN":
            ob.data.color = (1.0, .74, .52)
            ob.rotation_euler = (math.radians(70), 0, math.radians(-30))
    g = W.MB("ms_g")
    g.box(-36, -22, -1.6, 38, 12, -.02, "dio_soil")
    g.box(-36, -22, -.02, 38, -5.4, 0, "asph_n")
    g.box(-36, -5.4, -.02, 38, 12, .2, "walk_n")
    for x in range(-36, 38, 5):
        g.box(x, -13.85, 0, x + 2.6, -13.7, .01, "pk_line")
    g.build()
    out = {"wm": warmindo("wm", 0.0, people, n_frames), "kl": kelontong("kl", -15.0, people)}
    mm = R.minimarket("ms_mm", (18.0, 1.0, .2), sign=True, glow=400.0)
    mm["body"].scale = (.62, .62, .62)
    mm["glass"].scale = (.62, .62, .62)
    mm["ceil"].scale = (.62, .62, .62)
    if mm.get("sign"):
        mm["sign"].location = (18.0, .6, .2 + 5.18 * .62)
        mm["sign"].scale = (.62, .62, .62)
    out["mm"] = mm
    for k, x in enumerate((-26, -7.5, 9, 28)):
        R.street_lamp(f"ms_lamp{k}", x, -5.8, 7.0, -1, 700.0)
    for k, x in enumerate((-31, 33)):
        tr = W.MB(f"ms_tr{k}")
        C.street_tree(tr, x, -4.0, 2.4, rnd)
        tr.build()
    for k, x in enumerate((-21.5, -20.0, 6.5, 8.0, 24.0, 25.5)):
        R.motor(f"ms_mt{k}", (x, -6.6, 0), math.pi / 2 + rnd.uniform(-.2, .2), rnd.choice(R.BIKE_COLS), 1.0)
    movers = []
    for k in range(5):
        east = k % 2 == 0
        y = -9.6 if east else -17.0
        ob = R.motor(f"ms_rd{k}", (0, y, 0), 0 if east else math.pi, rnd.choice(R.BIKE_COLS), 1.0)
        x_start = -34 + k * 14
        for fk in (1, n_frames):
            v = x_start + (1 if east else -1) * 7.0 * (fk - 1) / 30
            ob.location.x = v
            ob.keyframe_insert("location", frame=fk)
        movers.append(ob)
    out["movers"] = movers
    V.area("ms_fill", (0, -40, 22), (0, 0, 3), 9000, 34, (1.0, .9, .82))
    return out


# ================================================================== SET: lorong minimarket
def mm_aisle(people=True, n_frames=120, seed=12):
    """interior minimarket: lantai keramik, 2 rak panjang (5 tingkat) penuh bungkus mi; muka rak terdepan memakai
    gambar bungkus; strip harga kuning; kasir di ujung + pembeli dengan keranjang."""
    rnd = random.Random(seed)
    V.setup_day_light()
    g = W.MB("ma_g")
    g.box(-12, -10, -.3, 12, 10, 0, "tile")
    for x in range(-12, 12, 2):
        for y in range(-10, 10, 2):
            if (x + y) // 2 % 2 == 0:
                g.box(x, y, 0, x + 2, y + 2, .005, "tile2")
    g.box(-12, 9.7, 0, 12, 10, 6.0, "mm_green")                                     # dinding belakang
    g.box(-12, -10, 0, -11.7, 10, 6.0, "mm_green")
    g.box(-12, 9.6, 1.0, 12, 9.7, 1.6, "if_red")
    g.build()
    sh = W.MB("ma_sh")
    rows = []
    for ry in (-1.6, 3.2):                                                          # dua rak (muka ke -y)
        sh.box(-8.5, ry, 0, 8.5, ry + 1.4, .3, "if_dark")
        sh.box(-8.5, ry + 1.2, 0, 8.5, ry + 1.4, 4.4, "shelf_w")
        for lv in range(5):
            z = .3 + lv * .82
            sh.box(-8.5, ry, z, 8.5, ry + 1.2, z + .06, "shelf_w")
            sh.box(-8.5, ry - .04, z - .12, 8.5, ry + .02, z + .06, "tag_y")          # strip harga
            if ry > 0 or lv in (0, 4):
                x = -8.4
                while x < 8.3:
                    sh.box(x, ry + .1, z + .06, x + .42, ry + 1.1, z + .62, rnd.choice(("mie_y", "mie_r", "mie_b",
                                                                                         "mie_y", "carton")))
                    x += .46
        sh.box(-8.6, ry - .1, 4.4, 8.6, ry + 1.4, 5.0, "shelf_e")
        rows.append(ry)
    shelf = sh.build()
    packs = []
    texs = ("pk_mie", "pk_mie2", "pk_mie", "pk_mie3")
    for lv in (1, 2, 3):                                                            # muka bergambar rak depan
        z = .3 + lv * .82 + .06
        for k in range(16):
            x = -7.9 + k * 1.05
            p = pack3d(f"ma_p{lv}_{k}", .72, (x, -1.45, z), 0.0, texs[(k + lv) % 4],
                       ("mie_y", "mie_r", "mie_y", "mie_b")[(k + lv) % 4], em=.7)
            packs.append(p)
    _text("ma_rk", "MI INSTAN", (0, -1.75, 4.55), .5, "hd_white", .4, depth=.05)
    tags = []
    for k, x in enumerate((-6.0, -1.5, 3.0, 7.0)):
        t = _text(f"ma_tg{k}", "Rp4.000", (x, -1.66, 1.13 + .82), .18, "hd_ink", 0.0, depth=.02)
        tags.append(t)
    kas = W.MB("ma_kas")                                                            # kasir di kanan depan
    kas.box(9.0, -6.0, 0, 11.0, -2.5, 1.1, "mm_green")
    kas.box(8.9, -6.1, 1.1, 11.1, -2.4, 1.18, "c_white")
    kas.box(9.4, -5.0, 1.18, 10.2, -4.4, 1.7, "if_dark")
    kas.build()
    for k in range(5):                                                              # lampu plafon
        lm = W.MB(f"ma_lm{k}")
        lm.box(-10 + k * 5, -.5, 5.9, -7 + k * 5, 8, 6.0, "lamp_w")
        lo = lm.build()
        V.glow(lo, {"lamp_w": 2.5})
    V.area("ma_key", (0, -16, 9), (0, 0, 2), 2600, 24, (1.0, .97, .92))
    V.area("ma_top", (0, 0, 9), (0, 0, 0), 1100, 20, (1.0, .97, .92))
    people_ = []
    if people:
        sp = L.character("ma_sp", "hijab", (-2.5, -3.4, 0), math.pi * .95, hold="basket")
        people_.append(sp)
        ks = L.character("ma_ks", "pekerja", (10.0, -1.6, 0), math.pi)
        people_.append(ks)
        b2 = L.character("ma_b2", "mahasiswa", (5.5, -4.4, 0), math.pi * 1.1)
        people_.append(b2)
    return {"shelf": shelf, "rows": rows, "packs": packs, "tags": tags, "people": people_}


# ================================================================== SET: dapur rumah
def dapur(people=True, n_frames=120, seed=14):
    """dapur rumah (potongan diorama, 2 dinding): lantai kayu, dinding keramik, kabinet + kompor + panci mengepul,
    kulkas, jendela, rak bumbu, meja makan + 2 mangkuk mi, kalender dinding, 2 bungkus mi di meja."""
    V.setup_day_light()
    g = W.MB("dp_g")
    g.box(-8, -6, -1.4, 8, 6, 0, "dio_soil")
    g.box(-8, -6, 0, 8, 6, .2, "wd_floor")
    for x in range(-8, 8, 1):
        g.box(x, -6, .2, x + .03, 6, .21, "cab2")
    g.box(-8, 5.6, .2, 8, 6, 6.0, "wall_peach")                                    # dinding belakang
    g.box(-8, -6, .2, -7.6, 6, 6.0, "wall_peach")                                  # dinding kiri
    g.box(-7.6, 5.5, 1.3, 3.0, 5.6, 3.2, "tile")                                   # keramik di atas kabinet
    for z in (1.7, 2.1, 2.5, 2.9):
        g.box(-7.6, 5.48, z, 3.0, 5.5, z + .03, "tile2")
    g.box(-2.0, 5.5, 2.6, 1.6, 5.58, 4.8, "if_glass")                              # jendela
    g.box(-2.1, 5.45, 2.5, 1.7, 5.5, 2.62, "cab")
    g.box(-8, -6.2, -1.4, 8, -6, .3, "dio_soil2")
    g.build()
    k = W.MB("dp_k")
    k.box(-7.6, 4.2, .2, 3.0, 5.6, 1.2, "cab")                                     # kabinet bawah
    k.box(-7.65, 4.1, 1.2, 3.05, 5.6, 1.3, "q_steel")
    k.box(-7.6, 4.6, 3.2, -2.5, 5.6, 4.4, "cab2")                                  # kabinet atas
    stove_pot(k, -4.0, 4.85, 1.3, 1.3)
    k.box(4.0, 4.4, .2, 6.0, 5.6, 4.0, "if_wall2")                                 # kulkas
    k.box(4.05, 4.36, 2.0, 5.95, 4.4, 2.04, "stove2")
    k.box(-1.2, -1.6, .9, 3.2, 1.0, 1.0, "cab")                                    # meja makan
    for sx in (-1.0, 3.0):
        for sy in (-1.4, .8):
            k.box(sx - .06, sy - .06, .2, sx + .06, sy + .06, .9, "cab2")
    for sx in (-1.8, 4.0):                                                         # kursi
        k.box(sx - .4, -.6, .65, sx + .4, .2, .72, "cab2")
        for dx in (-.35, .35):
            for dy in (-.55, .15):
                k.box(sx + dx - .04, dy - .04, .2, sx + dx + .04, dy + .04, .65, "cab2")
    k.build()
    bowls = [bowl3d("dp_bw0", (.2, -.3, 1.0), .7), bowl3d("dp_bw1", (2.0, -.3, 1.0), .7)]
    packs = [pack3d("dp_pk0", .55, (-3.0, 4.6, 1.3), .2, "pk_mie", "mie_y"),
             pack3d("dp_pk1", .55, (-2.3, 4.6, 1.3), -.15, "pk_mie", "mie_y")]
    cal = G.img_plane("dp_cal", "cal12", h=1.7, loc=(2.6, 5.5, 2.4), em=.6)
    steam = steam_puffs("dp_st", (-4.0, 4.85, 2.2), n_frames, 1.2, 6, 4)
    E.point("dp_l", (0, 0, 4.6), 160, (1, .92, .8), 1.2)
    V.area("dp_key", (2, -14, 10), (0, 2, 1.5), 3600, 18, (1.0, .97, .92))
    people_ = []
    if people:
        ck = L.character("dp_ck", "hijab", (-4.0, 3.5, .2), 0.0)
        L.pose(ck, "arms_fwd")
        people_.append(ck)
        kid = L.character("dp_kid", "mahasiswa", (1.1, -1.5, .2), math.pi * .0)
        C.sit(kid, .72)
        people_.append(kid)
    return {"bowls": bowls, "packs": packs, "cal": cal, "steam": steam, "people": people_, "pot": (-4.0, 4.85, 2.0)}
