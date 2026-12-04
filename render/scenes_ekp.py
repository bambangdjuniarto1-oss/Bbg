"""Adegan "Bedah Bisnis: Rp400 miliar muter di Bandung tiap Persib main" (EKP).
Rumus 3K: KORBAN/KAIL (Rp400 M tiap laga, kata Deputy CEO) -> KEJUTAN 1 (stadion 24rb x Rp500rb = 12 M, cuma 3%;
nobar kafe & warkop 250rb x 60rb = 15 M; di rumah 3 juta x 20rb = 60 M; yang nyumbang paling gede justru yang nggak
ke stadion; jersey+merch+operasional 13 M; total 100 M) -> KEJUTAN 2 (uang pindah tangan 4x: warkop -> grosir kopi
-> ojol; 100 M jadi 400 M) -> PELAJARAN (denyut nadi Bandung, jadwal main = kalender jualan gratis, promo nobar,
paket jam tanding, menu biru, pakai momennya bukan logonya, rame belum tentu untung, hitung HPP) -> CTA (masuk akal
atau kegedean? follow).
Dunia: kota Bandung diorama paling luas (GBLA hari laga: antrean berliku + PKL + parkir motor; deret kafe selatan),
set siang luar GBLA (PKL + antre), set malam jalan kafe (ILLUME COFFEE + warkop + grosir kopi), interior Illume,
gang perumahan nobar; panggung neon versi TEBAL & redup (tidak silau).

  PSB_TEX=DIR python3 render/scenes_ekp.py -- --scene E01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import math
import os
import random
import sys

import bpy  # noqa: F401

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_gok as SG  # noqa: E402   (helper pelat tebal, slam, stamp, kamera neon)
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_psb as P  # noqa: E402
import world_gta as G  # noqa: E402
import world_laundry as L  # noqa: E402
import world_prk as R  # noqa: E402
import world_vap as V  # noqa: E402
import world_ctd as C  # noqa: E402
import world_bdg as B  # noqa: E402
import world_hpp as HP  # noqa: E402
import world_ojl as OJ  # noqa: E402
import world_ekp as E  # noqa: E402
import scenes_nkh as K  # noqa: E402
import scenes_ojl as SO  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in  # noqa: E402

TIMELINE = [("E01", 0.00), ("E02", 5.05), ("E03", 8.85), ("E04", 13.48), ("E05", 16.40), ("E06", 19.40),
            ("E07", 22.25), ("E08", 24.88), ("E09", 29.05), ("E10", 31.10), ("E11", 33.68), ("E12", 38.08),
            ("E13", 40.38), ("E14", 43.20), ("E15", 47.65), ("E16", 51.62), ("E17", 53.18), ("E18", 56.30),
            ("E19", 59.05), ("E20", 62.20), ("E21", 65.92), ("E22", 68.08), ("E23", 70.75), ("E24", 74.40),
            ("E25", 78.33), ("E26", 81.35)]
END_T = 83.6
CITY = {"E01", "E03", "E04", "E13", "E18", "E24", "E26"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
G0 = E.G0
bs, gold, slam, stamp_in, pulse, vanish, spin, face, fly = (SG.bs, SG.gold, SG.slam, SG.stamp_in, SG.pulse,
                                                           SG.vanish, SG.spin, SG.face, SG.fly)
neon, fill, neon_cam, bar_seg, coin_arc = SG.neon, SG.fill, SG.neon_cam, SG.bar_seg, SO.coin_arc

lp.PAL.update({"money_50": "#2F6BD8", "money_50b": "#1C4AA8", "beat": "#3FC6FF", "beat2": "#FFC21B"})


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def kota(n):
    info = E.city_ekp(n_all(n))
    hide_nexai()                                          # menara NexAI (selatan GBLA) menghalangi kamera stadion
    return info


def blue(name, body, loc, size=.5, rot_z=0.0):
    return bs(name, body, loc, size, "hd_blue", rot_z=rot_z)


def red(name, body, loc, size=.5, rot_z=0.0):
    return bs(name, body, loc, size, "hd_red", rot_z=rot_z)


def green(name, body, loc, size=.5, rot_z=0.0):
    return bs(name, body, loc, size, "hd_green", rot_z=rot_z)


def navy(name, body, loc, size=.5, rot_z=0.0):
    return bs(name, body, loc, size, "hd_navy", rot_z=rot_z)


def cheer_at(parts, f, f_back=None):
    """lengan naik (sorak gol) di frame f — kaki tetap (bisa sedang duduk)."""
    for nm, v in (("armR", (0, -2.7, 0)), ("armL", (0, 2.7, 0))):
        ob = parts[nm]
        ob.keyframe_insert("rotation_euler", frame=max(1, f - 3))
        ob.rotation_euler = v
        ob.keyframe_insert("rotation_euler", frame=f)
        if f_back:
            ob.keyframe_insert("rotation_euler", frame=f_back)


def bounce(parts, f0, f1, amp=.12, period=10):
    b = parts["body"]
    z0 = b.location.z
    for f in range(f0, f1 + 1, 2):
        b.location.z = z0 + amp * abs(math.sin(math.pi * (f - f0) / period))
        b.keyframe_insert("location", frame=f)


def note50(name, loc, s=1.0, rot_z=0.0):
    """uang Rp50.000 (biru) sebagai lembar tebal."""
    mb = W.MB(name)
    L.rbox(mb, -1.0 * s, -.06 * s, -.46 * s, 1.0 * s, .06 * s, .46 * s, "money_50", c=.04 * s)
    mb.box(-.95 * s, -.075 * s, -.1 * s, .95 * s, .075 * s, .1 * s, "money_50b")
    ob = mb.build(loc, rot_z)
    from world_hdh import _text as dtext
    t = dtext(name + "_t", "50.000", (0, -.08 * s, -.22 * s), .34 * s, "hd_white", depth=.02)
    t.parent = ob
    return ob


def arc_to(ob, f0, f1, p1, h=3.0):
    p0 = tuple(ob.location)
    for f in range(f0, f1 + 1):
        u = (f - f0) / max(1, f1 - f0)
        e = u * u * (3 - 2 * u)
        ob.location = (p0[0] + (p1[0] - p0[0]) * e, p0[1] + (p1[1] - p0[1]) * e,
                       p0[2] + (p1[2] - p0[2]) * e + h * math.sin(math.pi * u))
        ob.keyframe_insert("location", frame=f)


def ring(name, loc, r, key_="beat", em=6.0, w=.5):
    ob = V.ring_obj(name, loc, r, w, key_, em)
    return ob


def bars3(prefix, vals, labels, keys, sid, t_list, x0=-2.2, dx=2.2, unit=.06, w=1.3):
    """batang 3D tumbuh dari lantai (skala z). Return objek batang."""
    out = []
    for k, (v, lb, ky, t) in enumerate(zip(vals, labels, keys, t_list)):
        mb = W.MB(f"{prefix}{k}")
        L.rbox(mb, -w / 2, -w / 2, 0, w / 2, w / 2, v * unit, ky, c=.06)
        ob = mb.build((x0 + k * dx, 0, .45))
        V.glow(ob, {ky: .35})
        key(ob, "scale", 1, (1, 1, .001))
        key(ob, "scale", fr(sid, t), (1, 1, .001))
        anim(ob, "scale", fr(sid, t), fr(sid, t) + 10, (1, 1, .001), (1, 1, 1), "out")
        out.append(ob)
    return out


def hide_nexai():
    import bpy
    for o in bpy.data.objects:
        if o.name.startswith(("nexai", "nx_logo")):
            o.hide_render = True


# ================================================================== KAIL
def e01(n, A_):
    """Rp400 miliar muter di Bandung setiap Persib main: dari udara kota diorama raksasa, kamera menukik ke GBLA
    (antrean bobotoh), pelat emas Rp400 MILIAR menghentak di atas stadion, koin beterbangan ke seluruh kota."""
    sid = "E01"
    info = kota(n)
    g = info["gbla"]
    cx, cy = B.GBLA_C
    top = g["top"]
    az = -104
    p1 = gold("p1", "Rp400 MILIAR", (cx - 4, cy - 10, top + 16), 6.0, face(az))
    stamp_in(p1, fr(sid, .05), 1.0, 7)
    p2 = blue("p2", "SETIAP PERSIB MAIN", (cx - 4, cy - 12, top + 8.0), 3.4, face(az))
    pop_in(p2, fr(sid, 3.96), 1.0, 7)
    dests = [(-40, -170, G0 + 4), (-30, 20, G0 + 4), (20, 108, G0 + 30), (-64, 46, G0 + 8), (150, -120, G0 + 4),
             (-150, -60, G0 + 4)]
    for k, d in enumerate(dests):
        coin_arc(f"c{k}", sid, 1.6 + k * .18, 7, (cx, cy, top + 4), d, .07, 2.6, 40.0, k + 3, 26)
    camera(sid, [(0.0, (20, -40, 0), -98, 52, 560), (2.2, (cx - 10, cy - 20, 10), -102, 34, 220),
                 (5.05, (cx - 4, cy - 14, 14), -104, 24, 120)], lens=24)
    A_["GB"] = (g["sign"], (0, 0, 2))


def e02(n, A_):
    """Itu kata Deputy CEO Persib sendiri: foto Adhitia Putra Herawan berbingkai di tengah, foto Graha Persib di
    kiri belakang, kartu logo Persib kanan; pelat DEPUTY CEO PERSIB."""
    sid = "E02"
    neon(rig_c=(0, 0, 2.6), rig_s=1.5)
    gp = P.photo("gp", "ph_graha", 1.9, (-3.0, .9, 2.6), .35, .9)
    pop_in(gp, fr(sid, 5.06), 1.0, 7)
    ad = P.photo("ad", "ph_adhitia", 3.4, (.2, 0, .5), -.05, 1.0)
    slam(ad, fr(sid, 5.62), 5.0, .5, 7, 1.0)
    lg = P.logo_card("lg", "lg_persib", 1.0, (2.68, .3, 2.95), -.3, pad=.16, em=1.0, plate_em=.5)
    pop_in(lg, fr(sid, 7.47), 1.0, 8)
    p1 = gold("p1", "DEPUTY CEO PERSIB", (.2, -.9, 4.55), .46)
    stamp_in(p1, fr(sid, 6.98), 1.0, 6)
    neon_cam(sid, 5.05, 8.85, 2.4, 12.6, (-84, -94))
    A_["AD"] = (ad, (0, 0, 2.0))


# ================================================================== KEJUTAN 1: hitung
def e03(n, A_):
    """GBLA rata-rata keisi 24 ribu orang: plaza GBLA dari atas — antrean bobotoh berliku di pagar pembatas,
    arus bobotoh di trotoar, PKL, parkir motor; pelat 24.000 ORANG."""
    sid = "E03"
    info = kota(n)
    cx, cy = B.GBLA_C
    g = info["gbla"]
    az = -78
    p1 = gold("p1", "24.000 ORANG", (cx + 2, cy - 20, G0 + 13), 3.0, face(az + 8))
    stamp_in(p1, fr(sid, 10.74), 1.0, 7)
    p0 = blue("p0", "RATA-RATA", (cx + 2, cy - 20, G0 + 17.2), 2.0, face(az + 8))
    pop_in(p0, fr(sid, 9.39), 1.0, 7)
    if g.get("fans"):
        P.crowd_jump(g["fans"], fr(sid, 9.0), n_all(n), .12, 14.0)
    camera(sid, [(8.85, (cx - 6, cy - 24, 4), -64, 42, 78), (11.0, (cx - 2, cy - 22, 5), -72, 36, 68),
                 (13.48, (cx + 2, cy - 20, 6), -80, 30, 62)], lens=24)
    A_["Q"] = (p1, (0, 0, 0))


def e04(n, A_):
    """Satu bobotoh bisa habis 500 ribu sekali datang: luar GBLA setinggi mata — PKL (baso, cilok, kopi, seblak),
    lapak jersey, antrean ke gerbang; label harga muncul di atas tiap lapak; pelat Rp500 RIBU."""
    sid = "E04"
    V.setup_day_light()
    go = E.gbla_outer()
    fill("fl", (0, -26, 12), (0, 0, 2), 14000, 26)
    az = -80
    rz = face(az)
    tags = [("TIKET", (2.0, 4.2, 4.0), 13.8, "hd_blue"), ("JERSEY", (-14.8, -1.6, 3.8), 14.05, "hd_navy"),
            ("BASO", (-5.6, -3.2, 3.9), 14.3, "hd_red"), ("KOPI", (6.4, -3.2, 3.9), 14.5, "hd_navy"),
            ("SEBLAK", (10.8, -2.6, 3.9), 14.7, "hd_green")]
    for k, (body, loc, t, col) in enumerate(tags):
        tg = bs(f"t{k}", body, loc, .55, col, rot_z=rz)
        pop_in(tg, fr(sid, t), 1.0, 6)
    p1 = gold("p1", "Rp500 RIBU", (2, -4.0, 8.4), .85, rz)
    stamp_in(p1, fr(sid, 14.79), 1.0, 7)
    p2 = blue("p2", "SEKALI DATANG", (2, -4.0, 7.3), .5, rz)
    pop_in(p2, fr(sid, 15.51), 1.0, 6)
    for k, p in enumerate(go["fans"][:8]):
        if k % 2 == 0:
            cheer_at(p, fr(sid, 14.0 + k * .1))
    camera(sid, [(13.48, (-3, -2, 3.0), -72, 13, 25), (15.0, (0, -2, 3.4), -80, 14, 25),
                 (16.40, (3, -2, 3.8), -88, 15, 25)], lens=24)
    A_["P1"] = (p1, (0, 0, .8))


def e05(n, A_):
    """Totalnya 12 miliar. Cuma 3%: pelat hitungan 24 RIBU x Rp500 RIBU, tumpukan uang -> 12 M; pai 3D kecil:
    irisan merah 3% dari Rp400 M menyembul; pelat CUMA 3%."""
    sid = "E05"
    neon(rig_c=(0, 0, 2.6), rig_s=1.5)
    m1 = blue("m1", "24 RIBU x Rp500 RIBU", (0, -.6, 5.0), .37)
    pop_in(m1, fr(sid, 16.46), 1.0, 6)
    V.disc_ped("pdL", 1.05, "hd_gold", (-1.25, 0, 0), em=1.6, h=.45)
    segs = SG.money_bar("mb", -1.25, 5, .36, .45, 1.3)
    for k, s in enumerate(segs):
        pop_in(s, fr(sid, 16.6) + 2 * k, 1.0, 5)
    p1 = gold("p1", "Rp12 M", (-1.25, -.9, 3.1), .46)
    stamp_in(p1, fr(sid, 17.24), 1.0, 6)
    pie = V.pie("pie", [("hd_red", 3), ("hd_blue", 97)], 1.15, .4, (1.45, .3, 1.6), 72, .8)
    for k, ob in enumerate(pie):
        ob.rotation_euler.x = math.pi / 2
        pop_in(ob, fr(sid, 17.8), 1.0, 8)
    sl = pie[0]
    mx, my = sl["mid"]
    anim(sl, "location", fr(sid, 18.6), fr(sid, 18.6) + 6, tuple(sl.location),
         (sl.location.x + mx * .7, sl.location.y - .4, sl.location.z + my * .7), "back")
    p2 = red("p2", "CUMA 3%", (1.4, -1.0, 3.75), .42)
    stamp_in(p2, fr(sid, 18.65), 1.0, 6)
    neon_cam(sid, 16.40, 19.40, 2.5, 11.0, (-95, -86))
    A_["PIE"] = (pie[0], (0, 0, 0))


def e06(n, A_):
    """Nobar di kafe sama warkop, anggap 250 ribu orang: jalan malam — ILLUME COFFEE (papan menyala, teras penuh
    bobotoh, TV di balik kaca) lalu kamera bergeser ke warkop nobar di sebelahnya; pelat 250 RIBU ORANG."""
    sid = "E06"
    cs = E.cafe_street(n_frames=n_all(n))
    az = -96
    rz = face(az)
    p1 = blue("p1", "NOBAR DI KAFE", (3.0, -3.0, 10.6), .62, rz)
    pop_in(p1, fr(sid, 20.05), 1.0, 7)
    p2 = blue("p2", "& WARKOP", (12.8, -5.0, 6.4), .7, rz)
    pop_in(p2, fr(sid, 20.39), 1.0, 7)
    p3 = gold("p3", "250 RIBU ORANG", (11.8, -2.5, 9.2), .74, rz)
    stamp_in(p3, fr(sid, 21.07), 1.0, 7)
    for k, p in enumerate(cs["wk"]["people"][:6]):
        if k % 2 == 0:
            cheer_at(p, fr(sid, 21.3 + k * .05))
    camera(sid, [(19.40, (0, -2, 4.8), -102, 10, 22), (20.8, (6, -3, 4.6), -94, 10, 23),
                 (22.25, (12, -3, 4.2), -84, 9, 22)], lens=24)
    A_["IL"] = (cs["il"]["root"], (0, -.6, 5.4))


def e07(n, A_):
    """masing-masing 60 ribu, 15 miliar: interior Illume — layar nobar besar, bobotoh duduk di meja kayu, lampu
    sangkar & kipas plafon; GOL: semua bersorak; pelat x Rp60 RIBU lalu = Rp15 M."""
    sid = "E07"
    ii = E.illume_interior(n_frames=n_all(n))
    az = -58
    rz = face(az)
    p1 = blue("p1", "x Rp60 RIBU", (-1.9, -3.0, 4.7), .52, rz)
    pop_in(p1, fr(sid, 22.78), 1.0, 6)
    p2 = gold("p2", "= Rp15 M", (-1.9, -3.0, 5.85), .7, rz)
    stamp_in(p2, fr(sid, 23.80), 1.0, 6)
    for k, p in enumerate(ii["people"]):
        if k % 3 != 2:
            cheer_at(p, fr(sid, 23.7 + (k % 5) * .04))
    camera(sid, [(22.25, (-2, -1, 2.4), -50, 20, 17.0), (23.6, (-2.5, -1, 2.6), -56, 22, 16.0),
                 (24.88, (-3, -1, 2.8), -62, 24, 15.2)], lens=24)
    A_["SCR"] = (ii["screen"], (0, 0, 2.0))


def e08(n, A_):
    """Yang nonton di rumah, anggap 3 juta orang jajan 20 ribu: ruang tamu terbuka — keluarga di sofa depan TV,
    camilan & kopi di meja; kamera naik ke gang perumahan: layar tancap, warga di kursi plastik & tikar, lampu
    untai; pelat 3 JUTA ORANG + JAJAN Rp20 RIBU."""
    sid = "E08"
    gn = E.gang_nobar()
    rx, ry, _ = gn["living"]
    p0 = blue("p0", "NONTON DI RUMAH", (rx + .8, ry - .4, 5.0), .43, face(98))
    pop_in(p0, fr(sid, 25.07), 1.0, 7)
    p1 = gold("p1", "3 JUTA ORANG", (6.5, 0, 9.0), .9, face(180))
    stamp_in(p1, fr(sid, 26.58), 1.0, 7)
    p2 = blue("p2", "JAJAN Rp20 RIBU", (6.5, 0, 7.85), .62, face(180))
    pop_in(p2, fr(sid, 27.63), 1.0, 7)
    for k, p in enumerate(gn["people"][:20]):
        if k % 3 == 0:
            cheer_at(p, fr(sid, 28.3 + (k % 4) * .05))
    camera(sid, [(24.88, (rx, ry - 1.8, 1.4), 90, 30, 10.0), (26.2, (rx + 2, ry + 1, 2.0), 112, 36, 15.0),
                 (27.6, (2, 0, 2.6), 176, 32, 21.0), (29.05, (5, 0, 2.8), 181, 26, 21.0)], lens=24)
    A_["P1"] = (p1, (0, 0, .4))


def e09(n, A_):
    """60 miliar: 3 JUTA x Rp20 RIBU; tumpukan uang tinggi menumbuk cakram emas; pelat Rp60 M."""
    sid = "E09"
    neon(rig_c=(0, 0, 3.0), rig_s=1.6)
    m1 = blue("m1", "3 JUTA x Rp20 RIBU", (0, -.6, 6.55), .42)
    pop_in(m1, fr(sid, 29.08), 1.0, 6)
    V.disc_ped("pd", 1.4, "hd_gold", (0, 0, 0), em=1.6, h=.45)
    for j, x in enumerate((-.85, .85)):
        segs = SG.money_bar(f"mb{j}", x, 10, .36, .45, 1.4)
        for k, s in enumerate(segs):
            pop_in(s, fr(sid, 29.11) + k + j * 2, 1.0, 4)
    p1 = gold("p1", "Rp60 M", (0, -1.1, 4.7), .8)
    stamp_in(p1, fr(sid, 29.69), 1.0, 6)
    neon_cam(sid, 29.05, 31.10, 3.1, 12.0, (-96, -88))
    A_["P1"] = (p1, (0, 0, .6))


def e10(n, A_):
    """Yang nyumbang paling gede justru yang nggak ke stadion: tiga batang tumbuh — STADION 12, KAFE 15, RUMAH 60;
    mahkota emas di batang RUMAH; pelat PALING GEDE + NGGAK KE STADION."""
    sid = "E10"
    neon(rig_c=(0, 0, 2.8), rig_s=1.6)
    for k, (x, col) in enumerate(((-2.2, "hd_navy"), (0, "hd_navy"), (2.2, "hd_gold"))):
        V.disc_ped(f"pd{k}", .9, col, (x, 0, 0), em=1.4, h=.45)
    bs_ = bars3("br", (12, 15, 60), ("STADION", "KAFE", "RUMAH"), ("hd_blue", "hd_blue", "hd_gold"), sid,
                (31.2, 31.35, 31.5), unit=.075)
    for k, (lb, x) in enumerate((("STADION", -2.2), ("NOBAR", 0), ("RUMAH", 2.2))):
        t = blue(f"l{k}", lb, (x, -1.05, .2), .3)
        pop_in(t, fr(sid, 31.2 + k * .15), 1.0, 5)
    for k, (v, x) in enumerate(((12, -2.2), (15, 0), (60, 2.2))):
        t = (gold if v == 60 else blue)(f"v{k}", f"{v} M", (x, -.8, .45 + v * .075 + .4), .42 if v == 60 else .36)
        pop_in(t, fr(sid, 31.55 + k * .12), 1.0, 5)
    cr = V.crown("cr", (2.2, 0, .45 + 60 * .075 + 1.25), .5, "n_gold", 2.0)
    pop_in(cr, fr(sid, 31.77), 1.0, 7)
    p1 = gold("p1", "PALING GEDE", (-1.2, -.9, 4.4), .5)
    stamp_in(p1, fr(sid, 31.77), 1.0, 6)
    p2 = red("p2", "NGGAK KE STADION", (-1.2, -.9, 3.3), .36)
    stamp_in(p2, fr(sid, 32.52), 1.0, 6)
    neon_cam(sid, 31.10, 33.68, 3.0, 14.2, (-86, -95))
    A_["CR"] = (cr, (0, 0, .4))


def e11(n, A_):
    """Tambah jersey, merchandise, sama operasional 13 miliar: jersey biru, syal & topi, roda gigi operasional
    muncul bergantian di tiga cakram; pelat +Rp13 M."""
    sid = "E11"
    neon(rig_c=(0, 0, 2.6), rig_s=1.6)
    for k, x in enumerate((-2.1, 0, 2.1)):
        V.disc_ped(f"pd{k}", .9, "hd_blue", (x, 0, 0), em=1.4, h=.4)
    js = B.jersey("js", (-2.0, .1, .4), .68, "bb_blue", "bb_white")["root"]
    pop_in(js, fr(sid, 34.08), 1.0, 8)
    anim(js, "rotation_euler", fr(sid, 34.3), n_all(n), (0, 0, .35), (0, 0, -.35), "inout")
    ms = W.MB("ms")
    for k in range(6):                                                    # syal biru-putih + topi
        ms.box(-.9 + k * .3, -.06, 0, -.6 + k * .3, .06, .28, "bb_blue" if k % 2 == 0 else "bb_white")
    ms.sphere(0, 0, .55, .42, "bb_blue", sz=.3)
    ms.box(-.1, -.75, .45, .1, -.35, .5, "bb_navy")
    mo = ms.build((0, 0, .45))
    pop_in(mo, fr(sid, 35.02), 1.6, 8)
    anim(mo, "rotation_euler", fr(sid, 35.2), n_all(n), (0, 0, -.4), (0, 0, .4), "inout")
    gr = P.gear("gr", .75, 12, .3, "hd_gold" if "hd_gold" in lp.PAL else "gear", (2.1, 0, 1.3))
    pop_in(gr, fr(sid, 35.80), 1.0, 8)
    anim(gr, "rotation_euler", fr(sid, 35.8), n_all(n), (0, 0, 0), (0, 2.0, 0), "linear")
    for k, (lb, x, t) in enumerate((("JERSEY", -2.1, 34.08), ("MERCH", 0, 35.02), ("OPERASIONAL", 2.1, 35.80))):
        tl = blue(f"l{k}", lb, (x, -1.05, .2), .28)
        pop_in(tl, fr(sid, t), 1.0, 5)
    p1 = gold("p1", "+Rp13 M", (0, -1.0, 4.4), .62)
    stamp_in(p1, fr(sid, 36.36), 1.0, 6)
    neon_cam(sid, 33.68, 38.08, 2.4, 13.4, (-94, -86))
    A_["P1"] = (p1, (0, 0, .5))


def e12(n, A_):
    """Totalnya 100 miliar: empat tumpukan (12/15/60/13) meluncur ke tengah dan menyatu jadi tumpukan raksasa;
    pelat emas Rp100 M."""
    sid = "E12"
    neon(rig_c=(0, 0, 3.0), rig_s=1.6)
    V.disc_ped("pd", 1.6, "hd_gold", (0, 0, 0), em=1.6, h=.45)
    xs = (-2.6, -.9, .9, 2.6)
    for j, (x, nn) in enumerate(zip(xs, (3, 4, 9, 3))):
        segs = SG.money_bar(f"mb{j}", x, nn, .34, .45, 1.1)
        for k, s in enumerate(segs):
            fly(s, fr(sid, 38.35) + j * 2, fr(sid, 38.8) + j * 2, (0, 0, .45 + (k + sum((3, 4, 9, 3)[:j])) * .17), None, "inout")
            anim(s, "scale", fr(sid, 38.35) + j * 2, fr(sid, 38.8) + j * 2, (1, 1, 1), (1.6, 1, .5), "inout")
    p1 = gold("p1", "Rp100 M", (0, -1.2, 4.55), .8)
    stamp_in(p1, fr(sid, 38.82), 1.0, 7)
    p0 = blue("p0", "12 + 15 + 60 + 13", (0, -1.0, 6.75), .4)
    pop_in(p0, fr(sid, 38.2), 1.0, 6)
    neon_cam(sid, 38.08, 40.38, 2.8, 13.6, (-88, -94))
    A_["P1"] = (p1, (0, 0, .6))


# ================================================================== KEJUTAN 2: pindah tangan
def e13(n, A_):
    """Biar jadi 400, uangnya harus pindah tangan: kota dari udara — pelat Rp100 M di atas GBLA, tanda tanya ke
    Rp400 M; koin melompat antar-distrik (GBLA -> kafe selatan -> pasar -> perkantoran)."""
    sid = "E13"
    info = kota(n)
    cx, cy = B.GBLA_C
    top = info["gbla"]["top"]
    az = -112
    rz = face(az)
    p1 = gold("p1", "Rp100 M", (cx - 10, cy - 10, top + 20), 15.0, rz)
    pop_in(p1, fr(sid, 40.44), 1.0, 7)
    p2 = blue("p2", "JADI Rp400 M?", (cx - 10, cy - 10, top + 44), 11.5, rz)
    stamp_in(p2, fr(sid, 40.88), 1.0, 7)
    hops = [(cx, cy - 20, G0 + 6), (-40, -168, G0 + 4), (-30, 18, G0 + 4), (20, 100, G0 + 20), (cx, cy - 20, G0 + 6)]
    for k in range(4):
        coin_arc(f"h{k}", sid, 41.9 + k * .32, 6, hops[k], hops[k + 1], .05, 2.4, 30.0, k + 1, 16)
    p3 = blue("p3", "PINDAH TANGAN", (-20, -60, G0 + 30), 10.0, rz)
    stamp_in(p3, fr(sid, 42.25), 1.0, 7)
    camera(sid, [(40.38, (40, -30, 10), -108, 46, 300), (41.8, (30, -40, 10), -112, 50, 340),
                 (43.20, (20, -50, 10), -116, 54, 380)], lens=24)
    A_["P1"] = (p1, (0, 0, 2))


def e14(n, A_):
    """50 ribu kamu di warkop dipakai belanja kopi, terus dipakai bayar ojol: jalan malam — uang Rp50.000 biru
    berpindah: bobotoh di warkop -> pemilik warkop -> toko GROSIR KOPI -> ojol di tepi jalan; lencana 1-2-3."""
    sid = "E14"
    cs = E.cafe_street(people=True, n_frames=n_all(n))
    wx = cs["wk"]["x0"]
    gx = cs["gr"]["x0"]
    oj = OJ.ojol_driver("oj", (-6.0, -8.6, 0), .2)
    om = R.motor("ojm", (-4.4, -8.9, 0), 0.0, "bk_grey", 1.0)
    note = note50("nt", (wx - 1.6, -2.6, 2.2), .8)
    pop_in(note, fr(sid, 43.26), 1.0, 7)
    arc_to(note, fr(sid, 44.42), fr(sid, 45.0), (wx - 1.0, -.6, 2.2), 1.2)
    key(note, "location", fr(sid, 45.3), (wx - 1.0, -.6, 2.2))
    arc_to(note, fr(sid, 45.3), fr(sid, 46.2), (gx, -1.6, 2.4), 4.0)
    key(note, "location", fr(sid, 46.5), (gx, -1.6, 2.4))
    arc_to(note, fr(sid, 46.5), fr(sid, 47.3), (-6.0, -8.2, 2.4), 3.0)
    spin(note, fr(sid, 43.4), n_all(n), 2.5)
    az = -94
    rz = face(az)
    p0 = gold("p0", "Rp50 RIBU", (wx - 1.6, -3.0, 4.8), .8, rz)
    stamp_in(p0, fr(sid, 43.26), 1.0, 6)
    for k, (body, loc, t, col) in enumerate((("1  WARKOP", (wx - 1.0, -2.2, 6.4), 44.71, "hd_blue"),
                                             ("2  GROSIR KOPI", (gx, -2.6, 7.0), 45.84, "hd_blue"),
                                             ("3  OJOL", (-6.0, -9.4, 4.8), 47.29, "hd_green"))):
        tg = bs(f"b{k}", body, loc, .7, col, rot_z=rz)
        stamp_in(tg, fr(sid, t), 1.0, 6)
    camera(sid, [(43.20, (wx - 2, -2, 3.0), -100, 12, 20), (45.0, (wx - 8, -3, 3.4), -96, 14, 26),
                 (46.3, (gx + 2, -3, 3.4), -90, 14, 26), (47.65, (-6, -5, 2.8), -84, 12, 22)], lens=24)
    A_["NT"] = (note, (0, 0, .6))


def e15(n, A_):
    """Kalau tiap rupiah pindah tangan empat kali, 100 miliar jadi 400: empat cakram dalam lingkaran, koin
    berputar melompat cakram ke cakram (x1..x4), pelat Rp100 M di tengah berubah jadi Rp400 M emas raksasa."""
    sid = "E15"
    neon(rig_c=(0, 0, 2.6), rig_s=1.6)
    pts = [(-2.3, .6), (-.8, -.4), (.8, -.4), (2.3, .6)]
    for k, (x, y) in enumerate(pts):
        V.disc_ped(f"pd{k}", .6, "hd_blue", (x, y, 0), em=1.6, h=.35)
        tg = gold(f"x{k}", f"x{k + 1}", (x, y - .5, .9), .36)
        stamp_in(tg, fr(sid, 48.29 + k * .2), 1.0, 5)
        if k < 3:
            coin_arc(f"c{k}", sid, 48.29 + k * .2, 4, (x, y, .6), (pts[k + 1][0], pts[k + 1][1], .6), .04, .5, 1.6, k, 10)
    p1 = navy("p1", "Rp100 M", (0, -.6, 3.2), .6)
    pop_in(p1, fr(sid, 49.59), 1.0, 6)
    vanish(p1, fr(sid, 50.4), 4)
    p2 = gold("p2", "Rp400 M", (0, -.8, 3.0), 1.0)
    stamp_in(p2, fr(sid, 50.52), 1.0, 7)
    p0 = blue("p0", "4x PINDAH TANGAN", (0, -.6, 4.8), .42)
    pop_in(p0, fr(sid, 48.74), 1.0, 6)
    neon_cam(sid, 47.65, 51.62, 2.4, 13.0, (-96, -86))
    A_["P2"] = (p2, (0, 0, .8))


# ================================================================== PELAJARAN
def e16(n, A_):
    """Pelajaran bisnisnya: bohlam emas raksasa (ikon ide) menyala di atas cakram; pelat PELAJARAN BISNIS."""
    sid = "E16"
    neon(rig_c=(0, 0, 2.6), rig_s=1.4)
    V.disc_ped("pd", 1.2, "hd_gold", (0, 0, 0), em=1.4, h=.4)
    bl = W.MB("bl")
    bl.sphere(0, 0, 2.3, .95, "il_sign")
    bl.cyl(0, 0, 1.0, 1.55, .42, "il_chrome", n=14, r_top=.52)
    for k in range(3):
        bl.cyl(0, 0, 1.05 + k * .16, 1.13 + k * .16, .46, "il_steel", n=14)
    bo = bl.build((0, 0, .4))
    V.glow(bo, {"il_sign": .1})
    pop_in(bo, fr(sid, 51.7), 1.0, 8)
    mat = bo.data.materials
    for m in mat:
        if m and m.name.startswith("il_sign"):
            nd = m.node_tree.nodes.get("Principled BSDF")
            if nd and "Emission Strength" in nd.inputs:
                nd.inputs["Emission Strength"].default_value = .1
                nd.inputs["Emission Strength"].keyframe_insert("default_value", frame=fr(sid, 52.0))
                nd.inputs["Emission Strength"].default_value = 4.0
                nd.inputs["Emission Strength"].keyframe_insert("default_value", frame=fr(sid, 52.25))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=32, ring_count=16, location=(0, 0, 2.7))
    lo = bpy.context.active_object                       # bola emisif halus: bohlam "menyala"
    lo.name = "bl_on"
    bpy.ops.object.shade_smooth()
    lo.data.materials.append(lp.mat("n_gold", emission=4.5))
    pop_in(lo, fr(sid, 52.0), 1.0, 5)
    p1 = gold("p1", "PELAJARAN BISNIS", (0, -.9, 4.4), .42)
    stamp_in(p1, fr(sid, 52.16), 1.0, 6)
    neon_cam(sid, 51.62, 53.18, 2.6, 12.0, (-92, -88))
    A_["BL"] = (bo, (0, 0, 3.4))


def e17(n, A_):
    """Pak Adhitia sendiri bilang, Persib bagian dari denyut nadi Bandung: foto Graha Persib di belakang, kartu
    kutipan (parafrase + sumber) menghentak; garis detak jantung biru melintas; pelat DENYUT NADI BANDUNG."""
    sid = "E17"
    neon(rig_c=(0, 0, 2.6), rig_s=1.6)
    gp = P.photo("gp", "ph_graha", 2.6, (-1.6, 1.6, 2.6), .15, .85)
    pop_in(gp, fr(sid, 53.25), 1.0, 8)
    qc = G.img_plane("qc", "quote_adh", w=5.2, loc=(.2, -.2, .5), em=1.0, frame="hd_navy")
    slam(qc, fr(sid, 53.34), 5.0, .5, 7, 1.0)
    ek = W.MB("ek")
    pts = [(-3.2, 0), (-1.2, 0), (-.9, .5), (-.6, -.9), (-.2, 1.5), (.2, -.4), (.5, 0), (3.2, 0)]
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        import world_tahu as T
        T.beam(ek, (x0, -.6, z0), (x1, -.6, z1), .07, "beat")
    eo = ek.build((0, 0, 4.15))
    V.glow(eo, {"beat": 6.0})
    key(eo, "scale", 1, (.001, 1, .001))
    key(eo, "scale", fr(sid, 55.6), (.001, 1, .001))
    anim(eo, "scale", fr(sid, 55.6), fr(sid, 55.6) + 8, (.001, 1, .001), (1, 1, 1), "out")
    p1 = gold("p1", "DENYUT NADI BANDUNG", (-.15, -1.0, 5.0), .36)
    stamp_in(p1, fr(sid, 55.96), 1.0, 6)
    neon_cam(sid, 53.18, 56.30, 2.8, 12.6, (-86, -94))
    A_["QC"] = (qc, (0, 0, 2.6))


def e18(n, A_):
    """yang ikut dorong ekonomi kreatif: kota dari udara — gelombang detak biru-emas memancar dari GBLA ke seluruh
    distrik; pelat EKONOMI KREATIF."""
    sid = "E18"
    info = kota(n)
    cx, cy = B.GBLA_C
    for k in range(4):
        rg = ring(f"rg{k}", (cx, cy, G0 + 1.0), 6.0, "beat" if k % 2 == 0 else "beat2", 2.6, .22)
        f0 = fr(sid, 56.4 + k * .55)
        key(rg, "scale", 1, (.001,) * 3)
        key(rg, "scale", f0, (.2, .2, 1))
        anim(rg, "scale", f0, f0 + 40, (.2, .2, 1), (32, 32, 1), "out")
        key(rg, "scale", f0 + 41, (.001,) * 3)
    az = -110
    p1 = gold("p1", "EKONOMI KREATIF", (cx - 30, cy - 40, G0 + 40), 12.0, face(az))
    stamp_in(p1, fr(sid, 57.52), 1.0, 7)
    camera(sid, [(56.30, (cx - 40, cy - 60, 0), -104, 46, 300), (57.6, (cx - 50, cy - 70, 0), -110, 48, 330),
                 (59.05, (cx - 60, cy - 80, 0), -116, 50, 360)], lens=24)
    A_["P1"] = (p1, (0, 0, 3))


def e19(n, A_):
    """Jadi jadwal Persib main itu kalender jualan gratis buat kamu: kalender raksasa (hari main ditandai biru +
    bola) menghentak; pelat KALENDER JUALAN + stempel GRATIS emas."""
    sid = "E19"
    neon(rig_c=(0, 0, 2.6), rig_s=1.6)
    cal = G.img_plane("cal", "cal_ekp", h=4.6, loc=(-.4, 0, .45), em=.95, frame="hd_navy")
    slam(cal, fr(sid, 59.24), 5.0, .45, 7, 1.0)
    p1 = blue("p1", "KALENDER JUALAN", (-.3, -.8, 5.55), .44)
    stamp_in(p1, fr(sid, 60.10), 1.0, 6)
    p2 = gold("p2", "GRATIS", (1.15, -1.0, 1.4), .5, .2)
    stamp_in(p2, fr(sid, 60.86), 1.0, 6)
    neon_cam(sid, 59.05, 62.20, 2.6, 13.0, (-94, -86))
    A_["CAL"] = (cal, (0, 0, 2.4))


def e20(n, A_):
    """Bikin promo nobar, paket jam tanding, menu warna biru: meja bar Illume — papan kapur MATCHDAY, gelas biru
    muncul berjajar; pelat PROMO NOBAR / PAKET JAM TANDING / MENU BIRU."""
    sid = "E20"
    ii = E.illume_interior(n_frames=n_all(n))
    az = -78
    rz = face(az)
    for k in range(5):
        cu = W.MB(f"cu{k}")
        cu.cyl(0, 0, 0, .5, .2, "cup_blue", n=12, r_top=.24)
        cu.cyl(0, 0, .5, .56, .24, "cup_w", n=12)
        co = cu.build((3.2 + k * .55, 3.95, 1.7))
        V.glow(co, {"cup_blue": .6})
        pop_in(co, fr(sid, 64.6) + k * 2, 1.0, 6)
    for k, (body, t, col, z) in enumerate((("PROMO NOBAR", 62.49, "hd_gold", 6.4), ("PAKET JAM TANDING", 63.33, "hd_navy", 5.2),
                                           ("MENU BIRU", 64.51, "hd_blue", 4.0))):
        p = bs(f"p{k}", body, (4.4, 1.0, z), .38, "hd_blue", rot_z=rz) if col != "hd_gold" else gold(f"p{k}", body, (4.5, 1.0, z), .52, rz)
        stamp_in(p, fr(sid, t), 1.0, 6)
    camera(sid, [(62.20, (4.4, 4.0, 2.4), -76, 12, 11.0), (64.0, (4.2, 3.6, 2.8), -82, 14, 12.0),
                 (65.92, (3.8, 3.2, 3.0), -88, 15, 12.6)], lens=24)
    A_["MENU"] = (ii["menu"], (0, 0, 2.0))


def e21(n, A_):
    """Pakai momennya, bukan logonya: kiri gelas biru 'matchday' + centang hijau (MOMEN), kanan kartu logo Persib
    dicoret X merah (LOGO); pelat PAKAI MOMENNYA / BUKAN LOGONYA."""
    sid = "E21"
    neon(rig_c=(0, 0, 2.4), rig_s=1.5)
    V.disc_ped("pdL", 1.1, "hd_green", (-1.6, 0, 0), em=1.4, h=.45)
    V.disc_ped("pdR", 1.1, "hd_red", (1.6, 0, 0), em=1.4, h=.45)
    cu = W.MB("cu")
    cu.cyl(0, 0, 0, 1.4, .55, "cup_blue", n=16, r_top=.68)
    cu.cyl(0, 0, 1.4, 1.55, .7, "cup_w", n=16)
    cu.box(-.1, -.72, .5, .1, -.6, 1.2, "bb_white")
    co = cu.build((-1.6, 0, .45))
    V.glow(co, {"cup_blue": .5})
    pop_in(co, fr(sid, 66.0), 1.0, 7)
    ok = L.checkmark("ok", (-1.6, -.6, 2.9), .55)
    pop_in(ok, fr(sid, 66.21), .7, 7)
    lg = P.logo_card("lg", "lg_persib", 1.6, (1.6, 0, .55), 0.0, pad=.16, em=.9, plate_em=.4)
    pop_in(lg, fr(sid, 66.6), 1.0, 7)
    xm = V.xmark("xm", (1.6, -.5, 1.55), .9, "hd_red", 2.5)
    stamp_in(xm, fr(sid, 67.17), 1.0, 6)
    p1 = green("p1", "PAKAI MOMENNYA", (-1.45, -.9, 3.9), .26)
    stamp_in(p1, fr(sid, 66.21), 1.0, 6)
    p2 = red("p2", "BUKAN LOGONYA", (1.45, -.9, 3.9), .26)
    stamp_in(p2, fr(sid, 67.17), 1.0, 6)
    neon_cam(sid, 65.92, 68.08, 2.6, 12.8, (-93, -87))
    A_["LG"] = (lg, (0, 0, 1.0))


def e22(n, A_):
    """Ingat, rame belum tentu untung: kiri kerumunan mini bobotoh di cakram (RAME), kanan batang laba hijau
    menyusut jadi merah kecil (UNTUNG?); pelat RAME + BELUM TENTU UNTUNG."""
    sid = "E22"
    neon(rig_c=(0, 0, 2.4), rig_s=1.5)
    V.disc_ped("pdL", 1.4, "hd_blue", (-1.6, 0, 0), em=1.4, h=.45)
    V.disc_ped("pdR", 1.1, "hd_red", (1.7, 0, 0), em=1.4, h=.45)
    cr = W.MB("cr")
    rnd = random.Random(3)
    for _ in range(60):
        a, r = rnd.uniform(0, 2 * math.pi), 1.25 * math.sqrt(rnd.random())
        C.mini_person(cr, math.cos(a) * r, math.sin(a) * r, 0, .7, rnd.choice(B.FANS), rnd.choice(E.SKINS))
    co = cr.build((-1.6, 0, .45))
    pop_in(co, fr(sid, 68.4), 1.0, 8)
    bmb = W.MB("bar")
    L.rbox(bmb, -.5, -.5, 0, .5, .5, 2.6, "hd_green", c=.06)
    bo = bmb.build((1.7, 0, .45))
    pop_in(bo, fr(sid, 68.6), 1.0, 6)
    anim(bo, "scale", fr(sid, 69.6), fr(sid, 70.1), (1, 1, 1), (1, 1, .18), "inout")
    q = V.qmark("q", (1.7, -.4, 1.9), .5, "hd_gold", .9)
    pop_in(q, fr(sid, 69.94), 1.0, 6)
    p1 = blue("p1", "RAME", (-1.6, -.9, 2.9), .5)
    stamp_in(p1, fr(sid, 69.08), 1.0, 6)
    p2 = red("p2", "BELUM TENTU UNTUNG", (.4, -1.0, 4.3), .4)
    stamp_in(p2, fr(sid, 69.73), 1.0, 6)
    neon_cam(sid, 68.08, 70.75, 2.4, 12.8, (-87, -94))
    A_["BAR"] = (bo, (0, 0, .8))


def e23(n, A_):
    """Hitung dulu HPP-nya. Kalkulatornya ada di link bio: HP layar kalkulator HPP di cakram emas, lencana; pelat
    HITUNG HPP + LINK DI BIO."""
    sid = "E23"
    neon(rig_c=(0, 0, 2.6), rig_s=1.5)
    V.disc_ped("pd", 1.3, "hd_gold", (0, .2, 0), em=1.6, h=.45)
    ph = SO.phone("ph", "scr_sheet", 4.3, (0, .2, .45), 0.0, sid, 70.9, n, .25)
    bd = HP.badge("bd", (1.6, -.4, 4.0), .55)
    pop_in(bd, fr(sid, 71.5), 1.0, 7)
    p0 = blue("p0", "HITUNG HPP", (0, -.9, 5.3), .48)
    stamp_in(p0, fr(sid, 71.22), 1.0, 6)
    lb = gold("lb", "LINK DI BIO", (0, -.9, 1.1), .5)
    stamp_in(lb, fr(sid, 73.31), 1.0, 6)
    neon_cam(sid, 70.75, 74.40, 2.8, 12.4, (-92, -88))
    A_["PH"] = (ph["root"], (0, 0, 3.6))


def e24(n, A_):
    """Empat kali pindah tangan dalam satu laga: kota dari udara — koin melompat 4 kali (GBLA -> PKL -> kafe
    selatan -> perumahan -> kantor) dengan lencana x1..x4; pelat 4x PINDAH TANGAN + SATU LAGA."""
    sid = "E24"
    info = kota(n)
    cx, cy = B.GBLA_C
    az = -100
    rz = face(az)
    hops = [(cx, cy - 22, G0 + 4), (cx - 40, 9, G0 + 3), (-40, -168, G0 + 4), (-80, -210, G0 + 4), (-28, 100, G0 + 14)]
    for k in range(4):
        coin_arc(f"h{k}", sid, 74.6 + k * .45, 7, hops[k], hops[k + 1], .05, 2.6, 30.0, k + 1, 16)
        tg = gold(f"x{k}", f"x{k + 1}", (hops[k + 1][0], hops[k + 1][1], hops[k + 1][2] + 16), 10.0, rz)
        stamp_in(tg, fr(sid, 74.6 + k * .45 + .55), 1.0, 6)
    p1 = blue("p1", "4x PINDAH TANGAN", (0, -60, G0 + 64), 15.0, rz)
    stamp_in(p1, fr(sid, 75.13), 1.0, 7)
    p2 = gold("p2", "SATU LAGA", (0, -60, G0 + 40), 12.5, rz)
    stamp_in(p2, fr(sid, 76.91), 1.0, 7)
    camera(sid, [(74.40, (10, -50, 0), -96, 52, 420), (76.4, (10, -55, 0), -100, 54, 440),
                 (78.33, (10, -60, 0), -104, 56, 460)], lens=24)
    A_["P1"] = (p1, (0, 0, 4))


# ================================================================== CTA
def e25(n, A_):
    """Masuk akal atau kegedean? Tulis di komen: dua tombol MASUK AKAL (hijau) & KEGEDEAN (merah), pelat Rp400 M?
    + TULIS DI KOMEN."""
    sid = "E25"
    neon(rig_c=(0, 0, 2.6), rig_s=1.5)
    q = gold("q", "Rp400 M / LAGA?", (0, -.4, 4.75), .46)
    stamp_in(q, fr(sid, 78.4), 1.0, 6)
    V.disc_ped("pdL", 1.2, "hd_green", (-1.6, 0, 0), em=1.6, h=.5)
    V.disc_ped("pdR", 1.2, "hd_red", (1.6, 0, 0), em=1.6, h=.5)
    b1 = green("b1", "MASUK AKAL", (-1.6, -.9, 1.0), .42)
    b2 = red("b2", "KEGEDEAN", (1.6, -.9, 1.0), .46)
    stamp_in(b1, fr(sid, 78.62), 1.0, 6)
    stamp_in(b2, fr(sid, 79.26), 1.0, 6)
    pulse(b1, fr(sid, 79.0), n_all(n), .05, 18)
    pulse(b2, fr(sid, 79.6), n_all(n), .05, 18)
    cm = navy("cm", "TULIS DI KOMEN", (0, -.6, 3.45), .34)
    pop_in(cm, fr(sid, 80.36), 1.0, 6)
    neon_cam(sid, 78.33, 81.35, 2.6, 12.6, (-96, -88))
    A_["B1"] = (b1, (0, 0, 1.0))


def e26(n, A_):
    """Follow biar nggak ketinggalan, fren: dari deret kafe selatan (Illume menyala) kamera naik mundur jauh
    sampai seluruh kota Bandung + GBLA terlihat."""
    sid = "E26"
    info = kota(n)
    ix, iy, _ = info["south"]["illume"]
    az = 90
    camera(sid, [(81.35, (ix, iy, 4.0), 88, 14, 34), (82.4, (ix + 20, iy + 30, 8.0), 74, 34, 180),
                 (83.6, (0, -40, 4.0), -100, 48, 560)], lens=24)
    an = bpy.data.objects.new("il_anchor", None)
    lp._link(an)
    an.location = (ix, iy, G0 + 4.0)
    A_["IL"] = (an, (0, 0, 0))


SCENES = {f"E{i:02d}": globals()[f"e{i:02d}"] for i in range(1, 27)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
