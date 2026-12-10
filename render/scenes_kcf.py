"""Adegan "Es kopi Rp20.000 vs upah barista seharian" (KCF, isu upah barista kedai kopi berantai).
Rumus 3K: KAIL (es kopi Rp20.000 pagi ini; klaim barista: upah seharian = 5 gelas) -> KEJUTAN 1 (lagi ramai; dari
garasi di Bekasi 2019 jadi 80+ outlet; klaim Rp100.000 / 9 jam = ±Rp11.000/jam; lembur 5 jam Rp20.000 = 1 gelas)
-> KEJUTAN 2 (Rp100.000/hari = standar hidup paling minimal versi Pemprov Jabar; perusahaan minta maaf & membenahi
status kerja + gaji, sejalan aturan tahun depan) -> PELAJARAN (biaya yang nggak dicatat tetap ada: BPJS, lembur,
pesangon = utang yang ditagih — kadang lewat kolom komentar; catat semua biaya termasuk gaji layak; untung beneran vs
kelihatan untung; template Finance Business Tracker di link bio) -> CTA (naik Rp5.000 biar barista digaji layak,
MASIH atau NGGAK? follow).
Dunia: kota diorama METROPOLITAN (world_kcf: outlet es kopi susu generik, Pemprov Jabar, distrik menara timur, deret
kedai kopi, rumah garasi) + set interior bar kopi + panggung TEBAL non-neon (blok warna solid kopi-karamel).
Nama merek hanya teks biasa pada pelat/kartu berita; angka upah selalu ditandai KLAIM.

  PSB_TEX=DIR python3 render/scenes_kcf.py -- --scene K01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import math
import os
import random
import sys

import bpy  # noqa: F401

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_idm as SI  # noqa: E402   (pelat solid, ped, card, bar, grow)
import scenes_gok as SG  # noqa: E402
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_psb as P  # noqa: E402
import world_laundry as L  # noqa: E402
import world_vap as V  # noqa: E402
import world_hpp as HP  # noqa: E402,F401
import world_gta as G  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_kcf as WK  # noqa: E402
import scenes_nkh as K  # noqa: E402
import scenes_ojl as SO  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in  # noqa: E402

TIMELINE = [("K01", 0.00), ("K02", 2.40), ("K03", 7.10), ("K04", 10.32), ("K05", 13.15), ("K06", 15.82),
            ("K07", 21.40), ("K08", 23.42), ("K09", 25.98), ("K10", 28.40), ("K11", 31.10), ("K12", 34.95),
            ("K13", 36.95), ("K14", 39.15), ("K15", 45.15), ("K16", 49.25), ("K17", 54.60), ("K18", 57.18),
            ("K19", 60.50), ("K20", 64.02), ("K21", 67.08), ("K22", 71.78), ("K23", 74.58)]
END_T = 77.4
CITY = {"K01", "K04", "K05", "K11", "K12", "K21", "K23"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
G0 = WK.G0
pulse, vanish, spin, face, slam = SG.pulse, SG.vanish, SG.spin, SG.face, SG.slam
ped, card, grow = SI.ped, SI.card, SI.grow

lp.PAL.update({"kc_pl_esp": "#4A2A1A", "kc_pl_car": "#D9822B", "kc_pl_crm": "#F4E6CC", "pin_r": "#E0262F",
               "pin_w": "#FFFFFF", "kc_bub": "#FFFFFF", "pl_esp2": "#2A170D", "pl_car2": "#9A5617",
               "pl_crm2": "#B9A27C"})
SI.DARK.update({"kc_pl_esp": "pl_esp2", "kc_pl_car": "pl_car2", "kc_pl_crm": "pl_crm2"})


def stamp_in(ob, f, s=1.0, dur=6, peak=1.28):
    key(ob, "scale", 1, (.001,) * 3)
    key(ob, "scale", f - 1, (.001,) * 3)
    key(ob, "scale", f, (peak * s,) * 3)
    anim(ob, "scale", f, f + dur, (peak * s,) * 3, (s, s, s), "in")
    K.AUTO_FRAMES.extend(range(f, f + dur + 1))


# ------------------------------------------------------------------ pelat tebal (warna kopi + warna seri)
CLAMP = [None]          # batas |x| tepi pelat di panggung (None di kota)


def _fit(ob):
    """geser pelat ke dalam bingkai: tepi kiri/kanan pelat tidak melewati CLAMP (lebar tampak panggung)."""
    lim = CLAMP[0]
    if lim is None:
        return ob
    hw = ob["w"] / 2
    x = ob.location.x
    if hw > lim:
        ob.location.x = 0.0
    else:
        ob.location.x = max(-lim + hw, min(lim - hw, x))
    return ob


def sb(name, body, loc, size=.5, fill_="hd_red", rot_z=0.0, txt="hd_white", em=.2, txt_em=.35):
    lim = CLAMP[0]
    if lim is not None:                                   # pelat terlalu lebar untuk bingkai: kecilkan hurufnya
        w = SI.D.text_w(body, size) + .84 * size + .28 * max(size, .35)
        if w > 2 * lim:
            size *= 2 * lim / w
    if fill_ in ("hd_green", "hd_gold"):
        txt, txt_em = "hd_ink", 0.0
    return _fit(SI.sb(name, body, loc, size, fill_, txt, rot_z, em=em, txt_em=txt_em))


def gold(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "hd_gold", rot_z, em=.25)


def red(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "hd_red", rot_z)


def green(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "hd_green", rot_z)


def navy(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "hd_navy", rot_z)


def esp(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "kc_pl_esp", rot_z, "kc_cream", em=.15, txt_em=.3)


def car(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "kc_pl_car", rot_z, "hd_white", em=.2, txt_em=.3)


def crm(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "kc_pl_crm", rot_z, "hd_ink", em=.15, txt_em=0.0)


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def kota(n):
    CLAMP[0] = None
    return WK.city_kcf(n_all(n))


def stage(c=(0, 0, 2.4), s=1.5, lim=2.15):
    CLAMP[0] = lim
    return WK.studio(c, s)


def st_cam(sid, t0, t1, z=2.4, d=12.6, sweep=(-84, -96), el=7):
    camera(sid, [(t0, (0, 0, z), sweep[0], el, d), ((t0 + t1) / 2, (0, 0, z), (sweep[0] + sweep[1]) / 2, el, d - .5),
                 (t1, (0, 0, z), sweep[1], el, d - .8)], lens=24)


def bar_lights():
    CLAMP[0] = 2.3
    sc = bpy.context.scene
    for bg in sc.world.node_tree.nodes:
        if bg.type == "BACKGROUND":
            bg.inputs["Color"].default_value = lp.hex_rgba("#2A1A12")
            bg.inputs["Strength"].default_value = .5
    V.area("bl_key", (3, -12, 9), (0, -1, 1.6), 3800.0, 10.0, (1.0, .92, .82))
    V.area("bl_fill", (-9, -7, 4), (0, 0, 2), 1200.0, 8.0, (1.0, .88, .76))
    V.area("bl_top", (0, -1, 7.5), (0, -1, 0), 1100.0, 9.0, (1.0, .86, .66))
    V.area("bl_rim", (6, 2, 6), (0, -1, 2), 900.0, 6.0, (1.0, .6, .3))
    sun = bpy.data.objects.get("sun")
    if sun:
        sun.data.energy = 0.0


def pin(name, loc, s=1.0):
    mb = W.MB(name)
    mb.cyl(0, 0, 0, 1.25 * s, .03 * s, "pin_r", n=18, r_top=.62 * s)
    mb.sphere(0, 0, 1.45 * s, .7 * s, "pin_r")
    mb.disc_y(0, -.66 * s, 1.5 * s, .26 * s, .06 * s, "pin_w", n=16)
    ob = mb.build(loc)
    V.glow(ob, {"pin_r": .6, "pin_w": .8})
    return ob


def cup(name, s, loc, rot_z=0.0, **kw):
    return WK.iced_coffee(name, s, loc, rot_z, **kw)["root"]


def bubble(name, loc, s=1.0, key_="kc_bub", rot_z=0.0):
    """gelembung komentar 3D (kotak bulat + ekor + tiga titik)."""
    mb = W.MB(name)
    L.rbox(mb, -1.1 * s, -.22 * s, 0, 1.1 * s, .22 * s, 1.2 * s, key_, c=.36 * s)
    mb.prism_y([(-.6 * s, .05 * s), (-.1 * s, .05 * s), (-.75 * s, -.45 * s)], -.18 * s, .18 * s, key_)
    for k in range(3):
        mb.box((-.55 + k * .5) * s, -.27 * s, .5 * s, (-.35 + k * .5) * s, -.21 * s, .7 * s, "hd_ink")
    ob = mb.build(loc)
    ob.rotation_euler.z = rot_z
    V.glow(ob, {key_: .2})
    return ob


def block(name, body, loc, w=2.2, h=.8, key_="kc_pl_esp", txt="kc_cream", size=.36):
    """balok biaya berlabel (BPJS / LEMBUR / PESANGON)."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_b")
    L.rbox(mb, -w / 2, -.55, 0, w / 2, .55, h, key_, c=.12)
    V.glow(mb.build(parent=root), {key_: .15})
    t = WK._text(name + "_t", body, (0, -.6, h / 2 - size * .42), size, txt, .2, depth=.05)
    t.parent = root
    root.location = loc
    return root


