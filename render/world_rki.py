"""Dunia video "Rokok ilegal: setorannya Rp0, duitnya pindah ke kantong siapa?" (RKI, part 2 cukai rokok).
Kota diorama PALING LUAS (412 x 282 m) — gabungan kota GGM + laut IDM:
  - Utara     : KAS NEGARA (menara + plaza bendera) dan KANTOR BEA CUKAI (menggantikan billboard; mobil dinas parkir,
                papan LED kampanye "cek pita cukai" di atap).
  - Tengah    : Jalan UMKM dengan WARUNG ROKOK 24 JAM.
  - Timur     : PABRIK ROKOK LEGAL (generik, tanpa logo merek) + buruh; kampung buruh di selatannya dengan GUDANG
                ROKOK ILEGAL (gudang seng berkarat, kardus polos menumpuk) yang sedang DIRAZIA: mobil dinas,
                petugas berseragam, tumpukan kardus sitaan bergaris kuning.
  - Selatan   : kebun tembakau + LAUT; di pantai tenggara DERMAGA KAYU "jalur tikus": dua kapal kayu sarat kardus,
                gudang transit seng, truk boks hitam, kuli memanggul kardus.
  - Jalan     : mobil, motor, tronton pabrik, dan MOBIL BOKS HITAM pengedar.
city_rki(n, night=False) — versi malam: langit biru gelap, bulan, lampu dermaga/gudang/jalan menyala.
Nama instansi ditulis sebagai teks biasa (bukan logo resmi). Bungkus rokok GENERIK."""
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
import world_laundry as L  # noqa: E402
import world_prk as R  # noqa: E402
import world_tahu as T  # noqa: E402
import world_vap as V  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_ggm as GG  # noqa: E402   (Q.kk_outlet = warung rokok)
import world_amdk as A  # noqa: E402
import world_ekp as E  # noqa: E402
import world_idm as WI  # noqa: E402

G0 = Q.G0
XE = GG.XE
YS, QUAY_Y = WI.YS, WI.QUAY_Y
TOB = (166.0, -112.0, 226.0, -70.0)            # kebun tembakau (dipersempit; timurnya cove penyelundup)
COVE = (228.0, -117.4, XE, -86.0)              # halaman tanah cove
JETTY_X = 246.0
GUD = (194.0, -50.0, 224.0, -24.0)             # petak gudang ilegal di kampung buruh timur
GUD_C = (209.0, -36.0)
FAC = WI.FAC

lp.PAL.update({
    "bc_navy": "#163A7C", "bc_navy2": "#0F2758", "bc_gold": "#E0A92A", "bc_white": "#F3F5F7", "bc_glass": "#4A6E99",
    "van_k": "#202329", "van_k2": "#33373F", "zinc": "#9AA1AA", "zinc2": "#7B828C", "rust": "#94522F",
    "rust2": "#6E3A22", "crate": "#B98A50", "crate2": "#94693A", "tape": "#F6D21E", "tape2": "#1B1B1B",
    "boat_w": "#B88A56", "boat_w2": "#8B6238", "boat_b": "#2F6C9E", "boat_r": "#B8302A", "tarp_b": "#2D5FA8",
    "jetty": "#7B5839", "jetty2": "#5B3F27", "lamp_on": "#FFD98A", "head_on": "#FFF2C8", "tail_on": "#FF3B30",
    "sirene_r": "#FF2B2B", "sirene_b": "#2B6BFF",
})


def _text(name, body, loc, size, key="hd_white", em=0.0, rot=(math.pi / 2, 0, 0), depth=.1):
    return WI._text(name, body, loc, size, key, em, rot, depth)


# ================================================================== props kecil
def carton(mb, x, y, z, w=1.1, d=.8, h=.7, key_="crate"):
    """kardus polos (tanpa merek) + selotip coklat tua di tengah."""
    mb.box(x - w / 2, y - d / 2, z, x + w / 2, y + d / 2, z + h, key_)
    mb.box(x - w / 2 - .01, y - .06, z, x + w / 2 + .01, y + .06, z + h + .01, "crate2")


