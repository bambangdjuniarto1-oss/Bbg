"""Dunia video "Tiga malam konser BTS di GBK" (BTS, Bedah Bisnis) — diorama SENAYAN JAKARTA malam konser.
  - STADION UTAMA GBK (mirip aslinya): mangkuk elips 2 tingkat kursi merah berpola putih, atap cincin putih
    'temu gelang' berlipat radial (rusuk) dengan jendela atap gelap, rangka baja abu-abu di bawah atap, fasad luar
    bertingkat (cincin pelat putih + kolom) berpendar ungu, plaza cincin + jalan lingkar.
  - KONSER 360 derajat: lantai lapangan ditutup putih, blok kursi merah muda, panggung bundar di tengah + catwalk ke
    dua panggung kecil, 4 menara truss, kotak 4 layar LED menggantung, rig lampu + sorot (beam) + laser, 7 penampil
    siluet (generik, tanpa kemiripan wajah), lautan lightstick ungu di tribun (8 sektor untuk ombak cahaya).
  - Kompleks GBK: hutan kota, Istora, parkiran, deret tenda pedagang & merch, titik jemput ojol (jaket hijau polos),
    stan jasa makeup, arus ARMY berbaju ungu/hitam.
  - Kota: menara Sudirman (timur) & SCBD (selatan) dengan jendela menyala, mal + layar 'BORAHAE', hotel 'PENUH',
    gedung DPR berkubah hijau terbelah (barat), Balai Kota + Monas (barat laut), jalan raya + mobil.
Tekstur layar/papan dibaca dari PSB_TEX (dibuat render/bts_assets.py; tidak disimpan di repo).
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
import world_vap as V  # noqa: E402
import world_gta as G  # noqa: E402
import world_jbt as WJ  # noqa: E402
import world_tpg as WT  # noqa: E402

TEX = os.environ.get("PSB_TEX", "")
G.TEX = TEX or G.TEX
G0 = .3
X0, X1, Y0, Y1 = -182.0, 182.0, -162.0, 162.0
N = 168                                   # segmen keliling mangkuk

lp.PAL.update({
    # GBK
    "gb_roof": "#F4F5F3", "gb_roof2": "#E1E4E5", "gb_sky": "#323B47", "gb_under": "#9097A0", "gb_truss": "#C4C9CF",
    "gb_fac": "#EEF0EE", "gb_fac_led": "#7A4FD8", "gb_fac_dk": "#262B33", "gb_seat": "#C8102E", "gb_seat2": "#AC0E28",
    "gb_seat_w": "#F0F0EE", "gb_conc": "#B9B4AA", "gb_conc2": "#A39E95", "gb_band": "#2C3038", "gb_glass": "#3A5470",
    "gb_floor": "#9C9893", "gb_floor2": "#86827C", "gb_chair": "#C33A52", "gb_chair2": "#A82F45", "gb_flood": "#FFFFFF",
    "gb_led": "#9C6BFF", "gb_ledw": "#E8E2FF",
    # panggung
    "st_black": "#121318", "st_top": "#24252D", "st_line": "#D9DBEA", "st_truss": "#61656D", "st_scr": "#0A0B0F",
    "st_head": "#F2F2F8", "beam_w": "#EEF0FF", "beam_p": "#A46BFF", "laser_p": "#C68BFF", "laser_w": "#FFFFFF",
    "pf_blk": "#15151A", "pf_wh": "#F2F2F2", "pf_red": "#C8202C", "pf_skin": "#E3B48F", "pf_hair": "#1A1416",
    # penonton
    "fn_blk": "#1C1C22", "fn_wh": "#ECECEC", "fn_pp": "#6B3FA0", "fn_pp2": "#8A5CC7", "fn_gry": "#6E717A",
    "fn_red": "#B3262F", "ls_stick": "#E9E9F0",
    **{f"ls{k}": "#B4%02XFF" % (0x7A + k) for k in range(8)},
    # kota
    "sy_soil": "#5E4636", "sy_soil2": "#76583F", "sy_edge": "#120E1C", "sy_base": "#1A1026", "sy_pave": "#4A4A4E",
    "sy_road": "#26282D", "sy_line": "#E8E4D8", "sy_walk": "#7C7A75", "sy_park": "#2F5531", "sy_park2": "#386339",
    "sy_path": "#9A958B", "sy_lot": "#34363B", "tree_d": "#2C5A2E", "tree_e": "#3A6E37",
    "tw_g1": "#2C3E55", "tw_g2": "#3A4F6A", "tw_g3": "#243247", "tw_g4": "#4A5C70", "tw_con": "#8E949C",
    "tw_win": "#FFD58A", "tw_winw": "#DCE7FF", "tw_winp": "#B07CFF", "tw_crown": "#9C6BFF", "tw_wall": "#C9C3B7",
    "ml_wall": "#D8D2C6", "ml_band": "#7A4FD8", "ht_wall": "#E3DDD0", "ht_sign": "#FFE7A8",
    "dp_wall": "#E8E4DA", "dp_wall2": "#C9C4B8", "dp_dome": "#2F8F6B", "dp_dome2": "#256F54", "dp_glass": "#3B5068",
    "bk_wall": "#F2EEE4", "bk_roof": "#9A3B2E", "bk_col": "#FFFFFF", "mn_white": "#F3F1EA", "mn_gold": "#F2C14E",
    "is_wall": "#D9D5CC", "is_roof": "#B8BEC6",
    # kompleks
    "tn_white": "#F4F4F2", "tn_pp": "#8A5CC7", "tn_tab": "#7A5A3C", "mc_box": "#6B3FA0", "mc_box2": "#F2F2F2",
    "oj_green": "#2E9E4F", "oj_helm": "#1F7A3B", "mtr_blk": "#1E1F24", "mtr_wh": "#D8DADF", "mk_mirror": "#CFE3F2",
    "mk_bulb": "#FFE6A0", "lamp_post": "#5A5E66", "lamp_glow": "#FFE2A6", "car_r": "#B8262E", "car_w": "#E6E6E6",
    "car_k": "#202226", "car_s": "#9AA0A8", "car_light": "#FFF2CC", "car_tail": "#FF3B3B", "bus_r": "#C62828",
    "bus_b": "#1E3A8A",
})

FAN_KEYS = ("fn_blk", "fn_blk", "fn_wh", "fn_pp", "fn_pp2", "fn_blk", "fn_gry", "fn_red", "fn_wh", "fn_pp")
SKINS = ("skin1", "skin2", "skin3")


def _text(name, body, loc, size, key="gb_roof", em=0.0, rot=(math.pi / 2, 0, 0), depth=.1):
    return WT._text(name, body, loc, size, key, em, rot, depth)


def ell(a, b, t):
    return a * math.cos(t), b * math.sin(t)


def beam(mb, p0, p1, r, key):
    """batang persegi tipis dari p0 ke p1 (rangka baja)."""
    ax = [p1[i] - p0[i] for i in range(3)]
    L = math.sqrt(sum(a * a for a in ax)) or 1e-6
    d = [a / L for a in ax]
    up = (0, 0, 1) if abs(d[2]) < .9 else (1, 0, 0)
    u = (d[1] * up[2] - d[2] * up[1], d[2] * up[0] - d[0] * up[2], d[0] * up[1] - d[1] * up[0])
    lu = math.sqrt(sum(a * a for a in u))
    u = [a / lu * r for a in u]
    v = (d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0])
    vs = []
    for p in (p0, p1):
        for (a, b) in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
            vs.append(tuple(p[i] + a * u[i] + b * v[i] for i in range(3)))
    mb.poly(vs, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], key)


def fan(mb, x, y, z, s, shirt, skin="skin1", hair="hair_blk"):
    """penonton murah: badan kerucut terpancung 5 sisi + kepala kotak + rambut."""
    mb.cyl(x, y, z, z + .52 * s, .18 * s, shirt, n=5, r_top=.13 * s)
    mb.box(x - .11 * s, y - .11 * s, z + .52 * s, x + .11 * s, y + .11 * s, z + .76 * s, skin)
    mb.box(x - .12 * s, y - .12 * s, z + .72 * s, x + .12 * s, y + .12 * s, z + .82 * s, hair)


def lightstick(mb, x, y, z, s, key):
    """lightstick bola (ARMY Bomb generik): gagang tipis + bola oktahedron berpendar."""
    mb.box(x - .025 * s, y - .025 * s, z, x + .025 * s, y + .025 * s, z + .3 * s, "ls_stick")
    r = .11 * s
    c = (x, y, z + .4 * s)
    vs = [(c[0] + r, c[1], c[2]), (c[0] - r, c[1], c[2]), (c[0], c[1] + r, c[2]), (c[0], c[1] - r, c[2]),
          (c[0], c[1], c[2] + r * 1.15), (c[0], c[1], c[2] - r * 1.15)]
    fs = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
    mb.poly(vs, fs, key)


# ================================================================== STADION UTAMA GBK
FA, FB = 25.0, 18.0             # garis dalam tribun (tepi lantai lapangan)
FZ = G0 + .25                   # tinggi lantai lapangan


def _ring(mb, a0, b0, z0, a1, b1, z1, key, n=N, keyf=None):
    for i in range(n):
        t0, t1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        p0, p1 = ell(a0, b0, t0), ell(a0, b0, t1)
        q0, q1 = ell(a1, b1, t0), ell(a1, b1, t1)
        k = keyf(i) if keyf else key
        mb.poly([(p0[0], p0[1], z0), (p1[0], p1[1], z0), (q1[0], q1[1], z1), (q0[0], q0[1], z1)], [(0, 1, 2, 3)], k)


def _wall(mb, a, b, z0, z1, key, n=N):
    for i in range(n):
        t0, t1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        p0, p1 = ell(a, b, t0), ell(a, b, t1)
        mb.poly([(p0[0], p0[1], z0), (p1[0], p1[1], z0), (p1[0], p1[1], z1), (p0[0], p0[1], z1)], [(0, 1, 2, 3)], key)


def gbk(crowd=True, concert=True, seed=4):
    """Stadion Utama GBK di pusat (0,0). Return dict tinggi/ukuran + objek penting."""
    rnd = random.Random(seed)
    out = {"fans": [], "ls": [], "ls_mats": []}
    bowl = W.MB("gbk_bowl")
    # ---- lantai lapangan (tertutup alas putih saat konser) + lintasan tepi
    fl = [(*ell(FA, FB, 2 * math.pi * i / N), FZ) for i in range(N)]
    bowl.poly(fl, [list(range(N))], "gb_floor" if concert else "gb_track")
    if concert:
        for k in range(-5, 6):                                    # sambungan papan alas
            bowl.box(k * 4.2 - .04, -FB, FZ, k * 4.2 + .04, FB, FZ + .012, "gb_floor2")
    # ---- tribun bawah (13 trap) + selasar + tribun atas (17 trap)
    tiers = []
    a, b, z = FA, FB, FZ
    _wall(bowl, a, b, z, z + 1.3, "gb_band")
    z += 1.3

    def seat_key(i, k, upper):
        sec = i % 14
        if sec == 0:
            return "gb_conc"                                       # tangga lorong
        if upper:
            if (k + i // 7) % 9 == 0 or (i // 14) % 6 == 3 and k > 9:
                return "gb_seat_w"
        else:
            if (i // 14) % 4 == 1 and k % 4 == 3:
                return "gb_seat_w"
        return "gb_seat" if (i // 14 + k) % 2 else "gb_seat2"

    for k in range(13):
        dr, dz = .8, .44
        _wall(bowl, a, b, z, z + dz, "gb_band")
        _ring(bowl, a, b, z + dz, a + dr, b + dr, z + dz, None, keyf=lambda i, k=k: seat_key(i, k, False))
        tiers.append((a + dr * .45, b + dr * .45, z + dz, False))
        a, b, z = a + dr, b + dr, z + dz
    low_a, low_b, low_z = a, b, z
    _wall(bowl, a, b, z, z + .9, "gb_band")                        # dinding depan selasar
    _ring(bowl, a, b, z + .9, a + 1.6, b + 1.6, z + .9, "gb_conc2")
    a, b, z = a + 1.6, b + 1.6, z + .9
    _wall(bowl, a, b, z, z + 1.6, "gb_glass")                      # deret boks VIP berkaca
    _ring(bowl, a, b, z + 1.6, a + .4, b + .4, z + 1.6, "gb_band")
    a, b, z = a + .4, b + .4, z + 1.6
    for k in range(17):
        dr, dz = .82, .62
        _wall(bowl, a, b, z, z + dz, "gb_band")
        _ring(bowl, a, b, z + dz, a + dr, b + dr, z + dz, None, keyf=lambda i, k=k: seat_key(i, k, True))
        tiers.append((a + dr * .45, b + dr * .45, z + dz, True))
        a, b, z = a + dr, b + dr, z + dz
    top_a, top_b, top_z = a, b, z
    _wall(bowl, a, b, z, z + 1.4, "gb_band")
    _ring(bowl, a, b, z + 1.4, a + .6, b + .6, z + 1.4, "gb_conc2")
    out["bowl"] = bowl.build()
    out.update(low=(low_a, low_b, low_z), top=(top_a, top_b, top_z), tiers=tiers)

    # ---- fasad luar: dinding ungu berpendar + cincin pelat putih + kolom
    fa_, fb_ = top_a + .9, top_b + .9
    zr_o = top_z + 2.6                                              # tepi luar atap
    fac = W.MB("gbk_facade")
    _wall(fac, fa_, fb_, G0, zr_o - .2, "gb_fac_led")
    for zz in (G0 + 3.4, G0 + 7.0, G0 + 10.6, G0 + 14.2, G0 + 17.8):
        if zz > zr_o - .6:
            continue
        _ring(fac, fa_ - .05, fb_ - .05, zz, fa_ + .8, fb_ + .8, zz, "gb_fac")
        _ring(fac, fa_ - .05, fb_ - .05, zz - .45, fa_ + .8, fb_ + .8, zz - .45, "gb_fac")
        _wall(fac, fa_ + .8, fb_ + .8, zz - .45, zz, "gb_fac")
    for i in range(0, N, 2):                                        # kolom vertikal
        t = 2 * math.pi * i / N
        c0, c1 = ell(fa_ + .1, fb_ + .1, t), ell(fa_ + .75, fb_ + .75, t)
        tn = (-math.sin(t) * fa_, math.cos(t) * fb_)
        ln = math.hypot(*tn)
        tx, ty = tn[0] / ln * .2, tn[1] / ln * .2
        fac.poly([(c0[0] - tx, c0[1] - ty, G0), (c0[0] + tx, c0[1] + ty, G0), (c1[0] + tx, c1[1] + ty, G0),
                  (c1[0] - tx, c1[1] - ty, G0), (c0[0] - tx, c0[1] - ty, zr_o), (c0[0] + tx, c0[1] + ty, zr_o),
                  (c1[0] + tx, c1[1] + ty, zr_o), (c1[0] - tx, c1[1] - ty, zr_o)],
                 [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], "gb_fac")
    for k in range(4):                                              # 4 gerbang utama (sumbu)
        t = k * math.pi / 2
        gx, gy = ell(fa_ + 1.0, fb_ + 1.0, t)
        nx, ny = math.cos(t), math.sin(t)
        w = 4.0
        px, py = -ny * w, nx * w
        fac.poly([(gx - px, gy - py, G0), (gx + px, gy + py, G0), (gx + px + nx * 3, gy + py + ny * 3, G0),
                  (gx - px + nx * 3, gy - py + ny * 3, G0), (gx - px, gy - py, G0 + 3.0), (gx + px, gy + py, G0 + 3.0),
                  (gx + px + nx * 3, gy + py + ny * 3, G0 + .4), (gx - px + nx * 3, gy - py + ny * 3, G0 + .4)],
                 [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], "gb_conc")
    fo = fac.build()
    V.glow(fo, {"gb_fac_led": 1.6, "gb_fac": .06})
    out["facade"] = fo
    out["fac_ab"] = (fa_, fb_)

    # ---- atap cincin berlipat (temu gelang)
    a_in, b_in = low_a + 5.5, low_b + 5.0
    a_o, b_o = fa_ + 3.2, fb_ + 3.2
    z_in = top_z + 6.2
    M = 240
    roof = W.MB("gbk_roof")
    under = W.MB("gbk_under")
    R3 = (0.0, .5, 1.0)

    def rp(i, r, ridge):
        t = 2 * math.pi * i / M
        aa = a_in + (a_o - a_in) * r
        bb = b_in + (b_o - b_in) * r
        x, y = ell(aa, bb, t)
        zz = z_in + (zr_o - z_in) * (r ** 1.35)
        if ridge:
            zz += .25 + .95 * r
        return (x, y, zz)

    for i in range(M):
        ridge0, ridge1 = i % 2 == 0, (i + 1) % 2 == 0
        for j in range(2):
            r0, r1 = R3[j], R3[j + 1]
            ps = [rp(i, r0, ridge0), rp(i + 1, r0, ridge1), rp(i + 1, r1, ridge1), rp(i, r1, ridge0)]
            roof.poly(ps, [(0, 1, 2, 3)], "gb_roof" if i % 2 else "gb_roof2")
            us = [rp(i, r0, False), rp(i + 1, r0, False), rp(i + 1, r1, False), rp(i, r1, False)]
            us = [(p[0], p[1], p[2] - .5) for p in us]
            under.poly([us[3], us[2], us[1], us[0]], [(0, 1, 2, 3)], "gb_under")
        if i % 4 == 1:                                              # jendela atap gelap (lembah lipatan)
            for (r0, r1) in ((.58, .74),):
                pa, pb = rp(i, r0, False), rp(i + 1, r0, True)
                pc, pd = rp(i + 1, r1, True), rp(i, r1, False)
                lift = .03
                roof.poly([(pa[0], pa[1], pa[2] + lift + .02), (pb[0], pb[1], pb[2] + lift), (pc[0], pc[1], pc[2] + lift),
                           (pd[0], pd[1], pd[2] + lift + .02)], [(0, 1, 2, 3)], "gb_sky")
        # list tepi dalam & tepi luar
        p0, p1 = rp(i, 0, i % 2 == 0), rp(i + 1, 0, (i + 1) % 2 == 0)
        roof.poly([p0, p1, (p1[0], p1[1], p1[2] - .9), (p0[0], p0[1], p0[2] - .9)], [(0, 1, 2, 3)], "gb_roof")
        q0, q1 = rp(i, 1, i % 2 == 0), rp(i + 1, 1, (i + 1) % 2 == 0)
        roof.poly([q1, q0, (q0[0], q0[1], q0[2] - .7), (q1[0], q1[1], q1[2] - .7)], [(0, 1, 2, 3)], "gb_roof2")
    ro = roof.build()
    V.glow(ro, {"gb_roof": .1, "gb_roof2": .08})
    uo = under.build()
    out["roof"], out["under"] = ro, uo
    out["roof_geom"] = dict(a_in=a_in, b_in=b_in, a_o=a_o, b_o=b_o, z_in=z_in, z_o=zr_o)
    # rangka baja di bawah atap: rusuk radial + cincin + lampu sorot di bibir dalam
    tr = W.MB("gbk_truss")
    fl_ = W.MB("gbk_flood")
    for i in range(0, M, 6):
        t = 2 * math.pi * i / M
        pts_top, pts_bot = [], []
        for r in (0.0, .2, .4, .6, .8, 1.0):
            aa, bb = a_in + (a_o - a_in) * r, b_in + (b_o - b_in) * r
            x, y = ell(aa, bb, t)
            zt = z_in + (zr_o - z_in) * (r ** 1.35) - .7
            zb = zt - 2.4 * (1 - r) - .2
            pts_top.append((x, y, zt))
            pts_bot.append((x, y, zb))
        for k in range(5):
            beam(tr, pts_top[k], pts_top[k + 1], .09, "gb_truss")
            beam(tr, pts_bot[k], pts_bot[k + 1], .09, "gb_truss")
            beam(tr, pts_top[k], pts_bot[k + 1], .05, "gb_truss")
        for k in range(6):
            beam(tr, pts_top[k], pts_bot[k], .05, "gb_truss")
    for r in (.2, .5, .8):
        aa, bb = a_in + (a_o - a_in) * r, b_in + (b_o - b_in) * r
        zt = z_in + (zr_o - z_in) * (r ** 1.35) - .75
        for i in range(0, M, 3):
            p0, p1 = ell(aa, bb, 2 * math.pi * i / M), ell(aa, bb, 2 * math.pi * (i + 3) / M)
            beam(tr, (p0[0], p0[1], zt), (p1[0], p1[1], zt), .06, "gb_truss")
    for i in range(0, M, 2):
        p0, p1 = ell(a_in + .3, b_in + .3, 2 * math.pi * i / M), ell(a_in + .3, b_in + .3, 2 * math.pi * (i + .6) / M)
        fl_.poly([(p0[0], p0[1], z_in - 1.05), (p1[0], p1[1], z_in - 1.05), (p1[0], p1[1], z_in - .8),
                  (p0[0], p0[1], z_in - .8)], [(0, 1, 2, 3)], "gb_flood")
    out["truss"] = tr.build()
    V.glow(fl_.build(), {"gb_flood": 9.0})
    # pita LED ungu di bawah tepi luar atap
    led = W.MB("gbk_led")
    for i in range(M):
        q0, q1 = ell(a_o - .2, b_o - .2, 2 * math.pi * i / M), ell(a_o - .2, b_o - .2, 2 * math.pi * (i + 1) / M)
        led.poly([(q0[0], q0[1], zr_o - .95), (q1[0], q1[1], zr_o - .95), (q1[0], q1[1], zr_o - .6),
                  (q0[0], q0[1], zr_o - .6)], [(0, 1, 2, 3)], "gb_led")
    V.glow(led.build(), {"gb_led": 6.0})

    # ---- penonton tribun + lightstick (8 sektor untuk ombak cahaya)
    if crowd:
        mbs = [W.MB(f"gbk_fans{g}") for g in range(3)]
        lss = [W.MB(f"gbk_ls{k}") for k in range(8)]
        for (ta, tb, tz, upper) in tiers:
            per = 2 * math.pi * math.sqrt((ta * ta + tb * tb) / 2)
            n = int(per / .62)
            for i in range(n):
                t = 2 * math.pi * (i + rnd.uniform(-.2, .2)) / n
                seg = int(t / (2 * math.pi) * N) % N
                if seg % 14 == 0 or rnd.random() < .04:
                    continue
                x, y = ell(ta, tb, t)
                s = .56 * rnd.uniform(.94, 1.06)
                fan(mbs[rnd.randrange(3)], x, y, tz, s, rnd.choice(FAN_KEYS), rnd.choice(SKINS))
                if rnd.random() < .78:
                    sec = int(((t % (2 * math.pi)) / (2 * math.pi)) * 8) % 8
                    lightstick(lss[sec], x + rnd.uniform(-.1, .1), y + rnd.uniform(-.1, .1), tz + .62 * s, s * 1.15,
                               f"ls{sec}")
        out["fans"] = [m.build() for m in mbs]
        for k, m in enumerate(lss):
            ob = m.build()
            V.glow(ob, {f"ls{k}": 5.0})
            out["ls"].append(ob)
            out["ls_mats"].append(lp.mat(f"ls{k}", emission=5.0))
    # ---- lampu area menerangi mangkuk
    for (x, y, c) in ((-14, -10, (1, .95, .9)), (14, -10, (1, .93, .95)), (-14, 10, (1, .93, .95)), (14, 10, (1, .95, .9))):
        li = bpy.data.lights.new(f"gbk_L{x}{y}", "AREA")
        li.energy, li.size, li.color = 15000, 18.0, c
        lo = bpy.data.objects.new(li.name, li)
        lp._link(lo)
        lo.location = (x, y, z_in + 4)
    out["c"] = (0.0, 0.0, FZ)
    out["z_in"] = z_in
    return out


# ================================================================== PANGGUNG 360 DERAJAT
ST_R = 5.4                      # panggung utama bundar
ST_H = 1.4
BX = 15.6                       # pusat panggung kecil (B-stage) di sumbu x
SCR_Z0, SCR_Z1 = FZ + 11.0, FZ + 16.6
TOWERS = [(-8.6, -6.9), (8.6, -6.9), (8.6, 6.9), (-8.6, 6.9)]


def _truss_tower(mb, x, y, z0, z1, w=.9, key="st_truss"):
    h = w / 2
    cs = [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)]
    for (cx, cy) in cs:
        beam(mb, (cx, cy, z0), (cx, cy, z1), .06, key)
    z = z0
    k = 0
    while z < z1 - .1:
        z2 = min(z1, z + 1.1)
        for j in range(4):
            p, q = cs[j], cs[(j + 1) % 4]
            if k % 2:
                beam(mb, (p[0], p[1], z), (q[0], q[1], z2), .035, key)
            else:
                beam(mb, (q[0], q[1], z), (p[0], p[1], z2), .035, key)
            beam(mb, (p[0], p[1], z2), (q[0], q[1], z2), .035, key)
        z, k = z2, k + 1


def _truss_span(mb, p0, p1, w=.7, key="st_truss"):
    """rangka horizontal (kotak 4 batang + diagonal) dari p0 ke p1."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * w / 2, dx / L * w / 2
    rails = [(nx, ny, 0), (-nx, -ny, 0), (nx, ny, -w), (-nx, -ny, -w)]
    for (ox, oy, oz) in rails:
        beam(mb, (p0[0] + ox, p0[1] + oy, p0[2] + oz), (p1[0] + ox, p1[1] + oy, p1[2] + oz), .05, key)
    n = max(2, int(L / 1.0))
    for k in range(n):
        u0, u1 = k / n, (k + 1) / n
        a = (p0[0] + dx * u0, p0[1] + dy * u0, p0[2])
        b = (p0[0] + dx * u1, p0[1] + dy * u1, p0[2])
        beam(mb, (a[0] + nx, a[1] + ny, a[2]), (b[0] + nx, b[1] + ny, b[2] - w), .03, key)
        beam(mb, (a[0] - nx, a[1] - ny, a[2] - w), (b[0] - nx, b[1] - ny, b[2]), .03, key)