def coin_stack(name, loc, n_, r=.55, key_="coin_g"):
    mb = W.MB(name)
    for k in range(n_):
        mb.cyl(0, 0, k * .2, k * .2 + .17, r, key_, n=24)
    ob = mb.build(loc)
    V.glow(ob, {key_: .35})
    return ob


def drop(ob, f, h=6.0, dur=8):
    x, y, z = tuple(ob.location)
    key(ob, "location", 1, (x, y, z + h))
    key(ob, "location", f, (x, y, z + h))
    anim(ob, "location", f, f + dur, (x, y, z + h), (x, y, z), "out")
    key(ob, "scale", 1, (.001,) * 3)
    key(ob, "scale", f - 1, (.001,) * 3)
    key(ob, "scale", f, tuple(ob.scale) if ob.scale.x > .01 else (1, 1, 1))


def bob(ob, f0, f1, amp=.15, period=40):
    z0 = ob.location.z
    for f in range(f0, f1 + 1, 3):
        ob.location.z = z0 + amp * math.sin(2 * math.pi * (f - f0) / period)
        ob.keyframe_insert("location", frame=f)


def hands_spin(clk, f0, f1, turns_h=1.0):
    """jarum jam berputar cepat (waktu berjalan). Jam menghadap -y: putaran pada sumbu y."""
    anim(clk["minute"], "rotation_euler", f0, f1, (0, 0, 0), (0, 2 * math.pi * turns_h * 12, 0), "inout")
    anim(clk["hour"], "rotation_euler", f0, f1, (0, 0, 0), (0, 2 * math.pi * turns_h, 0), "inout")


def wedges(name, clk_loc, r, n_, t0, sid, dt=.09, key_="clk_fill", rot_z=0.0):
    """n_ irisan 30 derajat (jam kerja) muncul satu per satu di muka jam."""
    out = []
    for k in range(n_):
        w = WK.clock_sector(f"{name}{k}", r * .96, k * 30, (k + 1) * 30 - 1.2, key_, y=-.068)
        w.location = clk_loc
        w.rotation_euler.z = rot_z
        pop_in(w, fr(sid, t0 + dt * k), 1.0, 5)
        out.append(w)
    return out


def strike(name, loc, w, rot_z=0.0, key_="hd_red"):
    """coretan merah diagonal tebal di atas pelat harga."""
    mb = W.MB(name)
    mb.prism_y([(-w / 2, -.12), (w / 2, .42), (w / 2, .62), (-w / 2, .08)], -.1, .1, key_)
    ob = mb.build(loc)
    ob.rotation_euler.z = rot_z
    V.glow(ob, {key_: .4})
    return ob


