"""Dunia video "Rokok Rp26.000: yang paling untung bukan pabriknya" (cukai rokok & Gudang Garam).
Kota diorama LEBIH LUAS (412 x 222 m) — kota QRIS diperluas ke timur:
  - Barat-tengah : Jalan UMKM (28 usaha) + WARUNG ROKOK 24 jam (etalase rokok, penjual, pembeli) di deret utara.
  - Utara        : kompleks KAS NEGARA (menara + gedung berpilar + plaza bendera) dan billboard harga rokok.
  - Timur (baru) : kawasan PABRIK ROKOK PT Gudang Garam Tbk — deret gudang produksi beratap biru dengan segitiga
                   putih (mengikuti emblem resminya), kantor pusat + papan logo, cerobong, gudang tembakau & cengkeh,
                   halaman muat tronton, buruh; di selatannya KEBUN TEMBAKAU + rumah pengering + kampung buruh.
  - Boulevard & avenue: mobil, motor, tronton keluar pabrik.
Bungkus rokok di video GENERIK (tanpa merek). city_ggm() mengembalikan dict titik penting."""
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
import world_kpr as KP  # noqa: E402,F401  (palet gedung)
import world_amdk as A  # noqa: E402
import world_qrs as Q  # noqa: E402

G0 = Q.G0
XE = 262.0                                     # tepi timur kota yang diperluas (dulu 150)
AVE_E = (152.0, 160.0)                         # avenue baru pemisah kota lama & kawasan industri
FAC_X0, FAC_X1, FAC_Y0, FAC_Y1 = 166.0, 256.0, 12.0, 100.0
OFFICE_C = (184.0, 28.0)
HALLS_X = [200.0, 211.0, 222.0, 233.0, 244.0]  # deret gudang produksi (lebar 10)
HALL_Y0, HALL_Y1 = 24.0, 66.0
CHIM = (250.0, 80.0)
TOB = (166.0, -112.0, 256.0, -70.0)            # kebun tembakau
KAMPUNG_E = (166.0, -50.0, 256.0, -18.0)
WR_IDX = 3                                     # posisi warung rokok di deret utara (menggantikan outlet kopi)

lp.PAL.update({
    "gg_navy": "#1B2A6E", "gg_gable": "#F3F0E4", "gg_wall": "#EAE2D0", "gg_red": "#C4161D", "gg_red2": "#8E1015",
    "gg_cream": "#F1E7BE", "gg_chim": "#B9B3A9", "gg_chim2": "#A8231E", "gg_leaf": "#4E8A2C", "gg_leaf2": "#6EAA3B",
    "gg_leaf3": "#3D7224", "gg_dry": "#C39437", "gg_dry2": "#9A6B25", "gg_soil": "#6F4D30", "gg_soil2": "#5B3E27",
    "gg_bale": "#B37B37", "gg_sack": "#D8C7A0", "gg_clove": "#7C3A22", "gg_barn": "#7D5634", "gg_barn2": "#5E3F25",
    "gg_glass": "#3E5D82", "gg_frame": "#D7DCE2", "gg_fence": "#4A4F58", "gg_yard": "#9DA2A8",
    "wr_yellow": "#F4C51C", "wr_green": "#1E8E4A", "wr_shutter": "#B9BEC4", "wr_cab": "#DCE7EE",
    "pk_r": "#C9141F", "pk_w": "#F4F0E8", "pk_b": "#1E3F8F", "pk_g": "#2F7D3A", "pk_k": "#22201E", "pk_o": "#E37B1E",
    "pk_s": "#D9D4C7", "pk_y": "#E9C640", "kas_gold": "#C79A2E", "kas_navy": "#14295E",
})


def _text(name, body, loc, size, key="q_white", em=0.0, rot=(math.pi / 2, 0, 0), depth=.1):
    return H.text(name, body, size, key, depth=depth, loc=loc, rot=rot, emission=em)


