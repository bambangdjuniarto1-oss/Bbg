"""Dunia video "Es kopi Rp20.000 vs upah barista" (KCF, isu upah barista kedai kopi).
Kota diorama METROPOLITAN PALING SIBUK (412 x 222 m): kota QRIS diperluas ke timur, TANPA panggung neon (dasar
diorama di atas latar gelap hangat, bingkai tebal solid):
  - Jalan UMKM   : outlet utama ES KOPI SUSU (ruko 2 lantai, fasad kayu + kaca, bar espresso, 2 barista, antrean
                   pembeli, ojol menunggu pesanan) menggantikan outlet kopi lama; usaha lain tetap ramai.
  - Utara        : GEDUNG PEMPROV JAWA BARAT (gedung putih beratap merah + menara bertingkat, papan nama teks biasa,
                   plaza bendera) dan billboard iklan es kopi susu Rp20.000 (generik).
  - Timur (baru) : DISTRIK METRO — menara kantor kaca, mal dengan layar LED, apartemen; DERET KEDAI KOPI berantai
                   (outlet mini sejenis) di tepi boulevard; di selatannya kampung padat dengan RUMAH GARASI tempat
                   usaha kopi bermula (meja lipat, gerobak kopi, kalender 2019).
  - Jalan        : macet pagi — mobil, motor, banyak ojol (jaket warna-warni, bukan merek mana pun).
Set berdiri sendiri (lantai z=0): bar_set (potongan interior bar kopi), studio (panggung TEBAL non-neon),
props: iced_coffee, espresso_machine, grinder, barista, clock3d, banknote, coin.
Merek kopi di video hanya ditulis sebagai teks pada pelat/kartu berita; outlet di diorama GENERIK."""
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
import world_amdk as A  # noqa: E402
import world_kpr as KP  # noqa: E402,F401  (palet gedung)
import world_qrs as Q  # noqa: E402

G0 = Q.G0
XE = 262.0                                     # tepi timur kota (QRIS: 150)
AVE_E = (152.0, 160.0)
METRO = (166.0, 12.0, 256.0, 100.0)            # distrik menara (x0, y0, x1, y1)
ROW_E_Y = -7.0                                 # muka deret kedai kopi timur (menghadap +y ke boulevard)
ROW_E_X = [172.0, 186.0, 200.0, 214.0, 228.0, 242.0]
KAMPUNG_E = (166.0, -112.0, 256.0, -20.0)
GARAGE_C = (206.0, -32.0)                      # rumah garasi (menghadap -y ke jalan kampung di selatannya)
HERO_IDX = 3                                   # indeks outlet utama di deret utara Jalan UMKM

lp.PAL.update({
    # kopi & gelas
    "kc_coffee": "#5A3322", "kc_coffee2": "#7B4A2E", "kc_mix": "#A8774E", "kc_milk": "#EAD7BA", "kc_ice": "#E8F4FA",
    "kc_plastic": "#F4F8FB", "kc_lid": "#F7F9FB", "kc_straw": "#1F1D1C", "kc_sticker": "#6B3F24",
    "kc_bean": "#4A2C1C", "kc_steel": "#C9CED4", "kc_steel2": "#8D949C", "kc_black": "#1B1B1D",
    "kc_accent": "#D8893A", "kc_cream": "#F4E8D2", "kc_brown": "#6B4128", "kc_brown2": "#4B2C1A",
    "kc_wood": "#A86E3F", "kc_wood2": "#C48A55", "kc_frame": "#232325", "kc_int": "#F3E2C4",
    "kc_tee": "#1E1E22", "kc_apron": "#7A4B2C", "kc_apron2": "#E9C27A", "kc_cap": "#1E1E22",
    "kc_awn1": "#6B4128", "kc_awn2": "#F4E8D2", "kc_tile1": "#D9C3A3", "kc_tile2": "#C7AC88",
    "kc_menu": "#202322", "kc_green": "#2F7D4A", "kc_plant": "#3F8A3A", "kc_pot": "#B7643A",
    # panggung tebal
    "st_ground": "#2A1A12", "st_plat": "#F2E3C8", "st_rim": "#C9773A", "st_rim2": "#7A4527", "st_back1": "#E0A23C",
    "st_back2": "#C2552E", "st_back3": "#F2E3C8", "st_back4": "#8C4A2B",
    # kota
    "pv_white": "#F5F2EA", "pv_roof": "#B5452E", "pv_roof2": "#8F3220", "pv_trim": "#D8CDB6", "pv_gold": "#D8A630",
    "mt_glass1": "#4C6E95", "mt_glass2": "#365A7E", "mt_glass3": "#6C8FB3", "mt_con": "#D8D9D6", "mt_mall": "#E9E1D2",
    "mt_led": "#101522", "jk_1": "#E2572B", "jk_2": "#1F7A4A", "jk_3": "#1E1E22", "jk_4": "#2E5FBF", "helm_1": "#F2F2F0",
    "helm_2": "#1E1E22", "dio_edge": "#5A3A26", "dio_edge2": "#3C271A",
    # uang & jam
    "cash_r": "#CD344E", "cash_r2": "#B0203A", "cash_g": "#2E8C60", "coin_g": "#E3B23C", "coin_g2": "#B8892A",
    "clk_face": "#FBF7EE", "clk_rim": "#2A2A2E", "clk_hand": "#1E1E22", "clk_red": "#D8262F", "clk_fill": "#F2B705",
})

LOOK_BARISTA = [
    dict(skin="skin2", top="kc_tee", sleeve="kc_tee", bottom="c_black", shoe="shoe_dk", hair="cap",
         hair_col="kc_cap", acc=("apron",), apron="kc_apron", apron2="kc_apron2"),
    dict(skin="skin1", top="kc_tee", sleeve="kc_tee", bottom="c_black", shoe="shoe_dk", hair="bun",
         hair_col="hair_blk", acc=("apron",), apron="kc_apron", apron2="kc_apron2"),
    dict(skin="skin3", top="kc_tee", sleeve="kc_tee", bottom="c_black", shoe="shoe_dk", hair="short",
         hair_col="hair_blk", acc=("apron",), apron="kc_apron", apron2="kc_apron2"),
    dict(skin="skin1", top="kc_tee", sleeve="kc_tee", bottom="c_black", shoe="shoe_dk", hair="hijab",
         hair_col="kc_brown2", acc=("apron",), apron="kc_apron", apron2="kc_apron2"),
]
OJOL_JK = ("jk_1", "jk_2", "jk_3", "jk_4")


def _text(name, body, loc, size, key="kc_cream", em=0.0, rot=(math.pi / 2, 0, 0), depth=.1):
    return H.text(name, body, size, key, depth=depth, loc=loc, rot=rot, emission=em)


def _root(name, loc=(0, 0, 0), rot_z=0.0):
    r = bpy.data.objects.new(name, None)
    lp._link(r)
    r.location = loc
    r.rotation_euler.z = rot_z
    return r