def stage360(screen_img="scr_main", side_img="scr_side", people=True, seed=8):
    """panggung bundar tengah + catwalk + 2 B-stage, 4 menara truss, kotak 4 layar, rig lampu & sorot."""
    rnd = random.Random(seed)
    out = {}
    mb = W.MB("st_body")
    mb.cyl(0, 0, FZ, FZ + ST_H, ST_R, "st_black", n=48)
    mb.cyl(0, 0, FZ + ST_H, FZ + ST_H + .04, ST_R - .05, "st_top", n=48)
    for x in (-1, 1):                                              # catwalk + B-stage
        mb.box(x * (ST_R - .4), -1.1, FZ, x * (BX - 2.0), 1.1, FZ + ST_H - .15, "st_black")
        mb.box(x * (ST_R - .4), -1.05, FZ + ST_H - .15, x * (BX - 2.0), 1.05, FZ + ST_H - .11, "st_top")
        mb.cyl(x * BX, 0, FZ, FZ + ST_H - .15, 2.6, "st_black", n=32)
        mb.cyl(x * BX, 0, FZ + ST_H - .15, FZ + ST_H - .11, 2.55, "st_top", n=32)
    mb.box(-1.1, -(ST_R + 3.4), FZ, 1.1, -(ST_R - .4), FZ + ST_H - .15, "st_black")   # lidah pendek ke selatan/utara
    mb.box(-1.1, ST_R - .4, FZ, 1.1, ST_R + 3.4, FZ + ST_H - .15, "st_black")
    for y in (-1, 1):
        mb.box(-1.05, y * (ST_R - .4), FZ + ST_H - .15, 1.05, y * (ST_R + 3.4), FZ + ST_H - .11, "st_top")
    out["body"] = mb.build()
    # garis cahaya di atas panggung: cincin konsentris + jari-jari (seperti foto rujukan)
    ln = W.MB("st_lines")
    zl = FZ + ST_H + .045
    for r in (1.4, 2.8, 4.2, ST_R - .25):
        for i in range(64):
            t0, t1 = 2 * math.pi * i / 64, 2 * math.pi * (i + 1) / 64
            ln.poly([(r * math.cos(t0), r * math.sin(t0), zl), (r * math.cos(t1), r * math.sin(t1), zl),
                     ((r + .06) * math.cos(t1), (r + .06) * math.sin(t1), zl),
                     ((r + .06) * math.cos(t0), (r + .06) * math.sin(t0), zl)], [(0, 1, 2, 3)], "st_line")
    for k in range(12):
        t = 2 * math.pi * k / 12
        c, s = math.cos(t), math.sin(t)
        ln.poly([(1.4 * c - .03 * s, 1.4 * s + .03 * c, zl), (ST_R * c - .03 * s, ST_R * s + .03 * c, zl),
                 (ST_R * c + .03 * s, ST_R * s - .03 * c, zl), (1.4 * c + .03 * s, 1.4 * s - .03 * c, zl)],
                [(0, 1, 2, 3)], "st_line")
    for x in (-1, 1):
        for sy in (-1, 1):
            ln.box(x * (ST_R - .3), sy * 1.0 - .03, zl - .04, x * (BX - 2.1), sy * 1.0 + .03, zl - .02, "st_line")
    lo = ln.build()
    V.glow(lo, {"st_line": 4.0})
    out["lines"] = lo
    # menara + rig atas
    tm = W.MB("st_towers")
    for (x, y) in TOWERS:
        _truss_tower(tm, x, y, FZ, FZ + 20.5)
        tm.box(x - .8, y - .8, FZ, x + .8, y + .8, FZ + .4, "st_black")
    zr = FZ + 20.5
    for k in range(4):
        _truss_span(tm, (*TOWERS[k], zr), (*TOWERS[(k + 1) % 4], zr))
    _truss_span(tm, (-8.6, 0, zr), (8.6, 0, zr))
    _truss_span(tm, (0, -6.9, zr), (0, 6.9, zr))
    for (x, y) in ((-6, -6.9), (6, -6.9), (-6, 6.9), (6, 6.9), (-8.6, -3), (-8.6, 3), (8.6, -3), (8.6, 3)):
        beam(tm, (x, y, zr - .7), (x, y, SCR_Z1 + .2), .03, "st_truss")
    out["towers"] = tm.build()
    # kotak 4 layar LED
    sb = W.MB("st_scrbox")
    sb.box(-8.1, -6.5, SCR_Z0 - .15, 8.1, 6.5, SCR_Z1 + .15, "st_scr")
    out["scrbox"] = sb.build()
    scr = []
    w_long, w_short, h = 15.8, 12.6, SCR_Z1 - SCR_Z0
    zc = SCR_Z0
    for (loc, rz, w, img) in (((0, -6.52, zc), 0.0, w_long, screen_img), ((0, 6.52, zc), math.pi, w_long, screen_img),
                              ((8.12, 0, zc), math.pi / 2, w_short, side_img), ((-8.12, 0, zc), -math.pi / 2, w_short, side_img)):
        ob = G.img_plane(f"st_scr{len(scr)}", img, h=h, w=w, loc=loc, rot_z=rz, em=1.3)
        scr.append(ob)
    out["screens"] = scr
    # kepala lampu di rig + sorot (beam) yang bisa diayun
    hd = W.MB("st_heads")
    heads = []
    for k in range(4):
        p0, p1 = TOWERS[k], TOWERS[(k + 1) % 4]
        for j in range(5):
            u = (j + .5) / 5
            heads.append((p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u, zr - .9))
    for (x, y, z) in heads:
        hd.box(x - .22, y - .22, z - .1, x + .22, y + .22, z + .3, "st_black")
        hd.sphere(x, y, z - .16, .16, "st_head")
    V.glow(hd.build(), {"st_head": 6.0})
    out["heads"] = heads
    out["beams"] = []
    for k, (x, y, z) in enumerate(heads):
        key = "beam_p" if k % 2 else "beam_w"
        bm = W.MB(f"st_beam{k}")
        bm.cyl(0, 0, -26.0, -.1, 2.1, key, n=14, r_top=.14)
        ob = bm.build((x, y, z - .2))
        ob.data.materials[0] = V.glow_glass(key, 1.5, .12)
        ob.visible_shadow = False
        out["beams"].append(ob)
    # penampil (7 siluet generik) di panggung tengah
    out["perf"] = []
    if people:
        cols = ("pf_blk", "pf_wh", "pf_blk", "pf_red", "pf_blk", "pf_wh", "pf_blk")
        for k in range(7):
            t = 2 * math.pi * k / 7 + .2
            r = 2.2 if k % 2 else 3.0
            x, y = r * math.cos(t), r * math.sin(t)
            pm = W.MB(f"st_pf{k}")
            s = .95
            pm.cyl(-.11 * s, 0, 0, .78 * s, .1 * s, "pf_blk", n=6, r_top=.09 * s)
            pm.cyl(.11 * s, 0, 0, .78 * s, .1 * s, "pf_blk", n=6, r_top=.09 * s)
            pm.cyl(0, 0, .78 * s, 1.45 * s, .26 * s, cols[k], n=8, r_top=.3 * s)
            pm.cyl(-.36 * s, 0, .85 * s, 1.4 * s, .07 * s, cols[k], n=6)
            pm.cyl(.36 * s, 0, .85 * s, 1.4 * s, .07 * s, cols[k], n=6)
            pm.sphere(0, 0, 1.68 * s, .19 * s, "pf_skin")
            pm.sphere(0, .03, 1.78 * s, .19 * s, "pf_hair", sz=.13 * s)
            ob = pm.build((x, y, FZ + ST_H + .05), rot_z=t + math.pi / 2)
            out["perf"].append(ob)
    # lampu spot nyata untuk panggung
    for k, c in enumerate(((1, .95, 1), (.75, .55, 1), (1, 1, 1))):
        li = bpy.data.lights.new(f"st_spot{k}", "SPOT")
        li.energy, li.spot_size, li.color = 2600, math.radians(34), c
        lo_ = bpy.data.objects.new(li.name, li)
        lp._link(lo_)
        t = 2 * math.pi * k / 3
        lo_.location = (6 * math.cos(t), 6 * math.sin(t), FZ + 19)
        d = (-lo_.location.x, -lo_.location.y, FZ - lo_.location.z)
        lo_.rotation_euler = (math.atan2(math.hypot(d[0], d[1]), -d[2]), 0, math.atan2(d[1], d[0]) + math.pi / 2)
    out["c"] = (0, 0, FZ + ST_H)
    return out


