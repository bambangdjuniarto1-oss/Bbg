"""Dunia video "Hadiah juara Persib Rp10,5 miliar belum dibayar" (lanjutan seri Persib).
Kota BANDUNG diorama DIPERLUAS (380 x 286 m, dari 248 x 180): semua kawasan video sebelumnya (GBLA, Gedung Sate,
Jl. Asia Afrika + papan sponsor, toko PERSIB, alun-alun & Masjid Raya, menara NexAI) + cincin kota baru:
  - Utara  : distrik perkantoran — Menara BRI (logo di puncak) & Kantor I.League berhadapan di ujung avenue.
  - Timur  : gedung Bursa Efek (dua menara + papan saham) untuk teaser part 3.
  - Barat & selatan : blok perkantoran + permukiman padat tambahan.
  - Jl. Asia Afrika: bus pawai juara (atap terbuka, trofi, pemain) + arak-arakan bobotoh.
Panggung neon memakai palet tegas biru Persib / emas / putih (tanpa ungu-pink), papan tulisan berupa pelat warna
solid + huruf putih tebal supaya terbaca jelas (bukan garis neon tipis)."""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_hotel as H  # noqa: E402
import world_laundry as L  # noqa: E402
import world_ojl as OJ  # noqa: E402
import world_psb as P  # noqa: E402
import world_vap as V  # noqa: E402
import world_gta as G  # noqa: E402
import world_bdg as B  # noqa: E402

G0 = B.G0
# ------------------------------------------------------------------ kota diperluas
EXT = (-190.0, -150.0, 190.0, 136.0)
BRI_C = (24.0, 108.0)          # menara BRI (menghadap -y, ke avenue)
ILG_C = (-28.0, 108.0)         # kantor I.League
IDX_C = (156.0, 4.0)           # Bursa Efek (menghadap -x? tidak: menghadap -y)
PARADE_Y = 1.0                 # lajur bus pawai di Jl. Asia Afrika (BLV pertama y -4..6)

# palet tegas: biru Persib, emas, putih, merah jelas, hijau jelas (tanpa ungu/pink)
lp.PAL.update({
    "vp_floor": "#050A17", "vp_dome": "#071230", "hd_grid": "#2F64FF", "bd_dark": "#0C1630", "bd_dark2": "#132249",
    "n_gold": "#FFC21A", "n_cyan": "#3FC6FF", "n_red": "#FF3B3B", "n_green": "#2EE06F", "n_white": "#F4F7FF",
    "n_blue": "#2F6BFF",
    "hd_blue": "#1F56E8", "hd_gold": "#F5B400", "hd_red": "#E3262E", "hd_green": "#18B85A", "hd_white": "#FEFEFD",
    "hd_navy": "#0E1E4A", "hd_ink": "#0B1330", "hd_line": "#FDFEFE",
    "bri_glass": "#0F3F86", "bri_blue": "#00529C", "bri_white": "#F4F7FB", "ilg_glass": "#1C2A44", "ilg_red": "#E3262E",
    "idx_glass": "#24324A", "idx_white": "#EEF1F5", "bus_blue": "#1F4FD1", "bus_dark": "#14254F", "bus_win": "#9CC8F0",
    "rail": "#F2F4F7", "conf_g": "#FFD23F", "conf_w": "#FCFDFE", "conf_b": "#3E7BFF", "safe_body": "#5B6E8F",
    "safe_dark": "#2C3850", "safe_steel": "#D3DAE5", "paper": "#FAFAF7", "paper_line": "#B9C0CC", "ink_blue": "#1F3F99",
    "sig": "#0E1E4A", "chain": "#C9CED8", "money_band": "#F5B400",
})


def _text(name, body, loc, size, key="hd_white", em=0.0, rot=(math.pi / 2, 0, 0), depth=.12, align="CENTER"):
    return H.text(name, body, size, key, depth=depth, loc=loc, rot=rot, emission=em, align=align)


def text_w(body, size):
    return .64 * size * len(body)


