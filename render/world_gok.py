"""Dunia video "Gratis ongkir 12.12: ongkirnya pindah ke harga" (contoh brand lokal Dobujack, Bandung).
Kota diorama PALING LUAS sejauh ini (486 x 222 m) - kota QRIS diperluas dua distrik ke timur:
  - Barat-tengah : Jalan UMKM (28 usaha), ruko, kampung, perkantoran, billboard 12.12 GRATIS ONGKIR.
  - Timur A      : GUDANG DOBUJACK raksasa (dinding seng abu bergelombang, tulisan merah DOBUJACK, 6 dok muat,
                   kantor 2 lantai), halaman muat penuh BLIND VAN kurir + TRUK DOUBLE ekspedisi, troli paket.
                   Di seberang boulevard: TOKO OFFLINE DOBUJACK (muka seng abu, logo merah, kaca depan, karangan bunga).
  - Timur B      : distrik MARKETPLACE - menara oranye ber-logo Shopee + menara TikTok Shop | Tokopedia, plaza,
                   gedung kantor; di selatan perumahan pembeli tujuan paket.
  - Boulevard    : mobil, motor, blind van & truk double ekspedisi melaju.
Dua set interior berdiri sendiri (diorama terpotong, tanpa atap): TOKO (rak baju, harga 90K/150K/220K, dinding
jaring tas, meja bundar topi) dan GUDANG (rak besi plastik hitam, mezanin pagar merah, meja packing + keranjang
biru/hijau/kuning, troli jaring paket putih, pekerja sortir/packing/scan/ambil baju).
Nama & tulisan DOBUJACK dipakai sebagai contoh brand (bukan replika logo resmi)."""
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
import world_kpr as KP  # noqa: E402,F401
import world_amdk as A  # noqa: E402,F401
import world_qrs as Q  # noqa: E402

G0 = Q.G0
XE = 336.0
AVE_E = (152.0, 160.0)
AVE_F = (260.0, 268.0)
WH = (176.0, 46.0, 250.0, 94.0)              # gudang: x0, y0 (muka dok), x1, y1
WH_H = 13.0
YARD = (162.0, 12.0, 256.0, 44.0)
STORE_C = (180.0, -7.0)                       # toko: tengah muka (menghadap +y, ke boulevard)
SHP_C = (285.0, 56.0)                         # menara Shopee
TTP_C = (318.0, 56.0)                         # menara TikTok Shop | Tokopedia
HOUSE_T = (300.0, -14.0)                      # rumah pembeli tujuan paket (muka ke +y)

lp.PAL.update({
    "dbj_zinc": "#B7BDC3", "dbj_zinc2": "#9AA2AA", "dbj_red": "#D61A26", "dbj_frame": "#2B2E33", "dbj_roof": "#5C636B", "dbj_wall": "#F2F2EF",
    "dbj_floor": "#C9CCD0", "dbj_floor2": "#B8BCC2", "dbj_mesh": "#E9EAEC", "dbj_mesh2": "#B5B9BF",
    "dbj_glass": "#9FC3D8", "dbj_glass_t": "#A8CCE0", "dbj_hang": "#F2C21B", "dbj_rack": "#6B7078", "dbj_bag": "#1D1E21", "dbj_bag2": "#2C2E33",
    "dbj_poly": "#15161A", "dbj_poly2": "#2A2C31", "dbj_parcel": "#F4F4F2", "dbj_parcel2": "#E2E3E0",
    "dbj_table": "#F7F7F5", "dbj_crate_b": "#1F5FD0", "dbj_crate_g": "#1E9B55", "dbj_crate_y": "#F2C318",
    "dbj_rail": "#D0202C", "dbj_steel": "#8C939C", "dbj_wood": "#B98D5E", "dbj_tee1": "#18191C", "dbj_tee2": "#F4F4F2",
    "dbj_tee3": "#8F9399", "dbj_tee4": "#2F3C66", "dbj_tee5": "#5E6B4E", "dbj_tee6": "#C9B48C", "dbj_tee7": "#9C2A2E",
    "dbj_flw1": "#F4A6C0", "dbj_flw2": "#FFFFFF", "dbj_flw3": "#7EC1F2", "dbj_flwb": "#3A7A3A",
    "van_w": "#F3F4F6", "van_or": "#EE4D2D", "van_red": "#D7262F", "van_yel": "#F4C21C", "van_glass": "#26323F",
    "trk_box": "#F2F3F5", "trk_cab": "#E8EAED", "trk_band": "#EE4D2D", "trk_band2": "#1C7C48",
    "mp_or": "#F05A2E", "mp_or2": "#C9431F", "mp_orglass": "#E9865F", "mp_dk": "#1B1D22", "mp_dkglass": "#2E3440",
    "mp_green": "#2DAA4F", "mp_white": "#F5F5F3", "mp_plaza": "#D9D4CB",
    "wk_tee": "#1B1C20", "wk_tee2": "#3A3D44", "wk_tee3": "#7E1E24", "wk_pants": "#2A2D35", "wk_jeans": "#3E5272",
    "scan_red": "#FF2A2A",
})
for _k, _v in (("wr_shutter", "#B9BEC4"), ("gg_fence", "#4A4F58"), ("gg_yard", "#9DA2A8")):
    lp.PAL.setdefault(_k, _v)


def _text(name, body, loc, size, key="q_white", em=0.0, rot=(math.pi / 2, 0, 0), depth=.1):
    return H.text(name, body, size, key, depth=depth, loc=loc, rot=rot, emission=em)


def _root(name, loc=(0, 0, 0), rot_z=0.0):
    r = bpy.data.objects.new(name, None)
    lp._link(r)
    r.location = loc
    r.rotation_euler.z = rot_z
    return r


# ------------------------------------------------------------------ kendaraan ekspedisi
def blind_van(name, livery="van_or", text="KURIR", loc=(0, 0, 0), rot_z=0.0, s=1.0):
    """blind van (tanpa jendela samping) menghadap +X, panjang 5,6."""
    root = _root(name, loc, rot_z)
    root.scale = (s, s, s)
    mb = W.MB(name + "_m")
    L.rbox(mb, -2.8, -1.0, .42, 1.55, 1.0, 2.55, "van_w", c=.22)            # ruang kargo tinggi
    L.rbox(mb, 1.4, -.98, .42, 2.8, .98, 1.45, "van_w", c=.2)                # moncong
    mb.prism_y([(1.35, 1.4), (2.75, 1.42), (1.55, 2.45)], -.92, .92, "van_glass")   # kaca depan miring
    for sy in (-1, 1):
        mb.box(.95, sy * 1.0 - .01, 1.5, 1.5, sy * 1.0 + .01, 2.15, "van_glass")     # jendela pintu sopir saja
        mb.box(-2.78, sy * 1.005 - .01, .95, 1.35, sy * 1.005 + .01, 1.3, livery)     # garis livery
        mb.box(-2.6, sy * 1.005 - .01, 1.32, -1.9, sy * 1.005 + .01, 1.38, livery)
        mb.box(1.9, sy * 1.0 - .05, 1.85, 2.05, sy * 1.12, 2.1, "dbj_frame")          # spion
    mb.box(2.78, -.8, .55, 2.86, .8, .85, "dbj_frame")                               # bemper
    for sy in (-1, 1):
        mb.box(2.79, sy * .7 - .18, 1.05, 2.84, sy * .7 + .18, 1.25, "cr_light")
        mb.box(-2.84, sy * .8 - .12, 1.1, -2.79, sy * .8 + .12, 1.5, "cr_tail")
    mb.box(-2.83, -.02, .6, -2.8, .02, 2.4, "dbj_frame")                             # sambungan pintu belakang
    for x in (-1.9, 1.75):
        for sy in (-1, 1):
            mb.disc_y(x, sy * .98 + (.16 if sy > 0 else 0), .44, .44, .3, "tire2", n=12)
            mb.disc_y(x, sy * .98 + (.17 if sy > 0 else -.01), .44, .22, .32, "bk_sil", n=10)
    mb.build(parent=root)
    for sy, rz in ((-1, 0), (1, math.pi)):
        t = H.text(f"{name}_t{sy}", text, .5, livery, depth=.03, loc=(-.7, sy * 1.03, 1.6), rot=(math.pi / 2, 0, rz))
        t.parent = root
    return root