def lasers(name, n=10, seed=3, z0=FZ + ST_H, length=46.0):
    """laser tipis dari tepi panggung menyebar ke tribun (objek per laser, pivot di pangkal)."""
    rnd = random.Random(seed)
    obs = []
    for k in range(n):
        t = 2 * math.pi * k / n
        key = "laser_p" if k % 3 else "laser_w"
        mb = W.MB(f"{name}{k}")
        mb.cyl(0, 0, 0, length, .035, key, n=6)
        ob = mb.build((ST_R * .9 * math.cos(t), ST_R * .9 * math.sin(t), z0 + .1))
        V.glow(ob, {key: 9.0})
        ob.rotation_euler = (math.radians(62 + rnd.uniform(-6, 6)), 0, t - math.pi / 2)
        ob.visible_shadow = False
        obs.append(ob)
    return obs


def floor_seats(seed=11, crowd=True):
    """blok kursi lantai (merah muda) di sekeliling panggung; penonton berdiri + lightstick."""
    rnd = random.Random(seed)
    ch = W.MB("fl_chairs")
    fm = W.MB("fl_fans")
    lm = W.MB("fl_ls")

    def blocked(x, y):
        if math.hypot(x, y) < ST_R + 2.2:
            return True
        if abs(y) < 2.4 and abs(x) < BX + 3.4:
            return True
        if abs(x) < 2.4 and abs(y) < ST_R + 4.6:
            return True
        if math.hypot(abs(x) - BX, y) < 4.0:
            return True
        if any(math.hypot(x - tx, y - ty) < 1.6 for tx, ty in TOWERS):
            return True
        return (x / (FA - 2.4)) ** 2 + (y / (FB - 2.2)) ** 2 > 1
    sx, sy = .58, .7
    for bx in range(-6, 6):
        for by in range(-4, 4):
            x0, y0 = bx * 4.3 + .4, by * 4.4 + .4
            for i in range(6):
                for j in range(5):
                    x, y = x0 + i * sx, y0 + j * sy
                    if blocked(x, y):
                        continue
                    ch.box(x - .22, y - .2, FZ, x + .22, y + .2, FZ + .3, "gb_chair" if (bx + by) % 2 else "gb_chair2")
                    ch.box(x - .22, y + .16, FZ + .3, x + .22, y + .22, FZ + .62, "gb_chair2")
                    if crowd and rnd.random() < .93:
                        s = .58 * rnd.uniform(.94, 1.06)
                        fan(fm, x, y - .32, FZ, s, rnd.choice(FAN_KEYS), rnd.choice(SKINS))
                        if rnd.random() < .8:
                            lightstick(lm, x + .08, y - .36, FZ + .62 * s, s * 1.15, "ls_floor")
    lp.PAL["ls_floor"] = "#B98AFF"
    out = {"chairs": ch.build(), "fans": fm.build() if crowd else None}
    if crowd:
        lo = lm.build()
        V.glow(lo, {"ls_floor": 5.0})
        out["ls"] = lo
    return out