# ------------------------------------------------------------------ papan tulisan TEGAS
def plate_sign(name, body, loc, size=.7, fill="hd_blue", txt="hd_white", em=1.15, txt_em=2.6, edge="hd_line",
               pad=None, rot_z=0.0):
    """pelat warna solid + tulisan putih tebal + garis tepi putih tipis. Pivot = tengah bawah pelat, menghadap -Y.
    Return root (scale/pop pakai root)."""
    pad = pad if pad is not None else .45 * size
    w = text_w(body, size) + 2 * pad
    h = size * 1.08 + 2 * pad * .8
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_pl")
    L.rbox(mb, -w / 2, 0, 0, w / 2, .22, h, fill, c=min(.3, h * .2))
    t = .055 * max(1.0, size)
    for (a, b_, c, d) in ((-w / 2 + .12, .12, w / 2 - .12, .12 + t), (-w / 2 + .12, h - .12 - t, w / 2 - .12, h - .12)):
        mb.box(a, -.02, b_, c, 0, d, edge)
    po = mb.build(parent=root)
    V.glow(po, {fill: em, edge: 2.2})
    tx = _text(name + "_t", body, (0, -.06, h / 2 - size * .43), size, txt, txt_em, depth=.08)
    tx.parent = root
    root.location = loc
    root.rotation_euler.z = rot_z
    root["w"], root["h"] = w, h
    return root


def tag(name, body, loc, size=.5, fill="hd_gold", txt="hd_ink", rot_z=0.0):
    """label kecil pelat emas tulisan gelap (untuk keterangan)."""
    return plate_sign(name, body, loc, size, fill, txt, em=1.0, txt_em=.4, edge="hd_white", rot_z=rot_z)


# ------------------------------------------------------------------ gedung-gedung baru
def _tower_mb(mb, x0, y0, x1, y1, h, glass, trim, step=3.6):
    mb.box(x0, y0, G0, x1, y1, G0 + h, glass)
    mb.box(x0 - .3, y0 - .3, G0 + h, x1 + .3, y1 + .3, G0 + h + .7, trim)
    z = 4.0
    while z < h - 1:
        mb.box(x0 - .06, y0 - .06, G0 + z, x1 + .06, y1 + .06, G0 + z + .28, trim)
        z += step


def bri_tower():
    cx, cy = BRI_C
    mb = W.MB("bri_tw")
    _tower_mb(mb, cx - 7, cy - 6, cx + 7, cy + 6, 46, "bri_glass", "bri_white")
    mb.box(cx - 9, cy - 9, G0, cx + 9, cy - 6, G0 + 4.6, "bri_white")         # lobi
    mb.box(cx - 10, cy - 14, G0, cx + 10, cy - 6, G0 + .14, "tw_plaza")
    mb.build()
    lg = P.logo_card("bri_lg", "lg_bri", 3.0, (cx, cy - 6.35, G0 + 38.5), 0.0, pad=.6, em=1.3, plate_em=1.2)
    t = _text("bri_tx", "MENARA BRI", (cx, cy - 9.1, G0 + 3.0), .95, "bri_blue", .3)
    return {"logo": lg, "sign": t, "top": (cx, cy - 6.4, G0 + 41), "base": (cx, cy - 10, G0)}


def ileague_tower():
    cx, cy = ILG_C
    mb = W.MB("ilg_tw")
    _tower_mb(mb, cx - 6.5, cy - 6, cx + 6.5, cy + 6, 38, "ilg_glass", "bri_white", 3.2)
    mb.box(cx - 8, cy - 9, G0, cx + 8, cy - 6, G0 + 4.6, "bri_white")
    mb.box(cx - 6.6, cy - 6.12, G0 + 10.2, cx + 6.6, cy - 6.0, G0 + 17.8, "bri_white")   # panel logo
    mb.box(cx - 9, cy - 14, G0, cx + 9, cy - 6, G0 + .14, "tw_plaza")
    mb.build()
    lg = G.img_plane("ilg_lg", "lg_ileague", h=6.6, loc=(cx - 2.6, cy - 6.2, G0 + 10.7), em=1.1)
    t = _text("ilg_tx", "KANTOR I.LEAGUE", (cx, cy - 9.1, G0 + 3.0), .9, "ilg_red", .3)
    return {"logo": lg, "sign": t, "top": (cx, cy - 6.4, G0 + 34), "logo_c": (cx - 2.6, cy - 6.2, G0 + 14),
            "base": (cx, cy - 10, G0)}