# ================================================================== PROPS
def iced_coffee(name, s=1.0, loc=(0, 0, 0), rot_z=0.0, lid=True, straw=True, sticker=True, fill=.86, em=.0):
    """gelas plastik es kopi susu (tinggi 1.0 pada s=1): kopi di bawah, gradasi, susu di atas, es batu,
    tutup datar, sedotan hitam. Pivot bawah-tengah. Kembali root (Empty) — anak: cup/liquid/ice/lid/straw."""
    root = _root(name, loc, rot_z)
    root.scale = (s, s, s)
    prof = [(0, 0), (.3, 0), (.31, .02), (.4, 1.0), (.42, 1.0), (.42, 1.02), (.4, 1.02), (.29, .03), (0, .03)]
    cb = W.MB(name + "_cup")
    A.lathe(cb, 0, 0, 0, [(0, 0), (.3, 0), (.4, 1.0), (.405, 1.0)], "kc_plastic", n=28)
    cup = cb.build(parent=root)
    V.set_mat(cup, V.glass_tint("kc_plastic", .16, "kc_cupglass"))
    lq = W.MB(name + "_lq")
    top = fill

    def r_at(z):
        return .285 + (.385 - .285) * z
    bands = [(.035, top * .46, "kc_coffee"), (top * .46, top * .58, "kc_mix"), (top * .58, top, "kc_milk")]
    for z0, z1, k in bands:
        A.lathe(lq, 0, 0, 0, [(0, z0), (r_at(z0), z0), (r_at(z1), z1), (0, z1)], k, n=24)
    liq = lq.build(parent=root)
    if em:
        V.glow(liq, {"kc_milk": em * .5, "kc_mix": em * .3})
    ic = W.MB(name + "_ice")
    rnd = random.Random(name)
    for k in range(5):
        a = k * 1.25 + rnd.uniform(-.2, .2)
        rr = .18 + rnd.uniform(-.04, .04)
        x, y = rr * math.cos(a), rr * math.sin(a)
        z = top - .12 + rnd.uniform(-.05, .06)
        c = .085
        ic.box(x - c, y - c, z - c, x + c, y + c, z + c, "kc_ice")
    io = ic.build(parent=root)
    V.set_mat(io, V.glass_tint("kc_ice", .35, "kc_iceglass"))
    out = {"root": root, "cup": cup, "liq": liq}
    if lid:
        ld = W.MB(name + "_lid")
        ld.cyl(0, 0, 1.0, 1.045, .43, "kc_lid", n=28)
        ld.cyl(0, 0, 1.045, 1.07, .16, "kc_lid", n=16)
        lo = ld.build(parent=root)
        V.set_mat(lo, V.glass_tint("kc_lid", .3, "kc_lidglass"))
        out["lid"] = lo
    if straw:
        st = W.MB(name + "_straw")
        st.cyl(0, 0, 0, 1.0, .03, "kc_straw", n=8)
        so = st.build(parent=root)
        so.location = (.06, .02, .25)
        so.rotation_euler = (0, math.radians(11), 0)
        out["straw"] = so
    if sticker:
        sk = W.MB(name + "_stk")
        sk.disc_y(0, -.345, .52, .13, .02, "kc_sticker", n=18)
        sk.disc_y(0, -.357, .52, .085, .01, "kc_cream", n=14)
        out["sticker"] = sk.build(parent=root)
    return out


def espresso_machine(mb, x, y, z, s=1.0, groups=2):
    """mesin espresso komersial (menghadap -y): badan baja, panel aksen, group head + portafilter, tatakan."""
    w, d, h = .82 * groups * s, .7 * s, .72 * s
    mb.box(x - w / 2, y - d / 2, z, x + w / 2, y + d / 2, z + h, "kc_steel")
    mb.box(x - w / 2 - .02, y - d / 2 - .02, z + h * .62, x + w / 2 + .02, y - d / 2 + .04, z + h * .9, "kc_accent")
    mb.box(x - w / 2, y - d / 2, z + h, x + w / 2, y + d / 2, z + h + .05 * s, "kc_steel2")
    for k in range(3):                                         # cangkir di atas mesin
        mb.cyl(x - w / 3 + k * w / 3, y, z + h + .05 * s, z + h + .2 * s, .07 * s, "kc_cream", n=10)
    mb.box(x - w / 2 + .05, y - d / 2 - .22 * s, z, x + w / 2 - .05, y - d / 2, z + .06 * s, "kc_steel2")
    for g in range(groups):
        gx = x - w / 2 + (g + .5) * w / groups
        mb.cyl(gx, y - d / 2 - .1 * s, z + h * .42, z + h * .6, .09 * s, "kc_steel2", n=12)
        mb.box(gx - .05 * s, y - d / 2 - .5 * s, z + h * .44, gx + .05 * s, y - d / 2 - .1 * s, z + h * .5, "kc_black")
        mb.box(gx - .04 * s, y - d / 2 - .1 * s, z + h * .55, gx + .04 * s, y - d / 2 - .04 * s, z + h * .62, "clk_red")
    mb.cyl(x + w / 2 - .06 * s, y - d / 2 - .12 * s, z + h * .15, z + h * .6, .018 * s, "kc_steel2", n=6)


def grinder(mb, x, y, z, s=1.0):
    mb.box(x - .16 * s, y - .2 * s, z, x + .16 * s, y + .2 * s, z + .1 * s, "kc_black")
    mb.cyl(x, y, z + .1 * s, z + .55 * s, .13 * s, "kc_black", n=12)
    mb.cyl(x, y, z + .55 * s, z + .62 * s, .1 * s, "kc_steel2", n=12)
    A.lathe(mb, x, y, z + .62 * s, [(.06 * s, 0), (.2 * s, .32 * s), (0, .33 * s)], "kc_bean", n=14)


def cup_stack(mb, x, y, z, n=8, s=1.0):
    for k in range(n):
        mb.cyl(x, y, z + k * .045 * s, z + k * .045 * s + .05 * s, (.15 + .0) * s, "kc_plastic", n=12, r_top=.17 * s)


def barista(name, k=0, loc=(0, 0, 0), rot=0.0, s=L.CH_S, hold=None):
    return L.character(name, LOOK_BARISTA[k % len(LOOK_BARISTA)], loc, rot, s=s, hold=hold)


def clock3d(name, loc, r=1.0, rot_z=0.0):
    """jam dinding besar menghadap -y. return dict root, hour (jarum), minute, ring (busur pengisi bisa dianimasi)."""
    root = _root(name, loc, rot_z)
    mb = W.MB(name + "_f")
    mb.disc_y(0, .16, 0, r * 1.08, .16, "clk_rim", n=48)
    mb.disc_y(0, 0, 0, r, .06, "clk_face", n=48)
    for k in range(12):
        a = k * math.pi / 6
        L_ = .16 if k % 3 == 0 else .09
        x, z = math.sin(a) * r * .84, math.cos(a) * r * .84
        mb.box(x - .03, -.1, z - L_ / 2, x + .03, -.075, z + L_ / 2, "clk_hand")
    face = mb.build(parent=root)
    V.glow(face, {"clk_face": .25})
    hands = {}
    for nm, ln, wd in (("hour", .5, .07), ("minute", .78, .045)):
        hb = W.MB(f"{name}_{nm}")
        hb.box(-wd / 2, -.12, -.08, wd / 2, -.08, ln * r, "clk_hand")
        ho = hb.build(parent=root)
        ho.location = (0, -.02 if nm == "hour" else -.05, 0)
        hands[nm] = ho
    cap = W.MB(name + "_cap")
    cap.disc_y(0, -.17, 0, .08, .04, "clk_red", n=12)
    cap.build(parent=root)
    return {"root": root, **hands}


