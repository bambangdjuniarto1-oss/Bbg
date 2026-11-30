"""Dunia video "QRIS: 800 transaksi per detik — bisnisnya dari mana?".
Kota diorama BESAR (300 x 222 m) yang melayang di atas panggung neon:
  - Utara  : kompleks BANK INDONESIA (menara putih + gedung klasik + plaza bendera) dan plaza billboard QRIS raksasa.
  - Tengah : "JALAN UMKM" — dua deret 28 usaha yang semuanya menerima QRIS: bengkel, minimarket, warung makan, kedai
             kopi, apotek, laundry, barbershop, toko kelontong, bakso, konter pulsa, toko roti, buah, sate, fotokopi,
             toko baju, martabak, sayur, nasi padang, es teh, salon, ayam geprek, elektronik ... Tiap usaha punya
             etalase/isi khas, papan nama tegas, standee QRIS di kasir + stiker QRIS di pilar, penjual & pembeli
             memegang HP.
  - Selatan: permukiman padat; pinggir: perkantoran.
  - Boulevard & avenue: mobil + motor melaju, motor parkir di depan toko.
Semua permukaan atas = G0. city_qrs() mengembalikan dict titik penting untuk kamera & objek adegan."""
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
import world_kpr as KP  # noqa: E402
import world_hdh as D  # noqa: E402   (palet tegas + plate_sign)

G0 = .30
X0, Y0, X1, Y1 = -150.0, -118.0, 150.0, 104.0
BLV = ((-4.0, 6.0), (-64.0, -56.0))            # boulevard (sumbu x): y0..y1
AVE = ((-6.0, 4.0), (-104.0, -96.0), (94.0, 102.0))   # avenue (sumbu y): x0..x1
UMKM = (-33.0, -27.0)                          # Jalan UMKM (sumbu x) y0..y1, x -92..92
UX = (-94.0, 92.0)
ROW_N = -20.0                                  # muka deret utara (menghadap -y)
ROW_S = -40.0                                  # muka deret selatan (menghadap +y)
SHOP_W, SHOP_D = 9.6, 7.0
XS_W = [-16.0, -27.0, -38.0, -49.0, -60.0, -71.0, -82.0]
XS_E = [14.0, 25.0, 36.0, 47.0, 58.0, 69.0, 80.0]
BI_C = (-40.0, 44.0)
BB_C = (34.0, 30.0)                            # billboard QRIS raksasa (plaza)

lp.PAL.update({
    "q_red": "#E21F27", "q_red2": "#B5121B", "q_white": "#FBFBF9", "q_black": "#15171D", "q_navy": "#12234F",
    "q_green": "#13A24A", "q_green2": "#7BC043", "q_yellow": "#F7C21A", "q_orange": "#F07A1A", "q_brown": "#6B4128",
    "q_brown2": "#A8724A", "q_cream": "#F2E3C4", "q_teal": "#0F9E9A", "q_cyan": "#2DB7E8", "q_pink": "#E95B8C",
    "q_blue": "#2257D6", "q_blue2": "#163C9E", "q_grey": "#8E96A3", "q_grey2": "#4B5260", "q_steel": "#C7CDD6",
    "q_int": "#E9E2D4", "q_int2": "#D6DCE4", "q_int3": "#3A3F4A", "q_floor": "#CBC4B6", "q_tire": "#202226",
    "q_wood": "#8A5A36", "q_wood2": "#C49264", "q_chair": "#D93A2B", "q_chair2": "#2A7DE1", "q_glass": "#9CC7E6",
    "q_pole_r": "#D42A2A", "q_pole_b": "#1E4FC8", "q_food1": "#E8A23A", "q_food2": "#C8462C", "q_food3": "#5FA83A",
    "q_food4": "#F3D35A", "q_bread": "#C98A44", "q_galon": "#5FB2F0", "q_smoke": "#DADADA", "q_wall1": "#F1E6D2",
    "q_wall2": "#E7D8BE", "q_wall3": "#DCE3EA", "q_wall4": "#F3DCC8", "q_wall5": "#E4E9DA", "q_wall6": "#EADFE6",
    "q_win": "#5C7EA6", "q_sky": "#0B1838", "q_cloth1": "#E04A6A", "q_cloth2": "#3E8EDB", "q_cloth3": "#F2B233",
    "q_cloth4": "#2FB57A", "q_lamp": "#FFE7A6", "q_scan": "#33E07A", "q_led": "#0D1428",
    "kk_maroon": "#8A1824", "kk_white": "#F6F6F3", "kk_glass": "#1B2630", "kk_grey": "#8D8F92", "kk_grey2": "#B9BBBE",
    "kk_tent": "#E9EAE6", "kk_apron": "#C9C6BE", "kk_line": "#F2C300", "kk_helm1": "#17181B", "kk_helm2": "#ECECEA",
    "kk_helm3": "#B23A2E",
})
WALLS = ("q_wall1", "q_wall2", "q_wall3", "q_wall4", "q_wall5", "q_wall6")

# (jenis, teks papan, warna papan, warna teks)
KINDS = {
    "bengkel": ("BENGKEL MOTOR", "q_red", "q_white"),
    "minimarket": ("MINIMARKET", "q_blue", "q_white"),
    "warung": ("WARUNG MAKAN", "q_green", "q_white"),
    "kopi": ("KEDAI KOPI", "q_brown", "q_cream"),
    "apotek": ("APOTEK", "q_green2", "q_white"),
    "laundry": ("LAUNDRY", "q_cyan", "q_white"),
    "barber": ("BARBERSHOP", "q_black", "q_white"),
    "kelontong": ("TOKO KELONTONG", "q_yellow", "q_black"),
    "bakso": ("BAKSO", "q_orange", "q_white"),
    "pulsa": ("PULSA & HP", "q_teal", "q_white"),
    "roti": ("TOKO ROTI", "q_cream", "q_brown"),
    "buah": ("BUAH SEGAR", "q_green", "q_yellow"),
    "sate": ("SATE MADURA", "q_red2", "q_yellow"),
    "fotokopi": ("FOTOKOPI", "q_blue2", "q_white"),
    "baju": ("TOKO BAJU", "q_pink", "q_white"),
    "martabak": ("MARTABAK", "q_yellow", "q_red2"),
    "sayur": ("SAYUR & SEMBAKO", "q_green2", "q_black"),
    "padang": ("NASI PADANG", "q_red", "q_yellow"),
    "esteh": ("ES TEH", "q_orange", "q_white"),
    "salon": ("SALON", "q_pink", "q_white"),
    "geprek": ("AYAM GEPREK", "q_red2", "q_white"),
    "elektronik": ("ELEKTRONIK", "q_navy", "q_white"),
}
ROW_N_KINDS = ["bengkel", "minimarket", "warung", "kopikenangan", "apotek", "laundry", "barber",           # barat -> timur
               "kelontong", "bakso", "pulsa", "roti", "buah", "sate", "fotokopi"]