def idx_tower():
    cx, cy = IDX_C
    mb = W.MB("idx_tw")
    for dx in (-6.5, 6.5):
        _tower_mb(mb, cx + dx - 5, cy - 5, cx + dx + 5, cy + 5, 40, "idx_glass", "idx_white", 3.0)
    mb.box(cx - 12, cy - 8, G0, cx + 12, cy - 4.5, G0 + 5.5, "idx_white")
    mb.build()
    bd = W.MB("idx_board")
    bd.box(cx - 9, cy - 8.4, G0 + 6.2, cx + 9, cy - 8.0, G0 + 10.2, "bd_dark")
    bo = bd.build()
    t = _text("idx_tx", "BURSA EFEK", (cx, cy - 8.6, G0 + 7.4), 1.5, "n_green", 3.0)
    return {"sign": t, "board": bo, "top": (cx, cy - 8, G0 + 30)}


def cbd_ext(seed=11):
    """cincin perkantoran baru di sekeliling kota lama."""
    rnd = random.Random(seed)
    b = W.MB("hd_cbd")
    X0, Y0, X1, Y1 = EXT
    keep = [(BRI_C[0] - 14, BRI_C[1] - 16, BRI_C[0] + 14, BRI_C[1] + 12),
            (ILG_C[0] - 14, ILG_C[1] - 16, ILG_C[0] + 14, ILG_C[1] + 12),
            (IDX_C[0] - 18, IDX_C[1] - 14, IDX_C[0] + 18, IDX_C[1] + 12),
            (IDX_C[0] - 26, -64.0, IDX_C[0] + 28, IDX_C[1] - 6)]          # koridor kamera selatan Bursa Efek
    spots = [(x, y) for x in range(-178, 182, 13) for y in (96, 112, 126)]
    spots += [(x, y) for x in list(range(-180, -126, 13)) + list(range(132, 184, 13)) for y in range(-84, 90, 14)]
    for (x, y) in spots:
        if any(a0 < x < a1 and b0 < y < b1 for a0, b0, a1, b1 in keep):
            continue
        if any(a0 - 5 < x < a1 + 5 for a0, a1 in B.AVE):
            continue
        if any(b0 - 5 < y < b1 + 5 for b0, b1 in B.BLV):
            continue
        w, d = rnd.uniform(7, 10), rnd.uniform(7, 10)
        h = rnd.uniform(16, 44) if y > 90 else rnd.uniform(10, 30)
        b.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + h,
              rnd.choice(("ct_glass", "ct_glass2", "ct_glass3", "ct_con", "ct_white")))
        b.box(x - w / 2 - .2, y - d / 2 - .2, G0 + h, x + w / 2 + .2, y + d / 2 + .2, G0 + h + .5, "ct_con")
        for z in range(4, int(h) - 2, 4):
            b.box(x - w / 2 - .05, y - d / 2 - .05, G0 + z, x + w / 2 + .05, y - d / 2, G0 + z + .25, "ct_con")
    b.build()


def kampung_ext(seed=23):
    rnd = random.Random(seed)
    walls = ("wall_cream2", "wall_peach", "wall_beige", "laundry_wall")
    roofs = ("roof_orange", "roof_brown")
    T = OJ.T
    k = 0
    for y in range(-142, -98, 9):
        for x in range(-182, 184, 8):
            if any(a0 - 3 < x < a1 + 3 for a0, a1 in B.AVE) or rnd.random() < .1:
                continue
            mb, h = T.house(f"kx{k}", rnd.uniform(5.2, 6.4), rnd.uniform(5.4, 6.4), rnd, rnd.choice(walls),
                            rnd.choice(roofs))
            mb.build((x + rnd.uniform(-.5, .5), y + rnd.uniform(-.5, .5), G0 - T.Z))
            k += 1
    for y in range(-90, -56, 9):              # perluasan kampung lama ke barat & timur
        for x in list(range(-182, -122, 8)) + list(range(126, 184, 8)):
            if rnd.random() < .12:
                continue
            mb, h = T.house(f"ky{k}", rnd.uniform(5.2, 6.4), rnd.uniform(5.4, 6.4), rnd, rnd.choice(walls),
                            rnd.choice(roofs))
            mb.build((x + rnd.uniform(-.5, .5), y + rnd.uniform(-.5, .5), G0 - T.Z))
            k += 1


NORTH_PLAZA = (-50.0, 62.0, 48.0, 96.0)       # koridor plaza menuju Kantor I.League & Menara BRI (tanpa gedung)