def clock_sector(name, r, a0_deg, a1_deg, key_="clk_fill", y=-.068, n=36):
    """irisan lingkaran (untuk 'jam kerja' terisi): sudut searah jarum jam dari jam 12."""
    mb = W.MB(name)
    pts = [(0.0, 0.0)]
    for i in range(n + 1):
        a = math.radians(a0_deg + (a1_deg - a0_deg) * i / n)
        pts.append((math.sin(a) * r, math.cos(a) * r))
    vs = [(x, y, z) for x, z in pts]
    fs = [(0, i + 1, i) for i in range(1, n + 1)]
    mb.poly(vs, fs, key_)
    ob = mb.build()
    V.glow(ob, {key_: .5})
    return ob


def banknote(name, img="note_100", w=2.4, loc=(0, 0, 0), rot=(0, 0, 0)):
    """uang kertas ILUSTRASI (tekstur buatan sendiri, bukan desain uang asli), bidang tipis menghadap -y."""
    ob = G.img_plane(name, img, w=w, loc=loc, em=.6, center=True)
    ob.rotation_euler = rot
    return ob


def coin(name, loc, s=1.0):
    mb = W.MB(name)
    mb.disc_y(0, 0, 0, .5 * s, .14 * s, "coin_g", n=24)
    mb.disc_y(0, -.075 * s, 0, .4 * s, .02 * s, "coin_g2", n=24)
    ob = mb.build(loc)
    V.glow(ob, {"coin_g": .25})
    t = _text(name + "_t", "Rp", (0, -.09 * s, -.16 * s), .34 * s, "coin_g2", 0.0, depth=.03)
    t.parent = ob
    return ob


# ================================================================== OUTLET KOPI
def outlet(name, cx, cy, rot_z=0.0, big=True, people=True, seed=1, sign="ES KOPI SUSU"):
    """kedai es kopi susu GENERIK (muka menghadap -y lokal, dasar di z lokal 0).
    big: ruko 2 lantai (outlet utama) — kecil: kios 1 lantai untuk deret berantai."""
    rnd = random.Random(seed)
    root = _root(name + "_root", (cx, cy, G0), rot_z)
    w, d = (10.4, 8.0) if big else (8.0, 6.2)
    h1 = 4.4 if big else 4.0
    h2 = 7.8 if big else 4.9
    mb = W.MB(name)
    mb.box(-w / 2 - .4, -3.4, 0, w / 2 + .4, 0, .14, "kc_tile1")             # teras keramik
    for i in range(int(w / .8) + 1):
        x = -w / 2 - .4 + i * .8
        mb.box(x, -3.4, .14, x + .4, 0, .15, "kc_tile2")
    mb.box(-w / 2, 0, 0, -w / 2 + .4, d, h2, "kc_frame")                    # dinding samping
    mb.box(w / 2 - .4, 0, 0, w / 2, d, h2, "kc_frame")
    mb.box(-w / 2, d - .3, 0, w / 2, d, h2, "kc_int")
    mb.box(-w / 2 + .4, .3, .14, w / 2 - .4, d - .3, .16, "kc_tile1")
    mb.box(-w / 2 + .4, .3, h1 - .12, w / 2 - .4, d - .3, h1, "kc_int")    # plafon
    # fasad atas: bilah kayu vertikal + kotak papan nama
    mb.box(-w / 2, 0, h1, w / 2, .35, h2, "kc_brown2")
    for i in range(int(w / .42)):
        x = -w / 2 + .2 + i * .42
        mb.box(x, -.08, h1 + .1, x + .26, 0, h2 - .1, "kc_wood" if i % 2 else "kc_wood2")
    mb.box(-w / 2 - .1, -.12, h2, w / 2 + .1, d + .1, h2 + .3, "kc_frame")
    sz = h1 - .15
    mb.box(-w / 2 + .6, -.75, sz - 1.25, w / 2 - .6, -.1, sz - .05, "kc_brown")      # papan nama
    mb.box(-w / 2 + .5, -.8, sz - 1.32, w / 2 - .5, -.7, sz - 1.25, "kc_accent")
    # kanopi belang
    for i in range(int(w / .7)):
        x = -w / 2 + i * .7
        mb.poly([(x, -.1, sz - 1.4), (x + .7, -.1, sz - 1.4), (x + .7, -1.6, sz - 2.0), (x, -1.6, sz - 2.0)],
                [(0, 1, 2, 3)], "kc_awn1" if i % 2 == 0 else "kc_awn2")
    # rangka kaca depan (pintu terbuka di kanan)
    for x in (-w / 2 + .4, -1.4, 1.4):
        mb.box(x - .06, -.06, .14, x + .06, .06, sz - 1.4, "kc_frame")
    mb.box(-w / 2 + .4, -.06, sz - 1.5, w / 2 - .4, .06, sz - 1.4, "kc_frame")
    mb.box(-w / 2 + .45, -.02, .14, -1.46, .02, sz - 1.5, "q_glass")
    # bar: meja bar memanjang + mesin + grinder + tumpukan gelas + POS + rak ambil pesanan
    by = d - 2.6
    mb.box(-w / 2 + .8, by, .14, w / 2 - .8, by + .9, 1.15, "kc_wood")
    mb.box(-w / 2 + .75, by - .05, 1.15, w / 2 - .75, by + .95, 1.22, "kc_brown2")
    espresso_machine(mb, -1.6, by + .45, 1.22, 1.15)
    grinder(mb, .1, by + .45, 1.22, 1.1)
    cup_stack(mb, .8, by + .3, 1.22, 9)
    cup_stack(mb, 1.15, by + .3, 1.22, 7)
    mb.box(2.4, by + .15, 1.22, 2.95, by + .5, 1.6, "kc_black")                       # POS
    mb.box(2.42, by + .14, 1.3, 2.93, by + .16, 1.58, "q_scan")
    # rak belakang + papan menu
    for z in (1.9, 2.6):
        mb.box(-w / 2 + .8, d - .75, z - .06, w / 2 - .8, d - .3, z, "kc_wood2")
        for k in range(10):
            x = -w / 2 + 1.1 + k * (w - 2.2) / 9
            mb.cyl(x, d - .52, z, z + .38, .14, ("kc_accent", "kc_cream", "kc_brown", "kc_green")[k % 4], n=10)
    shell = mb.build(parent=root)
    V.glow(shell, {"kc_int": .25, "kc_accent": .25, "q_scan": 1.2})
    menu = G.img_plane(name + "_menu", "menu_kcf", w=min(4.6, w - 2.4), loc=(0, d - .33, 2.95), em=.9)
    menu.parent = root
    tx = _text(name + "_tx", sign, (0, -.78, sz - 1.02), .62 if big else .5, "kc_cream", .35, depth=.07)
    tx.parent = root
    # ikon gelas di ujung papan nama
    ic = iced_coffee(name + "_ic", .95, (w / 2 - 1.1, -.9, sz - 1.25), sticker=False)
    ic["root"].parent = root
    # rak ambil pesanan dekat pintu berisi gelas es kopi
    pk = W.MB(name + "_pk")
    pk.box(1.7, .45, .14, w / 2 - .5, 1.05, 1.0, "kc_wood")
    pk.build(parent=root)
    cups = []
    for k in range(4):
        c = iced_coffee(f"{name}_pc{k}", .42, (1.95 + k * .55, .75, 1.0), sticker=False)
        c["root"].parent = root
        cups.append(c)
    # papan A berdiri + meja teras
    ab = W.MB(name + "_ab")
    ab.prism_x([(-.45, 0), (.45, 0), (0, 1.3)], -.5, .5, "kc_menu")
    abo = ab.build(parent=root)
    abo.location = (-w / 2 + 1.3, -2.4, .14)
    at = _text(name + "_abt", "20K", (-w / 2 + 1.3, -2.95, .75), .34, "kc_apron2", .3, depth=.03)
    at.parent = root
    at.rotation_euler = (math.radians(68), 0, 0)
    tb = W.MB(name + "_tb")
    for tx_ in (-1.0, 1.0) if big else (-.6,):
        tb.cyl(tx_, -2.0, .14, .95, .05, "kc_black", n=8)
        tb.cyl(tx_, -2.0, .95, 1.0, .42, "kc_wood2", n=16)
        for sx in (-.6, .6):
            tb.cyl(tx_ + sx, -2.0, .14, .6, .2, "kc_black", n=10)
    tb.build(parent=root)
    out = {"root": root, "w": w, "d": d, "cups": cups, "sign_z": sz - .7, "bar_y": by}

    def wpt(lx, ly, lz):
        c, s_ = math.cos(rot_z), math.sin(rot_z)
        return (cx + lx * c - ly * s_, cy + lx * s_ + ly * c, G0 + lz)
    out["wpt"] = wpt
    out["sign"] = wpt(0, -.8, sz - .7)
    out["front"] = wpt(0, -2.0, 1.2)
    out["counter"] = wpt(-.6, by + .4, 1.6)
    out["pickup"] = wpt(2.8, .75, 1.3)
    if people:
        bs = []
        for k, (lx, hold) in enumerate(((-1.6, None), (2.65, None)) if big else ((-1.0, None),)):
            b = barista(f"{name}_br{k}", k + seed, wpt(lx, by + 1.55, .14), rot_z, hold=hold)
            if k == 0:
                L.pose(b, "arms_fwd")
            bs.append(b)
        out["baristas"] = bs
        qs = []
        looks = ["mahasiswa", "hijab", "cewek", "pekerja", "cowok", "hijab2"]
        nq = 4 if big else 2
        for k in range(nq):
            lx = 2.6 - k * .05
            ly = -.6 - k * 1.05
            p = L.character(f"{name}_q{k}", looks[(k + seed) % len(looks)], wpt(lx, ly, .14), rot_z + math.pi,
                            hold="phone" if k % 2 else None)
            qs.append(p)
        out["queue"] = qs
        rd = []
        for k in range(3 if big else 1):
            lx = -w / 2 + 1.6 + k * 1.6
            mo = R.rider_motor(f"{name}_oj{k}", wpt(lx, -4.6 - (k % 2) * .4, 0), rot_z + math.pi / 2 + rnd.uniform(-.15, .15),
                               rnd.choice(R.BIKE_COLS), OJOL_JK[(k + seed) % 4], "helm_1" if k % 2 else "helm_2",
                               .78)
            rd.append(mo)
        out["ojol"] = rd
    return out


