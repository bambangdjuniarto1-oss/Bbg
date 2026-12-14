"""Dunia video "Uang rokok vs uang beras" (ROK): KOTA diorama luas (dasar kota TPG, BOLD non-neon), dengan:
  - WARUNG SEMBAKO (pahlawan) di Jalan UMKM: tumpukan karung BERAS + etalase kaca ROKOK (bungkus generik tanpa merek)
    + pembeli yang datang silih berganti, sebagian langsung menyalakan rokok.
  - PEROKOK di mana-mana: pangkalan ojol, depan toko, pelabuhan, pos ronda (asap mengepul) — titik untuk pin.
  - RUMAH di kampung selatan (muka menghadap jalan, +y) dengan teras, pintu, pagar — adegan 'minta beras'.
  - Gedung lain dilabel ulang (teks biasa): KANTOR BPS, BALAI KOTA, GUDANG BERAS, GUDANG CENGKEH, PABRIK ROKOK KRETEK.
  - Bukit cengkeh + pabrik kretek di utara (bisnis rokok), pelabuhan, kampung, ojol, truk.
Merek rokok, tokoh nyata, lembaga TIDAK digambarkan (nama lembaga hanya teks biasa).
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
import world_vap as V  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_ggm as GG  # noqa: E402
import world_idm as I  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_tpg as WT  # noqa: E402
import world_bpt as WB  # noqa: E402

G0, XE = WT.G0, WT.XE
HOUSE_C = (-40.0, -79.0)                                 # rumah 'minta beras' (muka y=-74.5 menghadap +y)
RELABEL = {"ISTANA": "BALAI KOTA", "BURSA EFEK": "KANTOR BPS", "BCA": "BANK", "BPPN": "KANTOR POS",
           "BOGASARI": "GUDANG BERAS", "GUDANG BULOG": "GUDANG BERAS", "BULOG": "DERMAGA", "BPPC": "GUDANG CENGKEH"}

lp.PAL.update({
    "rk_pack_r": "#C4202A", "rk_pack_b": "#20469A", "rk_pack_g": "#1E6E42", "rk_pack_w": "#F4F2EC",
    "rk_glass": "#CFE6F2", "rk_frame": "#8A6A45", "rk_sack": "#F3F0E6", "rk_sack_b": "#2B7A48", "rk_rice": "#F7F4EA",
    "rk_wall": "#F1E3C8", "rk_wall2": "#E7CFA6", "rk_door": "#7A4A2A", "rk_roof": "#B5532E", "rk_fence": "#3E5E3A",
    "rk_tile": "#C9B79A", "rk_pot": "#B5532E", "rk_leaf": "#3E8E45", "rk_bowl": "#E9ECEF", "rk_ember": "#2F6FC4",
    "rk_lamp": "#FFE6A8", "rk_ember2": "#E0262F",
})

PACK_KEYS = ("rk_pack_r", "rk_pack_b", "rk_pack_g")


def pack_box(mb, x, y, z, s=1.0, key_="rk_pack_r", rot=False):
    """bungkus rokok generik low-poly: badan putih + pita warna bawah + tutup warna. pivot dasar-tengah."""
    w, d, h = .55 * s, .22 * s, .85 * s
    if rot:
        w, d = d, w
    mb.box(x - w / 2, y - d / 2, z, x + w / 2, y + d / 2, z + h * .55, key_)
    mb.box(x - w / 2, y - d / 2, z + h * .55, x + w / 2, y + d / 2, z + h, "rk_pack_w")
    mb.box(x - w / 2 - .005, y - d / 2 - .005, z + h * .8, x + w / 2 + .005, y + d / 2 + .005, z + h * .86, key_)


def rice_sack(mb, x, y, z, s=1.0):
    """karung beras: badan putih membulat + pita hijau + kerut atas."""
    L.rbox(mb, x - .42 * s, y - .3 * s, z, x + .42 * s, y + .3 * s, z + .9 * s, "rk_sack", c=.12 * s)
    mb.box(x - .43 * s, y - .31 * s, z + .38 * s, x + .43 * s, y + .31 * s, z + .58 * s, "rk_sack_b")
    mb.cyl(x, y, z + .9 * s, z + 1.05 * s, .16 * s, "rk_sack", n=8, r_top=.05 * s)


def hero_shop(name, cx, rnd):
    """WARUNG SEMBAKO: toko Q + karung beras bertumpuk di teras kiri + etalase kaca rokok di teras kanan."""
    s = Q.shop(name, "sembako", cx, -1, rnd, floors=2)
    s["kind"] = "warung_hero"
    y = Q.ROW_N
    mb = W.MB(name + "_beras")
    for i in range(3):
        for j in range(2):
            rice_sack(mb, cx - 3.9 + i * .95, y - 1.5 + j * .1, G0 + .14 + j * .78, .95)
    mb.box(cx - 4.4, y - 2.0, G0 + 2.45, cx - 1.4, y - 1.9, G0 + 3.05, "q_white")       # papan harga di atas karung
    ob = mb.build()
    WK._text(name + "_btx", "BERAS Rp14.000/KG", (cx - 2.9, y - 2.03, G0 + 2.62), .22, "rk_sack_b", .2, depth=.03)
    et = W.MB(name + "_etalase")                                                     # etalase rokok
    ex0, ex1 = cx + 1.2, cx + 4.2
    et.box(ex0, y - 2.1, G0 + .14, ex1, y - 1.1, G0 + .95, "rk_frame")                  # meja etalase
    et.box(ex0, y - 1.25, G0 + .95, ex1, y - 1.1, G0 + 2.6, "rk_frame")                 # papan belakang rak
    for r in range(3):
        et.box(ex0, y - 1.7, G0 + .95 + r * .55, ex1, y - 1.1, G0 + 1.0 + r * .55, "rk_frame")
        for c in range(8):
            pack_box(et, ex0 + .25 + c * .36, y - 1.45, G0 + 1.0 + r * .55, .48, PACK_KEYS[(r + c) % 3])
    et.box(ex0 - .05, y - 1.75, G0 + 2.6, ex1 + .05, y - 1.05, G0 + 2.7, "rk_frame")
    eto = et.build()
    V.glow(eto, {"rk_pack_r": .15, "rk_pack_b": .12, "rk_pack_g": .12})
    WK._text(name + "_rtx", "ROKOK", (cx + 2.7, y - 2.16, G0 + 2.5), .34, "q_red", .3, depth=.03)
    s["beras"] = (cx - 2.9, y - 1.6, G0 + 1.0)
    s["rokok"] = (cx + 2.7, y - 1.6, G0 + 1.6)
    s["objs"] = (ob, eto)
    return s


def smoker(name, look, loc, rot, n_frames, seed=0, sit=False):
    """orang merokok: tangan kanan naik-turun ke mulut + asap mengepul di atas kepala."""
    p = L.character(name, look, loc, rot)
    if sit:
        L.pose(p, "sit")
    for f in range(1, n_frames + 1, 6):
        p["armR"].rotation_euler = (-2.0 - .55 * max(0, math.sin(f * .11 + seed)), -.45, 0)
        p["armR"].keyframe_insert("rotation_euler", frame=f)
    hz = loc[2] + (1.6 if sit else 2.35)
    puffs = WT.smoke_puffs(name + "_sm", (loc[0], loc[1], hz), n_frames, 4, seed, .6)
    return {"p": p, "head": (loc[0], loc[1], hz), "puffs": puffs}


SMOKE_SPOTS = [((-82.0, Q.ROW_N - 3.0), 0.0, "bapak"), ((-58.0, Q.ROW_N - 3.2), .4, "pekerja"),
               ((-14.0, Q.ROW_N - 3.0), -.3, "cowok"), ((38.0, Q.ROW_N - 3.1), .2, "bapak"),
               ((66.0, Q.ROW_N - 3.0), 0.0, "pekerja"), ((-70.0, Q.ROW_S + 3.0), math.pi, "cowok"),
               ((-24.0, Q.ROW_S + 3.2), math.pi - .3, "bapak"), ((48.0, Q.ROW_S + 3.0), math.pi, "pekerja"),
               ((82.0, Q.ROW_S + 3.1), math.pi + .3, "mahasiswa"), ((-120.0, 8.2), 0.0, "pekerja"),
               ((20.0, 8.6), .3, "bapak"), ((116.0, -98.0), math.pi, "pekerja"), ((132.0, -98.5), math.pi, "bapak"),
               ((-136.0, -66.0), 0.0, "cowok"), ((88.0, -66.2), 0.0, "pekerja"), ((210.0, 75.0), 0.0, "pekerja")]


def smokers(n_frames, people=True):
    if not people:
        return []
    out = []
    for k, ((x, y), rot, lk) in enumerate(SMOKE_SPOTS):
        out.append(smoker(f"rk_smk{k}", lk, (x, y, G0 + .1), rot, n_frames, k))
    return out


def _clear_houses(x0, x1, y0, y1):
    for ob in [o for o in bpy.data.objects if o.name.startswith("tk") and o.parent is None]:
        if x0 < ob.location.x < x1 and y0 < ob.location.y < y1:
            WK._remove_tree(ob)


def clear_mesh(obname, x0, x1, y0, y1):
    """buang verteks objek gabungan (mis. q_trees) di dalam kotak x0..x1, y0..y1."""
    import bmesh
    ob = bpy.data.objects.get(obname)
    if not ob:
        return
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    mw = ob.matrix_world
    dead = [v for v in bm.verts if x0 < (mw @ v.co).x < x1 and y0 < (mw @ v.co).y < y1]
    bmesh.ops.delete(bm, geom=dead, context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()


def rumah(n_frames):
    """rumah sederhana di kampung (muka/pintu menghadap +y ke jalan): halaman paving, pagar, teras, pot, lampu."""
    cx, cy = HOUSE_C
    _clear_houses(cx - 12, cx + 12, cy - 12, cy + 7)
    mb = W.MB("rk_house")
    mb.box(cx - 9, cy + 4.0, G0, cx + 9, -67.0, G0 + .08, "rk_tile")                 # halaman
    mb.box(cx - 6, cy - 4.5, G0, cx + 6, cy + 4.0, G0 + .35, "rk_tile")              # lantai rumah
    mb.box(cx - 5.5, cy - 4.2, G0 + .35, cx + 5.5, cy + 4.0, G0 + 3.6, "rk_wall")
    mb.box(cx - 5.6, cy + 3.95, G0 + .35, cx + 5.6, cy + 4.05, G0 + .9, "rk_wall2")
    mb.prism_x([(cy - 5.2, G0 + 3.6), (cy + 5.6, G0 + 3.6), (cy + .2, G0 + 6.4)], cx - 6.4, cx + 6.4, "rk_roof")
    mb.box(cx - .75, cy + 4.0, G0 + .35, cx + .75, cy + 4.12, G0 + 2.6, "rk_door")    # pintu
    mb.box(cx + .45, cy + 4.12, G0 + 1.4, cx + .6, cy + 4.2, G0 + 1.5, "hd_gold")
    for wx in (-3.4, 3.4):                                                          # jendela
        mb.box(wx + cx - 1.0, cy + 4.0, G0 + 1.3, wx + cx + 1.0, cy + 4.1, G0 + 2.6, "q_win")
        mb.box(wx + cx - 1.1, cy + 4.05, G0 + 1.2, wx + cx + 1.1, cy + 4.15, G0 + 1.3, "q_white")
    mb.box(cx - 6.2, cy + 4.0, G0 + 3.2, cx + 6.2, cy + 6.2, G0 + 3.35, "rk_roof")      # kanopi teras
    for px in (cx - 5.8, cx + 5.8):
        mb.box(px - .12, cy + 6.0, G0, px + .12, cy + 6.2, G0 + 3.2, "q_white")
    for fx in range(-9, 10):                                                         # pagar depan + gerbang
        if -2 < fx < 2:
            continue
        mb.box(cx + fx - .05, -67.6, G0, cx + fx + .05, -67.4, G0 + 1.2, "rk_fence")
    mb.box(cx - 9, -67.6, G0 + 1.0, cx - 2, -67.4, G0 + 1.1, "rk_fence")
    mb.box(cx + 2, -67.6, G0 + 1.0, cx + 9, -67.4, G0 + 1.1, "rk_fence")
    for k, px in enumerate((cx - 4.5, cx - 3.0, cx + 3.2, cx + 4.6)):                 # pot tanaman
        mb.cyl(px, cy + 6.8, G0 + .08, G0 + .6, .32, "rk_pot", n=10)
        mb.sphere(px, cy + 6.8, G0 + 1.0, .5, "rk_leaf")
    mb.box(cx - .3, cy + 4.15, G0 + 2.9, cx + .3, cy + 4.3, G0 + 3.1, "rk_lamp")
    ob = mb.build()
    V.glow(ob, {"rk_lamp": 2.0})
    V.area("rk_house_lamp", (cx, cy + 8, G0 + 4), (cx, cy + 4, G0 + 1.4), 300.0, 3.0, (1.0, .86, .62))
    return {"door": (cx, cy + 4.2, G0 + .35), "front": (cx, cy + 5.0, G0 + 1.6), "gate": (cx, -67.5, G0 + .1),
            "obj": ob}


def buyers_loop(hero, n_frames, people=True):
    """pembeli datang silih berganti ke warung; sebagian merokok sesudahnya."""
    if not people:
        return []
    cx = hero["cx"]
    out = []
    for k in range(3):
        x0 = cx - 14 + k * 3
        p = L.character(f"rk_by{k}", WT.BUYERS[(k * 3 + 1) % len(WT.BUYERS)], (x0, Q.ROW_N - 5.2, G0 + .1), 0.0)
        L.walk_to(p, [(x0, Q.ROW_N - 5.2), (cx + 2.7, Q.ROW_N - 3.0), (cx + 2.7, Q.ROW_N - 3.0),
                      (cx + 14 + k, Q.ROW_N - 5.4)], 1 + k * 70, speed=1.5)
        out.append(p)
    out.append(smoker("rk_hsm0", "bapak", (cx + 6.0, Q.ROW_N - 3.4, G0 + .1), -.4, n_frames, 7))
    out.append(smoker("rk_hsm1", "pekerja", (cx - 6.2, Q.ROW_N - 3.6, G0 + .1), .5, n_frames, 9))
    return out


def city_rok(n_frames, seed=3, people=True):
    Q.X1 = XE
    if GG.AVE_E not in Q.AVE:
        Q.AVE = tuple(Q.AVE) + (GG.AVE_E,)
    Q.KINDS["sembako"] = ("WARUNG SEMBAKO", "q_green", "q_white")
    Q.ROW_N_KINDS[WT.HERO_IDX] = "kopikenangan"
    Q.kk_outlet = hero_shop
    orig = WT._text
    WT._text = lambda name, body, *a, **k: orig(name, RELABEL.get(body, body), *a, **k)
    try:
        V.setup_day_light()
        WT.base_plate()
        info = {"istana": WT.istana(), "bps": WT.bursa(), "bank": WT.bank_tower(), "bppn": WT.bppn()}
        info["shops"] = Q.umkm_street(n_frames, people=people)
        info["hero"] = [s for s in info["shops"] if s.get("kind") == "warung_hero"][0]
        WT.lesehan_plaza(info["shops"], info["hero"], people)
        WK.ruko_back(info["hero"]["cx"])
        info["towers"] = WT.cbd_tpg()
        WT.kampung_s()
        WT.kampung_e()
        info["house"] = rumah(n_frames)
        info["buyers"] = buyers_loop(info["hero"], n_frames, people)
        info["carts"] = WT.city_carts(n_frames, people)
        info["port"] = WT.port_tpg(n_frames, people)
        info["bulog"] = WT.bulog()
        info["tugs"] = I.tugboats(n_frames)
        info["pos"] = WT.pos_ronda(n_frames, people)
        info["hills"], _ = WT.clove_hills(n_frames, people)
        info["bppc"] = WT.bppc()
        info["kretek"] = WT.kretek_factory()
        info["cars"] = Q.dressing(n_frames)
        hx, hy = HOUSE_C
        clear_mesh("q_trees", hx - 12, hx + 12, -73, -58)
        clear_mesh("q_lamps", hx - 6, hx + 6, -73, -58)
        WT._clear_lamps(info["hero"]["cx"])
        for ob in [o for o in bpy.data.objects if o.name.startswith("q_pm") and o.parent is None]:
            if abs(ob.location.x - info["hero"]["cx"]) < 10 and ob.location.y < -30:
                WK._remove_tree(ob)
        info["ojol"] = WK.ojol_traffic(n_frames, n=24)
        info["trucks"] = WT.flour_trucks(n_frames)
        info["crowd"] = WT.crowd(n_frames, people)
        info["smokers"] = smokers(n_frames, people) + [m for m in info["buyers"] if isinstance(m, dict)]
        WT.set_bg("#1E1611", .8)
    finally:
        WT._text = orig
    return info


def studio(c=(0, 0, 2.4), s=1.5, plat_r=6.8, theme="money"):
    return WB.studio(c, s, plat_r, theme)