# ================================================================== KOTA SENAYAN
def base_plate():
    g = W.MB("sy_ground")
    g.box(X0, Y0, -3.6, X1, Y1, -.3, "sy_soil")
    for z in (-1.3, -2.5):
        g.box(X0 - .02, Y0 - .02, z - .2, X1 + .02, Y1 + .02, z, "sy_soil2")
    g.box(X0 + .5, Y0 + .5, -4.6, X1 - .5, Y1 - .5, -3.6, "sy_base")
    g.box(X0 - 1.2, Y0 - 1.2, -5.4, X1 + 1.2, Y1 + 1.2, -4.6, "sy_edge")
    g.box(X0, Y0, -.3, X1, Y1, G0 - .03, "sy_pave")
    g.box(-104, -96, G0 - .03, 104, 96, G0 - .01, "sy_park")              # kompleks GBK (taman gelap)
    # jalan raya keliling kompleks
    for (y0, y1) in ((99.0, 111.0), (-111.0, -99.0)):
        g.box(X0, y0, G0 - .02, X1, y1, G0, "sy_road")
        for xx in range(int(X0), int(X1), 7):
            g.box(xx, (y0 + y1) / 2 - .1, G0, xx + 3.5, (y0 + y1) / 2 + .1, G0 + .012, "sy_line")
        for yy in (y0 - 2.2, y1):
            g.box(X0, yy, G0 - .02, X1, yy + 2.2, G0 + .1, "sy_walk")
    for (x0, x1) in ((108.0, 126.0), (-121.0, -109.0)):
        g.box(x0, Y0, G0 - .02, x1, Y1, G0, "sy_road")
        for yy in range(int(Y0), int(Y1), 7):
            for off in ((x1 - x0) * .25, (x1 - x0) * .75) if x1 - x0 > 14 else ((x1 - x0) * .5,):
                g.box(x0 + off - .1, yy, G0, x0 + off + .1, yy + 3.5, G0 + .012, "sy_line")
        if x1 - x0 > 14:
            g.box((x0 + x1) / 2 - .5, Y0, G0, (x0 + x1) / 2 + .5, Y1, G0 + .25, "sy_walk")   # median Sudirman
        for xx in (x0 - 2.2, x1):
            g.box(xx, Y0, G0 - .02, xx + 2.2, Y1, G0 + .1, "sy_walk")
    g.build()
    fl = W.MB("sy_floor")
    fl.box(-1400, -1400, -40.2, 1400, 1400, -40.0, "sy_edge")
    fl.build()


