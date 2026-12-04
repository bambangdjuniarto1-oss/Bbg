"""Dunia video "Rp400 miliar muter di Bandung tiap Persib main" (EKP, seri Persib).
Kota BANDUNG diorama PALING LUAS di seri Persib (464 x 376 m): kota HDH + cincin selatan baru
  - GBLA hari laga: antrean bobotoh berliku di plaza (pagar pembatas), arus bobotoh di trotoar, cincin PKL
    (tenda & gerobak) di tepi plaza, parkir motor.
  - Selatan (boulevard baru): deret KAFE & WARKOP "Margahayu" (fasad Illume Coffee mini + spanduk NOBAR) dan
    perumahan warga di belakangnya.
Set berdiri sendiri (diorama terpotong, lantai z=0, skala karakter CH_S):
  - gbla_outer : muka stadion (fasad jaring biru + rangka perak), gerbang, pagar, PKL (baso, cilok, kopi, seblak,
                 lapak jersey) + bobotoh antre & jajan.
  - cafe_street: MALAM — fasad ILLUME COFFEE (beton abu 2 lantai, jendela bingkai putih, papan hitam bercahaya
                 "illume COFFEE" + ikon bohlam, lampu dinding atas-bawah, teras meja bundar putih + kursi hitam,
                 pagar jaring hitam, motor klasik merah, pohon), warkop nobar (terpal, renceng sachet, TV,
                 bangku) dan toko grosir kopi; jalan + motor.
  - illume_in  : interior industrial (rangka baja hitam, atap logam gelap, lampu sangkar, kipas plafon, pipa
                 hitam + bohlam di dinding beton, meja kayu kaki besi, mezanin pagar jaring, tangga, dracaena),
                 layar nobar + bobotoh duduk, meja bar + papan kapur menu.
  - gang_nobar : MALAM — gang perumahan, layar tancap nobar, warga di kursi plastik & tikar, ruang tamu terbuka
                 (keluarga di sofa depan TV), lampu untai.
Nama & tampilan Illume Coffee atas permintaan pemilik konten (kafe yang ia kirim)."""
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
import world_ojl as OJ  # noqa: E402
import world_prk as R  # noqa: E402
import world_psb as P  # noqa: E402
import world_tahu as T  # noqa: E402
import world_vap as V  # noqa: E402
import world_bdg as B  # noqa: E402
import world_hdh as D  # noqa: E402

G0 = B.G0
EXT = (-232.0, -240.0, 232.0, 136.0)
SOUTH = (-166.0, -158.0)                 # boulevard baru (selatan kampung_ext)
CAFE_ROW = -172.0                         # muka deret kafe (menghadap +y ke boulevard)
ILLUME_X = -40.0

lp.PAL.update({
    "il_con": "#8E9196", "il_con2": "#7C8085", "il_con3": "#A3A6AA", "il_frame": "#F4F4F2", "il_black": "#141518",
    "il_sign": "#FFE7B0", "il_glass": "#E8B771", "il_glass_dk": "#2A2722", "il_mesh": "#1A1B1E", "il_table": "#F2F2EF",
    "il_wood": "#8A5A34", "il_wood2": "#6E4628", "il_steel": "#1E2024", "il_roof": "#2A2C31", "il_floor": "#5E5A55",
    "il_bulb": "#FFD48A", "il_moto": "#B3191E", "il_chrome": "#C9CDD2", "il_leaf": "#3E7A3A", "il_leaf2": "#5C9A3E",
    "il_pot": "#2B2B2E", "il_counter": "#2E2B28", "il_screen": "#101216",
    "wk_tarp": "#1F56E8", "wk_tarp2": "#F2F2F2", "wk_wood": "#A0703F", "wk_shelf": "#7A5532", "wk_tin": "#BFC4CA",
    "sc_r": "#E3262F", "sc_y": "#F5B402", "sc_b": "#1F56E8", "sc_g": "#18A050", "sc_w": "#F4F4F2", "sc_k": "#6B3A1E",
    "pl_chair": "#D7262F", "pl_chair2": "#1F56E8", "pl_chair3": "#2BA84A", "tikar": "#C9A46A", "tikar2": "#A9472E",
    "sofa": "#5B6474", "sofa2": "#47505E", "rug": "#B88C62", "str_bulb": "#FFE2A0", "proj_scr": "#F4F4F2",
    "pkl_red": "#D7262F", "pkl_yel": "#F2C21B", "pkl_blue": "#1F56E8", "pkl_grn": "#1E9B55", "pkl_cart": "#E9E4D6",
    "pkl_glass": "#CFE3EE", "pkl_steam": "#F2F4F7", "fac_blue": "#2F64C8", "fac_blue2": "#1F4FA8", "fac_steel": "#D8DDE4",
    "fac_con": "#C9CCD1", "fence_k": "#25282D", "rail_y": "#F5B402", "asph_n": "#3A3D44", "walk_n": "#9A9690",
    "cup_blue": "#2F6BFF", "cup_w": "#F4F7FF", "kopi": "#5A3A22",
})

FANS = B.FANS
SKINS = ("skin1", "skin2", "skin3")


def _text(name, body, loc, size, key="hd_white", em=0.0, rot=(math.pi / 2, 0, 0), depth=.1, align="CENTER"):
    return H.text(name, body, size, key, depth=depth, loc=loc, rot=rot, emission=em, align=align)


def point(name, loc, energy=200.0, color=(1.0, .82, .55), r=.4):
    li = bpy.data.lights.new(name, "POINT")
    li.energy = energy
    li.color = color
    li.shadow_soft_size = r
    ob = bpy.data.objects.new(name, li)
    lp._link(ob)
    ob.location = loc
    return ob


def night(bg="#0A1230", strength=.35, moon=.6):
    """langit malam biru tua + bulan redup kebiruan (tetap terbaca, tidak gelap gulita)."""
    sc = bpy.context.scene
    for ob in list(bpy.data.objects):
        if ob.type == "LIGHT" and ob.data.type == "SUN":
            ob.data.energy = moon
            ob.data.color = (.62, .72, 1.0)
            ob.rotation_euler = (math.radians(48), 0, math.radians(-40))
    for bgn in sc.world.node_tree.nodes:
        if bgn.type == "BACKGROUND":
            bgn.inputs["Color"].default_value = lp.hex_rgba(bg)
            bgn.inputs["Strength"].default_value = strength if bgn.name == "Background" else .9