ROW_S_KINDS = ["baju", "martabak", "sayur", "padang", "esteh", "salon", "geprek",
               "elektronik", "kopi", "bengkel", "minimarket", "warung", "bakso", "kelontong"]
STAND_FOR = {"warung": 0, "bengkel": 1, "kopi": 2, "apotek": 3, "minimarket": 4, "bakso": 5, "laundry": 6,
             "barber": 7, "kelontong": 8, "sate": 9, "roti": 10, "buah": 11}


def _text(name, body, loc, size, key="q_white", em=0.0, rot=(math.pi / 2, 0, 0), depth=.1):
    return H.text(name, body, size, key, depth=depth, loc=loc, rot=rot, emission=em)


def to_world(ob, x, y, facing):
    """facing: -1 = muka menghadap -y (deret utara), +1 = menghadap +y (deret selatan, diputar 180)."""
    if facing > 0:
        ob.rotation_euler.z += math.pi
    ob.location = (x, y, G0)
    return ob


# ------------------------------------------------------------------ dasar diorama + jalan
def base_plate():
    g = W.MB("q_ground")
    g.box(X0, Y0, -.3, X1, Y1, 0, "pk_ground")
    g.box(X0, Y0, -3.6, X1, Y1, -.3, "dio_soil")
    for z in (-1.3, -2.5):
        g.box(X0 - .02, Y0 - .02, z - .2, X1 + .02, Y1 + .02, z, "dio_soil2")
    g.box(X0 + .5, Y0 + .5, -4.6, X1 - .5, Y1 - .5, -3.6, "dio_base")
    g.box(X0, Y0, 0, X1, Y1, G0 - .02, "pk_grass")
    for (b0, b1) in BLV:
        g.box(X0, b0, G0 - .02, X1, b1, G0, "pk_asph")
        for xx in range(int(X0), int(X1), 7):
            if not any(a0 - 1 < xx < a1 + 1 for a0, a1 in AVE):
                g.box(xx, (b0 + b1) / 2 - .12, G0, xx + 3.5, (b0 + b1) / 2 + .12, G0 + .015, "pk_line")
        for yy in (b0 - 2.2, b1):
            g.box(X0, yy, G0 - .02, X1, yy + 2.2, G0 + .12, "pk_walk")
    for (a0, a1) in AVE:
        g.box(a0, Y0, G0 - .02, a1, Y1, G0, "pk_asph")
        for yy in range(int(Y0), int(Y1), 7):
            if not any(b0 - 1 < yy < b1 + 1 for b0, b1 in BLV):
                g.box((a0 + a1) / 2 - .12, yy, G0, (a0 + a1) / 2 + .12, yy + 3.5, G0 + .015, "pk_line")
        for xx in (a0 - 2.2, a1):
            g.box(xx, Y0, G0 - .02, xx + 2.2, Y1, G0 + .12, "pk_walk")
    # Jalan UMKM: aspal + trotoar lebar (paving) di kedua sisi + zebra di persimpangan avenue
    u0, u1 = UMKM
    g.box(UX[0], u0, G0 - .015, UX[1], u1, G0 + .005, "pk_asph")
    g.box(UX[0], u1, G0 - .015, UX[1], ROW_N, G0 + .1, "tw_plaza")
    g.box(UX[0], ROW_S, G0 - .015, UX[1], u0, G0 + .1, "tw_plaza")
    for xx in range(int(UX[0]) + 2, int(UX[1]), 6):
        if not (AVE[0][0] - 2 < xx < AVE[0][1] + 2):
            g.box(xx, (u0 + u1) / 2 - .1, G0 + .005, xx + 3, (u0 + u1) / 2 + .1, G0 + .02, "pk_line")
    g.build()
    rim = W.MB("q_rim")
    t = .14
    for (ax, ay, bx, by) in ((X0, Y0, X1, Y0), (X0, Y1, X1, Y1), (X0, Y0, X0, Y1), (X1, Y0, X1, Y1)):
        rim.box(min(ax, bx) - t, min(ay, by) - t, -3.7, max(ax, bx) + t, max(ay, by) + t, -3.5, "n_cyan")
    V.glow(rim.build(), {"n_cyan": 6.0})
    for k, (bx, by) in enumerate(((X0, Y0), (X1, Y0), (X0, Y1), (X1, Y1))):
        mb_ = W.MB(f"q_beam{k}")
        mb_.box(bx - .2, by - .2, -14, bx + .2, by + .2, -4.6, "n_red")
        V.glow(mb_.build(), {"n_red": 5.0})
    st = V.stage(center=(0, -5), size=440, sp=6.0, grid_key="hd_grid", grid_em=2.2, fade=(120, 380), dome_r=600,
                 dome_h=700)
    for ob in st.values():
        ob.location.z = -14.0


# ------------------------------------------------------------------ satu usaha (muka di y=0, menghadap -y)
def _counter(mb, x0, x1, y0, y1, h, key="q_wood"):
    mb.box(x0, y0, 0, x1, y1, h, key)
    mb.box(x0 - .05, y0 - .05, h, x1 + .05, y1 + .05, h + .06, "q_steel")


def _shelves(mb, x0, x1, y, z0, n, rnd, cols, depth=.45, step=.62):
    for k in range(n):
        zb = z0 + k * step
        mb.box(x0, y, zb, x1, y + depth, zb + .05, "q_steel")
        x = x0 + .05
        while x < x1 - .25:
            ww = rnd.uniform(.18, .34)
            mb.box(x, y + .05, zb + .05, x + ww - .03, y + depth - .05, zb + rnd.uniform(.25, .45), rnd.choice(cols))
            x += ww
    mb.box(x0 - .05, y + depth, z0, x1 + .05, y + depth + .05, z0 + n * step, "q_grey2")


def _person_at(name, look, x, y, rot, hold=None, s=None):
    kw = {"hold": hold}
    if s:
        kw["s"] = s
    return L.character(name, look, (x, y, G0), rot, **kw)