def carton_pile(mb, x, y, z, nx=3, ny=2, nz=3, w=1.1, d=.8, h=.7, seed=1):
    rnd = random.Random(seed)
    for i in range(nx):
        for j in range(ny):
            top = nz - (rnd.random() < .35)
            for k in range(top):
                carton(mb, x + (i - (nx - 1) / 2) * (w + .04), y + (j - (ny - 1) / 2) * (d + .04), z + k * h, w, d, h,
                       "crate" if (i + j + k) % 3 else "crate2")


def tape_line(mb, pts, z=.9, key_="tape"):
    """garis pembatas kuning-hitam antara tiang."""
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(bx - ax, by - ay) / .6))
        for i in range(n):
            u0, u1 = i / n, (i + 1) / n
            k = key_ if i % 2 == 0 else "tape2"
            T.beam(mb, (ax + (bx - ax) * u0, ay + (by - ay) * u0, z), (ax + (bx - ax) * u1, ay + (by - ay) * u1, z),
                   .06, k)
    for (px, py) in pts:
        mb.cyl(px, py, 0, z + .15, .06, "q_steel", n=6)


def van(name, loc=(0, 0, 0), rot_z=0.0, s=1.0, body="van_k", lights=False):
    """mobil boks hitam (engkel) menghadap +X, panjang ±7,2."""
    mb = W.MB(name)
    mb.box(-3.6, -1.15, .55, 3.0, 1.15, .85, "van_k2")
    L.rbox(mb, 1.6, -1.15, .7, 3.6, 1.15, 2.7, body, c=.2)
    mb.box(3.1, -1.0, 1.7, 3.62, 1.0, 2.55, "cr_glass")
    mb.box(2.0, -1.17, 1.75, 2.9, 1.17, 2.5, "cr_glass")
    L.rbox(mb, -3.6, -1.25, .8, 1.5, 1.25, 3.4, body, c=.12)
    for x in (-2.4, 2.4):
        for sy in (-1, 1):
            mb.disc_y(x, sy * 1.12 + (.16 if sy > 0 else 0), .5, .5, .32, "tire2", n=12)
    for sy in (-1, 1):
        mb.box(3.58, sy * .72 - .18, 1.05, 3.66, sy * .72 + .18, 1.3, "head_on" if lights else "cr_light")
        mb.box(-3.66, sy * .9 - .15, 1.0, -3.6, sy * .9 + .15, 1.35, "tail_on" if lights else "cr_tail")
    ob = mb.build(loc, rot_z)
    ob.scale = (s, s, s)
    if lights:
        V.glow(ob, {"head_on": 6.0, "tail_on": 4.0})
    return ob


def bc_car(name, loc, rot_z=0.0, s=.62, siren=False):
    """mobil dinas putih bergaris biru tua + tulisan BEA CUKAI (teks biasa) + lampu rotator."""
    car = R.car(name, loc, rot_z, "bc_white", s)
    mb = W.MB(name + "_st")
    mb.box(-2.8, -1.215, 1.05, 2.8, 1.215, 1.3, "bc_navy")
    mb.box(-2.82, -1.22, 1.3, 2.82, 1.22, 1.36, "bc_gold")
    if siren:
        mb.box(-.5, -.5, 2.45, .5, -.02, 2.7, "sirene_r")
        mb.box(-.5, .02, 2.45, .5, .5, 2.7, "sirene_b")
    st = mb.build()
    st.parent = car
    if siren:
        V.glow(st, {"sirene_r": 6.0, "sirene_b": 6.0})
    for sy, nm in ((-1, "l"), (1, "r")):
        t = _text(name + "_t" + nm, "BEA CUKAI", (0, sy * 1.23, .72), .42, "bc_navy", 0.0,
                  rot=(math.pi / 2, 0, 0 if sy < 0 else math.pi), depth=.02)
        t.parent = car
    return car


def officer(name, loc, rot=0.0, hold=None):
    look = dict(skin="skin2", top="bc_navy", sleeve="bc_navy", bottom="bc_navy2", shoe="shoe_dk", hair="cap",
                hair_col="bc_navy2", acc=())
    p = L.character(name, look, loc, rot, hold=hold)
    mb = W.MB(name + "_v")
    mb.box(.06, -.21, 1.2, .18, -.18, 1.3, "bc_gold")                       # lencana
    mb.box(-.29, -.05, 1.05, .29, .05, 1.1, "bc_gold")                       # sabuk
    g = mb.build()
    g.parent = p["body"]
    return p