def tv(name, img, w, loc, rot_z=0.0, em=1.6, bezel=.12, stand=True):
    """TV layar datar: bezel hitam + gambar menyala. Pivot bawah-tengah, menghadap -Y."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    h = w * 9 / 16
    mb = W.MB(name + "_b")
    mb.box(-w / 2 - bezel, .02, 0, w / 2 + bezel, .16, h + 2 * bezel, "il_screen")
    if stand:
        mb.box(-.08 * w, .04, -.45 * w * .25, .08 * w, .12, 0, "il_screen")
    mb.build(parent=root)
    im = G.img_plane(name + "_i", img, w=w, loc=(0, 0, bezel), em=em)
    im.parent = root
    root.location = loc
    root.rotation_euler.z = rot_z
    return root


# ================================================================== KOTA
def queue_people(mb, pts, sp, s, rnd, z=None):
    """barisan orang mini di sepanjang polyline pts (jarak sp)."""
    zz = G0 if z is None else z
    n = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L_ = math.hypot(x1 - x0, y1 - y0)
        k = int(L_ / sp)
        for i in range(k):
            t = i / max(1, k)
            x, y = x0 + (x1 - x0) * t + rnd.uniform(-.12, .12), y0 + (y1 - y0) * t + rnd.uniform(-.12, .12)
            C.mini_person(mb, x, y, zz, s * rnd.uniform(.9, 1.08), rnd.choice(FANS), rnd.choice(SKINS))
            if rnd.random() < .2:          # syal/bendera kecil terangkat
                mb.box(x - .04, y - .04, zz + .5 * s, x + .04, y + .04, zz + 1.0 * s, rnd.choice(("bb_blue", "bb_white")))
            n += 1
    return n


def rails(mb, pts, h=.55, key_="rail"):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        T.beam(mb, (x0, y0, G0 + h), (x1, y1, G0 + h), .05, key_)
        L_ = math.hypot(x1 - x0, y1 - y0)
        for i in range(int(L_ / 2.4) + 1):
            t = i * 2.4 / max(L_, .01)
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            mb.box(x - .04, y - .04, G0, x + .04, y + .04, G0 + h, key_)


def pkl_mini(mb, x, y, rnd, s=1.0):
    """tenda PKL mini (atap warna) + meja + 2-4 pembeli mini."""
    col = rnd.choice(("pkl_red", "pkl_yel", "pkl_blue", "pkl_grn", "wk_tarp2"))
    w, d = 2.2 * s, 1.8 * s
    for sx in (-1, 1):
        for sy in (-1, 1):
            mb.box(x + sx * w / 2 - .05, y + sy * d / 2 - .05, G0, x + sx * w / 2 + .05, y + sy * d / 2 + .05, G0 + 1.5 * s, "kp_pole")
    mb.poly([(x - w / 2 - .15, y - d / 2 - .15, G0 + 1.45 * s), (x + w / 2 + .15, y - d / 2 - .15, G0 + 1.45 * s),
             (x + w / 2 + .15, y + d / 2 + .15, G0 + 1.45 * s), (x - w / 2 - .15, y + d / 2 + .15, G0 + 1.45 * s),
             (x, y, G0 + 1.95 * s)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], col)
    mb.box(x - w / 2 + .1, y - .3, G0, x + w / 2 - .1, y + .3, G0 + .55 * s, "pkl_cart")
    for k in range(rnd.randint(2, 4)):
        C.mini_person(mb, x + rnd.uniform(-w / 2, w / 2), y - d / 2 - .5 - rnd.uniform(0, .8), G0, .64,
                      rnd.choice(FANS), rnd.choice(SKINS))


def gbla_matchday(info, seed=5):
    """antrean berliku + arus bobotoh + PKL + parkir motor di sekeliling GBLA."""
    rnd = random.Random(seed)
    cx, cy = B.GBLA_C
    a, b = info["a"], info["b"]
    old = bpy.data.objects.get("gbla_crowd")
    if old:
        bpy.data.objects.remove(old, do_unlink=True)
    q = W.MB("ekp_queue")
    rl = W.MB("ekp_rails")
    ys = [cy - 29.0 + k * 2.0 for k in range(5)]
    x0, x1 = cx - 26.0, cx + 24.0
    pts = []
    for k, y in enumerate(ys):
        pts += [(x0, y), (x1, y)] if k % 2 == 0 else [(x1, y), (x0, y)]
    n = queue_people(q, pts, .42, .62, rnd)
    for k in range(len(ys) - 1):
        yy = (ys[k] + ys[k + 1]) / 2
        rails(rl, [(x0 + (1.6 if k % 2 == 0 else 0), yy), (x1 - (0 if k % 2 == 0 else 1.6), yy)])
    ytop = ys[-1]
    gates = [cx - 16, cx, cx + 16]
    for gx in gates:                                   # dari ujung antrean ke gerbang di dinding stadion
        yw = cy - b * math.sqrt(max(0.0, 1 - ((gx - cx) / a) ** 2)) - .4
        n += queue_people(q, [(gx, ytop + .6), (gx + rnd.uniform(-.5, .5), yw)], .4, .62, rnd)
        rails(rl, [(gx - .7, ytop + 1.0), (gx - .7, yw)])
        rails(rl, [(gx + .7, ytop + 1.0), (gx + .7, yw)])
    # antrean sisi timur & barat (melingkar ke gerbang samping)
    for sx in (-1, 1):
        pts = []
        for k in range(9):
            t = -1.1 + k * .28
            pts.append((cx + sx * (a + 2.4) * math.cos(t) * 1.0, cy + (b + 2.4) * math.sin(t)))
        n += queue_people(q, pts, .42, .62, rnd)
        pts2 = [(x + sx * 1.2, y) for x, y in pts]
        n += queue_people(q, pts2, .45, .62, rnd)
    # arus bobotoh di trotoar boulevard & avenue menuju stadion
    for (b0, b1) in B.BLV[:1]:
        for yy in (b1 + .7, b1 + 1.7):
            n += queue_people(q, [(cx - 70, yy), (cx + 40, yy)], .55, .6, rnd)
    for (a0, a1) in B.AVE[1:2]:
        for xx in (a1 + .8, a1 + 1.7):
            n += queue_people(q, [(xx, -40.0), (xx, cy + 20)], .6, .6, rnd)
    q.build()
    rl.build()
    # PKL di tepi selatan plaza & sisi stadion
    pk = W.MB("ekp_pkl")
    for k, x in enumerate(range(int(cx - 30), int(cx + 30), 4)):
        pkl_mini(pk, x + rnd.uniform(-.3, .3), cy - 33.2 + rnd.uniform(-.2, .2), rnd)
    for sx in (-1, 1):
        for k in range(6):
            t = -.2 + k * .3
            pkl_mini(pk, cx + sx * (a + 6.5) * math.cos(t), cy + (b + 6.5) * math.sin(t), rnd)
    pk.build()
    # parkir motor (barisan motor mini) di utara stadion
    pm = W.MB("ekp_park")
    for row in range(5):
        for k in range(40):
            x = cx - 26 + k * 1.3
            y = cy + b + 5 + row * 2.0
            col = rnd.choice(("bk_red", "bk_blue", "bk_blk", "bk_wht", "bk_grey"))
            pm.box(x - .18, y - .55, G0 + .15, x + .18, y + .55, G0 + .55, col)
            pm.box(x - .1, y - .45, G0, x + .1, y + .45, G0 + .18, "il_steel")
    pm.build()
    return {"n_people": n, "gate": (cx, ytop + 2, G0), "plaza": (cx, cy - 25, G0)}


def cafe_mini(mb, x, y, w, kind, rnd, signs):
    """kafe/warkop mini di deret selatan (muka menghadap +y)."""
    if kind == "illume":
        h = 7.5
        mb.box(x - w / 2, y - 9, G0, x + w / 2, y, G0 + h, "il_con")
        for fz in (G0 + .4, G0 + 4.2):
            for k in range(3):
                xx = x - w / 2 + 1.0 + k * (w - 2) / 3
                mb.box(xx, y - .05, fz, xx + (w - 2) / 3 - .4, y + .05, fz + 2.8, "il_frame")
                mb.box(xx + .12, y + .02, fz + .12, xx + (w - 2) / 3 - .52, y + .1, fz + 2.68, "il_glass")
        mb.box(x - 2.0, y + .05, G0 + 3.2, x + 2.0, y + .45, G0 + 4.0, "il_black")
        signs.append(("ILLUME", (x, y + .48, G0 + 3.36), .5, "il_sign"))
        mb.box(x - w / 2, y + .1, G0, x + w / 2, y + 3.2, G0 + .15, "walk_n")
        for k in range(3):
            mb.cyl(x - 2.5 + k * 2.5, y + 2.0, G0 + .15, G0 + .9, .45, "il_table", n=10)
    else:
        h = rnd.uniform(4.5, 6.5)
        wall = rnd.choice(("wall_cream2", "wall_beige", "wall_peach", "il_con3"))
        mb.box(x - w / 2, y - 8, G0, x + w / 2, y, G0 + h, wall)
        mb.box(x - w / 2 + .5, y - .05, G0 + .3, x + w / 2 - .5, y + .08, G0 + 3.0, "il_glass")
        mb.box(x - w / 2 - .3, y, G0 + 3.0, x + w / 2 + .3, y + 2.6, G0 + 3.2, rnd.choice(("wk_tarp", "pkl_red", "pkl_grn")))
        nm = rnd.choice(("KOPI", "WARKOP", "NOBAR", "KEDAI", "KOPI"))
        mb.box(x - w / 2 + .6, y + .02, G0 + 3.4, x + w / 2 - .6, y + .3, G0 + 4.4, "il_black")
        signs.append((nm, (x, y + .32, G0 + 3.5), .6, "il_sign"))
        for k in range(int(w / 1.4)):
            C.mini_person(mb, x - w / 2 + .8 + k * 1.4, y + 1.6 + rnd.uniform(-.4, .4), G0, .64, rnd.choice(FANS),
                          rnd.choice(SKINS))


def south_district(seed=13):
    rnd = random.Random(seed)
    mb = W.MB("ekp_south")
    signs = []
    x = -224.0
    while x < 224:
        if any(a0 - 4 < x < a1 + 4 for a0, a1 in B.AVE):
            x += 14
            continue
        if abs(x - ILLUME_X) < 7:
            cafe_mini(mb, ILLUME_X, CAFE_ROW, 10.0, "illume", rnd, signs)
            x = ILLUME_X + 7.5
            continue
        w = rnd.uniform(7, 10)
        cafe_mini(mb, x + w / 2, CAFE_ROW, w, "cafe", rnd, signs)
        x += w + rnd.uniform(.6, 1.6)
    mb.build()
    for k, (body, loc, size, key_) in enumerate(signs):
        _text(f"ekp_sg{k}", body, loc, size, key_, em=3.0, depth=.06, rot=(math.pi / 2, 0, math.pi))  # muka kafe menghadap +y
    # perumahan warga di belakang deret kafe
    T_ = OJ.T
    k = 0
    for y in range(-232, -186, 9):
        for x in range(-226, 228, 8):
            if any(a0 - 3 < x < a1 + 3 for a0, a1 in B.AVE) or rnd.random() < .1:
                continue
            mb2, h = T_.house(f"ekp_h{k}", rnd.uniform(5.2, 6.4), rnd.uniform(5.4, 6.4), rnd,
                              rnd.choice(("wall_cream2", "wall_peach", "wall_beige", "laundry_wall")),
                              rnd.choice(("roof_orange", "roof_brown")))
            mb2.build((x + rnd.uniform(-.5, .5), y + rnd.uniform(-.5, .5), G0 - T_.Z))
            k += 1
    # sayap timur & barat (perkantoran rendah di luar cincin HDH)
    bb = W.MB("ekp_wings")
    for x in list(range(-228, -192, 12)) + list(range(196, 232, 12)):
        for y in range(-150, 130, 14):
            if any(b0 - 5 < y < b1 + 5 for b0, b1 in B.BLV):
                continue
            w, d = rnd.uniform(7, 10), rnd.uniform(7, 10)
            h = rnd.uniform(8, 26)
            bb.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + h,
                   rnd.choice(("ct_glass", "ct_glass2", "ct_con", "ct_white", "ct_glass3")))
            bb.box(x - w / 2 - .2, y - d / 2 - .2, G0 + h, x + w / 2 + .2, y + d / 2 + .2, G0 + h + .5, "ct_con")
    bb.build()
    return {"illume": (ILLUME_X, CAFE_ROW + 1.5, G0), "row_y": CAFE_ROW}


def city_ekp(n_frames):
    """kota Bandung EKP. Return info (kunci city_hdh + match, south)."""
    if SOUTH not in B.BLV:
        B.BLV = tuple(B.BLV) + (SOUTH,)
        OJ.BLV = B.BLV
    D.EXT = EXT
    info = D.city_hdh(n_frames, parade=False)
    info["match"] = gbla_matchday(info["gbla"])
    info["south"] = south_district()
    return info


# ================================================================== SET: luar GBLA (siang, skala karakter)
def gerobak(name, loc, rot_z=0.0, label="BASO", col="pkl_red", steam=True):
    """gerobak PKL: badan kayu-krem, etalase kaca, roda, atap seng + papan nama."""
    mb = W.MB(name)
    L.rbox(mb, -1.2, -.6, .45, 1.2, .6, 1.35, "pkl_cart", c=.05)
    mb.box(-1.22, -.62, 1.0, 1.22, -.58, 1.3, col)
    mb.box(-1.0, -.5, 1.35, .2, .5, 2.1, "pkl_glass")
    mb.box(-1.05, -.55, 2.1, .25, .55, 2.16, "il_steel")
    for sx in (-.9, .9):
        mb.cyl(sx, -.62, .0, .64, .05, "il_steel", n=6)
    mb.disc_y(0, -.66, .35, .35, .08, "il_steel", n=14)
    mb.disc_y(0, .58, .35, .35, .08, "il_steel", n=14)
    for sx in (-1.1, 1.1):
        mb.box(sx - .04, -.04, 1.35, sx + .04, .04, 2.9, "kp_pole")
    mb.box(-1.4, -.85, 2.9, 1.4, .85, 3.0, col)
    mb.box(-1.0, -.88, 2.35, 1.0, -.82, 2.85, "wk_tarp2")
    mb.cyl(.75, 0, 1.35, 1.75, .28, "wk_tin", n=12)                    # dandang
    ob = mb.build(loc, rot_z)
    _text(name + "_t", label, (0, -.9, 2.42), .36, col, depth=.04).parent = ob
    if steam:
        st = W.MB(name + "_st")
        for k in range(4):
            st.sphere(.75 + k * .05, 0, 1.9 + k * .32, .16 + k * .06, "pkl_steam")
        so = st.build(parent=ob)
        V.glow(so, {"pkl_steam": .6})
        so["steam"] = True
    return ob


def merch_stall(name, loc, rot_z=0.0):
    """lapak jersey & syal: rangka besi, jersey biru tergantung, syal biru-putih."""
    mb = W.MB(name)
    for sx in (-1.8, 1.8):
        mb.box(sx - .05, -.05, 0, sx + .05, .05, 2.8, "kp_pole")
    mb.box(-1.9, -.05, 2.6, 1.9, .05, 2.7, "kp_pole")
    for k in range(5):
        x = -1.45 + k * .72
        pts = [(-.28, 0), (.28, 0), (.28, .62), (.42, .55), (.5, .74), (.3, .86), (-.3, .86), (-.5, .74), (-.42, .55),
               (-.28, .62)]
        mb.prism_y([(x + px, 1.65 + pz) for px, pz in pts], -.03, .03, "bb_blue" if k % 2 == 0 else "bb_white")
    for k in range(7):
        x = -1.6 + k * .53
        mb.box(x, -.12, 1.0, x + .2, -.08, 1.6, "bb_blue" if k % 2 else "bb_white")
    L.rbox(mb, -1.8, -.8, 0, 1.8, -.2, .8, "pkl_cart", c=.04)
    return mb.build(loc, rot_z)


def gbla_outer(name="go", seed=3, people=True):
    """muka stadion GBLA (lengkung) + gerbang + PKL + bobotoh antre & jajan. Kamera dari -y."""
    rnd = random.Random(seed)
    out = {}
    g = W.MB(name + "_g")
    g.box(-30, -16, -1.2, 30, 22, -.02, "dio_soil")
    g.box(-30, -16, -.02, 30, -6, 0, "asph_n")
    g.box(-30, -6, -.02, 30, 22, .02, "fac_con")
    for k in range(-30, 30, 6):
        g.box(k, -11.1, 0, k + 3, -10.9, .01, "pk_line")
    g.build()
    # fasad lengkung: lingkaran R berpusat (0, R+8)
    Rr = 46.0
    fc = W.MB(name + "_fac")
    n = 40
    for i in range(n):
        t0, t1 = -.62 + 1.24 * i / n, -.62 + 1.24 * (i + 1) / n
        p0 = (Rr * math.sin(t0), 8 + Rr - Rr * math.cos(t0))
        p1 = (Rr * math.sin(t1), 8 + Rr - Rr * math.cos(t1))
        gate = abs((t0 + t1) / 2) < .045
        z0 = 4.6 if gate else 0.0
        fc.poly([(p0[0], p0[1], z0), (p1[0], p1[1], z0), (p1[0], p1[1], 16), (p0[0], p0[1], 16)], [(0, 1, 2, 3)],
                "fac_blue" if i % 2 else "fac_blue2")
        fc.poly([(p0[0], p0[1] + 1.5, 0), (p1[0], p1[1] + 1.5, 0), (p1[0], p1[1] + 1.5, 16), (p0[0], p0[1] + 1.5, 16)],
                [(0, 1, 2, 3)], "fac_con")
        T.beam(fc, (p0[0], p0[1] - .2, 0), (p1[0], p1[1] - .2, 16) if i % 2 else (p1[0], p1[1] - .2, 0), .14, "fac_steel")
        T.beam(fc, (p0[0], p0[1] - .25, 0), (p0[0], p0[1] - .25, 16.6), .2, "fac_steel")
    fc.box(-2.2, 7.8, 0, 2.2, 9.6, 4.6, "il_screen")
    fc.box(-2.6, 7.6, 4.6, 2.6, 8.0, 5.2, "fac_steel")
    fc.build()
    _text(name + "_gt", "GATE", (0, 7.55, 4.66), .42, "hd_ink", depth=.04)
    # atap putih menjorok
    rf = W.MB(name + "_roof")
    for i in range(n):
        t0, t1 = -.62 + 1.24 * i / n, -.62 + 1.24 * (i + 1) / n
        p0 = (Rr * math.sin(t0), 8 + Rr - Rr * math.cos(t0))
        p1 = (Rr * math.sin(t1), 8 + Rr - Rr * math.cos(t1))
        rf.poly([(p0[0], p0[1] - 2.5, 16.8), (p1[0], p1[1] - 2.5, 16.8), (p1[0], p1[1] + 6, 18.4), (p0[0], p0[1] + 6, 18.4)],
                [(0, 1, 2, 3)], "psb_white" if "psb_white" in lp.PAL else "fac_steel")
    rf.build()
    # pagar hitam + pohon
    fn = W.MB(name + "_fence")
    for x in range(-29, 30, 1):
        if -4 < x < 4:
            continue
        fn.box(x - .03, 3.0, 0, x + .03, 3.06, 1.6, "fence_k")
    fn.box(-29, 3.0, 1.55, -4, 3.08, 1.62, "fence_k")
    fn.box(4, 3.0, 1.55, 29, 3.08, 1.62, "fence_k")
    for x in (-24, -14, 14, 24):
        C.street_tree(fn, x, 5.0, 2.0, rnd)
    fn.build()
    # antrean berpagar menuju gerbang (2 lajur), bobotoh karakter
    rl = W.MB(name + "_rail")
    for xx in (-1.3, 1.3, 3.9):
        rl.box(xx - .04, -4.8, 1.0, xx + .04, 7.6, 1.08, "rail_y")
        for yy in range(-5, 8, 2):
            rl.box(xx - .05, yy - .05, 0, xx + .05, yy + .05, 1.08, "rail_y")
    rl.build()
    fans = []
    if people:
        k = 0
        for lane_x in (0.0, 2.6):
            for j in range(9):
                y = 6.6 - j * 1.25 + rnd.uniform(-.15, .15)
                p = B.bobotoh(f"{name}_q{k}", (lane_x + rnd.uniform(-.2, .2), y, 0), math.pi + rnd.uniform(-.3, .3))
                if rnd.random() < .25:
                    L.pose(p, "cheer" if rnd.random() < .4 else "wave")
                fans.append(p)
                k += 1
        # massa jauh di kiri-kanan (murah)
        cr = W.MB(name + "_crowd")
        for _ in range(260):
            x = rnd.choice((rnd.uniform(-28, -8), rnd.uniform(8, 28)))
            y = rnd.uniform(-1, 2.6) if abs(x) > 12 else rnd.uniform(4, 7)
            C.mini_person(cr, x, y, 0, 2.1 * rnd.uniform(.9, 1.06), rnd.choice(FANS), rnd.choice(SKINS))
        cr.build()
    # PKL di depan (kiri & kanan antrean)
    out["carts"] = [gerobak(name + "_c1", (-5.6, -3.0, 0), .12, "BASO", "pkl_red"),
                    gerobak(name + "_c2", (-10.0, -2.4, 0), .05, "CILOK", "pkl_yel"),
                    gerobak(name + "_c3", (6.4, -3.0, 0), -.1, "KOPI", "pkl_blue"),
                    gerobak(name + "_c4", (10.8, -2.4, 0), -.05, "SEBLAK", "pkl_grn")]
    out["merch"] = merch_stall(name + "_m", (-14.8, -1.2, 0), .1)
    buyers = []
    if people:
        spots = [(-6.0, -4.6, .2, "arms_fwd"), (-4.6, -4.9, -.3, "point"), (-10.3, -3.9, 0, "arms_fwd"),
                 (6.1, -4.6, -.1, "arms_fwd"), (7.5, -4.9, .4, "stand"), (11.0, -4.0, 0, "point"),
                 (-14.5, -2.9, .1, "point"), (-3.0, -6.8, .9, "wave"), (3.2, -7.2, -.8, "cheer")]
        for k, (x, y, r, ps) in enumerate(spots):
            p = B.bobotoh(f"{name}_b{k}", (x, y, 0), math.pi + r if y > -6 else r, hold="phone" if k in (0, 3) else None)
            L.pose(p, ps)
            buyers.append(p)
        vend = L.character(name + "_v1", dict(skin="skin2", top="c_white", sleeve="c_white", bottom="c_black",
                                                shoe="shoe_dk", hair="cap", hair_col="pkl_red", acc=()),
                           (-5.6, -1.9, 0), .1)
        L.pose(vend, "arms_fwd")
        vend2 = L.character(name + "_v2", dict(skin="skin3", top="pkl_grn", sleeve="pkl_grn", bottom="c_navy",
                                                 shoe="shoe_dk", hair="hijab", hair_col="hij_navy" if "hij_navy" in lp.PAL else "c_navy", acc=()),
                            (6.4, -1.9, 0), -.1)
        L.pose(vend2, "arms_fwd")
    # motor parkir di bahu jalan
    for k, x in enumerate((-26, -24.4, -22.8, 22.0, 23.6, 25.2)):
        R.motor(f"{name}_mt{k}", (x, -7.5, 0), math.pi / 2, rnd.choice(R.BIKE_COLS), 1.0)
    out["fans"], out["buyers"] = fans, buyers
    out["gate"] = (0, 7.5, 2.5)
    return out


# ================================================================== SET: jalan kafe malam (Illume + warkop + grosir)
def illume_facade(name="il", loc=(0, 0, 0), people=True, seed=4):
    """fasad Illume Coffee (lebar 11, tinggi 9.6), muka di y=0 menghadap -y, pivot tengah-bawah muka."""
    rnd = random.Random(seed)
    x0 = loc[0]
    w, d, h = 11.0, 9.0, 9.6
    mb = W.MB(name)
    mb.box(x0 - w / 2, 0, 0, x0 + w / 2, d, h, "il_con")
    mb.box(x0 - w / 2 - .1, -.1, h - .3, x0 + w / 2 + .1, d, h, "il_con2")             # lis atap
    mb.box(x0 - w / 2 - .1, -.12, 4.45, x0 + w / 2 + .1, .05, 4.7, "il_con2")          # lis lantai
    # lantai dasar: kaca besar bingkai putih (pintu tengah-kanan), interior hangat
    mb.box(x0 - w / 2 + .5, -.02, .2, x0 + w / 2 - .5, .3, 3.9, "il_frame")
    for k, (a, b_) in enumerate(((-4.9, -2.3), (-2.15, .4), (.55, 2.6), (2.75, 4.9))):
        mb.box(x0 + a, -.06, .35, x0 + b_, .02, 3.75, "il_glass")
    mb.box(x0 + .55, -.08, .35, x0 + .6, 0, 3.75, "il_frame")
    # papan nama hitam bercahaya (di atas pintu)
    mb.box(x0 - 2.6, -.5, 4.75, x0 + 2.6, -.05, 6.15, "il_black")
    mb.box(x0 - 2.7, -.52, 4.7, x0 + 2.7, -.47, 4.75, "il_sign")
    # lantai atas: 3 jendela, kusen putih, daun atas terbuka miring
    for k in range(3):
        xa = x0 - w / 2 + .9 + k * 3.4
        mb.box(xa, -.08, 6.5, xa + 2.7, .05, 9.0, "il_frame")
        mb.box(xa + .12, -.1, 6.62, xa + 1.3, .0, 8.0, "il_glass_dk")
        mb.box(xa + 1.4, -.1, 6.62, xa + 2.58, .0, 8.0, "il_glass_dk")
        mb.poly([(xa + .12, -.1, 8.1), (xa + 2.58, -.1, 8.1), (xa + 2.58, -.7, 8.85), (xa + .12, -.7, 8.85)],
                [(0, 1, 2, 3)], "il_glass_dk")
        mb.box(xa + .1, -.75, 8.84, xa + 2.6, -.62, 8.92, "il_frame")
    # lampu dinding atas-bawah
    for sx in (-4.6, 4.6):
        for zz in (2.5, 5.6):
            mb.box(x0 + sx - .12, -.25, zz - .2, x0 + sx + .12, 0, zz + .2, "il_black")
    # teras: lantai, pagar jaring hitam, meja bundar putih, kursi hitam, tanaman
    mb.box(x0 - w / 2 - 1, -5.2, 0, x0 + w / 2 + 1, 0, .22, "walk_n")
    for xx in [x0 - w / 2 - 1 + k * .18 for k in range(int((w + 2) / .18))]:
        if x0 + 1.0 < xx < x0 + 3.0:
            continue
        mb.box(xx, -5.15, .22, xx + .03, -5.1, 1.25, "il_mesh")
    mb.box(x0 - w / 2 - 1, -5.17, 1.2, x0 + 1.0, -5.07, 1.3, "il_mesh")
    mb.box(x0 + 3.0, -5.17, 1.2, x0 + w / 2 + 1, -5.07, 1.3, "il_mesh")
    tables = [(-3.6, -2.0), (-1.0, -3.4), (3.8, -2.2), (5.6, -3.8), (-5.2, -3.9)]
    for tx, ty in tables:
        mb.cyl(x0 + tx, ty, .22, 1.0, .06, "il_black", n=6)
        mb.cyl(x0 + tx, ty, 1.0, 1.06, .55, "il_table", n=14)
        for a in (0, 2.1, 4.2):
            sx_, sy_ = x0 + tx + math.cos(a) * .85, ty + math.sin(a) * .85
            mb.cyl(sx_, sy_, .22, .82, .2, "il_black", n=8)
    for px, py in ((-w / 2 + .2, -.6), (-1.8, -.5), (w / 2 - .4, -.6)):
        C.plant_pot(mb, x0 + px, py, 1.1)
    ob = mb.build()
    V.glow(ob, {"il_glass": 1.4})
    # tulisan papan "illume" + "COFFEE" + ikon bohlam (menyala hangat)
    _text(name + "_t1", "illume", (x0 + .45, -.52, 5.3), .95, "il_sign", em=6.0, depth=.05)
    _text(name + "_t2", "COFFEE", (x0 + .45, -.52, 4.95), .3, "il_sign", em=5.0, depth=.04)
    bl = W.MB(name + "_bulb")
    bl.sphere(x0 - 1.85, -.55, 5.55, .26, "il_sign")
    bl.box(x0 - 1.95, -.6, 5.08, x0 - 1.75, -.5, 5.3, "il_sign")
    V.glow(bl.build(), {"il_sign": 6.0})
    # lampu dinding (sorot atas-bawah) + interior hangat
    for sx in (-4.6, 4.6):
        for zz in (2.5, 5.6):
            for dz in (-1, 1):
                li = bpy.data.lights.new(f"{name}_wl{sx}{zz}{dz}", "SPOT")
                li.energy, li.spot_size, li.spot_blend, li.color = 60.0, math.radians(40), .6, (1, .78, .5)
                lo = bpy.data.objects.new(li.name, li)
                lp._link(lo)
                lo.location = (x0 + sx, -.35, zz + dz * .25)
                lo.rotation_euler = (0 if dz > 0 else math.pi, 0, 0)
    for k, xx in enumerate((-3.5, 0, 3.5)):
        point(f"{name}_in{k}", (x0 + xx, 3.5, 3.2), 450, (1, .76, .45), 1.2)
    point(name + "_sg", (x0, -2.0, 5.4), 140, (1, .85, .6), .5)
    point(name + "_ter", (x0, -3.0, 3.6), 260, (1, .8, .55), 1.5)
    # TV nobar di dalam (terlihat lewat kaca)
    tv(name + "_tv", "tv_match", 3.4, (x0 - 1.0, 4.0, 1.6), 0.0, 1.4)
    # motor klasik merah + pohon jalan
    R.motor(name + "_moto", (x0 + w / 2 + .3, -4.0, .22), math.pi / 2 + .2, "il_moto", 1.15)
    tr = W.MB(name + "_tree")
    C.street_tree(tr, x0 - w / 2 - 2.0, -6.2, 2.3, rnd)
    tr.build()
    people_ = []
    if people:
        seats = [(tables[0], 0.0), (tables[0], 2.1), (tables[1], 4.2), (tables[2], 2.1), (tables[3], 0.0),
                 (tables[4], 2.1)]
        for k, ((tx, ty), a) in enumerate(seats):
            sx_, sy_ = x0 + tx + math.cos(a) * .85, ty + math.sin(a) * .85
            p = L.character(f"{name}_p{k}", B.BOBO[k % len(B.BOBO)], (sx_, sy_, 0), math.atan2(ty - sy_, (x0 + tx) - sx_) + math.pi / 2)
            C.sit(p, .82)
            people_.append(p)
        for k, (x, y, r) in enumerate(((x0 + 1.6, -6.5, 0.2), (x0 + 2.4, -7.2, .5), (x0 - 2.6, -7.0, -.4))):
            p = B.bobotoh(f"{name}_w{k}", (x, y, 0), r)
            L.pose(p, "wave" if k == 0 else "stand")
            people_.append(p)
    return {"root": ob, "sign": (x0, -.6, 5.4), "door": (x0 + 1.6, -.5, 1.8), "people": people_, "x0": x0}


def warkop(name="wk", loc=(0, 0, 0), people=True, seed=6, sign="WARKOP"):
    """warkop nobar: kios kayu, rak renceng sachet, terpal biru, bangku panjang, kursi plastik, TV menyala."""
    rnd = random.Random(seed)
    x0 = loc[0]
    mb = W.MB(name)
    w, d, h = 7.0, 5.0, 4.2
    mb.box(x0 - w / 2, 0, 0, x0 + w / 2, d, h, "wall_cream2")
    mb.box(x0 - w / 2 + .3, -.05, .9, x0 + w / 2 - .3, .1, 3.2, "wk_shelf")          # bukaan kios
    mb.box(x0 - w / 2 + .3, -.6, 0, x0 + w / 2 - .3, .05, 1.0, "wk_wood")             # meja depan
    for r in range(3):                                                                  # rak + toples
        mb.box(x0 - w / 2 + .5, .05, 1.4 + r * .65, x0 + w / 2 - .5, .45, 1.46 + r * .65, "wk_shelf")
        for k in range(10):
            mb.cyl(x0 - w / 2 + .8 + k * .58, .25, 1.46 + r * .65, 1.86 + r * .65, .16, "wk_tin", n=8)
    cols = ("sc_r", "sc_y", "sc_b", "sc_g", "sc_k", "sc_w")
    for k in range(18):                                                                  # renceng sachet
        xx = x0 - w / 2 + .5 + k * .34
        col = cols[k % len(cols)]
        for j in range(6):
            mb.box(xx, -.15, 3.15 - j * .28, xx + .24, -.1, 3.4 - j * .28, col)
    mb.poly([(x0 - w / 2 - .4, 0, h - .2), (x0 + w / 2 + .4, 0, h - .2), (x0 + w / 2 + .4, -4.2, 3.0),
             (x0 - w / 2 - .4, -4.2, 3.0)], [(0, 1, 2, 3)], "wk_tarp")
    for sx in (-w / 2 - .3, w / 2 + .3):
        mb.box(x0 + sx - .05, -4.2, 0, x0 + sx + .05, -4.1, 3.0, "kp_pole")
    mb.box(x0 - w / 2 - .4, -4.25, 2.5, x0 + w / 2 + .4, -4.15, 3.0, "wk_tarp2")       # spanduk
    for k in range(2):                                                                   # bangku panjang
        yy = -1.6 - k * 1.5
        mb.box(x0 - 2.6, yy - .25, .55, x0 + 2.6, yy + .25, .65, "wk_wood")
        for sx in (-2.4, 2.4):
            mb.box(x0 + sx - .06, yy - .2, 0, x0 + sx + .06, yy + .2, .55, "wk_wood")
    for k in range(4):                                                                   # kursi plastik
        cx_, cy_ = x0 - 2.7 + k * 1.8, -3.9
        mb.box(cx_ - .3, cy_ - .3, .5, cx_ + .3, cy_ + .3, .58, ("pl_chair", "pl_chair2")[k % 2])
        mb.box(cx_ - .3, cy_ + .25, .58, cx_ + .3, cy_ + .32, 1.1, ("pl_chair", "pl_chair2")[k % 2])
        for sx in (-.26, .26):
            for sy in (-.26, .26):
                mb.box(cx_ + sx - .03, cy_ + sy - .03, 0, cx_ + sx + .03, cy_ + sy + .03, .5, ("pl_chair", "pl_chair2")[k % 2])
    ob = mb.build()
    _text(name + "_s", sign, (x0, -4.28, 2.58), .34, "wk_tarp", depth=.04)
    _text(name + "_n", "NOBAR", (x0, -.62, .4), .36, "pkl_red", depth=.04)
    t = tv(name + "_tv", "tv_match2", 1.8, (x0 + 1.2, -.9, 2.3), 0.0, 1.5, stand=False)
    point(name + "_l", (x0, -2.0, 2.7), 200, (1, .9, .72), .8)
    point(name + "_tvl", (x0 + 2.0, -1.2, 3.6), 60, (.6, .75, 1.0), .5)
    people_ = []
    if people:
        k = 0
        for row in range(2):
            yy = -1.6 - row * 1.5
            for j in range(3):
                p = L.character(f"{name}_p{k}", B.BOBO[(k + 2) % len(B.BOBO)], (x0 - 1.7 + j * 1.7, yy - .1, 0), math.pi)
                C.sit(p, .65)
                people_.append(p)
                k += 1
        own = L.character(name + "_own", dict(skin="skin2", top="c_white", sleeve="c_white", bottom="c_black",
                                                shoe="shoe_dk", hair="short", hair_col="hair_blk", acc=()),
                          (x0 - 1.0, .8, 0), math.pi)
        L.pose(own, "arms_fwd")
        people_.append(own)
    return {"root": ob, "tv": t, "people": people_, "x0": x0, "counter": (x0 - 1.0, -.4, 1.4)}


def grosir(name="gr", loc=(0, 0, 0)):
    """toko grosir kopi: ruko 2 lantai, rolling door terbuka, karung & dus kopi, papan GROSIR KOPI."""
    x0 = loc[0]
    mb = W.MB(name)
    w, d = 8.0, 8.0
    mb.box(x0 - w / 2, 0, 0, x0 + w / 2, d, 8.0, "wall_beige")
    mb.box(x0 - w / 2 + .4, -.05, 0, x0 + w / 2 - .4, .1, 3.6, "il_glass_dk")
    for k in range(12):
        mb.box(x0 - w / 2 + .4, -.08, 3.0 + k * .05, x0 + w / 2 - .4, .0, 3.04 + k * .05, "wr_shutter" if "wr_shutter" in lp.PAL else "wk_tin")
    for k in range(8):
        xx = x0 - 3.2 + (k % 4) * 1.6
        zz = (k // 4) * .9
        L.rbox(mb, xx - .6, -1.4, zz, xx + .6, -.4, zz + .85, "sc_k" if k % 2 else "pkl_cart", c=.08)
    mb.box(x0 - w / 2, -.6, 4.0, x0 + w / 2, -.1, 5.4, "hd_navy")
    mb.box(x0 - w / 2, 5.6, -.0, x0 + w / 2, 5.7, .0, "wall_beige")
    for k in range(3):
        mb.box(x0 - 3.4 + k * 2.4, -.06, 5.9, x0 - 1.6 + k * 2.4, .02, 7.4, "il_glass_dk")
    ob = mb.build()
    _text(name + "_t", "GROSIR KOPI", (x0, -.62, 4.32), .62, "hd_gold", em=2.5, depth=.05)
    point(name + "_l", (x0, -2.0, 3.6), 220, (1, .92, .8), 1.0)
    return {"root": ob, "door": (x0, -.8, 1.6), "x0": x0}


def cafe_street(people=True, n_frames=120, seed=8):
    """jalan malam: grosir (x -15) | ILLUME (x 0) | warkop (x 14). Jalan y -12..-6."""
    rnd = random.Random(seed)
    night()
    g = W.MB("cs_g")
    g.box(-34, -20, -1.6, 34, 12, -.02, "dio_soil")
    g.box(-34, -20, -.02, 34, -5.4, 0, "asph_n")
    g.box(-34, -5.4, -.02, 34, 12, .2, "walk_n")
    for x in range(-34, 34, 5):
        g.box(x, -12.85, 0, x + 2.6, -12.7, .01, "pk_line")
    g.box(-34, -20.3, -1.6, 34, -20, .3, "walk_n")
    g.build()
    out = {"il": illume_facade("il", (0, 0, 0), people),
           "wk": warkop("wk", (14.5, -.6, 0), people),
           "gr": grosir("gr", (-14.5, 0, 0))}
    lamps = []
    for k, x in enumerate((-24, -7, 8, 24)):
        lamps.append(R.street_lamp(f"cs_lamp{k}", x, -5.8, 7.0, -1, 900.0))
    for k, x in enumerate((-29, 29)):
        tr = W.MB(f"cs_tr{k}")
        C.street_tree(tr, x, -4.0, 2.4, rnd)
        tr.build()
    # motor parkir + lalu lintas bobotoh
    for k, x in enumerate((-20.5, -19.0, 6.8, 8.3, 20.5, 22.0, 23.5)):
        R.motor(f"cs_mt{k}", (x, -6.6, 0), math.pi / 2 + rnd.uniform(-.2, .2), rnd.choice(R.BIKE_COLS), 1.0)
    movers = []
    for k in range(5):
        east = k % 2 == 0
        y = -9.4 if east else -15.8
        ob = B.bobotoh_rider(f"cs_r{k}", (0, y, 0), 0 if east else math.pi, 1.0)
        x_start = -32 + k * 13
        for fk in (1, n_frames):
            v = x_start + (1 if east else -1) * 7.0 * (fk - 1) / 30
            while v > 34:
                v -= 68
            while v < -34:
                v += 68
            ob.location.x = v
            ob.keyframe_insert("location", frame=fk)
        movers.append(ob)
    out["movers"] = movers
    # cahaya isi bulan dari depan supaya muka toko terbaca
    V.area("cs_fill", (0, -40, 22), (0, 0, 4), 3200, 30, (.7, .78, 1.0))
    return out


# ================================================================== SET: interior Illume (industrial)
def illume_interior(name="ii", people=True, seed=11, n_frames=120):
    """ruang x -9..9, y -6..7, tinggi 8.4; mezanin belakang (y 3..7, z 3.6); layar nobar di dinding kiri.
    Dinding depan & kanan dibuang (cutaway); kamera dari depan-kanan."""
    rnd = random.Random(seed)
    night(strength=.2, moon=.2)
    x0, y0, x1, y1, hw = -9.0, -6.0, 9.0, 7.0, 8.4
    mb = W.MB(name + "_r")
    mb.box(x0 - .5, y0 - .5, -1.4, x1 + .5, y1 + .5, -.02, "dio_soil")
    mb.box(x0, y0, -.02, x1, y1, 0, "il_floor")
    mb.box(x0 - .5, y1, 0, x1 + .5, y1 + .5, hw, "il_con3")                  # dinding belakang
    mb.box(x0 - .5, y0 - .5, 0, x0, y1 + .5, hw, "il_con")                   # dinding kiri
    # pipa conduit hitam + bohlam ekspos di dinding belakang
    for k in range(9):
        xx = x0 + 1.2 + k * 1.9
        mb.box(xx - .04, y1 - .12, 4.6, xx + .04, y1 - .04, 7.6, "il_black")
        mb.sphere(xx, y1 - .3, 4.5, .13, "il_bulb")
    mb.box(x0 + 1.0, y1 - .12, 7.55, x1 - .6, y1 - .04, 7.65, "il_black")
    # rangka baja (kuda-kuda) + atap logam gelap
    for k in range(6):
        yy = y0 + .6 + k * 2.4
        T.beam(mb, (x0, yy, hw - .2), (0, yy, hw + 1.6), .14, "il_steel")
        T.beam(mb, (0, yy, hw + 1.6), (x1, yy, hw - .2), .14, "il_steel")
        T.beam(mb, (x0, yy, hw - .2), (x1, yy, hw - .2), .1, "il_steel")
        for j in range(1, 6):
            xa = x0 + j * (x1 - x0) / 6
            za = hw - .2 + 1.8 * (1 - abs(xa) / x1)
            T.beam(mb, (xa, yy, hw - .2), (xa, yy, za), .05, "il_steel")
    mb.poly([(x0, y0, hw), (0, y0, hw + 1.8), (0, y1 + .5, hw + 1.8), (x0, y1 + .5, hw)], [(0, 1, 2, 3)], "il_roof")
    # mezanin belakang
    mb.box(x0, 3.0, 3.5, x1 - 2.0, y1, 3.7, "il_steel")
    for xx in (x0 + 4, x0 + 9, x0 + 14):
        mb.box(xx - .1, 2.9, 0, xx + .1, 3.1, 3.5, "il_steel")
    for k in range(int((x1 - 2.0 - x0) / .16)):
        xx = x0 + k * .16
        mb.box(xx, 2.98, 3.7, xx + .025, 3.02, 4.8, "il_mesh")
    mb.box(x0, 2.96, 4.75, x1 - 2.0, 3.04, 4.85, "il_steel")
    for j in range(10):                                                        # tangga
        T.beam(mb, (x1 - 1.4, 3.0 - j * .02, 0), (x1 - 1.4, 3.0, 3.6), .04, "il_steel") if j == 0 else None
        mb.box(x1 - 1.9, 2.7 - j * .32, .36 * j, x1 - .9, 3.0 - j * .32, .36 * j + .06, "il_wood")
    # meja kayu kaki besi + kursi hitam
    tables = [(-5.5, -3.0), (-2.0, -3.4), (1.6, -3.0), (-5.0, .3), (-1.4, .1), (2.4, .2), (5.6, -2.0)]
    for tx, ty in tables:
        mb.box(tx - 1.0, ty - .55, 1.18, tx + 1.0, ty + .55, 1.28, "il_wood")
        for sx in (-.85, .85):
            mb.box(tx + sx - .04, ty - .45, 0, tx + sx + .04, ty + .45, 1.18, "il_steel")
        for sy in (-.95, .95):
            for sx in (-.5, .5):
                mb.box(tx + sx - .25, ty + sy - .25, .7, tx + sx + .25, ty + sy + .25, .78, "il_black")
                for qx in (-.2, .2):
                    mb.box(tx + sx + qx - .03, ty + sy - .03, 0, tx + sx + qx + .03, ty + sy + .03, .7, "il_black")
        mb.cyl(tx - .3, ty, 1.28, 1.6, .12, "cup_blue", n=8)
        mb.cyl(tx + .35, ty + .1, 1.28, 1.52, .11, "cup_w", n=8)
    # meja bar (kanan belakang bawah mezanin)
    L.rbox(mb, 2.6, 4.0, 0, 7.0, 5.2, 1.6, "il_counter", c=.05)
    mb.box(2.5, 3.9, 1.6, 7.1, 5.3, 1.7, "il_wood")
    mb.box(5.4, 4.6, 1.7, 6.4, 5.2, 2.4, "il_chrome")                           # mesin kopi
    for k in range(6):
        mb.cyl(3.0 + k * .4, 4.6, 1.7, 1.98, .13, ("cup_blue", "cup_w")[k % 2], n=8)
    # dracaena dalam pot
    for px, py in ((x0 + .8, y0 + .8), (x0 + .8, 2.2), (7.8, -4.8)):
        C.plant_pot(mb, px, py, 1.4)
    mb.build()
    menu = G.img_plane(name + "_menu", "menu_nobar", h=2.6, loc=(4.6, y1 - .06, 2.0), em=.9)
    # layar nobar besar di dinding kiri
    scr = tv(name + "_scr", "tv_match", 7.0, (x0 + .2, -.6, 2.6), math.pi / 2, 1.6, stand=False)
    # lampu sangkar + kipas plafon
    lm = W.MB(name + "_pend")
    fans = []
    for k, (px, py) in enumerate([(t[0], t[1]) for t in tables[:6]]):
        lm.box(px - .02, py - .02, 4.0, px + .02, py + .02, hw - .2, "il_black")
        lm.cyl(px, py, 3.6, 4.05, .22, "il_black", n=8)
        lm.sphere(px, py, 3.72, .14, "il_bulb")
        point(f"{name}_pl{k}", (px, py, 3.4), 160, (1, .74, .42), .3)
    lmo = lm.build()
    V.glow(lmo, {"il_bulb": 12.0})
    for k, (fx, fy) in enumerate(((-3.5, -1.5), (3.5, -1.5))):
        fm = W.MB(f"{name}_fan{k}")
        fm.box(-.04, -.04, -.8, .04, .04, 0, "il_black")
        fm.cyl(0, 0, -.95, -.75, .2, "il_black", n=10)
        for a in range(3):
            ang = a * 2 * math.pi / 3
            fm.poly([(math.cos(ang - .12) * .2, math.sin(ang - .12) * .2, -.86), (math.cos(ang + .12) * .2, math.sin(ang + .12) * .2, -.86),
                     (math.cos(ang + .08) * 1.6, math.sin(ang + .08) * 1.6, -.86), (math.cos(ang - .08) * 1.6, math.sin(ang - .08) * 1.6, -.86)],
                    [(0, 1, 2, 3)], "il_black")
        fo = fm.build((fx, fy, hw - .3))
        fo.keyframe_insert("rotation_euler", frame=1)
        fo.rotation_euler.z = 2 * math.pi * n_frames / 30 * 1.2
        fo.keyframe_insert("rotation_euler", frame=n_frames)
        fans.append(fo)
    wb = W.MB(name + "_wb")
    for k in range(9):
        wb.sphere(x0 + 1.2 + k * 1.9, y1 - .3, 4.5, .13, "il_bulb")
    V.glow(wb.build(), {"il_bulb": 8.0})
    V.area(name + "_amb", (2, -14, 10), (0, 0, 2), 2600, 16, (1, .86, .7))
    point(name + "_scrl", (x0 + 2.0, -.6, 4.4), 120, (.6, .78, 1.0), 1.0)
    people_ = []
    if people:
        k = 0
        for tx, ty in tables:
            for sy in (-.95, .95):
                if rnd.random() < .2:
                    continue
                p = L.character(f"{name}_p{k}", B.BOBO[k % len(B.BOBO)], (tx + rnd.choice((-.5, .5)), ty + sy, 0),
                                -math.pi / 2 + rnd.uniform(-.4, .2))
                C.sit(p, .78)
                people_.append(p)
                k += 1
        bar = L.character(name + "_bar", dict(skin="skin1", top="il_black", sleeve="il_black", bottom="c_black",
                                               shoe="shoe_dk", hair="short", hair_col="hair_blk", acc=()),
                          (4.6, 5.8, 0), math.pi)
        L.pose(bar, "arms_fwd")
    return {"screen": scr, "menu": menu, "people": people_, "bar": (4.6, 4.6, 2.2), "fans": fans,
            "tables": tables}


# ================================================================== SET: gang perumahan nobar (malam)
def gang_nobar(name="gn", people=True, seed=21):
    """gang lebar 7 (y -3.5..3.5) diapit dua deret rumah; layar tancap di ujung (x 15); warga menghadap +x.
    Rumah kiri depan terbuka (ruang tamu, keluarga di sofa depan TV)."""
    rnd = random.Random(seed)
    night(strength=.28, moon=.45)
    g = W.MB(name + "_g")
    g.box(-22, -16, -1.4, 22, 16, -.02, "dio_soil")
    g.box(-22, -4.2, -.02, 22, 4.2, .02, "fac_con")
    g.box(-22, -16, -.02, 22, -4.2, .12, "walk_n")
    g.box(-22, 4.2, -.02, 22, 16, .12, "walk_n")
    g.build()
    T_ = OJ.T
    k = 0
    for side in (-1, 1):
        for j, x in enumerate(range(-18, 22, 8)):
            if side == -1 and j == 1:
                continue                                    # slot ruang tamu terbuka
            mb, h = T_.house(f"{name}_h{k}", 6.6, 7.0, rnd, rnd.choice(("wall_cream2", "wall_peach", "wall_beige")),
                             rnd.choice(("roof_orange", "roof_brown")))
            ob = mb.build((x, side * 8.6, -T_.Z + .1))
            ob.rotation_euler.z = 0 if side == 1 else math.pi
            ob.scale = (1.25, 1.25, 1.25)
            if rnd.random() < .7:                           # jendela biru TV
                point(f"{name}_win{k}", (x, side * 4.9, 1.6), 40, (.45, .62, 1.0), .6)
            k += 1
    # ruang tamu terbuka (cutaway) di (x -10, y -8.6)
    rx, ry = -10.0, -8.6
    lr = W.MB(name + "_lr")
    lr.box(rx - 3.8, ry - 4, .12, rx + 3.8, ry + 3.8, .2, "rug")
    lr.box(rx - 3.8, ry - 4.2, .12, rx + 3.8, ry - 3.8, 4.2, "wall_cream2")
    lr.box(rx - 4.2, ry - 4.2, .12, rx - 3.8, ry + 3.8, 4.2, "wall_cream2")
    L.rbox(lr, rx - 2.4, ry + .8, .2, rx + 2.4, ry + 2.0, 1.0, "sofa", c=.12)
    L.rbox(lr, rx - 2.4, ry + 1.8, .2, rx + 2.4, ry + 2.4, 1.9, "sofa2", c=.12)
    lr.box(rx - 1.2, ry - 1.2, .2, rx + 1.2, ry - .2, .75, "il_wood")
    for j in range(4):
        lr.cyl(rx - .8 + j * .5, ry - .7, .75, .95, .14, ("pkl_yel", "pkl_red", "cup_w", "kopi")[j], n=8)
    lr.box(rx - 1.8, ry - 3.6, .2, rx + 1.8, ry - 3.1, 1.2, "il_wood")
    lr.build()
    tvh = tv(name + "_tvh", "tv_match2", 3.0, (rx, ry - 3.3, 1.25), math.pi, 1.5)
    point(name + "_lrl", (rx, ry, 3.6), 220, (1, .86, .66), 1.0)
    point(name + "_tvl", (rx, ry - 2.4, 2.0), 80, (.55, .72, 1.0), .6)
    # layar tancap di ujung gang
    sc = W.MB(name + "_scr")
    for sy in (-3.0, 3.0):
        sc.box(16.6, sy - .08, 0, 16.76, sy + .08, 6.6, "kp_pole")
    sc.box(16.6, -3.1, 6.5, 16.76, 3.1, 6.6, "kp_pole")
    sc.box(17.2, -1.0, .12, 18.2, 1.0, .9, "il_screen")                       # speaker
    sc.build()
    scr = G.img_plane(name + "_scri", "tv_match", w=5.6, loc=(16.5, 0, 2.6), rot_z=-math.pi / 2, em=1.7)
    proj = W.MB(name + "_proj")
    proj.box(-1.4, -.3, .9, -.8, .3, 1.15, "il_screen")
    proj.box(-1.3, -.25, 0, -.9, .25, .9, "il_wood")
    proj.build()
    # lampu untai di atas gang
    sb = W.MB(name + "_str")
    for x in range(-4, 16, 1):
        z = 4.6 - .35 * math.sin((x + 4) * math.pi / 6) ** 2
        for sy in (-2.6, 2.6):
            sb.sphere(x, sy, z, .1, "str_bulb")
    V.glow(sb.build(), {"str_bulb": 9.0})
    for x in range(-18, 18, 6):
        point(f"{name}_sl{x}", (x, 0, 4.2), 110, (1, .82, .55), .8)
    point(name + "_scrl", (14.5, 0, 3.5), 220, (.6, .78, 1.0), 2.0)
    V.area(name + "_amb", (-30, -10, 16), (0, 0, 1), 2200, 18, (.7, .78, 1.0))
    # tikar + kursi plastik + warga
    mat = W.MB(name + "_mat")
    for k, (mx, my) in enumerate(((4.0, -1.6), (4.0, 1.6), (8.0, 0))):
        mat.box(mx - 1.4, my - 1.2, .02, mx + 1.4, my + 1.2, .05, ("tikar", "tikar2")[k % 2])
    chairs = [(-4.0 + i * 2.0, j * 1.6) for i in range(4) for j in (-1, 0, 1)]
    for k, (cx_, cy_) in enumerate(chairs):
        col = ("pl_chair", "pl_chair2", "pl_chair3")[k % 3]
        mat.box(cx_ - .3, cy_ - .3, .5, cx_ + .3, cy_ + .3, .58, col)
        mat.box(cx_ - .34, cy_ - .3, .58, cx_ - .28, cy_ + .3, 1.15, col)
        for sx in (-.26, .26):
            for sy in (-.26, .26):
                mat.box(cx_ + sx - .03, cy_ + sy - .03, 0, cx_ + sx + .03, cy_ + sy + .03, .5, col)
    mat.build()
    people_ = []
    if people:
        k = 0
        for (cx_, cy_) in chairs:
            if rnd.random() < .15:
                continue
            p = L.character(f"{name}_p{k}", B.BOBO[k % len(B.BOBO)], (cx_, cy_, 0), math.pi / 2)
            C.sit(p, .58)
            if rnd.random() < .3:
                p["armR"].rotation_euler = (0, -2.7, 0)
                p["armL"].rotation_euler = (0, 2.7, 0)
            people_.append(p)
            k += 1
        for (mx, my) in ((4.0, -1.6), (4.0, 1.6), (8.0, 0)):
            for dy in (-.6, .6):
                p = L.character(f"{name}_t{k}", B.BOBO[k % len(B.BOBO)], (mx + rnd.uniform(-.6, .6), my + dy, 0),
                                math.pi / 2, s=1.0)
                C.sit(p, .12)
                people_.append(p)
                k += 1
        for j, (fx, fy) in enumerate(((rx - 1.4, ry + 1.2), (rx, ry + 1.2), (rx + 1.4, ry + 1.2))):
            p = L.character(f"{name}_f{j}", ("bobotoh", "bobotoh3", "bobotoh2")[j], (fx, fy, 0), 0.0,
                            s=1.0 if j == 1 else 1.25)
            C.sit(p, 1.0)
            people_.append(p)
    return {"screen": scr, "tv_home": tvh, "people": people_, "living": (rx, ry, 1.5), "proj": (-1.1, 0, 1.0)}