# ================================================================== KAIL
def k01(n, A_):
    """Es kopi 20 ribu yang kamu beli pagi ini: dari udara kota metropolitan pagi, kamera menukik ke OUTLET ES KOPI
    SUSU di Jalan UMKM (antrean, barista, ojol menunggu); gelas es kopi raksasa menghentak di jalan; pelat ES KOPI ->
    Rp20.000 -> PAGI INI."""
    sid = "K01"
    info = kota(n)
    hero = info["hero"]
    cx = hero["cx"]
    az = -104
    rz = face(az)
    px, py = cx + 6.5, -30.5
    c = cup("gc", 5.2, (px, py, G0), .3)
    slam(c, fr(sid, .38), 26.0, G0, 7, 5.2)
    p0 = esp("p0", "ES KOPI", (px - 2.0, py - 1.2, G0 + 12.0), 1.2, rz)
    pop_in(p0, fr(sid, .1), 1.0, 6)
    p1 = gold("p1", "Rp20.000", (px - 2.0, py - 1.2, G0 + 8.9), 1.7, rz)
    stamp_in(p1, fr(sid, .7), 1.0, 6)
    p2 = car("p2", "PAGI INI", (px - 4.8, py - 1.8, G0 + 6.3), .85, rz)
    pop_in(p2, fr(sid, 1.83), 1.0, 6)
    camera(sid, [(0.0, (70, -20, 0), -100, 56, 520), (1.05, (cx + 2, -26, 6), -106, 32, 110),
                 (1.9, (px - 2, py + 3, 7.0), -100, 16, 32), (2.4, (px - 2, py + 3, 7.4), -98, 13, 28)], lens=24)
    A_["CUP"] = (c, (0, 0, 4))


def k02(n, A_):
    """Menurut klaim beberapa baristanya, upah mereka seharian cuma seharga lima gelas: barista berdiri di cakram;
    lima gelas es kopi muncul berderet satu per satu; pelat KLAIM BARISTA, UPAH SEHARIAN, = 5 GELAS."""
    sid = "K02"
    stage()
    ped("pdB", 1.0, "kc_pl_esp", (-2.3, .2, 0))
    b = WK.barista("br", 0, (-2.3, .2, .45), .15, s=1.2)
    pop_in(b["body"], fr(sid, 2.5), 1.2, 7)
    L.pose(b, "shrug")
    ped("pdC", 1.85, "kc_pl_car", (.95, .1, 0), h=.4)
    cs = []
    for k in range(5):
        x = -.35 + k * .66
        c = cup(f"c{k}", .78, (x, -.1 + (k % 2) * .35, .4), -.2 + .1 * k)
        pop_in(c, fr(sid, 6.18 + .09 * k), .78, 6)
        cs.append(c)
    p0 = navy("p0", "KLAIM BARISTA", (-1.25, -1.1, 5.45), .36)
    pop_in(p0, fr(sid, 2.96), 1.0, 6)
    p1 = esp("p1", "UPAH SEHARIAN", (.3, -1.1, 4.55), .46)
    pop_in(p1, fr(sid, 4.44), 1.0, 6)
    p2 = gold("p2", "= 5 GELAS", (.95, -1.3, 3.5), .62)
    stamp_in(p2, fr(sid, 6.18), 1.0, 6)
    st_cam(sid, 2.40, 7.10, 2.3, 12.4, (-85, -94))
    A_["BR"] = (b["body"], (0, 0, 2.4))


def k03(n, A_):
    """Ini lagi ramai soal Kopi Calf: HP raksasa berisi linimasa keluhan barista bergulir; kartu berita; gelembung
    komentar beterbangan; pelat LAGI RAMAI + KOPI CALF (nama sebagai teks biasa)."""
    sid = "K03"
    stage()
    ph = SO.phone("ph", "scr_feed", 4.6, (-1.25, .4, .3), .14, sid, 7.15, n, .55, 7.8)
    nw = card("nw", "nw_viral", 1.35, (1.85, .9, 2.4), -.12, .95, sid, 7.9)
    for k in range(5):
        bb = bubble(f"bb{k}", (2.6 - (k % 2) * 4.9 + random.Random(k).uniform(-.3, .3), .2, 1.0 + k * .75), .38 + .04 * k,
                    rot_z=-.1 if k % 2 else .1)
        pop_in(bb, fr(sid, 7.6 + .32 * k), .38 + .04 * k, 6)
        bob(bb, fr(sid, 7.6 + .32 * k) + 6, n_all(n), .1, 36 + 6 * k)
    p1 = red("p1", "LAGI RAMAI", (.4, -1.2, 5.5), .52)
    stamp_in(p1, fr(sid, 8.12), 1.0, 6)
    p2 = esp("p2", "KOPI CALF", (.9, -1.4, 4.4), .66)
    stamp_in(p2, fr(sid, 9.65), 1.0, 6)
    st_cam(sid, 7.10, 10.32, 2.6, 12.8, (-95, -86))
    A_["PH"] = (ph["root"], (0, 0, 3.5))


def k04(n, A_):
    """Mulai dari garasi di Bekasi tahun 2019: kampung timur — rumah tapak dengan GARASI terbuka, meja kopi + gerobak,
    satu orang meracik; kalender 2019; pelat GARASI · BEKASI + 2019."""
    sid = "K04"
    info = kota(n)
    gr = info["garage"]
    fx, fy, fz = gr["front"]
    az = -98
    rz = face(az)
    p1 = esp("p1", "DARI GARASI", (fx + .6, fy - 3.0, G0 + 7.6), .95, rz)
    pop_in(p1, fr(sid, 10.9), 1.0, 6)
    p2 = car("p2", "BEKASI", (fx + 2.5, fy - 3.2, G0 + 6.15), .62, rz)
    pop_in(p2, fr(sid, 11.45), 1.0, 6)
    p3 = gold("p3", "2019", (fx - 2.2, fy - 3.4, G0 + 5.85), 1.0, rz)
    stamp_in(p3, fr(sid, 11.99), 1.0, 6)
    c = cup("gc", 1.6, (fx + 3.6, fy - 3.0, G0), .2)
    pop_in(c, fr(sid, 10.6), 1.6, 7)
    camera(sid, [(10.32, (fx, fy, 6.0), -84, 44, 70), (11.6, (fx, fy - 1, 4.2), -94, 24, 26),
                 (13.15, (fx + .4, fy - 1.4, 4.4), -100, 18, 21)], lens=24)
    A_["GR"] = (gr["root"], (0, 0, 2))