def boat(name, loc, L_=14.0, B_=3.6, rot_z=0.0, cargo=True, seed=1):
    """kapal kayu: lambung kayu bergaris biru-merah, rumah kemudi kecil, muatan kardus ditutup terpal biru.
    Haluan ke +X, pivot di garis air."""
    rnd = random.Random(seed)
    mb = W.MB(name)
    h = B_ / 2
    mb.box(-L_ / 2, -h, -.8, L_ / 2 - 2.5, h, 1.4, "boat_w")
    mb.poly([(L_ / 2 - 2.5, -h, -.8), (L_ / 2 + .6, 0, .4), (L_ / 2 - 2.5, h, -.8), (L_ / 2 - 2.5, -h, 1.4),
             (L_ / 2 + 1.0, 0, 1.9), (L_ / 2 - 2.5, h, 1.4)], [(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 5)], "boat_w")
    mb.box(-L_ / 2 - .02, -h - .02, .7, L_ / 2 - 2.5, h + .02, 1.0, "boat_b")
    mb.box(-L_ / 2 - .02, -h - .02, 1.0, L_ / 2 - 2.5, h + .02, 1.12, "boat_r")
    mb.box(-L_ / 2, -h, 1.4, L_ / 2 - 2.5, h, 1.5, "boat_w2")
    mb.box(-L_ / 2 + .3, -1.0, 1.5, -L_ / 2 + 3.0, 1.0, 3.4, "boat_w")             # rumah kemudi
    mb.box(-L_ / 2 + .2, -1.15, 3.4, -L_ / 2 + 3.1, 1.15, 3.6, "boat_b")
    mb.box(-L_ / 2 + 3.0, -.7, 2.2, -L_ / 2 + 3.04, .7, 3.0, "cr_glass")
    if cargo:
        for i in range(4):
            for j in range(2):
                for k in range(2 + (rnd.random() < .5)):
                    carton(mb, -L_ / 2 + 4.0 + i * 1.6, (j - .5) * 1.1, 1.5 + k * .7, 1.45, 1.0, .7)
        mb.box(-L_ / 2 + 3.3, -1.25, 3.05, -L_ / 2 + 9.6, 1.25, 3.2, "tarp_b")
    ob = mb.build(loc, rot_z)
    return ob


# ================================================================== dasar diorama
def base_plate():
    """dasar IDM (laut selatan) tetapi darat tenggara = kebun tembakau + cove tanah (bukan pelabuhan beton)."""
    X0, Y0, X1, Y1 = Q.X0, QUAY_Y, XE, Q.Y1
    g = W.MB("r_ground")
    g.box(X0, Y0, -3.6, X1, Y1, -.3, "dio_soil")
    g.box(X0, YS, -3.6, X1, Y0, -1.6, "dio_soil")
    for z in (-1.3, -2.5):
        g.box(X0 - .02, YS - .02, z - .2, X1 + .02, Y1 + .02, z, "dio_soil2")
    g.box(X0 + .5, YS + .5, -4.6, X1 - .5, Y1 - .5, -3.6, "dio_base")
    g.box(X0, Y0, -.3, X1, Y1, 0, "pk_ground")
    g.box(X0, Y0, 0, X1, Y1, G0 - .02, "pk_grass")
    g.box(X0, YS, -1.6, X1, Y0 - .6, -.9, "sea")
    g.box(X0, Y0 - .6, -1.6, X1, Y0, G0, "quay2")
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
    g.box(FAC[0], FAC[2], G0 - .015, FAC[1], FAC[3], G0 + .02, "gg_yard")
    tx0, ty0, tx1, ty1 = TOB
    g.box(tx0, ty0, G0 - .015, tx1, ty1, G0 + .02, "gg_soil")
    for yy in range(int(ty0) + 1, int(ty1), 2):
        g.box(tx0 + .5, yy, G0 + .02, tx1 - .5, yy + .7, G0 + .12, "gg_soil2")
    cx0, cy0, cx1, cy1 = COVE
    g.box(cx0, cy0, G0 - .015, cx1, cy1, G0 + .03, "gg_soil2")
    gx0, gy0, gx1, gy1 = GUD
    g.box(gx0, gy0 - 4, G0 - .015, gx1, gy1, G0 + .03, "if_yard")                  # halaman gudang (beton retak)
    g.build()
    sea = W.MB("r_sea_hi")
    rnd = random.Random(2)
    for k in range(160):
        x = rnd.uniform(Q.X0 + 4, XE - 4)
        y = rnd.uniform(YS + 4, QUAY_Y - 4)
        sea.box(x, y, -.9, x + rnd.uniform(2, 6), y + .18, -.88, "foam_w")
    V.glow(sea.build(), {"foam_w": .4})
    rim = W.MB("r_rim")
    t = .14
    for (ax, ay, bx, by) in ((X0, YS, X1, YS), (X0, Y1, X1, Y1), (X0, YS, X0, Y1), (X1, YS, X1, Y1)):
        rim.box(min(ax, bx) - t, min(ay, by) - t, -3.7, max(ax, bx) + t, max(ay, by) + t, -3.5, "n_cyan")
    V.glow(rim.build(), {"n_cyan": 5.0})
    for k, (bx, by) in enumerate(((X0, YS), (X1, YS), (X0, Y1), (X1, Y1))):
        mb_ = W.MB(f"r_beam{k}")
        mb_.box(bx - .2, by - .2, -14, bx + .2, by + .2, -4.6, "n_red")
        V.glow(mb_.build(), {"n_red": 4.0})
    st = V.stage(center=((X0 + X1) / 2, -30), size=620, sp=6.0, grid_key="hd_grid", grid_em=2.0, fade=(170, 500),
                 dome_r=760, dome_h=860)
    for ob in st.values():
        ob.location.z = -14.0