def truck_double(name, band="trk_band", text="EKSPEDISI", loc=(0, 0, 0), rot_z=0.0, s=1.0):
    """truk double (engkel ban ganda, bak boks) menghadap +X, panjang 8."""
    root = _root(name, loc, rot_z)
    root.scale = (s, s, s)
    mb = W.MB(name + "_m")
    mb.box(-4.0, -.65, .75, 3.6, .65, 1.05, "tr_chassis")
    L.rbox(mb, 2.5, -1.15, .9, 4.1, 1.15, 3.2, "trk_cab", c=.2)               # kabin cab-over
    mb.box(3.95, -1.0, 2.05, 4.12, 1.0, 3.0, "van_glass")
    for sy in (-1, 1):
        mb.box(2.75, sy * 1.15 - .01, 2.1, 3.6, sy * 1.15 + .01, 2.95, "van_glass")
        mb.box(3.6, sy * 1.2, 2.3, 3.75, sy * 1.32, 2.9, "dbj_frame")
        mb.box(4.1, sy * .8 - .2, 1.2, 4.14, sy * .8 + .2, 1.45, "cr_light")
    mb.box(4.08, -1.1, .85, 4.2, 1.1, 1.15, "dbj_frame")
    mb.box(2.52, -1.16, 1.4, 4.11, 1.16, 1.75, band)
    mb.box(-4.0, -1.25, 1.05, 2.35, 1.25, 3.7, "trk_box")                      # boks
    for sy in (-1, 1):
        mb.box(-3.98, sy * 1.25 - .01, 1.25, 2.33, sy * 1.25 + .01, 1.65, band)
    mb.box(-4.02, -1.2, 1.1, -4.0, 1.2, 3.65, "trk_cab")
    mb.box(-4.04, -.02, 1.1, -4.01, .02, 3.65, "dbj_frame")
    for x, dbl in ((3.2, False), (-2.4, True)):
        for sy in (-1, 1):
            outer = sy * (1.2 if dbl else 1.1)
            for k in range(2 if dbl else 1):
                a, b = outer - sy * (.3 + k * .33), outer - sy * k * .33
                mb.disc_y(x, max(a, b), .52, .52, .3, "tire", n=14)
            mb.disc_y(x, outer + (.02 if sy > 0 else 0), .52, .28, .02, "rim", n=10)
    mb.build(parent=root)
    for sy, rz in ((-1, 0), (1, math.pi)):
        t = H.text(f"{name}_t{sy}", text, .62, "mp_dk", depth=.03, loc=(-.85, sy * 1.27, 2.2), rot=(math.pi / 2, 0, rz))
        t.parent = root
    return root


def parcel(mb, x, y, z, w=.5, d=.36, h=.16, key="dbj_parcel"):
    """paket plastik putih (amplop polymailer menggembung)."""
    L.rbox(mb, x - w / 2, y - d / 2, z, x + w / 2, y + d / 2, z + h, key, c=min(.06, h * .4))


def mesh_trolley(mb, x, y, z=0.0, full=True, rnd=None, w=1.3, d=.9, h=1.5):
    """troli jaring (roll cage) berisi paket putih."""
    rnd = rnd or random
    mb.box(x - w / 2, y - d / 2, z + .15, x + w / 2, y + d / 2, z + .22, "dbj_steel")
    for sx in (-1, 1):
        for sy in (-1, 1):
            mb.box(x + sx * w / 2 - .04, y + sy * d / 2 - .04, z + .15, x + sx * w / 2, y + sy * d / 2, z + h, "dbj_steel")
            mb.cyl(x + sx * (w / 2 - .1), y + sy * (d / 2 - .1), z, z + .15, .07, "tire2", n=6)
    for k in range(6):                                          # jeruji samping
        zz = z + .3 + k * (h - .35) / 6
        for sy in (-1, 1):
            mb.box(x - w / 2, y + sy * d / 2 - .015, zz, x + w / 2, y + sy * d / 2 + .015, zz + .02, "dbj_steel")
        mb.box(x + w / 2 - .015, y - d / 2, zz, x + w / 2 + .015, y + d / 2, zz + .02, "dbj_steel")
    for k in range(9):
        xx = x - w / 2 + .1 + k * (w - .2) / 9
        for sy in (-1, 1):
            mb.box(xx, y + sy * d / 2 - .012, z + .22, xx + .02, y + sy * d / 2 + .012, z + h, "dbj_steel")
    if full:
        zz = z + .24
        for lay in range(6):
            for i in range(2):
                for j in range(2):
                    if rnd.random() < .12:
                        continue
                    parcel(mb, x - w / 4 + i * w / 2 + rnd.uniform(-.06, .06), y - d / 4 + j * d / 2, zz,
                           w / 2 - .06, d / 2 - .06, .2, rnd.choice(("dbj_parcel", "dbj_parcel2")))
            zz += .21


def crate(mb, x, y, z, key, w=.75, d=.5, h=.38, fill=True, rnd=None):
    mb.box(x - w / 2, y - d / 2, z, x + w / 2, y + d / 2, z + .04, key)
    for sx in (-1, 1):
        mb.box(x + sx * w / 2 - .04, y - d / 2, z, x + sx * w / 2, y + d / 2, z + h, key)
    for sy in (-1, 1):
        mb.box(x - w / 2, y + sy * d / 2 - .04, z, x + w / 2, y + sy * d / 2, z + h, key)
    if fill:
        rnd = rnd or random
        for k in range(3):
            mb.box(x - w / 2 + .08 + k * .2, y - d / 2 + .06, z + .04, x - w / 2 + .25 + k * .2, y + d / 2 - .06,
                   z + h * rnd.uniform(.6, 1.05), rnd.choice(("dbj_poly", "dbj_poly2", "dbj_parcel")))


def worker(name, kind, loc, rot=0.0, hold=None):
    """pekerja gudang/toko berkaos gelap (seperti di video gudang), kadang topi."""
    looks = {
        "a": dict(skin="skin2", top="wk_tee", sleeve="wk_tee", bottom="wk_pants", shoe="shoe_dk", hair="short",
                  hair_col="hair_blk"),
        "b": dict(skin="skin3", top="wk_tee2", sleeve="wk_tee2", bottom="wk_jeans", shoe="shoe_w", hair="cap",
                  hair_col="dbj_poly"),
        "c": dict(skin="skin1", top="wk_tee", sleeve="wk_tee", bottom="wk_jeans", shoe="shoe_w", hair="hijab",
                  hair_col="wk_tee2"),
        "d": dict(skin="skin2", top="wk_tee3", sleeve="wk_tee3", bottom="wk_pants", shoe="shoe_dk", hair="short",
                  hair_col="hair_blk"),
        "e": dict(skin="skin1", top="dbj_tee2", sleeve="dbj_tee2", bottom="wk_pants", shoe="shoe_dk", hair="long",
                  hair_col="hair_blk"),
    }
    lk = looks[kind]
    lk = dict(lk, acc=())
    return L.character(name, lk, loc, rot, hold=hold)