def complex_ground(fa, fb):
    """plaza cincin, jalan lingkar, promenade 4 arah, parkiran."""
    g = W.MB("cx_ground")
    _ring(g, fa - .1, fb - .1, G0 + .01, fa + 9.0, fb + 9.0, G0 + .01, "gb_conc", n=120)
    _ring(g, fa + 9.0, fb + 9.0, G0 + .005, fa + 15.0, fb + 15.0, G0 + .005, "sy_road", n=120)
    for i in range(0, 120, 2):
        t0, t1 = 2 * math.pi * i / 120, 2 * math.pi * (i + .9) / 120
        p0, p1 = ell(fa + 12, fb + 12, t0), ell(fa + 12, fb + 12, t1)
        g.poly([(p0[0], p0[1], G0 + .02), (p1[0], p1[1], G0 + .02), (p1[0] * 1.004, p1[1] * 1.004, G0 + .02),
                (p0[0] * 1.004, p0[1] * 1.004, G0 + .02)], [(0, 1, 2, 3)], "sy_line")
    g.box(-4, fb + 14, G0 - .005, 4, 99, G0 + .02, "sy_path")              # promenade utara-selatan
    g.box(-4, -99, G0 - .005, 4, -fb - 14, G0 + .02, "sy_path")
    g.box(fa + 14, -4, G0 - .005, 108, 4, G0 + .02, "sy_path")
    g.box(-109, -4, G0 - .005, -fa - 14, 4, G0 + .02, "sy_path")
    for (x0, y0, x1, y1) in ((-98, -92, -64, -66), (64, -92, 98, -66)):     # parkiran
        g.box(x0, y0, G0 - .005, x1, y1, G0 + .02, "sy_lot")
        for xx in range(int(x0) + 2, int(x1), 3):
            g.box(xx, y0 + 1, G0 + .02, xx + .12, y0 + 6, G0 + .03, "sy_line")
            g.box(xx, y1 - 6, G0 + .02, xx + .12, y1 - 1, G0 + .03, "sy_line")
    g.build()