def k05(n, A_):
    """sekarang outletnya sudah lebih dari 80: kamera naik tinggi di atas kota metropolitan; penanda merah bermunculan
    di atas tiap kedai kopi (deret timur, Jalan UMKM, seluruh kota); pelat SEKARANG + 80+ OUTLET."""
    sid = "K05"
    info = kota(n)
    rnd = random.Random(8)
    pts = list(info["outlet_pts"])
    for k in range(26):                                      # titik outlet lain di seluruh kota (ilustrasi sebaran)
        x = rnd.uniform(-140, 250)
        y = rnd.choice((-58.5 - 3.5, 1.0 - 6.2, 8.5, -29.5, -60.0 + 5.0))
        pts.append((x, y, G0 + 4))
    pts.sort(key=lambda p: p[0])
    az = -96
    for k, (x, y, z) in enumerate(pts):
        p = pin(f"pin{k}", (x, y, max(G0, z) + 12.0), 8.0)
        p.rotation_euler.z = face(az)
        pop_in(p, fr(sid, 13.3 + .055 * k), 1.0, 6)
    p0 = navy("p0", "SEKARANG", (58, -30, G0 + 118.0), 13.0, face(az))
    pop_in(p0, fr(sid, 13.22), 1.0, 6)
    p1 = gold("p1", "80+ OUTLET", (58, -30, G0 + 80.0), 21.0, face(az))
    stamp_in(p1, fr(sid, 14.93), 1.0, 6)
    camera(sid, [(13.15, (info["hero"]["cx"] + 10, -24, 6), -100, 30, 80), (14.4, (55, -4, 30), -98, 46, 320),
                 (15.82, (58, 0, 36), -96, 48, 350)], lens=24)
    A_["P1"] = (p1, (0, 0, 0))


def k06(n, A_):
    """Akun pekerjanya mengklaim, upahnya 100 ribu untuk 9 jam kerja: HP akun pekerja (kiri), uang Rp100.000 ilustrasi
    melayang; jam dinding besar (kanan) mengisi 9 jam; pelat AKUN PEKERJA + KLAIM + Rp100.000 + 9 JAM KERJA."""
    sid = "K06"
    stage()
    ph = SO.phone("ph", "scr_feed", 3.4, (-2.55, .6, .3), .2, sid, 15.9, n, .7, 16.6)
    nt = WK.banknote("nt", "note_100", 2.6, (-.6, -.4, 2.0), (0, .12, -.08))
    pop_in(nt, fr(sid, 19.16), 1.0, 7)
    bob(nt, fr(sid, 19.16) + 7, n_all(n), .1, 40)
    clk = WK.clock3d("clk", (2.05, .6, 2.05), 1.25, -.12)
    pop_in(clk["root"], fr(sid, 19.9), 1.0, 7)
    wedges("wd", (2.05, .6, 2.05), 1.25, 9, 20.33, sid, .055, rot_z=-.12)
    hands_spin(clk, fr(sid, 20.33), fr(sid, 21.3), .75)
    p0 = navy("p0", "AKUN PEKERJA", (-1.1, -1.2, 5.55), .4)
    pop_in(p0, fr(sid, 15.9), 1.0, 6)
    p1 = red("p1", "KLAIM", (1.55, -1.25, 5.55), .4)
    stamp_in(p1, fr(sid, 17.59), 1.0, 6)
    p2 = gold("p2", "Rp100.000", (-.75, -1.3, 4.4), .6)
    stamp_in(p2, fr(sid, 19.16), 1.0, 6)
    p3 = esp("p3", "9 JAM KERJA", (1.85, -1.3, 3.55), .44)
    pop_in(p3, fr(sid, 20.31), 1.0, 6)
    st_cam(sid, 15.82, 21.40, 2.6, 12.9, (-84, -95))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


def k07(n, A_):
    """Sekitar 11 ribu per jam: jam besar di tengah dengan 9 irisan; koin jatuh satu per satu ke deret 9 tumpukan
    kecil di depan; pelat ±Rp11.000 / JAM menghentak."""
    sid = "K07"
    stage()
    ped("pd", 1.6, "kc_pl_esp", (0, .5, 0))
    clk = WK.clock3d("clk", (0, .6, 2.45), 1.5)
    for k in range(9):
        w = WK.clock_sector(f"wd{k}", 1.44, k * 30, (k + 1) * 30 - 1.2, "clk_fill", y=-.068)
        w.location = (0, .6, 2.45)
    hands_spin(clk, 1, n_all(n), .4)
    for k in range(9):
        x = -2.4 + k * .6
        cs = coin_stack(f"cs{k}", (x, -1.0, .26), 2, .24)
        drop(cs, fr(sid, 21.5 + .1 * k), 4.0, 7)
    p0 = navy("p0", "SEKITAR", (-.9, -1.3, 5.75), .36)
    pop_in(p0, fr(sid, 21.47), 1.0, 6)
    p1 = gold("p1", "Rp11.000 / JAM", (0, -1.4, 4.65), .58)
    stamp_in(p1, fr(sid, 21.88), 1.0, 6)
    camera(sid, [(21.40, (0, 0, 2.6), -94, 8, 12.2), (23.42, (0, 0, 2.6), -87, 8, 11.4)], lens=24)
    A_["CLK"] = (clk["root"], (0, 0, 0))


def k08(n, A_):
    """Lembur sampai 5 jam, dibayar 20 ribu: interior bar kopi — tiga barista sibuk, ojol menunggu di meja ambil
    pesanan; jam dinding berputar cepat (lembur); kartu berita; pelat LEMBUR 5 JAM + DIBAYAR Rp20.000 (KLAIM)."""
    sid = "K08"
    bar_lights()
    bs = WK.bar_set("bs")
    clk = bs["clock"]
    hands_spin(clk, fr(sid, 23.5), fr(sid, 25.9), 5 / 12)
    for k, b in enumerate(bs["baristas"][:2]):
        for f in range(1, n_all(n) + 1, 8):
            b["armR"].rotation_euler.x = -1.2 - .35 * math.sin(f * .5 + k)
            b["armR"].keyframe_insert("rotation_euler", frame=f)
    p1 = esp("p1", "LEMBUR 5 JAM", (-1.6, -2.6, 5.15), .5)
    stamp_in(p1, fr(sid, 24.18), 1.0, 6)
    p2 = gold("p2", "DIBAYAR Rp20.000", (.4, -2.8, 4.1), .48)
    stamp_in(p2, fr(sid, 25.18), 1.0, 6)
    p3 = red("p3", "KLAIM", (1.9, -2.9, 6.05), .34)
    pop_in(p3, fr(sid, 23.6), 1.0, 6)
    nw = card("nw", "nw_lembur", 1.25, (4.6, -1.0, 2.55), -.18, .95, sid, 24.4)
    camera(sid, [(23.42, (-.4, -1.4, 2.6), -98, 9, 12.0), (25.98, (-.2, -1.6, 2.6), -89, 8, 11.0)], lens=24)
    A_["CLK"] = (clk["root"], (0, 0, 0))


