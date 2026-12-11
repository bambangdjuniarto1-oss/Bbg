"""Dunia video "Gaji bupati vs ongkos jadi bupati" (BPT): KOTA KABUPATEN diorama luas (dasar kota TPG, 412 x 374 m),
BOLD non-neon. Gedung penting diganti:
  - PENDOPO KABUPATEN (atap joglo bertingkat, 16 tiang) + KANTOR BUPATI di belakang + ALUN-ALUN berumput dengan
    2 BERINGIN berpagar, panggung KAMPANYE + bendera-bendera warna generik + massa.
  - KANTOR PERIZINAN (mal pelayanan) dengan antrean; menara KONTRAKTOR + kantor TAMBANG & PROPERTI (pengusaha
    setempat, papan teks generik); gedung KAS DAERAH (APBD).
  - Utara: GEDUNG DPR (ilustrasi generik: gedung lebar + kubah hijau terbelah dua) di dataran Senayan; di belakangnya
    bukit SAWAH TERASERING dengan petani bercaping.
  - Timur: PROYEK APBD (gedung setengah jadi + perancah, TOWER CRANE berputar, 2 EKSKAVATOR menggali, dump truck,
    tumpukan pasir, pagar seng + papan PROYEK APBD) dan proyek jalan berpembatas.
  - BALIHO calon kepala daerah GENERIK (sosok ikon datar tanpa wajah, nomor urut, slogan umum) di sepanjang jalan.
Kehidupan kota dari TPG tetap: jalan UMKM + pangkalan gerobak gorengan, plaza lesehan, kampung + pos ronda, pelabuhan,
ojol, truk, orang berjalan. Tokoh nyata, partai, lembaga tidak digambarkan (nama hanya teks biasa).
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
import world_gta as G  # noqa: E402
import world_hotel as H  # noqa: E402
import world_laundry as L  # noqa: E402
import world_tahu as T  # noqa: E402
import world_vap as V  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_ggm as GG  # noqa: E402
import world_amdk as A  # noqa: E402
import world_idm as I  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_tpg as WT  # noqa: E402

G0, X0, XE, YN = WT.G0, WT.X0, WT.XE, WT.YN
PENDOPO_C = WT.ISTANA_C                                # (-40, 42): pendopo menghadap -y, alun-alun y 12.6..28
IZIN_C = WT.BURSA_C                                    # (34, 30)
KONTR_C = WT.BCA_C                                     # (70, 50)
KAS_C = WT.BPPN_C                                      # (124, 30)
DPR_C = (46.0, 142.0)                                  # gedung DPR (muka y=132) di dataran utara
DPR_GAP = (-2.0, 94.0)                                 # rentang x bukit yang dikosongkan untuk kompleks DPR
PROYEK_C = (206.0, 46.0)                               # proyek gedung APBD di lahan timur
BALIHO = [((-88.0, 9.4), 0.0, "a"), ((-6.0, 9.4), 0.0, "b"), ((52.0, 9.4), 0.0, "c"), ((96.0, 9.4), 0.0, "a"),
          ((-130.0, -62.6), 0.0, "b"), ((-30.0, -62.6), 0.0, "c"), ((60.0, -62.6), 0.0, "a"),
          ((140.0, -6.0), 0.0, "c"), ((-60.0, 102.0), 0.0, "b"), ((120.0, 102.0), 0.0, "a"),
          ((170.0, 8.0), 0.0, "b"), ((236.0, 8.0), 0.0, "c")]

lp.PAL.update({
    # pendopo & kantor bupati
    "pd_floor": "#E8DCC4", "pd_wood": "#7A4A26", "pd_wood2": "#5C3519", "pd_roof": "#5A3A2A", "pd_roof2": "#7B4E33",
    "pd_tile": "#3E2A20", "pd_gold": "#D7A63A", "kb_wall": "#F4F1E8", "kb_trim": "#2F6B45", "al_grass": "#6DB04E",
    "al_grass2": "#5C9E42", "al_sand": "#E6D6B0", "bg_trunk": "#5B3E26", "bg_leaf": "#2E6B34", "bg_leaf2": "#3B7D3E",
    "al_fence": "#F2F0EA",
    # kampanye
    "kp_stage": "#2A2E3A", "kp_stage2": "#C9A043", "fl_r": "#D8342A", "fl_y": "#F2C230", "fl_b": "#2A63C9",
    "fl_g": "#2E9A55", "fl_o": "#EE7F22", "fl_w": "#F6F4EE", "bl_post": "#3A3C42",
    # perizinan, kontraktor, kas daerah
    "iz_wall": "#EEF1F4", "iz_glass": "#3E7FB8", "iz_band": "#D9862A", "ko_glass": "#2A3F5C", "ko_band": "#E2B23C",
    "tb_wall": "#8D7B66", "pr_wall": "#D8CFC0", "kd_wall": "#EFE6D2", "kd_col": "#FBF8F0", "kd_roof": "#9C2F2A",
    # DPR
    "dp_wall": "#EDEBE5", "dp_wall2": "#D9D5CC", "dp_dome": "#3E9C6A", "dp_dome2": "#2F7E54", "dp_plaza": "#D8D3C8",
    "dp_water": "#4C8FD0", "dp_glass": "#5D7A94",
    # sawah
    "sw_rice": "#8CC152", "sw_rice2": "#7AB244", "sw_rice3": "#A6CF5E", "sw_water": "#7FB4D8", "sw_dike": "#7D6145",
    # proyek
    "pj_con": "#B9B6AE", "pj_con2": "#9C988F", "pj_rebar": "#6E5A48", "pj_scaf": "#C9A23A", "pj_net": "#3F8F5A",
    "pj_crane": "#F2B624", "pj_crane2": "#D9951B", "pj_exc": "#F0B22A", "pj_exc2": "#2B2D31", "pj_sand": "#D9BC7E",
    "pj_seng": "#7FA0B8", "pj_cone": "#F0602A", "pj_bar": "#F6F6F2", "pj_hat": "#F6C02A",
    # latar
    "bp_ground": "#1B1410",
})

BOSS = dict(skin="skin2", top="c_navy", sleeve="c_navy", bottom="c_navy", shoe="shoe_dk", hair="short",
            hair_col="hair_blk", acc=())
_text, _root = WT._text, WT._root


def _keep(x, y, zones):
    return any(a0 < x < a1 and b0 < y < b1 for a0, b0, a1, b1 in zones)


# ================================================================== PENDOPO + ALUN-ALUN
def beringin(mb, x, y, s=1.0, rnd=None):
    """pohon beringin besar: batang tebal + akar gantung + tajuk lebar bertumpuk."""
    rnd = rnd or random.Random(1)
    mb.cyl(x, y, G0, G0 + 4.5 * s, 1.1 * s, "bg_trunk", n=10, r_top=.75 * s)
    for k in range(8):
        a = k * math.pi / 4 + rnd.uniform(-.2, .2)
        r = rnd.uniform(3.0, 5.0) * s
        mb.box(x + r * math.cos(a) - .08, y + r * math.sin(a) - .08, G0 + 2.0 * s, x + r * math.cos(a) + .08,
               y + r * math.sin(a) + .08, G0 + 6.0 * s, "bg_trunk")
    for k in range(7):
        a = k * 2 * math.pi / 7
        r = 3.4 * s
        mb.sphere(x + r * math.cos(a), y + r * math.sin(a), G0 + 7.2 * s + rnd.uniform(-.4, .6), 3.0 * s,
                  "bg_leaf" if k % 2 else "bg_leaf2", sz=1.8 * s)
    mb.sphere(x, y, G0 + 8.4 * s, 4.4 * s, "bg_leaf2", sz=2.6 * s)


def joglo(mb, cx, cy, z, s=1.0, wood="pd_wood"):
    """atap joglo bertingkat (3 limas) di atas 16 tiang; lantai pendopo; ukiran emas di bubungan."""
    mb.box(cx - 13 * s, cy - 11 * s, z, cx + 13 * s, cy + 11 * s, z + .9 * s, "pd_floor")
    for k in range(4):                                                        # tangga keliling depan
        mb.box(cx - 6 * s, cy - 11 * s - (k + 1) * .5 * s, z, cx + 6 * s, cy - 11 * s - k * .5 * s,
               z + .9 * s - (k + 1) * .2 * s, "pd_floor")
    for i in range(4):
        for j in range(4):
            x = cx + (-10.5 + i * 7) * s
            y = cy + (-8.5 + j * 5.67) * s
            mb.box(x - .32 * s, y - .32 * s, z + .9 * s, x + .32 * s, y + .32 * s, z + 6.2 * s, wood)
            mb.box(x - .45 * s, y - .45 * s, z + .9 * s, x + .45 * s, y + .45 * s, z + 1.3 * s, "pd_wood2")
    for sx in (-1, 1):                                                         # 4 saka guru di tengah
        for sy in (-1, 1):
            x, y = cx + sx * 3.2 * s, cy + sy * 2.6 * s
            mb.box(x - .42 * s, y - .42 * s, z + .9 * s, x + .42 * s, y + .42 * s, z + 8.4 * s, "pd_wood2")
    mb.box(cx - 12.2 * s, cy - 10.2 * s, z + 6.2 * s, cx + 12.2 * s, cy + 10.2 * s, z + 6.6 * s, "pd_wood2")
    # limas bawah (lebar, landai), tengah (curam), atas (brunjung)
    mb.poly(*_hip(cx, cy, z + 6.6 * s, 15.0 * s, 12.6 * s, 7.6 * s, 5.0 * s, 2.0 * s), "pd_roof")
    mb.poly(*_hip(cx, cy, z + 8.6 * s, 7.8 * s, 5.2 * s, 4.0 * s, 2.0 * s, 3.2 * s), "pd_roof2")
    mb.poly(*_hip(cx, cy, z + 11.8 * s, 4.1 * s, 2.1 * s, 1.6 * s, .25 * s, 2.6 * s), "pd_roof")
    mb.box(cx - 1.7 * s, cy - .15 * s, z + 14.3 * s, cx + 1.7 * s, cy + .15 * s, z + 14.8 * s, "pd_gold")


def _hip(cx, cy, z, hx0, hy0, hx1, hy1, h):
    """frustum atap limas: alas (hx0, hy0) setengah-lebar, puncak (hx1, hy1), tinggi h."""
    vs = [(cx - hx0, cy - hy0, z), (cx + hx0, cy - hy0, z), (cx + hx0, cy + hy0, z), (cx - hx0, cy + hy0, z),
          (cx - hx1, cy - hy1, z + h), (cx + hx1, cy - hy1, z + h), (cx + hx1, cy + hy1, z + h), (cx - hx1, cy + hy1, z + h)]
    fs = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)]
    return vs, fs


def pendopo():
    """PENDOPO KABUPATEN (joglo) + KANTOR BUPATI 2 lantai di belakang + ALUN-ALUN dengan 2 beringin berpagar."""
    cx, cy = PENDOPO_C
    mb = W.MB("bp_pendopo")
    mb.box(cx - 26, 28.0, G0 - .01, cx + 26, cy + 14, G0 + .08, "dp_plaza")
    joglo(mb, cx, cy - 2.0, G0 + .08, 1.0)
    ky = cy + 11.0                                                          # kantor bupati
    mb.box(cx - 22, ky - 2, G0, cx + 22, ky + 5, G0 + 9.0, "kb_wall")
    mb.box(cx - 22.3, ky - 2.3, G0 + 9.0, cx + 22.3, ky + 5.3, G0 + 9.8, "kb_trim")
    for z in (2.0, 5.6):
        for x in range(-20, 21, 3):
            if abs(x) < 3:
                continue
            mb.box(cx + x - .7, ky - 2.06, G0 + z, cx + x + .7, ky - 2.0, G0 + z + 2.2, "q_win")
    mb.box(cx - 4, ky - 3.2, G0, cx + 4, ky - 2, G0 + 9.0, "kb_wall")
    mb.prism_y([(cx - 4.4, G0 + 9.0), (cx + 4.4, G0 + 9.0), (cx, G0 + 11.4)], ky - 3.4, ky - 2, "kb_trim")
    # alun-alun
    ay0, ay1 = 12.6, 27.0
    mb.box(cx - 26, ay0, G0 - .01, cx + 26, ay1, G0 + .1, "al_grass")
    for k in range(13):
        mb.box(cx - 26 + k * 4, ay0, G0 + .1, cx - 24 + k * 4, ay1, G0 + .11, "al_grass2")
    mb.box(cx - 26, ay1, G0, cx + 26, ay1 + 1.0, G0 + .12, "al_sand")
    mb.box(cx - 1.5, ay0, G0, cx + 1.5, ay1, G0 + .12, "al_sand")
    for bx in (cx - 9, cx + 9):                                             # beringin kembar berpagar
        rnd = random.Random(int(bx))
        beringin(mb, bx, (ay0 + ay1) / 2 + 2.0, .62, rnd)
        for k in range(16):
            a = k * math.pi / 8
            mb.box(bx + 3.2 * math.cos(a) - .08, (ay0 + ay1) / 2 + 2.0 + 3.2 * math.sin(a) - .08, G0 + .1,
                   bx + 3.2 * math.cos(a) + .08, (ay0 + ay1) / 2 + 2.0 + 3.2 * math.sin(a) + .08, G0 + 1.2, "al_fence")
    mb.box(cx + 18, ay1 - 2, G0, cx + 18.2, ay1 - 1.8, G0 + 12, "kp_pole")              # tiang bendera
    mb.box(cx + 18.2, ay1 - 1.95, G0 + 10.4, cx + 21.4, ay1 - 1.85, G0 + 11.2, "flag_red")
    mb.box(cx + 18.2, ay1 - 1.95, G0 + 9.6, cx + 21.4, ay1 - 1.85, G0 + 10.4, "tee")
    ob = mb.build()
    V.glow(ob, {"pd_gold": .5, "kb_trim": .05})
    tx = _text("bp_pd_tx", "PENDOPO KABUPATEN", (cx, cy - 13.2, G0 + 6.05), .95, "pd_gold", .4, depth=.05)
    tx2 = _text("bp_kb_tx", "KANTOR BUPATI", (cx, ky - 3.3, G0 + 7.3), .7, "kb_trim", .1, depth=.04)
    return {"face": (cx, cy - 13, G0 + 5), "top": (cx, cy - 2, G0 + 15), "alun": (cx, (ay0 + ay1) / 2, G0),
            "text": tx, "text2": tx2, "front": (cx, ay0, G0)}


def campaign_stage(n_frames, people=True, seed=4):
    """panggung kampanye di alun-alun (sisi barat): panggung + layar belakang + pengeras suara + deret bendera warna
    generik + massa bersorak melambaikan tangan."""
    cx, cy = PENDOPO_C
    sx, sy = cx - 17.0, 21.0
    rnd = random.Random(seed)
    mb = W.MB("bp_stage")
    mb.box(sx - 5, sy - 2.5, G0, sx + 5, sy + 2.5, G0 + 1.2, "kp_stage")
    mb.box(sx - 5.1, sy - 2.6, G0 + 1.2, sx + 5.1, sy + 2.6, G0 + 1.3, "kp_stage2")
    mb.box(sx - 5, sy + 2.2, G0 + 1.3, sx + 5, sy + 2.5, G0 + 6.0, "kp_stage")
    for x in (sx - 5.6, sx + 5.6):
        mb.box(x - .5, sy - 1.5, G0, x + .5, sy - .5, G0 + 3.2, "pj_exc2")
    for k in range(26):                                                       # deret bendera di tali
        x = cx - 25 + k * 2.0
        col = ("fl_r", "fl_y", "fl_b", "fl_g", "fl_o")[k % 5]
        mb.box(x - .5, 12.4, G0 + 3.3, x + .5, 12.5, G0 + 4.1, col)
    mb.box(cx - 25.5, 12.42, G0 + 4.1, cx + 25.5, 12.48, G0 + 4.16, "bl_post")
    for k in range(10):                                                       # tiang bendera kampanye
        x = cx - 24 + k * 5.3
        mb.box(x - .05, 12.0, G0, x + .05, 12.1, G0 + 5.5, "bl_post")
        mb.box(x + .05, 12.02, G0 + 4.3, x + 1.6, 12.08, G0 + 5.4, ("fl_r", "fl_b", "fl_y", "fl_g")[k % 4])
    ob = mb.build()
    V.glow(ob, {"kp_stage2": .5})
    scr = G.img_plane("bp_stage_scr", "bb_bpt_a", w=8.4, loc=(sx, sy + 2.15, G0 + 1.6), em=.7)
    out = {"stage": (sx, sy, G0 + 1.3), "screen": scr, "crowd": []}
    if people:
        orator = L.character("bp_orator", BOSS, (sx, sy, G0 + 1.3), math.pi * 0)
        L.pose(orator, "point")
        for f in range(1, n_frames + 1, 8):
            orator["armR"].rotation_euler = (-2.2 - .5 * math.sin(f * .2), 0, .3 * math.sin(f * .11))
            orator["armR"].keyframe_insert("rotation_euler", frame=f)
        out["orator"] = orator
        k = 0
        for i in range(8):
            for j in range(4):
                if rnd.random() < .12:
                    continue
                x = sx - 7 + i * 2.0 + rnd.uniform(-.4, .4)
                y = sy - 4.2 - j * 1.6 + rnd.uniform(-.3, .3)
                p = L.character(f"bp_cr{k}", WT.BUYERS[k % len(WT.BUYERS)], (x, y, G0 + .1),
                                math.pi + rnd.uniform(-.3, .3))
                ph = rnd.uniform(0, 6)
                for f in range(1, n_frames + 1, 6):                           # bersorak, lengan melambai
                    a = math.sin(f * .3 + ph)
                    p["armR"].rotation_euler = (-2.6 - .4 * a, 0, .2 * a)
                    p["armR"].keyframe_insert("rotation_euler", frame=f)
                    p["body"].location.z = G0 + .1 + .12 * max(0, math.sin(f * .3 + ph))
                    p["body"].keyframe_insert("location", frame=f)
                out["crowd"].append(p)
                k += 1
    return out


# ================================================================== BALIHO
def baliho(name, loc, rot_z, kind):
    """baliho calon GENERIK: 2 tiang + papan bergambar (tekstur bb_bpt_*), muka menghadap -y lokal."""
    root = _root(name, (loc[0], loc[1], G0), rot_z)
    mb = W.MB(name + "_m")
    for x in (-3.6, 3.6):
        mb.box(x - .18, -.18, 0, x + .18, .18, 7.0, "bl_post")
    mb.box(-5.0, .12, 4.6, 5.0, .4, 10.4, "bl_post")
    mb.build(parent=root)
    G.img_plane(name + "_im", f"bb_bpt_{kind}", w=9.6, loc=(0, .08, 4.8), em=.55).parent = root
    return root


# ================================================================== PERIZINAN, KONTRAKTOR, KAS DAERAH
def perizinan(n_frames, people=True):
    cx, cy = IZIN_C
    fy = cy - 7.0
    mb = W.MB("bp_izin")
    mb.box(cx - 17, cy - 14, G0 - .01, cx + 17, cy + 10, G0 + .08, "tw_plaza")
    mb.box(cx - 13, fy, G0, cx + 13, cy + 7, G0 + 12, "iz_wall")
    for z in (2.5, 7.0):
        mb.box(cx - 12, fy - .06, G0 + z, cx + 12, fy, G0 + z + 3.2, "iz_glass")
    mb.box(cx - 13.3, fy - .3, G0 + 12, cx + 13.3, cy + 7.3, G0 + 13, "iz_band")
    mb.box(cx - 6, fy - 4, G0 + 3.2, cx + 6, fy, G0 + 3.5, "iz_band")                    # kanopi
    for x in (cx - 5.6, cx + 5.6):
        mb.box(x - .15, fy - 3.9, G0, x + .15, fy - 3.6, G0 + 3.2, "bs_frame")
    ob = mb.build()
    V.glow(ob, {"iz_band": .2, "iz_glass": .15})
    mb2 = W.MB("bp_izin_pl")
    mb2.box(cx - 10.5, fy - .4, G0 + 10.0, cx + 10.5, fy - .1, G0 + 11.9, "hd_white")
    mb2.build()
    tx = _text("bp_iz_tx", "KANTOR PERIZINAN", (cx, fy - .45, G0 + 10.35), 1.2, "iz_band", .2, depth=.02)
    q = []
    if people:
        for k in range(7):                                                      # antrean berkas di depan pintu
            p = L.character(f"bp_q{k}", WT.BUYERS[(k + 3) % len(WT.BUYERS)], (cx - 3 + k * .9, fy - 5.0 - k * .55,
                                                                           G0 + .1), math.pi * .1, hold="tablet" if k % 3 == 0 else None)
            q.append(p)
    return {"face": (cx, fy, G0 + 6), "door": (cx, fy - 2, G0 + 2), "text": tx, "queue": q, "top": (cx, fy, G0 + 13)}


def kontraktor():
    """pengusaha setempat: menara KONTRAKTOR (kaca gelap, mahkota emas) + kantor TAMBANG + kantor PROPERTI."""
    cx, cy = KONTR_C
    mb = W.MB("bp_kontr")
    h = 52.0
    mb.box(cx - 7, cy - 7, G0, cx + 7, cy + 7, G0 + h, "ko_glass")
    for z in range(4, int(h), 4):
        mb.box(cx - 7.06, cy - 7.06, G0 + z, cx + 7.06, cy + 7.06, G0 + z + .3, "ko_band")
    mb.box(cx - 7.4, cy - 7.4, G0 + h, cx + 7.4, cy + 7.4, G0 + h + 4.2, "ko_band")
    mb.box(cx - 11, cy - 13, G0 - .01, cx + 11, cy - 7, G0 + .08, "tw_plaza")
    for k, (x, y, w, d, hh, key_) in enumerate(((cx + 16, cy - 4, 9, 8, 18, "tb_wall"),
                                                 (cx + 16, cy + 8, 9, 7, 13, "pr_wall"))):
        mb.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + hh, key_)
        mb.box(x - w / 2 - .2, y - d / 2 - .2, G0 + hh, x + w / 2 + .2, y + d / 2 + .2, G0 + hh + .8, "ct_con")
        for z in range(3, int(hh) - 1, 3):
            mb.box(x - w / 2 + .6, y - d / 2 - .06, G0 + z, x + w / 2 - .6, y - d / 2, G0 + z + 1.4, "q_win")
    ob = mb.build()
    V.glow(ob, {"ko_band": .3, "ko_glass": .06})
    t1 = _text("bp_ko_tx", "KONTRAKTOR", (cx, cy - 7.5, G0 + h + 1.1), 1.9, "ko_glass", .2, depth=.12)
    t2 = _text("bp_tb_tx", "TAMBANG", (cx + 16, cy - 8.1, G0 + 18.1), .95, "hd_white", .2, depth=.05)
    t3 = _text("bp_pr_tx", "PROPERTI", (cx + 16, cy + 4.4, G0 + 13.1), .85, "hd_ink", .0, depth=.05)
    return {"face": (cx, cy - 7, G0 + h * .6), "top": (cx, cy, G0 + h + 4.2), "texts": (t1, t2, t3), "h": h,
            "tambang": (cx + 16, cy - 4, G0 + 18), "properti": (cx + 16, cy + 8, G0 + 13)}


def kas_daerah():
    """gedung KAS DAERAH (APBD): bangunan kolonial krem, 6 kolom putih, atap merah, brankas di serambi."""
    cx, cy = KAS_C
    fy = cy - 6.0
    mb = W.MB("bp_kas")
    mb.box(cx - 12, fy - 4, G0 - .01, cx + 12, cy + 7, G0 + .1, "tw_plaza")
    mb.box(cx - 11, fy, G0, cx + 11, cy + 6, G0 + 10, "kd_wall")
    for k in range(6):
        mb.cyl(cx - 7.5 + k * 3, fy - 1.6, G0 + .1, G0 + 8.4, .45, "kd_col", n=12)
    mb.box(cx - 9, fy - 2.4, G0 + 8.4, cx + 9, fy, G0 + 9.2, "kd_col")
    mb.prism_y([(cx - 9.2, G0 + 9.2), (cx + 9.2, G0 + 9.2), (cx, G0 + 11.6)], fy - 2.5, fy, "kd_roof")
    mb.poly(*_hip(cx, cy, G0 + 10, 11.6, 6.8, 7.0, 2.0, 3.0), "kd_roof")
    for z in (2.2, 5.6):
        for x in range(-9, 10, 3):
            mb.box(cx + x - .6, fy - .06, G0 + z, cx + x + .6, fy, G0 + z + 2.2, "q_win")
    ob = mb.build()
    V.glow(ob, {"kd_col": .05})
    tx = _text("bp_kd_tx", "KAS DAERAH", (cx, fy - 2.55, G0 + 9.6), .9, "hd_white", .3, depth=.05)
    return {"face": (cx, fy - 2, G0 + 6), "top": (cx, cy, G0 + 13), "text": tx, "door": (cx, fy - 2, G0 + 2)}


# ================================================================== DPR + SAWAH
def dpr(n_frames, people=True):
    """gedung DPR (ilustrasi generik): plaza lebar + kolam, gedung induk lebar 3 lantai, kubah hijau besar yang
    terbelah dua (dua cangkang), 2 gedung menara di belakang; teks DPR biasa di muka."""
    cx, cy = DPR_C
    fy = cy - 10.0
    mb = W.MB("bp_dpr")
    mb.box(DPR_GAP[0], WT.NROAD[1], G0 - .01, DPR_GAP[1], 176.0, G0 + .08, "dp_plaza")
    mb.box(cx - 14, WT.NROAD[1] + 4, G0 + .08, cx + 14, fy - 6, G0 + .14, "al_grass")
    mb.box(cx - 9, WT.NROAD[1] + 7, G0 + .14, cx + 9, fy - 9, G0 + .3, "dp_wall2")
    mb.box(cx - 8.6, WT.NROAD[1] + 7.4, G0 + .3, cx + 8.6, fy - 9.4, G0 + .32, "dp_water")
    mb.box(cx - 30, fy, G0, cx + 30, cy + 10, G0 + 9.0, "dp_wall")
    mb.box(cx - 30.3, fy - .3, G0 + 9.0, cx + 30.3, cy + 10.3, G0 + 10.0, "dp_wall2")
    for k in range(25):                                                     # kolom serambi
        x = cx - 28.8 + k * 2.4
        mb.box(x - .3, fy - 2.6, G0, x + .3, fy - 2.0, G0 + 8.2, "dp_wall")
    mb.box(cx - 30, fy - 2.8, G0 + 8.2, cx + 30, fy, G0 + 9.0, "dp_wall2")
    for z in (1.4, 5.0):
        mb.box(cx - 28, fy - .06, G0 + z, cx + 28, fy, G0 + z + 2.4, "dp_glass")
    for k in range(5):                                                      # tangga depan
        mb.box(cx - 12 - k * .5, fy - 2.8 - (k + 1) * .7, G0, cx + 12 + k * .5, fy - 2.8 - k * .7, G0 + .5 - k * .1,
               "dp_wall2")
    dz = G0 + 10.0                                                         # kubah terbelah: dua cangkang
    R, ne, na = 15.0, 9, 14
    for sx in (-1, 1):
        vs, fs = [], []
        for i in range(ne + 1):
            el = math.radians(90 * i / ne)
            for j in range(na + 1):
                ph = math.radians(-90 + 180 * j / na)
                vs.append((cx + sx * (.9 + R * math.cos(el) * math.cos(ph)), cy + R * math.cos(el) * math.sin(ph),
                           dz + .78 * R * math.sin(el)))
        for i in range(ne):
            for j in range(na):
                a_, b_ = i * (na + 1) + j, (i + 1) * (na + 1) + j
                fs.append((a_, a_ + 1, b_ + 1, b_) if sx > 0 else (a_, b_, b_ + 1, a_ + 1))
        mb.poly(vs, fs, "dp_dome")
        for k in (3, 6):                                                    # garis rusuk kubah
            el = math.radians(90 * k / ne)
            r = R * math.cos(el) + .05
            for j in range(na):
                ph = math.radians(-90 + 180 * (j + .5) / na)
                x = cx + sx * (.9 + r * math.cos(ph))
                y = cy + r * math.sin(ph)
                mb.box(x - .35, y - .35, dz + .78 * R * math.sin(el) - .12, x + .35, y + .35,
                       dz + .78 * R * math.sin(el) + .12, "dp_dome2")
    for x in (cx - 44, cx + 44):                                           # gedung menara belakang
        mb.box(x - 7, cy + 8, G0, x + 7, cy + 22, G0 + 26, "dp_wall2")
        for z in range(3, 25, 3):
            mb.box(x - 6.6, cy + 7.94, G0 + z, x + 6.6, cy + 8, G0 + z + 1.6, "dp_glass")
    ob = mb.build()
    V.glow(ob, {"dp_dome": .1, "dp_water": .2})
    tx = _text("bp_dpr_tx", "DPR", (cx, fy - 2.85, G0 + 8.25), .62, "hd_ink", .0, depth=.04)
    out = {"face": (cx, fy - 3, G0 + 6), "dome": (cx, cy, dz + 10), "text": tx, "steps": (cx, fy - 6, G0),
           "plaza": (cx, WT.NROAD[1] + 4, G0), "walkers": []}
    if people:
        rnd = random.Random(8)
        for k in range(8):
            y = fy - 7.5 - (k % 3) * 1.6
            p = L.character(f"bp_dw{k}", BOSS if k % 2 == 0 else WT.BUYERS[k % len(WT.BUYERS)],
                            (cx - 20 + k * 5, y, G0 + .1), 0.0)
            L.walk_to(p, [(cx - 22 + k * 5, y), (cx + 10 - k * 3, y), (cx - 22 + k * 5, y)], 1 + rnd.randrange(30),
                      speed=1.2)
            out["walkers"].append(p)
    return out


def sawah(n_frames, people=True, seed=13):
    """terasering SAWAH di utara (petak hijau bergaris + pematang), dikosongkan di depan kompleks DPR; petani
    bercaping membungkuk menanam padi."""
    rnd = random.Random(seed)
    mb = W.MB("bp_sawah")
    tiers = [(126.0, 146.0, 2.2), (146.0, 164.0, 4.8), (164.0, 180.0, 7.4), (180.0, YN, 10.0)]
    for k, (ya, yb, h) in enumerate(tiers):
        segs = [(X0, XE)] if ya >= 176 else [(X0, DPR_GAP[0]), (DPR_GAP[1], XE)]
        for (xa, xb) in segs:
            mb.box(xa, ya, G0 - .02, xb, yb, G0 + h, "sw_dike")
            for x in range(int(xa), int(xb) - 1, 12):
                for (y0, y1) in ((ya + .5, (ya + yb) / 2 - .25), ((ya + yb) / 2 + .25, yb - .5)):
                    col = rnd.choice(("sw_rice", "sw_rice2", "sw_rice3", "sw_water"))
                    mb.box(x + .4, y0, G0 + h, min(x + 11.6, xb - .4), y1, G0 + h + .1, col)
                    if col != "sw_water":
                        for r in range(int(y0) + 1, int(y1), 1):
                            mb.box(x + .6, r - .06, G0 + h + .1, min(x + 11.4, xb - .6), r + .06, G0 + h + .32,
                                   "sw_rice2" if col == "sw_rice" else "sw_rice")
    for k in range(5):                                                       # gubuk sawah
        x = -120 + k * 80 if k != 2 else 160
        mb.box(x - 1.6, 128, G0 + 2.2, x + 1.6, 131, G0 + 2.3, "pd_wood")
        for sx in (-1.4, 1.4):
            for sy in (128.2, 130.8):
                mb.box(x + sx - .1, sy - .1, G0 + 2.2, x + sx + .1, sy + .1, G0 + 4.4, "pd_wood2")
        mb.prism_x([(127.6, G0 + 4.4), (131.4, G0 + 4.4), (129.5, G0 + 5.6)], x - 2, x + 2, "pd_roof2")
    mb.build()
    out = []
    if people:
        for k in range(10):
            x = -140 + k * 42 + rnd.uniform(-4, 4)
            if DPR_GAP[0] - 4 < x < DPR_GAP[1] + 4:
                x += 110
            y = 136 + rnd.uniform(-4, 4)
            look = dict(skin=("skin3", "skin2")[k % 2], top=("c_olive", "c_navy", "c_white")[k % 3],
                        sleeve=("c_olive", "c_navy", "c_white")[k % 3], bottom="c_grey", shoe="shoe_dk", hair="short",
                        hair_col="hair_blk", acc=())
            p = L.character(f"bp_tn{k}", look, (x, y, G0 + 2.3), rnd.uniform(0, 6))
            WT.accessory(p, "caping")
            for f in range(1, n_frames + 1, 8):                                 # membungkuk menanam
                p["body"].rotation_euler.x = .55 + .15 * math.sin(f * .18 + k)
                p["body"].keyframe_insert("rotation_euler", frame=f)
            out.append(p)
    return out


# ================================================================== PROYEK APBD
def excavator(name, loc, rot_z=0.0, n_frames=120, phase=0.0):
    """ekskavator kuning: track, kabin, boom + arm + bucket (arm berayun menggali)."""
    root = _root(name, loc, rot_z)
    mb = W.MB(name + "_b")
    for y in (-1.3, 1.3):
        mb.box(-2.2, y - .45, 0, 2.2, y + .45, .8, "pj_exc2")
    mb.box(-1.8, -1.2, .8, 1.6, 1.2, 1.9, "pj_exc")
    mb.box(-.4, -1.1, 1.9, 1.3, .2, 3.4, "pj_exc")
    mb.box(-.35, -1.12, 2.3, 1.25, -1.1, 3.2, "gr_glass")
    mb.box(-1.9, -1.15, 1.0, -1.2, 1.15, 2.2, "pj_exc2")
    mb.build(parent=root)
    arm = _root(name + "_arm", (1.4, .6, 2.2))
    arm.parent = root
    am = W.MB(name + "_am")
    T.beam(am, (0, 0, 0), (2.8, 0, 2.4), .45, "pj_exc")
    T.beam(am, (2.8, 0, 2.4), (4.6, 0, -.6), .35, "pj_exc")
    am.box(4.2, -.5, -1.4, 5.0, .5, -.5, "pj_exc2")
    am.build(parent=arm)
    for f in range(1, n_frames + 1, 6):
        a = math.sin(f * .09 + phase)
        arm.rotation_euler = (0, .35 * a, 0)
        arm.keyframe_insert("rotation_euler", frame=f)
        root.rotation_euler.z = rot_z + .25 * math.sin(f * .045 + phase)
        root.keyframe_insert("rotation_euler", frame=f)
    return root


def tower_crane(name, loc, h=34.0, n_frames=120, speed=.008):
    """tower crane kuning: mast kisi, jib panjang berputar, counter-weight, kabel + beban balok beton."""
    root = _root(name, loc)
    mb = W.MB(name + "_m")
    for sx in (-.7, .7):
        for sy in (-.7, .7):
            mb.box(sx - .12, sy - .12, 0, sx + .12, sy + .12, h, "pj_crane")
    for k in range(int(h // 2.4)):
        T.beam(mb, (-.7, -.7, k * 2.4), (.7, -.7, k * 2.4 + 2.4), .08, "pj_crane2")
        T.beam(mb, (.7, .7, k * 2.4), (-.7, .7, k * 2.4 + 2.4), .08, "pj_crane2")
    mb.box(-2, -2, -.01, 2, 2, .6, "pj_con2")
    mb.build(parent=root)
    jib = _root(name + "_jib", (0, 0, h))
    jib.parent = root
    jm = W.MB(name + "_j")
    jm.box(-1, -1, 0, 1, 1, 2.2, "pj_crane")
    jm.box(-.9, -.9, 2.2, .9, .9, 3.2, "gr_glass")
    jm.box(-8, -.45, 3.2, 26, .45, 4.0, "pj_crane")
    for x in range(-7, 26, 2):
        T.beam(jm, (x, 0, 4.0), (x + 2, 0, 3.2), .06, "pj_crane2")
    jm.box(-8, -1.2, 1.6, -4.5, 1.2, 3.2, "pj_con2")
    jm.cyl(0, 0, 4.0, 8.0, .35, "pj_crane2", n=6, r_top=.05)
    jm.box(18 - .04, -.04, -10.0, 18 + .04, .04, 3.2, "pj_exc2")
    jm.box(16.6, -.6, -11.4, 19.4, .6, -10.0, "pj_con")
    jm.build(parent=jib)
    for f in (1, n_frames):
        jib.rotation_euler.z = speed * f
        jib.keyframe_insert("rotation_euler", frame=f)
    return root


def proyek(n_frames, people=True, seed=6):
    """proyek gedung APBD: pagar seng + papan proyek, gedung 6 lantai setengah jadi (kolom + pelat + besi menyembul,
    perancah kuning, jaring hijau), tower crane, 2 ekskavator menggali, dump truck, tumpukan pasir, pekerja berhelm."""
    cx, cy = PROYEK_C
    rnd = random.Random(seed)
    mb = W.MB("bp_proyek")
    mb.box(cx - 30, cy - 22, G0 - .01, cx + 30, cy + 26, G0 + .06, "pj_sand")
    for x in range(int(cx - 30), int(cx + 30), 2):                         # pagar seng (depan, terbuka di gerbang)
        if abs(x - cx + 14) < 4:
            continue
        mb.box(x, cy - 22.2, G0, x + 1.9, cy - 22.0, G0 + 2.4, "pj_seng")
    mb.box(cx - 30, cy - 22.2, G0 - .01, cx - 29.8, cy + 26, G0 + 2.4, "pj_seng")
    bx, by = cx + 6, cy + 8                                                 # gedung setengah jadi
    floors = 6
    for fl in range(floors):
        z = G0 + fl * 3.6
        mb.box(bx - 12, by - 8, z + 3.3, bx + 12, by + 8, z + 3.6, "pj_con")
        for i in range(5):
            for j in range(3):
                x, y = bx - 12 + i * 6, by - 8 + j * 8
                top = z + 3.3 if fl < floors - 1 else z + 4.6
                mb.box(x - .35, y - .35, z, x + .35, y + .35, top, "pj_con2")
                if fl == floors - 1:
                    for d in (-.2, .2):
                        mb.box(x + d - .04, y - .04, top, x + d + .04, y + .04, top + 1.4, "pj_rebar")
        if fl < 3:
            mb.box(bx - 12, by - 8.05, z, bx + 12, by - 8.0, z + 3.3, "pj_con")    # dinding bata lantai bawah
    for fl in range(floors):                                               # perancah di muka depan
        z = G0 + fl * 3.6
        mb.box(bx - 12.5, by - 9.6, z + 3.4, bx + 12.5, by - 8.8, z + 3.55, "pj_scaf")
        for x in range(-12, 13, 3):
            mb.box(bx + x - .06, by - 9.6, z, bx + x + .06, by - 9.5, z + 3.6, "pj_scaf")
            mb.box(bx + x - .06, by - 8.9, z, bx + x + .06, by - 8.8, z + 3.6, "pj_scaf")
    mb.box(bx + 12.6, by - 8, G0, bx + 12.7, by + 4, G0 + floors * 3.6, "pj_net")
    for k in range(4):                                                     # tumpukan pasir, batu, besi
        x, y = cx - 22 + k * 6, cy + 18
        mb.cyl(x, y, G0, G0 + 2.2, 2.6, "pj_sand" if k % 2 == 0 else "pj_con2", n=10, r_top=.4)
    for k in range(6):
        mb.box(cx - 24, cy - 14 + k * .3, G0 + k * .12, cx - 14, cy - 13.8 + k * .3, G0 + .1 + k * .12, "pj_rebar")
    pole_x = cx - 14
    mb.box(pole_x - 4.2, cy - 23.0, G0 + 2.6, pole_x + 4.2, cy - 22.8, G0 + 6.6, "hd_white")   # papan proyek
    mb.box(pole_x - 4.0, cy - 22.8, G0, pole_x - 3.8, cy - 22.6, G0 + 6.6, "bl_post")
    mb.box(pole_x + 3.8, cy - 22.8, G0, pole_x + 4.0, cy - 22.6, G0 + 6.6, "bl_post")
    for k in range(8):                                                     # proyek jalan: kerucut + pembatas
        x = 170.0 + k * 4.5
        mb.cyl(x, 9.8, G0, G0 + .9, .3, "pj_cone", n=8, r_top=.05)
        if k % 2 == 0:
            mb.box(x - 1.6, 10.6, G0, x + 1.6, 10.9, G0 + .9, "pj_bar")
    ob = mb.build()
    V.glow(ob, {"pj_scaf": .1, "pj_cone": .3})
    sign = G.img_plane("bp_pj_sign", "proyek_bpt", w=8.0, loc=(pole_x, cy - 23.05, G0 + 2.6), em=.6)
    crane = tower_crane("bp_crane", (bx - 17, by + 2, G0), 40.0, n_frames)
    ex = [excavator("bp_ex0", (cx - 18, cy - 4, G0), .4, n_frames, 0.0),
          excavator("bp_ex1", (cx - 6, cy - 14, G0), 2.6, n_frames, 1.7)]
    dt = A.tronton("bp_dump", "box", livery=False)
    dt.scale = (.6, .6, .6)
    dt.location = (cx - 22, cy - 10, G0)
    dt.rotation_euler.z = .3
    workers = []
    if people:
        for k in range(8):
            x, y = cx - 20 + k * 5, cy - 18 + (k % 3) * 2
            p = A.worker(f"bp_wk{k}", ("buruh", "operator")[k % 2], (x, y, G0), rnd.uniform(0, 6))
            L.walk_to(p, [(x, y), (x + rnd.uniform(-5, 5), y + rnd.uniform(-2, 6)), (x, y)], 1 + rnd.randrange(30),
                      speed=1.0)
            workers.append(p)
    return {"sign": sign, "pole": (pole_x, cy - 23, G0 + 4.6), "building": (bx, by, G0 + 12), "crane": crane,
            "ex": ex, "gate": (cx - 14, cy - 22, G0), "workers": workers}


# ================================================================== KOTA
def cbd_bpt(seed=5):
    rnd = random.Random(seed)
    b = W.MB("bp_cbd")
    keep = [(PENDOPO_C[0] - 27, 10, PENDOPO_C[0] + 27, 60), (IZIN_C[0] - 18, 15, IZIN_C[0] + 18, 42),
            (KONTR_C[0] - 9, KONTR_C[1] - 14, KONTR_C[0] + 22, KONTR_C[1] + 14), (KAS_C[0] - 13, 10, KAS_C[0] + 13, 40)]
    spots = [(x, y) for x in range(-140, 146, 12) for y in (18, 32, 46, 60, 76, 92)]
    spots += [(x, y) for x in list(range(-146, -108, 12)) + list(range(108, 148, 12)) for y in (-16, -30, -44)]
    for (x, y) in spots:
        if _keep(x, y, keep) or any(a0 - 5 < x < a1 + 5 for a0, a1 in Q.AVE) or (x >= 130 and y <= -30):
            continue
        w, d = rnd.uniform(7, 10), rnd.uniform(7, 10)
        h = rnd.uniform(6, 11) if y >= 60 else (rnd.uniform(12, 34) if y > 40 else rnd.uniform(8, 20))
        b.box(x - w / 2, y - d / 2, G0, x + w / 2, y + d / 2, G0 + h,
              rnd.choice(("ct_glass", "ct_glass2", "ct_glass3", "ct_con", "ct_white")))
        b.box(x - w / 2 - .2, y - d / 2 - .2, G0 + h, x + w / 2 + .2, y + d / 2 + .2, G0 + h + .5, "ct_con")
        for z in range(4, int(h) - 2, 4):
            b.box(x - w / 2 - .05, y - d / 2 - .05, G0 + z, x + w / 2 + .05, y - d / 2, G0 + z + .25, "ct_con")
    b.build()


def tax_spots(info):
    """titik asal 'pajak': toko-toko UMKM, gerobak, kantor, rumah (untuk koin pajak yang terbang ke KAS DAERAH)."""
    pts = [(s["cx"], Q.ROW_N - 2.0 if s.get("facing", -1) == -1 else Q.ROW_S + 2.0, G0 + 4.0) for s in info["shops"]]
    pts += [tuple(c["root"].location) for c in info["carts"]]
    return pts


def city_bpt(n_frames, seed=3, people=True):
    Q.X1 = XE
    if GG.AVE_E not in Q.AVE:
        Q.AVE = tuple(Q.AVE) + (GG.AVE_E,)
    Q.KINDS["tepung"] = ("TOKO TEPUNG & SEMBAKO", "q_blue", "q_white")
    Q.ROW_N_KINDS[WT.HERO_IDX] = "kopikenangan"
    Q.kk_outlet = WT.hero_shop
    V.setup_day_light()
    WT.base_plate()
    info = {"pendopo": pendopo(), "izin": perizinan(n_frames, people), "kontr": kontraktor(), "kas": kas_daerah()}
    info["stage"] = campaign_stage(n_frames, people)
    info["shops"] = Q.umkm_street(n_frames, people=people)
    info["hero"] = [s for s in info["shops"] if s.get("kind") == "tepung_hero"][0]
    WT.lesehan_plaza(info["shops"], info["hero"], people)
    WK.ruko_back(info["hero"]["cx"])
    cbd_bpt()
    WT.kampung_s()
    WT.kampung_e()
    info["corner"] = WT.gorengan_corner(info["hero"], n_frames, people)
    info["carts"] = WT.city_carts(n_frames, people)
    info["port"] = I.port(n_frames, people=people)
    info["tugs"] = I.tugboats(n_frames)
    info["pos"] = WT.pos_ronda(n_frames, people)
    info["sawah"] = sawah(n_frames, people)
    info["dpr"] = dpr(n_frames, people)
    info["proyek"] = proyek(n_frames, people)
    info["baliho"] = [baliho(f"bp_bb{k}", (x, y), rz, kd) for k, ((x, y), rz, kd) in enumerate(BALIHO)]
    info["cars"] = Q.dressing(n_frames)
    WT._clear_lamps(info["hero"]["cx"])
    for ob in [o for o in bpy.data.objects if o.name.startswith("q_pm") and o.parent is None]:
        if abs(ob.location.x - info["hero"]["cx"]) < 10 and ob.location.y < -30:
            WK._remove_tree(ob)
    info["ojol"] = WK.ojol_traffic(n_frames, n=24)
    info["crowd"] = WT.crowd(n_frames, people)
    info["tax"] = tax_spots(info)
    WT.set_bg("#1E1611", .8)
    return info


# ================================================================== PANGGUNG
def studio(c=(0, 0, 2.4), s=1.5, plat_r=6.8, theme="money"):
    """panggung tebal non-neon: 'money' (hijau tua + emas + krem), 'power' (navy + emas + merah),
    'red' (marun + krem + emas) — tema kuasa & uang."""
    pal = {"money": ("#2F6B45", "#C9A043", "#F2EBDD", "#1F3A2A", "#D9A63A"),
           "power": ("#1E3266", "#C9A043", "#F2EBDD", "#7A1F28", "#2E4C8C"),
           "red": ("#8C2A2A", "#E3B04A", "#F3E8D6", "#3E1A1A", "#C77A2E")}[theme]
    lp.PAL.update({"ts_b1": pal[0], "ts_b2": pal[1], "ts_b3": pal[2], "ts_b4": pal[3], "ts_rim": pal[4]})
    lp.PAL.update({"ts_rim2": "#2A2018", "ts_plat": "#F4E9D4", "ts_ground": "#16110D"})
    fl = W.MB("ts_floor")
    fl.box(-120, -120, -.21, 120, 120, -.2, "ts_ground")
    fl.cyl(0, 0, -.2, .12, plat_r + .6, "ts_rim2", n=64)
    fl.cyl(0, 0, .12, .2, plat_r + .3, "ts_rim", n=64)
    fl.cyl(0, 0, .2, .26, plat_r, "ts_plat", n=64)
    for k in range(24):
        a = k * math.pi / 12
        x, y = math.cos(a) * (plat_r + .15), math.sin(a) * (plat_r + .15)
        fl.box(x - .1, y - .1, .2, x + .1, y + .1, .215, "ts_rim2")
    flo = fl.build()
    bk = W.MB("ts_back")
    blocks = [(-17, 12, 8.5, 17, "ts_b4"), (-9, 13, 7.0, 22, "ts_b1"), (-2.5, 15, 6.5, 13, "ts_b3"),
              (4.0, 13.5, 7.5, 20, "ts_b2"), (11.5, 12, 8.0, 15, "ts_b1"), (18.5, 13, 7.0, 22, "ts_b4")]
    for (x, y, w, d, k) in [(b[0], b[1], b[2], b[3], b[4]) for b in blocks]:
        L.rbox(bk, x - w / 2, y, -.2, x + w / 2, y + 1.2, d, k, c=1.2)
    bk.disc_y(1.0, 16.4, 9.0, 7.0, .4, "ts_rim", n=48)
    bko = bk.build()
    V.glow(bko, {"ts_b1": .16, "ts_b2": .12, "ts_b3": .12, "ts_b4": .08, "ts_rim": .15})
    WT.set_bg("#1C140E", .55)
    x, y, z = c
    V.area("st_key", (x + 4 * s, y - 9 * s, z + 12 * s), (x, y, z), 5200.0, 9 * s, (1.0, .95, .88))
    V.area("st_fill", (x - 10 * s, y - 6 * s, z + 4 * s), (x, y, z + 1), 1500.0, 10 * s, (1.0, .92, .84))
    V.area("st_rim", (x + 8 * s, y + 6 * s, z + 7 * s), (x, y, z + 1), 1600.0, 6 * s, (1.0, .7, .36))
    V.area("st_back", (x, y + 4, z + 14), (x, y + 14, z + 4), 1800.0, 14, (1.0, .84, .62))
    sun = bpy.data.objects.get("sun")
    if sun:
        sun.data.energy = 0.0
    return {"floor": flo, "back": bko}