def hero_outlet(name, cx, rnd):
    """pengganti Q.kk_outlet: outlet utama di deret utara Jalan UMKM (muka menghadap -y)."""
    o = outlet(name, cx, Q.ROW_N, 0.0, big=True, people=True, seed=2)
    o.update({"kind": "kopi_hero", "label": "ES KOPI SUSU", "cx": cx, "facing": -1, "kk": True,
              "stand": (cx + 2.4, Q.ROW_N + 2.0, G0 + 1.5), "sticker": (cx - 4.6, Q.ROW_N + .2, G0 + 1.7)})
    return o


Q.kk_outlet = hero_outlet


# ================================================================== KOTA
def base_plate():
    """dasar diorama di atas latar gelap hangat — TANPA grid/bingkai neon (bingkai tanah tebal solid)."""
    X0, Y0, X1, Y1 = Q.X0, Q.Y0, XE, Q.Y1
    g = W.MB("k_ground")
    g.box(X0, Y0, -.3, X1, Y1, 0, "pk_ground")
    g.box(X0, Y0, -3.6, X1, Y1, -.3, "dio_soil")
    for z in (-1.3, -2.5):
        g.box(X0 - .02, Y0 - .02, z - .2, X1 + .02, Y1 + .02, z, "dio_soil2")
    g.box(X0 + .5, Y0 + .5, -4.6, X1 - .5, Y1 - .5, -3.6, "dio_base")
    g.box(X0 - 1.2, Y0 - 1.2, -5.4, X1 + 1.2, Y1 + 1.2, -4.6, "dio_edge")
    g.box(X0, Y0, 0, X1, Y1, G0 - .02, "pk_grass")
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
        for (b0, b1) in Q.BLV:                                   # zebra cross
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
    # jalan kampung timur (di depan rumah garasi) + trotoar deret kopi timur
    gx, gy = GARAGE_C
    g.box(KAMPUNG_E[0], gy - 10.0, G0 - .015, KAMPUNG_E[2], gy - 5.0, G0 + .005, "pk_asph")
    g.box(METRO[0] - 2, -18.0, G0 - .015, METRO[2] + 2, ROW_E_Y, G0 + .1, "tw_plaza")
    g.box(METRO[0], METRO[1], G0 - .015, METRO[2], METRO[3], G0 + .06, "tw_plaza")
    g.build()
    # latar: lantai gelap matte jauh di bawah + kubah hangat (bukan neon)
    fl = W.MB("k_floor")
    fl.box(-900, -900, -40.2, 900, 900, -40.0, "st_ground")
    fl.build()
    sc = bpy.context.scene
    for bg in sc.world.node_tree.nodes:
        if bg.type == "BACKGROUND" and bg.name == "Background":
            bg.inputs["Color"].default_value = lp.hex_rgba("#2B1D16")
            bg.inputs["Strength"].default_value = .8