def shop(name, kind, cx, facing, rnd, floors=None):
    """bangun satu usaha. Return dict: root (empty), front (x,y,z kasir), stand (x,y,z standee), sign (x,y,z)."""
    label, sig_col, txt_col = KINDS[kind]
    w, d = SHOP_W, SHOP_D
    floors = floors or rnd.choice((1, 2, 2))
    h1 = 4.3
    htop = h1 + (3.4 if floors == 2 else 0)
    wall = rnd.choice(WALLS)
    mb = W.MB(name)
    # lantai teras + lantai dalam
    mb.box(-w / 2, -2.4, 0, w / 2, d, .14, "q_floor")
    # dinding samping/belakang + pilar lebar (tempat stiker)
    mb.box(-w / 2, 0, 0, -w / 2 + .3, d, htop, wall)
    mb.box(w / 2 - .3, 0, 0, w / 2, d, htop, wall)
    mb.box(-w / 2, d - .3, 0, w / 2, d, htop, wall)
    mb.box(-w / 2, 0, 0, -w / 2 + 1.15, .32, 3.1, wall)                 # pilar kiri (stiker QRIS)
    mb.box(w / 2 - .5, 0, 0, w / 2, .32, 3.1, wall)
    mb.box(-w / 2 + .3, .3, .14, w / 2 - .3, d - .3, .16, "q_floor")
    mb.box(-w / 2 + .3, d - .32, .16, w / 2 - .3, d - .3, h1 - .2, rnd.choice(("q_int", "q_int2")))
    # plafon + papan nama + muka lantai atas
    mb.box(-w / 2, 0, h1 - .2, w / 2, d, h1, wall)
    mb.box(-w / 2 + .15, -.42, 3.12, w / 2 - .15, -.05, h1 - .05, sig_col)
    mb.box(-w / 2 + .15, -.46, 3.06, w / 2 - .15, -.4, 3.14, "q_white")
    mb.box(-w / 2 + .15, -.46, h1 - .1, w / 2 - .15, -.4, h1 - .02, "q_white")
    if floors == 2:
        mb.box(-w / 2, 0, h1, w / 2, .25, htop, wall)
        for wx in (-2.3, 2.3):
            mb.box(wx - 1.3, -.05, h1 + .9, wx + 1.3, .02, h1 + 2.6, "q_win")
            mb.box(wx - 1.4, -.1, h1 + .8, wx + 1.4, -.03, h1 + .9, "q_white")
    mb.box(-w / 2 - .1, -.1, htop, w / 2 + .1, d + .1, htop + .35, wall)
    # kanopi kecil di atas bukaan (garis warna papan)
    mb.prism_x([(-1.5, 2.92), (0, 2.92), (0, 3.06)], -w / 2 + .2, w / 2 - .2, sig_col)
    props = W.MB(name + "_in")
    stand_x, stand_y, stand_z = 2.2, -.05, 1.12
    if kind == "bengkel":
        mb.box(-w / 2 + .3, .3, .16, w / 2 - .3, d - .3, .17, "q_grey2")
        for k in range(3):                                                    # tumpukan ban
            for j in range(4):
                props.cyl(-3.6 + k * .9, d - 1.2, .17 + j * .24, .17 + j * .24 + .22, .38, "q_tire", n=14)
        props.box(-1.5, d - .45, 1.2, 2.8, d - .35, 2.6, "q_red")             # papan perkakas
        for k in range(8):
            props.box(-1.3 + k * .5, d - .5, 1.5, -1.2 + k * .5, d - .45, 2.3, "q_steel")
        _counter(props, 1.4, 3.6, .6, 1.3, 1.0, "q_grey2")
        mt = R.motor(name + "_mt", (0, 0, 0), 0, "bk_red", 1.0)
    elif kind in ("minimarket", "elektronik"):
        props.box(-w / 2 + 1.15, -.04, .14, w / 2 - .5, .02, 2.95, "q_glass")
        cols = ("q_red", "q_yellow", "q_blue", "q_food3", "q_white", "q_orange") if kind == "minimarket" else \
            ("q_black", "q_grey2", "q_steel", "q_black")
        for yy in (2.2, 4.2):
            _shelves(props, -3.2, 1.0, yy, .3, 3, rnd, cols)
        _shelves(props, -3.4, 3.6, d - .85, .3, 4, rnd, cols)
        _counter(props, 1.6, 3.8, .7, 1.4, 1.05, "q_white")
        stand_y = .62
    elif kind in ("warung", "padang", "geprek"):
        _counter(props, -1.0, 3.8, .4, 1.2, 1.0, "q_wood")
        props.box(-.9, .45, 1.06, 2.4, 1.15, 1.7, "q_glass")                  # etalase lauk
        for k in range(6):
            props.sphere(-.6 + k * .55, .8, 1.2, .2, ("q_food1", "q_food2", "q_food3", "q_food4")[k % 4], sz=.1)
        for tx in (-3.0, -1.0):                                               # meja + bangku di teras
            props.box(tx - .8, -1.9, .7, tx + .8, -1.1, .78, "q_wood2")
            for ly in (-1.85, -1.15):
                for lx in (tx - .7, tx + .7):
                    props.box(lx - .04, ly - .04, .14, lx + .04, ly + .04, .7, "q_wood")
            for by in (-2.3, -.7):
                props.box(tx - .8, by - .17, .42, tx + .8, by + .17, .48, "q_chair")
        stand_y = .38
    elif kind in ("kopi", "esteh"):
        _counter(props, -.6, 3.8, 1.0, 1.7, 1.05, "q_brown" if kind == "kopi" else "q_orange")
        props.box(-.3, 1.2, 1.1, .5, 1.6, 1.6, "q_steel")                      # mesin kopi / dispenser
        props.box(.7, 1.3, 1.1, 1.0, 1.6, 1.5, "q_black")
        for tx in (-3.2, -1.2):                                               # meja bundar + payung
            props.cyl(tx, -1.4, .14, .75, .06, "q_steel", n=8)
            props.cyl(tx, -1.4, .75, .8, .5, "q_wood2", n=16)
            props.cyl(tx, -1.4, .8, 2.3, .04, "q_steel", n=6)
            props.cyl(tx, -1.4, 2.3, 2.55, 1.1, "q_cream" if kind == "kopi" else "q_orange", n=12, r_top=.05)
        for k in range(3):                                                    # lampu gantung
            props.cyl(-.2 + k * 1.4, 1.4, 3.3, 3.5, .18, "q_lamp", n=10)
        stand_y = .98
    elif kind == "apotek":
        props.box(-w / 2 + 1.15, -.04, .14, w / 2 - .5, .02, 2.95, "q_glass")
        _shelves(props, -3.4, 3.6, d - .85, .3, 5, rnd, ("q_white", "q_green2", "q_cyan", "q_white", "q_pink"),
                 step=.5)
        _counter(props, -2.0, 3.6, 2.4, 3.0, 1.05, "q_white")
        props.box(-w / 2 + .2, -.5, 2.2, -w / 2 + .95, -.36, 2.95, "q_green2")  # salib hijau
        stand_x, stand_y = 1.0, 2.36
    elif kind == "laundry":
        for k in range(4):
            L.washer(props, -3.0 + k * 1.35, d - 1.0, .16, 1.0)
        _counter(props, 1.2, 3.8, .7, 1.4, 1.05, "q_white")
        for k in range(3):
            props.box(-3.4 + k * .9, .8, .16, -2.8 + k * .9, 1.4, .7, ("q_cloth2", "q_cloth1", "q_cloth3")[k])
        stand_y = .62
    elif kind in ("barber", "salon"):
        for k in range(3):                                                    # kursi + cermin
            x = -3.0 + k * 2.0
            props.box(x - .35, d - 2.0, .5, x + .35, d - 1.3, .62, "q_black")
            props.box(x - .35, d - 1.35, .62, x + .35, d - 1.25, 1.3, "q_black")
            props.cyl(x, d - 1.65, .14, .5, .1, "q_steel", n=8)
            props.box(x - .6, d - .36, 1.2, x + .6, d - .32, 2.4, "q_glass")
        for j in range(8):                                                    # tiang barber merah-putih-biru
            props.cyl(-w / 2 + .6, -.62, .3 + j * .3, .3 + (j + 1) * .3, .16,
                      ("q_pole_r", "q_white", "q_pole_b", "q_white")[j % 4], n=12)
        _counter(props, 2.0, 3.8, .7, 1.4, 1.05, "q_black" if kind == "barber" else "q_white")
        stand_y = .62
    elif kind in ("kelontong", "sayur"):
        _shelves(props, -3.4, 3.6, d - .85, .3, 4, rnd, ("q_yellow", "q_red", "q_food3", "q_orange", "q_white"))
        for k in range(3):                                                    # galon
            for j in range(2):
                props.cyl(-3.4 + k * .55, 1.0, .16 + j * .5, .16 + j * .5 + .46, .22, "q_galon", n=12)
        for k in range(9):                                                    # renteng jajanan
            props.box(-1.5 + k * .38, -.3, 2.0, -1.28 + k * .38, -.24, 2.85, ("q_red", "q_yellow", "q_blue")[k % 3])
        _counter(props, .6, 3.8, .7, 1.4, 1.0, "q_wood")
        if kind == "sayur":
            for k in range(4):
                props.box(-3.6 + k * 1.1, -1.6, .14, -2.7 + k * 1.1, -.8, .6, "q_wood2")
                for j in range(5):
                    props.sphere(-3.45 + k * 1.1 + j * .16, -1.2, .66, .13, ("q_food3", "q_green2")[j % 2])
        stand_y = .62
    elif kind in ("bakso", "martabak", "sate"):
        _counter(props, 1.4, 3.8, .7, 1.4, 1.0, "q_wood")
        gx = -1.6                                                             # gerobak di teras
        props.box(gx - 1.3, -1.9, .55, gx + 1.3, -.9, 1.45, "q_white" if kind != "sate" else "q_wood2")
        props.box(gx - 1.3, -1.92, 1.0, gx + 1.3, -1.88, 1.4, sig_col)
        props.box(gx - 1.2, -1.85, 1.45, gx + 1.2, -.95, 2.05, "q_glass")
        props.box(gx - 1.35, -1.95, 2.05, gx + 1.35, -.85, 2.12, "q_steel")
        for wx in (gx - .9, gx + .9):
            props.disc_y(wx, -1.97, .4, .34, .08, "q_tire", n=14)
        if kind == "bakso":
            props.cyl(gx + .6, -1.4, 1.45, 1.95, .32, "q_steel", n=14)
        elif kind == "sate":
            props.box(gx - 1.0, -1.7, 1.45, gx + .4, -1.1, 1.6, "q_black")
            for k in range(5):
                props.sphere(gx - .9 + k * .3, -1.4, 1.95 + .1 * (k % 2), .14, "q_smoke", sz=.2)
        else:
            props.cyl(gx, -1.4, 1.45, 1.55, .45, "q_black", n=16)
        stand_y = .62
    elif kind == "pulsa":
        _counter(props, -3.4, 3.6, .6, 1.3, 1.05, "q_white")
        props.box(-3.3, .65, 1.1, 1.0, 1.25, 1.5, "q_glass")
        for k in range(7):
            props.box(-3.0 + k * .55, .8, 1.12, -2.7 + k * .55, .86, 1.62, "q_black")
        for k in range(4):
            props.box(-3.4 + k * 1.8, d - .36, 1.4, -2.0 + k * 1.8, d - .32, 2.8, ("q_teal", "q_red", "q_yellow",
                                                                                   "q_blue")[k])
        stand_y = .58
    elif kind == "roti":
        props.box(-w / 2 + 1.15, -.04, .14, w / 2 - .5, .02, 2.95, "q_glass")
        _counter(props, -3.2, 3.6, 1.0, 1.7, 1.0, "q_wood2")
        props.box(-3.1, 1.05, 1.0, 1.2, 1.65, 1.6, "q_glass")
        for k in range(7):
            props.sphere(-2.8 + k * .55, 1.35, 1.14, .22, "q_bread", sz=.12)
        _shelves(props, -3.4, 3.6, d - .85, .3, 3, rnd, ("q_bread", "q_brown2", "q_cream"))
        stand_y = .98
    elif kind == "buah":
        for k in range(5):
            for j in range(2):
                x0 = -3.8 + k * 1.3
                y0 = -1.9 + j * 1.0
                props.box(x0, y0, .14, x0 + 1.15, y0 + .85, .62 + j * .25, "q_wood2")
                for q in range(6):
                    props.sphere(x0 + .2 + (q % 3) * .36, y0 + .22 + (q // 3) * .4, .7 + j * .25, .17,
                                 ("q_orange", "q_food3", "q_red", "q_yellow", "q_green2")[k])
        _counter(props, 1.6, 3.8, 1.6, 2.3, 1.0, "q_wood")
        stand_y = 1.58
    elif kind == "fotokopi":
        for k in range(3):
            props.box(-3.4 + k * 1.5, d - 2.0, .16, -2.3 + k * 1.5, d - 1.0, 1.15, "q_white")
            props.box(-3.3 + k * 1.5, d - 1.9, 1.15, -2.4 + k * 1.5, d - 1.1, 1.22, "q_grey2")
        _counter(props, .4, 3.8, .7, 1.4, 1.05, "q_white")
        stand_y = .62
    elif kind == "baju":
        for k in range(3):
            y = 2.0 + k * 1.6
            props.box(-3.4, y, 1.9, 1.0, y + .05, 1.95, "q_steel")
            for j in range(9):
                props.box(-3.3 + j * .48, y - .2, .9, -2.95 + j * .48, y + .25, 1.85,
                          ("q_cloth1", "q_cloth2", "q_cloth3", "q_cloth4")[(j + k) % 4])
        _counter(props, 1.6, 3.8, .7, 1.4, 1.05, "q_white")
        stand_y = .62
    po = props.build()
    shell = mb.build()
    root = bpy.data.objects.new(name + "_root", None)
    lp._link(root)
    for o in (shell, po):
        o.parent = root
    if kind == "bengkel":
        mt.parent = root
        mt.location = (-1.0, 3.2, .17)
        mt.rotation_euler.z = math.pi / 2 + .3
    # papan nama (teks)
    ts = .66 if len(label) <= 11 else .52
    tx = _text(name + "_sg", label, (0, -.47, 3.31), ts, txt_col, 1.6 if txt_col in ("q_white", "q_yellow", "q_cream")
               else 0.0, depth=.08)
    tx.parent = root
    V.glow(shell, {sig_col: .5, "q_int": .45, "q_int2": .45})
    # standee QRIS di kasir + stiker QRIS di pilar
    si = STAND_FOR.get(kind, rnd.randrange(12))
    sd = G.img_plane(name + "_qs", f"qstand{si:02d}", h=.78, loc=(stand_x, stand_y - .02, stand_z), em=.9)
    sd.parent = root
    sk = G.img_plane(name + "_qk", f"qstick{rnd.randrange(4)}", h=1.25, loc=(-w / 2 + .58, -.02, 1.35), em=.7)
    sk.parent = root
    root.location = (cx, (ROW_N if facing < 0 else ROW_S), G0)
    if facing > 0:
        root.rotation_euler.z = math.pi
    sgn = -1 if facing < 0 else 1

    def wp(lx, ly, lz):
        return (cx + lx * (-sgn), root.location.y + ly * (-sgn), G0 + lz)
    return {"root": root, "kind": kind, "label": label, "cx": cx, "facing": facing,
            "stand": wp(stand_x, stand_y, stand_z + .4), "sign": wp(0, -.5, 3.6), "front": wp(0, -2.0, 1.2),
            "sticker": wp(-w / 2 + .58, -.05, 1.9), "w": w}


def umkm_street(n_frames, seed=21, people=True):
    rnd = random.Random(seed)
    shops = []
    xs = sorted(XS_W + XS_E)
    for k, kind in enumerate(ROW_N_KINDS):
        shops.append(kk_outlet(f"qn{k}", xs[k], rnd) if kind == "kopikenangan" else shop(f"qn{k}", kind, xs[k], -1, rnd))
    for k, kind in enumerate(ROW_S_KINDS):
        shops.append(shop(f"qs{k}", kind, xs[k], +1, rnd))
    looks = ["mahasiswa", "hijab", "cewek", "cowok", "hijab2", "bapak", "staf", "pekerja"]
    if people:
        for k, s in enumerate(shops):
            if s.get("kk"):
                continue
            sgn = -1 if s["facing"] < 0 else 1
            # pembeli di depan kasir, menghadap toko, memegang HP
            px = s["stand"][0] + rnd.uniform(-.3, .3)
            py = s["stand"][1] + sgn * 1.3
            rot = math.pi if s["facing"] < 0 else 0.0           # pembeli menghadap ke toko
            s["buyer"] = _person_at(f"{s['root'].name}_b", looks[k % len(looks)], px, py, rot, "phone")
            # penjual di balik kasir
            sx = s["stand"][0] + rnd.uniform(-.4, .4)
            sy = s["stand"][1] - sgn * 1.25
            s["seller"] = _person_at(f"{s['root'].name}_s", "owner" if k % 3 else "teknisi", sx, sy, rot + math.pi)
    # motor parkir di trotoar UMKM
    k = 0
    for x in range(int(UX[0]) + 4, int(UX[1]) - 2, 5):
        if AVE[0][0] - 3 < x < AVE[0][1] + 3 or rnd.random() < .35:
            continue
        for yy, rz in ((UMKM[1] + .9, math.pi / 2), (UMKM[0] - .9, -math.pi / 2)):
            if yy > UMKM[1] and abs(x + 49) < 7:
                continue
            if rnd.random() < .55:
                mx, mr, mc = x + rnd.uniform(-.6, .6), rz + rnd.uniform(-.2, .2), rnd.choice(R.BIKE_COLS)
                if yy > UMKM[1] and abs(mx + 60) < 6:  # jangan menghalangi close-up warung (Q09)
                    continue
                R.motor(f"q_pm{k}", (mx, yy, G0 + .1), mr, mc, .9)
                k += 1
    return shops


# ------------------------------------------------------------------ outlet Kopi Kenangan (mengikuti foto referensi)
def kk_outlet(name, cx, rnd):
    """ruko 3 lantai fasad putih: lantai dasar terbuka + pita papan nama marun bertulisan 'kopi kenangan' + banner
    Now Open; lantai 2 kaca gelap + pagar kaca; lantai 3 kotak putih menonjol berkaca gelap dengan logo hati besar;
    atap: pagar putih + kanopi tenda. Papan tiang hati di kanan depan, pelataran parkir garis kuning berisi dua
    baris motor matic (mayoritas hitam, ada helm). Muka menghadap -y (deret utara)."""
    w, d = 10.4, 8.0
    y0 = ROW_N
    root = bpy.data.objects.new(name + "_root", None)
    lp._link(root)
    mb = W.MB(name)
    # pelataran parkir + garis kuning
    mb.box(-w / 2 - .3, -6.6, 0, w / 2 + .3, 0, .14, "kk_apron")
    for k in range(10):
        x = -w / 2 + .2 + k * 1.1
        mb.box(x - .05, -6.4, .14, x + .05, -.6, .16, "kk_line")
    mb.box(-w / 2, -3.55, .14, w / 2, -3.45, .16, "kk_line")
    # badan gedung
    h1, h2, h3 = 4.5, 8.1, 11.4
    mb.box(-w / 2, 0, 0, -w / 2 + .9, d, h3, "kk_grey")                       # pilar abu kiri
    mb.box(w / 2 - .6, 0, 0, w / 2, d, h2, "kk_white")                         # pilar putih kanan
    mb.box(-w / 2, d - .3, 0, w / 2, d, h3, "kk_white")
    mb.box(-w / 2 + .9, .4, .14, w / 2 - .6, d - .3, .16, "q_floor")
    mb.box(-w / 2 + .9, d - .32, .16, w / 2 - .6, d - .3, h1 - .3, "q_int3")    # interior gelap
    mb.box(-w / 2 + 1.2, d - 2.2, .16, w / 2 - 1.4, d - 1.5, 1.05, "q_wood")    # meja bar
    for k in range(4):                                                         # kursi/pengunjung samar
        mb.cyl(-2.6 + k * 1.6, 3.2, .16, .75, .22, "q_wood2", n=10)
    # kaca + pintu lantai dasar (kiri), sisanya terbuka
    mb.box(-w / 2 + .9, .3, .16, -1.2, .36, 3.6, "q_glass")
    mb.box(-1.25, .25, .16, -1.15, .4, 3.6, "kk_white")
    # pita papan nama marun + kanopi putih di bawahnya
    mb.box(-w / 2 + .9, -.55, 3.55, w / 2, .1, h1 + .25, "kk_maroon")
    mb.box(-w / 2 + .9, -.6, 3.45, w / 2, .1, 3.58, "kk_white")
    mb.box(-w / 2 + .9, 0, h1 + .25, w / 2, d, h1 + .45, "kk_white")
    # lantai 2: kaca gelap mundur + pagar kaca + plafon
    mb.box(-w / 2 + .9, .9, h1 + .45, w / 2 - .6, 1.0, h2 - .25, "kk_glass")
    mb.box(-w / 2 + .9, .05, h1 + .45, w / 2 - .6, .12, h1 + 1.5, "q_glass")
    mb.box(-w / 2 + .9, 0, h1 + 1.5, w / 2 - .6, .14, h1 + 1.58, "kk_white")
    for x in (-2.0, 1.4):
        mb.box(x - .04, .9, h1 + .45, x + .04, 1.02, h2 - .25, "kk_white")
    # lantai 3: kotak putih menonjol + kaca gelap + logo hati
    mb.box(-w / 2 + .9, -.5, h2 - .3, w / 2 - .3, d, h2, "kk_white")          # lis bawah
    mb.box(-w / 2 + .9, -.5, h3 - .25, w / 2 - .3, d, h3, "kk_white")         # lis atas
    mb.box(-w / 2 + .9, -.5, h2, -w / 2 + 1.15, d, h3, "kk_white")
    mb.box(w / 2 - .55, -.5, h2, w / 2 - .3, d, h3, "kk_white")
    mb.box(-w / 2 + 1.15, -.42, h2, w / 2 - .55, -.36, h3 - .25, "kk_glass")
    for x in (-1.0, 1.9):
        mb.box(x - .04, -.46, h2, x + .04, -.4, h3 - .25, "kk_grey2")
    # atap: pagar putih + kanopi tenda pelana
    mb.box(-w / 2 + .9, .2, h3, w / 2 - .3, .3, h3 + .9, "kk_white")
    for k in range(14):
        x = -w / 2 + 1.0 + k * .66
        mb.box(x - .03, .2, h3, x + .03, .3, h3 + .9, "kk_white")
    mb.prism_x([(.4, h3 + 1.9), (d / 2, h3 + 2.9), (d - .2, h3 + 1.9), (d - .2, h3 + 1.75), (d / 2, h3 + 2.75),
                (.4, h3 + 1.75)], -w / 2 + 1.0, w / 2 - .4, "kk_tent")
    for x in (-w / 2 + 1.1, 0.0, w / 2 - .5):
        mb.box(x - .06, .4, h3, x + .06, .52, h3 + 1.9, "kk_grey2")
    mb.box(-w / 2 - .02, 1.2, 2.6, -w / 2 + .02, 2.4, 3.3, "kk_white")          # unit AC di pilar
    mb.box(-w / 2 + .1, -.4, 2.5, -w / 2 + .85, 0, 3.2, "kk_white")
    shell = mb.build()
    shell.parent = root
    V.glow(shell, {"kk_maroon": .25, "q_int3": .2})
    # tiang papan nama kanan
    pole = W.MB(name + "_pole")
    pole.box(w / 2 + .05, -2.8, .14, w / 2 + .2, -2.65, 4.2, "kk_grey2")
    pole.box(w / 2 - .5, -2.84, 4.15, w / 2 + .75, -2.6, 6.1, "kk_white")
    po = pole.build()
    po.parent = root
    for nm, img, kw in (("_tx", "kk_text_w", dict(w=5.4, loc=(.4, -.58, 3.66))),
                        ("_bn", "kk_banner", dict(w=2.7, loc=(.6, -.63, 2.45))),
                        ("_hr", "kk_heart_solid", dict(h=2.55, loc=(-2.65, -.46, h2 + .3))),
                        ("_pl", "kk_pole", dict(h=1.85, loc=(w / 2 + .12, -2.87, 4.2)))):
        ip = G.img_plane(name + nm, img, em=1.0 if nm != "_hr" else 1.15, **kw)
        ip.parent = root
    sk = G.img_plane(name + "_qk", "qstick2", h=.9, loc=(-2.0, .26, 1.3), em=.8)
    sk.parent = root
    root.location = (cx, y0, G0)
    # dua baris motor matic menghadap toko (+y) + helm
    cols = ["bk_blk"] * 9 + ["bk_wht", "bk_grey", "bk_red"]
    hm = W.MB(name + "_helm")
    k = 0
    for row, yy in enumerate((-2.25, -5.0)):
        for j in range(9):
            x = -w / 2 + .75 + j * 1.1
            if row == 1 and j in (3,):
                continue
            rz = math.pi / 2 + rnd.uniform(-.1, .1)
            col = rnd.choice(cols)
            R.motor(f"{name}_m{k}", (cx + x, y0 + yy, G0 + .14), rz, col, .92)
            k += 1
            if rnd.random() < .65:                     # helm di jok
                hx, hy = cx + x - math.cos(rz) * .55, y0 + yy - math.sin(rz) * .55
                hm.sphere(hx, hy, G0 + .14 + 1.17, .2, rnd.choice(("kk_helm1", "kk_helm1", "kk_helm2", "kk_helm3")),
                          sz=.17)
    hm.build()
    for j, (px, py, rot, lk) in enumerate(((-2.4, -.7, 0.4, "hijab"), (-1.7, -.9, 2.8, "mahasiswa"),
                                           (2.8, -.6, 3.3, "cewek"))):
        L.character(f"{name}_v{j}", lk, (cx + px, y0 + py, G0 + .14), rot, hold="phone" if j != 1 else None)
    stand = (cx + 1.6, y0 + 1.0, G0 + 1.5)
    return {"root": root, "kind": "kopikenangan", "label": "KOPI KENANGAN", "cx": cx, "facing": -1, "stand": stand,
            "sign": (cx, y0 - .6, G0 + 4.0), "front": (cx, y0 - 2.0, G0 + 1.2), "sticker": (cx - 2.0, y0 + .2, G0 + 1.7),
            "w": w, "kk": True}


# ------------------------------------------------------------------ billboard QRIS + BI
def qris_billboard():
    cx, cy = BB_C
    pz = W.MB("q_bbplaza")
    pz.box(cx - 15, cy - 12, G0 - .01, cx + 15, cy + 8, G0 + .06, "tw_plaza")
    for xx in (cx - 10, cx + 10):
        pz.box(xx - .6, cy - .6, G0, xx + .6, cy + .6, G0 + 12, "kp_pole")
    pz.box(cx - 13, cy - .9, G0 + 11.5, cx + 13, cy + .8, G0 + 26.5, "q_led")
    pz.build()
    out = {}
    lg = G.img_plane("q_bb_lg", "lg_qris_w", w=17.0, loc=(cx - 3.5, cy - 1.0, G0 + 18.5), em=2.4)
    qr = G.img_plane("q_bb_qr", "qr_big", h=12.4, loc=(cx + 8.0, cy - 1.0, G0 + 12.8), em=1.2)
    _text("q_bb_tx", "SCAN. BAYAR. BERES.", (cx - 3.5, cy - 1.05, G0 + 14.0), 1.5, "q_red", 3.0, depth=.05)
    out["lg"], out["qr"] = lg, qr
    out["center"] = (cx, cy - 1.0, G0 + 19.0)
    return out


def bi_ext():
    """kompleks BI (dari video KPR) + logo BI di muka menara."""
    KP.BI_C = BI_C
    out = KP.bi_complex()
    cx, cy = BI_C
    lg = G.img_plane("q_bi_lg", "lg_bi", w=15.0, loc=(cx, cy - 5.2, G0 + 39.5), em=1.1)
    plate = W.MB("q_bi_pl")
    plate.box(cx - 8.2, cy - 5.1, G0 + 38.6, cx + 8.2, cy - 4.9, G0 + 44.6, "q_white")
    V.glow(plate.build(), {"q_white": .5})
    out["logo"] = lg
    out["face"] = (cx, cy - 6, G0 + 41)
    return out


def cbd(seed=5):
    rnd = random.Random(seed)
    b = W.MB("q_cbd")
    keep = [(BI_C[0] - 16, BI_C[1] - 32, BI_C[0] + 16, BI_C[1] + 14), (BB_C[0] - 17, BB_C[1] - 14, BB_C[0] + 17,
                                                                       BB_C[1] + 10)]
    spots = [(x, y) for x in range(-140, 146, 12) for y in (18, 32, 46, 60, 76, 92)]
    spots += [(x, y) for x in list(range(-146, -108, 12)) + list(range(108, 148, 12)) for y in (-16, -30, -44)]
    for (x, y) in spots:
        if any(a0 < x < a1 and b0 < y < b1 for a0, b0, a1, b1 in keep):
            continue
        if any(a0 - 5 < x < a1 + 5 for a0, a1 in AVE):
            continue
        w, d = rnd.uniform(7, 10), rnd.uniform(7, 10)
        h = rnd.uniform(14, 44) if y > 40 else rnd.uniform(9, 24)
        b.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + h,
              rnd.choice(("ct_glass", "ct_glass2", "ct_glass3", "ct_con", "ct_white")))
        b.box(x - w / 2 - .2, y - d / 2 - .2, G0 + h, x + w / 2 + .2, y + d / 2 + .2, G0 + h + .5, "ct_con")
        for z in range(4, int(h) - 2, 4):
            b.box(x - w / 2 - .05, y - d / 2 - .05, G0 + z, x + w / 2 + .05, y - d / 2, G0 + z + .25, "ct_con")
    b.build()


