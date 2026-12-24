"""Dunia video PTL "Pertalite Rp10.000, harga aslinya Rp18.000: siapa yang menalangi selisihnya?".
Kota diorama siang yang LUAS (dasar world_tpg: laut selatan, kota tengah, kampung) dengan wajah energi:
  - Utara   : LAPANGAN MINYAK di terasering kering: deretan pompa angguk (pumpjack) bergerak, menara bor, tangki
              pengumpul, pipa, pekerja berhelm putih berlogo Pertamina.
  - Timur   : KILANG MINYAK: kolom distilasi berplatform, tungku + cerobong merah-putih, rak pipa, tangki bulat
              LPG, ladang tangki, menara suar (flare) dengan api menyala; papan KILANG MINYAK.
  - Selatan : PELABUHAN: Terminal BBM (deret tangki putih berlogo), dermaga + lengan muat, KAPAL TANKER (lambung
              merah, pita hitam, anjungan putih) sandar; anjungan lepas pantai di laut barat; kapal tunda.
  - Tengah  : SPBU Pertamina mirip rujukan foto (kanopi bergaris merah + pita putih, pulau pompa, tiang harga
              putih-merah berlogo dengan deret harga, alas hijau, kios), antrean motor & mobil di boulevard;
              menara kantor pusat berlogo (rujukan foto), gedung Kementerian Keuangan (gedung neoklasik generik),
              papan LED harga minyak, jalan UMKM + toko sembako.
Logo resmi & foto dari pengguna dibaca dari PSB_TEX (tidak disimpan di repo). Gaya tebal non-neon.
"""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_gta as G  # noqa: E402
import world_laundry as L  # noqa: E402
import world_prk as R  # noqa: E402
import world_tahu as T  # noqa: E402
import world_vap as V  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_ggm as GG  # noqa: E402
import world_amdk as A  # noqa: E402
import world_idm as I  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_tpg as WT  # noqa: E402

G0, X0, XE, YS, QUAY_Y, YN = WT.G0, WT.X0, WT.XE, WT.YS, WT.QUAY_Y, WT.YN
TEX = os.environ.get("PSB_TEX", "")
G.TEX = TEX or G.TEX
SPBU = (104.4, 151.6, 8.3, 40.0)                   # lot SPBU (x0, x1, y0, y1); muka ke boulevard (y=6)
CAN = (112.0, 144.0, 13.0, 29.0)                   # kanopi
ISL_Y = (17.0, 25.0)                               # pulau pompa
DISP_X = (118.0, 124.0, 132.0, 138.0)
TOTEM = (148.6, 10.6)
TOWER_C = (70.0, 52.0)
REF = (166.0, 256.0, 12.0, 100.0)                  # kilang (zona FAC lama)
TANKER_C = (204.0, -139.0)
RIG_C = (-96.0, -150.0)
DERRICK_C = (40.0, 152.0)

lp.PAL.update({
    "sp_red": "#E31E24", "sp_red2": "#B9161C", "sp_white": "#F6F6F4", "sp_under": "#5C6068", "sp_col": "#EDEDEA",
    "sp_conc": "#C9CBCB", "sp_conc2": "#B3B6B7", "sp_green": "#7BC043", "sp_grey": "#8E939A", "sp_disp": "#F2F2F0",
    "sp_scr": "#1A1D22", "sp_hose": "#1C1C1E", "sp_glass": "#9FC6DA",
    "ptm_red": "#D7262C", "ptm_blue": "#0076C2", "ptm_green": "#B2BE1E", "ptm_navy": "#22304A",
    "rf_steel": "#C9CED4", "rf_steel2": "#A7AEB6", "rf_grate": "#E2B23A", "rf_red": "#D33A2F", "rf_white": "#F3F3F1",
    "rf_tank": "#EEF0F0", "rf_tank2": "#D4D8DA", "rf_furn": "#8A9098", "rf_pipe_y": "#E8B53A", "rf_pipe_g": "#4E9A5A",
    "rf_flame": "#FF8A1E", "rf_flame2": "#FFD04A",
    "tk_red": "#C8322B", "tk_black": "#1E2024", "tk_deck": "#9C3A2E", "tk_white": "#F2F2EE", "tk_pipe": "#E9E2D2",
    "of_dry": "#C9A66B", "of_dry2": "#B8935A", "of_grass": "#8DB35A", "of_grass2": "#7CA34C", "of_soil": "#8A6A45",
    "pj_yel": "#F2B726", "pj_grey": "#6E747C", "pj_dark": "#2C2F34", "pj_red": "#C8322B",
    "tw_cream": "#EFE7D6", "tw_win": "#3A4656", "tw_arch": "#F4F1EA",
    "tt_tank": "#E9ECEE", "tt_cab": "#F4F4F2",
})
A.WORKER_LOOKS["ptm_op"] = dict(top="ptm_red", bottom="ptm_navy", shoe="shoe_dk", hat="helmet_w", vest=False,
                                coat=False, mask=False, skin="skin2")
A.WORKER_LOOKS["ptm_op2"] = dict(top="ptm_blue", bottom="ptm_navy", shoe="shoe_dk", hat="helmet_w", vest=False,
                                 coat=False, mask=False, skin="skin3")
A.WORKER_LOOKS["ptm_op3"] = dict(top="ptm_navy", bottom="ptm_navy", shoe="shoe_dk", hat="helmet_w", vest=True,
                                 coat=False, mask=False, skin="skin1")
ATTENDANT = dict(skin="skin2", top="ptm_red", sleeve="ptm_red", bottom="ptm_navy", shoe="shoe_dk", hair="cap",
                 hair_col="ptm_red", acc=())