# ================================================================== kantor bea cukai (plaza billboard)
def bea_cukai():
    cx, cy = Q.BB_C
    out = {}
    mb = W.MB("bc_off")
    mb.box(cx - 15, cy - 12, G0 - .01, cx + 15, cy + 8, G0 + .06, "tw_plaza")
    ow, od, oh = 24.0, 11.0, 15.0
    y0 = cy - 1.0
    mb.box(cx - ow / 2, y0, G0, cx + ow / 2, y0 + od, G0 + oh, "bc_white")
    for fl in range(4):
        z = G0 + 1.4 + fl * 3.4
        mb.box(cx - ow / 2 + .6, y0 - .08, z, cx + ow / 2 - .6, y0 + .02, z + 2.3, "bc_glass")
        mb.box(cx - ow / 2, y0 - .25, z + 2.35, cx + ow / 2, y0, z + 2.6, "bc_white")
    mb.box(cx - ow / 2 - .2, y0 - .3, G0 + oh, cx + ow / 2 + .2, y0 + od + .2, G0 + oh + 1.0, "bc_navy")
    mb.box(cx - ow / 2 - .25, y0 - .35, G0 + oh, cx + ow / 2 + .25, y0 + od + .25, G0 + oh + .22, "bc_gold")
    mb.box(cx - 11.0, y0 - .45, G0 + oh + 1.0, cx + 11.0, y0 + .2, G0 + oh + 3.6, "bc_navy")      # papan nama
    mb.box(cx - 4.5, y0 - 3.2, G0 + 3.4, cx + 4.5, y0, G0 + 3.7, "bc_navy")                        # kanopi lobi
    for x in (cx - 4.2, cx + 4.2):
        mb.box(x - .15, y0 - 3.1, G0, x + .15, y0 - 2.8, G0 + 3.4, "bc_white")
    # tiang bendera
    mb.cyl(cx - 11, cy - 9, G0, G0 + 12, .1, "q_steel", n=6)
    mb.box(cx - 10.9, cy - 9.03, G0 + 10.5, cx - 8.3, cy - 8.97, G0 + 11.2, "flag_red")
    mb.box(cx - 10.9, cy - 9.03, G0 + 9.8, cx - 8.3, cy - 8.97, G0 + 10.5, "tee")
    # rangka papan LED kampanye di atap
    for x in (cx - 7.5, cx + 7.5):
        mb.box(x - .3, y0 + 4.5, G0 + oh + 1.0, x + .3, y0 + 5.1, G0 + oh + 4.0, "kp_pole")
    mb.box(cx - 9.4, y0 + 4.4, G0 + oh + 3.8, cx + 9.4, y0 + 5.2, G0 + oh + 14.6, "q_led")
    ob = mb.build()
    V.glow(ob, {"bc_glass": .25})
    _text("bc_tx", "KANTOR BEA CUKAI", (cx, y0 - .5, G0 + oh + 1.75), 1.45, "bc_gold", .5, depth=.12)
    _text("bc_tx2", "PENGAWASAN & PENINDAKAN", (cx, y0 - 3.25, G0 + 3.45), .38, "bc_white", .2, depth=.03)
    bb = G.img_plane("bc_bb", "bb_rki", w=18.4, loc=(cx, y0 + 4.35, G0 + oh + 4.2), em=1.3)
    cars = []
    for k in range(3):
        cars.append(bc_car(f"bc_car{k}", (cx - 8 + k * 8, cy - 6.5, G0), math.pi / 2, .62))
    out["center"] = (cx, y0, G0 + oh / 2)
    out["face"] = (cx, y0 - .5, G0 + oh + 2.5)
    out["bb"] = bb
    out["cars"] = cars
    return out


