"""Dunia video "Persib: hadiah juara cuma cukup gaji sebulan" (PS3): KOTA BANDUNG diorama luas MALAM LAGA KANDANG.
Basis kota diorama JBT (±80% rumah warga, ±10% kantor) tanpa bakar-bakaran/lapak jagung/pelabuhan; laut selatan
ditimbun jadi daratan: STADION GBLA (model world_psb: tribun penuh bobotoh biru, atap cincin, lampu sorot) di ujung
avenue tengah + parkiran + perumahan selatan; arus bobotoh berbaju biru menuju stadion; bendera biru-putih di gang;
'GEDUNG SATE' (relabel balai kota). Logo resmi Persib dibaca dari PSB_TEX (tidak disimpan di repo).
"""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_psb as P  # noqa: E402   (set G.TEX = PSB_TEX)
import world_ctd as C  # noqa: E402
import world_tahu as T  # noqa: E402
import world_vap as V  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_ggm as GG  # noqa: E402
import world_idm as I  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_tpg as WT  # noqa: E402
import world_jbt as WJ  # noqa: E402

G0, XE = WT.G0, WT.XE
YS, QUAY_Y = I.YS, I.QUAY_Y
STAD_C = (-1.0, -149.0)                          # pusat lapangan GBLA (di bekas laut, ujung avenue tengah)
STAD_S = 1.12
RELABEL = {"ISTANA": "GEDUNG SATE"}
FAN_KEYS = ("psb_blue", "psb_blue", "psb_blue2", "psb_navy", "shirt_w", "psb_blue")

lp.PAL.update({"fw_blue": "#3D7BFF", "p3_park": "#2B3038", "p3_line": "#E8ECF2", "p3_flag_b": "#1F4FD1",
               "p3_flag_w": "#F2F5FA", "p3_pole": "#A9B0BA", "p3_bus": "#1F4FD1", "p3_bus_w": "#E9EEF6"})


def _new_objs(before):
    return [o for o in bpy.data.objects if o.name not in before]


def stadium_city(n_frames, crowd=True, jump=True):
    """GBLA diletakkan di kota: semua objek stadion di-parent ke satu empty (skala STAD_S)."""
    before = set(o.name for o in bpy.data.objects)
    st = P.stadium("gbla", crowd=crowd, ground=False, lights=False)
    root = bpy.data.objects.new("gbla_root", None)
    lp._link(root)
    for ob in _new_objs(before):
        if ob is not root and ob.parent is None:
            ob.parent = root
    root.location = (STAD_C[0], STAD_C[1], G0)
    root.scale = (STAD_S,) * 3
    if jump and st.get("fans"):
        P.crowd_jump(st["fans"], 1, n_frames, .14, 13)
    # lampu sorot nyata (area) supaya lapangan terang dari udara
    for (x, y) in ((-10, -7), (10, -7), (-10, 7), (10, 7)):
        li = bpy.data.lights.new(f"gbla_L{x}{y}", "AREA")
        li.energy, li.size, li.color = 9000, 12.0, (1, .97, .92)
        lo = bpy.data.objects.new(li.name, li)
        lp._link(lo)
        lo.location = (STAD_C[0] + x * STAD_S, STAD_C[1] + y * STAD_S, G0 + 26)
    st["root"] = root
    st["c"] = (STAD_C[0], STAD_C[1], G0)
    return st


def south_land():
    """timbun laut: daratan + plaza stadion + parkiran bergaris + jalan lingkar."""
    g = W.MB("p3_land")
    g.box(WT.X0, YS, -1.0, XE, QUAY_Y + .1, G0 - .02, "pk_grass")
    cx, cy = STAD_C
    g.box(cx - 46, cy - 30, G0 - .02, cx + 46, QUAY_Y, G0 + .01, "p3_park")         # plaza + parkir
    g.box(-6.0, cy + 26, G0 - .02, 4.0, QUAY_Y + .2, G0 + .015, "pk_asph")             # avenue -> gerbang
    for x in list(range(int(cx - 44), int(cx - 32), 3)) + list(range(int(cx + 32), int(cx + 44), 3)):
        for y0 in range(int(cy - 26), int(cy + 24), 6):
            g.box(x, y0, G0 + .011, x + .12, y0 + 4.4, G0 + .02, "p3_line")
    g.build()