def k09(n, A_):
    """Seharga 1 gelas: uang Rp20.000 ilustrasi di kiri, SATU gelas es kopi raksasa menghentak di cakram kanan;
    pelat = 1 GELAS."""
    sid = "K09"
    stage()
    ped("pd", 1.25, "kc_pl_car", (1.15, .2, 0))
    c = cup("gc", 2.5, (1.15, .1, .45), -.2)
    slam(c, fr(sid, 26.62), 9.0, .45, 7, 2.5)
    nt = WK.banknote("nt", "note_20", 2.3, (-1.65, -.3, 2.05), (0, -.1, .14))
    pop_in(nt, fr(sid, 26.05), 1.0, 7)
    bob(nt, fr(sid, 26.05) + 7, n_all(n), .1, 40)
    p0 = navy("p0", "UPAH LEMBUR", (-1.55, -1.1, 3.6), .32)
    pop_in(p0, fr(sid, 26.05), 1.0, 6)
    p1 = gold("p1", "= 1 GELAS", (.6, -1.35, 5.05), .7)
    stamp_in(p1, fr(sid, 26.62), 1.0, 6)
    camera(sid, [(25.98, (0, 0, 2.5), -93, 8, 12.0), (28.40, (0, 0, 2.5), -86, 8, 11.2)], lens=24)
    A_["C"] = (c, (0, 0, 2.5))


def k10(n, A_):
    """Angka 100 ribu sehari itu, persis yang dipakai...: uang Rp100.000 raksasa berputar pelan di cakram; pelat
    Rp100.000 / HARI + PERSIS SAMA."""
    sid = "K10"
    stage()
    ped("pd", 1.7, "kc_pl_esp", (0, .3, 0))
    nt = WK.banknote("nt", "note_100", 3.8, (0, .1, 2.1), (0, 0, 0))
    pop_in(nt, fr(sid, 28.5), 1.0, 8)
    anim(nt, "rotation_euler", fr(sid, 28.5), n_all(n) + fr(sid, 28.4), (0, 0, -.35), (0, 0, .35), "inout")
    p1 = gold("p1", "Rp100.000 / HARI", (0, -1.3, 4.75), .58)
    stamp_in(p1, fr(sid, 28.92), 1.0, 6)
    p2 = red("p2", "PERSIS SAMA", (.4, -1.4, 3.7), .44)
    stamp_in(p2, fr(sid, 30.59), 1.0, 6)
    camera(sid, [(28.40, (0, 0, 2.6), -86, 9, 12.4), (31.10, (0, 0, 2.6), -94, 8, 11.6)], lens=24)
    A_["NT"] = (nt, (0, 0, 0))


def k11(n, A_):
    """dipakai Pemprov Jawa Barat sebagai standar hidup paling minimal: plaza GEDUNG PEMPROV JAWA BARAT (papan nama
    teks), bendera; kartu berita; pelat PEMPROV JABAR + STANDAR HIDUP PALING MINIMAL + Rp100.000/HARI."""
    sid = "K11"
    info = kota(n)
    fx, fy, fz = info["pv"]["face"]
    az = -98
    rz = face(az)
    px, py = fx, fy - 12
    p0 = navy("p0", "PEMPROV JABAR", (px, py, G0 + 37.5), 1.3, rz)
    pop_in(p0, fr(sid, 31.65), 1.0, 6)
    p1 = esp("p1", "STANDAR HIDUP", (px, py, G0 + 34.2), 1.5, rz)
    stamp_in(p1, fr(sid, 33.03), 1.0, 6)
    p2 = red("p2", "PALING MINIMAL", (px + .8, py - .4, G0 + 30.8), 1.45, rz)
    stamp_in(p2, fr(sid, 33.93), 1.0, 6)
    nw = G.img_plane("nw", "nw_khl", w=8.6, loc=(px + 5.2, py - 8, G0 + 1.0), rot_z=rz - .15, em=.95)
    pop_in(nw, fr(sid, 32.3), 1.0, 9)
    nt = WK.banknote("nt", "note_100", 5.0, (px - 5.6, py - 8, G0 + 4.6), (0, 0, rz + .15))
    pop_in(nt, fr(sid, 31.3), 1.0, 8)
    camera(sid, [(31.10, (fx, fy - 10, 18), -108, 30, 110), (32.6, (px, py, 19), -100, 12, 52),
                 (34.95, (px, py, 19.5), -96, 10, 47)], lens=24)
    A_["PV"] = (info["pv"]["text"], (0, 0, 0))


# ================================================================== KEJUTAN 2
def k12(n, A_):
    """Calf sudah menjawab: kembali ke outlet es kopi susu; papan pengumuman muncul di teras; pelat KOPI CALF +
    SUDAH MENJAWAB."""
    sid = "K12"
    info = kota(n)
    hero = info["hero"]
    cx = hero["cx"]
    az = -100
    rz = face(az)
    sx, sy, sz = hero["sign"]
    p1 = esp("p1", "KOPI CALF", (cx - .6, -25.2, G0 + 9.6), .95, rz)
    pop_in(p1, fr(sid, 35.0), 1.0, 6)
    p2 = green("p2", "SUDAH MENJAWAB", (cx + .4, -25.6, G0 + 8.15), .78, rz)
    stamp_in(p2, fr(sid, 35.87), 1.0, 6)
    camera(sid, [(34.95, (cx + 6, -26, 6.0), -108, 24, 40), (36.95, (cx, -24, 6.4), -98, 15, 22)], lens=24)
    A_["SG"] = (p1, (0, 0, 0))


def k13(n, A_):
    """Mereka minta maaf: interior bar kopi tenang; HP raksasa berisi pernyataan resmi (ilustrasi, diringkas) di
    depan bar; pelat MINTA MAAF."""
    sid = "K13"
    bar_lights()
    WK.bar_set("bs")
    ph = SO.phone("ph", "scr_maaf", 3.9, (-.2, -3.0, .0), .0, sid, 37.0, n, .45, 37.6)
    p1 = esp("p1", "MINTA MAAF", (0, -3.6, 5.3), .6)
    stamp_in(p1, fr(sid, 37.27), 1.0, 6)
    camera(sid, [(36.95, (0, -2.0, 2.7), -88, 8, 11.0), (39.15, (0, -2.4, 2.7), -93, 8, 10.2)], lens=24)
    A_["PH"] = (ph["root"], (0, 0, 3.0))