def pemprov():
    """gedung pemerintahan provinsi (ilustrasi generik): sayap putih beratap merah, menara tengah bertingkat
    dengan puncak runcing, papan nama TEKS 'PEMPROV JAWA BARAT', plaza + tiang bendera."""
    cx, cy = Q.BI_C
    mb = W.MB("pv")
    w, d, h = 22.0, 12.0, 8.5
    mb.box(cx - w / 2, cy - d / 2, G0, cx + w / 2, cy + d / 2, G0 + h, "pv_white")
    mb.box(cx - w / 2 - .4, cy - d / 2 - .4, G0, cx + w / 2 + .4, cy + d / 2 + .4, G0 + 1.2, "pv_trim")
    for k in range(11):                                     # jendela lengkung + pilaster
        x = cx - w / 2 + 1.5 + k * (w - 3) / 10
        mb.box(x - .55, cy - d / 2 - .05, G0 + 2.0, x + .55, cy - d / 2, G0 + 6.4, "q_win")
        mb.box(x + 1.0, cy - d / 2 - .25, G0 + 1.2, x + 1.25, cy - d / 2, G0 + h, "pv_trim")
    # atap limas merah
    mb.prism_x([(cy - d / 2 - .8, G0 + h), (cy + d / 2 + .8, G0 + h), (cy, G0 + h + 4.2)], cx - w / 2 - .8,
               cx + w / 2 + .8, "pv_roof")
    # menara tengah: 3 tingkat atap + puncak runcing berbola
    tw, td = 10.0, 10.0
    mb.box(cx - tw / 2, cy - td / 2 - 2, G0, cx + tw / 2, cy + td / 2 - 2, G0 + 14, "pv_white")
    for k in range(5):
        x = cx - 3.6 + k * 1.8
        mb.box(x - .45, cy - td / 2 - 2.05, G0 + 2, x + .45, cy - td / 2 - 2, G0 + 7.5, "q_win")
    z = G0 + 14
    for k, (rw, rh) in enumerate(((12.0, 2.6), (8.6, 2.4), (5.6, 2.2))):
        mb.prism_x([(cy - 2 - rw / 2, z), (cy - 2 + rw / 2, z), (cy - 2, z + rh)], cx - rw / 2, cx + rw / 2,
                   "pv_roof2" if k % 2 else "pv_roof")
        mb.prism_y([(cx - rw / 2, z), (cx + rw / 2, z), (cx, z + rh)], cy - 2 - rw / 2, cy - 2 + rw / 2,
                   "pv_roof2" if k % 2 else "pv_roof")
        z += rh * .78
    mb.cyl(cx, cy - 2, z, z + 7.5, .16, "pv_gold", n=8)
    for k in range(6):
        mb.sphere(cx, cy - 2, z + 1.2 + k * 1.05, .42, "pv_gold")
    mb.build()
    # papan nama (teks biasa) + plaza bendera
    pl = W.MB("pv_pl")
    pl.box(cx - 11.5, cy - d / 2 - 2.6, G0 + 9.2, cx + 11.5, cy - d / 2 - 2.35, G0 + 11.6, "kc_brown2")
    V.glow(pl.build(), {"kc_brown2": .2})
    tx = _text("pv_tx", "PEMPROV JAWA BARAT", (cx, cy - d / 2 - 2.7, G0 + 9.85), 1.2, "pv_gold", .9, depth=.12)
    pz = W.MB("pv_plaza")
    pz.box(cx - 15, cy - 32, G0 - .01, cx + 15, cy - 8, G0 + .06, "tw_plaza")
    pz.box(cx - 6, cy - 26, G0 + .06, cx + 6, cy - 14, G0 + .3, "pk_grass")
    for i, x in enumerate((cx - 8, cx, cx + 8)):
        pz.box(x - .1, cy - 27, G0, x + .1, cy - 26.8, G0 + 11, "kp_pole")
        pz.box(x + .1, cy - 27, G0 + 9.6, x + 2.6, cy - 26.95, G0 + 10.3, "flag_red")
        pz.box(x + .1, cy - 27, G0 + 8.9, x + 2.6, cy - 26.95, G0 + 9.6, "tee")
    pz.build()
    return {"face": (cx, cy - d / 2 - 2, G0 + 12), "text": tx, "plaza": (cx, cy - 22, G0)}


def ad_billboard():
    cx, cy = Q.BB_C
    pz = W.MB("k_bbplaza")
    pz.box(cx - 15, cy - 12, G0 - .01, cx + 15, cy + 8, G0 + .06, "tw_plaza")
    for xx in (cx - 10, cx + 10):
        pz.box(xx - .6, cy - .6, G0, xx + .6, cy + .6, G0 + 12, "kp_pole")
    pz.box(cx - 13.4, cy - .9, G0 + 11.5, cx + 13.4, cy + .8, G0 + 27.0, "mt_led")
    pz.build()
    im = G.img_plane("k_bb_im", "bb_kcf", w=26.0, loc=(cx, cy - 1.0, G0 + 12.0), em=1.4)
    return {"img": im, "center": (cx, cy - 1.0, G0 + 19.5)}


def metro_east(seed=7):
    """distrik menara timur: menara kaca tinggi, mal + layar LED, apartemen balkon."""
    rnd = random.Random(seed)
    x0, y0, x1, y1 = METRO
    b = W.MB("mt_towers")
    out = {"towers": []}
    # mal (sudut barat daya distrik) + layar LED
    mx0, my0, mx1, my1 = x0 + 2, y0 + 4, x0 + 34, y0 + 22
    b.box(mx0, my0, G0, mx1, my1, G0 + 14, "mt_mall")
    b.box(mx0 - .3, my0 - .3, G0 + 14, mx1 + .3, my1 + .3, G0 + 14.6, "mt_con")
    b.box(mx0 + 2, my0 - .05, G0 + .2, mx1 - 2, my0, G0 + 4.0, "q_glass")
    for z in (6.0, 10.0):
        b.box(mx0, my0 - .1, G0 + z, mx1, my0, G0 + z + .5, "kc_accent")
    b.box(mx0 + 8, my0 - .6, G0 + 5.4, mx1 - 4, my0 - .1, G0 + 13.4, "mt_led")
    led = G.img_plane("mt_led_im", "bb_kcf", w=mx1 - mx0 - 13, loc=((mx0 + 8 + mx1 - 4) / 2, my0 - .62, G0 + 5.6),
                      em=1.5)
    out["mall"] = ((mx0 + mx1) / 2, my0, G0 + 10)
    out["led"] = led
    # menara kantor & apartemen
    spots = [(x, y) for x in range(int(x0) + 6, int(x1) - 4, 13) for y in range(int(y0) + 32, int(y1) - 4, 14)]
    spots += [(x, y0 + 12) for x in range(int(mx1) + 8, int(x1) - 4, 13)]
    for (x, y) in spots:
        w, d = rnd.uniform(8, 10.5), rnd.uniform(8, 10.5)
        tall = y > y0 + 40
        h = rnd.uniform(34, 72) if tall else rnd.uniform(18, 34)
        kind = rnd.random()
        if kind < .6:                                         # menara kaca
            col = rnd.choice(("mt_glass1", "mt_glass2", "mt_glass3"))
            b.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + h, col)
            for z in range(3, int(h) - 1, 3):
                b.box(x - w / 2 - .06, y - d / 2 - .06, G0 + z, x + w / 2 + .06, y + d / 2 + .06, G0 + z + .22,
                      "mt_con")
            b.box(x - w / 2 + 1, y - d / 2 + 1, G0 + h, x + w / 2 - 1, y + d / 2 - 1, G0 + h + 2.2, "mt_con")
        else:                                                 # apartemen balkon
            b.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + h, rnd.choice(("q_wall1", "q_wall3", "q_wall4")))
            for z in range(3, int(h) - 1, 3):
                b.box(x - w / 2 - .5, y - d / 2 - .6, G0 + z, x + w / 2 + .5, y - d / 2, G0 + z + .2, "mt_con")
                for i in range(int(w / 2)):
                    xx = x - w / 2 + .6 + i * 2
                    b.box(xx, y - d / 2 - .02, G0 + z + .5, xx + 1.2, y - d / 2, G0 + z + 2.2, "q_win")
        out["towers"].append((x, y, h))
    b.build()
    return out