# ------------------------------------------------------------------ toko offline
def store_front(name="dbj", cx=STORE_C[0], fy=STORE_C[1], people=True):
    """toko offline: dibangun menghadap -y lalu diputar 180 (muka ke boulevard di +y).
    Lokal: muka di y=0, badan ke +y. Return dict titik penting (koordinat dunia)."""
    H.glassy("dbj_glass_t", .18)
    root = _root(name + "_root", (cx, fy, G0), math.pi)
    mb = W.MB(name + "_b")
    w, d, h = 16.0, 11.0, 10.5
    mb.box(-w / 2, .3, -.05, w / 2, d, .12, "dbj_floor")                         # lantai dalam
    mb.box(-w / 2, d - .3, .12, w / 2, d, h, "dbj_wall")                           # dinding belakang
    for sx in (-1, 1):
        mb.box(sx * w / 2 - (.3 if sx > 0 else 0), .3, .12, sx * w / 2 + (0 if sx > 0 else .3), d - .3, h, "dbj_wall")
    mb.box(-w / 2, .3, h - .3, w / 2, d, h, "dbj_wall")                            # atap
    mb.box(-w / 2 + .3, .3, 4.3, w / 2 - .3, d - .3, 4.45, "dbj_mesh")              # plafon dalam
    for x in (-4.5, 0, 4.5):
        mb.box(x - 1.2, 2.5, 4.2, x + 1.2, 2.9, 4.3, "kp_lamp")
    mb.box(-w / 2 - .1, -.3, 4.4, w / 2 + .1, .2, h, "dbj_zinc")                  # muka seng atas
    for k in range(int(w / .32)):
        x = -w / 2 + .1 + k * .32
        mb.box(x, -.38, 4.45, x + .12, -.3, h - .05, "dbj_zinc2")                 # gelombang seng
    mb.box(-w / 2 - .15, -.42, h - .05, w / 2 + .15, .2, h + .25, "dbj_frame")
    mb.box(-w / 2, -.3, 0, w / 2, .1, .25, "dbj_frame")
    # kaca depan + kusen aluminium + pintu ganda
    mb.box(-w / 2 + .3, .02, .25, w / 2 - .3, .05, 4.3, "dbj_glass_t")
    for k in range(7):
        x = -w / 2 + .3 + k * (w - .6) / 6
        mb.box(x - .07, -.06, .25, x + .07, .1, 4.4, "dbj_frame")
    mb.box(-w / 2 + .3, -.06, 4.3, w / 2 - .3, .1, 4.45, "dbj_frame")
    mb.box(-w / 2 + .3, -.06, 3.0, w / 2 - .3, .1, 3.1, "dbj_frame")
    # lampu sorot di bawah papan
    for x in (-5.5, -2, 2, 5.5):
        mb.box(x - .25, -.9, 4.45, x + .25, -.3, 4.6, "dbj_frame")
        mb.box(x - .2, -.92, 4.38, x + .2, -.85, 4.46, "kp_lamp")
    # isi toko terlihat dari kaca: rel baju + baju gantung
    rnd = random.Random(4)
    for (x0, x1, yy) in ((-6.8, -1.5, 3.0), (1.5, 6.8, 3.0), (-6.8, 6.8, 9.6)):
        mb.box(x0, yy - .03, 2.6, x1, yy + .03, 2.66, "dbj_steel")
        x = x0 + .15
        while x < x1 - .2:
            col = rnd.choice(("dbj_tee1", "dbj_tee1", "dbj_tee2", "dbj_tee3", "dbj_tee4", "dbj_tee6", "dbj_tee7"))
            mb.box(x, yy - .32, 1.4, x + .09, yy + .32, 2.55, col)
            mb.box(x - .01, yy - .25, 2.55, x + .1, yy + .25, 2.62, "dbj_hang")
            x += .18
    mb.box(-w / 2 + .5, d - .4, .9, w / 2 - .5, d - .3, 3.8, "dbj_mesh")
    mb.box(-1.4, 6.4, .12, 1.4, 7.4, .9, "dbj_wood")                                  # meja tengah
    # karangan bunga pembukaan di kiri-kanan pintu
    for k, x in enumerate((-7.4, -6.2, 6.2, 7.4)):
        mb.box(x - .02, -1.6, 0, x + .02, -1.55, 1.2, "dbj_flwb")
        mb.box(x - .55, -1.62, 1.2, x + .55, -1.55, 2.5, "dbj_flw2")
        for j in range(10):
            a = j * .628
            mb.sphere(x + math.cos(a) * .42, -1.66, 1.85 + math.sin(a) * .5, .15,
                      ("dbj_flw1", "dbj_flw3", "dbj_red")[(j + k) % 3], sz=.12)
    # trotoar teras
    mb.box(-w / 2 - .5, -2.6, 0, w / 2 + .5, 0, .14, "tw_plaza")
    sob = mb.build(parent=root)
    V.glow(sob, {"kp_lamp": 3.0})
    lg = G.img_plane(name + "_lg", "lg_dbj", w=8.6, loc=(0, -.42, 6.6), em=1.6)
    lg.parent = root
    pl = G.img_plane(name + "_op", "lg_dbj", w=2.6, loc=(0, .0, 3.35), em=.8)
    pl.parent = root
    for k, (img, x) in enumerate((("tg_tee", -4.6), ("tg_hood", 4.6))):
        p = G.img_plane(f"{name}_pt{k}", img, h=1.0, loc=(x, -.0, 1.9), em=.6)
        p.parent = root
    out = {"root": root, "logo": lg, "door": (cx, fy + 2.0, G0 + 1.2), "face": (cx, fy + .4, G0 + 6.0),
           "top": (cx, fy - d / 2, G0 + h)}
    if people:
        ppl = []
        for k, (x, y, r, look) in enumerate(((cx - 3.0, fy + 1.6, 2.6, "cewek"), (cx + 2.4, fy + 2.2, -2.8, "cowok"),
                                             (cx + .5, fy + 4.2, 3.14, "hijab"))):
            p = L.character(f"{name}_c{k}", look, (x, y, G0 + .14), r, hold="phone" if k == 1 else None)
            ppl.append(p)
        out["people"] = ppl
    # blok sebelah toko (ruko/kantor) supaya deret terisi
    b = W.MB(name + "_nb")
    rnd = random.Random(8)
    for x in (cx - 18, cx - 30, cx + 18, cx + 30, cx + 42, cx + 54, cx + 66):
        ww, dd, hh = rnd.uniform(9, 11), rnd.uniform(8, 10), rnd.uniform(8, 18)
        b.box(x - ww / 2, fy - dd - 1, G0, x + ww / 2, fy - 1, G0 + hh, rnd.choice(("ct_white", "ct_con", "q_wall2",
                                                                                     "q_wall4")))
        for z in range(3, int(hh) - 1, 3):
            b.box(x - ww / 2 + .6, fy - 1.0, G0 + z, x + ww / 2 - .6, fy - .94, G0 + z + 1.5, "q_win")
    b.build()
    return out