def trees(fa, fb, keep, seed=9, n=900):
    rnd = random.Random(seed)
    tm = W.MB("cx_trees")
    for k in range(n):
        x, y = rnd.uniform(-102, 102), rnd.uniform(-94, 94)
        if (x / (fa + 17)) ** 2 + (y / (fb + 17)) ** 2 < 1:
            continue
        if abs(x) < 7 or abs(y) < 7:
            continue
        if any(a0 - 2 < x < a1 + 2 and b0 - 2 < y < b1 + 2 for a0, b0, a1, b1 in keep):
            continue
        s = rnd.uniform(.9, 1.5)
        tm.box(x - .18 * s, y - .18 * s, G0, x + .18 * s, y + .18 * s, G0 + 1.6 * s, "trunk")
        tm.sphere(x, y, G0 + 2.7 * s, 1.5 * s, rnd.choice(("tree_d", "tree_e")), sz=1.5 * s)
    return tm.build()


def istora(c=(66.0, 64.0)):
    """Istora Senayan (ilustrasi): aula persegi panjang, atap lengkung abu-abu, teks ISTORA."""
    cx, cy = c
    mb = W.MB("cx_istora")
    mb.box(cx - 15, cy - 11, G0, cx + 15, cy + 11, G0 + 7, "is_wall")
    prof = [(cx - 16, G0 + 7), (cx - 12, G0 + 10.5), (cx - 4, G0 + 12.2), (cx + 4, G0 + 12.2), (cx + 12, G0 + 10.5),
            (cx + 16, G0 + 7)]
    mb.prism_y(prof, cy - 12, cy + 12, "is_roof")
    for x in range(-13, 14, 2):
        mb.box(cx + x - .3, cy - 11.06, G0 + 1, cx + x + .3, cy - 11, G0 + 6, "tw_win")
    ob = mb.build()
    V.glow(ob, {"tw_win": 1.2})
    _text("cx_istora_tx", "ISTORA", (cx, cy - 11.1, G0 + 7.4), 1.6, "gb_roof", .6, depth=.06)
    return ob


def tower(mb, x, y, w, d, h, rnd, glass=None, purple=False):
    """menara kaca + pita jendela menyala per lantai (sebagian padam), mahkota bisa berpendar ungu."""
    glass = glass or rnd.choice(("tw_g1", "tw_g2", "tw_g3", "tw_g4"))
    mb.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + h, glass)
    z = 3.0
    while z < h - 1.5:
        for (side, a0, a1) in (("s", x - w / 2, x + w / 2), ("n", x - w / 2, x + w / 2),
                               ("w", y - d / 2, y + d / 2), ("e", y - d / 2, y + d / 2)):
            u = a0
            while u < a1 - .8:
                seg = rnd.uniform(1.5, 4.0)
                u1 = min(a1 - .3, u + seg)
                if rnd.random() < .62:
                    key = "tw_win" if rnd.random() < .7 else "tw_winw"
                    if side == "s":
                        mb.box(u, y - d / 2 - .05, G0 + z, u1, y - d / 2, G0 + z + .9, key)
                    elif side == "n":
                        mb.box(u, y + d / 2, G0 + z, u1, y + d / 2 + .05, G0 + z + .9, key)
                    elif side == "w":
                        mb.box(x - w / 2 - .05, u, G0 + z, x - w / 2, u1, G0 + z + .9, key)
                    else:
                        mb.box(x + w / 2, u, G0 + z, x + w / 2 + .05, u1, G0 + z + .9, key)
                u = u1 + rnd.uniform(.2, 1.2)
        z += 2.6
    mb.box(x - w / 2 + .8, y - d / 2 + .8, G0 + h, x + w / 2 - .8, y + d / 2 - .8, G0 + h + 1.8, "tw_con")
    if purple:
        mb.box(x - w / 2 - .06, y - d / 2 - .06, G0 + h - 3.2, x + w / 2 + .06, y + d / 2 + .06, G0 + h - .2,
               "tw_crown")


def towers(seed=21):
    """menara Sudirman (timur jalan), SCBD (selatan), deret gedung barat/utara."""
    rnd = random.Random(seed)
    mb = W.MB("sy_towers")
    spots = []
    for y in range(-150, 156, 15):                                  # Sudirman timur
        for x in (138.0, 160.0):
            spots.append((x + rnd.uniform(-2, 2), y + rnd.uniform(-2, 2), rnd.uniform(9, 13), rnd.uniform(9, 12),
                          rnd.uniform(44, 96)))
    for x in range(10, 104, 15):                                    # SCBD selatan
        for y in (-124.0, -146.0):
            spots.append((x + rnd.uniform(-2, 2), y + rnd.uniform(-2, 2), rnd.uniform(9, 12), rnd.uniform(9, 12),
                          rnd.uniform(36, 84)))
    for x in range(-176, 6, 16):                                    # selatan barat: menengah
        for y in (-124.0, -146.0):
            spots.append((x + rnd.uniform(-2, 2), y + rnd.uniform(-2, 2), rnd.uniform(9, 12), rnd.uniform(8, 11),
                          rnd.uniform(14, 34)))
    for y in (-96, -80, -64):                                       # barat daya (sekitar DPR)
        for x in (-140.0, -162.0):
            spots.append((x, y, rnd.uniform(9, 12), rnd.uniform(9, 12), rnd.uniform(16, 30)))
    tall = sorted(range(len(spots)), key=lambda i: -spots[i][4])[:8]
    for i, (x, y, w, d, h) in enumerate(spots):
        tower(mb, x, y, w, d, h, rnd, purple=i in tall or rnd.random() < .12)
    ob = mb.build()
    V.glow(ob, {"tw_win": 1.6, "tw_winw": 1.3, "tw_crown": 5.0})
    return {"obj": ob, "spots": spots}


def north_row(seed=23):
    """utara: mal (layar BORAHAE), hotel bertanda HOTEL, apartemen; barat laut: Balai Kota + Monas."""
    rnd = random.Random(seed)
    mb = W.MB("sy_north")
    out = {}
    # mal 1 (tengah) + layar LED
    mb.box(-30, 116, G0, 30, 146, G0 + 11, "ml_wall")
    mb.box(-30.3, 115.7, G0 + 11, 30.3, 146.3, G0 + 11.8, "tw_con")
    for z in (3.6, 7.4):
        mb.box(-30.05, 115.9, G0 + z, 30.05, 116, G0 + z + .45, "ml_band")
    mb.box(-26, 115.9, G0 + .3, 26, 116, G0 + 3.2, "tw_winw")
    led = G.img_plane("sy_mall_led", "bb_borahae", w=34, loc=(0, 115.6, G0 + 3.9), em=2.2)
    out["mall_led"] = led
    # mal 2 + menara
    mb.box(40, 118, G0, 76, 146, G0 + 14, "ml_wall")
    for z in (4.0, 9.0):
        mb.box(40, 117.9, G0 + z, 76, 118, G0 + z + .5, "ml_band")
    tower(mb, 66, 134, 12, 12, 46, rnd, purple=True)
    # hotel kiri & kanan (tanda HOTEL menyala)
    for (hx, hy, hh) in ((-62.0, 128.0, 52.0), (92.0, 128.0, 58.0)):
        mb.box(hx - 8, hy - 7, G0, hx + 8, hy + 7, G0 + hh, "ht_wall")
        for z in range(3, int(hh) - 2, 3):
            for xx in range(-7, 7, 2):
                if rnd.random() < .85:
                    mb.box(hx + xx + .3, hy - 7.06, G0 + z, hx + xx + 1.5, hy - 7, G0 + z + 1.6, "tw_win")
        mb.box(hx - 8.4, hy - 7.4, G0, hx + 8.4, hy - 6.8, G0 + 3.4, "tw_con")
        out.setdefault("hotels", []).append((hx, hy - 7.2, G0 + hh))
    for x in range(-100, -72, 14):                                  # apartemen
        tower(mb, x, 132, 10, 12, rnd.uniform(26, 40), rnd)
    ob = mb.build()
    V.glow(ob, {"tw_win": 1.6, "tw_winw": 1.4, "ml_band": 3.0, "tw_crown": 5.0})
    for k, (hx, hy, hz) in enumerate(out["hotels"]):
        _text(f"sy_hotel_tx{k}", "HOTEL", (hx, hy - .05, hz - 3.2), 2.6, "ht_sign", 3.5, depth=.08)
    out["obj"] = ob
    return out


