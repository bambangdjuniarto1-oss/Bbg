"""Dunia video MUN "Manchester United: pendapatan rekor, tapi juru kunci saat Natal" (Bedah Bisnis).
KOTA MANCHESTER diorama luas siang musim dingin (dasar diorama seri: grid jalan + boulevard), wajah Manchester:
  - Selatan : OLD TRAFFORD mirip aslinya: Sir Alex Ferguson Stand 3 tingkat (tulisan MANCHESTER UNITED dari kursi
              putih di tribun bawah, fasia atap putih bertulisan merah), Stretford End & East Stand 2 tingkat, Sir Bobby
              Charlton Stand 1 tingkat; atap kantilever abu dengan rangka pipa putih di atasnya, sudut utara melengkung,
              fasad kaca East Stand berhuruf merah MANCHESTER UNITED + layar mural + megastore + patung Trinity; plaza,
              parkir, rel kereta, arus suporter berbaju merah.
  - Tengah  : high street bata merah (pub, chippy, newsagent), Town Hall gotik bermenara jam + Albert Square dengan
              pasar Natal (kios kayu + pohon Natal), Beetham Tower (kaca, lantai atas menjorok) + Deansgate Square.
  - Timur   : kanal + pabrik tekstil bata (Ancoats) bercerobong tinggi, perahu narrowboat; tram Metrolink kuning.
  - Lainnya : deret rumah teras bata dua lantai beratap slate + cerobong (khas Manchester) memenuhi blok warga.
Logo resmi & foto dibaca dari PSB_TEX (tidak disimpan di repo). Gaya tebal non-neon.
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
import world_ctd as C  # noqa: E402
import world_prk as R  # noqa: E402
import world_vap as V  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_ggm as GG  # noqa: E402
import world_idm as I  # noqa: E402
import world_tpg as WT  # noqa: E402

G0, X0, XE, YS, QUAY_Y, YN = WT.G0, WT.X0, WT.XE, WT.YS, WT.QUAY_Y, WT.YN
TEX = os.environ.get("PSB_TEX", "")
G.TEX = TEX or G.TEX

STAD_C = (-1.0, -150.0)              # pusat lapangan Old Trafford
STAD_S = 1.0
TH_C = (-50.0, 58.0)                 # Town Hall (muka ke selatan, Albert Square di depannya)
SQ_C = (-50.0, 30.0)                 # Albert Square
BEET_C = (62.0, 44.0)                # Beetham Tower
DSQ_C = (30.0, 84.0)                 # Deansgate Square
CANAL_X = (113.0, 121.0)             # kanal (sumbu y) di antara avenue 94..102 dan 152..160
TRAM_Y = -60.0                       # rel tram di median boulevard selatan

lp.PAL.update({
    "mu_red": "#DA291C", "mu_red2": "#A3161B", "mu_black": "#1B1B1D", "mu_gold": "#FBE122", "mu_white": "#F7F7F5",
    "ot_seat": "#C8102E", "ot_seat2": "#B00D27", "ot_aisle": "#8E8F93", "ot_wall": "#9AA0A7", "ot_wall2": "#7C838B",
    "ot_clad": "#B9BEC4", "ot_glass": "#3F5C74", "ot_glass2": "#6F92AE", "ot_roof": "#9DA5AD", "ot_roof2": "#8A9198",
    "ot_under": "#5E656D", "ot_truss": "#F1F3F4", "ot_box": "#1E2530", "ot_conc": "#B7B3AA", "ot_plaza": "#A9A49B",
    "ot_pitch1": "#2E7D32", "ot_pitch2": "#38913C", "ot_line": "#F4F7F4", "ot_ad": "#E3262A", "ot_flood": "#FFFFFF",
    "ot_track": "#5B5F66", "ot_bronze": "#6E5233", "ot_stone": "#CFC8BA",
    "br1": "#9C4A33", "br2": "#8A3E2C", "br3": "#A9573B", "br4": "#7C3A2B", "br5": "#B4664A", "br_dk": "#5E2C22",
    "slate": "#4C525B", "slate2": "#5D646E", "slate3": "#3E434B", "sill": "#EDE8DE", "win_mc": "#2F3A48",
    "door_r": "#A3201E", "door_g": "#1F5A3C", "door_b": "#1F3C6E", "door_k": "#1C1C1E", "door_y": "#D9A521",
    "yard": "#8D8678", "cobble": "#7F7A72", "chim": "#7A3D2E", "pot": "#B5643F",
    "th_stone": "#CDB58C", "th_stone2": "#B89C72", "th_roof": "#4E5862", "th_win": "#2C3644", "th_clock": "#F3EBD8",
    "th_gold": "#D7B04A", "mk_wood": "#8B5A35", "mk_wood2": "#A86F43", "mk_roof": "#3F5B3A", "mk_roof2": "#7B2F2A",
    "xm_tree": "#2E6B3A", "xm_tree2": "#245A30", "xm_light": "#FFD36B", "xm_star": "#FFE27A", "xm_red": "#D8262C",
    "bt_glass": "#6C8AA6", "bt_glass2": "#53708C", "bt_line": "#D9E1E8", "dq_glass": "#3B4652", "dq_glass2": "#56636F",
    "of_glass": "#7E97AE", "of_glass2": "#5F7891", "of_frame": "#E4E7EA",
    "cn_water": "#3E5E6E", "cn_water2": "#4E7182", "cn_edge": "#8C8478", "cn_tow": "#9E9688", "nb_green": "#1F5B3D",
    "nb_red": "#9C2328", "nb_blue": "#1F4573", "nb_cream": "#EFE3C6", "nb_black": "#1B1C1E", "lock": "#2C2622",
    "ml_brick": "#8E3F2C", "ml_brick2": "#7A3426", "ml_win": "#28313B", "ml_stone": "#D2C6AE",
    "tram_y": "#F2C200", "tram_g": "#B9BEC4", "tram_dk": "#2A2E35", "rail": "#6D6F73", "sleeper": "#5A4A3C",
    "bus_y": "#F4C20D", "bus_dk": "#23262C", "cab_k": "#151517", "fan_red": "#D3202A", "fan_red2": "#B51A22",
    "fan_blk": "#1E1F22", "fan_wh": "#F2F2F2", "scarf": "#E2252B",
})

FAN_KEYS = ("fan_red", "fan_red", "fan_red2", "fan_blk", "fan_red", "fan_wh")


def _text(name, body, loc, size, key="mu_white", em=0.0, rot=(math.pi / 2, 0, 0), depth=.1):
    return WT._text(name, body, loc, size, key, em, rot, depth)


def beam(mb, p0, p1, r, key):
    """batang persegi tipis dari p0 ke p1 (pipa rangka)."""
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


# ================================================================== OLD TRAFFORD
PL, PWD = 30.0, 19.5                 # lapangan (lokal: sumbu x = panjang)
IX, IY = 18.0, 12.2                  # garis dalam tribun
RC = 3.0                             # jari-jari sudut dalam
# profil tribun: daftar ramp (d0, z0, d1, z1, baris) + dinding belakang + atap (d_back, z_back, d_front, z_front)
PROF = {
    "N": dict(ramps=[(0.0, .7, 7.2, 4.4, 9), (8.6, 8.2, 18.0, 16.6, 11)], band=(7.2, 4.4, 8.6, 8.2), back=18.4,
              top=17.6, roof=(18.9, 20.4, 3.4, 19.5), truss=4.2),
    "EW": dict(ramps=[(0.0, .7, 6.2, 3.9, 8), (7.4, 7.0, 13.4, 12.6, 8)], band=(6.2, 3.9, 7.4, 7.0), back=13.8,
               top=13.6, roof=(14.2, 15.8, 2.8, 15.1), truss=3.4),
    "S": dict(ramps=[(0.0, .7, 8.8, 6.4, 11)], band=None, back=9.2, top=7.6, roof=(9.6, 9.9, 2.4, 9.5), truss=2.2),
}


def _side_path():
    """jalur garis dalam tribun searah jarum jam dari ujung barat sisi utara: list (titik, normal_luar, profil)."""
    segs = []
    # sisi utara (N): x -15..15 pada y=IY, normal +y
    cx, cy = PL / 2, PWD / 2 - .55          # pusat busur sudut (15, 9.2)
    for (x0, x1) in ((-cx, cx),):
        segs.append(("line", (x0, IY), (x1, IY), (0, 1), "N"))
    segs.append(("arc", (cx, cy), 90, 0, "N"))                 # sudut timur laut (N)
    segs.append(("line", (IX, cy), (IX, -cy), (1, 0), "EW"))   # East Stand
    segs.append(("arc", (cx, -cy), 0, -90, "S"))               # sudut tenggara (rendah)
    segs.append(("line", (cx, -IY), (-cx, -IY), (0, -1), "S"))  # Sir Bobby Charlton Stand
    segs.append(("arc", (-cx, -cy), -90, -180, "S"))           # sudut barat daya
    segs.append(("line", (-IX, -cy), (-IX, cy), (-1, 0), "EW"))  # Stretford End
    segs.append(("arc", (-cx, cy), 180, 90, "N"))              # sudut barat laut (N)
    out = []
    for s in segs:
        if s[0] == "line":
            _, a, b, n, pf = s
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            k = max(1, int(L / 1.6))
            for i in range(k):
                t0, t1 = i / k, (i + 1) / k
                p0 = (a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0)
                p1 = (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)
                out.append((p0, p1, n, n, pf, i % 6 == 5))
        else:
            _, c, a0, a1, pf = s
            k = 8
            for i in range(k):
                t0 = math.radians(a0 + (a1 - a0) * i / k)
                t1 = math.radians(a0 + (a1 - a0) * (i + 1) / k)
                n0, n1 = (math.cos(t0), math.sin(t0)), (math.cos(t1), math.sin(t1))
                p0 = (c[0] + RC * n0[0], c[1] + RC * n0[1])
                p1 = (c[0] + RC * n1[0], c[1] + RC * n1[1])
                out.append((p0, p1, n0, n1, pf, i == 3))
    return out


def _quad(mb, a, b, c, d, key):
    mb.poly([a, b, c, d], [(0, 1, 2, 3)], key)


def old_trafford(name="ot", crowd=True, seed=7, crowd_frac=.55):
    """Old Trafford (lokal, pusat lapangan di 0,0,0). Return dict(objek & titik penting)."""
    rnd = random.Random(seed)
    out = {}
    # ---------------- lapangan berlajur + garis + gawang
    pm = W.MB(name + "_pitch")
    pm.box(-IX - .2, -IY - .2, 0, IX + .2, IY + .2, .05, "ot_track")
    pm.box(-PL / 2 - 2.0, -PWD / 2 - 1.6, .05, PL / 2 + 2.0, PWD / 2 + 1.6, .1, "ot_pitch1")
    n = 14
    for k in range(n):
        x0 = -PL / 2 + k * PL / n
        pm.box(x0, -PWD / 2, .1, x0 + PL / n, PWD / 2, .12, "ot_pitch2" if k % 2 else "ot_pitch1")
    t = .09

    def ln(x0, y0, x1, y1):
        pm.box(min(x0, x1) - t / 2, min(y0, y1) - t / 2, .12, max(x0, x1) + t / 2, max(y0, y1) + t / 2, .14, "ot_line")
    hx, hy = PL / 2, PWD / 2
    ln(-hx, -hy, hx, -hy)
    ln(-hx, hy, hx, hy)
    ln(-hx, -hy, -hx, hy)
    ln(hx, -hy, hx, hy)
    ln(0, -hy, 0, hy)
    for sx in (-1, 1):
        x = sx * hx
        ln(x, -5.9, x - sx * 4.7, -5.9)
        ln(x, 5.9, x - sx * 4.7, 5.9)
        ln(x - sx * 4.7, -5.9, x - sx * 4.7, 5.9)
        ln(x, -2.7, x - sx * 1.6, -2.7)
        ln(x, 2.7, x - sx * 1.6, 2.7)
        ln(x - sx * 1.6, -2.7, x - sx * 1.6, 2.7)
        gx = x + sx * .5
        pm.box(gx - .06, -1.1, .1, gx + .06, -.98, .85, "ot_line")
        pm.box(gx - .06, .98, .1, gx + .06, 1.1, .85, "ot_line")
        pm.box(gx - .06, -1.1, .8, gx + .06, 1.1, .9, "ot_line")
        pm.box(gx + sx * .1, -1.1, .1, gx + sx * .6, 1.1, .14, "ot_line")
    for i in range(40):
        a0, a1 = 2 * math.pi * i / 40, 2 * math.pi * (i + 1) / 40
        r0, r1 = 2.7, 2.8
        pm.poly([(r0 * math.cos(a0), r0 * math.sin(a0), .14), (r1 * math.cos(a0), r1 * math.sin(a0), .14),
                 (r1 * math.cos(a1), r1 * math.sin(a1), .14), (r0 * math.cos(a1), r0 * math.sin(a1), .14)],
                [(0, 1, 2, 3)], "ot_line")
    # papan iklan LED merah di tepi lapangan
    ad = W.MB(name + "_ads")
    for (x0, y0, x1, y1) in ((-hx - 1, hy + 1.2, hx + 1, hy + 1.35), (-hx - 1, -hy - 1.35, hx + 1, -hy - 1.2),
                             (-hx - 1.35, -hy, -hx - 1.2, hy), (hx + 1.2, -hy, hx + 1.35, hy)):
        ad.box(x0, y0, .1, x1, y1, .62, "ot_ad")
    out["pitch"] = pm.build()
    V.glow(ad.build(), {"ot_ad": 1.6})
    # ---------------- tribun: sapuan profil sepanjang jalur
    tm = W.MB(name + "_stands")
    rf = W.MB(name + "_roof")
    tr = W.MB(name + "_truss")
    gl = W.MB(name + "_glass")
    fl = W.MB(name + "_flood")
    seats = {"N": [], "EW": [], "S": []}
    path = _side_path()

    def P(p, nrm, d, z):
        return (p[0] + nrm[0] * d, p[1] + nrm[1] * d, z)
    prev_pf = path[-1][4]
    for idx, (p0, p1, n0, n1, pf, aisle) in enumerate(path):
        pr = PROF[pf]
        for (d0, z0, d1, z1, rows) in pr["ramps"]:
            for r in range(rows):
                u0, u1 = r / rows, (r + 1) / rows
                da, za = d0 + (d1 - d0) * u0, z0 + (z1 - z0) * u0
                db, zb = d0 + (d1 - d0) * u1, z0 + (z1 - z0) * u1
                key = "ot_aisle" if aisle else ("ot_seat" if r % 2 else "ot_seat2")
                _quad(tm, P(p0, n0, da, za), P(p1, n1, da, za), P(p1, n1, db, za), P(p0, n0, db, za), key)
                _quad(tm, P(p0, n0, db, za), P(p1, n1, db, za), P(p1, n1, db, zb), P(p0, n0, db, zb), key)
                if r % 2 == 0 and not aisle:
                    seats[pf].append(((p0, p1, n0, n1), (da + db) / 2, za + .02))
            # dinding depan ramp (pagar tribun bawah) / antar tingkat
            _quad(tm, P(p0, n0, d0, 0), P(p1, n1, d0, 0), P(p1, n1, d0, z0), P(p0, n0, d0, z0), "ot_wall")
        if pr["band"]:                                   # pita boks eksekutif (kaca gelap) di antara tingkat
            d0, z0, d1, z1 = pr["band"]
            _quad(tm, P(p0, n0, d0, z0), P(p1, n1, d0, z0), P(p1, n1, d1, z0 + .3), P(p0, n0, d1, z0 + .3), "ot_wall2")
            _quad(gl, P(p0, n0, d1, z0 + .3), P(p1, n1, d1, z0 + .3), P(p1, n1, d1, z1), P(p0, n0, d1, z1), "ot_box")
        # dinding belakang (luar): bawah beton, atas kladding + kaca
        bk, top = pr["back"], pr["top"]
        lastd, lastz = pr["ramps"][-1][2], pr["ramps"][-1][3]
        _quad(tm, P(p0, n0, lastd, lastz), P(p1, n1, lastd, lastz), P(p1, n1, bk, top), P(p0, n0, bk, top), "ot_wall2")
        _quad(tm, P(p0, n0, bk, 0), P(p1, n1, bk, 0), P(p1, n1, bk, top * .42), P(p0, n0, bk, top * .42), "ot_conc")
        _quad(gl, P(p0, n0, bk, top * .42), P(p1, n1, bk, top * .42), P(p1, n1, bk, top * .8), P(p0, n0, bk, top * .8),
              "ot_glass" if pf != "S" else "ot_clad")
        _quad(tm, P(p0, n0, bk, top * .8), P(p1, n1, bk, top * .8), P(p1, n1, bk, top), P(p0, n0, bk, top), "ot_clad")
        # atap kantilever (miring turun ke arah lapangan) + fasia putih + garis lampu
        rb, zb, rfr, zf = pr["roof"]
        _quad(rf, P(p0, n0, rb, zb), P(p1, n1, rb, zb), P(p1, n1, rfr, zf), P(p0, n0, rfr, zf), "ot_roof")
        _quad(rf, P(p0, n0, rb, zb - .5), P(p1, n1, rb, zb - .5), P(p1, n1, rfr, zf - .55), P(p0, n0, rfr, zf - .55),
              "ot_under")
        _quad(rf, P(p0, n0, rfr, zf - .55), P(p1, n1, rfr, zf - .55), P(p1, n1, rfr, zf + .25), P(p0, n0, rfr, zf + .25),
              "mu_white")
        _quad(rf, P(p0, n0, rb, top), P(p1, n1, rb, top), P(p1, n1, rb, zb), P(p0, n0, rb, zb), "ot_clad")
        _quad(fl, P(p0, n0, rfr + .35, zf - .62), P(p1, n1, rfr + .35, zf - .62), P(p1, n1, rfr + .8, zf - .6),
              P(p0, n0, rfr + .8, zf - .6), "ot_flood")
        # tutup ujung bila profil tetangga berbeda (dinding gable)
        if pf != prev_pf:
            for (pp, nn, prof) in ((p0, n0, pr), (p0, n0, PROF[prev_pf])):
                top_ = prof["roof"][1]
                _quad(tm, P(pp, nn, 0, 0), P(pp, nn, prof["back"], 0), P(pp, nn, prof["back"], top_),
                      P(pp, nn, 0, prof["ramps"][0][1]), "ot_wall2")
        prev_pf = pf
        # rangka pipa putih di atas atap (tiap beberapa segmen)
        if idx % 3 == 0:
            h = pr["truss"]
            a = P(p0, n0, rb + .3, zb)
            b = P(p0, n0, rb - (rb - rfr) * .32, zb + h)
            c = P(p0, n0, rfr + .4, zf + .1)
            m = P(p0, n0, (rb + rfr) / 2, (zb + zf) / 2 + .05)
            for (u, v) in ((a, b), (b, c), (a, m), (m, b), (m, c)):
                beam(tr, u, v, .09, "ot_truss")
        if idx % 2 == 0:                                 # kusen vertikal fasad kaca
            gl.box(*(lambda q: (q[0] - .06, q[1] - .06, top * .42))(P(p0, n0, bk + .05, 0)),
                   *(lambda q: (q[0] + .06, q[1] + .06, top * .8))(P(p0, n0, bk + .05, 0)), "ot_clad")
    # rangka memanjang di puncak (menyambung puncak segitiga)
    tops = []
    for idx, (p0, p1, n0, n1, pf, _) in enumerate(path):
        if idx % 3 == 0:
            pr = PROF[pf]
            rb, zb, rfr, zf = pr["roof"]
            tops.append(P(p0, n0, rb - (rb - rfr) * .32, zb + pr["truss"]))
    for i in range(len(tops)):
        a, b = tops[i], tops[(i + 1) % len(tops)]
        if math.dist(a, b) < 9:
            beam(tr, a, b, .1, "ot_truss")
    out["stands"] = tm.build()
    out["roof"] = rf.build()
    out["truss"] = tr.build()
    go = gl.build()
    V.glow(go, {"ot_box": .15, "ot_glass": .25})
    V.glow(fl.build(), {"ot_flood": 6.0})
    # ---------------- tulisan kursi putih MANCHESTER UNITED di tribun bawah utara + fasia nama tribun
    (d0, z0, d1, z1, _r) = PROF["N"]["ramps"][0]
    ang = math.atan2(z1 - z0, d1 - d0)
    letters = []
    for (body, d, size) in (("MANCHESTER", 5.0, 1.85), ("UNITED", 2.0, 1.85)):
        z = z0 + (z1 - z0) * d / (d1 - d0) + .06
        letters.append(_text(f"{name}_seat_{body}", body, (0.0, IY + d - .2, z), size, "mu_white", 0.25,
                             (ang, 0, 0), .04))
    rbN, zbN, rfN, zfN = PROF["N"]["roof"]
    letters.append(_text(name + "_fas_n", "SIR ALEX FERGUSON STAND", (0.0, IY + rfN - .06, zfN - .45), .62, "mu_red",
                         .3, (math.pi / 2, 0, 0), .05))
    rbS, zbS, rfS, zfS = PROF["S"]["roof"]
    letters.append(_text(name + "_fas_s", "SIR BOBBY CHARLTON STAND", (0.0, -IY - rfS + .06, zfS - .45), .55,
                         "mu_red", .3, (math.pi / 2, 0, math.pi), .05))
    rbE, zbE, rfE, zfE = PROF["EW"]["roof"]
    letters.append(_text(name + "_fas_w", "STRETFORD END", (-IX - rfE + .06, 0.0, zfE - .45), .62, "mu_red", .3,
                         (math.pi / 2, 0, -math.pi / 2), .05))
    # ---------------- fasad timur: huruf merah besar + layar mural + megastore + patung Trinity
    bx = IX + PROF["EW"]["back"]
    topE = PROF["EW"]["top"]
    letters.append(_text(name + "_east_mu", "MANCHESTER UNITED", (bx + .12, 0.0, topE * .82 + .25), 1.55, "mu_red", 1.2,
                         (math.pi / 2, 0, math.pi / 2), .25))
    out["east_x"] = bx
    out["screen_spot"] = (bx + .1, 0.0, topE * .43 + .2)          # layar mural (pasang gambar di adegan)
    st = W.MB(name + "_east")
    st.box(bx, -8.0, 0, bx + 1.4, 8.0, 2.6, "ot_glass2")              # megastore (kaca)
    st.box(bx, -8.2, 2.6, bx + 1.6, 8.2, 2.95, "mu_red")
    st.box(bx + 7.5, -1.6, 0, bx + 10.5, 1.6, 1.3, "ot_stone")        # alas patung Trinity
    for k, yy in enumerate((-.9, 0.0, .9)):
        st.cyl(bx + 9.0, yy, 1.3, 2.9, .26, "ot_bronze", n=8)
        st.sphere(bx + 9.0, yy, 3.15, .24, "ot_bronze")
    st.box(bx + 2.0, -9.4, 0, bx + 2.2, -9.2, 3.4, "ot_wall2")         # jam Munich (tiang + jam)
    st.cyl(bx + 2.3, -9.3, 3.0, 3.1, .5, "th_clock", n=14)
    for yy in (-PWD / 2 - .6, PWD / 2 + .6):                      # menara rangka putih di dua ujung East Stand
        for (dx, dy) in ((0, -.9), (0, .9), (1.6, -.9), (1.6, .9)):
            beam(tr2 := st, (bx + dx - .4, yy + dy, 0), (bx + dx - .4, yy + dy, topE + 6.5), .12, "ot_truss")
        for zz in range(0, int(topE + 6), 3):
            for (a, b) in (((0, -.9), (0, .9)), ((1.6, -.9), (1.6, .9)), ((0, -.9), (1.6, -.9)), ((0, .9), (1.6, .9))):
                beam(st, (bx + a[0] - .4, yy + a[1], zz), (bx + b[0] - .4, yy + b[1], zz + 1.5), .07, "ot_truss")
        beam(st, (bx + 1.2, yy, topE + 6.5), (IX + 4.0, yy * .9, PROF["EW"]["roof"][3] + 1.2), .14, "ot_truss")
    out["east"] = st.build()
    letters.append(_text(name + "_mega", "MEGASTORE", (bx + 1.62, 0.0, 2.62), .42, "mu_white", .8,
                         (math.pi / 2, 0, math.pi / 2), .04))
    out["letters"] = letters
    # ---------------- penonton (sebagian kursi terisi, baju merah)
    if crowd:
        mbs = [W.MB(f"{name}_fans{g}") for g in range(3)]
        for pf, lst in seats.items():
            for ((p0, p1, n0, n1), d, z) in lst:
                for u in (.2, .5, .8):
                    if rnd.random() > crowd_frac:
                        continue
                    px = p0[0] + (p1[0] - p0[0]) * u + (n0[0] + (n1[0] - n0[0]) * u) * d
                    py = p0[1] + (p1[1] - p0[1]) * u + (n0[1] + (n1[1] - n0[1]) * u) * d
                    C.mini_person(mbs[rnd.randrange(3)], px, py, z, .42, rnd.choice(FAN_KEYS),
                                  rnd.choice(("skin1", "skin2", "skin3")), "hair_blk")
        out["fans"] = [m.build() for m in mbs]
    return out


def place(objs_before, root_name, loc, s=1.0, rot_z=0.0):
    root = bpy.data.objects.new(root_name, None)
    lp._link(root)
    for ob in [o for o in bpy.data.objects if o.name not in objs_before]:
        if ob is not root and ob.parent is None:
            ob.parent = root
    root.location = loc
    root.scale = (s, s, s)
    root.rotation_euler.z = rot_z
    return root


def stadium_city(crowd=True):
    before = set(o.name for o in bpy.data.objects)
    st = old_trafford("ot", crowd=crowd)
    st["root"] = place(before, "ot_root", (STAD_C[0], STAD_C[1], G0), STAD_S)
    st["c"] = (STAD_C[0], STAD_C[1], G0)
    return st


def to_world_ot(p):
    return (STAD_C[0] + p[0] * STAD_S, STAD_C[1] + p[1] * STAD_S, G0 + p[2] * STAD_S)


# ================================================================== RUMAH TERAS BATA (khas Manchester)
BRICKS = ("br1", "br2", "br3", "br4", "br5")
DOORS = ("door_r", "door_g", "door_b", "door_k", "door_y", "door_r")


def terrace_row(mb, x0, x1, y, facing, rnd, d=6.4, h=5.8, hw=4.1):
    """satu deret rumah teras 2 lantai: muka menghadap facing (-1 = -y, +1 = +y), bubungan sejajar jalan."""
    brick = rnd.choice(BRICKS)
    fy = y                                           # garis muka
    by = y - facing * d                              # garis belakang
    ya, yb = min(fy, by), max(fy, by)
    z0 = G0
    mb.box(x0, ya, z0, x1, yb, z0 + h, brick)
    mb.box(x0 - .05, ya - .05, z0 + h - .25, x1 + .05, yb + .05, z0 + h, "sill")       # lis atas
    # atap slate pelana
    o = .35
    ym = (ya + yb) / 2
    mb.prism_x([(ya - o, z0 + h - .15), (yb + o, z0 + h - .15), (ym, z0 + h + 2.4)], x0 - .1, x1 + .1,
               rnd.choice(("slate", "slate2", "slate3")))
    n = max(1, int((x1 - x0) // hw))
    w = (x1 - x0) / n
    for i in range(n):
        cx = x0 + (i + .5) * w
        fx = fy + facing * .04
        # pintu (warna-warni) + jendela bawah & atas berbingkai putih
        dx = cx - w * .28
        mb.box(dx - .42, fx, z0, dx + .42, fx + facing * .06, z0 + 2.15, rnd.choice(DOORS))
        mb.box(dx - .5, fx, z0 + 2.15, dx + .5, fx + facing * .08, z0 + 2.4, "sill")
        for (wx, wz, ww_) in ((cx + w * .18, z0 + .9, 1.3), (cx - w * .28, z0 + 3.4, .95), (cx + w * .18, z0 + 3.4, 1.3)):
            mb.box(wx - ww_ / 2 - .12, fx, wz - .12, wx + ww_ / 2 + .12, fx + facing * .05, wz + 1.42, "sill")
            mb.box(wx - ww_ / 2, fx, wz, wx + ww_ / 2, fx + facing * .09, wz + 1.3, "win_mc")
        if i % 2 == 0:                               # cerobong di bubungan
            mb.box(cx + w * .4 - .45, ym - .4, z0 + h + 1.2, cx + w * .4 + .45, ym + .4, z0 + h + 3.3, "chim")
            for k in (-.2, .2):
                mb.cyl(cx + w * .4 + k, ym, z0 + h + 3.3, z0 + h + 3.75, .13, "pot", n=6)
        mb.box(x0 + i * w - .04, fy + facing * .02, z0, x0 + i * w + .04, fy + facing * .1, z0 + h, "br_dk")


def terrace_block(name, x0, y0, x1, y1, seed=1, gap=1.6, street=9.0, depth=6.4):
    """isi persegi dengan pasangan deret teras saling membelakangi (gang belakang), jalan kecil di antaranya."""
    rnd = random.Random(seed)
    mb = W.MB(name)
    gd = W.MB(name + "_st")
    y = y0 + 2.0
    rows = []
    while y + 2 * depth + gap + 2 < y1:
        ya = y                                        # deret A muka ke -y (jalan di selatannya)
        yb = y + 2 * depth + gap                      # deret B muka ke +y
        xs = x0 + 1.0
        while xs < x1 - 8:
            xe = min(x1 - 1.0, xs + rnd.uniform(26, 42))
            if xe - xs > 8:
                terrace_row(mb, xs, xe, ya, -1, rnd, depth)
                terrace_row(mb, xs, xe, yb, +1, rnd, depth)
                rows.append((xs, xe, ya, yb))
            xs = xe + rnd.uniform(2.5, 4.0)
        gd.box(x0, ya + depth, G0 - .015, x1, yb - depth, G0 + .01, "cobble")          # gang belakang
        if yb + street < y1:
            gd.box(x0, yb + .8, G0 - .015, x1, yb + street - .8, G0 + .005, "pk_asph")    # jalan depan
            gd.box(x0, yb, G0 - .015, x1, yb + .8, G0 + .1, "pk_walk")
            gd.box(x0, yb + street - .8, G0 - .015, x1, yb + street, G0 + .1, "pk_walk")
        y = yb + street
    if not rows:
        return None
    gd.build()
    return mb.build(), rows


# ================================================================== TOWN HALL + ALBERT SQUARE (pasar Natal)
def town_hall():
    cx, cy = TH_C
    mb = W.MB("th_hall")
    W_, D_, H_ = 44.0, 22.0, 13.0
    x0, x1, y0, y1 = cx - W_ / 2, cx + W_ / 2, cy - D_ / 2, cy + D_ / 2
    mb.box(x0, y0, G0, x1, y1, G0 + H_, "th_stone")
    mb.box(x0 - .2, y0 - .2, G0, x1 + .2, y1 + .2, G0 + 1.2, "th_stone2")
    mb.box(x0 - .1, y0 - .1, G0 + H_ - .6, x1 + .1, y1 + .1, G0 + H_, "th_stone2")
    mb.prism_x([(y0 - .3, G0 + H_), (y1 + .3, G0 + H_), (cy, G0 + H_ + 7.0)], x0 - .3, x1 + .3, "th_roof")
    # jendela lengkung gotik 3 lantai di muka selatan + menara kecil di sudut
    for fl in range(3):
        z = G0 + 1.8 + fl * 3.6
        for k in range(14):
            wx = x0 + 2.2 + k * (W_ - 4.4) / 13
            if abs(wx - cx) < 4.5:
                continue
            mb.box(wx - .45, y0 - .08, z, wx + .45, y0 + .02, z + 2.2, "th_win")
            mb.poly([(wx - .45, y0 - .08, z + 2.2), (wx + .45, y0 - .08, z + 2.2), (wx, y0 - .08, z + 2.8)], [(0, 1, 2)],
                    "th_win")
    for sx in (x0, x1):
        for sy in (y0, y1):
            mb.box(sx - 1.4, sy - 1.4, G0, sx + 1.4, sy + 1.4, G0 + H_ + 3.0, "th_stone")
            mb.cyl(sx, sy, G0 + H_ + 3.0, G0 + H_ + 7.0, 1.6, "th_roof", n=8, r_top=0.0)
    # menara jam (85 m aslinya) di tengah muka
    tw = 6.0
    mb.box(cx - tw / 2, y0 - 3.0, G0, cx + tw / 2, y0 + 3.0, G0 + 34.0, "th_stone")
    mb.box(cx - tw / 2 - .3, y0 - 3.3, G0 + 33.0, cx + tw / 2 + .3, y0 + 3.3, G0 + 34.5, "th_stone2")
    mb.box(cx - 1.4, y0 - 3.08, G0, cx + 1.4, y0 - 2.9, G0 + 4.2, "door_k")
    mb.poly([(cx - 1.4, y0 - 3.08, G0 + 4.2), (cx + 1.4, y0 - 3.08, G0 + 4.2), (cx, y0 - 3.08, G0 + 5.6)], [(0, 1, 2)],
            "door_k")
    for k in range(4):
        z = G0 + 8 + k * 5.5
        mb.box(cx - .6, y0 - 3.08, z, cx + .6, y0 - 2.95, z + 3.2, "th_win")
    for (fx, fy, ax) in ((cx, y0 - 3.1, "y"), (cx, y0 + 3.1, "y"), (cx - tw / 2 - .1, y0, "x"), (cx + tw / 2 + .1, y0, "x")):
        if ax == "y":
            mb.disc_y(fx, fy if fy < y0 else fy + .12, G0 + 29.5, 1.9, .12, "th_clock", n=16)
        else:
            mb.box(fx - .06, fy - 1.9, G0 + 27.6, fx + .06, fy + 1.9, G0 + 31.4, "th_clock")
    mb.box(cx - .08, y0 - 3.25, G0 + 29.4, cx + .08, y0 - 3.2, G0 + 30.9, "door_k")       # jarum
    mb.box(cx - .08, y0 - 3.25, G0 + 29.4, cx + 1.0, y0 - 3.2, G0 + 29.6, "door_k")
    mb.cyl(cx, y0, G0 + 34.5, G0 + 44.0, 3.4, "th_roof", n=8, r_top=0.0)                  # puncak runcing
    mb.cyl(cx, y0, G0 + 44.0, G0 + 46.0, .12, "th_gold", n=6)
    for (sx, sy) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        mb.cyl(cx + sx * 3.2, y0 + sy * 3.2, G0 + 34.5, G0 + 39.5, .5, "th_roof", n=6, r_top=0.0)
    hall = mb.build()
    t = _text("th_sign", "MANCHESTER TOWN HALL", (cx, y0 - 3.2, G0 + 6.4), .55, "th_gold", .6)
    return dict(hall=hall, sign=t, tower_top=(cx, y0, G0 + 46.0), clock=(cx, y0 - 3.3, G0 + 29.5), c=TH_C)


def xmas_market(n_frames):
    """Albert Square: kios kayu pasar Natal + pohon Natal besar berlampu (Manchester Christmas Markets)."""
    cx, cy = SQ_C
    g = W.MB("xm_square")
    g.box(cx - 30, cy - 15, G0 - .02, cx + 30, cy + 17, G0 + .08, "ot_stone")
    g.build()
    mb = W.MB("xm_chalets")
    lt = W.MB("xm_lights")
    rnd = random.Random(12)
    spots = []
    for row, yy in enumerate((cy - 9, cy + 10)):
        for k in range(8):
            x = cx - 26 + k * 7.0
            if abs(x - cx) < 6:
                continue
            spots.append((x, yy, row))
    for (x, yy, row) in spots:
        f = 1 if row == 0 else -1
        mb.box(x - 2.6, yy - 1.6, G0, x + 2.6, yy + 1.6, G0 + 2.5, rnd.choice(("mk_wood", "mk_wood2")))
        mb.prism_x([(yy - 2.1, G0 + 2.4), (yy + 2.1, G0 + 2.4), (yy, G0 + 3.6)], x - 2.9, x + 2.9,
                   rnd.choice(("mk_roof", "mk_roof2")))
        mb.box(x - 2.2, yy + f * 1.6, G0 + .9, x + 2.2, yy + f * 1.75, G0 + 2.1, "ot_glass2")   # jendela kios
        mb.box(x - 2.4, yy + f * 1.62, G0 + .8, x + 2.4, yy + f * 2.4, G0 + .95, "mk_wood2")    # meja
        for j in range(6):
            lt.sphere(x - 2.5 + j, yy + f * 1.9, G0 + 2.42, .09, "xm_light")
    tree = W.MB("xm_tree")
    tree.cyl(cx, cy, G0, G0 + 1.4, .45, "mk_wood", n=8)
    for k, (r, z0, z1) in enumerate(((4.2, 1.2, 6.2), (3.4, 4.6, 9.2), (2.5, 7.6, 11.8), (1.6, 10.4, 14.0))):
        tree.cyl(cx, cy, G0 + z0, G0 + z1, r, "xm_tree" if k % 2 == 0 else "xm_tree2", n=10, r_top=0.15)
    for k in range(70):
        a = rnd.uniform(0, 2 * math.pi)
        z = rnd.uniform(1.6, 13.4)
        r = 4.3 * (1 - (z - 1.2) / 13.5) + .15
        lt.sphere(cx + r * math.cos(a), cy + r * math.sin(a), G0 + z, .14, rnd.choice(("xm_light", "xm_red", "xm_light")))
    tree.build()
    star = W.MB("xm_star")
    for i in range(5):
        a0 = math.pi / 2 + 2 * math.pi * i / 5
        a1 = a0 + math.pi / 5
        a2 = a0 - math.pi / 5
        star.poly([(cx, cy - .1, G0 + 14.9), (cx + 1.1 * math.cos(a0), cy - .1, G0 + 14.9 + 1.1 * math.sin(a0)),
                   (cx + .45 * math.cos(a1), cy - .1, G0 + 14.9 + .45 * math.sin(a1))], [(0, 1, 2)], "xm_star")
        star.poly([(cx, cy - .1, G0 + 14.9), (cx + .45 * math.cos(a2), cy - .1, G0 + 14.9 + .45 * math.sin(a2)),
                   (cx + 1.1 * math.cos(a0), cy - .1, G0 + 14.9 + 1.1 * math.sin(a0))], [(0, 1, 2)], "xm_star")
    so = star.build()
    V.glow(so, {"xm_star": 4.0})
    V.glow(lt.build(), {"xm_light": 5.0, "xm_red": 3.0})
    mb.build()
    # pengunjung pasar berjaket musim dingin
    pm = W.MB("xm_people")
    for k in range(70):
        x = rnd.uniform(cx - 26, cx + 26)
        y = rnd.uniform(cy - 6, cy + 7)
        if math.hypot(x - cx, y - cy) < 5:
            continue
        C.mini_person(pm, x, y, G0 + .08, rnd.uniform(.95, 1.1), rnd.choice(("fan_red", "fan_blk", "door_b", "door_g",
                      "slate2", "fan_red2", "br3")), rnd.choice(("skin1", "skin2", "skin3")), "hair_blk")
    pm.build()
    return dict(tree_top=(cx, cy, G0 + 15.0), c=SQ_C, star=so)


# ================================================================== GEDUNG TINGGI: BEETHAM TOWER + DEANSGATE SQUARE
def _floors(mb, x0, y0, x1, y1, z0, z1, step, key):
    z = z0 + step
    while z < z1 - .2:
        mb.box(x0 - .05, y0 - .05, z, x1 + .05, y1 + .05, z + .12, key)
        z += step


def beetham():
    cx, cy = BEET_C
    mb = W.MB("bt_tower")
    w, d = 7.0, 15.0
    mb.box(cx - w / 2, cy - d / 2, G0, cx + w / 2, cy + d / 2, G0 + 28.0, "bt_glass")
    mb.box(cx - w / 2 - 2.6, cy - d / 2, G0 + 28.0, cx + w / 2, cy + d / 2, G0 + 56.0, "bt_glass")   # lantai atas menjorok
    mb.box(cx - w / 2 - 2.6, cy - d / 2, G0 + 27.6, cx + w / 2, cy + d / 2, G0 + 28.0, "bt_line")
    _floors(mb, cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2, G0, G0 + 28.0, 1.2, "bt_glass2")
    _floors(mb, cx - w / 2 - 2.6, cy - d / 2, cx + w / 2, cy + d / 2, G0 + 28.0, G0 + 56.0, 1.2, "bt_glass2")
    mb.box(cx + w / 2 - .3, cy - d / 2 + 1.0, G0 + 56.0, cx + w / 2 - .1, cy + d / 2 - 1.0, G0 + 63.0, "bt_line")  # bilah
    return dict(tower=mb.build(), top=(cx, cy, G0 + 63.0), c=BEET_C)


def deansgate_sq():
    cx, cy = DSQ_C
    mb = W.MB("dq_towers")
    for (dx, dy, h) in ((-8, -6, 64.0), (8, -4, 52.0), (-6, 9, 42.0), (9, 10, 34.0)):
        x, y = cx + dx, cy + dy
        s = 3.6
        pts = [(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s * .2, y + s), (x - s, y + s * .2)]
        n = len(pts)
        vs = [(px, py, G0) for px, py in pts] + [(px, py, G0 + h) for px, py in pts]
        fs = [list(range(n - 1, -1, -1)), list(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
        mb.poly(vs, fs, "dq_glass")
        z = G0 + 1.4
        while z < G0 + h - .5:
            vs2 = [(px + (px - x) * .02, py + (py - y) * .02, z) for px, py in pts] + \
                  [(px + (px - x) * .02, py + (py - y) * .02, z + .1) for px, py in pts]
            mb.poly(vs2, fs, "dq_glass2")
            z += 1.4
    return mb.build()


def offices(seed=4):
    """blok kantor modern (Spinningfields) kaca + kusen putih."""
    rnd = random.Random(seed)
    mb = W.MB("of_blocks")
    spots = [(20, 26, 12, 14, 22), (40, 22, 10, 12, 30), (84, 26, 10, 14, 26), (84, 64, 12, 12, 34), (46, 70, 10, 10, 24),
             (16, 54, 12, 10, 18), (66, 88, 12, 10, 28), (86, 94, 10, 8, 20), (60, 16, 10, 10, 16), (16, 76, 10, 10, 26),
             (36, 50, 10, 10, 20), (84, 44, 10, 10, 18), (50, 96, 10, 8, 16), (16, 96, 10, 8, 22), (74, 66, 8, 8, 14)]
    for (x, y, w, d, h) in spots:
        k = rnd.choice(("of_glass", "of_glass2"))
        mb.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + h, k)
        _floors(mb, x - w / 2, y - d / 2, x + w / 2, y + d / 2, G0, G0 + h, 3.0, "of_frame")
        mb.box(x - w / 2 - .3, y - d / 2 - .3, G0 + h, x + w / 2 + .3, y + d / 2 + .3, G0 + h + .6, "of_frame")
    return mb.build()


# ================================================================== KANAL + PABRIK BATA (Ancoats / Castlefield)
def canal(n_frames, seed=6):
    x0, x1 = CANAL_X
    g = W.MB("cn_canal")
    segs = [(QUAY_Y + 2, Q.BLV[1][0] - 2.2), (Q.BLV[1][1] + 2.2, Q.BLV[0][0] - 2.2), (Q.BLV[0][1] + 2.2, WT.NROAD[0] - 2.2)]
    for (ya, yb) in segs:
        g.box(x0, ya, G0 - .2, x1, yb, G0 + .04, "cn_water")
        g.box(x0 - 1.0, ya, G0 - .2, x0, yb, G0 + .32, "cn_edge")
        g.box(x1, ya, G0 - .2, x1 + 1.0, yb, G0 + .32, "cn_edge")
        g.box(x0 - 3.2, ya, G0 - .02, x0 - 1.0, yb, G0 + .12, "cn_tow")
        g.box(x1 + 1.0, ya, G0 - .02, x1 + 3.2, yb, G0 + .12, "cn_tow")
    for (b0, b1) in Q.BLV:                                    # jembatan bata melengkung di boulevard
        g.box(x0 - 1.2, b0 - 2.2, G0 - 1.4, x1 + 1.2, b1 + 2.2, G0 - .02, "ml_brick")
        g.box(x0 - 1.2, b0 - 2.5, G0, x1 + 1.2, b0 - 2.2, G0 + .9, "ml_brick2")
        g.box(x0 - 1.2, b1 + 2.2, G0, x1 + 1.2, b1 + 2.5, G0 + .9, "ml_brick2")
    for yy in (-80.0, 40.0):                                  # pintu air (lock) kayu hitam
        g.box(x0, yy - .3, G0 - .2, x1, yy + .3, G0 + .6, "lock")
        g.box(x0 - .8, yy - 1.6, G0 + .4, x0 + 1.6, yy - 1.4, G0 + .5, "lock")
    g.build()
    rnd = random.Random(seed)
    boats = []
    for k, yy in enumerate((-100.0, -30.0, 20.0, 70.0, 92.0)):
        mb = W.MB(f"nb_boat{k}")
        hull = rnd.choice(("nb_green", "nb_red", "nb_blue"))
        L_ = 11.0
        mb.box(-1.0, -L_ / 2, -.3, 1.0, L_ / 2, .5, "nb_black")
        mb.box(-.9, -L_ / 2 + 1.2, .5, .9, L_ / 2 - 1.0, 1.7, hull)
        mb.box(-.95, -L_ / 2 + 1.2, 1.25, .95, L_ / 2 - 1.0, 1.42, "nb_cream")
        for j in range(5):
            yy2 = -L_ / 2 + 2.0 + j * 1.6
            for sx in (-.92, .92):
                mb.box(sx - .03, yy2, .8, sx + .03, yy2 + .7, 1.15, "win_mc")
        mb.box(-.95, -L_ / 2 + 1.1, 1.7, .95, L_ / 2 - .9, 1.82, "nb_black")
        mb.cyl(.4, -L_ / 2 + 2.4, 1.8, 2.6, .12, "nb_black", n=6)
        ob = mb.build(((x0 + x1) / 2, yy, G0 + .04))
        if k % 2 == 0:
            ob.keyframe_insert("location", frame=1)
            ob.location.y += 3.0
            ob.keyframe_insert("location", frame=max(2, n_frames))
        boats.append(ob)
    return boats


def mills(seed=8):
    """pabrik tekstil bata merah bertingkat dgn jendela grid + cerobong bulat tinggi + menara air."""
    rnd = random.Random(seed)
    mb = W.MB("ml_mills")
    spots = [(140.0, -100.0, 22, 12, 15, "y"), (138.0, -30.0, 24, 12, 18, "y"), (140.0, 36.0, 20, 12, 15, "y"),
             (138.0, 80.0, 22, 12, 16, "y"), (186.0, 30.0, 40, 14, 17, "x"), (226.0, 30.0, 34, 14, 15, "x"),
             (196.0, 78.0, 44, 14, 19, "x"), (240.0, 80.0, 30, 12, 15, "x")]
    tops = []
    for (cx, cy, L_, D_, H_, ax) in spots:
        w, d = (L_, D_) if ax == "x" else (D_, L_)
        brick = rnd.choice(("ml_brick", "ml_brick2"))
        mb.box(cx - w / 2, cy - d / 2, G0, cx + w / 2, cy + d / 2, G0 + H_, brick)
        mb.box(cx - w / 2 - .2, cy - d / 2 - .2, G0 + H_ - .5, cx + w / 2 + .2, cy + d / 2 + .2, G0 + H_, "ml_stone")
        nfl = int(H_ // 3.2)
        for side in ("-y", "+y", "-x", "+x"):
            length = w if side in ("-y", "+y") else d
            nw = int(length // 2.0)
            for fl in range(nfl):
                z = G0 + 1.0 + fl * 3.2
                for i in range(nw):
                    u = -length / 2 + (i + .5) * length / nw
                    if side in ("-y", "+y"):
                        yy = cy - d / 2 - .05 if side == "-y" else cy + d / 2 + .05
                        mb.box(cx + u - .5, yy - .04, z, cx + u + .5, yy + .04, z + 1.9, "ml_win")
                    else:
                        xx = cx - w / 2 - .05 if side == "-x" else cx + w / 2 + .05
                        mb.box(xx - .04, cy + u - .5, z, xx + .04, cy + u + .5, z + 1.9, "ml_win")
        # menara tangga/air di ujung
        tx = cx + w / 2 - 2.0 if ax == "x" else cx
        ty = cy if ax == "x" else cy + d / 2 - 2.0
        mb.box(tx - 2.0, ty - 2.0, G0, tx + 2.0, ty + 2.0, G0 + H_ + 4.0, brick)
        mb.box(tx - 2.3, ty - 2.3, G0 + H_ + 3.6, tx + 2.3, ty + 2.3, G0 + H_ + 4.4, "ml_stone")
        # cerobong bulat tinggi
        chx = cx - w / 2 - 3.0 if ax == "x" else cx - w / 2 - 3.0
        chy = cy
        mb.cyl(chx, chy, G0, G0 + H_ + 18.0, 1.5, brick, n=12, r_top=1.0)
        mb.cyl(chx, chy, G0 + H_ + 17.2, G0 + H_ + 18.6, 1.25, "ml_stone", n=12)
        tops.append((chx, chy, G0 + H_ + 18.6))
    return mb.build(), tops


# ================================================================== TRAM METROLINK + BUS + TAKSI
def tram_line(n_frames):
    g = W.MB("tram_track")
    for dy in (-1.2, 1.2):
        y = TRAM_Y + dy
        g.box(X0, y - .9, G0 + .001, XE, y + .9, G0 + .02, "sleeper")
        for r in (-.5, .5):
            g.box(X0, y + r - .06, G0 + .02, XE, y + r + .06, G0 + .08, "rail")
    for xx in range(int(X0) + 6, int(XE), 18):
        if any(a0 - 2 < xx < a1 + 2 for a0, a1 in Q.AVE + ((GG.AVE_E),)) or CANAL_X[0] - 4 < xx < CANAL_X[1] + 4:
            continue
        g.box(xx - .1, TRAM_Y - .1, G0, xx + .1, TRAM_Y + .1, G0 + 5.6, "tram_dk")
        g.box(xx - .06, TRAM_Y - 1.6, G0 + 5.4, xx + .06, TRAM_Y + 1.6, G0 + 5.55, "tram_dk")
    g.box(X0, TRAM_Y - 1.25, G0 + 5.2, XE, TRAM_Y - 1.15, G0 + 5.25, "tram_dk")
    g.box(X0, TRAM_Y + 1.15, G0 + 5.2, XE, TRAM_Y + 1.25, G0 + 5.25, "tram_dk")
    g.build()
    trams = []
    for k, (x_start, dirn) in enumerate(((-120.0, 1), (60.0, -1), (190.0, 1))):
        mb = W.MB(f"tram{k}")
        for c in range(2):
            x0 = -14.0 + c * 14.2
            mb.box(x0, -1.25, .5, x0 + 13.8, 1.25, 3.7, "tram_y")
            mb.box(x0, -1.27, 1.6, x0 + 13.8, 1.27, 3.0, "tram_dk")
            mb.box(x0, -1.26, .5, x0 + 13.8, 1.26, 1.0, "tram_g")
            mb.box(x0 + 1.0, -1.0, 3.7, x0 + 12.8, 1.0, 4.1, "tram_g")
        mb.box(-.2, -.2, 4.1, .2, .2, 5.2, "tram_dk")
        ob = mb.build((x_start, TRAM_Y + (-1.2 if dirn > 0 else 1.2), G0), 0.0 if dirn > 0 else math.pi)
        for fk in (1, max(2, n_frames)):
            ob.location.x = x_start + dirn * 7.0 * (fk - 1) / 30
            ob.keyframe_insert("location", frame=fk)
        trams.append(ob)
    return trams


def buses(n_frames, seed=4):
    """bus kuning Bee Network + taksi hitam di boulevard utara."""
    rnd = random.Random(seed)
    out = []
    b0, b1 = Q.BLV[0]
    for k in range(6):
        is_bus = k % 2 == 0
        lane = b0 + 2.2 if k % 3 else b1 - 2.2
        dirn = 1 if lane < (b0 + b1) / 2 else -1
        mb = W.MB(f"bus{k}")
        if is_bus:
            mb.box(-5.4, -1.25, .35, 5.4, 1.25, 4.2, "bus_y")
            mb.box(-5.45, -1.27, 1.4, 5.45, 1.27, 2.3, "bus_dk")
            mb.box(-5.45, -1.27, 2.75, 5.45, 1.27, 3.6, "bus_dk")
            for wx in (-3.4, 3.4):
                mb.cyl(wx, -1.28, 0, .01, .55, "q_tire", n=10)
        else:
            mb.box(-2.3, -1.0, .35, 2.3, 1.0, 1.5, "cab_k")
            mb.box(-1.4, -.95, 1.5, 1.6, .95, 2.35, "cab_k")
            mb.box(-1.35, -.97, 1.6, 1.55, .97, 2.2, "win_mc")
            mb.box(-.3, -.3, 2.35, .3, .3, 2.55, "door_y")
        x_s = rnd.uniform(X0 + 10, XE - 10)
        ob = mb.build((x_s, lane, G0), 0.0 if dirn > 0 else math.pi)
        for fk in (1, max(2, n_frames)):
            x = x_s + dirn * 6.0 * (fk - 1) / 30
            ob.location.x = x
            ob.keyframe_insert("location", frame=fk)
        out.append(ob)
    return out


# ================================================================== HIGH STREET bata merah (toko Inggris)
SHOPS_N = [("THE RED LION", "mu_black", "th_gold"), ("FISH & CHIPS", "door_b", "mu_white"),
           ("NEWSAGENT", "door_g", "mu_white"), ("BAKERY", "mk_roof2", "nb_cream"), ("BARBERS", "mu_black", "mu_white"),
           ("CAFE", "door_g", "nb_cream"), ("UNITED FANZONE", "mu_red", "mu_white"), ("PHARMACY", "door_g", "mu_white"),
           ("BOOKMAKER", "door_b", "mu_gold"), ("FLORIST", "door_y", "mu_black"), ("BUTCHER", "mk_roof2", "mu_white"),
           ("THE QUEENS", "door_g", "th_gold"), ("TAILOR", "mu_black", "mu_white"), ("GROCER", "door_g", "mu_white")]
SHOPS_S = [("PIZZA", "mu_red", "mu_white"), ("CORNER SHOP", "door_b", "mu_white"), ("TEA ROOM", "door_g", "nb_cream"),
           ("SPORTS", "mu_black", "mu_red"), ("LAUNDERETTE", "door_b", "mu_white"), ("THE GRAPES", "mk_roof2", "th_gold"),
           ("DELI", "door_g", "mu_white"), ("CURRY HOUSE", "mu_red", "mu_gold"), ("POST OFFICE", "mu_red", "mu_white"),
           ("BARBERS", "door_b", "mu_white"), ("BAKERY", "door_y", "mu_black"), ("CAFE", "mu_black", "nb_cream"),
           ("NEWSAGENT", "door_g", "mu_white"), ("CHEMIST", "door_g", "mu_white")]


def high_street(seed=3):
    rnd = random.Random(seed)
    mb = W.MB("hs_shops")
    signs = []
    xs = sorted(Q.XS_W + Q.XS_E)
    for (row, fy, facing, lst) in (("n", Q.ROW_N, -1, SHOPS_N), ("s", Q.ROW_S, +1, SHOPS_S)):
        for k, x in enumerate(xs):
            label, sig, txt = lst[k % len(lst)]
            w, d = 10.6, 10.0
            h = rnd.choice((7.6, 7.6, 10.8))
            brick = rnd.choice(BRICKS)
            ya, yb = (fy, fy - facing * d) if facing < 0 else (fy - facing * d, fy)
            ya, yb = min(ya, yb), max(ya, yb)
            mb.box(x - w / 2, ya, G0, x + w / 2, yb, G0 + h, brick)
            mb.box(x - w / 2 - .1, ya - .1, G0 + h - .4, x + w / 2 + .1, yb + .1, G0 + h, "sill")
            mb.prism_x([(ya - .3, G0 + h - .1), (yb + .3, G0 + h - .1), ((ya + yb) / 2, G0 + h + 2.2)], x - w / 2 - .1,
                       x + w / 2 + .1, rnd.choice(("slate", "slate2")))
            f = fy + facing * .05
            mb.box(x - w / 2 + .3, f, G0, x + w / 2 - .3, f + facing * .1, G0 + 3.4, sig)            # muka toko
            mb.box(x - w / 2 + .7, f, G0 + .5, x + w / 2 - 2.4, f + facing * .14, G0 + 2.6, "ot_glass2")   # etalase
            mb.box(x + w / 2 - 2.0, f, G0, x + w / 2 - .8, f + facing * .14, G0 + 2.5, "door_k")
            mb.box(x - w / 2 + .3, f, G0 + 2.8, x + w / 2 - .3, f + facing * .22, G0 + 3.5, sig)       # papan
            mb.box(x - w / 2 + .2, f + facing * .2, G0 + 2.55, x + w / 2 - .2, f + facing * 1.6, G0 + 2.75, sig)  # awning
            nfl = int((h - 3.6) // 3.2)
            for fl in range(nfl):
                z = G0 + 4.2 + fl * 3.2
                for j in range(3):
                    wx = x - w / 2 + 1.8 + j * (w - 3.6) / 2
                    mb.box(wx - .75, f, z - .12, wx + .75, f + facing * .05, z + 1.9, "sill")
                    mb.box(wx - .62, f, z, wx + .62, f + facing * .09, z + 1.75, "win_mc")
            mb.box(x - .6, (ya + yb) / 2 - .5, G0 + h + .8, x + .6, (ya + yb) / 2 + .5, G0 + h + 2.6, "chim")
            rz = 0.0 if facing < 0 else math.pi
            signs.append(_text(f"hs_{row}{k}", label, (x - .1, f + facing * .25, G0 + 2.88), min(.5, 8.0 / (.64 * len(label))),
                               txt, .6, (math.pi / 2, 0, rz), .04))
    return mb.build(), signs


# ================================================================== DARATAN SELATAN: plaza stadion, parkir, Ship Canal, MediaCity
def south_land():
    g = W.MB("mu_land")
    g.box(WT.X0, YS, -1.0, XE, QUAY_Y + .1, G0 - .02, "pk_grass")
    g.box(-46, YS + 1.5, G0 - .02, 76, QUAY_Y + .2, G0 + .012, "ot_plaza")             # plaza stadion
    g.box(-6.0, QUAY_Y - 2, G0 - .02, 4.0, Q.BLV[1][0], G0 + .015, "pk_asph")            # Sir Matt Busby Way
    g.box(-148, YS + 3, G0 - .02, -50, QUAY_Y - 3, G0 + .01, "pk_asph")                 # parkir barat
    for x in range(-146, -52, 4):
        for y0 in (YS + 5, YS + 22, YS + 39):
            g.box(x, y0, G0 + .011, x + .12, y0 + 12, G0 + .02, "pk_line")
    g.box(WT.X0, YS + .2, G0 - .02, XE, YS + 2.6, G0 + .1, "sleeper")                    # rel kereta selatan
    for r in (YS + .9, YS + 1.9):
        g.box(WT.X0, r - .07, G0 + .1, XE, r + .07, G0 + .18, "rail")
    g.box(86, -172, G0 - .2, XE, -150, G0 + .04, "cn_water")                             # Manchester Ship Canal
    g.box(86, -150, G0 - .2, XE, -149, G0 + .32, "cn_edge")
    g.box(86, -173, G0 - .2, XE, -172, G0 + .32, "cn_edge")
    g.box(82, -149, G0 - .02, XE, QUAY_Y, G0 + .03, "ot_plaza")
    g.build()


def mediacity():
    mb = W.MB("md_city")
    spots = [(178, -134, 16, 10, 22, "of_glass"), (204, -132, 14, 12, 30, "dq_glass"), (230, -134, 18, 10, 18, "of_glass2"),
             (252, -130, 10, 12, 26, "bt_glass"), (100, -136, 12, 14, 16, "of_glass2"), (122, -130, 14, 10, 24, "of_glass"),
             (150, -128, 12, 12, 34, "bt_glass"), (166, -158, 0, 0, 0, "of_glass")]
    spots = [sp for sp in spots if sp[2] > 0]
    for (x, y, w, d, h, k) in spots:
        mb.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + h, k)
        _floors(mb, x - w / 2, y - d / 2, x + w / 2, y + d / 2, G0, G0 + h, 2.8, "of_frame")
    # jembatan pejalan kaki putih melengkung di atas kanal
    for i in range(12):
        t0, t1 = i / 12, (i + 1) / 12
        y0, y1 = -150 - 22 * t0, -150 - 22 * t1
        z0, z1 = G0 + 4 * math.sin(math.pi * t0), G0 + 4 * math.sin(math.pi * t1)
        mb.poly([(140, y0, z0), (143, y0, z0), (143, y1, z1), (140, y1, z1)], [(0, 1, 2, 3)], "ot_truss")
    return mb.build()


def fan_stream(n_frames, seed=6):
    """arus suporter berbaju merah di Sir Matt Busby Way & plaza menuju stadion."""
    rnd = random.Random(seed)
    out = []
    for g in range(2):
        mb = W.MB(f"mu_fans{g}")
        for k in range(320):
            if (k + g) % 2:
                continue
            side = rnd.choice((-1, 1))
            x = (-7.4 if side < 0 else 5.4) + rnd.uniform(-.8, .8)
            y = rnd.uniform(-116, -58)
            C.mini_person(mb, x, y, G0 + .12, rnd.uniform(.92, 1.08), rnd.choice(FAN_KEYS),
                          rnd.choice(("skin1", "skin2", "skin3")), "hair_blk")
        for k in range(300):
            if (k + g) % 2:
                continue
            a = rnd.uniform(-math.pi * .45, math.pi * .45)
            r = rnd.uniform(36, 46)
            x, y = STAD_C[0] + r * math.cos(a), STAD_C[1] + r * math.sin(a) * .8
            C.mini_person(mb, x, y, G0 + .02, rnd.uniform(.92, 1.08), rnd.choice(FAN_KEYS),
                          rnd.choice(("skin1", "skin2", "skin3")), "hair_blk")
        ob = mb.build()
        from scenes_nkh import anim
        anim(ob, "location", 1, max(2, n_frames), (0, 0, 0), (0, -5.0 - 2 * g, 0), "lin")
        out.append(ob)
    return out


def trees_park(seed=9):
    """taman kecil + pohon bulat musim dingin di beberapa sudut."""
    rnd = random.Random(seed)
    tr = W.MB("mu_trees")
    for (x0, y0, x1, y1, n) in ((-148, 112, -110, 150, 26), (164, -50, 200, -10, 18), (-90, 76, -80, 100, 6)):
        g = W.MB(f"mu_park{x0}")
        g.box(x0, y0, G0 - .02, x1, y1, G0 + .05, "pk_grass")
        g.build()
        for k in range(n):
            C.street_tree(tr, rnd.uniform(x0 + 2, x1 - 2), rnd.uniform(y0 + 2, y1 - 2), rnd.uniform(1.0, 1.4), rnd)
    return tr.build()


def church(loc=(-128.0, 160.0)):
    x, y = loc
    mb = W.MB("mu_church")
    mb.box(x - 4, y - 10, G0, x + 4, y + 10, G0 + 8, "th_stone2")
    mb.prism_y([(x - 4.4, G0 + 7.8), (x + 4.4, G0 + 7.8), (x, G0 + 12.5)], y - 10.3, y + 10.3, "th_roof")
    mb.box(x - 2.6, y - 14.6, G0, x + 2.6, y - 9.4, G0 + 16, "th_stone2")
    mb.cyl(x, y - 12, G0 + 16, G0 + 27, 2.8, "th_roof", n=8, r_top=0.0)
    return mb.build()


# ================================================================== KOTA
RES_ZONES = [  # (x0, y0, x1, y1) blok rumah teras
    (-149, -116, -107, -67), (-93, -116, -9, -67), (7, -116, 91, -67), (-149, -53, -107, -7), (-149, 9, -107, 101),
    (-93, 72, -9, 101), (163, -53, 261, -7), (-108, 113, 261, 195), (-93, -52, -9, -44), (7, -52, 91, -44),
]


def city_mun(n_frames, seed=3, people=True, crowd=True):
    Q.X1 = XE
    if GG.AVE_E not in Q.AVE:
        Q.AVE = tuple(Q.AVE) + (GG.AVE_E,)
    V.setup_day_light()
    sun = bpy.data.objects.get("sun")
    sun.rotation_euler = (math.radians(42), 0, math.radians(32))     # matahari dari tenggara: muka timur OT terang
    WT.base_plate()
    south_land()
    info = {}
    info["stadium"] = stadium_city(crowd=crowd)
    info["townhall"] = town_hall()
    info["market"] = xmas_market(n_frames)
    info["beetham"] = beetham()
    info["dsq"] = deansgate_sq()
    info["offices"] = offices()
    info["shops"], info["signs"] = high_street()
    info["mills"], info["chimneys"] = mills()
    info["boats"] = canal(n_frames)
    info["media"] = mediacity()
    info["church"] = church()
    info["terraces"] = []
    for i, z in enumerate(RES_ZONES):
        r = terrace_block(f"mu_terr{i}", *z, seed=40 + i)
        if r:
            info["terraces"].append(r)
    info["parks"] = trees_park()
    info["cars"] = Q.dressing(n_frames)
    for ob in [o for o in bpy.data.objects if o.name.startswith(("q_tm", "q_wk", "q_tc1_")) and o.parent is None]:
        for c in list(ob.children_recursive) + [ob]:
            bpy.data.objects.remove(c, do_unlink=True)
    info["trams"] = tram_line(n_frames)
    info["buses"] = buses(n_frames)
    info["fans"] = fan_stream(n_frames) if people else []
    WT.set_bg()
    return info
