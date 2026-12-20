"""Dunia video PS4 "Persib: brand & bobotoh satu mesin": kota Bandung malam (world_ps3) yang DIPERLUAS — cincin
perumahan warga di barat, timur, dan selatan (jalan kampung + rumah + bendera biru-putih), sehingga diorama terlihat
jauh lebih luas dari udara. Logo resmi Persib & foto dibaca dari PSB_TEX (tidak disimpan di repo).
"""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_tahu as T  # noqa: E402
import world_vap as V  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_ggm as GG  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_tpg as WT  # noqa: E402
import world_jbt as WJ  # noqa: E402
import world_ps3 as WP  # noqa: E402

G0, XE = WP.G0, WP.XE
X0, YN = WT.X0, WT.YN
YS = WP.YS
OX0, OX1, OY0 = -330.0, 440.0, -262.0            # batas diorama baru (barat, timur, selatan)

lp.PAL.update({"p4_lane": "#3A3F4A", "p4_flag_b": "#1F4FD1"})


def outer_ground():
    """tanah + bingkai diorama baru yang mengelilingi kota lama (tanpa celah)."""
    g = W.MB("p4_ground")
    for (x0, y0, x1, y1) in ((OX0, OY0, X0, YN), (XE, OY0, OX1, YN), (X0, OY0, XE, YS)):
        g.box(x0, y0, -3.6, x1, y1, G0 - .02, "dio_soil")
        g.box(x0, y0, G0 - .3, x1, y1, G0 - .02, "pk_grass")
    for z in (-1.3, -2.5):
        g.box(OX0 - .02, OY0 - .02, z - .2, OX1 + .02, YN + .02, z, "dio_soil2")
    g.box(OX0 + .5, OY0 + .5, -4.6, OX1 - .5, YN - .5, -3.6, "dio_base")
    g.box(OX0 - 1.2, OY0 - 1.2, -5.4, OX1 + 1.2, YN + 1.2, -4.6, "dio_edge")
    g.build()


def ring_houses(seed=77):
    """perumahan padat di cincin luar: blok rumah 2 baris saling membelakangi + jalan kampung tiap blok."""
    rnd = random.Random(seed)
    walls = ("wall_cream2", "wall_peach", "wall_beige", "laundry_wall")
    roofs = ("roof_orange", "roof_brown", "roof_orange", "roof_red", "roof_blue", "roof_dk", "roof_brown")
    road = W.MB("p4_roads")
    houses, k = [], 0
    gaps = W.MB("p4_gap_trees")
    zones = [(OX0 + 6, X0 - 4, OY0 + 6, YN - 6), (XE + 4, OX1 - 6, OY0 + 6, YN - 6), (X0 - 4, XE + 4, OY0 + 6, YS - 4)]
    for zi, (x0, x1, y0, y1) in enumerate(zones):
        y = y0
        row = 0
        while y < y1 - 6:
            if row % 2 == 0:                                       # jalan kampung di depan blok
                road.box(x0 - 2, y - 2.6, G0 - .01, x1 + 2, y - .2, G0 + .004, "pk_asph")
            x = x0
            while x < x1 - 4:
                if rnd.random() < .05:
                    for dx, dy in ((2.0, 1.6), (5.6, 4.0), (3.4, 6.2)):
                        gaps.cyl(x + dx - 2, y + dy, G0, G0 + 1.1, .16, "trunk", n=6)
                        gaps.sphere(x + dx - 2, y + dy, G0 + 1.9, 1.25, rnd.choice(("leaf", "leaf2")))
                    x += 8
                    continue
                w, d = rnd.uniform(5.2, 6.4), rnd.uniform(5.2, 6.0)
                mb, h = T.house(f"p4h{k}", w, d, rnd, rnd.choice(walls), rnd.choice(roofs))
                rot = 0.0 if row % 2 == 0 else math.pi
                mb.build((x + rnd.uniform(-.3, .3), y + 3.0, G0 - T.Z), rot)
                houses.append({"front": (x, y + (0.0 if row % 2 == 0 else 6.0))})
                k += 1
                x += rnd.uniform(7.4, 8.6)
            y += 8.6 if row % 2 == 0 else 10.0
            row += 1
        for xr in range(int(x0) + 40, int(x1), 48):                 # jalan tembus utara-selatan
            road.box(xr - 1.4, y0 - 2, G0 - .008, xr + 1.4, y1, G0 + .005, "pk_asph")
    road.build()
    gaps.build()
    return houses


def ring_trees(seed=9):
    rnd = random.Random(seed)
    mb = W.MB("p4_trees")
    for _ in range(260):
        zi = rnd.randrange(3)
        if zi == 0:
            x, y = rnd.uniform(OX0 + 4, X0 - 4), rnd.uniform(OY0 + 4, YN - 4)
        elif zi == 1:
            x, y = rnd.uniform(XE + 4, OX1 - 4), rnd.uniform(OY0 + 4, YN - 4)
        else:
            x, y = rnd.uniform(X0, XE), rnd.uniform(OY0 + 4, YS - 4)
        s = rnd.uniform(.8, 1.3)
        mb.cyl(x, y, G0, G0 + 1.2 * s, .18 * s, "trunk", n=6)
        mb.sphere(x, y, G0 + 2.0 * s, 1.1 * s, rnd.choice(("leaf", "leaf2")))
    return mb.build()


def city_ps4(n_frames, seed=3, people=True, fw=False, crowd=True):
    """kota PS3 lengkap + cincin perumahan luar; pencahayaan malam dipanggil SETELAH semua rumah dibangun."""
    calls = {}
    orig = (WT.set_bg, WJ.night_light, WJ.light_windows, WJ.bloom)
    WT.set_bg = lambda *a, **k: calls.__setitem__("bg", (a, k))
    WJ.night_light = lambda *a, **k: calls.__setitem__("nl", (a, k))
    WJ.light_windows = lambda *a, **k: calls.__setitem__("lw", (a, k))
    WJ.bloom = lambda *a, **k: calls.__setitem__("bl", (a, k))
    try:
        info = WP.city_ps3(n_frames, seed, people, fw, crowd)
    finally:
        WT.set_bg, WJ.night_light, WJ.light_windows, WJ.bloom = orig
    outer_ground()
    ring = ring_houses()
    ring_trees()
    WP.flags(ring, seed=12, frac=.3)
    info["ring"] = ring
    WT.set_bg(*calls.get("bg", (("#0E1530", .8), {}))[0])
    WJ.night_light()
    WJ.light_windows()
    WJ.bloom(.6, .5, 1.0)
    return info