def ruko_back(seed=9):
    """ruko 2-3 lantai di belakang deret UMKM (mengisi blok sampai boulevard / jalan selatan)."""
    rnd = random.Random(seed)
    b = W.MB("q_ruko")
    for (y0, y1) in ((-12.4, -7.2), (-53.0, -47.6)):
        for x in range(int(UX[0]) + 2, int(UX[1]) - 4, 7):
            if AVE[0][0] - 3 < x + 3.5 < AVE[0][1] + 3:
                continue
            h = rnd.uniform(6.5, 10.5)
            b.box(x + .1, y0, G0, x + 6.9, y1, G0 + h, rnd.choice(WALLS))
            for z in range(3, int(h) - 1, 3):
                b.box(x + 1, y0 - .05, G0 + z, x + 6, y1 + .05, G0 + z + 1.4, "q_win")
            b.box(x, y0 - .1, G0 + h, x + 7, y1 + .1, G0 + h + .3, "ct_con")
    b.build()


def kampung(seed=17):
    rnd = random.Random(seed)
    walls = ("wall_cream2", "wall_peach", "wall_beige", "laundry_wall")
    roofs = ("roof_orange", "roof_brown")
    k = 0
    for y in range(-112, -68, 9):
        for x in range(-146, 148, 8):
            if any(a0 - 3 < x < a1 + 3 for a0, a1 in AVE) or rnd.random() < .08:
                continue
            mb, h = T.house(f"qk{k}", rnd.uniform(5.2, 6.4), rnd.uniform(5.4, 6.4), rnd, rnd.choice(walls),
                            rnd.choice(roofs))
            mb.build((x + rnd.uniform(-.5, .5), y + rnd.uniform(-.5, .5), G0 - T.Z))
            k += 1
    for y in range(-44, -16, 9):                      # kampung di luar jalan UMKM (barat & timur)
        for x in list(range(-146, -108, 8)) + list(range(110, 148, 8)):
            if rnd.random() < .1:
                continue
            mb, h = T.house(f"qk{k}", rnd.uniform(5.2, 6.4), rnd.uniform(5.4, 6.4), rnd, rnd.choice(walls),
                            rnd.choice(roofs))
            mb.build((x, y, G0 - T.Z))
            k += 1