def south_houses(seed=51):
    rnd = random.Random(seed)
    walls = ("wall_cream2", "wall_peach", "wall_beige", "laundry_wall")
    roofs = ("roof_orange", "roof_brown")
    k = 0
    cx, _ = STAD_C
    for y in range(-170, -122, 9):
        for x in range(-146, int(XE) - 4, 8):
            if cx - 50 < x < cx + 50 or rnd.random() < .07:
                continue
            mb, h = T.house(f"p3s{k}", rnd.uniform(5.4, 6.4), rnd.uniform(5.4, 6.2), rnd, rnd.choice(walls),
                            rnd.choice(roofs))
            mb.build((x + rnd.uniform(-.4, .4), y, G0 - T.Z), 0.0 if (y // 9) % 2 else math.pi)
            k += 1
    for y in range(-112, -56, 9):                       # bekas pelabuhan timur -> perumahan
        for x in range(166, int(XE) - 4, 8):
            if rnd.random() < .08:
                continue
            mb, h = T.house(f"p3e{k}", rnd.uniform(5.4, 6.4), rnd.uniform(5.4, 6.2), rnd, rnd.choice(walls),
                            rnd.choice(roofs))
            mb.build((x + rnd.uniform(-.4, .4), y, G0 - T.Z), 0.0 if (y // 9) % 2 else math.pi)
            k += 1
    return k


def flags(houses, seed=8, frac=.35):
    """bendera biru-putih di depan rumah gang (warga mendukung Persib)."""
    rnd = random.Random(seed)
    mb = W.MB("p3_flags")
    for h in houses:
        if rnd.random() > frac:
            continue
        fx, fy = h["front"]
        x = fx + rnd.uniform(-2.2, 2.2)
        mb.box(x - .04, fy - .04, G0, x + .04, fy + .04, G0 + 3.2, "p3_pole")
        mb.box(x + .04, fy - .02, G0 + 2.3, x + 1.3, fy + .02, G0 + 3.1, "p3_flag_b")
        mb.box(x + .04, fy - .025, G0 + 2.3, x + 1.3, fy + .025, G0 + 2.55, "p3_flag_w")
    ob = mb.build()
    V.glow(ob, {"p3_flag_b": .35})
    return ob


def fan_stream(n_frames, seed=6):
    """arus bobotoh berbaju biru di trotoar avenue tengah & plaza menuju gerbang GBLA (grup digeser ke selatan)."""
    rnd = random.Random(seed)
    out = []
    for g in range(2):
        mb = W.MB(f"p3_fans{g}")
        for k in range(420):
            side = rnd.choice((-1, 1))
            x = (-8.6 if side < 0 else 6.6) + rnd.uniform(-1.2, 1.2)
            y = rnd.uniform(-116, -24)
            if (k + g) % 2:
                continue
            C.mini_person(mb, x, y, G0 + .12, 1.0 * rnd.uniform(.9, 1.1), rnd.choice(FAN_KEYS),
                          rnd.choice(("skin1", "skin2", "skin3")), "hair_blk")
        for k in range(260):                             # kerumunan di plaza depan gerbang
            a = rnd.uniform(math.pi * .15, math.pi * .85)
            r = rnd.uniform(29, 37)
            x, y = STAD_C[0] + r * math.cos(a) * 1.2, STAD_C[1] + r * math.sin(a) * .95
            if (k + g) % 2:
                continue
            C.mini_person(mb, x, y, G0 + .02, rnd.uniform(.9, 1.1), rnd.choice(FAN_KEYS),
                          rnd.choice(("skin1", "skin2", "skin3")), "hair_blk")
        ob = mb.build()
        WJ_anim_walk(ob, n_frames, -7.0 - 2 * g)
        out.append(ob)
    return out


def WJ_anim_walk(ob, n_frames, dy):
    from scenes_nkh import anim
    anim(ob, "location", 1, max(2, n_frames), (0, 0, 0), (0, dy, 0), "lin")


def buses(seed=3):
    """bus tim + bus suporter di plaza GBLA."""
    mb = W.MB("p3_buses")
    cx, cy = STAD_C
    for k, (x, y) in enumerate(((cx - 16, cy + 31), (cx - 6, cy + 32), (cx + 18, cy + 31))):
        mb.box(x - 4.2, y - 1.1, G0 + .3, x + 4.2, y + 1.1, G0 + 2.9, "p3_bus")
        mb.box(x - 4.1, y - 1.12, G0 + 1.7, x + 4.1, y + 1.12, G0 + 2.5, "p3_bus_w")
        for wx in (-2.8, 2.6):
            mb.cyl(x + wx, y - 1.15, G0, G0 + .01, .5, "q_tire", n=10)
    return mb.build()


def city_ps3(n_frames, seed=3, people=True, fw=False, crowd=True):
    Q.X1 = XE
    if GG.AVE_E not in Q.AVE:
        Q.AVE = tuple(Q.AVE) + (GG.AVE_E,)
    Q.KINDS["frozen"] = ("PERSIB STORE", "jb_blue", "q_white")
    Q.ROW_N_KINDS[WT.HERO_IDX] = "kopikenangan"
    Q.kk_outlet = WJ.hero_shop
    orig = WT._text
    WT._text = lambda name, body, *a, **k: orig(name, RELABEL.get(body, body), *a, **k)
    try:
        V.setup_day_light()
        WT.base_plate()
        south_land()
        cap = W.MB("jb_xcap")
        for (a0, a1) in Q.AVE:
            for (b0, b1) in tuple(Q.BLV) + (WT.NROAD,):
                cap.box(a0, b0, G0 + .002, a1, b1, G0 + .006, "pk_asph")
            cap.box(a0, Q.UMKM[0], G0 + .007, a1, Q.UMKM[1], G0 + .01, "pk_asph")
        cap.build((0, 0, 0))
        info = {"istana": WT.istana()}
        info["shops"] = Q.umkm_street(n_frames, people=people)
        info["hero"] = [s for s in info["shops"] if s.get("kind") == "jb_hero"][0]
        WK.ruko_back(info["hero"]["cx"])
        info["houses"] = WJ.perumahan()
        WJ.perumahan_e()
        WT.kampung_s()
        WT.kampung_e()
        south_houses()
        info["hills"], _ = WT.clove_hills(n_frames, False)
        info["cars"] = Q.dressing(n_frames)
        for ob in [o for o in bpy.data.objects if o.name.startswith(("q_tc0_", "q_tm0_")) and o.parent is None]:
            WK._remove_tree(ob)
        info["flags"] = flags(info["houses"])
        info["jam"] = WJ.macet(n_frames)
        info["ojol"] = WK.ojol_traffic(n_frames, n=10)
        info["stadium"] = stadium_city(n_frames, crowd=crowd)
        info["fans"] = fan_stream(n_frames) if people else []
        info["buses"] = buses()
        info["fw"] = fireworks(n_frames) if fw else []
        WT.set_bg("#0E1530", .8)
        WJ.night_light()
        WJ.light_windows()
        WJ.bloom(.6, .5, 1.0)
    finally:
        WT._text = orig
    return info


FW_SPOTS = [(-30, -150, 46), (28, -146, 52), (0, -170, 60), (-60, -130, 40), (54, -132, 44), (-14, -120, 56)]


def fireworks(n_frames, spots=FW_SPOTS, seed=31, r=7.0):
    rnd = random.Random(seed)
    keys = ("fw_blue", "fw_white", "fw_cyan", "fw_blue", "fw_gold")
    out = []
    for k, (x, y, z) in enumerate(spots):
        out.append(WJ.firework(f"p3fw{k}", (x, y, z), n_frames, 1 + rnd.randint(0, 30), 34 + rnd.randint(0, 18),
                               keys[k % len(keys)], r, 44, k))
    return out