def k14(n, A_):
    """dan bilang sedang membenahi status kerja dan gaji seluruh tim, sejalan aturan ketenagakerjaan tahun depan:
    papan klip 3D; tiga pelat daftar dicentang satu per satu: STATUS KERJA, GAJI, SELURUH TIM; lalu pelat SESUAI
    ATURAN + TAHUN DEPAN."""
    sid = "K14"
    stage()
    mb = W.MB("clip")
    L.rbox(mb, -1.7, .4, .3, 1.7, .6, 4.6, "kc_wood", c=.18)
    mb.box(-1.55, .36, .5, 1.55, .4, 4.4, "kc_cream")
    mb.box(-.6, .32, 4.3, .6, .42, 4.75, "kc_steel2")
    co = mb.build()
    pop_in(co, fr(sid, 39.2), 1.0, 8)
    p0 = navy("p0", "SEDANG DIBENAHI", (0, -.2, 5.45), .38)
    pop_in(p0, fr(sid, 39.24), 1.0, 6)
    f_out = fr(sid, 42.6)
    for k, (body, t) in enumerate((("STATUS KERJA", 39.74), ("GAJI", 40.91), ("SELURUH TIM", 41.24))):
        z = 3.95 - k * .95
        p = crm(f"i{k}", body, (.35, -.1, z), .36)
        pop_in(p, fr(sid, t), 1.0, 6)
        vanish(p, f_out + 2 * k, 5)
        ck = Q.check_badge(f"ck{k}", (-1.15, -.35, z + .32), .42, "hd_green")
        stamp_in(ck, fr(sid, t + .12), 1.0, 5)
        vanish(ck, f_out + 2 * k, 5)
    vanish(p0, f_out, 5)
    p1 = esp("p1", "SESUAI ATURAN KERJA", (0, -1.2, 4.35), .42)
    stamp_in(p1, fr(sid, 42.96), 1.0, 6)
    p2 = gold("p2", "TAHUN DEPAN", (.3, -1.4, 3.3), .5)
    stamp_in(p2, fr(sid, 44.26), 1.0, 6)
    camera(sid, [(39.15, (0, 0, 2.9), -86, 8, 12.4), (42.0, (0, 0, 2.8), -90, 7, 12.0),
                 (45.15, (0, 0, 2.6), -94, 7, 12.2)], lens=24)
    A_["CL"] = (co, (0, 0, 2.6))


# ================================================================== PELAJARAN
def k15(n, A_):
    """Pelajaran bisnisnya: biaya yang nggak dicatat, bukan berarti nggak ada: buku catatan biaya raksasa (baris tanda
    tanya); kaca pembesar menyapu; pelat PELAJARAN BISNIS + NGGAK DICATAT + TETAP ADA."""
    sid = "K15"
    stage()
    lg = card("lg", "ledger", 3.6, (-.55, .7, .5), .1, .95, sid, 45.4)
    mg = W.MB("mag")
    mg.cyl(0, 0, -.06, .06, .72, "kc_frame", n=28)
    mg.cyl(0, 0, -.07, .07, .62, "q_glass", n=28)
    mg.box(.55, -.08, -.08, 1.6, .08, .08, "kc_brown2")
    mo = mg.build((1.1, -.5, 2.6))
    mo.rotation_euler = (math.pi / 2, 0, -.5)
    pop_in(mo, fr(sid, 46.4), 1.0, 7)
    anim(mo, "location", fr(sid, 46.5), fr(sid, 49.2), (1.4, -.5, 3.0), (-.2, -.5, 1.7), "inout")
    p0 = car("p0", "PELAJARAN BISNIS", (0, -1.2, 5.65), .44)
    stamp_in(p0, fr(sid, 45.23), 1.0, 6)
    p1 = navy("p1", "NGGAK DICATAT", (-.6, -1.3, 4.7), .44)
    pop_in(p1, fr(sid, 47.12), 1.0, 6)
    p2 = red("p2", "TETAP ADA", (1.1, -1.4, 3.85), .52)
    stamp_in(p2, fr(sid, 48.4), 1.0, 6)
    st_cam(sid, 45.15, 49.25, 2.6, 12.4, (-86, -94))
    A_["LG"] = (lg, (0, 0, 1.8))


def k16(n, A_):
    """BPJS, lembur, pesangon, itu utang yang suatu hari ditagih: tiga balok biaya jatuh bertumpuk di cakram; pelat
    = UTANG menghentak; amplop tagihan merah melayang; pelat SUATU HARI DITAGIH."""
    sid = "K16"
    stage()
    ped("pd", 1.5, "kc_pl_esp", (-.6, .2, 0))
    for k, (body, t, col) in enumerate((("BPJS", 49.32, "kc_pl_car"), ("LEMBUR", 50.24, "kc_pl_esp"),
                                        ("PESANGON", 50.96, "kc_pl_car"))):
        bl = block(f"bl{k}", body, (-.6 + (k - 1) * .08, .1, .45 + k * .85), 2.5, .8, col,
                   "hd_white" if col == "kc_pl_car" else "kc_cream", .38)
        bl.rotation_euler.z = (k - 1) * .06
        drop(bl, fr(sid, t), 5.0, 7)
    p1 = red("p1", "= UTANG", (1.75, -1.2, 3.35), .66)
    stamp_in(p1, fr(sid, 52.18), 1.0, 6)
    p2 = navy("p2", "SUATU HARI DITAGIH", (.6, -1.3, 5.45), .42)
    stamp_in(p2, fr(sid, 53.75), 1.0, 6)
    env = W.MB("env")
    L.rbox(env, -.75, -.06, 0, .75, .06, 1.0, "hd_white", c=.05)
    env.prism_y([(-.75, 1.0), (.75, 1.0), (0, .45)], -.08, -.06, "kc_pl_crm")
    eo = env.build((2.2, -.2, 1.0))
    eo.rotation_euler = (0, .2, -.15)
    rt = WK._text("env_t", "TAGIHAN", (0, -.09, .14), .22, "hd_red", .2, depth=.03)
    rt.parent = eo
    pop_in(eo, fr(sid, 53.4), 1.0, 7)
    bob(eo, fr(sid, 53.4) + 7, n_all(n), .12, 34)
    st_cam(sid, 49.25, 54.60, 2.6, 12.6, (-92, -84))
    A_["BL"] = (bpy.data.objects["bl1"], (0, 0, 1.0))