# ================================================================== pabrik rokok legal (generik)
def factory_legal(n_frames, people=True):
    out = GG.factory_gg(n_frames, people=people)
    for k in ("logo", "gate_sign", "hall_em"):                    # tanpa logo/nama merek: pabrik legal generik
        ob = out.get(k)
        if ob is not None:
            bpy.data.objects.remove(ob, do_unlink=True)
    ox, oy, oz = out["office"]
    bd = W.MB("fl_board")
    bd.box(ox - 8.5, oy + 4.6, oz + 1.2, ox + 8.5, oy + 5.4, oz + 4.4, "gg_cream")
    bd.build()
    _text("fl_tx", "PABRIK ROKOK", (ox, oy + 4.5, oz + 2.15), 1.7, "gg_red", .3, depth=.12)
    _text("fl_gate", "PABRIK ROKOK LEGAL", (176.0, GG.FAC_Y0 - .55, G0 + 6.75), .95, "gg_cream", .6, depth=.06)
    _text("fl_hall", "BERPITA CUKAI", (GG.HALLS_X[2], GG.HALL_Y0 - .55, G0 + 6.0), 1.1, "gg_navy", 0.0, depth=.06)
    out["board"] = (ox, oy + 4.5, oz + 3.0)
    return out


# ================================================================== kampung + gudang ilegal + razia
def kampung_rki(seed=23):
    rnd = random.Random(seed)
    walls = ("wall_cream2", "wall_peach", "wall_beige", "laundry_wall")
    roofs = ("roof_orange", "roof_brown")
    x0, y0, x1, y1 = GG.KAMPUNG_E
    gx0, gy0, gx1, gy1 = GUD
    k = 0
    for y in range(int(y0) + 4, int(y1) - 2, 9):
        for x in range(int(x0) + 4, int(x1) - 2, 8):
            if gx0 - 4 < x < gx1 + 4 and gy0 - 4 < y < gy1 + 4:
                continue
            if rnd.random() < .1:
                continue
            mb, h = T.house(f"rk{k}", rnd.uniform(5.2, 6.4), rnd.uniform(5.4, 6.4), rnd, rnd.choice(walls),
                            rnd.choice(roofs))
            mb.build((x + rnd.uniform(-.5, .5), y + rnd.uniform(-.5, .5), G0 - T.Z))
            k += 1
    b = W.MB("r_cbd_e")
    for x in range(166, 256, 12):
        w_, d_ = rnd.uniform(7, 9), rnd.uniform(5, 6)
        h = rnd.uniform(8, 16)
        b.box(x - w_ / 2, -12.0 - d_ / 2, G0, x + w_ / 2, -12.0 + d_ / 2, G0 + h, rnd.choice(("ct_white", "ct_con",
                                                                                              "ct_glass2")))
    b.build()