def cbd_hdh(seed=5):
    """salinan B.cbd dengan zona kosong tambahan (plaza utara & koridor kamera)."""
    rnd = random.Random(seed)
    b = W.MB("bd_cbd")
    keep = [(B.GBLA_C[0] - 32, B.GBLA_C[1] - 32, B.GBLA_C[0] + 32, B.GBLA_C[1] + 30),
            (B.SATE_C[0] - 26, B.SATE_C[1] - 28, B.SATE_C[0] + 26, B.SATE_C[1] + 8),
            (B.STORE_C[0] - 12, B.STORE_C[1] - 9, B.STORE_C[0] + 12, B.STORE_C[1] + 8),
            (-124, 58, -66, 70), NORTH_PLAZA]
    spots = [(x, y) for x in range(-116, 122, 12) for y in (16, 30, 44, 58, 74)]
    spots += [(x, y) for x in range(-116, 122, 12) for y in (-16, -28)]
    for (x, y) in spots:
        if any(a0 < x < a1 and b0 < y < b1 for a0, b0, a1, b1 in keep):
            continue
        if any(a0 - 5 < x < a1 + 5 for a0, a1 in B.AVE):
            continue
        if y < 0 and (-62 < x < -10 or -90 < x < -66 or abs(x - B.NEXAI_C[0]) < 12):
            continue
        w, d = rnd.uniform(6.5, 9), rnd.uniform(6.5, 9)
        h = rnd.uniform(12, 34) if y > 24 else rnd.uniform(8, 18)
        b.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + h,
              rnd.choice(("ct_glass", "ct_glass2", "ct_glass3", "ct_con", "ct_white")))
        b.box(x - w / 2 - .2, y - d / 2 - .2, G0 + h, x + w / 2 + .2, y + d / 2 + .2, G0 + h + .5, "ct_con")
        for z in range(4, int(h) - 2, 4):
            b.box(x - w / 2 - .05, y - d / 2 - .05, G0 + z, x + w / 2 + .05, y - d / 2, G0 + z + .25, "ct_con")
    b.build()
    pz = W.MB("hd_plaza")                   # lantai plaza + taman kecil
    x0, y0, x1, y1 = NORTH_PLAZA
    pz.box(x0 + 2, y0 + 2, G0 - .01, x1 - 2, y1 - 2, G0 + .06, "tw_plaza")
    for xx in range(int(x0) + 6, int(x1) - 4, 9):
        if B.AVE[0][0] - 4 < xx < B.AVE[0][1] + 4:
            continue
        pz.box(xx - 1.6, y0 + 8, G0 + .06, xx + 1.6, y1 - 14, G0 + .3, "alun")
    pz.build()


def city_hdh(n_frames, parade=True):
    """kota Bandung diperluas. Return info dict (semua kunci city_bdg + bri, ilg, idx, bus)."""
    OJ.X0, OJ.Y0, OJ.X1, OJ.Y1 = EXT
    B.cbd = cbd_hdh
    info = B.city_bdg(n_frames)
    cbd_ext()
    kampung_ext()
    info["bri"] = bri_tower()
    info["ilg"] = ileague_tower()
    info["idx"] = idx_tower()
    if parade:
        info["bus"] = parade_bus("bus", (-30.0, PARADE_Y, G0), 0.0)
    return info