def k17(n, A_):
    """Kadang ditagihnya lewat kolom komentar: HP raksasa berisi kolom komentar bergulir; gelembung komentar membanjir
    dari HP ke segala arah; pelat KADANG DITAGIH + LEWAT KOLOM KOMENTAR."""
    sid = "K17"
    stage()
    ph = SO.phone("ph", "scr_comments", 4.4, (0, .6, .3), 0.0, sid, 54.65, n, .6, 55.2)
    rnd = random.Random(4)
    for k in range(16):
        s = rnd.uniform(.26, .42)
        side = -1 if k % 2 else 1
        x1 = side * rnd.uniform(1.5, 3.2)
        z1 = rnd.uniform(.9, 4.8)
        b = bubble(f"bb{k}", (0, .2, 2.4), s, rot_z=side * -.12)
        f0 = fr(sid, 55.0 + .1 * k)
        key(b, "scale", 1, (.001,) * 3)
        key(b, "scale", f0, (.001,) * 3)
        anim(b, "scale", f0, f0 + 6, (.001,) * 3, (1, 1, 1), "back")
        anim(b, "location", f0, f0 + 9, (0, .2, 2.4), (x1, rnd.uniform(-.6, .4), z1), "out")
    p0 = navy("p0", "KADANG DITAGIH", (0, -1.2, 5.65), .4)
    pop_in(p0, fr(sid, 54.89), 1.0, 6)
    p1 = red("p1", "DI KOLOM KOMENTAR", (0, -1.4, 4.65), .5)
    stamp_in(p1, fr(sid, 56.11), 1.0, 6)
    st_cam(sid, 54.60, 57.18, 2.6, 12.8, (-86, -93))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


def k18(n, A_):
    """Catat semua biaya dari awal, termasuk gaji yang layak: buku catatan; pena raksasa menulis; tiap baris biaya
    dicentang; pelat CATAT SEMUA BIAYA + DARI AWAL + TERMASUK GAJI LAYAK."""
    sid = "K18"
    stage()
    lg = card("lg", "ledger", 3.4, (-1.2, .8, .5), .12, .95, sid, 57.25)
    pen = W.MB("pen")
    pen.cyl(0, 0, 0, 2.2, .09, "kc_pl_car", n=10)
    pen.cyl(0, 0, -.35, 0, .02, "kc_frame", n=10, r_top=.09)
    po = pen.build((.3, -.2, 1.2))
    po.rotation_euler = (0, -.6, 0)
    pop_in(po, fr(sid, 57.6), 1.0, 7)
    for f in range(fr(sid, 57.9), n_all(n) + 1, 4):
        po.location = (.0 + .5 * math.sin(f * .55), -.2, 1.4 + .25 * math.cos(f * .31))
        po.keyframe_insert("location", frame=f)
    for k in range(4):
        ck = Q.check_badge(f"ck{k}", (-2.35, .2, 3.15 - k * .55), .3, "hd_green")
        stamp_in(ck, fr(sid, 58.1 + .3 * k), 1.0, 5)
    p0 = green("p0", "CATAT SEMUA BIAYA", (.3, -1.2, 5.65), .44)
    stamp_in(p0, fr(sid, 57.26), 1.0, 6)
    p1 = navy("p1", "DARI AWAL", (1.7, -1.3, 4.7), .38)
    pop_in(p1, fr(sid, 58.36), 1.0, 6)
    p2 = gold("p2", "+ GAJI LAYAK", (1.35, -1.4, 3.75), .5)
    stamp_in(p2, fr(sid, 59.77), 1.0, 6)
    st_cam(sid, 57.18, 60.50, 2.6, 12.6, (-94, -86))
    A_["LG"] = (lg, (0, 0, 1.8))


def k19(n, A_):
    """biar kamu tahu bisnismu beneran untung, atau cuma kelihatan untung: dua cakram — kiri tumpukan koin emas utuh
    (UNTUNG BENERAN), kanan tumpukan sama tinggi tapi balok utang di dalamnya terlihat lalu tumpukan runtuh
    (KELIHATAN UNTUNG)."""
    sid = "K19"
    stage()
    ped("pdL", 1.1, "hd_green", (-1.5, .1, 0))
    ped("pdR", 1.1, "hd_red", (1.5, .1, 0))
    a = coin_stack("a", (-1.5, .1, .45), 12, .7)
    grow(a, fr(sid, 60.6), fr(sid, 60.6) + 14)
    b = coin_stack("b", (1.5, .1, .45), 12, .7)
    grow(b, fr(sid, 60.75), fr(sid, 60.75) + 14)
    f_c = fr(sid, 63.36)
    for k in range(12):                                     # tumpukan kanan runtuh: koin berhamburan
        c = coin_stack(f"bc{k}", (1.5, .1, .45 + k * .2), 1, .7)
        key(c, "scale", 1, (.001,) * 3)
        key(c, "scale", f_c - 1, (.001,) * 3)
        key(c, "scale", f_c, (1, 1, 1))
        rr = random.Random(k)
        anim(c, "location", f_c, f_c + 14, (1.5, .1, .45 + k * .2),
             (1.5 + rr.uniform(-1.6, 1.6), rr.uniform(-1.4, .8), .3), "in")
        anim(c, "rotation_euler", f_c, f_c + 14, (0, 0, 0), (rr.uniform(-1.5, 1.5), rr.uniform(-1.5, 1.5), 0), "in")
    key(b, "scale", f_c - 1, (1, 1, 1))
    key(b, "scale", f_c, (.001,) * 3)
    pL = green("pL", "UNTUNG BENERAN", (-1.5, -1.0, 4.3), .34)
    stamp_in(pL, fr(sid, 61.72), 1.0, 6)
    pR = red("pR", "KELIHATAN UNTUNG", (1.5, -1.1, 3.4), .34)
    stamp_in(pR, fr(sid, 63.0), 1.0, 6)
    p0 = navy("p0", "BISNISMU?", (0, -1.2, 5.3), .46)
    pop_in(p0, fr(sid, 61.15), 1.0, 6)
    camera(sid, [(60.50, (0, 0, 2.5), -86, 8, 12.6), (64.02, (0, 0, 2.5), -94, 8, 11.8)], lens=24)
    A_["B"] = (b, (0, 0, 2.0))