def balai_monas(bc=(-150.0, 128.0), mc=(-126.0, 142.0)):
    """Balai Kota DKI (ilustrasi: gedung kolonial putih berserambi) + Monas (tugu putih + api emas) berpendar."""
    cx, cy = bc
    mb = W.MB("sy_balai")
    mb.box(cx - 16, cy - 12, G0 - .01, cx + 16, cy + 10, G0 + .1, "gb_conc")
    mb.box(cx - 14, cy - 6, G0, cx + 14, cy + 8, G0 + 8, "bk_wall")
    for k in range(6):
        mb.cyl(cx - 6.25 + k * 2.5, cy - 7.6, G0 + .1, G0 + 6.6, .35, "bk_col", n=10)
    mb.box(cx - 7.5, cy - 8.4, G0 + 6.6, cx + 7.5, cy - 6, G0 + 7.4, "bk_col")
    mb.prism_y([(cx - 7.8, G0 + 7.4), (cx + 7.8, G0 + 7.4), (cx, G0 + 9.6)], cy - 8.5, cy - 6, "bk_roof")
    mb.box(cx - 14.3, cy - 6.3, G0 + 8, cx + 14.3, cy + 8.3, G0 + 8.6, "bk_roof")
    for z in (1.6, 4.8):
        for x in range(-12, 13, 3):
            mb.box(cx + x - .6, cy - 6.06, G0 + z, cx + x + .6, cy - 6, G0 + z + 2, "tw_win")
    mx, my = mc
    mb.box(mx - 7, my - 7, G0, mx + 7, my + 7, G0 + 1.6, "mn_white")
    mb.box(mx - 4, my - 4, G0 + 1.6, mx + 4, my + 4, G0 + 3.4, "mn_white")
    mb.cyl(mx, my, G0 + 3.4, G0 + 34, 1.2, "mn_white", n=4, r_top=.9)
    mb.box(mx - 1.6, my - 1.6, G0 + 34, mx + 1.6, my + 1.6, G0 + 35, "mn_white")
    mb.cyl(mx, my, G0 + 35, G0 + 36.5, .6, "mn_gold", n=8, r_top=.3)
    mb.sphere(mx, my, G0 + 37.4, 1.0, "mn_gold", sz=1.5)
    ob = mb.build()
    V.glow(ob, {"tw_win": 1.4, "mn_gold": 3.5, "mn_white": .35, "bk_col": .1})
    _text("sy_balai_tx", "BALAI KOTA", (cx, cy - 8.55, G0 + 7.0), .62, "gb_fac", .4, depth=.04)
    up = V.area("sy_monas_up", (mx, my - 14, G0 + 4), (mx, my, G0 + 22), 4000.0, 6.0, (.72, .5, 1.0))
    return {"obj": ob, "face": (cx, cy - 8, G0 + 5), "top": (cx, cy, G0 + 12), "monas": (mx, my, G0 + 20), "light": up}


def dpr(c=(-150.0, 10.0)):
    """gedung DPR (ilustrasi): gedung induk lebar + kubah hijau terbelah dua."""
    cx, cy = c
    mb = W.MB("sy_dpr")
    mb.box(cx - 24, cy - 30, G0 - .01, cx + 24, cy + 30, G0 + .08, "gb_conc")
    mb.box(cx - 10, cy - 22, G0, cx + 10, cy + 22, G0 + 7.0, "dp_wall")
    mb.box(cx - 10.3, cy - 22.3, G0 + 7, cx + 10.3, cy + 22.3, G0 + 7.8, "dp_wall2")
    for z in (1.2, 4.0):
        mb.box(cx + 10, cy - 20, G0 + z, cx + 10.06, cy + 20, G0 + z + 2.0, "dp_glass")
    dz = G0 + 7.8
    R, ne, na = 11.0, 9, 14
    for sy in (-1, 1):
        vs, fs = [], []
        for i in range(ne + 1):
            el = math.radians(90 * i / ne)
            for j in range(na + 1):
                ph = math.radians(-90 + 180 * j / na)
                vs.append((cx + R * math.cos(el) * math.sin(ph), cy + sy * (.8 + R * math.cos(el) * math.cos(ph)),
                           dz + .78 * R * math.sin(el)))
        for i in range(ne):
            for j in range(na):
                a_, b_ = i * (na + 1) + j, (i + 1) * (na + 1) + j
                fs.append((a_, a_ + 1, b_ + 1, b_) if sy < 0 else (a_, b_, b_ + 1, a_ + 1))
        mb.poly(vs, fs, "dp_dome")
    ob = mb.build()
    V.glow(ob, {"dp_dome": .25})
    _text("sy_dpr_tx", "DPR", (cx + 10.1, cy, G0 + 7.25), 1.2, "gb_fac", .5, rot=(math.pi / 2, 0, math.pi / 2),
          depth=.05)
    return ob


def lamps(fa, fb, seed=5):
    mb = W.MB("cx_lamps")
    gl = W.MB("cx_lampg")
    for i in range(36):
        t = 2 * math.pi * i / 36
        x, y = ell(fa + 8.4, fb + 8.4, t)
        mb.cyl(x, y, G0, G0 + 4.2, .1, "lamp_post", n=6)
        gl.sphere(x, y, G0 + 4.3, .3, "lamp_glow")
    for y in list(range(-92, -50, 8)) + list(range(50, 96, 8)):
        for x in (-5.2, 5.2):
            mb.cyl(x, y, G0, G0 + 4.0, .1, "lamp_post", n=6)
            gl.sphere(x, y, G0 + 4.1, .28, "lamp_glow")
    mb.build()
    V.glow(gl.build(), {"lamp_glow": 8.0})


def tent(mb, x, y, w=3.0, d=3.0, h=2.4, key="tn_white", rot=0.0):
    hw, hd = w / 2, d / 2
    for (px, py) in ((-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd)):
        mb.cyl(x + px, y + py, G0, G0 + h, .05, "lamp_post", n=5)
    mb.poly([(x - hw, y - hd, G0 + h), (x + hw, y - hd, G0 + h), (x + hw, y + hd, G0 + h), (x - hw, y + hd, G0 + h),
             (x, y, G0 + h + 1.1)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], key)
    mb.box(x - hw + .1, y - hd - .02, G0 + h - .4, x + hw - .1, y - hd + .02, G0 + h, key)