# ------------------------------------------------------------------ bungkus rokok generik
def pack3d(name, s=1.0, loc=(0, 0, 0), rot_z=0.0, polos=False, pita=True, em=1.0):
    """bungkus 12 batang (5,5 x 2,2 x 8,8 cm diskalakan): badan + muka bertekstur + pita cukai di tutup.
    Pivot bawah-tengah; skala 1 = tinggi .88."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    w, d, h = .55, .22, .88
    mb = W.MB(name + "_b")
    side = "pk_s" if polos else "pk_w"
    mb.box(-w / 2, -d / 2, 0, w / 2, d / 2, h, side)
    mb.box(-w / 2 - .003, -d / 2 - .003, h * .41, w / 2 + .003, d / 2 + .003, h * .71, "pk_k" if polos else "pk_r")
    mb.box(-w / 2 - .004, -d / 2 - .004, h * .6, w / 2 + .004, d / 2 + .004, h, "pk_k")
    body = mb.build()
    body.parent = root
    fr_ = G.img_plane(name + "_f", "pack_polos" if polos else "pack_front", h=h, loc=(0, -d / 2 - .004, 0), em=em)
    fr_.parent = root
    bk = G.img_plane(name + "_bk", "pack_polos" if polos else "pack_front", h=h, loc=(0, d / 2 + .004, 0),
                     rot_z=math.pi, em=em * .8)
    bk.parent = root
    if pita and not polos:
        pt = G.img_plane(name + "_pt", "pita", w=w * .9, loc=(0, -d / 2 - .007, h - .2), em=em)
        pt.parent = root
        top = W.MB(name + "_pt2")
        top.box(-w * .45, -d / 2 - .006, h - .01, w * .45, d / 2 + .006, h + .006, "pk_g")
        tb = top.build()
        tb.parent = root
    root.location = loc
    root.rotation_euler.z = rot_z
    root.scale = (s, s, s)
    return root


def cig(mb, x, y, z, s=1.0, rot=0.0, lie=False):
    """sebatang rokok (filter oranye + badan putih)."""
    L_ = .85 * s
    r = .045 * s
    if lie:
        ca, sa = math.cos(rot), math.sin(rot)
        n = 8
        for k in range(2):
            a0, a1 = (0, .26) if k == 0 else (.26, 1.0)
            key = "pk_o" if k == 0 else "pk_w"
            pts = []
            for i in range(n):
                t = 2 * math.pi * i / n
                pts.append((math.cos(t) * r, math.sin(t) * r))
            vs = []
            for u in (a0, a1):
                for (py, pz) in pts:
                    lx = (u - .5) * L_
                    vs.append((x + lx * ca - py * sa, y + lx * sa + py * ca, z + r + pz))
            faces = [list(range(n)), list(range(2 * n - 1, n - 1, -1))]
            faces += [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
            mb.poly(vs, faces, key)
    else:
        mb.cyl(x, y, z, z + L_ * .26, r, "pk_o", n=8)
        mb.cyl(x, y, z + L_ * .26, z + L_, r, "pk_w", n=8)


# ------------------------------------------------------------------ warung rokok (menggantikan outlet kopi di Q)
def warung_rokok(name, cx, rnd):
    """kios kelontong 24 jam bercat hijau-kuning: rolling door terbuka, etalase kaca berisi deretan bungkus rokok
    warna-warni, rak dinding penuh bungkus, kulkas minuman, renteng sachet, gantungan; penjual di balik etalase,
    pembeli di depan menyodorkan uang. Muka menghadap -y (deret utara)."""
    w, d = 8.6, 6.4
    y0 = Q.ROW_N
    root = bpy.data.objects.new(name + "_root", None)
    lp._link(root)
    mb = W.MB(name)
    h1, h2 = 4.2, 7.2
    mb.box(-w / 2 - .3, -3.2, 0, w / 2 + .3, 0, .14, "tw_plaza")
    mb.box(-w / 2, 0, 0, -w / 2 + .35, d, h2, "wr_green")
    mb.box(w / 2 - .35, 0, 0, w / 2, d, h2, "wr_green")
    mb.box(-w / 2, d - .3, 0, w / 2, d, h2, "q_wall1")
    mb.box(-w / 2 + .35, .3, .14, w / 2 - .35, d - .3, .16, "q_floor")
    mb.box(-w / 2 + .35, d - .32, .16, w / 2 - .35, d - .3, h1 - .1, "q_int")
    mb.box(-w / 2, 0, h1, w / 2, .3, h2, "wr_green")                          # muka lantai atas
    for wx in (-2.0, 2.0):
        mb.box(wx - 1.2, -.05, h1 + 1.0, wx + 1.2, .02, h1 + 2.4, "q_win")
    mb.box(-w / 2 - .1, -.1, h2, w / 2 + .1, d + .1, h2 + .3, "q_wall2")
    mb.box(-w / 2 + .2, -.55, 3.2, w / 2 - .2, -.05, h1 - .05, "wr_yellow")   # papan nama
    mb.box(-w / 2 + .2, -.6, 3.12, w / 2 - .2, -.5, 3.2, "wr_green")
    mb.box(-w / 2 + .35, .05, h1 - .5, w / 2 - .35, .35, h1 - .1, "wr_shutter")  # rolling door tergulung
    # etalase kaca depan (setinggi pinggang) berisi rak bungkus
    ex0, ex1, ey0, ey1 = -3.4, 2.4, .55, 1.25
    mb.box(ex0, ey0, .14, ex1, ey1, .55, "q_wood")
    mb.box(ex0, ey0 - .02, .55, ex1, ey0, 1.3, "q_glass")
    mb.box(ex0, ey0, 1.3, ex1, ey1, 1.36, "q_glass")
    mb.box(ex0 - .03, ey0 - .03, 1.3, ex0, ey1, 1.36, "q_steel")
    pk_cols = ("pk_r", "pk_w", "pk_b", "pk_g", "pk_k", "pk_y", "pk_r", "pk_o")
    for row, zz in enumerate((.6, .95)):
        for k in range(14):
            x = ex0 + .22 + k * .41
            c = pk_cols[(k + row * 3) % len(pk_cols)]
            mb.box(x - .14, ey0 + .12, zz, x + .14, ey0 + .24, zz + .3, c)
            mb.box(x - .14, ey0 + .11, zz + .18, x + .14, ey0 + .12, zz + .3, "pk_w")
    # rak dinding belakang penuh bungkus rokok
    for r_ in range(5):
        z = .7 + r_ * .55
        mb.box(-3.6, d - .85, z - .05, 2.6, d - .35, z, "q_wood2")
        for k in range(16):
            x = -3.45 + k * .38
            c = pk_cols[(k * 3 + r_) % len(pk_cols)]
            mb.box(x - .13, d - .75, z, x + .13, d - .62, z + .38, c)
            mb.box(x - .13, d - .76, z + .26, x + .13, d - .75, z + .38, "pk_w")
    # kulkas minuman + renteng sachet + galon
    mb.box(2.9, d - 1.5, .16, 3.95, d - .4, 2.6, "wr_cab")
    for k in range(4):
        mb.box(3.0, d - 1.52, .5 + k * .52, 3.85, d - 1.5, .9 + k * .52, ("q_red", "q_food4", "q_green", "q_cyan")[k])
    for k in range(7):
        x = -3.2 + k * .8
        for j in range(5):
            mb.box(x - .14, .32, h1 - .7 - j * .3, x + .14, .36, h1 - .45 - j * .3,
                   ("q_red", "q_food4", "q_cyan", "q_orange", "q_green")[(k + j) % 5])
    shell = mb.build()
    shell.parent = root
    V.glow(shell, {"wr_yellow": .35, "q_int": .15})
    tx = _text(name + "_tx", "WARUNG 24 JAM", (0, -.58, 3.38), .55, "wr_green", .2, depth=.06)
    tx.parent = root
    root.location = (cx, y0, G0)
    seller = L.character(name + "_s", "owner", (cx - 1.1, y0 + 1.85, G0 + .14), 0.0)
    buyer = L.character(name + "_b", "cowok", (cx + 1.1, y0 - .45, G0 + .14), math.pi - .55)
    note = W.MB(name + "_note")
    note.box(-.22, -.03, 0, .22, .03, .2, "money_red")
    no = note.build((cx + .55, y0 + .7, G0 + 1.38))
    stand = (cx + 1.8, y0 + .9, G0 + 1.5)
    return {"root": root, "kind": "warungrokok", "label": "WARUNG 24 JAM", "cx": cx, "facing": -1, "stand": stand,
            "sign": (cx, y0 - .6, G0 + 3.7), "front": (cx, y0 - 1.6, G0 + 1.2), "counter": (cx - .5, y0 + .9, G0 + 1.4),
            "sticker": (cx - 3.6, y0 + .2, G0 + 1.7), "w": w, "kk": True, "seller": seller, "buyer": buyer,
            "note": no}


Q.kk_outlet = warung_rokok


# ------------------------------------------------------------------ dasar diorama (diperluas ke timur)
def base_plate():
    X0, Y0, X1, Y1 = Q.X0, Q.Y0, XE, Q.Y1
    g = W.MB("g_ground")
    g.box(X0, Y0, -.3, X1, Y1, 0, "pk_ground")
    g.box(X0, Y0, -3.6, X1, Y1, -.3, "dio_soil")
    for z in (-1.3, -2.5):
        g.box(X0 - .02, Y0 - .02, z - .2, X1 + .02, Y1 + .02, z, "dio_soil2")
    g.box(X0 + .5, Y0 + .5, -4.6, X1 - .5, Y1 - .5, -3.6, "dio_base")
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
    u0, u1 = Q.UMKM
    g.box(Q.UX[0], u0, G0 - .015, Q.UX[1], u1, G0 + .005, "pk_asph")
    g.box(Q.UX[0], u1, G0 - .015, Q.UX[1], Q.ROW_N, G0 + .1, "tw_plaza")
    g.box(Q.UX[0], Q.ROW_S, G0 - .015, Q.UX[1], u0, G0 + .1, "tw_plaza")
    for xx in range(int(Q.UX[0]) + 2, int(Q.UX[1]), 6):
        if not (Q.AVE[0][0] - 2 < xx < Q.AVE[0][1] + 2):
            g.box(xx, (u0 + u1) / 2 - .1, G0 + .005, xx + 3, (u0 + u1) / 2 + .1, G0 + .02, "pk_line")
    # halaman pabrik (beton) + kebun tembakau (tanah)
    g.box(FAC_X0, FAC_Y0, G0 - .015, FAC_X1, FAC_Y1, G0 + .02, "gg_yard")
    tx0, ty0, tx1, ty1 = TOB
    g.box(tx0, ty0, G0 - .015, tx1, ty1, G0 + .02, "gg_soil")
    for yy in range(int(ty0) + 1, int(ty1), 2):
        g.box(tx0 + .5, yy, G0 + .02, tx1 - .5, yy + .7, G0 + .12, "gg_soil2")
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
    st = V.stage(center=((X0 + X1) / 2, -5), size=560, sp=6.0, grid_key="hd_grid", grid_em=2.2, fade=(150, 460),
                 dome_r=700, dome_h=800)
    for ob in st.values():
        ob.location.z = -14.0


# ------------------------------------------------------------------ kas negara + billboard
def kas_negara():
    cx, cy = Q.BI_C
    out = {}
    tw = W.MB("kas_tower")
    tw.box(cx - 9, cy - 4, G0, cx + 9, cy + 10, G0 + 46, "bi_white")
    for k in range(13):
        x = cx - 8.4 + k * 1.4
        tw.box(x - .18, cy - 4.5, G0 + 8, x + .18, cy - 4.0, G0 + 42, "bi_fin")
    for z in range(10, 42, 4):
        tw.box(cx - 8.6, cy - 4.2, G0 + z, cx + 8.6, cy - 4.05, G0 + z + 2.6, "bi_glass")
    tw.box(cx - 9.6, cy - 4.6, G0 + 42, cx + 9.6, cy + 10.6, G0 + 48.5, "kas_navy")
    tw.box(cx - 9.7, cy - 4.7, G0 + 42, cx + 9.7, cy + 10.7, G0 + 42.4, "kas_gold")
    tw.box(cx - 10, cy - 5, G0, cx + 10, cy + 11, G0 + 8, "bi_base")
    tw.build()
    tx = _text("kas_tx", "KAS NEGARA", (cx, cy - 4.75, G0 + 44.3), 2.3, "kas_gold", 1.6, depth=.25)
    out["crown"] = (cx, cy - 5, G0 + 45)
    out["text"] = tx
    mb, hh = H.gov_office("kas_old", 24.0, 10.0)
    mb.build((cx, cy - 16, G0 - H.Z))
    out["old"] = (cx, cy - 16, hh)
    _text("kas_tx2", "PENERIMAAN NEGARA", (cx, cy - 21.3, G0 + 7.6), .8, "kas_navy", 0.0)
    pz = W.MB("kas_plaza")
    pz.box(cx - 14, cy - 30, G0 - .01, cx + 14, cy - 22, G0 + .06, "tw_plaza")
    for i, x in enumerate((cx - 6, cx, cx + 6)):
        pz.box(x - .1, cy - 26, G0, x + .1, cy - 25.8, G0 + 11, "kp_pole")
        pz.box(x + .1, cy - 26, G0 + 9.6, x + 2.6, cy - 25.95, G0 + 10.3, "flag_red")
        pz.box(x + .1, cy - 26, G0 + 8.9, x + 2.6, cy - 25.95, G0 + 9.6, "tee")
    pz.build()
    out["plaza"] = (cx, cy - 26)
    out["face"] = (cx, cy - 6, G0 + 30)
    return out


def price_billboard():
    cx, cy = Q.BB_C
    pz = W.MB("g_bbplaza")
    pz.box(cx - 15, cy - 12, G0 - .01, cx + 15, cy + 8, G0 + .06, "tw_plaza")
    for xx in (cx - 10, cx + 10):
        pz.box(xx - .6, cy - .6, G0, xx + .6, cy + .6, G0 + 12, "kp_pole")
    pz.box(cx - 13.4, cy - .9, G0 + 11.5, cx + 13.4, cy + .8, G0 + 27.0, "q_led")
    pz.build()
    im = G.img_plane("g_bb_im", "bb_ggm", w=26.0, loc=(cx, cy - 1.0, G0 + 12.0), em=1.6)
    return {"img": im, "center": (cx, cy - 1.0, G0 + 19.5)}


# ------------------------------------------------------------------ kawasan pabrik
def _hall(mb, x, w, y0, y1, h=7.0):
    """gudang produksi khas emblem: dinding krem, atap pelana biru tua memanjang, muka segitiga putih dengan
    jendela bulat, pita merah di kaki."""
    mb.box(x - w / 2, y0, G0, x + w / 2, y1, G0 + h, "gg_wall")
    mb.box(x - w / 2 - .05, y0 - .05, G0, x + w / 2 + .05, y1 + .05, G0 + .9, "gg_red")
    mb.prism_y([(x - w / 2 - .5, G0 + h), (x + w / 2 + .5, G0 + h), (x, G0 + h + 4.6)], y0 - .4, y1 + .4, "gg_navy")
    mb.prism_y([(x - w / 2 + .3, G0 + h + .05), (x + w / 2 - .3, G0 + h + .05), (x, G0 + h + 4.1)], y0 - .45, y0 - .4,
               "gg_gable")
    mb.disc_y(x, y0 - .5, G0 + h + 1.5, .55, .06, "gg_navy", n=14)
    mb.box(x - 2.2, y0 - .1, G0, x + 2.2, y0 + .02, G0 + 4.6, "wr_shutter")          # pintu besar
    mb.box(x - 2.5, y0 - .12, G0 + 4.6, x + 2.5, y0 + .02, G0 + 5.0, "gg_navy")
    for k in range(int((y1 - y0) / 4)):                                                # jendela pita samping
        yy = y0 + 2 + k * 4
        for sx in (-1, 1):
            mb.box(x + sx * (w / 2 + .02) - .03, yy, G0 + 3.6, x + sx * (w / 2 + .02) + .03, yy + 2.6, G0 + 5.4,
                   "gg_glass")


def factory_gg(n_frames, seed=7, people=True):
    rnd = random.Random(seed)
    out = {}
    mb = W.MB("gg_fac")
    # pagar depan + gerbang + pos satpam
    for x in range(int(FAC_X0), int(FAC_X1), 2):
        if 170 < x < 182:
            continue
        mb.box(x, FAC_Y0, G0, x + .1, FAC_Y0 + .15, G0 + 1.8, "gg_fence")
    mb.box(FAC_X0, FAC_Y0, G0 + 1.6, 170.0, FAC_Y0 + .15, G0 + 1.75, "gg_fence")
    mb.box(182.0, FAC_Y0, G0 + 1.6, FAC_X1, FAC_Y0 + .15, G0 + 1.75, "gg_fence")
    for gx in (170.2, 181.8):
        mb.box(gx - .5, FAC_Y0 - .5, G0, gx + .5, FAC_Y0 + .5, G0 + 6.4, "gg_red")
    mb.box(169.6, FAC_Y0 - .5, G0 + 6.4, 182.4, FAC_Y0 + .5, G0 + 7.8, "gg_red")
    mb.box(183.5, FAC_Y0 + 1.0, G0, 187.0, FAC_Y0 + 3.8, G0 + 2.9, "gg_wall")
    mb.box(183.3, FAC_Y0 + .8, G0 + 2.9, 187.2, FAC_Y0 + 4.0, G0 + 3.2, "gg_red")
    # kantor pusat 6 lantai (kaca + bingkai), papan logo lebar di atas, emblem di atap
    ox, oy = OFFICE_C
    ow, od, oh = 22.0, 12.0, 22.0
    mb.box(ox - ow / 2, oy - od / 2, G0, ox + ow / 2, oy + od / 2, G0 + oh, "gg_wall")
    for fl in range(6):
        z = G0 + 1.2 + fl * 3.4
        mb.box(ox - ow / 2 + .6, oy - od / 2 - .08, z, ox + ow / 2 - .6, oy - od / 2 + .02, z + 2.4, "gg_glass")
        mb.box(ox - ow / 2, oy - od / 2 - .3, z + 2.45, ox + ow / 2, oy - od / 2, z + 2.7, "gg_frame")
    mb.box(ox - ow / 2 - .2, oy - od / 2 - .2, G0 + oh, ox + ow / 2 + .2, oy + od / 2 + .2, G0 + oh + .6, "gg_red")
    mb.box(ox - 4, oy - od / 2 - 3, G0 + 3.2, ox + 4, oy - od / 2, G0 + 3.5, "gg_red")         # kanopi lobi
    for x in (ox - 3.7, ox + 3.7):
        mb.box(x - .15, oy - od / 2 - 2.9, G0, x + .15, oy - od / 2 - 2.6, G0 + 3.2, "gg_frame")
    mb.box(ox - 8, oy - 1, G0 + oh + .6, ox + 8, oy + 1, G0 + oh + 1.2, "gg_fence")             # dudukan papan
    for x in (ox - 6, ox + 6):
        mb.box(x - .15, oy - .15, G0 + oh + .6, x + .15, oy + .15, G0 + oh + 3.0, "gg_fence")
    # cerobong belang merah-putih
    cx_, cy_ = CHIM
    for k in range(8):
        mb.cyl(cx_, cy_, G0 + k * 4.0, G0 + (k + 1) * 4.0, 1.7 - k * .08, "gg_chim2" if k % 2 else "gg_chim", n=16,
               r_top=1.7 - (k + 1) * .08)
    # gudang produksi (deret khas emblem) + gudang tembakau & cengkeh + halaman muat
    for x in HALLS_X:
        _hall(mb, x, 10.0, HALL_Y0, HALL_Y1, 7.0)
    for (gx, gy, gw, gd) in ((176.0, 56.0, 16.0, 14.0), (176.0, 80.0, 16.0, 14.0), (218.0, 86.0, 30.0, 14.0)):
        mb.box(gx - gw / 2, gy - gd / 2, G0, gx + gw / 2, gy + gd / 2, G0 + 6.5, "gg_wall")
        mb.prism_x([(gy - gd / 2 - .5, G0 + 6.5), (gy + gd / 2 + .5, G0 + 6.5), (gy, G0 + 9.4)], gx - gw / 2 - .4,
                   gx + gw / 2 + .4, "gg_red2")
        mb.box(gx - 3, gy - gd / 2 - .1, G0, gx + 3, gy - gd / 2 + .02, G0 + 4.4, "wr_shutter")
    # tumpukan bal tembakau & karung cengkeh di depan gudang
    for i in range(4):
        for j in range(2):
            for k in range(2 - j % 2 + 1):
                mb.box(167.5 + i * 1.6, 45.0 + j * 1.3, G0 + k * .9, 168.9 + i * 1.6, 46.2 + j * 1.3, G0 + .88 + k * .9,
                       "gg_bale")
    for i in range(5):
        for k in range(2):
            mb.cyl(179.0 + i * 1.1, 47.0, G0 + k * .55, G0 + .55 + k * .55, .45, "gg_sack", n=8)
    # garis parkir halaman muat
    for k in range(6):
        mb.box(196.0 + k * 9, 14.5, G0 + .02, 196.2 + k * 9, 21.5, G0 + .05, "pk_line")
    fac = mb.build()
    V.glow(fac, {"gg_glass": .25})
    lg = G.img_plane("gg_lgw", "lg_gg_wide", w=15.0, loc=(ox, oy - 1.05, G0 + oh + 1.3), em=1.1)
    sg = _text("gg_gate", "PT GUDANG GARAM Tbk", (176.0, FAC_Y0 - .55, G0 + 6.75), 1.0, "gg_cream", .6, depth=.06)
    em_ = G.img_plane("gg_emh", "lg_gg_em", h=4.0, loc=(HALLS_X[2], HALL_Y0 - .52, G0 + 6.9 + .25), em=1.0)
    _text("gg_t1", "GUDANG TEMBAKAU", (176.0, 56.0 - 7.05, G0 + 5.2), .7, "gg_navy", 0.0, depth=.05)
    _text("gg_t2", "GUDANG CENGKEH", (176.0, 80.0 - 7.05, G0 + 5.2), .7, "gg_navy", 0.0, depth=.05)
    out["logo"], out["gate_sign"], out["hall_em"] = lg, sg, em_
    out["office"] = (ox, oy - od / 2, G0 + oh)
    out["gate"] = (176.0, FAC_Y0, G0)
    out["halls"] = [(x, HALL_Y0, G0 + 7.0) for x in HALLS_X]
    out["bales"] = (171.0, 46.0, G0 + 1.0)
    out["chim"] = (cx_, cy_, G0 + 32)
    # tronton parkir di halaman muat + yang keluar gerbang
    out["trucks"] = []
    for k in range(4):
        tr = A.tronton(f"gg_tp{k}", "box", livery=False)
        tr.location = (200.0 + k * 9 - 4.5, 18.0, G0)
        tr.rotation_euler.z = math.pi / 2
        tr.scale = (.62, .62, .62)
        out["trucks"].append(tr)
    # buruh
    if people:
        wk = []
        for k in range(10):
            x = rnd.uniform(188, 248)
            y = rnd.uniform(14.5, 22.5)
            p = A.worker(f"gg_w{k}", ("buruh", "operator", "qc")[k % 3], (x, y, G0), rnd.uniform(0, 6.28))
            if k % 2 == 0:
                L.walk_to(p, [(x, y), (x + rnd.choice((-1, 1)) * 8, y)], 1, speed=1.2)
            wk.append(p)
        out["workers"] = wk
    return out


def tobacco_field(seed=13, people=True):
    """kebun tembakau: baris tanaman (batang + 6-8 daun lebar menjuntai), rumah pengering kayu, petani."""
    rnd = random.Random(seed)
    tx0, ty0, tx1, ty1 = TOB
    mb = W.MB("gg_tob")
    for yy in range(int(ty0) + 1, int(ty1) - 1, 2):
        x = tx0 + 1.2
        while x < tx1 - 1:
            if 236 < x < 252 and yy > ty1 - 16:          # tempat rumah pengering
                x += 1.5
                continue
            s = rnd.uniform(.8, 1.15)
            hz = 1.5 * s
            mb.cyl(x, yy + .35, G0 + .1, G0 + .1 + hz, .05, "gg_leaf3", n=5)
            nl = rnd.choice((6, 7, 8))
            for i in range(nl):
                a = 2 * math.pi * i / nl + rnd.uniform(-.2, .2)
                z = G0 + .3 + (i / nl) * hz * .85
                ln = (.9 - .35 * i / nl) * s
                ca, sa = math.cos(a), math.sin(a)
                bx, by = x, yy + .35
                tip = (bx + ca * ln, by + sa * ln, z - .25 * s)
                mid = (bx + ca * ln * .5, by + sa * ln * .5, z + .08)
                wv = .28 * s
                side = (-sa * wv, ca * wv)
                vs = [(bx, by, z), (mid[0] + side[0], mid[1] + side[1], mid[2]), tip,
                      (mid[0] - side[0], mid[1] - side[1], mid[2])]
                mb.poly(vs, [(0, 1, 2, 3)], "gg_leaf" if (i + int(x)) % 3 else "gg_leaf2")
            mb.sphere(x, yy + .35, G0 + .1 + hz + .1, .12, "gg_leaf2", sz=.1)
            x += rnd.uniform(1.4, 1.7)
    mb.build()
    # rumah pengering tembakau (tinggi, kayu, daun kering tergantung di teras)
    bx, by = 244.0, ty1 - 8
    br = W.MB("gg_barn")
    br.box(bx - 6, by - 4, G0, bx + 6, by + 4, G0 + 8.0, "gg_barn")
    br.prism_x([(by - 4.6, G0 + 8.0), (by + 4.6, G0 + 8.0), (by, G0 + 11.5)], bx - 6.5, bx + 6.5, "gg_barn2")
    for k in range(12):
        x = bx - 5.5 + k * 1.0
        br.box(x - .05, by - 4.1, G0 + .3, x + .05, by - 4.02, G0 + 7.8, "gg_barn2")
    for k in range(10):
        x = bx - 5.0 + k * 1.1
        for j in range(3):
            br.box(x - .2, by - 5.2, G0 + 2.2 + j * 1.6, x + .2, by - 4.9, G0 + 3.4 + j * 1.6, "gg_dry" if j % 2
                   else "gg_dry2")
    br.box(bx - 6, by - 5.6, G0 + 7.0, bx + 6, by - 4.0, G0 + 7.2, "gg_barn2")
    br.build()
    # pohon cengkeh di tepi kebun
    tr = W.MB("gg_clove")
    for k in range(10):
        x = tx0 + 4 + k * 9.3
        y = ty1 + 3.0
        tr.cyl(x, y, G0, G0 + 2.2, .2, "q_wood", n=6)
        tr.cyl(x, y, G0 + 1.6, G0 + 6.6, 1.7, "gg_leaf3", n=10, r_top=.2)
        for j in range(8):
            a = j * .8
            tr.sphere(x + math.cos(a) * 1.0, y + math.sin(a) * 1.0, G0 + 3.2 + (j % 3) * .9, .14, "gg_clove", sz=.12)
    tr.build()
    farmers = []
    if people:
        for k in range(6):
            x = rnd.uniform(tx0 + 6, tx1 - 22)
            y = rnd.uniform(ty0 + 6, ty1 - 6)
            p = L.character(f"gg_f{k}", ("bapak", "pekerja", "hijab2")[k % 3], (x, y, G0 + .1), rnd.uniform(0, 6.28))
            farmers.append(p)
    return {"barn": (bx, by - 4, G0 + 6), "center": ((tx0 + tx1) / 2, (ty0 + ty1) / 2, G0 + 1)}


def kampung_buruh(seed=23):
    rnd = random.Random(seed)
    walls = ("wall_cream2", "wall_peach", "wall_beige", "laundry_wall")
    roofs = ("roof_orange", "roof_brown")
    x0, y0, x1, y1 = KAMPUNG_E
    k = 0
    for y in range(int(y0) + 4, int(y1) - 2, 9):
        for x in range(int(x0) + 4, int(x1) - 2, 8):
            if rnd.random() < .1:
                continue
            mb, h = T.house(f"gk{k}", rnd.uniform(5.2, 6.4), rnd.uniform(5.4, 6.4), rnd, rnd.choice(walls),
                            rnd.choice(roofs))
            mb.build((x + rnd.uniform(-.5, .5), y + rnd.uniform(-.5, .5), G0 - T.Z))
            k += 1
    # gedung tambahan di blok utara timur (sisi jalan pabrik) supaya kota terasa padat
    b = W.MB("gg_cbd_e")
    for x in range(166, 256, 12):
        for y in (-12.0,):
            w_, d_ = rnd.uniform(7, 9), rnd.uniform(5, 6)
            h = rnd.uniform(8, 16)
            b.box(x - w_ / 2, y - d_ / 2, G0, x + w_ / 2, y + d_ / 2, G0 + h, rnd.choice(("ct_white", "ct_con",
                                                                                           "ct_glass2")))
    b.build()


def road_trucks(n_frames, seed=5):
    """tronton keluar pabrik melaju ke barat di boulevard (menuju kota)."""
    rnd = random.Random(seed)
    out = []
    b0, b1 = Q.BLV[0]
    for k in range(5):
        tr = A.tronton(f"gg_rt{k}", "box", livery=False)
        tr.scale = (.62, .62, .62)
        lane = b1 - 2.0 if k % 2 == 0 else b0 + 2.0
        dirn = -1 if k % 2 == 0 else 1
        tr.rotation_euler.z = math.pi if dirn < 0 else 0
        xs = rnd.uniform(-120, XE - 20)
        for fk in (1, n_frames):
            x = xs + dirn * 8.0 * (fk - 1) / 30
            tr.location = (x, lane, G0)
            tr.keyframe_insert("location", frame=fk)
        out.append(tr)
    return out


def city_ggm(n_frames, seed=3, people=True):
    """kota lengkap. Q.X1/AVE diperluas sebelum memanggil pembangun Q supaya jalan, pohon & lalu lintas ikut."""
    Q.X1 = XE
    if AVE_E not in Q.AVE:
        Q.AVE = tuple(Q.AVE) + (AVE_E,)
    V.setup_day_light()
    base_plate()
    info = {"kas": kas_negara(), "bb": price_billboard()}
    info["shops"] = Q.umkm_street(n_frames, people=people)
    info["warung"] = [s for s in info["shops"] if s.get("kind") == "warungrokok"][0]
    Q.ruko_back()
    Q.cbd()
    Q.kampung()
    kampung_buruh()
    info["fac"] = factory_gg(n_frames, people=people)
    info["tob"] = tobacco_field(people=people)
    info["cars"] = Q.dressing(n_frames)
    info["rtrucks"] = road_trucks(n_frames)
    sc = bpy.context.scene
    for bg in sc.world.node_tree.nodes:
        if bg.type == "BACKGROUND" and bg.name == "Background":
            bg.inputs["Color"].default_value = lp.hex_rgba("#14204A")
            bg.inputs["Strength"].default_value = .8
    return info
