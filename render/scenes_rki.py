"""Adegan "Rokok ilegal: setorannya Rp0, duitnya pindah ke kantong siapa?" (RKI, part 2 cukai rokok).
Rumus 3K: KAIL (part 1: Rp19.000 per bungkus ke negara; ada bungkus yang setorannya Rp0 -> ke kantong siapa?) ->
KEJUTAN 1 (rokok ilegal tanpa pita cukai; pangsa 6,9% 2023 -> 13,9% 2025 = 2x; bocor Rp25 T (CME) s/d ~Rp60 T
(CITA)) -> KEJUTAN 2 (Bea Cukai sita 1,7 miliar batang Jan-Okt 2026, yang beredar belasan miliar, kira-kira 1 dari
10; pabrik legal + pekerja ikut rugi; Rp25 T = 1,7 juta beasiswa) -> kenapa tetap beli? harganya jauh lebih murah
karena tanpa cukai -> PELAJARAN (saingan jual jauh lebih murah: jangan perang harga, hitung HPP, menang selain harga;
kalkulator di link bio) -> CTA (salah pembeli, penjual, atau pengawas? tulis di komen, follow).
Dunia: kota diorama PALING LUAS (world_rki: Kas Negara, Kantor Bea Cukai, warung rokok, pabrik legal, gudang ilegal
yang dirazia, cove penyelundup dengan kapal kayu + mobil boks hitam; versi malam) + panggung neon PELAT SOLID TEBAL.

  PSB_TEX=DIR python3 render/scenes_rki.py -- --scene R01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import math
import os
import random
import sys

import bpy  # noqa: F401

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_idm as SI  # noqa: E402   (pelat solid sb/gold/blue/red/green/navy, ped, card, bar, grow)
import scenes_gok as SG  # noqa: E402
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_psb as P  # noqa: E402
import world_laundry as L  # noqa: E402
import world_vap as V  # noqa: E402
import world_hpp as HP  # noqa: E402
import world_gta as G  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_ggm as GG  # noqa: E402
import world_rki as WR  # noqa: E402
import scenes_nkh as K  # noqa: E402
import scenes_ojl as SO  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in, arc_move  # noqa: E402

TIMELINE = [("R01", 0.00), ("R02", 4.85), ("R03", 7.60), ("R04", 9.45), ("R05", 13.15), ("R06", 20.55),
            ("R07", 21.90), ("R08", 25.50), ("R09", 30.70), ("R10", 35.10), ("R11", 39.70), ("R12", 42.35),
            ("R13", 47.10), ("R14", 53.35), ("R15", 56.70), ("R16", 59.78), ("R17", 61.95), ("R18", 66.55),
            ("R19", 69.90), ("R20", 72.20), ("R21", 77.30), ("R22", 78.45)]
END_T = 81.2
CITY = {"R01", "R03", "R07", "R09", "R10", "R12", "R14", "R22"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
G0 = WR.G0
pulse, vanish, spin, face, slam = SG.pulse, SG.vanish, SG.spin, SG.face, SG.slam


def stamp_in(ob, f, s=1.0, dur=6, peak=1.28):
    """hentakan pelat: mulai sedikit lebih besar lalu mengecil — puncak rendah supaya pelat lebar tidak terpotong
    tepi frame. Frame yang terdampak didaftarkan ke K.AUTO_FRAMES (render ulang parsial --frames auto)."""
    key(ob, "scale", 1, (.001,) * 3)
    key(ob, "scale", f - 1, (.001,) * 3)
    key(ob, "scale", f, (peak * s,) * 3)
    anim(ob, "scale", f, f + dur, (peak * s,) * 3, (s, s, s), "in")
    K.AUTO_FRAMES.extend(range(f, f + dur + 1))
neon = SG.neon
sb, gold, blue, red, green, navy = SI.sb, SI.gold, SI.blue, SI.red, SI.green, SI.navy
ped, card, bar, grow = SI.ped, SI.card, SI.bar, SI.grow

lp.PAL.update({"pin_r": "#E0262F", "pin_w": "#FFFFFF", "toga": "#2C3E8C", "toga_t": "#F2B705", "cage": "#F2B705",
               "st_aw_r": "#D8262F", "st_aw_b": "#2E6FD8", "st_wood": "#B98A50"})


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def kota(n, night=False):
    return WR.city_rki(n_all(n), night=night)


def neon_cam(sid, t0, t1, z=2.0, d=13.0, sweep=(-84, -96), el=7):
    camera(sid, [(t0, (0, 0, z), sweep[0], el, d), ((t0 + t1) / 2, (0, 0, z), (sweep[0] + sweep[1]) / 2, el, d - .5),
                 (t1, (0, 0, z), sweep[1], el, d - .8)], lens=24)


def stage(c=(0, 0, 2.4), s=1.5):
    neon(rig_c=c, rig_s=s)


# ------------------------------------------------------------------ props panggung
def pack(name, s, loc, rot_z=0.0, polos=False, em=1.0):
    return GG.pack3d(name, s, loc, rot_z, polos=polos, em=em)


def pin(name, loc, s=1.0):
    """penanda lokasi merah (tetes terbalik) + titik putih, menghadap -Y."""
    mb = W.MB(name)
    mb.cyl(0, 0, 0, 1.25 * s, .03 * s, "pin_r", n=18, r_top=.62 * s)
    mb.sphere(0, 0, 1.45 * s, .7 * s, "pin_r")
    mb.disc_y(0, -.66 * s, 1.5 * s, .26 * s, .06 * s, "pin_w", n=16)
    ob = mb.build(loc)
    V.glow(ob, {"pin_r": .9, "pin_w": 1.2})
    return ob


def bob(ob, f0, f1, amp=.25, period=30):
    z0 = ob.location.z
    for f in range(f0, f1 + 1, 3):
        ob.location.z = z0 + amp * math.sin(2 * math.pi * (f - f0) / period)
        ob.keyframe_insert("location", frame=f)


def toga(mb, x, y, z, s=1.0):
    """topi wisuda: kopiah silinder + papan persegi + rumbai emas."""
    mb.cyl(x, y, z, z + .32 * s, .34 * s, "toga", n=14)
    mb.box(x - .55 * s, y - .55 * s, z + .32 * s, x + .55 * s, y + .55 * s, z + .4 * s, "toga")
    mb.cyl(x, y, z + .4 * s, z + .45 * s, .07 * s, "toga_t", n=8)
    mb.box(x + .02 * s, y - .56 * s, z + .05 * s, x + .07 * s, y - .5 * s, z + .4 * s, "toga_t")


def cage(name, loc, w=1.1, d=.8, h=1.6):
    mb = W.MB(name)
    for i in range(6):
        x = -w / 2 + i * w / 5
        for y in (-d / 2, d / 2):
            mb.cyl(x, y, 0, h, .03, "cage", n=6)
    for j in range(1, 4):
        y = -d / 2 + j * d / 4
        for x in (-w / 2, w / 2):
            mb.cyl(x, y, 0, h, .03, "cage", n=6)
    mb.box(-w / 2 - .06, -d / 2 - .06, h, w / 2 + .06, d / 2 + .06, h + .1, "cage")
    mb.box(-w / 2 - .06, -d / 2 - .06, 0, w / 2 + .06, d / 2 + .06, .06, "cage")
    mb.cyl(0, 0, h + .1, h + .5, .03, "cage", n=6)
    ob = mb.build(loc)
    V.glow(ob, {"cage": .5})
    return ob


def stall(name, loc, aw="st_aw_r", s=1.0):
    """lapak mini: meja kayu + tiang + atap belang + deret bungkus di meja."""
    mb = W.MB(name)
    mb.box(-1.0 * s, -.45 * s, 0, 1.0 * s, .45 * s, .8 * s, "st_wood")
    for x in (-.95, .95):
        mb.cyl(x * s, .4 * s, .8 * s, 2.0 * s, .04 * s, "q_steel", n=6)
    for k in range(6):
        mb.box((-1.15 + k * .38) * s, -.7 * s, 2.0 * s, (-.96 + k * .38) * s, .55 * s, 2.12 * s,
               aw if k % 2 == 0 else "hd_white")
    ob = mb.build(loc)
    V.glow(ob, {aw: .3})
    return ob


def arrow_down(name, loc, s=1.0, key_="hd_red"):
    mb = W.MB(name)
    mb.prism_y([(-.25 * s, .5 * s), (.25 * s, .5 * s), (.25 * s, -.1 * s), (.55 * s, -.1 * s), (0, -.75 * s),
                (-.55 * s, -.1 * s), (-.25 * s, -.1 * s)], -.12 * s, .12 * s, key_)
    ob = mb.build(loc)
    V.glow(ob, {key_: .35})
    return ob


def arrow_up(name, loc, s=1.0, key_="hd_red"):
    ob = arrow_down(name, loc, s, key_)
    ob.rotation_euler.y = math.pi
    return ob


# ================================================================== KAIL
def r01(n, A_):
    """Di part 1, negara dapat Rp19.000 dari tiap bungkus rokok: dari udara kota diorama paling luas, kamera menukik ke
    WARUNG ROKOK di Jalan UMKM; bungkus rokok berpita cukai raksasa menghentak di jalan; koin emas menyembur ke utara
    (arah Kas Negara); pelat PART 1 -> KE NEGARA -> Rp19.000 -> / BUNGKUS."""
    sid = "R01"
    info = kota(n)
    cx, cy = info["warung"]["cx"], Q.ROW_N
    az = -150
    rz = face(az)
    px, py = cx + 7, cy - 7
    rx, ry = math.cos(rz), math.sin(rz)
    pk = pack("pk", 10.0, (px, py, G0), rz)
    slam(pk, fr(sid, .45), 30.0, G0, 7, 10.0)
    p0 = navy("p0", "PART 1", (px, py, G0 + 14.6), 1.5, rz)
    pop_in(p0, fr(sid, .2), 1.0, 6)
    vanish(p0, fr(sid, .95), 4)
    p1 = blue("p1", "KE NEGARA", (px, py, G0 + 14.6), 1.5, rz)
    pop_in(p1, fr(sid, 1.05), 1.0, 6)
    p2 = gold("p2", "Rp19.000", (px, py, G0 + 9.7), 2.4, rz)
    stamp_in(p2, fr(sid, 1.63), 1.0, 6)
    p3 = sb("p3", "/ BUNGKUS", (px + rx * 6.4 - ry * 1.0, py + ry * 6.4 + rx * 1.0, G0 + 5.0), 1.1, "hd_navy",
            rot_z=rz)
    pop_in(p3, fr(sid, 3.49), 1.0, 6)
    SO.coin_arc("c", sid, 1.9, 16, (px, py, G0 + 8.0), (px - 30, py + 70, G0 + 30), .07, 1.4, 14.0, 3, 22)
    camera(sid, [(0.0, (60, -50, 0), -104, 52, 560), (1.1, (px - 2, py - 4, 7), -112, 34, 120),
                 (2.2, (px, py, 8.5), -138, 28, 62), (4.85, (px, py, 9.0), -150, 22, 50)], lens=24)
    A_["PK"] = (pk, (0, 0, 4))


def r02(n, A_):
    """Tapi ada bungkus yang setorannya Rp0: kiri bungkus berpita + koin Rp19.000; kanan bungkus POLOS menghentak,
    pelat Rp0 merah raksasa."""
    sid = "R02"
    stage((0, 0, 2.4), 1.5)
    ped("pdL", 1.05, "hd_blue", (-1.6, 0, 0))
    ped("pdR", 1.2, "hd_red", (1.6, 0, 0))
    a = pack("pa", 3.0, (-1.6, -.05, .45), .12)
    pop_in(a, fr(sid, 4.9), 3.0, 7)
    b = pack("pb", 3.4, (1.6, -.05, .45), -.12, polos=True)
    slam(b, fr(sid, 5.24), 9.0, .45, 7, 3.4)
    t0 = navy("t0", "SETORAN", (0, -1.0, 5.75), .4)
    pop_in(t0, fr(sid, 5.7), 1.0, 6)
    pA = gold("pA", "Rp19.000", (-1.45, -.9, 3.55), .36)
    pop_in(pA, fr(sid, 4.95), 1.0, 6)
    pB = red("pB", "Rp0", (1.6, -1.1, 3.75), .78)
    stamp_in(pB, fr(sid, 6.03), 1.0, 6)
    neon_cam(sid, 4.85, 7.60, 2.2, 11.8, (-86, -93))
    A_["PB"] = (b, (0, 0, 1.6))


def r03(n, A_):
    """Duitnya pindah ke kantong siapa?: MALAM di cove penyelundup — dermaga kayu, kapal kayu sarat kardus, kuli
    memanggul kardus, mobil boks hitam lampu menyala; koin emas mengalir dari kapal ke mobil boks; tanda tanya emas
    raksasa; pelat KE KANTONG SIAPA?"""
    sid = "R03"
    info = kota(n, night=True)
    cv = info["cove"]
    vx, vy, _ = tuple(cv["truck"].location)
    jx, jy, _ = cv["jetty"]
    az = -116
    rz = face(az)
    SO.coin_arc("c", sid, 7.7, 18, (jx - 4, jy - 3, 3.5), (vx, vy, G0 + 3.0), .07, 1.0, 7.0, 5, 18)
    qm = V.qmark("qm", (vx + 1.0, vy + 1.0, G0 + 5.0), 1.6, "hd_gold", 1.2)
    qm.rotation_euler.z = rz
    pop_in(qm, fr(sid, 8.3), 1.0, 7)
    p1 = gold("p1", "KE KANTONG SIAPA?", (vx + 2.0, vy - 4.0, G0 + 12.5), 1.5, rz)
    stamp_in(p1, fr(sid, 8.32), 1.0, 6)
    camera(sid, [(7.60, (jx - 2, jy - 2, 2.0), -128, 30, 70), (8.5, (vx + 2, vy - 6, 4.0), -120, 24, 52),
                 (9.45, (vx + 2, vy - 4, 5.0), -114, 20, 44)], lens=24)
    A_["VAN"] = (cv["truck"], (0, 0, 2))


def r04(n, A_):
    """Namanya rokok ilegal, yang nggak pakai pita cukai: bungkus polos raksasa di cakram merah, sirene berkedip; pita
    cukai melayang lalu dicoret X; pelat ROKOK ILEGAL + TANPA PITA CUKAI."""
    sid = "R04"
    stage((0, 0, 2.4), 1.5)
    ped("pd", 1.3, "hd_red", (-.9, 0, 0))
    pk = pack("pk", 3.4, (-.9, 0, .45), .15, polos=True)
    pop_in(pk, fr(sid, 9.5), 3.4, 7)
    sr, li = V.siren("sr", (-2.9, .6, 0), .55)
    V.flash_siren(sr, li, 1, n_all(n), 8)
    pt = G.img_plane("pt", "pita", w=2.4, loc=(1.9, -.3, 2.0), rot_z=-.18, em=1.2)
    pop_in(pt, fr(sid, 11.3), 1.0, 7)
    xm = V.xmark("xm", (1.9, -.6, 2.55), .9, "hd_red", 1.2)
    stamp_in(xm, fr(sid, 11.65), 1.0, 5)
    p1 = red("p1", "ROKOK ILEGAL", (0, -1.2, 4.75), .62)
    stamp_in(p1, fr(sid, 10.07), 1.0, 6)
    p2 = navy("p2", "TANPA PITA CUKAI", (.5, -1.2, 3.85), .4)
    pop_in(p2, fr(sid, 11.47), 1.0, 6)
    neon_cam(sid, 9.45, 13.15, 2.4, 12.6, (-94, -86))
    A_["PK"] = (pk, (0, 0, 1.5))


# ================================================================== KEJUTAN 1
def r05(n, A_):
    """Tahun 2023 pangsanya 6,9%. Tahun lalu udah 13,9%: dua batang 3D tumbuh (2023 biru, 2025 merah dua kali lebih
    tinggi) + kartu berita sumber; pelat PANGSA ROKOK ILEGAL."""
    sid = "R05"
    stage((0, 0, 2.4), 1.6)
    ped("pdL", 1.0, "hd_blue", (-1.4, 0, 0))
    ped("pdR", 1.0, "hd_red", (1.4, 0, 0))
    u = .26
    b0 = bar("b0", (-1.4, 0, .45), 6.9 * u, "hd_blue", 1.3)
    grow(b0, fr(sid, 15.48), fr(sid, 15.48) + 14)
    b1 = bar("b1", (1.4, 0, .45), 13.9 * u, "hd_red", 1.3)
    grow(b1, fr(sid, 18.81), fr(sid, 18.81) + 16)
    l0 = navy("l0", "2023", (-1.4, -.95, .62), .34)
    pop_in(l0, fr(sid, 13.63), 1.0, 6)
    l1 = navy("l1", "2025", (1.4, -.95, .62), .34)
    pop_in(l1, fr(sid, 18.29), 1.0, 6)
    v0 = blue("v0", "6,9%", (-1.4, -.8, .45 + 6.9 * u + .3), .5)
    stamp_in(v0, fr(sid, 15.95), 1.0, 6)
    v1 = red("v1", "13,9%", (1.4, -.8, .45 + 13.9 * u + .3), .56)
    stamp_in(v1, fr(sid, 19.3), 1.0, 6)
    hd = sb("hd", "PANGSA ROKOK ILEGAL", (0, -1.0, 6.05), .36, "hd_navy")
    pop_in(hd, fr(sid, 13.3), 1.0, 6)
    nw = card("nw", "nw_share", 1.05, (-1.0, 1.2, 3.1), .08, .95, sid, 16.6)
    vanish(nw, fr(sid, 18.6), 6)
    camera(sid, [(13.15, (0, 0, 1.9), -82, 7, 13.6), (16.8, (0, 0, 1.9), -88, 7, 13.0),
                 (20.55, (0, 0, 2.0), -95, 7, 12.6)], lens=24)
    A_["B1"] = (b1, (0, 0, 3.0))


def r06(n, A_):
    """Naik dua kali lipat: panah merah raksasa naik di cakram, pelat 2X menghentak + NAIK."""
    sid = "R06"
    stage((0, 0, 2.4), 1.5)
    ped("pd", 1.3, "hd_red", (0, 0, 0))
    ar = arrow_up("ar", (0, 0, 2.2), 2.4, "hd_red")
    anim(ar, "location", fr(sid, 20.6), fr(sid, 20.6) + 10, (0, 0, .6), (0, 0, 2.6), "back")
    p0 = navy("p0", "NAIK", (0, -1.2, 5.45), .44)
    pop_in(p0, fr(sid, 20.65), 1.0, 6)
    p1 = red("p1", "2X LIPAT", (0, -1.4, 4.0), .66)
    stamp_in(p1, fr(sid, 20.95), 1.0, 5)
    camera(sid, [(20.55, (0, 0, 2.4), -94, 8, 11.8), (21.90, (0, 0, 2.4), -86, 8, 11.0)], lens=24)
    A_["AR"] = (ar, (0, 0, 0))


def r07(n, A_):
    """Berapa yang bocor? Tergantung siapa yang ngitung: menara KAS NEGARA di plaza; koin emas bocor deras dari
    muka menara, jatuh berhamburan ke plaza; pelat BOCOR BERAPA? + TERGANTUNG YANG NGITUNG."""
    sid = "R07"
    info = kota(n)
    kx, ky, kz = info["kas"]["face"]
    az = -104
    rz = face(az)
    for b in range(3):
        SO.coin_arc(f"c{b}_", sid, 21.95 + b * 1.1, 12, (kx - 4 + b * 4, ky - 1, kz - 6), (kx - 6 + b * 6, ky - 30, G0),
                    .06, 1.3, 4.0, 7 + b, 20)
    p1 = red("p1", "BOCOR BERAPA?", (kx + 2, ky - 30, G0 + 24.0), 3.0, rz)
    stamp_in(p1, fr(sid, 22.34), 1.0, 6)
    p2 = navy("p2", "TERGANTUNG YANG NGITUNG", (kx + 2, ky - 30, G0 + 19.6), 1.9, rz)
    pop_in(p2, fr(sid, 23.2), 1.0, 6)
    camera(sid, [(21.90, (kx, ky - 20, 14), -112, 26, 130), (23.6, (kx + 2, ky - 24, 16), -106, 18, 96),
                 (25.50, (kx + 2, ky - 26, 17), -100, 14, 86)], lens=24)
    A_["KAS"] = (info["kas"]["text"], (0, 0, 0))


def r08(n, A_):
    """Ada yang bilang Rp25 triliun setahun. Ada yang bilang hampir Rp60 triliun: dua pilar koin — kiri Rp25 T
    (riset CME), kanan ~Rp60 T (CITA) jauh lebih tinggi; kartu berita sumber bergantian."""
    sid = "R08"
    stage((0, 0, 2.6), 1.6)
    ped("pdL", 1.05, "hd_blue", (-1.35, 0, 0))
    ped("pdR", 1.05, "hd_red", (1.35, 0, 0))
    u = .074
    oo = []
    for nm, x, v, t, d in (("pA", -1.35, 25, 26.09, 12), ("pB", 1.35, 60, 28.77, 18)):
        mb = W.MB(nm)
        for k in range(int(v * u / .2)):
            mb.cyl(0, 0, k * .2, k * .2 + .17, .74, "coin_g", n=24)
        ob = mb.build((x, 0, .45))
        V.glow(ob, {"coin_g": .5})
        grow(ob, fr(sid, t), fr(sid, t) + d)
        oo.append(ob)
    vA = blue("vA", "Rp25 T / TAHUN", (-1.35, -.95, .45 + 25 * u + .4), .3)
    stamp_in(vA, fr(sid, 26.09), 1.0, 6)
    vB = red("vB", "~Rp60 T", (1.35, -.95, .45 + 60 * u + .4), .46)
    stamp_in(vB, fr(sid, 28.77), 1.0, 6)
    lA = navy("lA", "RISET CME", (-1.35, -1.0, .62), .26)
    pop_in(lA, fr(sid, 25.7), 1.0, 6)
    lB = navy("lB", "CITA", (1.35, -1.0, .62), .26)
    pop_in(lB, fr(sid, 28.2), 1.0, 6)
    nA = card("nA", "nw_cme", 1.25, (1.4, .6, 2.0), -.1, .95, sid, 26.4)
    vanish(nA, fr(sid, 28.5), 5)
    card("nB", "nw_cita", 1.25, (-1.4, .7, 3.75), .1, .95, sid, 29.25)
    camera(sid, [(25.50, (0, 0, 2.4), -86, 7, 13.2), (28.0, (0, 0, 2.5), -89, 7, 12.9),
                 (30.70, (0, 0, 2.6), -92, 7, 12.6)], lens=24)
    A_["PB"] = (oo[1], (0, 0, 3.0))


# ================================================================== KEJUTAN 2
def r09(n, A_):
    """Sampai Oktober, Bea Cukai nyita 1,7 miliar batang: razia GUDANG ROKOK ILEGAL di kampung buruh — mobil dinas
    Bea Cukai berotator, petugas berseragam, kardus sitaan bergaris kuning, truk sitaan; kardus terus ditumpuk;
    pelat JAN-OKT 2026 -> 1,7 MILIAR BATANG -> DISITA; kartu berita DDTCNews."""
    sid = "R09"
    info = kota(n)
    gd = info["gud"]
    sx, sy, sz = gd["seized"]
    cx, cy, cz = gd["center"]
    az = -102
    rz = face(az)
    adds = []                                                    # tumpukan sitaan bertambah
    for k in range(6):
        mbk = W.MB(f"sz{k}")
        WR.carton(mbk, 0, 0, 0, 1.1, .8, .7, "crate")
        o = mbk.build((sx - 1.6 + (k % 3) * 1.15, sy - .45 + (k // 3) * .85, G0 + 2.1))
        pop_in(o, fr(sid, 31.2 + k * .45), 1.0, 6)
        adds.append(o)
    tx = gd["sita_tx"]
    pop_in(tx, fr(sid, 34.22), 1.0, 6)
    p0 = navy("p0", "JAN-OKT 2026", (cx, cy - 8, G0 + 16.6), 1.2, rz)
    pop_in(p0, fr(sid, 30.97), 1.0, 6)
    p1 = gold("p1", "1,7 MILIAR BATANG", (cx, cy - 8, G0 + 13.8), 2.0, rz)
    stamp_in(p1, fr(sid, 32.76), 1.0, 6)
    p2 = red("p2", "DISITA", (cx + 4, cy - 8, G0 + 10.9), 1.8, rz)
    stamp_in(p2, fr(sid, 32.3), 1.0, 6)
    nw = G.img_plane("nw", "nw_sita", w=13.0, loc=(cx - 7, cy - 10, G0 + 5.0), rot_z=rz + .1, em=.95)
    pop_in(nw, fr(sid, 33.6), 1.0, 9)
    camera(sid, [(30.70, (cx - 6, cy - 14, 3.0), -118, 30, 70), (32.6, (cx - 2, cy - 10, 6.0), -108, 18, 52),
                 (35.10, (cx, cy - 9, 7.5), -100, 14, 48)], lens=24)
    A_["SZ"] = (adds[0], (0, 0, 0))


def r10(n, A_):
    """Tapi kata Kementerian Keuangan, yang masih beredar belasan miliar batang: kota dari udara (timur) — mobil boks
    hitam di boulevard, kapal kayu di cove, gudang; penanda merah bermunculan di atas tiap titik peredaran; kartu
    berita Bisnis; pelat MASIH BEREDAR + BELASAN MILIAR BATANG."""
    sid = "R10"
    info = kota(n)
    cv = info["cove"]
    spots = [tuple(b.location) for b in cv["boats"]] + [tuple(cv["truck"].location), tuple(cv["van2"].location),
                                                       info["gud"]["front"]]
    pins = []
    for k, (x, y, z) in enumerate(spots):
        p = pin(f"pin{k}", (x, y, max(G0, z) + 12.0), 8.5)
        p.rotation_euler.z = face(-112)
        pop_in(p, fr(sid, 37.4 + .18 * k), 5.0 / 5.0, 7)
        pins.append(p)
    for k, v in enumerate(info["vans"]):
        s = v.scale.x
        p = pin(f"pinv{k}", (0, 0, 12.0 / s), 8.5 / s)
        p.parent = v
        p.rotation_euler.z = face(-112) - v.rotation_euler.z
        pop_in(p, fr(sid, 37.6 + .15 * k), 1.0, 7)
    nw = G.img_plane("nw", "nw_beredar", w=52.0, loc=(198, -86, G0 + 62.0), rot_z=face(-112), em=.95)
    pop_in(nw, fr(sid, 35.6), 1.0, 9)
    p1 = navy("p1", "MASIH BEREDAR", (198, -86, G0 + 49.0), 5.4, face(-112))
    pop_in(p1, fr(sid, 37.41), 1.0, 6)
    p2 = red("p2", "BELASAN MILIAR BATANG", (198, -86, G0 + 35.0), 6.4, face(-112))
    stamp_in(p2, fr(sid, 38.06), 1.0, 6)
    camera(sid, [(35.10, (196, -70, 10), -122, 46, 300), (37.4, (198, -78, 20), -114, 40, 250),
                 (39.70, (198, -80, 24), -110, 36, 230)], lens=24)
    A_["P"] = (pins[0], (0, 0, 0))


def r11(n, A_):
    """Kira-kira cuma satu dari sepuluh yang ketangkep: sepuluh bungkus polos dalam 2 baris di cakram; satu
    tertangkap kurungan yang jatuh dari atas, sembilan lainnya kabur ke samping; pelat 1 DARI 10 + KETANGKEP +
    HITUNGAN KASAR."""
    sid = "R11"
    stage((0, 0, 2.4), 1.6)
    ped("pd", 2.9, "hd_navy", (0, .2, 0), h=.35)
    rnd = random.Random(3)
    packs = []
    for k in range(10):
        i, j = k % 5, k // 5
        x, y = (i - 2) * 1.1, .9 - j * 1.25
        pk = pack(f"pk{k}", 1.4, (x, y, .35), 0.0, polos=True)
        pop_in(pk, fr(sid, 39.8) + k, 1.4, 5)
        packs.append(pk)
        if k != 7:
            f0 = fr(sid, 41.54) + rnd.randint(0, 6)
            arc_move(pk, f0, f0 + 14, (x, y, .35), (x * 3.2 + (2 if x >= 0 else -2), y + 3, .35), 1.4, "in")
    cg = cage("cg", (packs[7].location.x, packs[7].location.y, .35), 1.15, .85, 1.75)
    slam(cg, fr(sid, 40.53), 6.0, .35, 6, 1.0)
    p0 = navy("p0", "HITUNGAN KASAR", (0, -1.4, 5.9), .26)
    pop_in(p0, fr(sid, 39.85), 1.0, 6)
    p1 = gold("p1", "1 DARI 10", (0, -1.4, 4.65), .6)
    stamp_in(p1, fr(sid, 40.53), 1.0, 6)
    p2 = green("p2", "KETANGKEP", (0, -1.4, 3.55), .38)
    pop_in(p2, fr(sid, 41.54), 1.0, 6)
    camera(sid, [(39.70, (0, .2, 2.0), -90, 20, 12.2), (42.35, (0, .2, 2.2), -86, 16, 11.8)], lens=24)
    A_["CG"] = (cg, (0, 0, .8))


def r12(n, A_):
    """Yang rugi bukan cuma negara. Pabrik legal sama pekerjanya juga: kawasan PABRIK ROKOK LEGAL (gedung produksi,
    kantor, buruh, tronton); panah merah turun di atas pabrik; pelat BUKAN CUMA NEGARA -> PABRIK LEGAL + PEKERJA ->
    IKUT RUGI."""
    sid = "R12"
    info = kota(n)
    ox, oy, oz = info["fac"]["office"]
    az = -116
    rz = face(az)
    bx, by = ox + 4, oy - 12
    p0 = navy("p0", "BUKAN CUMA NEGARA", (bx, by, oz + 19.0), 2.0, rz)
    pop_in(p0, fr(sid, 42.65), 1.0, 6)
    vanish(p0, fr(sid, 44.8))
    p1 = blue("p1", "PABRIK LEGAL", (bx, by, oz + 19.0), 2.4, rz)
    stamp_in(p1, fr(sid, 44.95), 1.0, 6)
    p2 = sb("p2", "+ PEKERJA", (bx, by, oz + 15.0), 1.9, "hd_navy", rot_z=rz)
    pop_in(p2, fr(sid, 45.98), 1.0, 6)
    p3 = red("p3", "IKUT RUGI", (bx, by, oz + 10.2), 2.4, rz)
    stamp_in(p3, fr(sid, 46.4), 1.0, 6)
    ad = arrow_down("ad", (bx + 12, by + 2, oz + 12), 4.0)
    ad.rotation_euler.z = rz
    pop_in(ad, fr(sid, 46.4), 4.0 / 4.0, 7)
    camera(sid, [(42.35, (ox + 10, oy + 10, 10), -128, 40, 150), (44.8, (ox + 6, oy - 4, 16), -120, 24, 100),
                 (47.10, (bx + 4, by + 2, 18), -114, 18, 88)], lens=24)
    A_["OF"] = (p1, (0, 0, 0))


def r13(n, A_):
    """Rp25 triliun itu, menurut riset CME, cukup buat sekitar 1,7 juta beasiswa setahun: tumpukan koin Rp25 T di
    kiri; koin melengkung ke kanan berubah jadi deret topi wisuda yang bermunculan; pelat Rp25 T -> 1,7 JUTA BEASISWA
    / TAHUN."""
    sid = "R13"
    stage((0, 0, 2.6), 1.6)
    ped("pdL", .95, "hd_gold", (-2.3, 0, 0))
    ped("pdR", 2.0, "hd_gold", (1.3, .4, 0), h=.35)
    cs = W.MB("cs")
    for k in range(9):
        cs.cyl(0, 0, k * .2, k * .2 + .17, .62, "coin_g", n=24)
    co = cs.build((-2.3, 0, .45))
    V.glow(co, {"coin_g": .5})
    grow(co, fr(sid, 47.2), fr(sid, 47.2) + 10)
    vA = gold("vA", "Rp25 T", (-2.3, -.9, 2.75), .42)
    stamp_in(vA, fr(sid, 47.2), 1.0, 6)
    lA = navy("lA", "RISET CME", (-2.3, -.9, 2.15), .24)
    pop_in(lA, fr(sid, 48.78), 1.0, 6)
    SO.coin_arc("c", sid, 49.9, 16, (-2.3, 0, 2.2), (1.25, .4, 1.0), .07, .45, 2.2, 6, 14)
    rnd = random.Random(2)
    for k in range(12):
        i, j = k % 4, k // 4
        tm = W.MB(f"tg{k}")
        toga(tm, 0, 0, 0, .95)
        o = tm.build((1.3 + (i - 1.5) * 1.0, .4 + .95 - j * .95, .35 + (2 - j) * .25))
        o.rotation_euler.z = rnd.uniform(-.35, .35)
        V.glow(o, {"toga_t": .8})
        pop_in(o, fr(sid, 50.6) + int(k * 1.6), 1.0, 5)
    p1 = gold("p1", "1,7 JUTA BEASISWA", (.3, -1.2, 4.85), .44)
    stamp_in(p1, fr(sid, 50.58), 1.0, 6)
    p2 = navy("p2", "/ TAHUN", (1.6, -1.2, 4.0), .32)
    pop_in(p2, fr(sid, 52.43), 1.0, 6)
    camera(sid, [(47.10, (0, 0, 2.4), -84, 14, 13.4), (50.2, (0, 0, 2.4), -90, 14, 13.0),
                 (53.35, (0, 0, 2.4), -96, 14, 12.6)], lens=24)
    A_["TG"] = (co, (0, 0, 1.0))


def r14(n, A_):
    """Terus kenapa orang tetap beli? Simpel: warung rokok 24 jam dari dekat — pembeli di depan etalase, bungkus polos
    disodorkan di meja; pelat KENAPA TETAP BELI? lalu SIMPEL. menghentak."""
    sid = "R14"
    info = kota(n)
    cx, y0 = info["warung"]["cx"], Q.ROW_N
    az = -100
    rz = face(az)
    L.character("buyer", "mahasiswa", (cx + 1.9, y0 - 1.0, G0), math.pi * .8, hold="card")
    pk = pack("pk", .55, (cx + .2, y0 + .35, G0 + 1.4), .3, polos=True)
    pop_in(pk, fr(sid, 54.3), .55, 6)
    p1 = blue("p1", "KENAPA TETAP BELI?", (cx - .1, y0 - 1.3, G0 + 3.4), .3, rz)
    stamp_in(p1, fr(sid, 53.73), 1.0, 6)
    p2 = gold("p2", "SIMPEL.", (cx - .1, y0 - 1.4, G0 + 2.4), .46, rz)
    stamp_in(p2, fr(sid, 55.85), 1.0, 6)
    camera(sid, [(53.35, (cx + 1.5, y0 - .5, G0 + 2.2), -116, 16, 12.0), (55.0, (cx + .5, y0 - .2, G0 + 2.4), -108,
                                                                          14, 10.6),
                 (56.70, (cx, y0 - .2, G0 + 2.5), -102, 13, 10.0)], lens=24)
    A_["PK"] = (pk, (0, 0, .3))


def r15(n, A_):
    """Harganya jauh lebih murah, karena nggak bayar cukai: dua batang harga bertumpuk — kiri LEGAL Rp26.000 =
    Rp7.000 (pabrik, biru) + Rp19.000 (cukai+pajak, merah); kanan ILEGAL cuma batang biru, potongan merah dicoret X;
    pelat TANPA CUKAI -> JAUH LEBIH MURAH."""
    sid = "R15"
    stage((0, 0, 2.6), 1.6)
    ped("pdL", 1.0, "hd_blue", (-1.45, 0, 0))
    ped("pdR", 1.0, "hd_red", (1.45, 0, 0))
    u = .17
    aL = bar("aL", (-1.45, 0, .45), 7 * u, "hd_blue", 1.3)
    grow(aL, fr(sid, 56.8), fr(sid, 56.8) + 8)
    aR = bar("aR", (-1.45, 0, .45 + 7 * u), 19 * u, "hd_red", 1.3)
    grow(aR, fr(sid, 57.1), fr(sid, 57.1) + 10)
    bL = bar("bL", (1.45, 0, .45), 7 * u, "hd_blue", 1.3)
    grow(bL, fr(sid, 56.95), fr(sid, 56.95) + 8)
    gh = W.MB("gh")                                               # potongan cukai hilang (rangka tipis)
    for (x0, x1) in ((-.66, -.6), (.6, .66)):
        gh.box(1.45 + x0, -.66, .45 + 7 * u, 1.45 + x1, -.6, .45 + 26 * u, "hd_red")
    gh.box(1.45 - .66, -.66, .45 + 26 * u - .06, 1.45 + .66, -.6, .45 + 26 * u, "hd_red")
    go = gh.build()
    pop_in(go, fr(sid, 58.35), 1.0, 6)
    xm = V.xmark("xm", (1.45, -.75, .45 + 16.5 * u), .9, "hd_red", 1.0)
    stamp_in(xm, fr(sid, 58.93), 1.0, 5)
    tL = navy("tL", "LEGAL", (-1.45, -.95, .62), .28)
    tR = navy("tR", "ILEGAL", (1.45, -.95, .62), .28)
    for o in (tL, tR):
        pop_in(o, fr(sid, 56.85), 1.0, 6)
    vL = gold("vL", "Rp26.000", (-1.45, -.9, .45 + 26 * u + .35), .36)
    pop_in(vL, fr(sid, 57.0), 1.0, 6)
    cL = red("cL", "CUKAI+PAJAK Rp19.000", (-1.2, -.95, .45 + 15 * u), .22)
    pop_in(cL, fr(sid, 57.3), 1.0, 6)
    p1 = red("p1", "TANPA CUKAI", (1.45, -1.0, .45 + 26 * u + .35), .32)
    stamp_in(p1, fr(sid, 58.93), 1.0, 6)
    p2 = green("p2", "JAUH LEBIH MURAH", (0, -1.25, .45 + 26 * u + 1.35), .4)
    stamp_in(p2, fr(sid, 57.76), 1.0, 6)
    camera(sid, [(56.70, (0, 0, 2.5), -93, 7, 13.6), (59.78, (0, 0, 2.6), -87, 7, 13.0)], lens=24)
    A_["BL"] = (bL, (0, 0, 1.0))


# ================================================================== PELAJARAN
def r16(n, A_):
    """Pelajaran buat yang jualan: bohlam ide emas di cakram; pelat PELAJARAN + BUAT YANG JUALAN."""
    sid = "R16"
    stage((0, 0, 2.4), 1.5)
    ped("pd", 1.2, "hd_gold", (0, 0, 0))
    bl = W.MB("bl")
    bl.cyl(0, 0, 1.0, 1.55, .42, "il_chrome", n=14, r_top=.52)
    for k in range(3):
        bl.cyl(0, 0, 1.05 + k * .16, 1.13 + k * .16, .46, "il_steel", n=14)
    bd = bl.build((0, 0, .45))
    pop_in(bd, fr(sid, 59.85), 1.0, 7)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=32, ring_count=16, location=(0, 0, 3.15))
    lo = bpy.context.active_object
    lo.name = "bl_on"
    bpy.ops.object.shade_smooth()
    lo.data.materials.append(lp.mat("n_gold", emission=1.6))
    pop_in(lo, fr(sid, 59.9), 1.0, 6)
    p = gold("p", "PELAJARAN", (0, -1.2, 3.65), .66)
    stamp_in(p, fr(sid, 59.85), 1.0, 6)
    p2 = navy("p2", "BUAT YANG JUALAN", (0, -1.2, 2.55), .34)
    pop_in(p2, fr(sid, 60.6), 1.0, 6)
    camera(sid, [(59.78, (0, 0, 2.6), -96, 8, 11.0), (61.95, (0, 0, 2.7), -86, 8, 10.4)], lens=24)
    A_["BD"] = (bd, (0, 0, 0))


def r17(n, A_):
    """kalau saingan bisa jual jauh lebih murah, jangan ikut perang harga: dua lapak — SAINGAN (kanan) harga terus
    turun dengan panah merah, KAMU (kiri) tergoda ikut turun; X merah raksasa menghentak; pelat JANGAN IKUT PERANG
    HARGA."""
    sid = "R17"
    stage((0, 0, 2.4), 1.6)
    ped("pdL", 1.25, "hd_blue", (-1.7, 0, 0))
    ped("pdR", 1.25, "hd_red", (1.7, 0, 0))
    sL = stall("sL", (-1.7, 0, .45), "st_aw_b", 1.1)
    sR = stall("sR", (1.7, 0, .45), "st_aw_r", 1.1)
    for o in (sL, sR):
        pop_in(o, fr(sid, 62.0), 1.0, 6)
    for k, (x, polos) in enumerate(((-2.2, False), (-1.7, False), (-1.2, False), (1.2, True), (1.7, True),
                                    (2.2, True))):
        pk = pack(f"pk{k}", .62, (x * 1.1 if abs(x) > 1.5 else x * 1.0, -.05, .45 + .88), 0.0, polos=polos)
        pop_in(pk, fr(sid, 62.1) + k, .62, 5)
    lL = navy("lL", "KAMU", (-1.7, -.9, 3.05), .32)
    lR = sb("lR", "SAINGAN", (1.7, -.9, 3.05), .32, "hd_red")
    pop_in(lR, fr(sid, 62.27), 1.0, 6)
    pop_in(lL, fr(sid, 62.6), 1.0, 6)
    ad = arrow_down("ad", (2.9, -.6, 2.0), .8)
    pop_in(ad, fr(sid, 63.4), .8, 6)
    anim(ad, "location", fr(sid, 63.4), fr(sid, 64.3), (2.9, -.6, 2.6), (2.9, -.6, 1.5), "inout")
    p0 = green("p0", "JAUH LEBIH MURAH", (1.4, -1.0, 3.45), .3)
    pop_in(p0, fr(sid, 63.4), 1.0, 6)
    vanish(p0, fr(sid, 64.4))
    xm = V.xmark("xm", (0, -1.5, 2.1), 2.3, "hd_red", 1.2)
    stamp_in(xm, fr(sid, 64.4), 1.0, 5)
    p1 = red("p1", "JANGAN IKUT", (0, -1.6, 5.4), .5)
    stamp_in(p1, fr(sid, 64.4), 1.0, 6)
    p2 = gold("p2", "PERANG HARGA", (0, -1.6, 4.25), .56)
    stamp_in(p2, fr(sid, 65.0), 1.0, 6)
    neon_cam(sid, 61.95, 66.55, 2.4, 11.6, (-87, -93))
    A_["X"] = (xm, (0, 0, 0))


def r18(n, A_):
    """Hitung dulu HPP-mu, terus cari cara menang selain harga: HP kalkulator HPP muncul dulu; lalu tiga podium
    MENANG SELAIN HARGA — mahkota KUALITAS, centang LAYANAN, pelanggan setia LANGGANAN."""
    sid = "R18"
    stage((0, 0, 2.4), 1.6)
    ped("pd", 1.3, "hd_gold", (0, .6, 0))
    ph = SO.phone("ph", "scr_sheet", 3.6, (0, .6, .45), 0.0, sid, 66.6, n, .25)
    anim(ph["root"], "location", fr(sid, 67.75), fr(sid, 68.2), (0, .6, .45), (0, .6, -5.0), "in")
    p0 = blue("p0", "HITUNG HPP DULU", (0, -.9, 4.6), .46)
    stamp_in(p0, fr(sid, 66.81), 1.0, 6)
    vanish(p0, fr(sid, 67.8))
    items = []
    for k, (x, col, lab, t) in enumerate(((-1.85, "hd_gold", "KUALITAS", 68.3), (0, "hd_blue", "LAYANAN", 68.55),
                                          (1.85, "hd_green", "LANGGANAN", 68.85))):
        pdk = ped(f"pd{k}", .78, col, (x, -.6, 0))
        for o in (pdk if isinstance(pdk, tuple) else (pdk,)):
            if hasattr(o, "scale"):
                pop_in(o, fr(sid, t - .1), tuple(o.scale), 5)
        lb = sb(f"lb{k}", lab, (x, -1.5, 2.75), .25, "hd_navy")
        pop_in(lb, fr(sid, t), 1.0, 5)
        items.append(lb)
    cr = V.crown("cr", (-1.85, -.6, .5), .8, "hd_gold", .6)
    pop_in(cr, fr(sid, 68.3), .85, 6)
    spin(cr, fr(sid, 68.3), n_all(n), .5)
    ok = L.checkmark("ok", (0, -.7, .6), .85)
    pop_in(ok, fr(sid, 68.55), .85, 6)
    cu = L.character("cu", "hijab", (1.85, -.6, .45), 0.0, s=.95)
    pop_in(cu["body"], fr(sid, 68.85), .95, 6)
    p1 = gold("p1", "MENANG SELAIN HARGA", (0, -1.4, 4.4), .48)
    stamp_in(p1, fr(sid, 68.29), 1.0, 6)
    camera(sid, [(66.55, (0, 0, 2.4), -94, 9, 11.4), (68.2, (0, 0, 2.4), -90, 9, 11.8),
                 (69.90, (0, 0, 2.4), -87, 9, 11.6)], lens=24)
    A_["PH"] = (items[1], (0, 0, 0))


def r19(n, A_):
    """Kalkulatornya ada di link bio: HP layar kalkulator HPP di cakram emas, lencana; pelat LINK DI BIO."""
    sid = "R19"
    stage((0, 0, 2.6), 1.5)
    ped("pd", 1.3, "hd_gold", (0, .2, 0))
    ph = SO.phone("ph", "scr_sheet", 4.3, (0, .2, .45), 0.0, sid, 69.95, n, .25)
    bd = HP.badge("bd", (1.6, -.4, 4.0), .55)
    pop_in(bd, fr(sid, 70.5), 1.0, 7)
    p0 = blue("p0", "KALKULATOR HPP", (0, -.9, 5.3), .42)
    stamp_in(p0, fr(sid, 70.0), 1.0, 6)
    lb = gold("lb", "LINK DI BIO", (0, -.9, 1.9), .5)
    stamp_in(lb, fr(sid, 71.39), 1.0, 6)
    neon_cam(sid, 69.90, 72.20, 2.8, 12.4, (-92, -88))
    A_["PH"] = (ph["root"], (0, 0, 3.6))


# ================================================================== CTA
def r20(n, A_):
    """Menurut kamu ini salah siapa? Pembelinya, penjualnya, atau pengawasnya?: tiga podium — PEMBELI (karakter
    memegang bungkus), PENJUAL (lapak mini + bungkus polos), PENGAWAS (petugas berseragam + kaca pembesar)."""
    sid = "R20"
    stage((0, 0, 2.4), 1.6)
    for k, (x, col) in enumerate(((-2.0, "hd_blue"), (0, "hd_gold"), (2.0, "hd_navy"))):
        ped(f"pd{k}", .9, col, (x, 0, 0))
    bu = L.character("bu", "mahasiswa", (-2.0, 0, .45), 0.0, s=1.1, hold="card")
    pop_in(bu["body"], fr(sid, 74.15), 1.1, 6)
    st = stall("st", (0, 0, .45), "st_aw_r", .95)
    pop_in(st, fr(sid, 75.1), 1.0, 6)
    pk = pack("pk", .7, (0, -.05, .45 + .76), 0.0, polos=True)
    pop_in(pk, fr(sid, 75.15), .7, 6)
    of = WR.officer("of", (2.0, 0, .45), 0.0, hold="tablet")
    pop_in(of["body"], fr(sid, 76.08), 1.1, 6)
    for k, (x, body, t, f_) in enumerate(((-2.0, "PEMBELI?", 74.15, blue), (0, "PENJUAL?", 75.1, gold),
                                          (2.0, "PENGAWAS?", 76.08, navy))):
        p = f_(f"p{k}", body, (x, -1.0, 3.35), .29)
        stamp_in(p, fr(sid, t), 1.0, 6)
    p0 = red("p0", "SALAH SIAPA?", (0, -1.1, 4.5), .56)
    stamp_in(p0, fr(sid, 73.15), 1.0, 6)
    neon_cam(sid, 72.20, 77.30, 2.3, 12.6, (-87, -92))
    A_["ST"] = (st, (0, 0, 1.0))


def r21(n, A_):
    """Tulis di komen: gelembung komentar 3D, jawaban PEMBELI! / PENJUAL! / PENGAWAS! bermunculan; pelat TULIS DI
    KOMEN."""
    sid = "R21"
    stage((0, 0, 2.6), 1.5)
    ped("pd", 1.2, "hd_blue", (0, .3, 0))
    bb = W.MB("bb")
    L.rbox(bb, -1.1, -.25, .9, 1.1, .25, 2.3, "c_white", c=.4)
    bb.prism_y([(-.6, .95), (-.1, .95), (-.75, .45)], -.2, .2, "c_white")
    for k in range(3):
        bb.box(-.55 + k * .5, -.3, 1.48, -.35 + k * .5, -.24, 1.68, "hd_ink")
    bo = bb.build((0, .3, 0))
    pop_in(bo, fr(sid, 77.35), 1.0, 6)
    for k, (body, col, x, z) in enumerate((("PEMBELI!", "hd_blue", -1.5, 3.55), ("PENJUAL!", "hd_gold", 1.5, 3.05),
                                           ("PENGAWAS!", "hd_navy", -1.45, 2.5))):
        b = sb(f"b{k}", body, (x, -.4, z), .32, col)
        pop_in(b, fr(sid, 77.45) + 4 * k, 1.0, 6)
    p = blue("p", "TULIS DI KOMEN", (0, -1.2, 4.5), .5)
    stamp_in(p, fr(sid, 77.40), 1.0, 6)
    camera(sid, [(77.30, (0, 0, 2.6), -94, 8, 11.4), (78.45, (0, 0, 2.6), -88, 8, 10.8)], lens=24)
    A_["P"] = (p, (0, 0, .4))


def r22(n, A_):
    """Follow biar nggak ketinggalan, fren: dari warung rokok kamera naik mundur jauh sampai seluruh kota terlihat —
    Kas Negara, Kantor Bea Cukai, pabrik legal, gudang razia, kebun tembakau, cove penyelundup, laut."""
    sid = "R22"
    info = kota(n)
    cx, y0 = info["warung"]["cx"], Q.ROW_N
    camera(sid, [(78.45, (cx, y0 - .2, G0 + 2.2), -98, 14, 12), (79.6, (cx + 30, y0 - 20, 6.0), -102, 34, 170),
                 (81.2, (70, -50, 4.0), -106, 46, 620)], lens=24)
    an = bpy.data.objects.new("wr_anchor", None)
    lp._link(an)
    an.location = (cx, y0, G0 + 2.0)
    A_["WR"] = (an, (0, 0, 0))


SCENES = {f"R{i:02d}": globals()[f"r{i:02d}"] for i in range(1, 23)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