def dressing(n_frames, seed=9):
    rnd = random.Random(seed)
    tr = W.MB("q_trees")
    for (b0, b1) in BLV:
        for xx in range(int(X0) + 3, int(X1) - 2, 9):
            if not any(a0 - 3 < xx < a1 + 3 for a0, a1 in AVE):
                for yy in (b0 - 1.2, b1 + 1.2):
                    C.street_tree(tr, xx, yy, 1.0, rnd)
    for (a0, a1) in AVE:
        for yy in range(int(Y0) + 3, int(Y1) - 2, 9):
            if not any(b0 - 3 < yy < b1 + 3 for b0, b1 in BLV) and not (UMKM[0] - 9 < yy < UMKM[1] + 9):
                for xx in (a0 - 1.2, a1 + 1.2):
                    C.street_tree(tr, xx, yy, 1.0, rnd)
    tr.build()
    lamps = W.MB("q_lamps")
    for xx in range(int(UX[0]) + 6, int(UX[1]), 12):
        if AVE[0][0] - 3 < xx < AVE[0][1] + 3 or any(abs(xx - c) < 7 for c in (25.0, -60.0)):
            continue                                          # bebaskan pandangan close-up warung & bakso
        for yy in (UMKM[0] - .4,):                            # lampu hanya sisi selatan (pandangan ke deret utara bebas)
            lamps.box(xx - .07, yy - .07, G0, xx + .07, yy + .07, G0 + 4.8, "kp_pole")
            lamps.box(xx - .3, yy - .3, G0 + 4.7, xx + .3, yy + .3, G0 + 4.9, "kp_lamp")
        # umbul-umbul / bendera kecil QRIS merah-putih melintang
    V.glow(lamps.build(), {"kp_lamp": 3.0})
    bunt = W.MB("q_bunting")
    for xx in range(int(UX[0]) + 6, int(UX[1]) - 6, 12):
        if AVE[0][0] - 8 < xx < AVE[0][1] + 8:
            continue
        for j in range(10):
            yy = UMKM[0] - .3 + j * (UMKM[1] - UMKM[0] + .6) / 10
            bunt.poly([(xx - .02, yy, G0 + 4.6), (xx - .02, yy + .55, G0 + 4.6), (xx - .02, yy + .27, G0 + 4.1)],
                      [(0, 1, 2)], "q_red" if j % 2 == 0 else "q_white")
    bunt.build()
    cars = []
    for bi, (b0, b1) in enumerate(BLV):
        for k in range(12 if bi == 0 else 8):
            lane = b0 + 2.2 if k % 2 == 0 else b1 - 2.2
            dirn = 1 if k % 2 == 0 else -1
            if k % 3 == 2:
                cr = R.motor(f"q_tm{bi}_{k}", (0, lane, G0), 0 if dirn > 0 else math.pi,
                             rnd.choice(R.BIKE_COLS), 1.0)
                sp = 9.0
            else:
                cr = R.car(f"q_tc{bi}_{k}", (0, lane, G0), 0 if dirn > 0 else math.pi,
                           R.CAR_COLS[k % len(R.CAR_COLS)], .9)
                sp = 7.0
            xs = rnd.uniform(X0 + 8, X1 - 8)
            for fk in (1, n_frames):
                x = xs + dirn * sp * (fk - 1) / 30
                while x > X1 - 3:
                    x -= (X1 - X0 - 6)
                while x < X0 + 3:
                    x += (X1 - X0 - 6)
                cr.location.x = x
                cr.keyframe_insert("location", frame=fk)
            cars.append(cr)
    for ai, (a0, a1) in enumerate(AVE):
        for k in range(4):
            lanex = a0 + 2.0 if k % 2 == 0 else a1 - 2.0
            dirn = 1 if k % 2 else -1
            cr = R.car(f"q_av{ai}_{k}", (lanex, 0, G0), math.pi / 2 if dirn > 0 else -math.pi / 2,
                       R.CAR_COLS[(k + 3) % len(R.CAR_COLS)], .9)
            ys = rnd.uniform(Y0 + 8, Y1 - 8)
            for fk in (1, n_frames):
                cr.location.y = max(Y0 + 3, min(Y1 - 3, ys + dirn * 6.0 * (fk - 1) / 30))
                cr.keyframe_insert("location", frame=fk)
            cars.append(cr)
    # pejalan kaki di trotoar UMKM
    looks = ["mahasiswa", "hijab", "cewek", "cowok", "hijab2", "bapak", "staf"]
    walkers = []
    for k in range(10):
        x = rnd.uniform(UX[0] + 6, UX[1] - 6)
        while AVE[0][0] - 3 < x < AVE[0][1] + 3 or any(abs(x - c) < 9 for c in (-58.0, 23.0, -49.0)):
            x = rnd.uniform(UX[0] + 6, UX[1] - 6)
        yy = UMKM[1] + 1.4 if k % 2 == 0 else UMKM[0] - 1.4
        p = L.character(f"q_wk{k}", looks[k % len(looks)], (x, yy, G0 + .1), math.pi / 2 if k % 2 else -math.pi / 2,
                        hold="phone" if k % 3 == 0 else None)
        dirn = 1 if k % 2 else -1
        L.walk_to(p, [(x, yy), (x + dirn * 12, yy)], 1, speed=1.3)
        walkers.append(p)
    return cars