def gudang_gelap(n_frames, people=True, seed=31):
    """gudang seng berkarat (muka menghadap -Y ke boulevard selatan), rolling door setengah terbuka; di dalam
    tumpukan kardus polos + mesin linting sederhana. Di halaman: razia — 2 mobil dinas (rotator), 1 truk boks
    sitaan, 6 petugas, tumpukan kardus sitaan dikelilingi garis kuning."""
    rnd = random.Random(seed)
    cx, cy = GUD_C
    w, d, h = 22.0, 14.0, 7.0
    y0 = cy - d / 2
    out = {}
    mb = W.MB("gd_shell")
    mb.box(cx - w / 2, y0, G0, cx - w / 2 + .3, y0 + d, G0 + h, "zinc")
    mb.box(cx + w / 2 - .3, y0, G0, cx + w / 2, y0 + d, G0 + h, "zinc")
    mb.box(cx - w / 2, y0 + d - .3, G0, cx + w / 2, y0 + d, G0 + h, "zinc")
    mb.box(cx - w / 2, y0, G0 + 4.6, cx + w / 2, y0 + .3, G0 + h, "zinc")            # muka atas pintu
    mb.box(cx - w / 2, y0, G0, cx - 4.2, y0 + .3, G0 + 4.6, "zinc")                 # muka samping pintu
    mb.box(cx + 4.2, y0, G0, cx + w / 2, y0 + .3, G0 + 4.6, "zinc")
    for x in range(int(cx - w / 2), int(cx + w / 2), 1):                             # alur seng
        mb.box(x, y0 - .04, G0, x + .12, y0, G0 + h, "zinc2")
    mb.prism_x([(y0 - .6, G0 + h), (y0 + d + .6, G0 + h), (cy, G0 + h + 2.6)], cx - w / 2 - .5, cx + w / 2 + .5,
               "rust")
    for k in range(6):
        mb.box(cx - w / 2 + 2 + k * 3.4, y0 - .55, G0 + h + .1, cx - w / 2 + 3.2 + k * 3.4, y0 + 2.0, G0 + h + .9,
               "rust2")                                                                   # tambalan karat
    mb.box(cx - 4.2, y0 - .05, G0 + 2.6, cx + 4.2, y0 + .25, G0 + 4.6, "wr_shutter")   # rolling door setengah
    mb.box(cx - w / 2 + .3, y0 + .3, G0, cx + w / 2 - .3, y0 + d - .3, G0 + .05, "q_floor")
    shell = mb.build()
    inn = W.MB("gd_in")                                                               # isi gudang
    for i in range(5):
        carton_pile(inn, cx - 8 + i * 4.0, y0 + d - 3.0, G0, 3, 2, 4, 1.1, .8, .7, seed + i)
    inn.box(cx - 2.0, y0 + 4.0, G0, cx + 2.0, y0 + 6.0, G0 + 1.4, "van_k2")           # mesin linting
    inn.cyl(cx - 1.2, y0 + 5.0, G0 + 1.4, G0 + 2.2, .5, "q_steel", n=12)
    inn.box(cx + .2, y0 + 4.4, G0 + 1.4, cx + 1.8, y0 + 5.6, G0 + 1.9, "q_steel")
    inn.build()
    _text("gd_tx", "GUDANG", (cx - 7.8, y0 - .1, G0 + 5.6), .6, "rust2", 0.0, depth=.04)
    # halaman razia
    yard = W.MB("gd_yard")
    sx_, sy_ = cx + 4.0, y0 - 5.0
    carton_pile(yard, sx_, sy_, G0, 4, 3, 3, 1.1, .8, .7, seed + 9)
    tape_line(yard, [(sx_ - 3.4, sy_ - 2.2), (sx_ + 3.4, sy_ - 2.2), (sx_ + 3.4, sy_ + 2.2), (sx_ - 3.4, sy_ + 2.2),
                     (sx_ - 3.4, sy_ - 2.2)], z=G0 + .95)
    tape_line(yard, [(cx - w / 2 - 1, y0 - 1.2), (cx - 5, y0 - 1.2)], z=G0 + .95)
    tape_line(yard, [(cx + 5, y0 - 1.2), (cx + w / 2 + 1, y0 - 1.2)], z=G0 + .95)
    yo = yard.build()
    V.glow(yo, {"tape": .4})
    out["seized"] = (sx_, sy_, G0 + 2.2)
    sg = _text("gd_sita", "DISITA", (sx_, sy_ - 2.45, G0 + 1.25), .5, "tape", .6, depth=.03)
    out["sita_tx"] = sg
    out["cars"] = [bc_car("gd_bc0", (cx - 9.0, y0 - 6.5, G0), .25, .62, siren=True),
                   bc_car("gd_bc1", (cx - 4.0, y0 - 9.5, G0), -.15, .62, siren=True)]
    tr = A.tronton("gd_tr", "box", livery=False)
    tr.location = (cx + 14.0, y0 - 8.0, G0)
    tr.rotation_euler.z = math.pi
    tr.scale = (.62, .62, .62)
    out["truck"] = tr
    offs = []
    if people:
        spots = [(cx - 2.5, y0 - 2.0, math.pi), (cx + 1.5, y0 - 2.4, math.pi + .4), (sx_ - 3.9, sy_, -1.2),
                 (sx_ + 3.9, sy_ + .5, 1.6), (cx - 7.5, y0 - 4.0, .3), (cx + 9.0, y0 - 6.0, -.8)]
        for k, (x, y, r) in enumerate(spots):
            offs.append(officer(f"gd_of{k}", (x, y, G0), r, hold="tablet" if k == 2 else None))
        for k in range(2):                                                            # petugas memanggul kardus
            p = A.worker(f"gd_kr{k}", "buruh", (cx - 1.0 + k * 2.4, y0 + 1.5, G0), math.pi, hold="carton")
            L.walk_to(p, [(cx - 1.0 + k * 2.4, y0 + 1.5), (sx_ - 2.0 + k, sy_ + 1.0)], 1 + k * 20, speed=1.0)
    out["officers"] = offs
    out["center"] = (cx, y0, G0 + 4.0)
    out["front"] = (cx, y0 - 1.0, G0 + 2.0)
    out["shell"] = shell
    return out