def coffee_row(n_frames, seed=31, people=True):
    """deret kedai kopi berantai di sisi selatan boulevard timur (muka menghadap +y)."""
    outs = []
    for k, x in enumerate(ROW_E_X):
        o = outlet(f"ce{k}", x, ROW_E_Y, math.pi, big=False, people=people and k % 2 == 0, seed=seed + k)
        outs.append(o)
    bk = W.MB("ce_back")                                       # ruko di belakang deret (ke selatan)
    rnd = random.Random(seed)
    for x in range(int(METRO[0]), int(METRO[2]) - 6, 7):
        h = rnd.uniform(6.5, 10)
        bk.box(x + .1, -20.0, G0, x + 6.9, -14.6, G0 + h, rnd.choice(Q.WALLS))
        for z in range(3, int(h) - 1, 3):
            bk.box(x + 1, -14.65, G0 + z, x + 6, -14.55, G0 + z + 1.4, "q_win")
    bk.build()
    return outs


def garage_house(name="gr", loc=None, rot_z=0.0, people=True):
    """rumah tapak 1 lantai dengan GARASI terbuka: meja lipat + gerobak kopi berpapan 'KOPI SUSU', termos, galon,
    deret gelas, kalender 2019 di dinding, motor tua, pot tanaman; satu orang meracik kopi. Muka menghadap -y lokal."""
    loc = loc or (GARAGE_C[0], GARAGE_C[1], G0)
    root = _root(name + "_root", loc, rot_z)
    mb = W.MB(name)
    w, d, h = 9.0, 7.0, 3.6
    mb.box(-w / 2, 0, 0, w / 2, d, h, "wall_cream2")
    mb.box(-w / 2 - .1, -.1, 0, w / 2 + .1, d + .1, .25, "pv_trim")
    mb.prism_x([(-.8, h), (d + .8, h), (d / 2, h + 2.2)], -w / 2 - .6, w / 2 + .6, "roof_orange")
    # bukaan garasi (kiri) + jendela & pintu rumah (kanan)
    mb.box(-w / 2 + .4, -.05, .25, -.4, .6, h - .4, "kc_int")
    mb.box(-w / 2 + .2, -.2, h - .5, -.2, .1, h - .3, "kc_brown2")
    mb.box(1.0, -.04, .25, 2.0, .02, 2.4, "kc_wood")
    mb.box(2.6, -.04, 1.1, 4.0, .02, 2.4, "q_win")
    # carport beton + kanopi
    mb.box(-w / 2, -4.0, 0, 0, 0, .18, "pk_walk")
    mb.box(-w / 2 - .1, -4.1, h - .1, .1, 0, h, "kc_frame")
    for x in (-w / 2 + .1, -.1):
        mb.box(x - .07, -4.0, .18, x + .07, -3.86, h - .1, "kc_frame")
    # gerobak/meja kopi
    mb.box(-3.6, -1.8, .18, -1.0, -1.0, 1.05, "kc_wood")
    mb.box(-3.7, -1.9, 1.05, -.9, -.9, 1.12, "kc_brown2")
    for k in range(5):
        mb.cyl(-3.4 + k * .55, -1.4, 1.12, 1.45, .12, "kc_plastic", n=10, r_top=.14)
    mb.cyl(-1.4, -1.25, 1.12, 1.75, .18, "clk_red", n=12)                       # termos
    mb.box(-3.5, -1.98, .35, -1.1, -1.9, .95, "kc_cream")
    mb.cyl(-2.2, 1.0, .18, 1.6, .5, "q_galon", n=14)
    mb.box(-w / 2 + .6, -.4, 1.2, -w / 2 + 1.3, -.3, 3.0, "kc_plant")
    mb.cyl(1.8, -2.6, .18, .7, .35, "kc_pot", n=10)
    mb.sphere(1.8, -2.6, 1.2, .7, "kc_plant")
    shell = mb.build(parent=root)
    V.glow(shell, {"kc_int": .2})
    tx = _text(name + "_tx", "KOPI SUSU", (-2.3, -1.99, .5), .42, "kc_brown", 0.0, depth=.04)
    tx.parent = root
    cal = G.img_plane(name + "_cal", "cal_2019", h=1.3, loc=(-1.2, .55, 1.6), em=.6)
    cal.parent = root
    mo = R.motor(name + "_mo", (0, 0, 0), 0.0, "bk_red", .9)
    mo.parent = root
    mo.location = (-2.4, -3.2, .18)
    out = {"root": root, "front": (loc[0] - 2.3, loc[1] - 2.0, loc[2] + 1.3)}
    if people:
        b = barista(name + "_b", 2, (0, 0, 0), 0.0)
        b["body"].parent = root
        b["body"].location = (-2.3, -.4, .18)
        L.pose(b, "arms_fwd")
        out["barista"] = b
    return out


def _remove_tree(ob):
    for c in list(ob.children_recursive) + [ob]:
        bpy.data.objects.remove(c, do_unlink=True)


def clear_view(shops, hero):
    """koridor pandang ke outlet utama: toko di seberang (deret selatan) diganti PLAZA KOPI terbuka rendah (meja
    payung, pot tanaman, bangku) supaya kamera dari selatan tidak terhalang."""
    cx = hero["cx"]
    for s in list(shops):
        if s.get("facing") == 1 and abs(s["cx"] - cx) < 1:
            for k in ("buyer", "seller"):
                if s.get(k):
                    _remove_tree(s[k]["body"])
            _remove_tree(s["root"])
            shops.remove(s)
    mb = W.MB("k_cafeplaza")
    y0, y1 = Q.ROW_S - 9.0, Q.ROW_S
    mb.box(cx - 6.2, y0, G0, cx + 6.2, y1 + .6, G0 + .14, "kc_tile1")
    for i in range(13):
        for j in range(10):
            if (i + j) % 2 == 0:
                x, y = cx - 6.2 + i * .95, y0 + j * .96
                mb.box(x, y, G0 + .14, x + .95, y + .96, G0 + .15, "kc_tile2")
    for k, (x, y, col) in enumerate(((cx - 3.6, y1 - 2.2, "kc_awn1"), (cx + 3.4, y1 - 2.6, "kc_accent"),
                                     (cx - .2, y1 - 6.2, "kc_awn1"), (cx + 4.0, y1 - 7.0, "kc_accent"),
                                     (cx - 4.4, y1 - 6.8, "kc_accent"))):
        mb.cyl(x, y, G0 + .14, G0 + .95, .05, "kc_black", n=8)
        mb.cyl(x, y, G0 + .95, G0 + 1.0, .5, "kc_wood2", n=16)
        mb.cyl(x, y, G0 + 1.0, G0 + 2.5, .04, "kc_black", n=6)
        A.lathe(mb, x, y, G0 + 2.15, [(1.6, 0), (0, .55)], col, n=12)
        for sx in (-.75, .75):
            mb.cyl(x + sx, y, G0 + .14, G0 + .6, .22, "kc_black", n=10)
    for x in (cx - 6.0, cx + 6.0):
        for y in (y0 + 1.0, y1 - .6):
            mb.cyl(x, y, G0 + .14, G0 + .8, .45, "kc_pot", n=10)
            mb.sphere(x, y, G0 + 1.3, .7, "kc_plant")
    mb.build()
    rnd = random.Random(12)
    for k, (dx, dy) in enumerate(((-4.3, -2.3), (2.7, -2.7), (.5, -6.2), (-3.0, -6.8))):
        p = L.character(f"k_pz{k}", ("mahasiswa", "hijab", "cewek", "pekerja")[k], (cx + dx, y1 + dy, G0 + .14),
                        rnd.uniform(-3, 3), hold="phone" if k % 2 else None)
        L.pose(p, "sit")
        p["body"].location.z = G0 + .14 - .2


