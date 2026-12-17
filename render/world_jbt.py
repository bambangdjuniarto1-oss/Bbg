"""Dunia video "Paket BBQ malam tahun baru" (JBT): KOTA diorama luas MALAM TAHUN BARU, didominasi RUMAH WARGA
(±80% rumah, ±10% kantor, sisanya taman/ruko), dengan:
  - PERUMAHAN padat berderet saling berhadapan di gang; di gang keluarga BAKAR-BAKARAN (panggangan arang menyala,
    asap, jagung & sosis di atas bara); jendela rumah menyala hangat.
  - LAPAK JAGUNG pahlawan (tenda + gunungan jagung + timbangan) di depan toko FROZEN FOOD di Jalan UMKM, plus
    lapak jagung dadakan di sepanjang jalan; antrean pembeli.
  - RUMAH PENJUAL PAKET BBQ (spanduk OPEN PO, meja kardus paket) di gang perumahan.
  - MACET di boulevard (mobil berderet, lampu rem merah) — orang memilih di rumah.
  - KEMBANG API meledak berulang di atas kota (bola percikan berpendar) + bloom compositor.
Tanpa merek & tanpa tokoh nyata.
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
import world_idm as I  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_tpg as WT  # noqa: E402
import world_bpt as WB  # noqa: E402

G0, XE = WT.G0, WT.XE
RELABEL = {"ISTANA": "BALAI KOTA"}
LANES = (22.0, 42.0, 62.0, 82.0)                 # gang perumahan (sumbu x), rumah di y = lane ± 7
LOOKS = ("bapak", "hijab", "cewek", "cowok", "hijab2", "mahasiswa", "staf", "pekerja", "owner")

lp.PAL.update({
    "jb_corn": "#F2C230", "jb_corn2": "#DDA41C", "jb_husk": "#9CC25A", "jb_husk2": "#7AA646", "jb_burnt": "#8A5A22",
    "jb_sosis": "#C2452E", "jb_bakso": "#9C7A5E", "jb_coal": "#2A2624", "jb_ember": "#FF6A1E", "jb_grill": "#3B3E44",
    "jb_grate": "#8E9299", "jb_table": "#8A6A45", "jb_tent": "#D8342A", "jb_tent2": "#F4EFE6", "jb_box": "#C99A5E",
    "jb_box2": "#B5854A", "jb_win": "#FFD27A", "jb_lane": "#B9AE9C", "jb_lamp": "#FFE2A0", "jb_blue": "#1F4FA0",
    "jb_tag": "#FFF6E0", "jb_tail": "#FF2A2A", "jb_head": "#FFF2C8", "jb_scale": "#D8DCE2", "jb_lcd": "#7CFFB0",
    "fw_gold": "#FFC54A", "fw_red": "#FF4D5E", "fw_cyan": "#4DE3FF", "fw_pink": "#FF6BD6", "fw_green": "#7CFF6B",
    "fw_white": "#FFF4E0", "jb_sky": "#2A3466", "jb_cup": "#F4EFE6", "jb_tea": "#B5652A",
})
FW_KEYS = ("fw_gold", "fw_red", "fw_cyan", "fw_pink", "fw_green", "fw_white")


# ================================================================== bentuk dasar
def ellip(mb, cx, cy, cz, rx, ry, rz, key_):
    vs, fs = W._ico()
    mb.poly([(cx + x * rx, cy + y * ry, cz + z * rz) for x, y, z in vs], fs, key_)


def corn_mb(mb, x, y, z, s=1.0, axis="x", husk=True, burnt=False):
    """jagung bonggol (ellipsoid) rebah sepanjang axis; kelobot hijau di pangkal."""
    L_, r = .46 * s, .15 * s
    if axis == "x":
        ellip(mb, x, y, z + r, L_, r, r, "jb_burnt" if burnt else "jb_corn")
        if husk:
            ellip(mb, x - L_ * .95, y + r * .4, z + r * .8, L_ * .4, r * .55, r * .35, "jb_husk")
            ellip(mb, x - L_ * .9, y - r * .4, z + r * .9, L_ * .38, r * .5, r * .3, "jb_husk2")
    else:
        ellip(mb, x, y, z + r, r, L_, r, "jb_burnt" if burnt else "jb_corn")
        if husk:
            ellip(mb, x + r * .4, y - L_ * .95, z + r * .8, r * .55, L_ * .4, r * .35, "jb_husk")
            ellip(mb, x - r * .4, y - L_ * .9, z + r * .9, r * .5, L_ * .38, r * .3, "jb_husk2")


def corn3d(name, loc=(0, 0, 0), s=1.0, rot=(0, 0, 0), husk=True, burnt=False):
    """jagung detail untuk close-up: bonggol bergaris baris biji + ujung + 3 kelobot terkelupas. pivot tengah,
    panjang sepanjang z lokal."""
    mb = W.MB(name)
    h, r = 1.0 * s, .2 * s
    n = 9
    for i in range(n):
        z0 = -h / 2 + i * h / n
        rr = r * (1 - .25 * abs((i + .5) / n - .5) * 2) ** .5
        k = ("jb_burnt" if (burnt and i % 3 == 1) else ("jb_corn" if i % 2 == 0 else "jb_corn2"))
        mb.cyl(0, 0, z0, z0 + h / n, rr, k, n=12, r_top=rr)
    mb.cyl(0, 0, h / 2, h / 2 + .14 * s, r * .8, "jb_corn", n=12, r_top=.02 * s)
    mb.cyl(0, 0, -h / 2 - .2 * s, -h / 2, .06 * s, "jb_husk2", n=8)
    if husk:
        for k in range(3):
            a = k * 2 * math.pi / 3
            cx, cy = math.cos(a), math.sin(a)
            vs = [(cx * r * .9, cy * r * .9, -h / 2), (cx * r * 1.6 - cy * .14 * s, cy * r * 1.6 + cx * .14 * s, -h * .05),
                  (cx * r * 2.1, cy * r * 2.1, h * .12), (cx * r * 1.6 + cy * .14 * s, cy * r * 1.6 - cx * .14 * s, -h * .05)]
            mb.poly(vs, [(0, 1, 2, 3)], "jb_husk" if k % 2 else "jb_husk2")
    ob = mb.build(loc)
    ob.rotation_euler = rot
    return ob


def grill_mb(mb, x, y, z, s=1.0, food=True, rnd=None):
    """panggangan arang: kaki, bak, bara menyala (jb_ember), jeruji, jagung & sosis di atas."""
    rnd = rnd or random.Random(1)
    w, d, h = 1.3 * s, .55 * s, .78 * s
    for sx in (-1, 1):
        for sy in (-1, 1):
            mb.box(x + sx * w * .42 - .03 * s, y + sy * d * .35 - .03 * s, z, x + sx * w * .42 + .03 * s,
                   y + sy * d * .35 + .03 * s, z + h, "jb_grill")
    mb.box(x - w / 2, y - d / 2, z + h, x + w / 2, y + d / 2, z + h + .22 * s, "jb_grill")
    mb.box(x - w / 2 + .06 * s, y - d / 2 + .06 * s, z + h + .16 * s, x + w / 2 - .06 * s, y + d / 2 - .06 * s,
           z + h + .21 * s, "jb_ember")
    for k in range(7):
        xx = x - w / 2 + .1 * s + k * (w - .2 * s) / 6
        mb.box(xx - .012 * s, y - d / 2, z + h + .24 * s, xx + .012 * s, y + d / 2, z + h + .26 * s, "jb_grate")
    if food:
        for k in range(3):
            corn_mb(mb, x - w * .3 + k * w * .3, y - .1 * s, z + h + .25 * s, .62 * s, "y", husk=False,
                    burnt=rnd.random() < .4)
        for k in range(2):
            mb.box(x - w * .42 + k * w * .5, y + .12 * s, z + h + .26 * s, x - w * .12 + k * w * .5, y + .2 * s,
                   z + h + .33 * s, "jb_sosis")


def table_mb(mb, x0, y0, x1, y1, z, h=.85, key_="jb_table"):
    for xx in (x0 + .08, x1 - .14):
        for yy in (y0 + .08, y1 - .14):
            mb.box(xx, yy, z, xx + .06, yy + .06, z + h, key_)
    mb.box(x0, y0, z + h, x1, y1, z + h + .08, key_)


def corn_heap(mb, cx, cy, z, w, d, layers=4, s=.9, rnd=None):
    """gunungan jagung bertingkat (piramida)."""
    rnd = rnd or random.Random(3)
    for lv in range(layers):
        ww, dd = w * (1 - lv * .2), d * (1 - lv * .22)
        nx, ny = max(1, int(ww / (.92 * s))), max(1, int(dd / (.32 * s)))
        for i in range(nx):
            for j in range(ny):
                x = cx - ww / 2 + (i + .5) * ww / nx + rnd.uniform(-.05, .05)
                y = cy - dd / 2 + (j + .5) * dd / ny
                corn_mb(mb, x, y, z + lv * .26 * s, s * rnd.uniform(.9, 1.05), "x", husk=rnd.random() < .7)


def paket_mb(mb, x, y, z, s=1.0):
    """kardus paket (badan + garis lakban)."""
    w, d, h = 1.0 * s, .7 * s, .55 * s
    mb.box(x - w / 2, y - d / 2, z, x + w / 2, y + d / 2, z + h, "jb_box")
    mb.box(x - .08 * s, y - d / 2 - .005, z, x + .08 * s, y + d / 2 + .005, z + h + .005, "jb_box2")


def paket3d(name, loc=(0, 0, 0), s=1.0, rot_z=0.0, em=.7, open_=False):
    """kardus PAKET BBQ bertekstur (label di muka -y). pivot dasar-tengah."""
    w, d, h = 1.0 * s, .7 * s, .7 * s
    mb = W.MB(name)
    mb.box(-w / 2, -d / 2, 0, w / 2, d / 2, h, "jb_box")
    if open_:
        mb.box(-w / 2, -d / 2 - .3 * s, h - .02, w / 2, -d / 2, h, "jb_box2")
        mb.box(-w / 2, d / 2, h - .02, w / 2, d / 2 + .3 * s, h, "jb_box2")
    else:
        mb.box(-w / 2 - .01, -d / 2 - .01, h, w / 2 + .01, d / 2 + .01, h + .03 * s, "jb_box2")
    ob = mb.build(loc)
    fp = G.img_plane(name + "_f", "paket_jbt", w=w * .94, loc=(0, -d / 2 - .006, h * .05), em=em)
    fp.parent = ob
    ob.rotation_euler.z = rot_z
    return ob


# ================================================================== PERUMAHAN (dominan)
def perumahan(seed=41):
    """deret rumah saling berhadapan di gang (LANES); ±10% blok jadi kantor menengah; zona balai kota dikosongkan.
    Return list rumah {x, y, face(+1 menghadap +y | -1), front(x,y)}."""
    rnd = random.Random(seed)
    walls = ("wall_cream2", "wall_peach", "wall_beige", "laundry_wall", "wall_cream2")
    roofs = ("roof_orange", "roof_brown", "roof_orange")
    ic = WT.ISTANA_C
    keep = [(ic[0] - 27, 8, ic[0] + 27, 60)]
    lane = W.MB("jb_lanes")
    off = W.MB("jb_offices")
    houses = []
    k = 0
    for yl in LANES:
        lane.box(WT.X0 + 2, yl - 2.3, G0 - .01, 148, yl + 2.3, G0 + .03, "jb_lane")
        for x0 in range(-146, 148, 32):                     # blok 4 rumah; sebagian jadi kantor
            office = rnd.random() < .11 and abs(x0) > 20
            for side in (-1, 1):                              # -1: deret selatan menghadap +y; +1: deret utara
                y = yl + side * 7.0
                if office:
                    xs = [x0 + 8, x0 + 24]
                    for xc in xs:
                        if any(a0 - 5 < xc < a1 + 5 for a0, a1 in Q.AVE) or any(
                                a < xc < c and b < y < dd for a, b, c, dd in keep):
                            continue
                        w_, d_, h_ = rnd.uniform(9, 12), rnd.uniform(8, 9.5), rnd.uniform(14, 30)
                        off.box(xc - w_ / 2, y - d_ / 2, G0, xc + w_ / 2, y + d_ / 2, G0 + h_,
                                rnd.choice(("ct_glass", "ct_glass2", "ct_con", "ct_white")))
                        for z in range(4, int(h_) - 1, 4):
                            off.box(xc - w_ / 2 - .05, y - d_ / 2 - .05, G0 + z, xc + w_ / 2 + .05, y + d_ / 2 + .05,
                                    G0 + z + .3, "ct_con")
                    continue
                for i in range(4):
                    x = x0 + 4 + i * 8
                    if x > 146 or any(a0 - 3.5 < x < a1 + 3.5 for a0, a1 in Q.AVE):
                        continue
                    if any(a < x < c and b < y < dd for a, b, c, dd in keep):
                        continue
                    mb, h = T.house(f"jh{k}", rnd.uniform(5.6, 6.6), rnd.uniform(5.4, 6.0), rnd, rnd.choice(walls),
                                    rnd.choice(roofs))
                    mb.build((x + rnd.uniform(-.3, .3), y, G0 - T.Z), 0.0 if side > 0 else math.pi)
                    houses.append({"x": x, "y": y, "face": -side, "front": (x, yl - side * 1.2)})
                    k += 1
    lane.build()
    off.build()
    lamps = W.MB("jb_lanelamps")
    for yl in LANES:
        for x in range(-140, 146, 24):
            if any(a0 - 3 < x < a1 + 3 for a0, a1 in Q.AVE):
                continue
            lamps.box(x - .06, yl + 2.0, G0, x + .06, yl + 2.12, G0 + 3.6, "kp_pole")
            lamps.box(x - .22, yl + 1.7, G0 + 3.5, x + .22, yl + 2.2, G0 + 3.68, "jb_lamp")
    V.glow(lamps.build(), {"jb_lamp": 4.0})
    return houses


def perumahan_e(seed=43):
    """kawasan timur (bekas zona pabrik) juga jadi perumahan."""
    rnd = random.Random(seed)
    walls = ("wall_cream2", "wall_peach", "wall_beige", "laundry_wall")
    k = 0
    for y in range(int(GG.FAC_Y0) + 5, int(GG.FAC_Y1) - 2, 10):
        for x in range(int(GG.FAC_X0) + 5, int(GG.FAC_X1) - 2, 8):
            if rnd.random() < .08:
                continue
            mb, h = T.house(f"jx{k}", rnd.uniform(5.4, 6.4), rnd.uniform(5.4, 6.2), rnd, rnd.choice(walls),
                            rnd.choice(("roof_orange", "roof_brown")))
            mb.build((x + rnd.uniform(-.4, .4), y, G0 - T.Z), 0.0 if (y // 10) % 2 else math.pi)
            k += 1


# ================================================================== BAKAR-BAKARAN DI GANG
def bbq_lanes(houses, n_frames, people=True, focus=(-60.0, 60.0), seed=7):
    """panggangan di depan ±40% rumah (satu objek gabungan, bara menyala); di zona fokus: asap + keluarga."""
    rnd = random.Random(seed)
    mb = W.MB("jb_grills")
    spots = []
    for h in houses:
        if rnd.random() > .42:
            continue
        x, y = h["front"]
        gx = x + rnd.uniform(-1.6, 1.6)
        grill_mb(mb, gx, y, G0, 1.0, True, rnd)
        spots.append((gx, y, h))
    ob = mb.build()
    V.glow(ob, {"jb_ember": 6.0})
    fams = []
    k = 0
    for (gx, y, h) in spots:
        if not (focus[0] < gx < focus[1]):
            continue
        WT.smoke_puffs(f"jb_sm{k}", (gx, y, G0 + 1.3), n_frames, 3, k, .9)
        if people and k < 22:
            side = 1 if h["face"] > 0 else -1          # rumah menghadap +y -> keluarga di sisi rumah (y lebih kecil)
            for j in range(3 if k % 2 else 2):
                px = gx + (-1.3 + j * 1.3)
                py = y - side * 1.1 + (.25 if j == 1 else 0)
                rot = 0.0 if side < 0 else math.pi
                p = L.character(f"jb_f{k}_{j}", LOOKS[(k * 3 + j) % len(LOOKS)], (px, py, G0 + .1), rot,
                                s=L.CH_S * (.72 if j == 2 else 1.0))
                if j == 0:                                  # mengipas bara
                    for f in range(1, n_frames + 1, 5):
                        p["armR"].rotation_euler = (-1.2 - .35 * math.sin(f * .7 + k), 0, .2)
                        p["armR"].keyframe_insert("rotation_euler", frame=f)
                elif j == 2:
                    L.pose(p, "cheer")
                fams.append(p)
        k += 1
    return {"spots": spots, "fams": fams, "obj": ob}


def lane_kids(n_frames, people=True, seed=9):
    if not people:
        return []
    rnd = random.Random(seed)
    out = []
    for k in range(10):
        yl = LANES[k % len(LANES)]
        x0 = rnd.uniform(-120, 110)
        p = L.character(f"jb_kid{k}", LOOKS[k % 6], (x0, yl + rnd.uniform(-.6, .6), G0 + .1), 0.0, s=L.CH_S * .7)
        L.walk_to(p, [(x0, yl), (x0 + 14, yl), (x0 + 3, yl)], 1 + 5 * k, speed=3.0, period=12)
        out.append(p)
    return out


def seller_house(houses, n_frames, people=True, near=(34.0, 22.0)):
    """rumah penjual PAKET BBQ: spanduk OPEN PO di pagar, meja penuh kardus paket, penjual + pembeli."""
    hs = sorted([h for h in houses if h["face"] < 0], key=lambda h: abs(h["x"] - near[0]) + abs(h["y"] - near[1] - 7))
    h = hs[0]
    x, y = h["x"], h["y"]
    fy = y - 3.0 - 1.7                                   # muka teras (rumah menghadap -y)
    mb = W.MB("jb_seller")
    table_mb(mb, x - 2.4, fy - 1.6, x + 2.4, fy - .5, G0)
    for i in range(4):
        for j in range(2):
            paket_mb(mb, x - 1.8 + i * 1.2, fy - 1.05, G0 + .93 + j * .56, .95)
    ob = mb.build()
    ban = G.img_plane("jb_ban_po", "ban_po", w=4.6, loc=(x, fy - .3, G0 + 2.05), em=.9)
    stack = []
    for k in range(3):
        stack.append(paket3d(f"jb_sp{k}", (x + 3.4, fy - 1.2, G0 + .1 + k * .72), 1.0, .1 * k))
    sel = None
    if people:
        sel = L.character("jb_seller_p", "hijab", (x - .6, fy - .3, G0 + .1), 0.0, hold="phone")
        b1 = L.character("jb_buyer0", "bapak", (x + 6, fy - 4.0, G0 + .1), 0.0)
        L.walk_to(b1, [(x + 6, fy - 4.0), (x + .8, fy - 2.4), (x + .8, fy - 2.4), (x - 7, fy - 4.2)], 1, speed=1.3)
    return {"x": x, "y": y, "face": (x, fy, G0), "table": (x, fy - 1.05, G0 + 1.2), "obj": ob, "ban": ban,
            "stack": stack, "seller": sel}


# ================================================================== LAPAK JAGUNG
def corn_stall(name, x, y, rot=0.0, s=1.0, seed=1, n_frames=120, people=True, buyers=1, banner=True):
    """tenda lapak jagung (muka ke -y lokal): atap belang merah-putih, meja + gunungan jagung, karung, timbangan."""
    rnd = random.Random(seed)
    root = WT._root(name + "_root", (x, y, 0), rot)
    mb = W.MB(name)
    w, d = 5.0 * s, 3.0 * s
    for sx in (-1, 1):
        for sy in (-1, 1):
            mb.box(sx * w / 2 - .06, sy * d / 2 - .06, G0, sx * w / 2 + .06, sy * d / 2 + .06, G0 + 2.7 * s, "kp_pole")
    nst = 8
    for i in range(nst):
        x0 = -w / 2 - .2 + i * (w + .4) / nst
        mb.prism_y([(x0, G0 + 2.7 * s), (x0 + (w + .4) / nst, G0 + 2.7 * s), (x0 + (w + .4) / nst, G0 + 3.3 * s),
                    (x0, G0 + 3.3 * s)], -d / 2 - .3, d / 2 + .3, "jb_tent" if i % 2 == 0 else "jb_tent2")
        mb.box(x0, -d / 2 - .32, G0 + 2.45 * s, x0 + (w + .4) / nst, -d / 2 - .28, G0 + 2.72 * s,
               "jb_tent" if i % 2 == 0 else "jb_tent2")
    table_mb(mb, -w / 2 + .2, -d / 2 + .2, w / 2 - .2, d / 2 - .6, G0, .8 * s)
    corn_heap(mb, 0, -.2 * s, G0 + .88 * s, w - .7, d - 1.2, 4, .92 * s, rnd)
    for k in range(3):                                   # karung jagung di samping
        xx = w / 2 + .5 + k * .2
        L.rbox(mb, xx - .4, -d / 2 + .6 + k * .85, G0, xx + .4, -d / 2 + 1.3 + k * .85, G0 + .9, "rk_sack" if "rk_sack" in lp.PAL else "jb_tent2", c=.1)
        corn_mb(mb, xx, -d / 2 + .95 + k * .85, G0 + .9, .8, "x")
    mb.box(-w / 2 + .3, -d / 2 - .1, G0 + .88 * s, -w / 2 + .9, -d / 2 + .4, G0 + 1.05 * s, "jb_scale")
    mb.box(-w / 2 + .35, -d / 2 - .12, G0 + .9 * s, -w / 2 + .85, -d / 2 - .1, G0 + 1.02 * s, "jb_lcd")
    ob = mb.build()
    ob.parent = root
    V.glow(ob, {"jb_lcd": 2.0})
    lb = W.MB(name + "_bulb")                              # lampu bohlam di tenda
    for k in range(4):
        lb.sphere(-w / 2 + .6 + k * (w - 1.2) / 3, -d / 2 + .1, G0 + 2.55 * s, .12, "jb_lamp")
    lbo = lb.build()
    lbo.parent = root
    V.glow(lbo, {"jb_lamp": 8.0})
    ban = None
    if banner:
        ban = G.img_plane(name + "_ban", "ban_jagung", w=w * .9, loc=(0, -d / 2 - .34, G0 + 2.72 * s), em=.9)
        ban.parent = root
    out = {"root": root, "obj": ob, "ban": ban}
    if people:
        sel = L.character(name + "_sel", "bapak", (0, d / 2 - .2, G0 + .1), 0.0)
        sel["body"].parent = root
        out["seller"] = sel
        for k in range(buyers):
            bx = -w / 2 - 3 + k * 1.4
            p = L.character(f"{name}_b{k}", LOOKS[(seed + k) % len(LOOKS)], (bx, -d / 2 - 1.6, G0 + .1), math.pi,
                            hold="basket" if k % 2 else None)
            p["body"].parent = root
            p["body"].location = (bx, -d / 2 - 1.6 - k * .3, G0 + .1)
    return out


def hero_shop(name, cx, rnd):
    """toko FROZEN FOOD (pahlawan) + lapak jagung besar di plaza depannya."""
    s = Q.shop(name, "frozen", cx, -1, rnd, floors=2)
    s["kind"] = "jb_hero"
    s["cx"] = cx
    return s


def hero_stall(hero, n_frames, people=True):
    cx = hero["cx"]
    y = Q.ROW_N - 4.4
    st = corn_stall("jb_hs", cx - 1.0, y, 0.0, 1.35, 5, n_frames, people, buyers=0)
    q = []
    if people:
        for k in range(5):                                # antrean pembeli silih berganti
            x0 = cx - 16 + k * 2.6
            p = L.character(f"jb_q{k}", LOOKS[(k * 2 + 1) % len(LOOKS)], (x0, y - 4.6, G0 + .1), 0.0,
                            hold="basket" if k % 2 else None)
            L.walk_to(p, [(x0, Q.UMKM[1] + 1.2), (cx - 1.0 + (k - 2) * .9, y - 3.0), (cx - 1.0 + (k - 2) * .9, y - 3.0),
                          (cx + 16 + k, Q.UMKM[1] + 1.2)], 1 + k * 26, speed=1.4)
            q.append(p)
    fz = W.MB("jb_freezer")                             # freezer frozen food di teras toko
    for k in range(2):
        x0 = cx + 3.4 + k * 1.9
        fz.box(x0, Q.ROW_N - 2.2, G0 + .1, x0 + 1.7, Q.ROW_N - 1.2, G0 + 1.0, "q_white")
        fz.box(x0 + .1, Q.ROW_N - 2.22, G0 + .6, x0 + 1.6, Q.ROW_N - 2.2, G0 + .95, "jb_blue")
    fz.build()
    return {"stall": st, "queue": q, "c": (cx - 1.0, y, G0 + 1.4)}


def dadakan_stalls(n_frames, hero_cx, people=True):
    """lapak jagung dadakan di sepanjang trotoar selatan Jalan UMKM."""
    out = []
    xs = [hero_cx - 52, hero_cx - 34, hero_cx + 22, hero_cx + 40, hero_cx + 70, hero_cx - 80]
    for k, x in enumerate(xs):
        if not (Q.UX[0] + 6 < x < Q.UX[1] - 6) or any(a0 - 5 < x < a1 + 5 for a0, a1 in Q.AVE):
            continue
        out.append(corn_stall(f"jb_ds{k}", x, Q.ROW_S + 4.2, math.pi, .9, 11 + k, n_frames, people and k < 4,
                              buyers=1, banner=k % 2 == 0))
    return out


# ================================================================== MACET
def macet(n_frames, x0=-146.0, x1=150.0, seed=12):
    """boulevard utara padat mobil merayap dua arah; lampu rem merah & lampu depan menyala."""
    rnd = random.Random(seed)
    b0, b1 = Q.BLV[0]
    li = W.MB("jb_carlights")
    cars = []
    k = 0
    for lane, dirn in ((b0 + 2.2, 1), (b1 - 2.2, -1)):
        x = x0 + rnd.uniform(0, 3)
        while x < x1:
            if any(a0 - 4 < x < a1 + 4 for a0, a1 in Q.AVE):
                x += 6.2
                continue
            if rnd.random() < .82:
                cr = R.car(f"jb_jam{k}", (x, lane, G0), 0 if dirn > 0 else math.pi, rnd.choice(R.CAR_COLS), .9)
                sp = rnd.uniform(.25, .6)
                for f in (1, n_frames):
                    cr.location.x = x + dirn * sp * (f - 1) / 30
                    cr.keyframe_insert("location", frame=f)
                rear, front = x - dirn * 2.55, x + dirn * 2.5
                for sy in (-.62, .62):
                    li.box(rear - .06, lane + sy - .14, G0 + .75, rear + .06, lane + sy + .14, G0 + .95, "jb_tail")
                    li.box(front - .06, lane + sy - .14, G0 + .6, front + .06, lane + sy + .14, G0 + .78, "jb_head")
                cars.append(cr)
                k += 1
            x += rnd.uniform(5.6, 6.6)
    lo = li.build()
    V.glow(lo, {"jb_tail": 6.0, "jb_head": 5.0})
    return {"cars": cars, "lights": lo}


# ================================================================== KEMBANG API
def firework(name, loc, n_frames, f0, per, key_, r=6.0, n=44, seed=0, launch=True):
    """bola percikan berpendar: meluncur dari bawah, meledak (skala 0->1), percikan turun & padam; berulang."""
    rnd = random.Random(seed)
    mb = W.MB(name)
    ga = math.pi * (3 - math.sqrt(5))
    for k in range(n):
        zz = 1 - 2 * (k + .5) / n
        rr = math.sqrt(1 - zz * zz)
        a = k * ga
        dx, dy, dz = rr * math.cos(a), rr * math.sin(a), zz
        mb.sphere(dx * r, dy * r, dz * r, .26 * r / 6, key_)
        mb.sphere(dx * r * .74, dy * r * .74, dz * r * .74, .16 * r / 6, key_)
        mb.sphere(dx * r * .5, dy * r * .5, dz * r * .5, .1 * r / 6, key_)
    ob = mb.build(loc)
    V.glow(ob, {key_: 14.0})
    tr = None
    if launch:
        tm = W.MB(name + "_tr")
        tm.sphere(0, 0, 0, .3, key_, sz=.9)
        tr = tm.build((loc[0], loc[1], G0 + 6))
        V.glow(tr, {key_: 10.0})
    x, y, z = loc
    ob.scale = (.001,) * 3
    ob.keyframe_insert("scale", frame=1)
    if tr:
        tr.scale = (.001,) * 3
        tr.keyframe_insert("scale", frame=1)
    fb = f0
    while fb - 16 < n_frames:
        if tr and fb - 16 > 1:
            for f, zz, sc in ((fb - 17, G0 + 6, .001), (fb - 16, G0 + 6, 1.0), (fb, z, 1.0), (fb + 1, z, .001)):
                tr.location = (x, y, zz)
                tr.scale = (sc,) * 3
                tr.keyframe_insert("location", frame=f)
                tr.keyframe_insert("scale", frame=f)
        for f, sc, dz in ((fb, .001, 0), (fb + 1, .12, 0), (fb + 8, 1.0, 0), (fb + 22, 1.12, -1.8), (fb + 28, .001, -2.6)):
            if f < 1:
                continue
            ob.scale = (sc,) * 3
            ob.location = (x, y, z + dz)
            ob.keyframe_insert("scale", frame=f)
            ob.keyframe_insert("location", frame=f)
        fb += per + rnd.randrange(0, 12)
    return ob


FW_SPOTS = [(-110, 70, 46), (-60, 88, 56), (-10, 60, 42), (40, 84, 58), (90, 64, 48), (130, 90, 54),
            (-130, 30, 40), (20, 34, 36), (70, 28, 44), (200, 60, 50), (230, 20, 42), (-80, -80, 38),
            (30, -90, 44), (120, -80, 40), (-30, 110, 62), (160, 110, 56)]


def fireworks(n_frames, spots=FW_SPOTS, seed=21, r=6.5):
    rnd = random.Random(seed)
    out = []
    for k, (x, y, z) in enumerate(spots):
        out.append(firework(f"jb_fw{k}", (x, y, z), n_frames, 4 + rnd.randrange(0, 50), 46,
                            FW_KEYS[k % len(FW_KEYS)], r * rnd.uniform(.8, 1.25), 44, k))
    return out


# ================================================================== MALAM
def night_light(sun_e=1.1, sky="#2A3466", sky_str=.55, bg="#141A36", bg_str=.9):
    sun = bpy.data.objects.get("sun")
    sun.data.energy = sun_e
    sun.data.color = (.66, .74, 1.0)
    sun.data.angle = math.radians(6)
    sun.rotation_euler = (math.radians(48), 0, math.radians(-30))
    w = bpy.context.scene.world
    bgs = [n for n in w.node_tree.nodes if n.type == "BACKGROUND"]
    for k, b in enumerate(bgs):
        b.inputs["Color"].default_value = lp.hex_rgba(sky if k == 0 else bg)
        b.inputs["Strength"].default_value = sky_str if k == 0 else bg_str
    warm = V.area("jb_warm", (20, -60, 60), (0, 0, 0), 60000.0, 80.0, (1.0, .7, .45))
    return warm


def light_windows(strength=1.5):
    """semua kaca jendela rumah/toko menyala kuning hangat."""
    win = lp.mat("jb_win", emission=strength)
    for ob in bpy.data.objects:
        if ob.type != "MESH":
            continue
        me = ob.data
        for i, m in enumerate(me.materials):
            if m and (m.name.startswith("m_glass2_") or m.name.startswith("m_q_win_") or m.name.startswith("m_win_")):
                me.materials[i] = win


def bloom(strength=.55, size=.5, threshold=1.0):
    """bloom compositor (Blender 5): pendar kembang api, bara, lampu."""
    sc = bpy.context.scene
    sc.render.compositor_device = "CPU"
    ng = bpy.data.node_groups.new("jb_comp", "CompositorNodeTree")
    sc.compositing_node_group = ng
    rl = ng.nodes.new("CompositorNodeRLayers")
    gl = ng.nodes.new("CompositorNodeGlare")
    try:
        gl.inputs["Type"].default_value = "Bloom"
    except (TypeError, ValueError):
        gl.inputs["Type"].default_value = "BLOOM"
    gl.inputs["Threshold"].default_value = threshold
    gl.inputs["Strength"].default_value = strength
    gl.inputs["Size"].default_value = size
    out = ng.nodes.new("NodeGroupOutput")
    ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    ng.links.new(rl.outputs["Image"], gl.inputs["Image"])
    ng.links.new(gl.outputs["Image"], out.inputs[0])
    return gl


# ================================================================== KOTA
def city_jbt(n_frames, seed=3, people=True, fw=True, focus=(-60.0, 60.0)):
    Q.X1 = XE
    if GG.AVE_E not in Q.AVE:
        Q.AVE = tuple(Q.AVE) + (GG.AVE_E,)
    Q.KINDS["frozen"] = ("FROZEN FOOD", "jb_blue", "q_white")
    Q.ROW_N_KINDS[WT.HERO_IDX] = "kopikenangan"
    Q.kk_outlet = hero_shop
    orig = WT._text
    WT._text = lambda name, body, *a, **k: orig(name, RELABEL.get(body, body), *a, **k)
    try:
        V.setup_day_light()
        WT.base_plate()
        cap = W.MB("jb_xcap")                        # tutup aspal perempatan (kotak aspal tumpang-tindih -> hitam)
        for (a0, a1) in Q.AVE:
            for (b0, b1) in tuple(Q.BLV) + (WT.NROAD,):
                cap.box(a0, b0, G0 + .002, a1, b1, G0 + .006, "pk_asph")
            cap.box(a0, Q.UMKM[0], G0 + .007, a1, Q.UMKM[1], G0 + .01, "pk_asph")
        cap.build((0, 0, 0))
        info = {"istana": WT.istana()}
        info["shops"] = Q.umkm_street(n_frames, people=people)
        info["hero"] = [s for s in info["shops"] if s.get("kind") == "jb_hero"][0]
        og = WT.gorengan_pile
        WT.gorengan_pile = lambda mb, x0, x1, y0, y1, z, rnd, n=6: [corn_mb(mb, x0 + .2 + k * .35, (y0 + y1) / 2, z,
                                                                            .5, "y", burnt=k % 2 == 0) for k in range(3)]
        WT.lesehan_plaza(info["shops"], info["hero"], people)
        WT.gorengan_pile = og
        WK.ruko_back(info["hero"]["cx"])
        info["houses"] = perumahan()
        perumahan_e()
        WT.kampung_s()
        WT.kampung_e()
        info["port"] = WT.port_tpg(n_frames, people)
        info["tugs"] = I.tugboats(n_frames)
        info["hills"], _ = WT.clove_hills(n_frames, False)
        info["cars"] = Q.dressing(n_frames)
        for ob in [o for o in bpy.data.objects if o.name.startswith(("q_tc0_", "q_tm0_")) and o.parent is None]:
            WK._remove_tree(ob)
        WT._clear_lamps(info["hero"]["cx"])
        info["stall"] = hero_stall(info["hero"], n_frames, people)
        info["dadakan"] = dadakan_stalls(n_frames, info["hero"]["cx"], people)
        info["bbq"] = bbq_lanes(info["houses"], n_frames, people, focus)
        info["seller"] = seller_house(info["houses"], n_frames, people)
        info["kids"] = lane_kids(n_frames, people)
        info["jam"] = macet(n_frames)
        info["ojol"] = WK.ojol_traffic(n_frames, n=10)
        info["fw"] = fireworks(n_frames) if fw else []
        WT.set_bg("#141A36", .8)
        night_light()
        light_windows()
        bloom()
    finally:
        WT._text = orig
    return info


def studio(c=(0, 0, 2.4), s=1.5, plat_r=6.8, theme="night"):
    """panggung tebal non-neon bertema malam tahun baru (navy + oranye bara + krem + emas)."""
    if theme != "night":
        return WB.studio(c, s, plat_r, theme)
    out = WB.studio(c, s, plat_r, "power")
    lp.PAL.update({"ts_b1": "#22306A", "ts_b2": "#E07A2E", "ts_b3": "#F2EBDD", "ts_b4": "#3A2148", "ts_rim": "#F2B33D"})
    for ob in (out["floor"], out["back"]):
        me = ob.data
        for i, m in enumerate(me.materials):
            if m is None:
                continue
            k = m.name.split("_", 1)[1].rsplit("_", 1)[0]
            em = float(m.name.rsplit("_", 1)[1])
            if k in ("ts_b1", "ts_b2", "ts_b3", "ts_b4", "ts_rim"):
                me.materials[i] = lp.mat(k, emission=em)
    return out