# ================================================================== cove penyelundup
def cove(n_frames, night=False, people=True, seed=41):
    """dermaga kayu menjorok ke laut + 2 kapal kayu bermuatan kardus, gudang transit seng, truk boks hitam
    (pintu belakang terbuka), kuli memanggul kardus dari kapal ke truk; lampu dermaga."""
    rnd = random.Random(seed)
    out = {}
    jx = JETTY_X
    mb = W.MB("cv_jetty")
    mb.box(jx - 1.6, QUAY_Y - 30, G0 - .1, jx + 1.6, QUAY_Y + .2, G0 + .15, "jetty")
    for k in range(int(30 / 1.2)):
        y = QUAY_Y - 30 + k * 1.2
        mb.box(jx - 1.62, y, G0 + .15, jx + 1.62, y + .08, G0 + .17, "jetty2")
    for y in range(int(QUAY_Y - 30), int(QUAY_Y), 4):
        for sx in (-1, 1):
            mb.cyl(jx + sx * 1.5, y, -1.6, G0 + .5, .16, "jetty2", n=6)
    mb.box(jx + 1.6, QUAY_Y - 28, G0 - .1, jx + 8, QUAY_Y - 25, G0 + .15, "jetty")   # dermaga-T
    # gudang transit seng
    sx, sy = 238.0, -100.0
    mb.box(sx - 6, sy - 5, G0, sx + 6, sy + 5, G0 + 4.8, "zinc")
    mb.prism_x([(sy - 5.5, G0 + 4.8), (sy + 5.5, G0 + 4.8), (sy, G0 + 6.6)], sx - 6.4, sx + 6.4, "rust")
    mb.box(sx - 3, sy - 5.05, G0, sx + 3, sy - 4.95, G0 + 3.6, "van_k")
    carton_pile(mb, sx + 8.5, sy - 2.0, G0, 3, 2, 3, 1.1, .8, .7, seed)
    carton_pile(mb, jx, QUAY_Y - 6.0, G0 + .15, 2, 2, 2, 1.1, .8, .7, seed + 1)
    jo = mb.build()
    out["boats"] = [boat("cv_b0", (jx - 4.6, QUAY_Y - 18.0, -.9), 15.0, 3.8, math.pi / 2, True, 1),
                    boat("cv_b1", (jx + 5.0, QUAY_Y - 31.0, -.9), 13.0, 3.4, math.pi * .45, True, 2)]
    for k, b in enumerate(out["boats"]):                                             # goyang pelan
        z0 = b.location.z
        for f in range(1, n_frames + 1, 15):
            b.location.z = z0 + .12 * math.sin(f / 15 + k)
            b.rotation_euler.x = .02 * math.sin(f / 20 + k)
            b.keyframe_insert("location", frame=f)
            b.keyframe_insert("rotation_euler", frame=f)
    out["truck"] = van("cv_van", (jx - 6.5, QUAY_Y + 4.5, G0), math.pi, 1.0, lights=night)
    out["van2"] = van("cv_van2", (sx - 1.0, sy - 8.5, G0), math.pi, 1.0, lights=night)
    out["jetty"] = (jx, QUAY_Y - 15.0, G0)
    out["shed"] = (sx, sy, G0 + 4.0)
    if people:
        for k in range(5):
            y0 = QUAY_Y - 20 + k * 4.0
            p = A.worker(f"cv_k{k}", "buruh", (jx + rnd.uniform(-.6, .6), y0, G0 + .15), 0.0, hold="carton")
            L.walk_to(p, [(jx, y0), (jx, QUAY_Y + 1.0), (jx - 2.0, QUAY_Y + 4.5)], 1 + k * 12, speed=1.1)
    lamps = []
    for k, (x, y) in enumerate(((jx + 1.7, QUAY_Y - 6), (jx + 1.7, QUAY_Y - 22), (sx + 6.5, sy - 5.5))):
        lm = W.MB(f"cv_lm{k}")
        lm.cyl(x, y, G0, G0 + 5.0, .1, "q_steel", n=6)
        lm.box(x - .35, y - .35, G0 + 5.0, x + .35, y + .35, G0 + 5.4, "lamp_on")
        lo = lm.build()
        V.glow(lo, {"lamp_on": 5.0 if night else 1.0})
        if night:
            lamps.append(E.point(f"cv_pl{k}", (x, y, G0 + 4.6), 900, (1, .82, .5), .6))
    out["lamps"] = lamps
    return out