# ------------------------------------------------------------------ gudang (luar) + halaman muat
def warehouse(n_frames, people=True, seed=7):
    x0, y0, x1, y1 = WH
    rnd = random.Random(seed)
    mb = W.MB("wh_b")
    mb.box(x0, y0, G0, x1, y1, G0 + WH_H, "dbj_zinc")
    mb.box(x0 - .05, y0 - .05, G0, x1 + .05, y1 + .05, G0 + 3.2, "dbj_wall")       # kaki dinding beton putih
    for k in range(int((x1 - x0) / .6)):                                             # gelombang seng muka depan
        x = x0 + .2 + k * .6
        mb.box(x, y0 - .12, G0 + 3.2, x + .22, y0, G0 + WH_H - .1, "dbj_zinc2")
    for k in range(int((y1 - y0) / .6)):                                             # sisi barat (kamera kiri)
        y = y0 + .2 + k * .6
        mb.box(x0 - .12, y, G0 + 3.2, x0, y + .22, G0 + WH_H - .1, "dbj_zinc2")
    mb.prism_x([(y0 - .6, G0 + WH_H), (y1 + .6, G0 + WH_H), ((y0 + y1) / 2, G0 + WH_H + 4.5)], x0 - .6, x1 + .6,
               "dbj_roof")
    for k in range(5):                                                               # skylight
        x = x0 + 8 + k * 14
        mb.prism_x([(y0 + 4, G0 + WH_H + 1.25), ((y0 + y1) / 2 - 1, G0 + WH_H + 4.2),
                    ((y0 + y1) / 2 - 1, G0 + WH_H + 4.35), (y0 + 4, G0 + WH_H + 1.4)], x, x + 5, "dbj_glass")
    # jendela pita tinggi
    for k in range(int((x1 - x0 - 4) / 6)):
        x = x0 + 3 + k * 6
        mb.box(x, y0 - .2, G0 + 9.5, x + 4.2, y0 - .1, G0 + 11.5, "dbj_glass")
    # dok muat: 6 rolling door + kanopi + platform
    docks = []
    for k in range(6):
        x = x0 + 14 + k * 9.6
        mb.box(x - 2.0, y0 - .25, G0 + 1.3, x + 2.0, y0 - .1, G0 + 5.4, "wr_shutter")
        for j in range(14):
            mb.box(x - 2.0, y0 - .28, G0 + 1.4 + j * .29, x + 2.0, y0 - .25, G0 + 1.46 + j * .29, "dbj_steel")
        mb.box(x - 2.4, y0 - .3, G0 + 5.4, x + 2.4, y0 - .1, G0 + 5.7, "dbj_red")
        docks.append((x, y0 - 3.0))
    mb.box(x0 + 9, y0 - 2.6, G0, x1 - 2, y0, G0 + 1.3, "dbj_wall")                  # platform dok
    mb.box(x0 + 9, y0 - 2.7, G0 + 1.3, x1 - 2, y0 - 2.55, G0 + 1.42, "van_yel")
    mb.box(x0 + 9, y0 - 4.2, G0 + 6.6, x1 - 2, y0, G0 + 6.9, "dbj_frame")             # kanopi
    for k in range(9):
        x = x0 + 9 + k * (x1 - x0 - 11) / 8
        mb.box(x - .1, y0 - 4.1, G0, x + .1, y0 - 3.9, G0 + 6.6, "dbj_frame")
    # kantor 2 lantai di sudut barat depan
    ox0, ox1 = x0 - 12.0, x0
    mb.box(ox0, y0 - 2, G0, ox1, y0 + 12, G0 + 8.4, "dbj_wall")
    for fl in range(2):
        z = G0 + 1.0 + fl * 4.0
        mb.box(ox0 + .6, y0 - 2.1, z, ox1 - .6, y0 - 2.0, z + 2.6, "dbj_glass")
    mb.box(ox0 - .2, y0 - 2.2, G0 + 8.4, ox1 + .2, y0 + 12.2, G0 + 8.9, "dbj_red")
    # pagar + gerbang halaman
    yx0, yy0, yx1, _ = YARD
    for x in range(int(yx0), int(yx1), 2):
        if 196 < x < 214:
            continue
        mb.box(x, yy0, G0, x + .1, yy0 + .15, G0 + 1.8, "gg_fence" if "gg_fence" in lp.PAL else "dbj_frame")
    mb.box(yx0, yy0, G0 + 1.6, 196.5, yy0 + .15, G0 + 1.75, "dbj_frame")
    mb.box(213.5, yy0, G0 + 1.6, yx1, yy0 + .15, G0 + 1.75, "dbj_frame")
    for gx in (196.6, 213.4):
        mb.box(gx - .45, yy0 - .45, G0, gx + .45, yy0 + .45, G0 + 6.0, "dbj_red")
    mb.box(196.0, yy0 - .45, G0 + 6.0, 214.0, yy0 + .45, G0 + 7.2, "dbj_frame")
    # garis parkir
    for k in range(10):
        mb.box(166.0 + k * 9, 16.5, G0 + .02, 166.2 + k * 9, 24.5, G0 + .05, "pk_line")
    mb.build()
    lg = G.img_plane("wh_lg", "lg_dbj", w=34.0, loc=((x0 + x1) / 2 + 8, y0 - .3, G0 + 7.4), em=1.4)
    lg2 = G.img_plane("wh_lg2", "lg_dbj", w=22.0, loc=(x0 - .3, (y0 + y1) / 2, G0 + 7.6), rot_z=-math.pi / 2, em=1.2)
    gt = _text("wh_gate", "GUDANG DOBUJACK", (205.0, yy0 - .5, G0 + 6.25), .8, "q_white", .4, depth=.05)
    out = {"logo": lg, "logo_w": lg2, "gate_sign": gt, "docks": docks, "gate": (205.0, yy0, G0),
           "face": ((x0 + x1) / 2, y0, G0 + 8.0), "center": ((x0 + x1) / 2, (y0 + y1) / 2, G0 + 8.0),
           "office": ((ox0 + ox1) / 2, y0 - 2, G0 + 8.4)}
    # kendaraan di dok (mundur ke dok, menghadap -y) + parkir
    veh = []
    for k, (x, y) in enumerate(docks):
        if k in (1, 4):
            v = truck_double(f"wh_td{k}", "trk_band" if k == 1 else "trk_band2", loc=(x, y - 4.6, G0),
                             rot_z=-math.pi / 2)
        else:
            v = blind_van(f"wh_bv{k}", ("van_or", "van_red", "van_yel", "van_or")[k % 4], loc=(x, y - 2.9, G0),
                          rot_z=-math.pi / 2)
        veh.append(v)
    for k in range(5):
        v = blind_van(f"wh_pv{k}", ("van_red", "van_or", "van_yel")[k % 3], loc=(168.0 + k * 4.5, 20.5, G0),
                      rot_z=math.pi / 2)
        veh.append(v)
    for k in range(2):
        v = truck_double(f"wh_pt{k}", "trk_band2" if k else "trk_band", loc=(236.0 + k * 9, 21.0, G0),
                         rot_z=math.pi / 2)
        veh.append(v)
    out["veh"] = veh
    # troli & tumpukan paket di platform dok
    tb = W.MB("wh_trol")
    for k in range(8):
        x = x0 + 12 + k * 7.2 + rnd.uniform(-.5, .5)
        mesh_trolley(tb, x, y0 - 1.3, G0 + 1.3, True, rnd)
    for k in range(6):
        for j in range(rnd.randint(2, 5)):
            parcel(tb, x0 + 16 + k * 9.6 + rnd.uniform(-1.2, 1.2), y0 - 2.0 + rnd.uniform(-.3, .3),
                   G0 + 1.3 + j * .17, .6, .45, .17)
    tb.build()
    if people:
        wk = []
        for k in range(10):
            x = x0 + 12 + k * 6.3
            p = worker(f"wh_w{k}", "abcde"[k % 5], (x, y0 - 1.8, G0 + 1.3), rnd.uniform(-.6, .6) + math.pi,
                       hold="clothes" if k % 3 == 0 else None)
            if k % 2 == 0:
                L.walk_to(p, [(x, y0 - 1.8), (x + 4, y0 - 1.8)], 1, speed=1.0)
            wk.append(p)
        out["workers"] = wk
    return out


def yard_traffic(n_frames, seed=11):
    """blind van & truk double keluar-masuk gerbang + melaju di boulevard (timur = ke perumahan pembeli)."""
    rnd = random.Random(seed)
    b0, b1 = Q.BLV[0]
    out = []
    for k in range(9):
        kind = k % 3
        dirn = 1 if k % 2 == 0 else -1
        lane = b0 + 2.0 if dirn > 0 else b1 - 2.0
        mk = truck_double if kind == 2 else blind_van
        v = mk(f"rd_v{k}", *((("trk_band", "EKSPEDISI") if kind == 2 else (("van_or", "van_red", "van_yel")[k % 3],
                                                                          "KURIR"))),
               loc=(0, lane, G0), rot_z=0 if dirn > 0 else math.pi)
        v.scale = (.95,) * 3
        xs = rnd.uniform(Q.X0 + 20, XE - 20)
        for fk in (1, n_frames):
            x = xs + dirn * 8.5 * (fk - 1) / 30
            v.location = (x, lane, G0)
            v.keyframe_insert("location", frame=fk)
        out.append(v)
    return out