# ------------------------------------------------------------------ pawai juara
def parade_bus(name, loc, rot_z=0.0, s=1.0, trophy=True):
    """bus atap terbuka biru 'CHAMPIONS' dengan pemain + trofi di dek atas. Pivot di tengah bawah, maju ke +x."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_b")
    Lb, Wb = 12.0 * s, 3.0 * s
    mb.box(-Lb / 2, -Wb / 2, .5 * s, Lb / 2, Wb / 2, 3.4 * s, "bus_blue")
    mb.box(-Lb / 2 + .2, -Wb / 2 - .02, 1.7 * s, Lb / 2 - 1.6, -Wb / 2, 2.9 * s, "bus_win")
    mb.box(-Lb / 2 + .2, Wb / 2, 1.7 * s, Lb / 2 - 1.6, Wb / 2 + .02, 2.9 * s, "bus_win")
    mb.box(Lb / 2 - 1.5, -Wb / 2 + .1, 1.6 * s, Lb / 2 + .02, Wb / 2 - .1, 3.0 * s, "bus_win")
    mb.box(-Lb / 2, -Wb / 2, 3.4 * s, Lb / 2, Wb / 2, 3.55 * s, "bus_dark")
    for x in (-Lb / 2, Lb / 2):                                   # pagar dek atas
        mb.box(x - .06, -Wb / 2, 3.55 * s, x + .06, Wb / 2, 4.45 * s, "rail")
    for y in (-Wb / 2, Wb / 2):
        mb.box(-Lb / 2, y - .06, 4.35 * s, Lb / 2, y + .06, 4.45 * s, "rail")
    for xx in (-Lb * .3, Lb * .3):
        mb.box(xx - .55 * s, -Wb / 2 - .02, .0, xx + .55 * s, Wb / 2 + .02, .95 * s, "tire")
    bo = mb.build(parent=root)
    for side, y in (("l", -Wb / 2 - .03), ("r", Wb / 2 + .03)):
        t = _text(f"{name}_t{side}", "CHAMPIONS", (0, y, .75 * s), .62 * s, "hd_gold", 2.2, depth=.04,
                  rot=(math.pi / 2, 0, 0 if side == "l" else math.pi))
        t.parent = root
    players = []
    for k, (dx, dy) in enumerate(((-4.2, -.6), (-2.8, .6), (-1.2, -.5), (1.2, .5), (2.8, -.6), (4.2, .4))):
        p = B.bobotoh(f"{name}_p{k}", (dx * s, dy * s, 3.55 * s), -math.pi / 2 if dy < 0 else math.pi / 2,
                      "cheer", "bobotoh" if k % 2 else "bobotoh2")
        p["body"].parent = root
        players.append(p)
    tr = None
    if trophy:
        tr = P.trophy(name + "_tr", .9 * s, (0, 0, 3.55 * s))
        tr.parent = root
    root.location = loc
    root.rotation_euler.z = rot_z
    return {"root": root, "body": bo, "players": players, "trophy": tr}


def confetti(name, n, area, z0, z1, n_frames, seed=5, s=.16):
    """kertas warna-warni jatuh berputar di area (x0,y0,x1,y1)."""
    rnd = random.Random(seed)
    obs = []
    for k in range(n):
        mb = W.MB(f"{name}{k}")
        c = rnd.choice(("conf_g", "conf_w", "conf_b", "conf_g"))
        mb.box(-s, -.01, -s * .6, s, .01, s * .6, c)
        ob = mb.build()
        V.glow(ob, {c: .8})
        x, y = rnd.uniform(area[0], area[2]), rnd.uniform(area[1], area[3])
        ph = rnd.uniform(0, 1)
        sp = rnd.uniform(1.2, 2.2)
        for f in (1, n_frames):
            zz = z1 - ((ph * (z1 - z0) + sp * (f - 1) / 30) % (z1 - z0))
            ob.location = (x + .6 * math.sin(f * .07 + k), y, zz)
            ob.rotation_euler = (f * .21 + k, f * .13, f * .17)
            ob.keyframe_insert("location", frame=f)
            ob.keyframe_insert("rotation_euler", frame=f)
        obs.append(ob)
    return obs


# ------------------------------------------------------------------ properti panggung edukasi
def safe(name, loc=(0, 0, 0), s=1.0, label="REKENING KHUSUS"):
    """brankas baja: badan + pintu (engsel kiri, buka = door.rotation_euler.z negatif) + roda kunci + label."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    w, d, h = 4.4 * s, 3.6 * s, 4.6 * s
    mb = W.MB(name + "_bd")
    L.rbox(mb, -w / 2, -d / 2, 0, w / 2, d / 2, h, "safe_body", c=.3 * s)
    mb.box(-w / 2 + .35 * s, -d / 2 - .02, .35 * s, w / 2 - .35 * s, -d / 2 + .2, h - .35 * s, "safe_dark")
    mb.box(-w / 2 + .5 * s, -d / 2 + .2, .5 * s, w / 2 - .5 * s, -d / 2 + .3, h - .5 * s, "conf_g")      # isi berkilau
    mb.box(-w / 2 - .1 * s, -d / 2 - .1 * s, 0, w / 2 + .1 * s, d / 2 + .1 * s, .25 * s, "safe_steel")
    t = .09 * s
    for (a0, b0, a1, b1) in ((-w / 2, h - t, w / 2, h), (-w / 2, .25 * s, w / 2, .25 * s + t)):
        mb.box(a0, -d / 2 - .03, b0, a1, -d / 2 + .02, b1, "hd_gold")
    body = mb.build(parent=root)
    V.glow(body, {"hd_gold": 2.4, "conf_g": .9})
    hinge = bpy.data.objects.new(name + "_hinge", None)
    lp._link(hinge)
    hinge.parent = root
    hinge.location = (-w / 2 + .4 * s, -d / 2 - .05, 0)
    dm = W.MB(name + "_door")
    dw = w - .8 * s
    dm.box(0, -.35 * s, .4 * s, dw, 0, h - .4 * s, "safe_steel")
    dm.box(.25 * s, -.37 * s, .65 * s, dw - .25 * s, -.35 * s, h - .65 * s, "safe_body")
    dm.disc_y(dw * .62, -.55 * s, h * .5, .62 * s, .16 * s, "safe_steel", n=20)
    dm.box(dw * .62 - .06 * s, -.62 * s, h * .5 - .78 * s, dw * .62 + .06 * s, -.5 * s, h * .5 + .78 * s, "safe_steel")
    dm.box(dw * .62 - .78 * s, -.62 * s, h * .5 - .06 * s, dw * .62 + .78 * s, -.5 * s, h * .5 + .06 * s, "safe_steel")
    door = dm.build(parent=hinge)
    P.metal(door, .25)
    sg = None
    if label:
        sg = plate_sign(name + "_lb", label, (0, -d / 2 - .4, h + .25 * s), .42 * s, "hd_gold", "hd_ink", em=1.0,
                        txt_em=.3)
        sg.parent = root
    root.location = loc
    return {"root": root, "door": hinge, "body": body, "sign": sg, "w": w, "h": h, "d": d}