def ruko_back(hero_cx, seed=9):
    """ruko di belakang deret UMKM; blok selatan dikosongkan di seberang outlet utama (koridor pandang)."""
    rnd = random.Random(seed)
    b = W.MB("q_ruko")
    for (y0, y1) in ((-12.4, -7.2), (-53.0, -47.6)):
        for x in range(int(Q.UX[0]) + 2, int(Q.UX[1]) - 4, 7):
            if Q.AVE[0][0] - 3 < x + 3.5 < Q.AVE[0][1] + 3:
                continue
            h = rnd.uniform(6.5, 10.5)
            if y0 < -40 and abs(x + 3.5 - hero_cx) < 9:
                continue
            b.box(x + .1, y0, G0, x + 6.9, y1, G0 + h, rnd.choice(Q.WALLS))
            for z in range(3, int(h) - 1, 3):
                b.box(x + 1, y0 - .05, G0 + z, x + 6, y1 + .05, G0 + z + 1.4, "q_win")
            b.box(x, y0 - .1, G0 + h, x + 7, y1 + .1, G0 + h + .3, "ct_con")
    b.build()


def kampung_east(seed=27):
    rnd = random.Random(seed)
    walls = ("wall_cream2", "wall_peach", "wall_beige", "laundry_wall")
    roofs = ("roof_orange", "roof_brown")
    k = 0
    gx, gy = GARAGE_C
    x0, y0, x1, y1 = KAMPUNG_E
    for y in range(int(y0) + 4, int(y1) - 2, 9):
        for x in range(int(x0) + 3, int(x1) - 2, 8):
            if gy - 26 < y < gy + 10 and abs(x - gx) < 12:
                continue
            if gy - 12 < y < gy - 3 or (-65 < y < -53):          # jalan kampung & boulevard selatan
                continue
            if rnd.random() < .08:
                continue
            mb, h = T.house(f"ke{k}", rnd.uniform(5.2, 6.4), rnd.uniform(5.4, 6.4), rnd, rnd.choice(walls),
                            rnd.choice(roofs))
            mb.build((x + rnd.uniform(-.4, .4), y + rnd.uniform(-.4, .4), G0 - T.Z))
            k += 1


def ojol_traffic(n_frames, seed=5, n=30):
    """banyak ojol & motor melaju di boulevard (jaket warna-warni generik)."""
    rnd = random.Random(seed)
    X0, X1 = Q.X0, XE
    out = []
    for k in range(n):
        b0, b1 = Q.BLV[k % len(Q.BLV)]
        dirn = 1 if k % 2 == 0 else -1
        lane = (b0 + 1.1 + rnd.uniform(0, .8)) if dirn > 0 else (b1 - 1.1 - rnd.uniform(0, .8))
        mo = R.rider_motor(f"oj_t{k}", (0, lane, G0), 0 if dirn > 0 else math.pi, rnd.choice(R.BIKE_COLS),
                           OJOL_JK[k % 4], "helm_1" if k % 3 else "helm_2", .78)
        xs = rnd.uniform(X0 + 8, X1 - 8)
        sp = rnd.uniform(8.0, 11.0)
        for fk in (1, n_frames):
            x = xs + dirn * sp * (fk - 1) / 30
            while x > X1 - 3:
                x -= (X1 - X0 - 6)
            while x < X0 + 3:
                x += (X1 - X0 - 6)
            mo.location.x = x
            mo.keyframe_insert("location", frame=fk)
        out.append(mo)
    return out


def city_kcf(n_frames, seed=3, people=True):
    """kota lengkap. Q.X1/AVE diperluas sebelum memanggil pembangun Q supaya jalan, pohon & lalu lintas ikut."""
    Q.X1 = XE
    if AVE_E not in Q.AVE:
        Q.AVE = tuple(Q.AVE) + (AVE_E,)
    V.setup_day_light()
    base_plate()
    info = {"pv": pemprov(), "bb": ad_billboard()}
    info["shops"] = Q.umkm_street(n_frames, people=people)
    info["hero"] = [s for s in info["shops"] if s.get("kind") == "kopi_hero"][0]
    clear_view(info["shops"], info["hero"])
    ruko_back(info["hero"]["cx"])
    Q.cbd()
    Q.kampung()
    kampung_east()
    info["metro"] = metro_east()
    info["row"] = coffee_row(n_frames, people=people)
    info["garage"] = garage_house(people=people)
    info["cars"] = Q.dressing(n_frames)
    info["ojol"] = ojol_traffic(n_frames)
    sc = bpy.context.scene
    for bg in sc.world.node_tree.nodes:
        if bg.type == "BACKGROUND" and bg.name == "Background":
            bg.inputs["Color"].default_value = lp.hex_rgba("#2B1D16")
            bg.inputs["Strength"].default_value = .8
    # titik outlet untuk pin "80+ outlet" (deret timur, outlet utama, kedai kopi lain di Jalan UMKM)
    pts = [info["hero"]["sign"]] + [o["sign"] for o in info["row"]]
    for s in info["shops"]:
        if s.get("kind") == "kopi":
            pts.append((s["cx"], s.get("stand", (0, Q.ROW_S, 0))[1], G0 + 4.0))
    info["outlet_pts"] = pts
    return info