# ------------------------------------------------------------------ distrik marketplace
def _hq(mb, cx, cy, w, d, h, glass, trim, fin_step=1.6, podium=None):
    pw, pd, ph = podium or (w + 10, d + 8, 6.0)
    mb.box(cx - pw / 2, cy - pd / 2, G0, cx + pw / 2, cy + pd / 2, G0 + ph, trim)
    mb.box(cx - pw / 2 + .5, cy - pd / 2 - .08, G0 + .3, cx + pw / 2 - .5, cy - pd / 2, G0 + ph - .8, glass)
    mb.box(cx - w / 2, cy - d / 2, G0 + ph, cx + w / 2, cy + d / 2, G0 + h, glass)
    k = 0
    x = cx - w / 2
    while x <= cx + w / 2 + .01:
        mb.box(x - .12, cy - d / 2 - .25, G0 + ph, x + .12, cy - d / 2, G0 + h, trim)
        x += fin_step
        k += 1
    for z in range(int(ph) + 4, int(h) - 1, 4):
        mb.box(cx - w / 2 - .1, cy - d / 2 - .1, G0 + z, cx + w / 2 + .1, cy + d / 2 + .1, G0 + z + .3, trim)
    mb.box(cx - w / 2 - .3, cy - d / 2 - .3, G0 + h, cx + w / 2 + .3, cy + d / 2 + .3, G0 + h + 1.0, trim)


def marketplace_district(seed=19):
    rnd = random.Random(seed)
    out = {}
    pz = W.MB("mp_plaza")
    pz.box(AVE_F[1] + 2.4, 10.0, G0 - .01, XE - 2, 100.0, G0 + .08, "mp_plaza")
    pz.build()
    mb = W.MB("mp_b")
    sx, sy = SHP_C
    _hq(mb, sx, sy, 20, 16, 62, "mp_orglass", "mp_white", 2.0)
    mb.box(sx - 10.4, sy - 8.4, G0 + 62, sx + 10.4, sy + 8.4, G0 + 70, "mp_or")          # mahkota oranye
    # patung tas belanja raksasa di plaza
    bx, by = sx, sy - 22
    L.rbox(mb, bx - 3.2, by - 2.0, G0, bx + 3.2, by + 2.0, G0 + 6.0, "mp_or", c=.5)
    for k in range(13):
        a = math.pi * k / 12
        mb.box(bx - 1.9 * math.cos(a) - .2, by - .2, G0 + 6.0 + 2.2 * math.sin(a) - .2, bx - 1.9 * math.cos(a) + .2,
               by + .2, G0 + 6.0 + 2.2 * math.sin(a) + .2, "mp_or2")
    tx, ty = TTP_C
    _hq(mb, tx, ty, 18, 16, 56, "mp_dkglass", "mp_dk", 1.6)
    mb.box(tx - 9.3, ty - 8.3, G0 + 56, tx + 9.3, ty + 8.3, G0 + 63, "mp_dk")
    for z in (20.0, 40.0):
        mb.box(tx - 9.2, ty - 8.2, G0 + z, tx + 9.2, ty + 8.2, G0 + z + .6, "mp_green")
    # gedung kantor sekitar
    for (x, y) in [(276, 88), (290, 92), (304, 86), (320, 92), (330, 74), (330, 30), (330, 14)]:
        w_, d_ = rnd.uniform(8, 11), rnd.uniform(8, 10)
        h = rnd.uniform(18, 40)
        mb.box(x - w_ / 2, y - d_ / 2, G0, x + w_ / 2, y + d_ / 2, G0 + h, rnd.choice(("ct_glass", "ct_glass2",
                                                                                      "ct_white", "ct_con")))
        for z in range(4, int(h) - 2, 4):
            mb.box(x - w_ / 2 - .05, y - d_ / 2 - .05, G0 + z, x + w_ / 2 + .05, y - d_ / 2, G0 + z + .25, "ct_con")
    fac = mb.build()
    V.glow(fac, {"mp_orglass": .15, "mp_dkglass": .05})
    lg1 = G.img_plane("mp_lg_s", "lg_shopee", h=7.4, loc=(sx, sy - 8.45, G0 + 62.3), em=1.3)
    pl = W.MB("mp_lgpl")
    pl.box(tx - 6.4, ty - 8.45, G0 + 56.6, tx + 6.4, ty - 8.35, G0 + 62.6, "mp_white")
    pl.build()
    lg2 = G.img_plane("mp_lg_t", "lg_tt_tp", h=5.8, loc=(tx, ty - 8.5, G0 + 56.7), em=1.1)
    bagl = G.img_plane("mp_lg_bag", "lg_shopee", h=3.6, loc=(bx, by - 2.05, G0 + 1.2), em=1.1)
    out.update(logo_s=lg1, logo_t=lg2, bag=(bx, by, G0 + 5), shp_top=(sx, sy - 8.5, G0 + 66),
               ttp_top=(tx, ty - 8.5, G0 + 59.6), shp=(sx, sy - 8, G0 + 30), ttp=(tx, ty - 8, G0 + 28))
    return out


def east_housing(seed=29):
    """perumahan pembeli di selatan distrik timur (dua pita, menggantikan kebun GGM)."""
    rnd = random.Random(seed)
    walls = ("wall_cream2", "wall_peach", "wall_beige", "laundry_wall")
    roofs = ("roof_orange", "roof_brown")
    k = 0
    bands = [(-48, -18), (-112, -68)]
    for (ya, yb) in bands:
        for y in range(ya + 4, yb - 1, 9):
            for x in range(166, int(XE) - 2, 8):
                if any(a0 - 3 < x < a1 + 3 for a0, a1 in (AVE_E, AVE_F)):
                    continue
                if ya == -48 and y > -22 and x < 260:            # tempat toko & ruko di tepi boulevard
                    continue
                if abs(x - HOUSE_T[0]) < 5 and abs(y - HOUSE_T[1]) < 5:
                    continue
                if rnd.random() < .08:
                    continue
                mb, h = T.house(f"eh{k}", rnd.uniform(5.2, 6.4), rnd.uniform(5.4, 6.4), rnd, rnd.choice(walls),
                                rnd.choice(roofs))
                mb.build((x + rnd.uniform(-.4, .4), y + rnd.uniform(-.4, .4), G0 - T.Z))
                k += 1
    # deret depan di tepi boulevard (timur AVE_F) supaya jalur van ke rumah pembeli tidak kosong
    for x in range(274, int(XE) - 4, 8):
        if abs(x - HOUSE_T[0]) < 7:
            continue
        mb, h = T.house(f"ef{k}", rnd.uniform(5.2, 6.2), rnd.uniform(5.4, 6.2), rnd, rnd.choice(walls),
                        rnd.choice(roofs))
        mb.build((x + rnd.uniform(-.3, .3), -14.0, G0 - T.Z))
        k += 1
    # rumah pembeli tujuan (lebih besar, pagar, muka ke +y)
    mb, h = T.house("eh_target", 7.0, 7.0, rnd, "wall_peach", "roof_brown")   # atap gelap: subtitle putih kontras
    ob = mb.build((HOUSE_T[0], HOUSE_T[1], G0 - T.Z))
    return {"target": (HOUSE_T[0], HOUSE_T[1] + 3.6, G0), "target_ob": ob}