def contract(name, loc=(0, 0, 0), s=1.0, title="KONTRAK SPONSOR", left="I.LEAGUE", right="SPONSOR X"):
    """lembar kontrak berdiri: judul, baris teks, 2 kolom tanda tangan (garis tanda tangan digambar progresif:
    objek sig_l / sig_r di-scale x 0->1)."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    w, h = 5.2 * s, 6.8 * s
    mb = W.MB(name + "_pp")
    mb.box(-w / 2, 0, 0, w / 2, .06, h, "paper")
    for k in range(7):
        zz = h * .7 - k * .42 * s
        ww = w * (.8 if k % 3 else .62)
        mb.box(-w / 2 + .45 * s, -.01, zz, -w / 2 + .45 * s + ww, 0, zz + .12 * s, "paper_line")
    for sx in (-1, 1):
        mb.box(sx * w / 4 - w * .2, -.01, h * .16, sx * w / 4 + w * .2, 0, h * .16 + .05 * s, "hd_ink")
    pp = mb.build(parent=root)
    V.glow(pp, {"paper": .5})
    t = _text(name + "_t", title, (0, -.04, h * .84), .5 * s, "hd_ink", .2, depth=.04)
    t.parent = root
    out = {"root": root, "w": w, "h": h}
    for side, sx, lab in (("l", -1, left), ("r", 1, right)):
        lt = _text(f"{name}_n{side}", lab, (sx * w / 4, -.04, h * .08), .36 * s, "hd_ink", .2, depth=.04)
        lt.parent = root
        sg = W.MB(f"{name}_sig{side}")
        pts = [(math.cos(i * .9) * .25, i) for i in range(9)]
        for i in range(len(pts) - 1):
            x0 = -w * .17 + w * .34 * i / 8
            z0 = h * .2 + .25 * s * math.sin(i * 1.7)
            sg.box(x0, -.03, z0, x0 + w * .05, -.02, z0 + .07 * s, "sig")
        so = sg.build(parent=root)
        so.location = (sx * w / 4, 0, 0)
        out["sig_" + side] = so
        out["name_" + side] = lt
    root.location = loc
    return out


def chain_link(name, p0, p1, n=7, s=.42, broken_at=None, key_="chain"):
    """rantai dari p0 ke p1 (sumbu x-z, menghadap -Y). broken_at = indeks mata rantai yang dibuat terpisah
    (return list mata rantai)."""
    obs = []
    for k in range(n):
        u = (k + .5) / n
        x = p0[0] + (p1[0] - p0[0]) * u
        z = p0[2] + (p1[2] - p0[2]) * u
        mb = W.MB(f"{name}{k}")
        a = math.atan2(p1[2] - p0[2], p1[0] - p0[0])
        if k % 2 == 0:
            mb.box(-s * .6, -.07, -s * .28, s * .6, .07, -s * .18, key_)
            mb.box(-s * .6, -.07, s * .18, s * .6, .07, s * .28, key_)
            mb.box(-s * .6, -.07, -s * .28, -s * .5, .07, s * .28, key_)
            mb.box(s * .5, -.07, -s * .28, s * .6, .07, s * .28, key_)
        else:
            mb.box(-s * .6, -s * .28, -.07, s * .6, -s * .18, .07, key_)
            mb.box(-s * .6, s * .18, -.07, s * .6, s * .28, .07, key_)
            mb.box(-s * .6, -s * .28, -.07, -s * .5, s * .28, .07, key_)
            mb.box(s * .5, -s * .28, -.07, s * .6, s * .28, .07, key_)
        ob = mb.build((x, p0[1], z))
        ob.rotation_euler.y = -a
        P.metal(ob, .3)
        obs.append(ob)
    return obs


def weight(name, label="RISIKO", loc=(0, 0, 0), s=1.0, key_="hd_red"):
    """beban besi trapesium bertuliskan label (jatuh menimpa)."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_w")
    mb.prism_y([(-1.9 * s, 0), (1.9 * s, 0), (1.3 * s, 2.2 * s), (-1.3 * s, 2.2 * s)], -1.0 * s, 1.0 * s, "safe_dark")
    mb.box(-.5 * s, -.3 * s, 2.2 * s, .5 * s, .3 * s, 2.5 * s, "safe_dark")
    mb.box(-.75 * s, -.25 * s, 2.5 * s, .75 * s, .25 * s, 2.9 * s, "safe_steel")
    wo = mb.build(parent=root)
    t = _text(name + "_t", label, (0, -1.02 * s, .75 * s), .5 * s, key_, 3.0, depth=.05)
    t.parent = root
    root.location = loc
    return root