# ================================================================== util
def hcyl(mb, x0, x1, cy, cz, r, key, axis="x", n=12):
    """silinder rebah: sumbu X (axis='x', dari x0 ke x1 pada (cy,cz)) atau sumbu Y (axis='y', x0/x1 = y0/y1, cy = x)."""
    vs = []
    for x in (x0, x1):
        for i in range(n):
            a = 2 * math.pi * i / n
            u, w = r * math.cos(a), r * math.sin(a)
            vs.append((x, cy + u, cz + w) if axis == "x" else (cy + u, x, cz + w))
    faces = [list(range(n - 1, -1, -1)), list(range(n, 2 * n))]
    faces += [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    mb.poly(vs, faces, key)


def img(name, im, loc, w=None, h=None, rot_z=0.0, em=.9, center=False):
    return G.img_plane(name, im, h=h, w=w, loc=loc, rot_z=rot_z, em=em, center=center)


def helm_logo(parts_or_name, s=L.CH_S):
    """logo kecil 3 warna di depan helm putih pekerja (menimpa kotak logo bawaan)."""
    body = parts_or_name["body"] if isinstance(parts_or_name, dict) else parts_or_name
    mb = W.MB(body.name + "_lg")
    hz = 1.66
    for k, (dx, dz, key_) in enumerate(((-.05, .13, "ptm_blue"), (.03, .13, "ptm_green"), (.03, .2, "ptm_red"))):
        mb.box(dx - .035, -.345, hz + dz, dx + .035, -.33, hz + dz + .06, key_)
    ob = mb.build()
    ob.parent = body
    return ob


def ptm_worker(name, loc, rot=0.0, kind="ptm_op", s=L.CH_S):
    p = A.worker(name, kind, loc, rot, s)
    helm_logo(p, s)
    return p


def attendant(name, loc, rot=0.0):
    return L.character(name, ATTENDANT, loc, rot)


def walk(parts, n_frames, pts, speed=1.2, phase=0.0):
    """jalan bolak-balik di antara titik-titik (lengan/kaki diayun)."""
    body = parts["body"]
    seg = [(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]
    lens = [math.dist(a, b) for a, b in seg]
    tot = sum(lens)
    for f in range(1, n_frames + 1, 3):
        d = (phase * tot + speed * (f - 1) / 30) % tot
        for (a, b), ln in zip(seg, lens):
            if d <= ln:
                u = d / ln
                body.location = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, G0)
                body.rotation_euler.z = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2
                break
            d -= ln
        body.keyframe_insert("location", frame=f)
        body.keyframe_insert("rotation_euler", frame=f)
        sw = .5 * math.sin(f * .45)
        for nm, sg in (("legL", 1), ("legR", -1), ("armL", -1), ("armR", 1)):
            if parts.get(nm):
                parts[nm].rotation_euler.x = sg * sw
                parts[nm].keyframe_insert("rotation_euler", frame=f)


# ================================================================== SPBU
def dispenser(mb, x, y, sign_key):
    mb.box(x - .7, y - .42, G0 + .25, x + .7, y + .42, G0 + .55, "sp_grey")
    mb.box(x - .62, y - .36, G0 + .55, x + .62, y + .36, G0 + 2.25, "sp_disp")
    mb.box(x - .66, y - .4, G0 + 2.25, x + .66, y + .4, G0 + 2.75, "sp_red")
    for sy in (-1, 1):
        mb.box(x - .4, y + sy * .37, G0 + 1.55, x + .4, y + sy * .41, G0 + 2.1, "sp_scr")     # layar
        mb.box(x - .55, y + sy * .37, G0 + .7, x - .25, y + sy * .45, G0 + 1.35, "sp_hose")   # dudukan nozzle
        T.beam(mb, (x - .4, y + sy * .44, G0 + 1.3), (x - .52, y + sy * .62, G0 + .5), .07, "sp_hose")
    mb.box(x - .66, y - .4, G0 + 2.75, x + .66, y + .4, G0 + 2.8, "sp_white")


def spbu(n_frames, people=True, seed=4):
    rnd = random.Random(seed)
    x0, x1, y0, y1 = SPBU
    cx0, cx1, cy0, cy1 = CAN
    mb = W.MB("sp")
    mb.box(x0, y0, G0 - .01, x1, y1, G0 + .06, "sp_conc")
    for x in range(int(x0) + 2, int(x1) - 1, 6):                          # sambungan beton
        mb.box(x, y0, G0 + .06, x + .08, y1, G0 + .065, "sp_conc2")
    # pembatas depan merah-putih (2 bukaan masuk/keluar)
    xx = x0
    k = 0
    while xx < x1 - .1:
        if not (105.5 < xx < 114.5 or 140.5 < xx < 146.5):
            mb.box(xx, y0, G0 + .06, xx + 1.0, y0 + .35, G0 + .32, "sp_red" if k % 2 == 0 else "sp_white")
        xx += 1.0
        k += 1
    for (a, b, c, d) in ((x0, y0, x0 + .35, y1), (x1 - .35, y0, x1, y1), (x0, y1 - .35, x1, y1)):
        mb.box(a, b, G0 + .06, c, d, G0 + .3, "sp_white")
    # panah lajur
    for ax in (108.0, 143.0):
        mb.box(ax - .2, y0 + 1.2, G0 + .065, ax + .2, y0 + 3.4, G0 + .07, "sp_white")
    # pulau pompa + pompa
    for iy, sg in zip(ISL_Y, ("sg_pertalite", "sg_pertamax")):
        for k, x in enumerate(range(114, 142)):
            mb.box(x, iy - .85, G0 + .06, x + 1, iy + .85, G0 + .3, "sp_red" if k % 2 == 0 else "sp_white")
        for dx in DISP_X:
            dispenser(mb, dx, iy, sg)
    # kolom
    for iy in ISL_Y:
        for x in (114.8, 128.0, 141.2):
            mb.box(x - .38, iy - .38, G0 + .3, x + .38, iy + .38, G0 + 6.0, "sp_col")
    # kanopi: bawah abu gelap, fasia merah dengan pita putih di bawahnya
    mb.box(cx0, cy0, G0 + 6.0, cx1, cy1, G0 + 6.3, "sp_under")
    for z0, z1, key_, o in ((6.12, 6.36, "sp_white", .42), (6.36, 7.75, "sp_red", .4), (7.75, 7.88, "sp_white", .4)):
        mb.box(cx0 - o, cy0 - o, G0 + z0, cx1 + o, cy0, G0 + z1, key_)
        mb.box(cx0 - o, cy1, G0 + z0, cx1 + o, cy1 + o, G0 + z1, key_)
        mb.box(cx0 - o, cy0, G0 + z0, cx0, cy1, G0 + z1, key_)
        mb.box(cx1, cy0, G0 + z0, cx1 + o, cy1, G0 + z1, key_)
    mb.box(cx0, cy0, G0 + 7.6, cx1, cy1, G0 + 7.7, "sp_white")
    for x in range(int(cx0) + 2, int(cx1) - 1, 4):                       # lampu kanopi
        for y in (cy0 + 2.5, (cy0 + cy1) / 2, cy1 - 2.5):
            mb.box(x - .5, y - .5, G0 + 5.96, x + .5, y + .5, G0 + 6.0, "sp_white")
    # kios di belakang
    mb.box(116, 32, G0 + .06, 140, 37.6, G0 + 3.6, "sp_white")
    mb.box(117, 31.95, G0 + .4, 131, 32.0, G0 + 2.8, "sp_glass")
    mb.box(133, 31.95, G0 + .06, 135, 32.0, G0 + 2.4, "sp_glass")
    mb.box(115.6, 31.6, G0 + 3.0, 140.4, 37.9, G0 + 4.2, "sp_red")
    mb.box(115.6, 31.6, G0 + 2.9, 140.4, 31.9, G0 + 3.02, "sp_white")
    # tiang harga (totem): alas hijau, badan putih-merah
    tx, ty = TOTEM
    mb.box(tx - 1.9, ty - .9, G0 + .06, tx + 1.9, ty + .9, G0 + .4, "sp_white")
    mb.box(tx - 1.75, ty - .75, G0 + .4, tx + 1.75, ty + .75, G0 + 1.3, "sp_green")
    mb.box(tx - 1.75, ty - .75, G0 + 1.25, tx + 1.75, ty + .75, G0 + 1.4, "pj_dark")
    mb.box(tx - 1.55, ty - .45, G0 + 1.4, tx + 1.55, ty + .45, G0 + 9.4, "sp_white")
    # pohon peneduh di sisi
    for (x, y) in ((106.5, 36.0), (106.5, 27.0), (149.5, 36.0), (149.5, 22.0)):
        mb.cyl(x, y, G0 + .06, G0 + 1.6, .2, "trunk", n=6)
        mb.sphere(x, y, G0 + 2.8, 1.6, "leaf")
    ob = mb.build()
    V.glow(ob, {"sp_red": .12, "sp_white": .05})
    out = {"lot": ob}
    # logo di fasia (depan + belakang) & kios
    lg = []
    for x in (cx0 + 6.0, cx1 - 6.0):
        lg.append(img(f"sp_lg{len(lg)}", "lg_ptm_card", (x, cy0 - .43, G0 + 6.5), h=1.1, em=.6))
    lg.append(img("sp_lgk", "lg_ptm_card", (128, 31.55, G0 + 3.05), h=1.0, em=.5))
    for iy, sg in zip(ISL_Y, ("sg_pertalite", "sg_pertamax")):              # papan produk di bawah kanopi
        for k, x in enumerate((121.0, 135.0)):
            s1 = img(f"sp_sg{iy}_{k}", sg, (x, iy - .06, G0 + 4.6), h=.7, em=.5)
            mb2 = W.MB(f"sp_sgp{iy}_{k}")
            mb2.box(x - .03, iy - .02, G0 + 5.3, x + .03, iy + .02, G0 + 6.0, "sp_grey")
            mb2.build()
            s2 = img(f"sp_sgb{iy}_{k}", sg, (x, iy + .06, G0 + 4.6), h=.7, rot_z=math.pi, em=.5)
            lg += [s1, s2]
    out["logos"] = lg
    # muka totem + kotak harga Pertalite (bisa diganti)
    import json
    meta = json.load(open(os.path.join(G.TEX, "totem.json")))
    tw, th = 3.0, 7.5
    zb = G0 + 1.6
    out["totem_face"] = img("sp_totem", "totem", (tx, ty - .47, zb), w=tw, h=th, em=.55)
    u0, v0, u1, v1 = meta["box"]
    pcx = tx + ((u0 + u1) / 2 - .5) * tw
    pcz = zb + (1 - (v0 + v1) / 2) * th
    pw, ph = (u1 - u0) * tw, (v1 - v0) * th
    out["price"] = {}
    for nm in ("10000", "14000", "11000", "12000", "q"):
        ob = img(f"sp_px_{nm}", f"px_{nm}", (pcx, ty - .5, pcz), w=pw, h=ph, em=.9, center=True)
        if nm != "10000":
            ob.scale = (0.001,) * 3
        out["price"][nm] = ob
    out["price_loc"] = (pcx, ty - .5, pcz)
    out["totem"] = (tx, ty - .5, zb + th * .6)
    out["totem_top"] = (tx, ty, G0 + 9.6)
    out["canopy"] = ((cx0 + cx1) / 2, cy0, G0 + 7.0)
    out["center"] = ((cx0 + cx1) / 2, (cy0 + cy1) / 2, G0)
    # kendaraan di pompa + petugas
    out["vehicles"], out["staff"] = [], []
    slots = [(DISP_X[0], ISL_Y[0] - 1.9, "m"), (DISP_X[1], ISL_Y[0] - 1.9, "m"), (DISP_X[2], ISL_Y[0] - 2.2, "c"),
             (DISP_X[3], ISL_Y[0] - 1.9, "m"), (DISP_X[0], ISL_Y[0] + 2.0, "m"), (DISP_X[2], ISL_Y[0] + 2.0, "m"),
             (DISP_X[1], ISL_Y[1] - 2.2, "c"), (DISP_X[3], ISL_Y[1] - 1.9, "m"), (DISP_X[0], ISL_Y[1] + 2.2, "c")]
    for k, (x, y, kind) in enumerate(slots):
        if kind == "m":
            v = R.rider_motor(f"sp_mo{k}", (x + .4, y, G0 + .06), math.pi, rnd.choice(R.BIKE_COLS),
                              rnd.choice(("c_coral", "c_navy", "c_sky", "c_olive", "c_white")),
                              rnd.choice(("c_white", "bk_blk", "bk_red")))
        else:
            v = R.car(f"sp_car{k}", (x + .6, y, G0 + .06), math.pi, rnd.choice(("cr_white", "cr_silver", "cr_red",
                                                                                 "cr_blue")), .72)
        out["vehicles"].append(v)
    if people:
        for k, (x, y) in enumerate(((DISP_X[0] - 1.2, ISL_Y[0] - 1.0), (DISP_X[2] - 1.2, ISL_Y[0] - 1.0),
                                    (DISP_X[1] - 1.2, ISL_Y[1] - 1.0), (DISP_X[3] - 1.2, ISL_Y[1] + 1.0))):
            p = attendant(f"sp_op{k}", (x, y, G0 + .06), math.pi / 2 if y < ISL_Y[k // 2] else -math.pi / 2)
            p["armR"].rotation_euler = (-1.1, 0, .2)
            out["staff"].append(p)
    return out


def spbu_queue(n_motor=60, seed=8):
    """antrean di lajur utara boulevard (menghadap +x) sampai masuk SPBU; urutan dari depan ke belakang.
    Dikembalikan dalam skala 0 (adegan yang memunculkan satu per satu)."""
    rnd = random.Random(seed)
    pts = []
    for x in (112.5, 114.0):                                               # di dalam: lajur depan
        pass
    for k in range(6):                                                     # lajur dalam ke pompa (depan pulau 1)
        pts.append((114.5 - k * 2.4 + 0.0, ISL_Y[0] - 4.2))
    for k in range(3):
        pts.append((109.6, ISL_Y[0] - 4.2 - 2.4 * (k + 1) + 2.4))
    x = 110.0
    while len(pts) < n_motor:                                              # boulevard, dua lajur motor
        for y in (4.6, 2.9):
            pts.append((x, y))
        x -= 2.5
    out = []
    for k, (x, y) in enumerate(pts[:n_motor]):
        if k % 9 == 7 and y < 5:                                           # sesekali mobil
            v = R.car(f"q_car{k}", (x - 1.2, 3.6, G0), 0.0, rnd.choice(("cr_white", "cr_silver", "cr_red")), .7)
        else:
            v = R.rider_motor(f"q_mo{k}", (x, y + rnd.uniform(-.15, .15), G0 + (.06 if y > 7 else 0)),
                              0.0 if y < 7 else math.pi, rnd.choice(R.BIKE_COLS),
                              rnd.choice(("c_coral", "c_navy", "c_sky", "c_olive", "c_white", "ptm_navy")),
                              rnd.choice(("c_white", "bk_blk", "bk_red", "bk_blue")))
        v["s0"] = v.scale[0]
        v.scale = (0.001,) * 3
        out.append(v)
    return out


# ================================================================== MENARA KANTOR PUSAT
def tower():
    cx, cy = TOWER_C
    mb = W.MB("tw")
    h = 62.0
    mb.box(cx - 12, cy - 6, G0, cx + 12, cy + 6, G0 + h, "tw_cream")
    for k in range(9):                                                    # jendela vertikal gelap
        x = cx - 10.2 + k * 2.55
        mb.box(x - .8, cy - 6.06, G0 + 6, x + .8, cy - 6.0, G0 + h - 3, "tw_win")
        mb.box(x - .8, cy + 6.0, G0 + 6, x + .8, cy + 6.06, G0 + h - 3, "tw_win")
    for y in (cy - 4, cy, cy + 4):
        mb.box(cx - 12.06, y - .8, G0 + 6, cx - 12.0, y + .8, G0 + h - 3, "tw_win")
        mb.box(cx + 12.0, y - .8, G0 + 6, cx + 12.06, y + .8, G0 + h - 3, "tw_win")
    mb.box(cx - 12.3, cy - 6.3, G0 + h, cx + 12.3, cy + 6.3, G0 + h + 1.2, "tw_arch")
    # bangunan depan berlengkung (annex)
    ay = cy - 15.0
    mb.box(cx - 16, ay - 3, G0, cx + 16, ay + 3.5, G0 + 7.5, "tw_arch")
    for k in range(6):
        x = cx - 13 + k * 5.2
        mb.box(x - 1.6, ay - 3.06, G0, x + 1.6, ay - 3.0, G0 + 4.2, "tw_win")
        mb.cyl(x, ay - 3.03, G0 + 4.2, G0 + 4.21, 1.6, "tw_win", n=12)
    mb.box(cx - 16.3, ay - 3.3, G0 + 7.5, cx + 16.3, ay + 3.8, G0 + 8.3, "tw_cream")
    mb.box(cx - 18, ay - 9, G0 - .01, cx + 18, ay - 3, G0 + .08, "tw_plaza")
    mb.box(cx - 3, ay + 3.5, G0, cx + 3, cy - 6, G0 + 5, "tw_cream")
    ob = mb.build()
    V.glow(ob, {"tw_cream": .05})
    l1 = img("tw_lg", "lg_ptm", (cx, cy - 6.12, G0 + h - 9.5), w=17.0, em=.45)
    l2 = img("tw_lg2", "lg_ptm", (cx - 12.12, cy, G0 + h - 9.5), w=9.6, rot_z=-math.pi / 2, em=.45)
    l3 = img("tw_lg3", "lg_ptm", (cx + 6.5, ay - 3.36, G0 + 4.9), w=8.0, em=.45)
    return {"face": (cx, cy - 6, G0 + h - 6), "top": (cx, cy, G0 + h + 1.2), "annex": (cx, ay - 3, G0 + 5),
            "h": h, "logos": (l1, l2, l3)}


# ================================================================== KILANG
def refinery(n_frames, people=True, seed=6):
    rnd = random.Random(seed)
    x0, x1, y0, y1 = REF
    mb = W.MB("rf")
    mb.box(x0, y0, G0 - .01, x1, y1, G0 + .05, "sp_conc")
    for (a, b, c, d) in ((x0, y0, x1, y0 + .2), (x0, y1 - .2, x1, y1), (x0, y0, x0 + .2, y1), (x1 - .2, y0, x1, y1)):
        mb.box(a, b, G0, c, d, G0 + 1.8, "rf_steel2")
    cols = [(190.0, 44.0, 3.0, 52.0), (201.0, 50.0, 2.3, 42.0), (183.0, 57.0, 1.9, 34.0), (226.0, 40.0, 2.0, 30.0)]
    for (x, y, r, h) in cols:                                             # kolom distilasi
        mb.box(x - r - 1, y - r - 1, G0, x + r + 1, y + r + 1, G0 + 1.2, "rf_furn")
        mb.cyl(x, y, G0 + 1.2, G0 + h, r, "rf_steel", n=16)
        mb.cyl(x, y, G0 + h, G0 + h + r * .6, r, "rf_steel", n=16, r_top=r * .35)
        for z in range(6, int(h), 6):
            mb.cyl(x, y, G0 + z, G0 + z + .25, r + .9, "rf_grate", n=16)
        mb.box(x + r - .05, y - .3, G0 + 1.2, x + r + .35, y + .3, G0 + h, "rf_grate")       # tangga
    # tungku + cerobong merah-putih
    mb.box(208, 26, G0, 222, 36, G0 + 11, "rf_furn")
    mb.box(207.6, 25.6, G0 + 11, 222.4, 36.4, G0 + 12, "rf_steel2")
    for k in range(12):
        mb.cyl(215, 31, G0 + 12 + k * 3.6, G0 + 15.6 + k * 3.6, 1.3 - k * .03,
               "rf_red" if k % 2 == 0 else "rf_white", n=12)
    # rak pipa utama (timur-barat) + cabang
    for x in range(170, 254, 6):
        for y in (20.0, 23.0):
            mb.box(x - .2, y - .2, G0, x + .2, y + .2, G0 + 6.5, "rf_steel2")
        mb.box(x - .2, 19.8, G0 + 6.3, x + .2, 23.2, G0 + 6.6, "rf_steel2")
        mb.box(x - .2, 19.8, G0 + 4.0, x + .2, 23.2, G0 + 4.2, "rf_steel2")
    for k, (y, z, key_) in enumerate(((20.6, 6.95, "rf_steel"), (21.5, 6.95, "rf_pipe_y"), (22.4, 6.95, "rf_steel"),
                                      (20.8, 4.55, "rf_pipe_g"), (22.0, 4.55, "rf_steel"))):
        hcyl(mb, 168, 254, y, G0 + z, .36, key_, n=8)
    for x in (190.0, 201.0, 215.0, 226.0):
        hcyl(mb, 23, 38, x, G0 + 6.95, .35, "rf_steel", axis="y", n=8)
    # penukar panas (silinder rebah)
    for k in range(5):
        hcyl(mb, 230, 242, 28 + k * 3.0, G0 + 1.6, 1.0, "rf_steel", n=12)
        mb.box(231, 27.2 + k * 3, G0, 232, 28.8 + k * 3, G0 + 1.0, "rf_furn")
        mb.box(240, 27.2 + k * 3, G0, 241, 28.8 + k * 3, G0 + 1.0, "rf_furn")
    # tangki bulat LPG
    for k, x in enumerate((236.0, 246.0)):
        for j in range(4):
            a = j * math.pi / 2 + math.pi / 4
            mb.cyl(x + 3.4 * math.cos(a), 52 + 3.4 * math.sin(a), G0, G0 + 5.5, .3, "rf_steel2", n=6)
        mb.sphere(x, 52.0, G0 + 8.5, 4.4, "rf_tank")
    # ladang tangki
    tanks = []
    for row, y in enumerate((74.0, 90.0)):
        for x in range(176, 252, 15):
            r, h = 6.0, 10.0 - row
            mb.cyl(x, y, G0, G0 + h, r, "rf_tank", n=24)
            mb.cyl(x, y, G0 + h, G0 + h + 1.2, r, "rf_tank2", n=24, r_top=r * .2)
            mb.cyl(x, y, G0 + h * .55, G0 + h * .55 + .5, r + .04, "ptm_green", n=24)
            mb.cyl(x, y, G0 + h * .55 + .5, G0 + h * .55 + 1.0, r + .04, "ptm_red", n=24)
            tanks.append((x, y, h))
    # menara suar (flare)
    fx, fy = 254.0, 62.0
    for k in range(10):
        mb.cyl(fx, fy, G0 + k * 5.0, G0 + (k + 1) * 5.0, .9, "rf_red" if k % 2 == 0 else "rf_white", n=10)
    for j in range(3):
        a = j * 2 * math.pi / 3
        T.beam(mb, (fx + 6 * math.cos(a), fy + 6 * math.sin(a), G0), (fx, fy, G0 + 30), .3, "rf_steel2")
    ob = mb.build()
    V.glow(ob, {"rf_tank": .05})
    lgs = []
    for k, (x, y, h) in enumerate(tanks[:6]):                              # logo di tangki depan
        lgs.append(img(f"rf_lg{k}", "lg_ptm_symcard", (x, y - 6.08, G0 + 1.4), h=2.6, em=.4))
    sg = W.MB("rf_sign")
    sg.box(171.5, y0 - 1.2, G0, 172.1, y0 - .8, G0 + 6, "rf_steel2")
    sg.box(186.9, y0 - 1.2, G0, 187.5, y0 - .8, G0 + 6, "rf_steel2")
    sg.build()
    sign = img("rf_sg", "sg_kilang", (179.5, y0 - 1.32, G0 + 3.2), w=15.0, em=.5)
    flame = W.MB("rf_flame")
    flame.cyl(0, 0, 0, 3.2, 1.0, "rf_flame", n=10, r_top=0.0)
    flame.cyl(0, 0, 0, 2.0, .6, "rf_flame2", n=8, r_top=0.0)
    fl = flame.build((fx, fy, G0 + 50.2))
    V.glow(fl, {"rf_flame": 6.0, "rf_flame2": 9.0})
    for f in range(1, n_frames + 1, 2):
        s = 1.0 + .22 * math.sin(f * .9) + .12 * math.sin(f * 2.3)
        fl.scale = (1.0 + .1 * math.sin(f * 1.7), 1.0 + .1 * math.cos(f * 1.3), s)
        fl.keyframe_insert("scale", frame=f)
    smoke = WT.smoke_puffs("rf_sm", (215.0, 31.0, G0 + 55.5), n_frames, n=5, seed=3, s=4.0)
    out = {"face": (200.0, 30.0, G0 + 20), "cols": cols, "flame": fl, "sign": sign, "tanks": tanks,
           "center": ((x0 + x1) / 2, (y0 + y1) / 2, G0), "stack": (215.0, 31.0, G0 + 55)}
    if people:
        out["workers"] = []
        for k in range(10):
            p = ptm_worker(f"rf_w{k}", (rnd.uniform(172, 250), rnd.uniform(14, 18), G0 + .05), rnd.uniform(0, 6.28),
                           ("ptm_op", "ptm_op2", "ptm_op3")[k % 3])
            if k < 6:
                a = (rnd.uniform(172, 200), rnd.uniform(14.5, 17.5))
                walk(p, n_frames, [a, (a[0] + rnd.uniform(12, 24), a[1])], speed=1.1, phase=rnd.random())
            out["workers"].append(p)
    return out


# ================================================================== PELABUHAN: TERMINAL BBM, TANKER, ANJUNGAN
def tanker(name, loc=(0, 0, 0), L_=112.0, B_=17.0, rot_z=0.0, label="PERTAMINA"):
    """kapal tanker (mirip rujukan): lambung merah bawah, pita hitam atas, dek merah berpipa, anjungan putih di
    buritan + cerobong. Pivot = tengah lambung di garis air, haluan ke +X."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_h")
    hb = B_ / 2
    xs, xb = -L_ / 2, L_ / 2 - 13
    for (z0, z1, key_) in ((-2.0, 3.0, "tk_red"), (3.0, 7.5, "tk_black")):
        mb.box(xs, -hb, z0, xb, hb, z1, key_)
        mb.poly([(xb, -hb, z0), (xb + 13, 0, z0 + .8), (xb, hb, z0), (xb, -hb, z1), (xb + 14, 0, z1 + .6),
                 (xb, hb, z1)], [(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 5)], key_)
    mb.box(xs, -hb, 7.5, xb, hb, 7.7, "tk_deck")
    mb.poly([(xb, -hb, 7.5), (xb + 14, 0, 8.1), (xb, hb, 7.5), (xb, -hb, 7.7), (xb + 14, 0, 8.3), (xb, hb, 7.7)],
            [(3, 4, 5)], "tk_deck")
    mb.box(xs - 1.4, -hb + .4, -1.2, xs, hb - .4, 7.5, "tk_black")
    hcyl(mb, xs + 16, xb - 4, 0, 8.6, .5, "tk_pipe", n=8)                         # pipa dek
    for y in (-2.0, 2.0):
        hcyl(mb, xs + 16, xb - 4, y, 8.3, .3, "tk_white", n=6)
    for k in range(7):
        x = xs + 20 + k * 11
        mb.box(x - .3, -hb + 1.2, 7.7, x + .3, hb - 1.2, 9.0, "tk_white")
    mb.box(-3, -hb + .5, 7.7, 3, hb - .5, 9.6, "tk_white")                       # manifold tengah
    for y in (-hb + .8, hb - .8):
        for k in range(4):
            mb.box(-2.6 + k * 1.6, y - .3, 9.6, -2.2 + k * 1.6, y + .3, 11.0, "tk_red")
    mb.box(xs, -hb, 7.7, xs + 13, hb, 20.0, "tk_white")                          # anjungan
    for z in (10.5, 13.5, 16.5):
        mb.box(xs + 12.95, -hb + .8, z, xs + 13.05, hb - .8, z + 1.4, "if_glass")
    mb.box(xs - .5, -hb - 1.6, 19.2, xs + 8.0, hb + 1.6, 20.4, "tk_white")
    mb.box(xs + 1.5, -1.8, 20.4, xs + 5.5, 1.8, 26.0, "tk_white")                # cerobong
    mb.box(xs + 1.45, -1.85, 23.5, xs + 5.55, 1.85, 24.6, "ptm_red")
    mb.box(xs + 1.4, -1.9, 26.0, xs + 5.6, 1.9, 26.6, "tk_black")
    mb.cyl(xb + 6, 0, 8.3, 14.0, .3, "tk_white", n=6)                            # tiang haluan
    mb.build(parent=root)
    for sy, rz, nm in ((-1, 0.0, "_nm"), (1, math.pi, "_nm2")):
        WT._text(name + nm, label, (xb - 18 if sy < 0 else xb - 18, sy * (hb + .06), 4.4), 2.2, "hd_white", .3,
                 rot=(math.pi / 2, 0, rz), depth=.08)
    root.location = loc
    root.rotation_euler.z = rot_z
    return root


def terminal(n_frames, people=True, seed=9):
    rnd = random.Random(seed)
    mb = W.MB("tb")
    tanks = []
    for y in (-101.0, -84.0):
        for x in range(172, 254, 14):
            mb.cyl(x, y, G0, G0 + 8.5, 5.4, "rf_tank", n=22)
            mb.cyl(x, y, G0 + 8.5, G0 + 9.6, 5.4, "rf_tank2", n=22, r_top=1.0)
            mb.cyl(x, y, G0 + 5.0, G0 + 5.5, 5.44, "ptm_red", n=22)
            mb.cyl(x, y, G0, G0 + .6, 6.8, "sp_conc2", n=22)
            tanks.append((x, y))
    # tangki tambahan di dermaga barat (bekas gudang)
    for x in (116.0, 130.0, 144.0):
        mb.cyl(x, -106.0, G0, G0 + 7.0, 5.0, "rf_tank", n=20)
        mb.cyl(x, -106.0, G0 + 7.0, G0 + 8.0, 5.0, "rf_tank2", n=20, r_top=1.0)
        mb.cyl(x, -106.0, G0 + 4.0, G0 + 4.5, 5.04, "ptm_green", n=20)
    # pipa ke dermaga
    tx, ty = TANKER_C
    for k, x in enumerate((tx - 1.2, tx, tx + 1.2)):
        hcyl(mb, -110, -76, x, G0 + 1.0 + k * .2, .32, ("rf_pipe_y", "rf_steel", "rf_pipe_g")[k], axis="y", n=8)
    hcyl(mb, 168, 254, -92.5, G0 + 1.0, .35, "rf_steel", n=8)
    # dermaga jeti + kepala T + lengan muat
    mb.box(tx - 3, QUAY_Y - 10, -1.0, tx + 3, QUAY_Y + .2, G0 + .4, "quay")
    mb.box(tx - 22, QUAY_Y - 13.5, -1.0, tx + 22, QUAY_Y - 9.0, G0 + .4, "quay")
    for k, x in enumerate((tx - 1.2, tx, tx + 1.2)):
        hcyl(mb, QUAY_Y - 10, QUAY_Y, x, G0 + 1.0 + k * .2, .3, ("rf_pipe_y", "rf_steel", "rf_pipe_g")[k],
             axis="y", n=8)
    for k in range(4):
        x = tx - 13 + k * 8.6
        mb.box(x - .5, QUAY_Y - 12.6, G0 + .4, x + .5, QUAY_Y - 11.6, G0 + 9.0, "rf_steel2")
        T.beam(mb, (x, QUAY_Y - 12.1, G0 + 9.0), (x, QUAY_Y - 16.5, G0 + 11.5), .35, "rf_pipe_y")
        T.beam(mb, (x, QUAY_Y - 16.5, G0 + 11.5), (x, QUAY_Y - 18.0, G0 + 8.5), .3, "rf_pipe_y")
    for x in (tx - 20, tx + 20):                                           # dolphin tambat
        mb.box(x - 2, QUAY_Y - 13.5, -1.0, x + 2, QUAY_Y - 9.5, G0 + .6, "quay2")
    # rak muat truk
    mb.box(236, -76, G0, 258, -66, G0 + .08, "sp_conc2")
    for x in (238.0, 246.0, 254.0):
        mb.box(x - .3, -75.5, G0, x + .3, -75.0, G0 + 6.0, "rf_steel2")
        mb.box(x - .3, -67.0, G0, x + .3, -66.5, G0 + 6.0, "rf_steel2")
    mb.box(237, -76, G0 + 6.0, 256, -66, G0 + 6.4, "sp_red")
    ob = mb.build()
    V.glow(ob, {"rf_tank": .05})
    lgs = [img(f"tb_lg{k}", "lg_ptm_symcard", (x, y - 5.48, G0 + 1.4), h=2.4, em=.4)
           for k, (x, y) in enumerate(tanks[:6])]
    sgp = W.MB("tb_sgp")
    sgp.box(181.4, -113.2, G0, 182.0, -112.8, G0 + 6, "rf_steel2")
    sgp.box(195.4, -113.2, G0, 196.0, -112.8, G0 + 6, "rf_steel2")
    sgp.build()
    sign = img("tb_sg", "sg_tbbm", (188.7, -113.32, G0 + 3.2), w=14.0, em=.5)
    shp = tanker("tk_main", (tx, ty, -.9), 112.0, 17.0, 0.0)
    out = {"tanks": tanks, "ship": shp, "sign": sign, "jetty": (tx, QUAY_Y - 11, G0 + 2),
           "ship_c": (tx, ty, 6.0), "logos": lgs}
    if people:
        out["workers"] = []
        for k in range(6):
            x = tx - 14 + k * 5.4
            p = ptm_worker(f"tb_w{k}", (x, QUAY_Y - 10.5 - (k % 2) * 1.6, G0 + .4), rnd.uniform(0, 6.28),
                           ("ptm_op", "ptm_op2", "ptm_op3")[k % 3])
            out["workers"].append(p)
    return out


def offshore(n_frames):
    """anjungan migas lepas pantai: kaki jaket kuning, dek bertingkat, menara bor, crane, helipad, lengan suar."""
    cx, cy = RIG_C
    mb = W.MB("of")
    for sx in (-1, 1):
        for sy in (-1, 1):
            mb.cyl(cx + sx * 9, cy + sy * 7, -1.0, G0 + 9.0, 1.0, "pj_yel", n=10)
            T.beam(mb, (cx + sx * 9, cy + sy * 7, G0 + 1), (cx - sx * 9, cy + sy * 7, G0 + 8), .35, "pj_yel")
    mb.box(cx - 12, cy - 10, G0 + 9, cx + 12, cy + 10, G0 + 10.2, "rf_steel2")
    mb.box(cx - 11, cy - 9, G0 + 10.2, cx + 3, cy + 9, G0 + 14.5, "rf_white")
    mb.box(cx - 11.2, cy - 9.2, G0 + 14.5, cx + 3.2, cy + 9.2, G0 + 15.0, "ptm_red")
    mb.box(cx - 10, cy - 8, G0 + 15, cx - 1, cy + 1, G0 + 19.0, "rf_white")       # akomodasi
    mb.cyl(cx - 5.5, cy + 5.0, G0 + 15.0, G0 + 15.6, 4.2, "rf_steel2", n=16)     # helipad
    mb.cyl(cx - 5.5, cy + 5.0, G0 + 15.6, G0 + 15.65, 3.0, "sp_green", n=16)
    # menara bor (rangka) di sisi timur
    bx, by = cx + 7.5, cy
    for sx in (-1, 1):
        for sy in (-1, 1):
            T.beam(mb, (bx + sx * 3.2, by + sy * 3.2, G0 + 10.2), (bx + sx * .9, by + sy * .9, G0 + 34), .35, "rf_white")
    for z in range(13, 33, 4):
        u = (z - 10.2) / 23.8
        hw = 3.2 * (1 - u) + .9 * u
        for (a, b) in (((-hw, -hw), (hw, -hw)), ((hw, -hw), (hw, hw)), ((hw, hw), (-hw, hw)), ((-hw, hw), (-hw, -hw))):
            T.beam(mb, (bx + a[0], by + a[1], G0 + z), (bx + b[0], by + b[1], G0 + z), .22, "rf_white")
    mb.box(bx - 1.2, by - 1.2, G0 + 34, bx + 1.2, by + 1.2, G0 + 35.2, "ptm_red")
    T.beam(mb, (cx - 12, cy - 9, G0 + 14), (cx - 26, cy - 14, G0 + 22), .45, "rf_steel2")      # lengan suar
    T.beam(mb, (cx + 2, cy + 9, G0 + 15), (cx + 10, cy + 18, G0 + 24), .4, "pj_yel")            # crane
    ob = mb.build()
    V.glow(ob, {"ptm_red": .1})
    fl = W.MB("of_flame")
    fl.cyl(0, 0, 0, 2.6, .8, "rf_flame", n=8, r_top=0.0)
    fl.cyl(0, 0, 0, 1.6, .5, "rf_flame2", n=8, r_top=0.0)
    f_ = fl.build((cx - 26, cy - 14, G0 + 22.2))
    V.glow(f_, {"rf_flame": 6.0, "rf_flame2": 9.0})
    for f in range(1, n_frames + 1, 2):
        f_.scale = (1, 1, 1 + .25 * math.sin(f * 1.1) + .1 * math.sin(f * 2.7))
        f_.keyframe_insert("scale", frame=f)
    lg = img("of_lg", "lg_ptm_card", (cx - 4, cy - 9.06, G0 + 10.8), h=2.6, em=.4)
    return {"center": (cx, cy, G0 + 14), "top": (bx, by, G0 + 35), "logo": lg}


# ================================================================== LAPANGAN MINYAK
def pumpjack(name, loc, rot_z, n_frames, phase=0.0, s=1.0):
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_b")
    mb.box(-4.2, -1.0, 0, 3.6, 1.0, .5, "pj_grey")                          # skid
    for sy in (-1, 1):
        T.beam(mb, (-1.2, sy * .8, .5), (0, sy * .2, 5.0), .32, "pj_dark")   # kaki A
        T.beam(mb, (1.4, sy * .8, .5), (0, sy * .2, 5.0), .32, "pj_dark")
    mb.box(-3.8, -.6, .5, -2.4, .6, 1.8, "pj_dark")                         # gearbox
    mb.cyl(3.0, 0, .5, 1.3, .35, "pj_grey", n=8)                            # kepala sumur
    mb.cyl(3.0, 0, 1.3, 1.6, .55, "pj_red", n=8)
    mb.build(parent=root)
    bm = W.MB(name + "_w")
    bm.box(-3.6, -.28, -.3, 3.0, .28, .3, "pj_yel")                          # balok jalan
    bm.box(2.6, -.38, -1.4, 3.6, .38, .45, "pj_yel")                         # kepala kuda
    bm.box(-3.9, -.3, -.6, -3.2, .3, .2, "pj_yel")
    beam = bm.build(parent=root)
    beam.location = (0, 0, 5.1)
    rod = W.MB(name + "_r")
    rod.box(-.04, -.04, -3.6, .04, .04, 0, "pj_dark")
    rd = rod.build(parent=root)
    cr = W.MB(name + "_c")
    for sy in (-1, 1):
        cr.box(-.25, sy * .7 - .12, -1.3, .25, sy * .7 + .12, 1.3, "pj_red")
        cr.box(-.7, sy * .7 - .15, 1.0, .7, sy * .7 + .15, 1.7, "pj_dark")   # bobot
    crank = cr.build(parent=root)
    crank.location = (-3.1, 0, 1.6)
    per = 72.0
    for f in range(1, n_frames + 1, 3):
        a = 2 * math.pi * ((f - 1) / per + phase)
        beam.rotation_euler.y = .24 * math.sin(a)
        beam.keyframe_insert("rotation_euler", frame=f)
        crank.rotation_euler.y = a
        crank.keyframe_insert("rotation_euler", frame=f)
        hz = 5.1 - 3.1 * math.sin(.24 * math.sin(a)) - .55
        rd.location = (3.1, 0, hz)
        rd.keyframe_insert("location", frame=f)
    root.location = loc
    root.rotation_euler.z = rot_z
    root.scale = (s, s, s)
    return root


def oil_field(n_frames, people=True, seed=13):
    rnd = random.Random(seed)
    mb = W.MB("ofd")
    tiers = [(112.0, 140.0, 0.0), (140.0, 164.0, 2.4), (164.0, 182.0, 4.8), (182.0, YN, 7.2)]
    for k, (ya, yb, h) in enumerate(tiers):
        if h > 0:
            mb.box(X0, ya, G0 - .02, XE, yb, G0 + h, "of_dry" if k % 2 else "of_dry2")
            mb.box(X0, ya - .3, G0 + h - .25, XE, ya, G0 + h, "of_soil")
        else:
            mb.box(X0, ya, G0 - .02, XE, yb, G0 + .02, "of_dry2")
    for _ in range(140):                                                  # semak
        x, y = rnd.uniform(X0 + 2, XE - 2), rnd.uniform(113, YN - 2)
        h = max(hh for ya, yb, hh in tiers if ya <= y)
        mb.sphere(x, y, G0 + h + .5, rnd.uniform(.6, 1.2), rnd.choice(("of_grass", "of_grass2")), sz=.7)
    # jalan tanah & pipa pengumpul sepanjang terasering
    for (ya, yb, h) in tiers:
        mb.box(X0, ya + 1.0, G0 + h + .02, XE, ya + 3.4, G0 + h + .05, "of_soil")
        hcyl(mb, X0 + 2, XE - 2, ya + 4.2, G0 + h + .5, .3, "rf_steel", n=8)
    # tangki pengumpul + menara bor
    for k, x in enumerate((-70.0, -56.0, 150.0, 164.0)):
        mb.cyl(x, 124.0, G0, G0 + 6.0, 3.6, "rf_tank", n=18)
        mb.cyl(x, 124.0, G0 + 6.0, G0 + 6.6, 3.6, "rf_tank2", n=18, r_top=.8)
        mb.cyl(x, 124.0, G0 + 3.0, G0 + 3.5, 3.64, "ptm_red", n=18)
    dx, dy = DERRICK_C
    dz = G0 + 2.4
    mb.box(dx - 7, dy - 7, dz, dx + 7, dy + 7, dz + 4.0, "pj_grey")              # substruktur
    mb.box(dx - 7.5, dy - 7.5, dz + 4.0, dx + 7.5, dy + 7.5, dz + 4.6, "rf_steel2")
    for sx in (-1, 1):
        for sy in (-1, 1):
            T.beam(mb, (dx + sx * 5, dy + sy * 5, dz + 4.6), (dx + sx * 1.1, dy + sy * 1.1, dz + 38), .45, "rf_white")
    for z in range(8, 37, 4):
        u = (z - 4.6) / 33.4
        hw = 5 * (1 - u) + 1.1 * u
        for (a, b) in (((-hw, -hw), (hw, -hw)), ((hw, -hw), (hw, hw)), ((hw, hw), (-hw, hw)), ((-hw, hw), (-hw, -hw))):
            T.beam(mb, (dx + a[0], dy + a[1], dz + z), (dx + b[0], dy + b[1], dz + z), .25, "rf_white")
        if z + 4 < 37:
            u2 = (z + 4 - 4.6) / 33.4
            hw2 = 5 * (1 - u2) + 1.1 * u2
            T.beam(mb, (dx - hw, dy - hw, dz + z), (dx + hw2, dy - hw2, dz + z + 4), .18, "rf_white")
    mb.box(dx - 1.5, dy - 1.5, dz + 38, dx + 1.5, dy + 1.5, dz + 39.4, "ptm_red")
    mb.box(dx + 7.5, dy - 4, dz, dx + 14, dy + 2, dz + 3.0, "sp_white")            # rumah dog
    mb.box(dx + 7.4, dy - 4.1, dz + 3.0, dx + 14.1, dy + 2.1, dz + 3.4, "ptm_red")
    for k in range(4):                                                            # tangki lumpur
        mb.box(dx - 15, dy - 6 + k * 3.2, dz, dx - 8.5, dy - 3.6 + k * 3.2, dz + 2.4, "pj_yel")
    for k in range(6):                                                            # rak pipa bor
        hcyl(mb, dx - 6, dx + 6, dy - 11 - k * .5, dz + .3 + (k % 2) * .3, .22, "pj_grey", n=6)
    ob = mb.build()
    # papan
    sgp = W.MB("ofd_sgp")
    sgp.box(-10.3, 112.4, G0, -9.7, 112.8, G0 + 6, "rf_steel2")
    sgp.box(5.7, 112.4, G0, 6.3, 112.8, G0 + 6, "rf_steel2")
    sgp.build()
    sign = img("ofd_sg", "sg_lapangan", (-2.0, 112.3, G0 + 3.2), w=15.0, em=.5)
    lgd = img("ofd_lg", "lg_ptm_card", (dx + 10.75, dy - 4.12, dz + 1.0), h=1.6, em=.4)
    jacks = []
    k = 0
    for (ya, yb, h) in tiers:
        for x in range(int(X0) + 14, int(XE) - 8, 26):
            if abs(x - dx) < 22 and ya > 130:
                continue
            if ya < 130 and (abs(x + 63) < 14 or abs(x - 157) < 14 or abs(x + 2) < 12):
                continue
            y = ya + (yb - ya) * .62 + rnd.uniform(-1.5, 1.5)
            jacks.append(pumpjack(f"pj{k}", (x + rnd.uniform(-3, 3), y, G0 + h), rnd.choice((0.0, math.pi)),
                                  n_frames, rnd.random(), rnd.uniform(.95, 1.15)))
            k += 1
    out = {"jacks": jacks, "derrick": (dx, dy, dz + 20), "derrick_top": (dx, dy, dz + 39.4), "sign": sign,
           "center": (50.0, 150.0, G0 + 3), "logo": lgd}
    if people:
        out["workers"] = []
        for k in range(8):
            if k < 4:
                p = ptm_worker(f"ofd_w{k}", (dx - 4 + k * 2.4, dy - 8.6, dz + .02), 0.0,
                               ("ptm_op", "ptm_op2", "ptm_op3")[k % 3])
            else:
                j = jacks[(k * 5) % len(jacks)]
                p = ptm_worker(f"ofd_w{k}", (j.location.x - 2.4, j.location.y - 2.2, j.location.z + .02),
                               rnd.uniform(0, 6.28), ("ptm_op", "ptm_op2", "ptm_op3")[k % 3])
            out["workers"].append(p)
    return out


# ================================================================== TRUK TANGKI BBM
def tank_truck(name, loc=(0, 0, 0), rot_z=0.0, s=.62):
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_m")
    mb.box(-6.6, -.75, .9, 6.2, .75, 1.3, "tr_chassis")
    L.rbox(mb, 3.9, -1.3, 1.1, 6.5, 1.3, 4.2, "tt_cab", c=.25)
    mb.box(3.92, -1.33, 1.6, 6.48, 1.33, 2.1, "ptm_red")
    mb.box(6.0, -1.18, 2.6, 6.56, 1.18, 3.9, "glass2")
    mb.box(4.4, -1.33, 2.65, 5.7, 1.33, 3.75, "glass2")
    mb.box(6.4, -1.32, .95, 6.7, 1.32, 1.4, "steel_dk")
    for x in (-5.2, -3.6, 4.9):
        for sy in (-1, 1):
            mb.disc_y(x, sy * 1.25 + (.2 if sy > 0 else 0), .55, .55, .4, "tire2", n=12)
    hcyl(mb, -6.6, 3.5, 0, 2.75, 1.45, "tt_tank", n=16)
    mb.box(-6.62, -1.47, 2.3, 3.52, 1.47, 2.7, "ptm_red")
    mb.box(-6.6, -1.47, 2.7, 3.5, 1.47, 2.85, "sp_green")
    mb.box(-4.5, -.4, 4.15, 1.5, .4, 4.35, "steel")
    mb.build(parent=root)
    for sy, rz in ((-1, 0.0), (1, math.pi)):
        lg = G.img_plane(name + f"_lg{sy}", "lg_ptm", w=4.2, loc=(-1.6, sy * 1.47, 3.0), rot_z=rz, em=.4)
        lg.parent = root
    root.location = loc
    root.rotation_euler.z = rot_z
    root.scale = (s, s, s)
    return root


def fuel_trucks(n_frames, seed=5):
    rnd = random.Random(seed)
    out = []
    b0, b1 = Q.BLV[1]
    for k in range(6):
        lane = b1 - 2.0 if k % 2 == 0 else b0 + 2.0
        dirn = -1 if k % 2 == 0 else 1
        tr = tank_truck(f"tt{k}", rot_z=math.pi if dirn < 0 else 0)
        xs = rnd.uniform(-120, XE - 20)
        for fk in (1, n_frames):
            tr.location = (xs + dirn * 8.0 * (fk - 1) / 30, lane, G0)
            tr.keyframe_insert("location", frame=fk)
        out.append(tr)
    for k, x in enumerate((240.0, 248.0)):                                # di rak muat terminal
        out.append(tank_truck(f"tt_p{k}", (x, -70.8, G0 + .08), math.pi / 2))
    out.append(tank_truck("tt_spbu", (146.0, 34.6, G0 + .06), math.pi))   # membongkar BBM di SPBU
    return out


# ================================================================== KOTA LENGKAP
def cbd_ptl(seed=5):
    rnd = random.Random(seed)
    b = W.MB("t_cbd")
    ic, bc = WT.ISTANA_C, WT.BURSA_C
    keep = [(ic[0] - 26, 10, ic[0] + 26, 58), (bc[0] - 18, 15, bc[0] + 18, 42),
            (TOWER_C[0] - 19, 30, TOWER_C[0] + 19, 62), (100, 6, 156, 44)]
    spots = [(x, y) for x in range(-140, 146, 12) for y in (18, 32, 46, 60, 76, 92)]
    spots += [(x, y) for x in range(-146, -108, 12) for y in (-16, -30, -44)]
    towers = []
    for (x, y) in spots:
        if any(a0 < x < a1 and b0 < y < b1 for a0, b0, a1, b1 in keep):
            continue
        if any(a0 - 5 < x < a1 + 5 for a0, a1 in Q.AVE) or (x >= 130 and y <= -30):
            continue
        w, d = rnd.uniform(7, 10), rnd.uniform(7, 10)
        h = rnd.uniform(7, 13) if y >= 60 else (rnd.uniform(14, 40) if y > 40 else rnd.uniform(9, 24))
        b.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + h,
              rnd.choice(("ct_glass", "ct_glass2", "ct_glass3", "ct_con", "ct_white")))
        b.box(x - w / 2 - .2, y - d / 2 - .2, G0 + h, x + w / 2 + .2, y + d / 2 + .2, G0 + h + .5, "ct_con")
        for z in range(4, int(h) - 2, 4):
            b.box(x - w / 2 - .05, y - d / 2 - .05, G0 + z, x + w / 2 + .05, y - d / 2, G0 + z + .25, "ct_con")
        towers.append((x, y, h))
    b.build()
    return towers


def _delete(names_pred):
    for ob in [o for o in bpy.data.objects if names_pred(o)]:
        for ch in list(ob.children_recursive):
            bpy.data.objects.remove(ch, do_unlink=True)
        bpy.data.objects.remove(ob, do_unlink=True)


def kemenkeu(info):
    """gedung neoklasik generik world_tpg dipakai sebagai Kementerian Keuangan: ganti papan nama."""
    _delete(lambda o: o.name == "is_tx")
    cx, cy = WT.ISTANA_C
    tx = info["text"].location if False else None
    sg = img("kk_sg", "sg_kemenkeu", (cx, cy - 8.08, G0 + 10.6), w=15.0, em=.5)
    info["sign"] = sg
    info["face"] = (cx, cy - 8, G0 + 9)
    return info


def bursa_ptl(info):
    _delete(lambda o: o.name in ("bs_led_im", "bs_tx"))
    cx, cy = WT.BURSA_C
    fy = cy - 7.0
    info["led"] = img("bs_led_ptl", "led_ptl", (cx, fy - 1.25, G0 + 3.0), w=19.2, em=.85)
    info["text"] = WT._text("bs_tx2", "INFO PASAR", (cx, fy - .45, G0 + 17.0), 1.9, "hd_white", .4, depth=.04)
    return info


def city_ptl(n_frames, seed=3, people=True):
    Q.X1 = XE
    if GG.AVE_E not in Q.AVE:
        Q.AVE = tuple(Q.AVE) + (GG.AVE_E,)
    Q.KINDS["tepung"] = ("TOKO SEMBAKO", "q_blue", "q_white")
    Q.ROW_N_KINDS[WT.HERO_IDX] = "kopikenangan"
    Q.kk_outlet = WT.hero_shop
    V.setup_day_light()
    WT.base_plate()
    info = {"kemenkeu": kemenkeu(WT.istana()), "bursa": bursa_ptl(WT.bursa()), "tower": tower()}
    info["shops"] = Q.umkm_street(n_frames, people=people)
    info["hero"] = [s for s in info["shops"] if s.get("kind") == "tepung_hero"][0]
    WT.lesehan_plaza(info["shops"], info["hero"], people)
    WK.ruko_back(info["hero"]["cx"])
    info["towers"] = cbd_ptl()
    WT.kampung_s()
    WT.kampung_e()
    info["corner"] = WT.gorengan_corner(info["hero"], n_frames, people)
    info["carts"] = WT.city_carts(n_frames, people)
    info["spbu"] = spbu(n_frames, people)
    info["queue"] = spbu_queue()
    info["refinery"] = refinery(n_frames, people)
    info["terminal"] = terminal(n_frames, people)
    info["offshore"] = offshore(n_frames)
    info["tugs"] = I.tugboats(n_frames)
    info["pos"] = WT.pos_ronda(n_frames, people)
    info["field"] = oil_field(n_frames, people)
    info["cars"] = Q.dressing(n_frames)
    WT._clear_lamps(info["hero"]["cx"])
    WT._clear_lamps(128.0, 26.0)                                          # tiang lampu di depan SPBU
    for ob in [o for o in bpy.data.objects if o.name.startswith("q_pm") and o.parent is None]:
        if abs(ob.location.x - info["hero"]["cx"]) < 10 and ob.location.y < -30:
            WK._remove_tree(ob)
        elif 100 < ob.location.x < 156 and ob.location.y > 4:
            WK._remove_tree(ob)
    # kosongkan lajur antrean (lajur utara boulevard, x 20..156) dari lalu lintas acak
    _delete(lambda o: o.parent is None and o.name.startswith(("q_tc0_", "q_tm0_")) and o.location.y > 1.5)
    info["ojol"] = WK.ojol_traffic(n_frames, n=24)
    info["trucks"] = fuel_trucks(n_frames)
    info["crowd"] = WT.crowd(n_frames, people)
    WT.set_bg()
    return info