def base_plate():
    X0, Y0, X1, Y1 = Q.X0, Q.Y0, XE, Q.Y1
    g = W.MB("g_ground")
    g.box(X0, Y0, -.3, X1, Y1, 0, "pk_ground")
    g.box(X0, Y0, -3.6, X1, Y1, -.3, "dio_soil")
    for z in (-1.3, -2.5):
        g.box(X0 - .02, Y0 - .02, z - .2, X1 + .02, Y1 + .02, z, "dio_soil2")
    g.box(X0 + .5, Y0 + .5, -4.6, X1 - .5, Y1 - .5, -3.6, "dio_base")
    g.box(X0, Y0, 0, X1, Y1, G0 - .02, "pk_grass")
    # persimpangan: bidang TIDAK boleh bertumpuk (volume bertumpuk di satu mesh = hitam). Aspal boulevard utuh;
    # aspal avenue dipotong di boulevard; trotoar boulevard dipotong di avenue; trotoar avenue dipotong di boulevard.
    def cut(lo, hi, holes):
        segs, cur = [], lo
        for h0, h1 in sorted(holes):
            if h1 <= cur or h0 >= hi:
                continue
            if h0 > cur:
                segs.append((cur, h0))
            cur = max(cur, h1)
        if cur < hi:
            segs.append((cur, hi))
        return segs
    ave_x = [(a0, a1) for a0, a1 in Q.AVE]
    blv_y = [(b0, b1) for b0, b1 in Q.BLV]
    blv_wide = [(b0 - 2.2, b1 + 2.2) for b0, b1 in Q.BLV]
    for (b0, b1) in Q.BLV:
        g.box(X0, b0, G0 - .02, X1, b1, G0, "pk_asph")
        for xx in range(int(X0), int(X1), 7):
            if not any(a0 - 6 < xx < a1 + 2.5 for a0, a1 in Q.AVE):
                g.box(xx, (b0 + b1) / 2 - .12, G0, xx + 3.5, (b0 + b1) / 2 + .12, G0 + .015, "pk_line")
        for yy in (b0 - 2.2, b1):
            for x0_, x1_ in cut(X0, X1, ave_x):
                g.box(x0_, yy, G0 - .02, x1_, yy + 2.2, G0 + .12, "pk_walk")
    for (a0, a1) in Q.AVE:
        for y0_, y1_ in cut(Y0, Y1, blv_y):
            g.box(a0, y0_, G0 - .02, a1, y1_, G0, "pk_asph")
        for yy in range(int(Y0), int(Y1), 7):
            if not any(b0 - 6 < yy < b1 + 2.5 for b0, b1 in Q.BLV):
                g.box((a0 + a1) / 2 - .12, yy, G0, (a0 + a1) / 2 + .12, yy + 3.5, G0 + .015, "pk_line")
        for xx in (a0 - 2.2, a1):
            for y0_, y1_ in cut(Y0, Y1, blv_wide):
                g.box(xx, y0_, G0 - .02, xx + 2.2, y1_, G0 + .12, "pk_walk")
    u0, u1 = Q.UMKM
    g.box(Q.UX[0], u0, G0 - .015, Q.UX[1], u1, G0 + .005, "pk_asph")
    g.box(Q.UX[0], u1, G0 - .015, Q.UX[1], Q.ROW_N, G0 + .1, "tw_plaza")
    g.box(Q.UX[0], Q.ROW_S, G0 - .015, Q.UX[1], u0, G0 + .1, "tw_plaza")
    for xx in range(int(Q.UX[0]) + 2, int(Q.UX[1]), 6):
        if not (Q.AVE[0][0] - 2 < xx < Q.AVE[0][1] + 2):
            g.box(xx, (u0 + u1) / 2 - .1, G0 + .005, xx + 3, (u0 + u1) / 2 + .1, G0 + .02, "pk_line")
    yx0, yy0, yx1, yy1 = YARD
    g.box(yx0, yy0, G0 - .015, yx1, WH[3] + 2, G0 + .02, "gg_yard" if "gg_yard" in lp.PAL else "dbj_floor2")
    g.build()
    rim = W.MB("g_rim")
    t = .14
    for (ax, ay, bx, by) in ((X0, Y0, X1, Y0), (X0, Y1, X1, Y1), (X0, Y0, X0, Y1), (X1, Y0, X1, Y1)):
        rim.box(min(ax, bx) - t, min(ay, by) - t, -3.7, max(ax, bx) + t, max(ay, by) + t, -3.5, "n_cyan")
    V.glow(rim.build(), {"n_cyan": 6.0})
    for k, (bx, by) in enumerate(((X0, Y0), (X1, Y0), (X0, Y1), (X1, Y1))):
        mb_ = W.MB(f"g_beam{k}")
        mb_.box(bx - .2, by - .2, -14, bx + .2, by + .2, -4.6, "n_red")
        V.glow(mb_.build(), {"n_red": 5.0})
    st = V.stage(center=((X0 + X1) / 2, -5), size=640, sp=6.0, grid_key="hd_grid", grid_em=1.6, fade=(170, 520),
                 dome_r=800, dome_h=900)
    for ob in st.values():
        ob.location.z = -14.0


def billboard():
    cx, cy = Q.BB_C
    pz = W.MB("g_bbplaza")
    pz.box(cx - 15, cy - 12, G0 - .01, cx + 15, cy + 8, G0 + .06, "tw_plaza")
    for xx in (cx - 10, cx + 10):
        pz.box(xx - .6, cy - .6, G0, xx + .6, cy + .6, G0 + 12, "kp_pole")
    pz.box(cx - 13.4, cy - .9, G0 + 11.5, cx + 13.4, cy + .8, G0 + 27.0, "q_led")
    pz.build()
    im = G.img_plane("g_bb_im", "bb_gok", w=26.0, loc=(cx, cy - 1.0, G0 + 12.0), em=1.4)
    return {"img": im, "center": (cx, cy - 1.0, G0 + 19.5)}


def city_gok(n_frames, seed=3, people=True):
    Q.X1 = XE
    for av in (AVE_E, AVE_F):
        if av not in Q.AVE:
            Q.AVE = tuple(Q.AVE) + (av,)
    V.setup_day_light()
    base_plate()
    info = {"bi": Q.bi_ext(), "bb": billboard()}
    info["shops"] = Q.umkm_street(n_frames, people=people)
    Q.ruko_back()
    Q.cbd()
    Q.kampung()
    info["wh"] = warehouse(n_frames, people=people)
    info["store"] = store_front(people=people)
    info["mp"] = marketplace_district()
    info["home"] = east_housing()
    info["cars"] = Q.dressing(n_frames)
    info["vans"] = yard_traffic(n_frames)
    sc = bpy.context.scene
    for bg in sc.world.node_tree.nodes:
        if bg.type == "BACKGROUND" and bg.name == "Background":
            bg.inputs["Color"].default_value = lp.hex_rgba("#14204A")
            bg.inputs["Strength"].default_value = .8
    return info


# ================================================================== interior (set berdiri sendiri, lantai z=0)
def _room_base(name, x0, y0, x1, y1, hw, floor="dbj_floor", wall="dbj_wall", sides=("back", "right")):
    mb = W.MB(name)
    mb.box(x0 - .4, y0 - .4, -1.2, x1 + .4, y1 + .4, -.03, "dio_soil")
    mb.box(x0, y0, -.02, x1, y1, 0, floor)
    if "back" in sides:
        mb.box(x0 - .4, y1, 0, x1 + .4, y1 + .4, hw, wall)
    if "right" in sides:
        mb.box(x1, y0 - .4, 0, x1 + .4, y1 + .4, hw, wall)
    if "left" in sides:
        mb.box(x0 - .4, y0 - .4, 0, x0, y1 + .4, hw, wall)
    return mb


def _hanging_rail(mb, x0, x1, y, z, rnd, cols, rot90=False):
    """rel baju gantung sepanjang x (atau y bila rot90)."""
    def B(a, b, c, d, e, f, k):
        if rot90:
            mb.box(b, a, c, e, d, f, k)
        else:
            mb.box(a, b, c, d, e, f, k)
    B(x0, y - .03, z, x1, y + .03, z + .06, "dbj_steel")
    for xx in (x0, x1):
        B(xx - .04, y - .04, 0, xx + .04, y + .04, z + .06, "dbj_steel")
    x = x0 + .12
    while x < x1 - .15:
        col = rnd.choice(cols)
        B(x, y - .36, z - 1.0, x + .07, y + .36, z - .05, col)
        B(x - .01, y - .3, z - .06, x + .08, y + .3, z, "dbj_hang")
        x += rnd.uniform(.12, .17)