def pipe(name, p0, p1, r=.32, key_="safe_steel"):
    """pipa lurus horizontal (sumbu x) dari p0 ke p1."""
    mb = W.MB(name)
    x0, x1 = min(p0[0], p1[0]), max(p0[0], p1[0])
    mb.prism_x([(p0[1] - r, p0[2] - r), (p0[1] + r, p0[2] - r), (p0[1] + r, p0[2] + r), (p0[1] - r, p0[2] + r)],
               x0, x1, key_)
    ob = mb.build()
    return ob


def mystery_card(name, loc=(0, 0, 0), s=1.0):
    """kartu sponsor misterius: siluet gedung gelap + tanda tanya besar emas."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_c")
    L.rbox(mb, -1.8 * s, 0, 0, 1.8 * s, .2, 4.0 * s, "hd_navy", c=.3)
    mb.box(-1.55 * s, -.02, .25 * s, 1.55 * s, 0, .33 * s, "hd_gold")
    co = mb.build(parent=root)
    V.glow(co, {"hd_navy": .6, "hd_gold": 2.0})
    q = _text(name + "_q", "?", (0, -.06, .7 * s), 2.6 * s, "hd_gold", 3.2, depth=.12)
    q.parent = root
    lb = _text(name + "_l", "SPONSOR ?", (0, -.06, 3.35 * s), .4 * s, "hd_white", 2.4, depth=.05)
    lb.parent = root
    root.location = loc
    return root


def button(name, body, loc, key_="hd_green", s=1.0):
    """tombol besar (kubah pipih di atas alas) + tulisan di depan alas."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_b")
    mb.cyl(0, 0, 0, .7 * s, 2.2 * s, "safe_dark", n=40)
    mb.cyl(0, 0, .7 * s, 1.25 * s, 1.8 * s, key_, n=40, r_top=1.6 * s)
    bo = mb.build(parent=root)
    V.glow(bo, {key_: 1.6})
    t = plate_sign(name + "_s", body, (0, -2.6 * s, 1.55 * s), .62 * s, key_, "hd_white", em=1.2)
    t.parent = root
    root.location = loc
    return root


def mock_jersey(name, h=4.0, loc=(0, 0, 0), rot_z=0.0, em=1.0):
    """mockup jersey 2026/27 (foto produk, latar dibuang)."""
    ob = G.img_plane(name, "jersey_mock", h=h, loc=loc, rot_z=rot_z, em=em)
    return ob