# ================================================================== mobil boks hitam pengedar
def road_vans(n_frames, night=False, seed=11):
    rnd = random.Random(seed)
    out = []
    lanes = []
    for (b0, b1) in Q.BLV:
        lanes += [(b1 - 2.0, -1), (b0 + 2.0, 1)]
    for k in range(6):
        y, dirn = lanes[k % len(lanes)]
        ob = van(f"rv{k}", (0, y, G0), 0 if dirn > 0 else math.pi, .62, lights=night)
        xs = rnd.uniform(-130, XE - 30)
        for fk in (1, n_frames):
            ob.location.x = xs + dirn * 7.0 * (fk - 1) / 30
            ob.keyframe_insert("location", frame=fk)
        out.append(ob)
    return out


# ================================================================== kota lengkap
def city_rki(n_frames, seed=3, people=True, night=False):
    Q.X1 = XE
    if GG.AVE_E not in Q.AVE:
        Q.AVE = tuple(Q.AVE) + (GG.AVE_E,)
    V.setup_day_light()
    base_plate()
    info = {"kas": GG.kas_negara(), "bc": bea_cukai()}
    info["shops"] = Q.umkm_street(n_frames, people=people)
    info["warung"] = [s for s in info["shops"] if s.get("kind") == "warungrokok"][0]
    Q.ruko_back()
    Q.cbd()
    Q.kampung()
    kampung_rki()
    info["gud"] = gudang_gelap(n_frames, people=people)
    info["fac"] = factory_legal(n_frames, people=people)
    GG.TOB = TOB
    info["tob"] = GG.tobacco_field(people=people)
    info["cove"] = cove(n_frames, night=night, people=people)
    info["cars"] = Q.dressing(n_frames)
    info["vans"] = road_vans(n_frames, night=night)
    info["rtrucks"] = GG.road_trucks(n_frames)
    info["tugs"] = WI.tugboats(n_frames)
    sc = bpy.context.scene
    for bg in sc.world.node_tree.nodes:
        if bg.type == "BACKGROUND" and bg.name == "Background":
            bg.inputs["Color"].default_value = lp.hex_rgba("#14204A")
            bg.inputs["Strength"].default_value = .8
    if night:
        E.night(bg="#1B2758", strength=.55, moon=1.4)
        for ob in bpy.data.objects:
            if ob.type == "LIGHT" and ob.data.type == "SUN" and ob.data.energy > 1.4:
                ob.data.energy = 1.4
        V.area("r_nfill", (200, -180, 120), (230, -100, 0), 60000, 120, (.62, .72, 1.0))
    return info