def city_qrs(n_frames, seed=3, people=True):
    V.setup_day_light()
    base_plate()
    info = {"bi": bi_ext(), "bb": qris_billboard()}
    info["shops"] = umkm_street(n_frames, people=people)
    ruko_back()
    cbd()
    kampung()
    info["cars"] = dressing(n_frames)
    sc = bpy.context.scene
    for bg in sc.world.node_tree.nodes:
        if bg.type == "BACKGROUND" and bg.name == "Background":
            bg.inputs["Color"].default_value = lp.hex_rgba("#14204A")
            bg.inputs["Strength"].default_value = .8
    return info


# ------------------------------------------------------------------ properti panggung
def standee3d(name, img="qstand_big", h=4.0, loc=(0, 0, 0), rot_z=0.0, em=1.0):
    """standee akrilik besar: kaki + papan bergambar (pivot bawah-tengah, menghadap -y)."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    ip = G.img_plane(name + "_i", img, h=h, loc=(0, -.09, .35), em=em)
    ip.parent = root
    w = ip["w"]
    mb = W.MB(name + "_b")
    mb.box(-w / 2 - .08, -.06, .3, w / 2 + .08, .04, h + .42, "q_glass")
    mb.box(-w / 2 * .7, -.5, 0, w / 2 * .7, .5, .32, "q_black")
    mb.build(parent=root)
    root.location = loc
    root.rotation_euler.z = rot_z
    root["w"], root["h"] = w, h + .42
    return root


def card3d(name, img="card", w=3.2, loc=(0, 0, 0), rot=(0, 0, 0)):
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    ip = G.img_plane(name + "_i", img, w=w, loc=(0, -.03, 0), em=1.0, center=True)
    ip.parent = root
    mb = W.MB(name + "_b")
    h = ip["h"] if "h" in ip else w * .63
    L.rbox(mb, -w / 2, 0, -h / 2, w / 2, .05, h / 2, "q_navy", c=.08)
    mb.build(parent=root)
    root.location = loc
    root.rotation_euler = rot
    return root


def edc(name, loc=(0, 0, 0), s=1.0, rot_z=0.0):
    """mesin EDC: badan gelap, layar hijau, tombol, slot kartu."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_b")
    L.rbox(mb, -.8 * s, -.4 * s, 0, .8 * s, .4 * s, 2.6 * s, "q_black", c=.12 * s)
    L.rbox(mb, -.82 * s, -.42 * s, 2.0 * s, .82 * s, .42 * s, 2.9 * s, "q_grey2", c=.1 * s)
    for r in range(4):
        for c in range(3):
            mb.box((-.5 + c * .36) * s, -.44 * s, (.35 + r * .32) * s, (-.26 + c * .36) * s, -.4 * s,
                   (.55 + r * .32) * s, ("q_white", "q_white", "q_green")[c] if r == 0 else "q_white")
    mb.box(-.6 * s, -.43 * s, 2.86 * s, .6 * s, .1 * s, 2.92 * s, "q_black")
    mb.build(parent=root)
    sc = G.img_plane(name + "_s", "edc_scr", w=1.2 * s, loc=(0, -.44 * s, 1.55 * s), em=1.4)
    sc.parent = root
    root.location = loc
    root.rotation_euler.z = rot_z
    return root