# ================================================================== SET BERDIRI SENDIRI
def bar_set(name="bs", people=True, seed=5):
    """potongan interior bar kopi (lantai z=0, tanpa dinding depan, kamera dari -y): dinding belakang bata krem +
    papan menu + rak, meja bar panjang dengan 2 mesin espresso, grinder, tumpukan gelas, printer struk; meja ambil
    pesanan berisi deret es kopi; 3 barista; 2 ojol menunggu; jam dinding besar."""
    rnd = random.Random(seed)
    out = {}
    mb = W.MB(name)
    W_, D_ = 14.0, 7.0
    mb.box(-W_ / 2, -D_, -.2, W_ / 2, 1.0, 0, "kc_tile1")
    for i in range(int(W_ / .9) + 1):
        for j in range(int((D_ + 1) / .9)):
            if (i + j) % 2 == 0:
                mb.box(-W_ / 2 + i * .9, -D_ + j * .9, 0, -W_ / 2 + i * .9 + .9, -D_ + j * .9 + .9, .005, "kc_tile2")
    mb.box(-W_ / 2, .6, 0, W_ / 2, 1.0, 5.2, "kc_cream")                  # dinding belakang
    for row in range(13):                                                # bata
        z = .2 + row * .38
        off = .5 if row % 2 else 0
        for i in range(15):
            x = -W_ / 2 + off + i * 1.0
            if x + .9 > W_ / 2:
                continue
            mb.box(x + .04, .56, z, x + .94, .6, z + .3, "kc_int")
    mb.box(-W_ / 2 - .4, -D_, 0, -W_ / 2, 1.0, 5.2, "kc_brown2")
    mb.box(W_ / 2, -D_, 0, W_ / 2 + .4, 1.0, 5.2, "kc_brown2")
    for z in (2.7, 3.5):
        mb.box(-6.2, .05, z - .06, -2.0, .6, z, "kc_wood2")
        for k in range(7):
            mb.cyl(-5.9 + k * .6, .33, z, z + .42, .16, ("kc_accent", "kc_cream", "kc_brown", "kc_green")[k % 4], n=10)
    # meja bar
    by = -1.6
    mb.box(-6.4, by, 0, 4.0, by + 1.0, 1.05, "kc_wood")
    for i in range(14):
        x = -6.3 + i * .74
        mb.box(x, by - .03, .1, x + .4, by, .95, "kc_wood2")
    mb.box(-6.5, by - .08, 1.05, 4.1, by + 1.08, 1.13, "kc_brown2")
    espresso_machine(mb, -4.4, by + .5, 1.13, 1.2)
    espresso_machine(mb, -1.6, by + .5, 1.13, 1.2)
    grinder(mb, .4, by + .5, 1.13, 1.15)
    grinder(mb, 1.0, by + .5, 1.13, 1.15)
    for k in range(3):
        cup_stack(mb, 1.8 + k * .38, by + .4, 1.13, 10 - k)
    mb.box(3.1, by + .2, 1.13, 3.8, by + .7, 1.5, "kc_black")
    mb.box(3.25, by + .1, 1.5, 3.65, by + .2, 1.9, "kc_cream")               # struk keluar
    # meja ambil pesanan (kanan)
    mb.box(4.4, -1.9, 0, 6.8, -.8, 1.05, "kc_wood")
    mb.box(4.3, -2.0, 1.05, 6.9, -.7, 1.12, "kc_brown2")
    shell = mb.build()
    V.glow(shell, {"kc_accent": .2})
    menu = G.img_plane(name + "_menu", "menu_kcf", w=4.4, loc=(1.6, .5, 2.45), em=.9)
    out["menu"] = menu
    cups = []
    for k in range(5):
        c = iced_coffee(f"{name}_pc{k}", .5, (4.65 + k * .48, -1.35, 1.12), sticker=False)
        cups.append(c)
    out["cups"] = cups
    clk = clock3d(name + "_clk", (-4.1, .45, 4.3), .62)
    out["clock"] = clk
    tag = W.MB(name + "_tag")
    tag.box(4.5, -2.02, .3, 6.7, -1.98, .9, "kc_brown")
    tag.build()
    t = _text(name + "_tagt", "PICK UP", (5.6, -2.05, .45), .3, "kc_cream", .2, depth=.03)
    out["tag"] = t
    bars = []
    if people:
        for k, (x, pose) in enumerate(((-4.4, "arms_fwd"), (-1.4, "arms_fwd"), (2.6, None))):
            b = barista(f"{name}_br{k}", k, (x, by + 1.6, 0), math.pi * 0, s=1.25)
            if pose:
                L.pose(b, pose)
            bars.append(b)
        out["baristas"] = bars
        oj = []
        for k, x in enumerate((5.0, 6.3)):
            look = dict(skin=("skin2", "skin3")[k], top=OJOL_JK[k], sleeve=OJOL_JK[k], bottom="c_black",
                        shoe="shoe_dk", hair="cap", hair_col=("helm_2", "helm_1")[k], acc=())
            p = L.character(f"{name}_oj{k}", look, (x, -3.4 - k * .3, 0), math.pi + rnd.uniform(-.2, .2),
                            hold="phone")
            oj.append(p)
        out["ojol"] = oj
    out["bar"] = (-1.0, by + .5, 1.6)
    out["pickup"] = (5.6, -1.35, 1.6)
    return out


def studio(c=(0, 0, 2.4), s=1.5, plat_r=6.8):
    """panggung TEBAL non-neon: lantai espresso matte, cakram krem dengan rim karamel tebal, latar blok warna
    solid (mustard, terakota, krem, cokelat) — tanpa grid/garis menyala. Lampu kunci hangat + isi + rim jingga."""
    fl = W.MB("st_floor")
    fl.box(-120, -120, -.21, 120, 120, -.2, "st_ground")
    fl.cyl(0, 0, -.2, .12, plat_r + .6, "st_rim2", n=64)
    fl.cyl(0, 0, .12, .2, plat_r + .3, "st_rim", n=64)
    fl.cyl(0, 0, .2, .26, plat_r, "st_plat", n=64)
    for k in range(24):                                     # garis biji kopi di rim (cetak, tidak menyala)
        a = k * math.pi / 12
        x, y = math.cos(a) * (plat_r + .15), math.sin(a) * (plat_r + .15)
        fl.box(x - .1, y - .1, .2, x + .1, y + .1, .215, "st_rim2")
    flo = fl.build()
    bk = W.MB("st_back")
    blocks = [(-17, 12, 8.5, 17, "st_back4"), (-9, 13, 7.0, 22, "st_back1"), (-2.5, 15, 6.5, 13, "st_back3"),
              (4.0, 13.5, 7.5, 20, "st_back2"), (11.5, 12, 8.0, 15, "st_back1"), (18.5, 13, 7.0, 22, "st_back4")]
    for (x, y, w, h, k) in blocks:
        L.rbox(bk, x - w / 2, y, -.2, x + w / 2, y + 1.2, h, k, c=1.2)
    # lingkaran besar (matahari pagi) di belakang
    bk.disc_y(1.0, 16.4, 9.0, 7.0, .4, "st_rim", n=48)
    bko = bk.build()
    V.glow(bko, {"st_back1": .18, "st_back2": .15, "st_back3": .12, "st_back4": .08, "st_rim": .15})
    sc = bpy.context.scene
    for bg in sc.world.node_tree.nodes:
        if bg.type == "BACKGROUND":
            bg.inputs["Color"].default_value = lp.hex_rgba("#2A1A12")
            bg.inputs["Strength"].default_value = .55
    x, y, z = c
    lights = [V.area("st_key", (x + 4 * s, y - 9 * s, z + 12 * s), (x, y, z), 5200.0, 9 * s, (1.0, .93, .84)),
              V.area("st_fill", (x - 10 * s, y - 6 * s, z + 4 * s), (x, y, z + 1), 1400.0, 10 * s, (1.0, .9, .8)),
              V.area("st_rim", (x + 8 * s, y + 6 * s, z + 7 * s), (x, y, z + 1), 1600.0, 6 * s, (1.0, .62, .3)),
              V.area("st_back", (x, y + 4, z + 14), (x, y + 14, z + 4), 1800.0, 14, (1.0, .82, .6))]
    sun = bpy.data.objects.get("sun")
    if sun:
        sun.data.energy = 0.0
    return {"floor": flo, "back": bko, "lights": lights}