def k20(n, A_):
    """Template Finance Business Tracker-nya ada di link bio: HP raksasa berisi tabel tracker (contoh angka) + lencana
    TEMPLATE berputar; pelat FINANCE BUSINESS TRACKER + LINK DI BIO."""
    sid = "K20"
    stage()
    ph = SO.phone("ph", "scr_tracker", 4.4, (-.7, .6, .3), .1, sid, 64.1, n, .5, 64.8)
    bd = G.img_plane("bd", "kcf_badge", h=1.7, loc=(1.95, -.3, 2.25), em=.9, center=True)
    pop_in(bd, fr(sid, 64.2), 1.0, 7)
    spin(bd, fr(sid, 64.3), fr(sid, 66.0), 1.0)
    p0 = car("p0", "FINANCE BUSINESS TRACKER", (0, -1.2, 5.6), .36)
    stamp_in(p0, fr(sid, 64.57), 1.0, 6)
    p1 = green("p1", "LINK DI BIO", (1.0, -1.4, 4.55), .54)
    stamp_in(p1, fr(sid, 66.26), 1.0, 6)
    st_cam(sid, 64.02, 67.08, 2.6, 12.6, (-87, -94))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


# ================================================================== CTA
def k21(n, A_):
    """Kalau es kopinya naik 5.000 biar baristanya digaji layak, kamu masih mau beli?: outlet es kopi susu; gelas
    raksasa di teras; label harga Rp20.000 dicoret, Rp25.000 menghentak, +Rp5.000; pelat BIAR DIGAJI LAYAK + MASIH MAU
    BELI?"""
    sid = "K21"
    info = kota(n)
    hero = info["hero"]
    cx = hero["cx"]
    az = -102
    rz = face(az)
    px, py = cx + 4.2, -27.0
    c = cup("gc", 3.4, (px, py, G0), -.2)
    pop_in(c, fr(sid, 67.2), 3.4, 7)
    t0 = gold("t0", "Rp20.000", (cx - 2.2, py - .6, G0 + 7.9), .8, rz)
    pop_in(t0, fr(sid, 67.3), 1.0, 6)
    sk = strike("sk", (cx - 2.2, py - 1.0, G0 + 8.0), 4.2, rz)
    stamp_in(sk, fr(sid, 68.46), 1.0, 5)
    t1 = red("t1", "Rp25.000", (cx - 1.4, py - 1.6, G0 + 6.4), 1.0, rz)
    stamp_in(t1, fr(sid, 68.82), 1.0, 6)
    t2 = green("t2", "+Rp5.000", (cx + 2.5, py - 2.2, G0 + 5.0), .5, rz)
    pop_in(t2, fr(sid, 69.0), 1.0, 6)
    p1 = esp("p1", "BIAR DIGAJI LAYAK", (cx - .1, py - 1.2, G0 + 9.6), .6, rz)
    pop_in(p1, fr(sid, 69.63), 1.0, 6)
    vanish(t0, fr(sid, 70.7), 5)
    vanish(sk, fr(sid, 70.7), 5)
    vanish(p1, fr(sid, 70.7), 5)
    p2 = navy("p2", "MASIH MAU BELI?", (cx - .2, py - 1.0, G0 + 9.4), .72, rz)
    stamp_in(p2, fr(sid, 70.95), 1.0, 6)
    camera(sid, [(67.08, (cx + 4, -26, 5.0), -108, 20, 30), (69.0, (cx, -25.5, 5.6), -100, 14, 24),
                 (71.78, (cx, -25.5, 5.8), -96, 13, 22)], lens=24)
    A_["CUP"] = (c, (0, 0, 2.0))


def k22(n, A_):
    """Tulis MASIH atau NGGAK di komen: dua podium — MASIH (hijau, gelas es kopi) dan NGGAK (merah, gelas dicoret);
    gelembung komentar bermunculan; pelat TULIS DI KOMEN."""
    sid = "K22"
    stage()
    ped("pdL", 1.15, "hd_green", (-1.6, .2, 0))
    ped("pdR", 1.15, "hd_red", (1.6, .2, 0))
    a = cup("ca", 1.5, (-1.6, .1, .45), .2)
    pop_in(a, fr(sid, 71.9), 1.5, 7)
    b = cup("cb", 1.5, (1.6, .1, .45), -.2)
    pop_in(b, fr(sid, 72.5), 1.5, 7)
    xm = V.xmark("xm", (1.6, -.7, 1.3), .8, "hd_red", 1.0)
    stamp_in(xm, fr(sid, 72.8), 1.0, 5)
    pA = green("pA", "MASIH", (-1.6, -1.0, 3.3), .5)
    stamp_in(pA, fr(sid, 72.05), 1.0, 6)
    pB = red("pB", "NGGAK", (1.6, -1.0, 3.3), .5)
    stamp_in(pB, fr(sid, 72.77), 1.0, 6)
    p0 = navy("p0", "TULIS DI KOMEN", (0, -1.2, 4.55), .48)
    stamp_in(p0, fr(sid, 73.66), 1.0, 6)
    for k in range(6):
        bb = bubble(f"bb{k}", ((-3.0 if k % 2 else 3.0) + random.Random(k).uniform(-.3, .3), .6, 1.4 + k * .55), .32,
                    rot_z=.12 if k % 2 else -.12)
        pop_in(bb, fr(sid, 73.7 + .12 * k), .32, 6)
    camera(sid, [(71.78, (0, 0, 2.5), -94, 8, 12.0), (74.58, (0, 0, 2.5), -87, 8, 11.4)], lens=24)
    A_["P0"] = (p0, (0, 0, .4))


def k23(n, A_):
    """Follow biar nggak ketinggalan, fren: dari outlet es kopi susu kamera naik mundur jauh sampai seluruh kota
    metropolitan terlihat — Pemprov, billboard, distrik menara, deret kedai kopi, kampung garasi."""
    sid = "K23"
    info = kota(n)
    cx = info["hero"]["cx"]
    camera(sid, [(74.58, (cx, -21.5, G0 + 2.6), -100, 14, 16), (75.8, (cx + 30, -30, 6.0), -102, 34, 170),
                 (77.4, (55, -20, 4.0), -104, 48, 600)], lens=24)
    an = bpy.data.objects.new("kc_anchor", None)
    lp._link(an)
    an.location = (cx, -20, G0 + 2.0)
    A_["KC"] = (an, (0, 0, 0))


SCENES = {f"K{i:02d}": globals()[f"k{i:02d}"] for i in range(1, 24)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