def check_badge(name, loc, s=1.0, key_="q_scan"):
    """lencana centang hijau (piringan + centang putih) untuk efek 'scan berhasil'."""
    mb = W.MB(name)
    mb.disc_y(0, 0, 0, .5 * s, .08 * s, key_, n=24)
    pts = [(-.24, .02), (-.06, -.17), (.27, .2)]
    for (a, b) in zip(pts[:-1], pts[1:]):
        dx, dz = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dz)
        steps = 6
        for i in range(steps + 1):
            t = i / steps
            x, z = (a[0] + dx * t) * s, (a[1] + dz * t) * s
            mb.box(x - .055 * s, -.1 * s, z - .055 * s, x + .055 * s, -.05 * s, z + .055 * s, "q_white")
    ob = mb.build(loc)
    V.glow(ob, {key_: 3.0, "q_white": 2.0})
    return ob


def scan_ring(name, loc, r=.6, key_="q_scan", em=4.0):
    """cincin tipis berpendar (gelombang scan) menghadap -y."""
    mb = W.MB(name)
    n = 32
    vs, fs = [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        vs += [(math.cos(a) * r * .86, 0, math.sin(a) * r * .86), (math.cos(a) * r, 0, math.sin(a) * r)]
    fs = [(2 * i, 2 * ((i + 1) % n), 2 * ((i + 1) % n) + 1, 2 * i + 1) for i in range(n)]
    mb.poly(vs, fs, key_)
    ob = mb.build(loc)
    V.glow(ob, {key_: em})
    return ob


def money_flow_box(name, loc, w=2.0, h=1.2, d=1.2, key_="q_glass"):
    mb = W.MB(name)
    L.rbox(mb, -w / 2, -d / 2, 0, w / 2, d / 2, h, key_, c=.06)
    return mb.build(loc)