def store_interior(name="si", people=True, seed=5):
    """toko dalam: x -8..8, y -6..6, tinggi 4.6. Kamera dari depan (y negatif) agak tinggi."""
    rnd = random.Random(seed)
    x0, y0, x1, y1 = -8.0, -6.0, 8.0, 6.0
    hw = 4.8
    mb = _room_base(name + "_r", x0, y0, x1, y1, hw, sides=("back", "right", "left"))
    for (xa, xb) in ((x0, x1),):
        for k in range(int((xb - xa) / 1.2)):
            mb.box(xa + k * 1.2, y0, -.015, xa + k * 1.2 + .03, y1, .002, "dbj_floor2")
    # dinding jaring belakang (grid) + rel
    mb.box(x0 + .3, y1 - .08, .9, x1 - .3, y1 - .04, hw - .6, "dbj_mesh")
    for k in range(int((x1 - x0 - .6) / .25)):
        xx = x0 + .3 + k * .25
        mb.box(xx, y1 - .1, .9, xx + .025, y1 - .08, hw - .6, "dbj_mesh2")
    for k in range(int((hw - 1.5) / .25)):
        zz = .9 + k * .25
        mb.box(x0 + .3, y1 - .1, zz, x1 - .3, y1 - .08, zz + .025, "dbj_mesh2")
    cols = ("dbj_tee1", "dbj_tee1", "dbj_tee2", "dbj_tee3", "dbj_tee4", "dbj_tee5", "dbj_tee6", "dbj_tee7")
    _hanging_rail(mb, x0 + .6, x1 - .6, y1 - .5, 2.4, rnd, cols)
    # dinding kanan: jaring tas
    mb.box(x1 - .08, y0 + 1.0, .6, x1 - .04, y1 - .6, hw - .4, "dbj_mesh")
    for k in range(int((y1 - y0 - 1.6) / .22)):
        yy = y0 + 1.0 + k * .22
        mb.box(x1 - .1, yy, .6, x1 - .08, yy + .02, hw - .4, "dbj_mesh2")
    for k in range(int((hw - 1.0) / .22)):
        zz = .6 + k * .22
        mb.box(x1 - .1, y0 + 1.0, zz, x1 - .08, y1 - .6, zz + .02, "dbj_mesh2")
    for i in range(4):
        for j in range(3):
            yy, zz = y0 + 1.8 + i * 2.2, 1.0 + j * 1.15
            L.rbox(mb, x1 - .55, yy - .45, zz, x1 - .12, yy + .45, zz + .8, rnd.choice(("dbj_bag", "dbj_bag2",
                                                                                         "dbj_tee5")), c=.12)
            mb.box(x1 - .4, yy - .3, zz + .8, x1 - .3, yy + .3, zz + .86, "dbj_bag")
    # dinding kiri: rel hoodie (sumbu y)
    _hanging_rail(mb, y0 + 1.2, y1 - 1.2, x0 + .55, 2.2, rnd, ("dbj_tee1", "dbj_tee4", "dbj_tee3", "dbj_tee5"),
                  rot90=True)
    # dua rel tengah
    _hanging_rail(mb, -5.5, -1.2, 1.4, 1.9, rnd, cols)
    _hanging_rail(mb, 1.2, 5.5, 1.4, 1.9, rnd, cols)
    # meja bundar topi + lipatan kaos
    mb.cyl(0, -1.8, 0, .85, 1.3, "dbj_wood", n=28)
    mb.cyl(0, -1.8, .85, .92, 1.4, "dbj_wood", n=28)
    for k in range(7):
        a = k * 2 * math.pi / 7
        x, y = math.cos(a) * .9, -1.8 + math.sin(a) * .9
        L.ball(mb, x, y, .92, .24, rnd.choice(("dbj_tee1", "dbj_tee3", "dbj_tee6")), seg=10, rings=4, sz=.16,
               z_from=.0)
    for k in range(3):
        mb.box(-.35, -2.05 + k * .03, .92 + k * .09, .35, -1.55 + k * .03, 1.0 + k * .09, ("dbj_tee1", "dbj_tee2",
                                                                                           "dbj_tee4")[k])
    # kasir di kiri depan
    mb.box(x0 + .6, y0 + .6, 0, x0 + 3.0, y0 + 1.5, 1.1, "dbj_frame")
    mb.box(x0 + .55, y0 + .55, 1.1, x0 + 3.05, y0 + 1.55, 1.16, "dbj_wood")
    mb.box(x0 + 1.4, y0 + 1.0, 1.16, x0 + 2.0, y0 + 1.1, 1.55, "phone_blk")
    # lampu sorot plafon (garis) - tanpa plafon: rel lampu
    for x in (-5, -1.7, 1.7, 5):
        mb.box(x - .05, y0 + 1, hw - .2, x + .05, y1, hw - .1, "dbj_frame")
    mb.build()
    lg = G.img_plane(name + "_lg", "lg_dbj", w=6.4, loc=(0, y1 - .12, 3.4), em=.9)
    tags = []
    for k, (img, x, y, z, rz) in enumerate((("tg_tee", -3.3, 1.35, 2.0, 0.0), ("tg_rugby", 3.3, 1.35, 2.0, 0.0),
                                            ("tg_vest", -5.2, y1 - .55, 2.55, 0.0), ("tg_tee", 4.5, y1 - .55, 2.55, 0.0),
                                            ("tg_bag", x1 - .2, 2.9, 3.95, -math.pi / 2),
                                            ("tg_hood", x0 + .25, -1.5, 2.5, math.pi / 2))):
        p = G.img_plane(f"{name}_tg{k}", img, h=.62, loc=(x, y - .02, z), rot_z=rz, em=.5)
        tags.append(p)
    out = {"logo": lg, "tags": tags, "table": (0, -1.8, 1.0), "rail": (-3.3, 1.4, 1.4), "bags": (x1, 1.0, 2.2),
           "cashier": (x0 + 1.8, y0 + 1.0, 1.2)}
    if people:
        ppl = [L.character(name + "_p0", "cewek", (-3.0, .4, 0), .2, hold="clothes"),
               L.character(name + "_p1", "cowok", (2.4, -3.2, 0), 2.6),
               L.character(name + "_p2", "hijab2", (6.2, 2.8, 0), -1.5),
               worker(name + "_kas", "e", (x0 + 1.8, y0 + 2.1, 0), math.pi)]
        out["people"] = ppl
    return out