def vendors(n_frames, people=True, seed=12):
    """deret tenda pedagang (makanan, merch ungu) di promenade utara & barat; stan makeup; titik ojol."""
    rnd = random.Random(seed)
    mb = W.MB("cx_vendors")
    goods = W.MB("cx_goods")
    ppl = W.MB("cx_vppl")
    out = {"tents": [], "makeup": None, "ojol": None}
    for k, y in enumerate(range(64, 96, 5)):                        # promenade utara, dua sisi
        for sx in (-1, 1):
            x = sx * 8.2
            key = "tn_pp" if (k + (sx > 0)) % 3 == 0 else "tn_white"
            tent(mb, x, y, 3.4, 3.2, 2.4, key)
            mb.box(x - 1.4, y - 1.5, G0, x + 1.4, y - .9, G0 + .9, "tn_tab")
            for j in range(5):
                goods.box(x - 1.2 + j * .5, y - 1.45, G0 + .9, x - .85 + j * .5, y - .95, G0 + 1.2,
                          rnd.choice(("mc_box", "mc_box2", "fn_pp2", "fn_red")))
            if people:
                fan(ppl, x, y + .2, G0, 1.0, rnd.choice(("fn_blk", "fn_wh", "fn_gry")), rnd.choice(SKINS))
                for q in range(rnd.randint(1, 3)):
                    fan(ppl, x + rnd.uniform(-1.4, 1.4), y - 2.6 - q * .7, G0, 1.0, rnd.choice(FAN_KEYS), rnd.choice(SKINS))
            out["tents"].append((x, y, G0 + 2))
    for k, x in enumerate(range(-96, -64, 5)):                      # promenade barat
        for sy in (-1, 1):
            y = sy * 8.2
            tent(mb, x, y, 3.2, 3.4, 2.4, "tn_white" if k % 2 else "tn_pp")
            mb.box(x - 1.5, y - .3 * sy - .3, G0, x + 1.5, y - .3 * sy + .3, G0 + .9, "tn_tab")
            if people:
                fan(ppl, x, y + .9 * sy, G0, 1.0, "fn_gry", rnd.choice(SKINS))
    # stan JASA MAKEUP (barat laut plaza utara)
    mx, my = -22.0, 74.0
    tent(mb, mx, my, 7.0, 4.4, 2.8, "tn_white")
    for j in range(3):
        x = mx - 2.2 + j * 2.2
        mb.box(x - .7, my + 1.2, G0, x + .7, my + 1.8, G0 + .9, "tn_tab")
        mb.box(x - .55, my + 1.7, G0 + .9, x + .55, my + 1.78, G0 + 2.0, "mk_mirror")
        for b in range(5):
            goods.sphere(x - .55 + b * .275, my + 1.66, G0 + 2.05, .06, "mk_bulb")
        mb.box(x - .3, my + .1, G0, x + .3, my + .7, G0 + .55, "mtr_blk")
        if people:
            fan(ppl, x, my + .4, G0 + .25, 1.0, rnd.choice(("fn_pp", "fn_wh")), rnd.choice(SKINS))
            fan(ppl, x + .6, my - .3, G0, 1.0, "fn_blk", rnd.choice(SKINS))
    out["makeup"] = (mx, my - 2.2, G0 + 2.4)
    # titik jemput OJOL (timur laut): motor + pengemudi jaket hijau polos
    ox, oy = 24.0, 80.0
    mb.box(ox - 12, oy - 6, G0 - .005, ox + 12, oy + 6, G0 + .03, "sy_lot")
    for i in range(8):
        for j in range(4):
            x, y = ox - 10.5 + i * 3.0, oy - 4.5 + j * 3.0
            mb.box(x - .75, y - .18, G0 + .35, x + .75, y + .18, G0 + .7, "mtr_blk")
            mb.box(x - .3, y - .2, G0 + .7, x + .5, y + .2, G0 + .9, "mtr_wh")
            for wx in (-.6, .6):
                mb.cyl(x + wx, y - .12, G0, G0 + .02, .32, "car_k", n=10)
            if people and rnd.random() < .85:
                fan(ppl, x, y, G0 + .7, 1.0, "oj_green", rnd.choice(SKINS), "oj_helm")
    out["ojol"] = (ox, oy, G0 + 1.5)
    V.glow(goods.build(), {"mk_bulb": 5.0, "mc_box": .3})
    out["obj"] = mb.build()
    if people:
        ppl.build()
    return out


def army_stream(n_frames, seed=6, n=420):
    """arus ARMY (baju ungu/hitam/putih) di promenade & plaza menuju gerbang (2 grup bergerak)."""
    rnd = random.Random(seed)
    out = []
    for g in range(2):
        mb = W.MB(f"cx_army{g}")
        for k in range(n // 2):
            lane = rnd.choice(("n", "s", "e", "w", "n", "w"))
            if lane == "n":
                x, y = rnd.uniform(-3.4, 3.4), rnd.uniform(56, 96)
            elif lane == "s":
                x, y = rnd.uniform(-3.4, 3.4), rnd.uniform(-96, -56)
            elif lane == "e":
                x, y = rnd.uniform(60, 104), rnd.uniform(-3.4, 3.4)
            else:
                x, y = rnd.uniform(-104, -60), rnd.uniform(-3.4, 3.4)
            fan(mb, x, y, G0, rnd.uniform(.95, 1.05), rnd.choice(FAN_KEYS), rnd.choice(SKINS))
        ob = mb.build()
        out.append(ob)
    from scenes_nkh import anim
    anim(out[0], "location", 1, max(2, n_frames), (0, 0, 0), (0, -3.0, 0), "lin")
    anim(out[1], "location", 1, max(2, n_frames), (0, 0, 0), (-2.6, 0, 0), "lin")
    return out


def car(mb, x, y, rot, key):
    c, s = math.cos(rot), math.sin(rot)

    def bx(x0, y0, z0, x1, y1, z1, k):
        pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        vs = [(x + px * c - py * s, y + px * s + py * c, G0 + z0) for px, py in pts]
        vs += [(x + px * c - py * s, y + px * s + py * c, G0 + z1) for px, py in pts]
        mb.poly(vs, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], k)
    bx(-1.9, -.85, .25, 1.9, .85, 1.0, key)
    bx(-1.1, -.8, 1.0, 1.0, .8, 1.6, "car_s")
    bx(1.9, -.7, .5, 1.95, -.3, .75, "car_light")
    bx(1.9, .3, .5, 1.95, .7, .75, "car_light")
    bx(-1.95, -.7, .55, -1.9, -.3, .75, "car_tail")
    bx(-1.95, .3, .55, -1.9, .7, .75, "car_tail")


def traffic(seed=14):
    """mobil padat (malam: lampu depan/belakang menyala) di jalan raya keliling."""
    rnd = random.Random(seed)
    mb = W.MB("sy_cars")
    for (y, rot) in ((101.5, 0.0), (104.5, 0.0), (106.5, math.pi), (109.0, math.pi),
                     (-101.5, math.pi), (-104.5, math.pi), (-106.5, 0.0), (-109.0, 0.0)):
        x = X0 + 4
        while x < X1 - 4:
            if rnd.random() < .7 and not (104 < x < 130) and not (-124 < x < -106):
                car(mb, x, y, rot, rnd.choice(("car_r", "car_w", "car_k", "car_s", "car_w")))
            x += rnd.uniform(5, 9)
    for (x, rot) in ((110.5, math.pi / 2), (113.5, math.pi / 2), (120.5, -math.pi / 2), (123.5, -math.pi / 2),
                     (-111.5, math.pi / 2), (-118.5, -math.pi / 2)):
        y = Y0 + 4
        while y < Y1 - 4:
            if rnd.random() < .72 and not (96 < abs(y) < 114):
                car(mb, x, y, rot, rnd.choice(("car_r", "car_w", "car_k", "car_s")))
            y += rnd.uniform(5, 9)
    ob = mb.build()
    V.glow(ob, {"car_light": 4.0, "car_tail": 3.0})
    return ob


def night(sky="#1C1640", bg="#120C24"):
    V.setup_day_light()
    WJ.night_light(sun_e=.55, sky=sky, sky_str=.5, bg=bg, bg_str=.85)
    w = bpy.data.objects.get("jb_warm")
    if w:
        w.data.energy = 30000.0
        w.data.color = (.8, .62, 1.0)
    WJ.bloom(.75, .55, 1.0)


def city_bts(n_frames, seed=3, people=True, crowd=True, concert=True, stage_imgs=("scr_main", "scr_side")):
    info = {}
    night()
    base_plate()
    st = gbk(crowd=crowd, concert=concert)
    info["gbk"] = st
    fa, fb = st["fac_ab"]
    complex_ground(fa, fb)
    info["istora"] = istora()
    info["vendors"] = vendors(n_frames, people=people)
    keep = [(51, 53, 81, 75), (-98, -92, -64, -66), (64, -92, 98, -66), (-30, 68, 30, 96), (12, 72, 36, 88),
            (-100, -12, -62, 12)]
    info["trees"] = trees(fa, fb, keep)
    lamps(fa, fb)
    info["towers"] = towers()
    info["north"] = north_row()
    info["balai"] = balai_monas()
    info["dpr"] = dpr()
    info["cars"] = traffic()
    info["army"] = army_stream(n_frames) if people else []
    if concert:
        info["stage"] = stage360(*stage_imgs, people=people)
        info["floor"] = floor_seats(crowd=crowd)
    return info