def gudang_interior(n_frames, name="gi", people=True, seed=9):
    """gudang dalam: x -18..18, y -12..14, tinggi dinding 9. Rak kiri, meja packing kanan depan, mezanin belakang."""
    rnd = random.Random(seed)
    x0, y0, x1, y1 = -18.0, -12.0, 18.0, 14.0
    hw = 9.0
    mb = _room_base(name + "_r", x0, y0, x1, y1, hw, floor="dbj_floor", sides=("back", "right"))
    for k in range(int((x1 - x0) / 3)):                          # garis lantai
        mb.box(x0 + k * 3, y0, -.012, x0 + k * 3 + .04, y1, .003, "dbj_floor2")
    mb.box(-1.2, y0, -.01, -1.0, y1, .005, "van_yel")
    # jendela besar di dinding belakang & kanan (atas)
    for k in range(6):
        x = x0 + 2 + k * 5.8
        mb.box(x, y1 - .06, 5.4, x + 4.2, y1 - .02, 8.2, "dbj_glass")
        mb.box(x + 2.05, y1 - .08, 5.4, x + 2.15, y1 - .04, 8.2, "dbj_frame")
    for k in range(4):
        y = y0 + 2 + k * 6
        mb.box(x1 + .02, y, 5.4, x1 + .06, y + 4.2, 8.2, "dbj_glass")
    # rak besi kiri (sumbu y), 4 tingkat, penuh plastik hitam
    shelf_x = [-16.6, -13.2, -9.8, -6.4]
    for sx in shelf_x:
        ya, yb = -6.0, 10.5
        for yy in (ya, ya + 5.5, ya + 11, yb):
            for dx in (-.55, .55):
                mb.box(sx + dx - .05, yy - .05, 0, sx + dx + .05, yy + .05, 4.4, "dbj_rack")
        for lv in range(4):
            z = .15 + lv * 1.08
            mb.box(sx - .6, ya, z, sx + .6, yb, z + .06, "dbj_rack")
            y = ya + .1
            while y < yb - .3:
                ww = rnd.uniform(.35, .6)
                hh = rnd.uniform(.45, .9)
                mb.box(sx - .52, y, z + .06, sx + .52, y + ww - .04, z + .06 + hh,
                       rnd.choice(("dbj_poly", "dbj_poly", "dbj_poly2", "dbj_parcel2")))
                y += ww
    # mezanin belakang (pagar merah) + rak di atasnya
    mz = 3.8
    mb.box(-4.0, 9.5, mz - .25, x1, y1, mz, "dbj_steel")
    for x in (-4.0, 2.0, 8.0, 14.0):
        mb.box(x - .12, 9.5 - .12, 0, x + .12, 9.5 + .12, mz - .25, "dbj_rail")
    mb.box(-4.0, 9.45, mz + 1.0, x1, 9.55, mz + 1.08, "dbj_rail")
    mb.box(-4.0, 9.45, mz + .5, x1, 9.55, mz + .56, "dbj_rail")
    for k in range(int((x1 + 4) / 1.2) + 1):
        x = -4.0 + k * 1.2
        mb.box(x - .03, 9.47, mz, x + .03, 9.53, mz + 1.08, "dbj_rail")
    for k in range(5):                                           # tangga
        mb.box(-6.0 + k * .4, 8.6, k * .76, -5.6 + k * .4, 9.5, k * .76 + .1, "dbj_steel")
    for x in range(-3, 17, 3):
        for lv in range(2):
            z = mz + .1 + lv * 1.1
            mb.box(x, 11.0, z, x + 2.4, 13.2, z + .05, "dbj_rack")
            for j in range(4):
                mb.box(x + .1 + j * .58, 11.1, z + .05, x + .62 + j * .58, 13.1, z + .05 + rnd.uniform(.5, .9),
                       rnd.choice(("dbj_poly", "dbj_poly2", "dbj_parcel")))
    # meja packing putih (3 baris sumbu x) + keranjang + paket
    tables = []
    for k, ty in enumerate((-8.4, -4.4, -.4)):
        xa, xb = -2.0, 14.0
        mb.box(xa, ty - .65, .9, xb, ty + .65, .98, "dbj_table")
        for xx in (xa + .2, (xa + xb) / 2, xb - .2):
            for dy in (-.5, .5):
                mb.box(xx - .05, ty + dy - .05, 0, xx + .05, ty + dy + .05, .9, "dbj_steel")
        x = xa + .6
        while x < xb - .6:
            r = rnd.random()
            if r < .35:
                crate(mb, x, ty + rnd.uniform(-.2, .2), .98, rnd.choice(("dbj_crate_b", "dbj_crate_b", "dbj_crate_g",
                                                                         "dbj_crate_y")), rnd=rnd)
            elif r < .7:
                for j in range(rnd.randint(1, 3)):
                    parcel(mb, x, ty + rnd.uniform(-.25, .25), .98 + j * .15, .5, .38, .15)
            else:
                mb.box(x - .25, ty - .2, .98, x + .25, ty + .2, 1.02, "dbj_tee1")      # kaos dilipat
            x += rnd.uniform(.9, 1.3)
        tables.append((xa, xb, ty))
        # keranjang di lantai depan meja
        for j in range(5):
            crate(mb, xa + 1.5 + j * 3.0, ty - 1.25, 0, rnd.choice(("dbj_crate_b", "dbj_crate_g", "dbj_crate_y")),
                  .85, .6, .45, True, rnd)
    # troli jaring paket (kanan belakang) + tumpukan paket putih di lantai
    for k in range(6):
        mesh_trolley(mb, 6.0 + (k % 3) * 2.6, 4.0 + (k // 3) * 2.4, 0, True, rnd)
    for k in range(30):
        parcel(mb, rnd.uniform(15.0, 17.4), rnd.uniform(-10, 6), 0 + (k % 3) * .18, .55, .4, .18)
    # meja kerja laptop HPP (kanan depan)
    mb.box(15.0, -11.4, .9, 17.6, -9.8, .98, "dbj_wood")
    for xx in (15.2, 17.4):
        mb.box(xx - .05, -11.2, 0, xx + .05, -10.0, .9, "dbj_steel")
    mb.build()
    lg = G.img_plane(name + "_lg", "lg_dbj", w=11.0, loc=(-9.0, y1 - .08, 6.0), em=.8)
    out = {"logo": lg, "tables": tables, "shelf": (-9.8, 2.0, 2.2), "mezz": (6.0, 9.5, mz + 1.0),
           "trolleys": (8.6, 5.2, 1.0), "desk": (16.3, -10.6, 1.0), "center": (0, 0, 1.5)}
    if not people:
        return out
    ppl = []
    k = 0
    for (xa, xb, ty) in tables:                       # pekerja packing di kedua sisi meja
        for j in range(4):
            x = xa + 1.6 + j * 3.6 + rnd.uniform(-.4, .4)
            for side in (-1, 1):
                if rnd.random() < .25:
                    continue
                p = worker(f"{name}_pk{k}", "abcde"[k % 5], (x, ty + side * 1.0, 0), 0 if side > 0 else math.pi)
                p["armL"].rotation_euler = (-1.0, 0, .15)
                p["armR"].rotation_euler = (-1.0, 0, -.15)
                # gerakan packing: lengan naik-turun
                ph = rnd.uniform(0, 6.28)
                for f in range(1, n_frames + 1, 6):
                    a = -1.0 - .35 * math.sin(ph + f * .25)
                    p["armR"].rotation_euler.x = a
                    p["armR"].keyframe_insert("rotation_euler", frame=f)
                ppl.append(p)
                k += 1
    # pengambil baju di lorong rak (lengan ke atas), pendorong troli, pemindai paket
    pick = []
    for j, (x, y) in enumerate(((-11.5, 2.0), (-8.1, -2.5), (-14.9, 6.0))):
        p = worker(f"{name}_pick{j}", "abd"[j], (x, y, 0), math.pi / 2 if j % 2 else -math.pi / 2,
                   hold="clothes" if j == 1 else None)
        if j != 1:
            for f in range(1, n_frames + 1, 10):
                v = -2.4 - .4 * math.sin(f * .2 + j)
                p["armR"].rotation_euler = (v, 0, 0)
                p["armR"].keyframe_insert("rotation_euler", frame=f)
        pick.append(p)
    walker = worker(f"{name}_trol", "b", (2.0, 7.0, 0), -math.pi / 2)
    L.walk_to(walker, [(2.0, 7.0), (12.0, 7.0)], 1, speed=1.1)
    tw = W.MB(f"{name}_tw")
    mesh_trolley(tw, 0, 0, 0, True, rnd)
    tob = tw.build()
    tob.location = (3.3, 7.0, 0)
    for f in (1, n_frames):
        tob.location.x = min(13.3, 3.3 + 1.1 * (f - 1) / 30)
        tob.keyframe_insert("location", frame=f)
    scan = worker(f"{name}_scan", "c", (14.9, -3.4, 0), -math.pi / 2)
    scan["armR"].rotation_euler = (-1.3, 0, .3)
    sb = W.MB(f"{name}_scanner")
    sb.box(-.06, -.6, 1.25, .06, -.42, 1.42, "phone_blk")
    sob = sb.build()
    sob.parent = scan["body"]
    beam = W.MB(f"{name}_beam")
    beam.box(-.01, -1.5, 1.0, .01, -.6, 1.3, "scan_red")
    bob = beam.build()
    bob.parent = scan["body"]
    V.glow(bob, {"scan_red": 6.0})
    office = worker(f"{name}_adm", "e", (16.3, -9.0, 0), math.pi)
    office["armL"].rotation_euler = (-1.2, 0, 0)
    office["armR"].rotation_euler = (-1.2, 0, 0)
    out.update(people=ppl, pickers=pick, walker=walker, scanner=scan, beam=bob, admin=office, trolley=tob)
    return out
