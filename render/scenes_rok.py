"""Adegan "Uang rokok vs uang beras" (ROK).
Rumus 3K: KAIL (nggak punya uang buat beli beras, tapi rokoknya nggak pernah putus; Ustaz Solmed masuk bisnis rokok
setelah ada orang minta beras sambil bawa rokok) -> KEJUTAN 1 (hitung: sebungkus Rp35 rb = 2,5 kg beras; sehari
sebungkus = Rp1.050.000 sebulan, padahal garis kemiskinan Rp669.235/orang/bulan) -> KEJUTAN 2 (bukan 1-2 orang: BPS
Maret 2026 belanja rokok & tembakau Rp94.180 > padi-padian Rp92.141; di garis kemiskinan rokok kretek filter urutan
kedua setelah beras) -> PELAJARAN (produk kebiasaan tetap dibeli walau uang sempit; bisnis rokok susah mati; tapi
pengeluaran kecil rutin bikin dompet bocor; catat sebulan, template di link bio) -> CTA (uang rokok di rumahmu sebulan
berapa? cerita di komen; follow).
Dunia: kota diorama luas (world_rok) — 11 dari 21 adegan di kota; studio panggung TEBAL non-neon.
Bungkus rokok GENERIK tanpa merek; tokoh nyata TIDAK digambarkan (nama hanya teks pelat); lembaga hanya teks biasa.

  PSB_TEX=DIR python3 render/scenes_rok.py -- --scene R01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_tpg as ST  # noqa: E402  (helper pelat/kamera/bar; TIMELINE-nya ditimpa di bawah)
import scenes_idm as SI  # noqa: E402
import scenes_gok as SG  # noqa: E402
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_gta as G  # noqa: E402
import world_laundry as L  # noqa: E402
import world_vap as V  # noqa: E402
import world_hotel as H  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_tpg as WT  # noqa: E402
import world_nkh as NK  # noqa: E402
import world_rok as WR  # noqa: E402
import scenes_nkh as K  # noqa: E402
import scenes_ojl as SO  # noqa: E402
import scenes_kcf as KC  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in, arc_move  # noqa: E402

TIMELINE = [("R01", 0.00), ("R02", 4.02), ("R03", 6.34), ("R04", 9.42), ("R05", 12.74), ("R06", 14.15),
            ("R07", 19.53), ("R08", 22.87), ("R09", 27.17), ("R10", 29.99), ("R11", 33.03), ("R12", 36.85),
            ("R13", 42.71), ("R14", 47.51), ("R15", 50.93), ("R16", 53.13), ("R17", 57.55), ("R18", 60.31),
            ("R19", 63.97), ("R20", 68.09), ("R21", 70.35)]
END_T = 72.4
CITY = {"R01", "R02", "R03", "R04", "R09", "R10", "R13", "R14", "R15", "R19", "R21"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
G0 = WR.G0
ROW_N = WR.Q.ROW_N
pulse, vanish, spin, face, slam = SG.pulse, SG.vanish, SG.spin, SG.face, SG.slam
ped, card, grow = SI.ped, SI.card, SI.grow
stamp_in, bob, drop, pin = KC.stamp_in, KC.bob, KC.drop, KC.pin
CLAMP = KC.CLAMP
cp, cam_pt, anchor = ST.cp, ST.cam_pt, ST.anchor
sb, gold, red, green, navy, crm, wheat = KC.sb, KC.gold, KC.red, KC.green, KC.navy, ST.crm, ST.wheat

lp.PAL.update({"kr_box": "#B88A55", "kr_box2": "#A77A47", "rk_grn": "#1F6B45", "rk_grn2": "#123E28", "rk_pod1": "#E3B04A", "rk_pod2": "#B9BEC8",
               "rk_tile_t": "#D8342A", "rk_wal": "#6B3F22", "rk_wal2": "#4E2C16", "rk_puddle": "#C99A2E"})
SI.DARK.update({"rk_grn": "rk_grn2"})


def dgreen(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "rk_grn", rot_z, "hd_white", em=.18, txt_em=.3)


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def kota(n, people=True):
    CLAMP[0] = None
    return WR.city_rok(n_all(n), people=people)


def stage(theme="money", c=(0, 0, 2.4), s=1.5, lim=2.15):
    CLAMP[0] = lim
    return WR.studio(c, s, theme=theme)


def st_cam(sid, t0, t1, z=2.4, d=12.6, sweep=(-84, -96), el=7):
    KC.st_cam(sid, t0, t1, z, d, sweep, el)


# ------------------------------------------------------------------ properti
def pack3d(name, loc, h=1.0, img="pack_rok_a", key_="rk_pack_r", rot_z=0.0, em=.75):
    """bungkus rokok GENERIK bertekstur (muka depan = gambar pack_rok_*: peringatan + 'KRETEK FILTER', tanpa merek)."""
    w, d = h * .68, h * .3
    mb = W.MB(name)
    mb.box(-w / 2, -d / 2, 0, w / 2, d / 2, h, "rk_pack_w")
    mb.box(-w / 2 - .004, -d / 2 + .01, h * .82, w / 2 + .004, d / 2 - .01, h * .88, key_)
    ob = mb.build(loc)
    fp = G.img_plane(name + "_f", img, h=h * .995, loc=(0, -d / 2 - .006, .002), em=em)
    fp.parent = ob
    ob.rotation_euler.z = rot_z
    return ob


def sack3d(name, loc, h=1.6, rot_z=0.0, em=.75):
    """karung beras bertekstur (label 'BERAS MEDIUM 5 KG')."""
    w, d = h * .8, h * .42
    mb = W.MB(name)
    L.rbox(mb, -w / 2, -d / 2, 0, w / 2, d / 2, h, "rk_sack", c=.12 * h)
    mb.cyl(0, 0, h * .96, h * 1.08, .16 * h, "rk_sack", n=8, r_top=.05 * h)
    ob = mb.build(loc)
    fp = G.img_plane(name + "_f", "beras_rok", h=h * .86, loc=(0, -d / 2 - .012, h * .06), em=em)
    fp.parent = ob
    ob.rotation_euler.z = rot_z
    return ob


def bowl_empty(name, loc=(0, 0, 0), s=1.0):
    mb = W.MB(name)
    mb.cyl(0, 0, 0, .1 * s, .26 * s, "rk_bowl", n=18, r_top=.34 * s)
    mb.cyl(0, 0, .1 * s, .42 * s, .34 * s, "rk_bowl", n=22, r_top=.56 * s)
    mb.cyl(0, 0, .14 * s, .16 * s, .3 * s, "bd_dark2", n=18)
    return mb.build(loc)


def qmark(name, loc, size=6.0, rot_z=0.0, key_="q_red"):
    t = WK._text(name, "?", loc, size, key_, .8, depth=.5 * size / 6)
    t.rotation_euler.z = rot_z
    return t


def pack_rain(prefix, sid, t, n, center, spread=3.0, h=.9, z0=9.0, seed=1, dt=.06):
    rnd = random.Random(seed)
    imgs = (("pack_rok_a", "rk_pack_r"), ("pack_rok_b", "rk_pack_b"), ("pack_rok_c", "rk_pack_g"))
    out = []
    for k in range(n):
        im, kk = imgs[k % 3]
        x = center[0] + rnd.uniform(-spread, spread)
        y = center[1] + rnd.uniform(-spread * .4, spread * .4)
        ob = pack3d(f"{prefix}{k}", (x, y, center[2]), h * rnd.uniform(.85, 1.15), im, kk, rnd.uniform(-.5, .5))
        ob.rotation_euler.x = rnd.uniform(-.35, .35)
        drop(ob, fr(sid, t + dt * k), z0, 8)
        out.append(ob)
    return out


def factory_yard(info, n, seed=2):
    """halaman PABRIK KRETEK: tumpukan karton rokok di palet, truk boks parkir + satu truk keluar, pekerja lalu-lalang."""
    fx, fy, fz = info["kretek"]["face"]
    rnd = random.Random(seed)
    mb = W.MB("yard")
    for i in range(5):
        for j in range(2):
            x0, y0 = fx - 22 + i * 6.5, fy - 9 - j * 5.0
            mb.box(x0 - 1.6, y0 - 1.6, G0, x0 + 1.6, y0 + 1.6, G0 + .25, "rk_frame")
            for a in range(2):
                for b in range(2):
                    hh = rnd.choice((2, 3, 3))
                    for c in range(hh):
                        x, y, z = x0 - .75 + a * 1.5, y0 - .75 + b * 1.5, G0 + .25 + c * 1.0
                        mb.box(x - .7, y - .7, z, x + .7, y + .7, z + .96, "kr_box" if (a + b + c) % 2 else "kr_box2")
                        mb.box(x - .71, y - .71, z + .55, x + .71, y + .71, z + .7, WR.PACK_KEYS[(i + c) % 3])
    mb.build()
    trs = []
    for k, (x, y, rot) in enumerate(((fx + 16, fy - 12, math.pi / 2), (fx + 21, fy - 12, math.pi / 2),
                                     (fx + 26, fy - 14, math.pi / 2))):
        tr = WT.A.tronton(f"yt{k}", "box", livery=False)
        tr.scale = (.62, .62, .62)
        tr.rotation_euler.z = rot
        tr.location = (x, y, G0)
        trs.append(tr)
    tr = trs[0]
    for f, y in ((1, fy - 12), (n_all(n), fy - 12 - 1.6 * n_all(n) / 30)):
        tr.location = (fx + 16, y, G0)
        tr.keyframe_insert("location", frame=f)
    for k in range(8):
        x0 = fx - 24 + k * 6.0
        y0 = fy - 6.5 - (k % 3) * 4.6
        p = L.character(f"yw{k}", "pekerja" if k % 2 else "bapak", (x0, y0, G0 + .1), 0.0, s=L.CH_S * 1.2)
        L.walk_to(p, [(x0, y0), (x0 + (3 if k % 2 else -3), y0 - 3.0)], 1 + 9 * k, speed=1.4)
    return trs


# ================================================================== KAIL
def r01(n, A_):
    """Kamu pasti pernah lihat orang yang bilang nggak punya uang buat beli beras: dari udara kota diorama luas
    kamera menukik ke WARUNG SEMBAKO di Jalan UMKM; karung BERAS raksasa jatuh di depan warung; pelat NGGAK PUNYA UANG
    + BUAT BELI BERAS."""
    sid = "R01"
    info = kota(n)
    cx = info["hero"]["cx"]
    az = -96
    tgt = (cx - 1.0, ROW_N - 4.0, 3.0)
    camf = (tgt, az, 12, 21.0)
    camera(sid, [(0.0, (40, -30, 0), -98, 56, 520), (1.1, (cx, ROW_N - 6, 4), -100, 30, 80),
                 (2.2, tgt, az, 16, 26), (4.02, tgt, az, 12, 21.0)], lens=24)
    for k, dx in enumerate((-4.6, -2.4)):
        s_ = sack3d(f"sk{k}", (cx + dx, ROW_N - 6.2 + .3 * k, G0 + .1), 2.4, face(az) + (.25 if k else -.15))
        slam(s_, fr(sid, 3.3 + .12 * k), G0 + 16.0, G0 + .1, 6, 1.0)
    p0 = cp(navy, "p0", "NGGAK PUNYA UANG", camf, -.05, .44, .055)
    stamp_in(p0, fr(sid, 2.06), 1.0, 6)
    p1 = cp(gold, "p1", "BUAT BELI BERAS", camf, .1, .24, .06)
    stamp_in(p1, fr(sid, 3.3), 1.0, 6)
    A_["W"] = (anchor("w_a", (cx, ROW_N, G0 + 3)), (0, 0, 0))


def r02(n, A_):
    """tapi rokoknya nggak pernah putus: dekat perokok di depan warung (asap mengepul); bungkus rokok berjatuhan
    satu-satu menumpuk jadi menara di sampingnya; pelat ROKOKNYA + NGGAK PERNAH PUTUS."""
    sid = "R02"
    info = kota(n)
    cx = info["hero"]["cx"]
    sx, sy = cx + 6.0, ROW_N - 3.4
    az = -104
    tgt = (sx - .4, sy, 2.6)
    camf = (tgt, az, 10, 13.0)
    camera(sid, [(4.02, (sx - .4, sy, 2.4), -96, 8, 10.5), (6.34, tgt, az, 10, 13.0)], lens=24)
    imgs = (("pack_rok_a", "rk_pack_r"), ("pack_rok_b", "rk_pack_b"), ("pack_rok_c", "rk_pack_g"))
    for k in range(11):
        im, kk = imgs[k % 3]
        ob = pack3d(f"pk{k}", (sx + 1.25 + (k % 2) * .05, sy - .4, G0 + .1 + k * .62), .6, im, kk, face(az) + (k % 3 - 1) * .12)
        ob.rotation_euler.y = math.pi / 2
        ob.location.z += .27
        drop(ob, fr(sid, 4.2 + .17 * k), 5.0, 6)
    WT.smoke_puffs("sm2", (sx, sy, G0 + 2.6), n_all(n), 6, 5, .9)
    p0 = cp(crm, "p0", "ROKOKNYA", camf, -.06, .44, .06)
    stamp_in(p0, fr(sid, 4.26), 1.0, 6)
    p1 = cp(red, "p1", "NGGAK PERNAH PUTUS", camf, .05, .26, .055)
    stamp_in(p1, fr(sid, 4.86), 1.0, 6)
    A_["S"] = (anchor("s_a", (sx, sy, G0 + 2.4)), (0, 0, 0))


def r03(n, A_):
    """Ustaz Solmed bahkan pernah cerita, dia masuk bisnis rokok: kamera terbang ke utara melewati bukit cengkeh ke
    PABRIK ROKOK KRETEK (cerobong berasap); bungkus raksasa generik mendarat di halaman pabrik; pelat USTAZ SOLMED
    (teks) + MASUK BISNIS ROKOK."""
    sid = "R03"
    info = kota(n)
    fx, fy, fz = info["kretek"]["face"]
    chx, chy, chz = info["kretek"]["chim"]
    az = -100
    tgt = (fx + 2, fy - 8, 8.0)
    camf = (tgt, az, 12, 46.0)
    camera(sid, [(6.34, (fx - 10, fy - 40, 14), -92, 30, 120), (7.8, tgt, az, 14, 52), (9.42, tgt, az, 12, 46.0)],
           lens=24)
    factory_yard(info, n)
    WT.smoke_puffs("chs", (chx, chy, chz + 1), n_all(n), 8, 3, 3.2)
    pk = pack3d("gpk", (fx - 2, fy - 19, G0 + .1), 7.0, "pack_rok_a", "rk_pack_r", face(az) + .15)
    slam(pk, fr(sid, 9.0), G0 + 40, G0 + .1, 7, 1.0)
    p0 = cp(navy, "p0", "USTAZ SOLMED", camf, -.12, .44, .055)
    stamp_in(p0, fr(sid, 6.4), 1.0, 6)
    p1 = cp(red, "p1", "MASUK BISNIS ROKOK", camf, .08, .26, .055)
    stamp_in(p1, fr(sid, 8.45), 1.0, 6)
    A_["KR"] = (info["kretek"]["text"], (0, 0, 0))


def r04(n, A_):
    """setelah ada orang datang minta beras sambil bawa rokok: depan RUMAH kampung (pemilik rumah tidak tampak);
    tamu berdiri di depan pintu menyodorkan mangkuk kosong, tangan satunya merokok (asap mengepul); pelat MINTA BERAS
    + SAMBIL BAWA ROKOK."""
    sid = "R04"
    info = kota(n)
    hx, hy, hz = info["house"]["door"]
    az = 76
    tgt = (hx + 1.0, hy + 1.6, 2.3)
    camf = (tgt, az, 10, 9.5)
    camera(sid, [(9.42, (hx, hy + 6, 4), 96, 26, 26), (10.6, tgt, az, 12, 11), (12.74, tgt, az, 10, 9.5)],
           lens=24)
    g = WR.smoker("guest", "bapak", (hx + 1.1, hy + 1.5, G0 + .1), -.35, n_all(n), 4)
    g["p"]["armL"].rotation_euler = (-1.25, .1, 0)
    bw = bowl_empty("bowl", (0, 0, 0), .8)
    bw.parent = g["p"]["armL"]
    bw.location = (0, 0, -.62)
    bw.rotation_euler = (1.25, 0, 0)
    pop_in(bw, fr(sid, 10.5), 1.0, 6)
    sp = pack3d("gpk", (hx + 1.9, hy + 1.3, G0 + 2.1), .45, "pack_rok_b", "rk_pack_b", -.35 + math.pi)
    pop_in(sp, fr(sid, 11.3), 1.0, 6)
    bob(sp, fr(sid, 11.3) + 6, n_all(n), .08, 24)
    p0 = cp(gold, "p0", "MINTA BERAS", camf, -.12, .44, .06)
    stamp_in(p0, fr(sid, 10.56), 1.0, 6)
    p1 = cp(red, "p1", "SAMBIL BAWA ROKOK", camf, .08, .26, .055)
    stamp_in(p1, fr(sid, 11.42), 1.0, 6)
    A_["H"] = (anchor("h_a", (hx, hy, G0 + 2.4)), (0, 0, 0))


# ================================================================== KEJUTAN 1
def r05(n, A_):
    """Coba kita hitung: kalkulator raksasa berdiri, layar '35.000 x 30'; tombol-tombol muncul; pelat COBA KITA
    HITUNG."""
    sid = "R05"
    stage("money")
    calc = H.calculator("calc", 1.25).build((0, .5, 1.2))
    calc.rotation_euler.x = math.radians(76)
    pop_in(calc, fr(sid, 12.78), 1.0, 7)
    tx = WK._text("lcd", "35.000 x 30", (0, 1.2, .44), .28, "hd_ink", .2, rot=(0, 0, 0), depth=.02)
    tx.parent = calc
    p0 = navy("p0", "COBA", (-1.3, -1.2, 5.1), .42)
    stamp_in(p0, fr(sid, 12.76), 1.0, 6)
    p1 = gold("p1", "KITA HITUNG", (.7, -1.35, 4.1), .55)
    stamp_in(p1, fr(sid, 13.06), 1.0, 6)
    st_cam(sid, 12.74, 14.15, 2.6, 12.6, (-86, -92))
    A_["C"] = (calc, (0, 0, 2))


def r06(n, A_):
    """Sebungkus rokok 35 ribu itu setara 2,5 kilo beras: TIMBANGAN raksasa — kiri bungkus rokok, kanan karung beras;
    lengan miring lalu seimbang saat 'setara'; pelat SEBUNGKUS, Rp35.000, = 2,5 KG BERAS, @Rp14.000/KG."""
    sid = "R06"
    stage("money")
    b = NK.balance("bal", (0, .7, .45), .62, "n_gold")
    pop_in(b["base"], fr(sid, 14.2), 1.0, 6)
    NK.balance_key(b, 1, 0)
    NK.balance_key(b, fr(sid, 14.7), 0)
    NK.balance_key(b, fr(sid, 15.3), -14)
    NK.balance_key(b, fr(sid, 16.6), -14)
    NK.balance_key(b, fr(sid, 17.4), 3)
    NK.balance_key(b, fr(sid, 17.8), -1.5)
    NK.balance_key(b, fr(sid, 18.2), 0)
    pz = -2.2 * .62
    pk = pack3d("pk", (0, 0, 0), 1.7, "pack_rok_a", "rk_pack_r", 0.0)
    pk.parent = b["pans"][0]
    pk.location = (0, -.1, pz)
    stamp_in(pk, fr(sid, 14.6), 1.0, 6)
    sk = sack3d("sk", (0, 0, 0), 1.55, 0.0)
    sk.parent = b["pans"][1]
    sk.location = (0, -.1, pz)
    stamp_in(sk, fr(sid, 17.2), 1.0, 6)
    p0 = navy("p0", "SEBUNGKUS", (-1.3, -1.1, 6.55), .34)
    stamp_in(p0, fr(sid, 14.2), 1.0, 6)
    p1 = red("p1", "Rp35.000", (-.9, -1.3, 5.7), .46)
    stamp_in(p1, fr(sid, 15.2), 1.0, 6)
    p2 = gold("p2", "= 2,5 KG BERAS", (.6, -1.5, 4.75), .44)
    stamp_in(p2, fr(sid, 17.3), 1.0, 6)
    p3 = crm("p3", "BERAS Rp14.000/KG", (0, -1.6, .75), .3)
    pop_in(p3, fr(sid, 18.0), 1.0, 6)
    st_cam(sid, 14.15, 19.53, 3.3, 13.6, (-88, -94))
    A_["B"] = (b["base"], (0, 0, 4))


def r07(n, A_):
    """Kalau sehari sebungkus, sebulan habis 1 juta 50 ribu: KALENDER 30 hari — tiap hari ubin muncul dengan satu
    bungkus; penghitung naik; pelat SEHARI SEBUNGKUS, 30 x Rp35.000, Rp1.050.000 SEBULAN."""
    sid = "R07"
    stage("red")
    tile, gap, cols = .64, .1, 6
    W_ = cols * tile + (cols - 1) * gap
    imgs = (("pack_rok_a", "rk_pack_r"), ("pack_rok_b", "rk_pack_b"), ("pack_rok_c", "rk_pack_g"))
    bk = W.MB("calbk")
    bk.box(-W_ / 2 - .25, .55, .45, W_ / 2 + .25, .75, .45 + 5 * tile + 4 * gap + .55, "hd_white")
    bk.box(-W_ / 2 - .25, .5, .45 + 5 * tile + 4 * gap + .2, W_ / 2 + .25, .56, .45 + 5 * tile + 4 * gap + .55,
           "rk_tile_t")
    bko = bk.build()
    pop_in(bko, fr(sid, 19.56), 1.0, 6)
    mt = WK._text("calmt", "30 HARI", (0, .48, .45 + 5 * tile + 4 * gap + .26), .26, "hd_white", .3, depth=.02)
    pop_in(mt, fr(sid, 19.6), 1.0, 6)
    for i in range(30):
        r, c = divmod(i, cols)
        x = -W_ / 2 + tile / 2 + c * (tile + gap)
        z = .45 + .2 + (4 - r) * (tile + gap)
        mb = W.MB(f"t{i}")
        mb.box(-tile / 2, -.05, 0, tile / 2, .05, tile, "kc_cream" if i % 7 else "hd_gold")
        ob = mb.build((x, .5, z))
        nt = WK._text(f"tn{i}", str(i + 1), (-tile / 2 + .12, -.07, tile - .14), .14, "hd_ink", 0.0, depth=.01)
        nt.parent = ob
        im, kk = imgs[i % 3]
        pk = pack3d(f"tp{i}", (.06, -.12, .05), .4, im, kk, .15)
        pk.parent = ob
        f0 = fr(sid, 19.95 + i * .032)
        stamp_in(ob, f0, 1.0, 4)
    p0 = navy("p0", "SEHARI SEBUNGKUS", (0, -1.1, 5.55), .36)
    stamp_in(p0, fr(sid, 19.74), 1.0, 6)
    p1 = crm("p1", "30 x Rp35.000", (-1.1, -1.25, 4.7), .3)
    pop_in(p1, fr(sid, 20.83), 1.0, 6)
    p3 = red("p3", "SEBULAN", (1.5, -1.3, 4.7), .34)
    stamp_in(p3, fr(sid, 20.84), 1.0, 6)
    st_cam(sid, 19.53, 22.87, 2.8, 13.0, (-92, -86))
    A_["P3"] = (p3, (0, 0, 0))


def r08(n, A_):
    """padahal garis kemiskinan per orang cuma 669 ribu sebulan: dua bar PRESISI (grid tiap Rp200 rb) — ROKOK SEBULAN
    Rp1.050.000 vs GARIS KEMISKINAN Rp669.235; garis putus merah di 669 rb; pelat PER ORANG + BPS MARET 2026."""
    sid = "R08"
    stage("red")
    unit = 4.0 / 1.05e6
    bs = ST.bars_chart("b", [(1.05e6, "hd_red", 22.9), (669235, "coin_g", 24.4)], (0, .3, .45), unit, 1.6, 3.2,
                       [2e5, 4e5, 6e5, 8e5, 1e6], sid)
    gl = W.MB("gl")
    zg = .45 + 669235 * unit
    for k in range(9):
        x = -2.6 + k * .62
        gl.box(x, -.2, zg - .03, x + .38, -.14, zg + .03, "q_red")
    glo = gl.build()
    V.glow(glo, {"q_red": .6})
    pop_in(glo, fr(sid, 25.2), 1.0, 6)
    l0 = crm("l0", "ROKOK SEBULAN", (bs[0][1], -1.5, .3), .2)
    pop_in(l0, fr(sid, 22.9), 1.0, 6)
    l1 = crm("l1", "GARIS KEMISKINAN", (bs[1][1], -1.5, .3), .19)
    pop_in(l1, fr(sid, 23.2), 1.0, 6)
    v0 = red("v0", "Rp1.050.000", (bs[0][1], -.9, bs[0][2] + .5), .3)
    stamp_in(v0, fr(sid, 23.0), 1.0, 6)
    v1 = gold("v1", "Rp669.235", (bs[1][1], -.9, bs[1][2] + .5), .32)
    stamp_in(v1, fr(sid, 24.5), 1.0, 6)
    p0 = navy("p0", "PER ORANG / BULAN", (.9, -1.2, 5.9), .3)
    pop_in(p0, fr(sid, 23.8), 1.0, 6)
    p1 = sb("p1", "BPS · MARET 2026", (1.0, -1.1, 5.25), .26, "hd_ink", 0.0, "hd_white", em=.1, txt_em=.4)
    pop_in(p1, fr(sid, 24.2), 1.0, 6)
    st_cam(sid, 22.87, 27.17, 2.7, 12.8, (-88, -94))
    A_["V1"] = (v1, (0, 0, 0))


# ================================================================== KEJUTAN 2
def r09(n, A_):
    """Dan ini bukan cerita 1-2 orang: kamera mundur tinggi di atas Jalan UMKM & kampung — PEROKOK di mana-mana,
    tiap orang ditandai PIN merah satu per satu; pelat BUKAN 1-2 ORANG."""
    sid = "R09"
    info = kota(n)
    cx = info["hero"]["cx"]
    az = -98
    tgt = (cx + 30, -32, 2.0)
    camf = (tgt, az, 34, 120.0)
    camera(sid, [(27.17, (cx + 6, ROW_N - 4, 2), -100, 22, 30), (28.4, tgt, az, 30, 96), (29.99, tgt, az, 34, 120.0)],
           lens=24)
    heads = [m["head"] for m in info["smokers"] if isinstance(m, dict) and "head" in m]
    heads = [h for h in heads if cx - 50 < h[0] < cx + 140 and -110 < h[1] < 0]
    heads.sort(key=lambda h: abs(h[0] - cx))
    for k, (x, y, z) in enumerate(heads[:18]):
        pp = pin(f"pn{k}", (x, y, z + 1.0), 4.0)
        pp.rotation_euler.z = face(az)
        pop_in(pp, fr(sid, 27.7 + .07 * k), 1.0, 5)
    p0 = cp(red, "p0", "BUKAN 1-2 ORANG", camf, 0, .34, .065)
    stamp_in(p0, fr(sid, 28.31), 1.0, 6)
    A_["W"] = (anchor("w_a", (cx, ROW_N, G0 + 3)), (0, 0, 0))


def r10(n, A_):
    """Data BPS Maret tahun ini menunjukkan, orang Indonesia: KANTOR BPS dengan layar LED berisi data rokok vs
    padi-padian; pelat DATA BPS + MARET 2026."""
    sid = "R10"
    info = kota(n)
    fx, fy, fz = info["bps"]["face"]
    az = -92
    tgt = (fx, fy - 2, 11.5)
    camf = (tgt, az, 8, 46.0)
    camera(sid, [(29.99, (fx - 6, fy - 4, 8), -106, 16, 80), (31.6, tgt, az, 9, 52), (33.03, tgt, az, 8, 46.0)],
           lens=24)
    p0 = cp(navy, "p0", "DATA BPS", camf, -.15, .44, .06)
    stamp_in(p0, fr(sid, 30.1), 1.0, 6)
    p1 = cp(gold, "p1", "MARET 2026", camf, .12, .27, .055)
    stamp_in(p1, fr(sid, 30.6), 1.0, 6)
    A_["LED"] = (info["bps"]["led"], (0, 0, 0))


def r11(n, A_):
    """ternyata lebih banyak belanja rokok daripada beras: dua bar PRESISI per orang per bulan (grid tiap Rp20 rb) —
    ROKOK & TEMBAKAU Rp94.180 vs PADI-PADIAN Rp92.141; bungkus & karung di atas bar; pelat LEBIH BANYAK + ROKOK >
    BERAS."""
    sid = "R11"
    stage("red")
    unit = 3.6 / 1.0e5
    bs = ST.bars_chart("b", [(94180, "hd_red", 33.3), (92141, "coin_g", 33.5)], (0, .3, .45), unit, 1.6, 2.9,
                       [2e4, 4e4, 6e4, 8e4, 1e5], sid)
    pk = pack3d("pk", (bs[0][1], .3, bs[0][2] + .02), .9, "pack_rok_a", "rk_pack_r", .1)
    stamp_in(pk, fr(sid, 34.6), 1.0, 6)
    sk = sack3d("sk", (bs[1][1], .3, bs[1][2] + .02), .9, -.1)
    stamp_in(sk, fr(sid, 35.6), 1.0, 6)
    l0 = crm("l0", "ROKOK & TEMBAKAU", (bs[0][1], -1.5, .3), .22)
    pop_in(l0, fr(sid, 33.3), 1.0, 6)
    l1 = crm("l1", "PADI-PADIAN", (bs[1][1], -1.5, .3), .24)
    pop_in(l1, fr(sid, 33.5), 1.0, 6)
    v0 = red("v0", "Rp94.180", (bs[0][1], -.9, 1.6), .34)
    stamp_in(v0, fr(sid, 34.88), 1.0, 6)
    v1 = gold("v1", "Rp92.141", (bs[1][1], -.9, 1.6), .34)
    stamp_in(v1, fr(sid, 35.82), 1.0, 6)
    p0 = red("p0", "LEBIH BANYAK", (-.6, -1.3, 6.0), .42)
    stamp_in(p0, fr(sid, 33.8), 1.0, 6)
    p1 = sb("p1", "PER ORANG / BULAN", (.4, -1.1, 5.25), .26, "hd_ink", 0.0, "hd_white", em=.1, txt_em=.4)
    pop_in(p1, fr(sid, 34.2), 1.0, 6)
    st_cam(sid, 33.03, 36.85, 2.8, 12.8, (-94, -88))
    A_["V0"] = (v0, (0, 0, 0))


def podium2(name, loc, s=1.0):
    out = []
    for rank, x, hh, key_ in ((1, -1.25, 2.3, "rk_pod1"), (2, 1.25, 1.45, "rk_pod2")):
        mb = W.MB(f"{name}{rank}")
        mb.box(-1.15 * s, -.9 * s, 0, 1.15 * s, .9 * s, hh * s, key_)
        mb.box(-1.18 * s, -.93 * s, hh * s - .1 * s, 1.18 * s, .93 * s, hh * s, "hd_white")
        ob = mb.build((loc[0] + x * s, loc[1], loc[2]))
        tx = WK._text(f"{name}n{rank}", str(rank), (0, -.92 * s, hh * s * .08), .75 * s, "hd_ink", 0.0, depth=.05)
        tx.parent = ob
        out.append((ob, hh * s))
    return out


def r12(n, A_):
    """Di hitungan garis kemiskinan pun, rokok kretek filter ada di urutan kedua, persis setelah beras: PODIUM —
    #1 karung BERAS 20,52%, #2 bungkus ROKOK KRETEK FILTER 10,83% (porsi garis kemiskinan makanan, perkotaan, BPS
    Maret 2026); pelat GARIS KEMISKINAN + URUTAN KEDUA."""
    sid = "R12"
    stage("power")
    pd = podium2("pd", (0, .5, .45), 1.0)
    for k, (ob, hh) in enumerate(pd):
        grow(ob, fr(sid, 37.0 + .3 * k), fr(sid, 37.0 + .3 * k) + 12, 1.0)
    sk = sack3d("sk", (pd[0][0].location.x, .55, .45 + pd[0][1]), 1.5, .08)
    stamp_in(sk, fr(sid, 41.45), 1.0, 6)
    pk = pack3d("pk", (pd[1][0].location.x, .55, .45 + pd[1][1]), 1.25, "pack_rok_a", "rk_pack_r", -.1)
    stamp_in(pk, fr(sid, 38.55), 1.0, 6)
    v0 = gold("v0", "20,52%", (pd[0][0].location.x, -1.0, .45 + pd[0][1] * .62), .36)
    stamp_in(v0, fr(sid, 41.45), 1.0, 6)
    v1 = red("v1", "10,83%", (pd[1][0].location.x, -1.0, .45 + pd[1][1] * .62), .34)
    stamp_in(v1, fr(sid, 38.9), 1.0, 6)
    p0 = navy("p0", "GARIS KEMISKINAN", (-.4, -1.2, 6.35), .34)
    stamp_in(p0, fr(sid, 37.3), 1.0, 6)
    p1 = sb("p1", "PERKOTAAN", (.9, -1.1, 5.7), .26, "hd_ink", 0.0, "hd_white", em=.1, txt_em=.4)
    pop_in(p1, fr(sid, 37.8), 1.0, 6)
    p2 = red("p2", "URUTAN KEDUA", (.5, -1.4, 4.95), .44)
    stamp_in(p2, fr(sid, 39.82), 1.0, 6)
    camera(sid, [(36.85, (0, .5, 2.6), -86, 10, 12.4), (39.8, (0, .5, 2.8), -90, 9, 12.8),
                 (42.71, (0, .5, 2.8), -94, 8, 13.0)], lens=24)
    A_["P2"] = (p2, (0, 0, 0))


# ================================================================== PELAJARAN
def r13(n, A_):
    """Buat kamu yang punya usaha, ini pelajaran soal produk kebiasaan: WARUNG SEMBAKO — karung beras di kiri, rak
    rokok di kanan, pembeli datang; pelat BUAT KAMU YANG PUNYA USAHA + PRODUK KEBIASAAN."""
    sid = "R13"
    info = kota(n)
    cx = info["hero"]["cx"]
    az = -92
    tgt = (cx, ROW_N - 2.0, 2.7)
    camf = (tgt, az, 6, 17.0)
    camera(sid, [(42.71, (cx + 4, ROW_N - 6, 6), -108, 26, 40), (44.6, tgt, az, 8, 19), (47.51, tgt, az, 6, 17.0)],
           lens=24)
    rk = info["hero"]["rokok"]
    ar = W.MB("ar")
    ar.prism_y([(-.5, 0), (.5, 0), (0, -.6)], -.12, .12, "hd_gold")
    ar.box(-.18, -.12, 0, .18, .12, .8, "hd_gold")
    ao = ar.build((rk[0], rk[1] - 1.0, rk[2] + 2.2))
    V.glow(ao, {"hd_gold": .4})
    pop_in(ao, fr(sid, 45.8), 1.0, 6)
    bob(ao, fr(sid, 45.8) + 6, n_all(n), .2, 16)
    p0 = cp(wheat, "p0", "BUAT KAMU YANG PUNYA USAHA", camf, 0, .44, .045)
    pop_in(p0, fr(sid, 42.75), 1.0, 6)
    p1 = cp(gold, "p1", "PRODUK KEBIASAAN", camf, 0, .26, .06)
    stamp_in(p1, fr(sid, 45.8), 1.0, 6)
    A_["RK"] = (anchor("rk_a", rk), (0, 0, 0))


def r14(n, A_):
    """Barang yang sudah jadi kebiasaan tetap dibeli walaupun uang lagi sempit: pembeli silih berganti ke rak rokok,
    koin berpindah ke kasir, bungkus berpindah ke tangan; dompet tipis; pelat TETAP DIBELI + WALAU UANG SEMPIT."""
    sid = "R14"
    info = kota(n)
    cx = info["hero"]["cx"]
    rk = info["hero"]["rokok"]
    az = -78
    tgt = (rk[0] - .5, ROW_N - 3.0, 2.4)
    camf = (tgt, az, 10, 14.0)
    camera(sid, [(47.51, (rk[0] - 1, ROW_N - 3.0, 2.2), -70, 8, 12), (50.93, tgt, az, 10, 14.0)], lens=24)
    f_base = fr(sid, 47.51)
    for k, (sx_, lk) in enumerate(((-5.0, "hijab"), (5.5, "cowok"), (-6.5, "pekerja"))):
        p = L.character(f"rb{k}", lk, (rk[0] + sx_, ROW_N - 4.6, G0 + .1), 0.0)
        f0 = f_base + k * 26
        L.walk_to(p, [(rk[0] + sx_, ROW_N - 4.6), (rk[0] + (k - 1) * .9, ROW_N - 2.7)], f0, speed=2.6)
        SO.coin_arc(f"cn{k}", sid, 47.6 + k * .87 + 1.3, 3, (rk[0] + (k - 1) * .9, ROW_N - 2.9, G0 + 1.6),
                    (rk[0], ROW_N - 1.6, G0 + 1.3), .08, .35, 1.2, k, 10)
        pk = pack3d(f"hp{k}", (0, 0, 0), .32, ("pack_rok_a", "pack_rok_b", "pack_rok_c")[k],
                    WR.PACK_KEYS[k], 0.0)
        pk.parent = p["armR"]
        pk.location = (0, -.12, -.85)
        pop_in(pk, fr(sid, 47.6 + k * .87 + 1.6), 1.0, 5)
    wl = W.MB("wl")
    L.rbox(wl, -.7, -.06, 0, .7, .06, .9, "rk_wal", c=.08)
    wl.box(-.55, -.09, .55, .55, -.06, .62, "hd_gold")
    wo = wl.build((rk[0] - 3.2, ROW_N - 5.0, G0 + 2.4))
    wo.rotation_euler.z = face(az)
    pop_in(wo, fr(sid, 49.8), 1.0, 6)
    bob(wo, fr(sid, 49.8) + 6, n_all(n), .1, 20)
    p0 = cp(gold, "p0", "TETAP DIBELI", camf, -.1, .44, .06)
    stamp_in(p0, fr(sid, 48.9), 1.0, 6)
    p1 = cp(red, "p1", "WALAU UANG SEMPIT", camf, .05, .26, .05)
    stamp_in(p1, fr(sid, 49.84), 1.0, 6)
    A_["RK"] = (anchor("rk_a", rk), (0, 0, 0))


def r15(n, A_):
    """makanya bisnis rokok susah mati: PABRIK ROKOK KRETEK dari sudut lain — truk keluar-masuk, cerobong mengepul;
    panah emas naik; pelat BISNIS ROKOK + SUSAH MATI."""
    sid = "R15"
    info = kota(n)
    fx, fy, fz = info["kretek"]["face"]
    chx, chy, chz = info["kretek"]["chim"]
    az = -120
    tgt = (fx + 4, fy - 4, 9.0)
    camf = (tgt, az, 16, 58.0)
    camera(sid, [(50.93, (fx + 4, fy - 4, 8), -132, 12, 50), (53.13, tgt, az, 16, 58.0)], lens=24)
    factory_yard(info, n, 4)
    WT.smoke_puffs("chs", (chx, chy, chz + 1), n_all(n), 8, 4, 3.2)
    ar = W.MB("ar")
    ar.prism_y([(-1.8, 0), (1.8, 0), (0, 2.2)], -.4, .4, "hd_gold")
    ar.box(-.7, -.4, -4.0, .7, .4, 0, "hd_gold")
    ao = ar.build((fx - 4, fy - 12, G0 + 13))
    ao.rotation_euler.z = face(az)
    V.glow(ao, {"hd_gold": .4})
    grow(ao, fr(sid, 51.3), fr(sid, 51.3) + 10, 1.0)
    p0 = cp(navy, "p0", "BISNIS ROKOK", camf, -.12, .44, .06)
    stamp_in(p0, fr(sid, 51.3), 1.0, 6)
    p1 = cp(red, "p1", "SUSAH MATI", camf, .1, .26, .07)
    stamp_in(p1, fr(sid, 51.9), 1.0, 6)
    A_["KR"] = (info["kretek"]["text"], (0, 0, 0))


def r16(n, A_):
    """Tapi buat dompet kita, pengeluaran kecil yang rutin justru paling bikin bocor tanpa terasa: DOMPET raksasa
    berlubang; koin menetes satu-satu ke genangan koin di bawah; pelat PENGELUARAN KECIL, RUTIN, BIKIN BOCOR."""
    sid = "R16"
    stage("red")
    wl = W.MB("wl")
    L.rbox(wl, -1.5, -.32, 0, 1.5, .32, 2.0, "rk_wal", c=.18)
    wl.box(-1.5, -.34, 1.2, 1.5, -.3, 1.32, "rk_wal2")
    wl.box(-1.2, -.36, .4, -.2, -.32, .9, "hd_gold")
    wl.cyl(.6, -.33, .25, .45, .22, "bd_dark2", n=14)
    wo = wl.build((-.2, .5, 2.5))
    pop_in(wo, fr(sid, 53.2), 1.0, 7)
    dt_ = WK._text("wl_tx", "DOMPET", (-.2, .16, 3.95), .34, "kc_cream", .2, depth=.03)
    pop_in(dt_, fr(sid, 53.3), 1.0, 6)
    for k in range(5):
        im, kk = (("pack_rok_a", "rk_pack_r"), ("pack_rok_b", "rk_pack_b"), ("pack_rok_c", "rk_pack_g"))[k % 3]
        pk = pack3d(f"lp{k}", (.4, .2, 2.4), .4, im, kk, .3 * k)
        f0 = fr(sid, 53.9 + k * .7)
        key(pk, "scale", 1, (.001,) * 3)
        key(pk, "scale", f0 - 1, (.001,) * 3)
        key(pk, "scale", f0 + 2, (1, 1, 1))
        key(pk, "location", f0, (.4, .2, 2.3))
        key(pk, "location", f0 + 12, (.4 + (-1) ** k * (.5 + .1 * k), -.1, .55))
        key(pk, "rotation_euler", f0, (0, 0, .3 * k))
        key(pk, "rotation_euler", f0 + 12, (math.pi / 2, 0, .3 * k + 1))
    hx, hy, hz = .4, .2, 2.5
    pl = W.MB("pud")
    pl.cyl(0, 0, 0, .08, 1.3, "rk_puddle", n=26)
    plo = pl.build((hx, hy, .45))
    grow(plo, fr(sid, 54.0), fr(sid, 57.0), 1.0)
    rnd = random.Random(5)
    for k in range(16):
        c = WK.coin(f"dc{k}", (hx, hy, hz), .42)
        f0 = fr(sid, 53.6 + k * .22)
        key(c, "scale", 1, (.001,) * 3)
        key(c, "scale", f0 - 1, (.001,) * 3)
        key(c, "scale", f0 + 2, (1, 1, 1))
        key(c, "location", f0, (hx, hy, hz))
        key(c, "location", f0 + 11, (hx + rnd.uniform(-.8, .8), hy + rnd.uniform(-.5, .5), .55 + .03 * k))
        key(c, "rotation_euler", f0, (0, 0, 0))
        key(c, "rotation_euler", f0 + 11, (math.pi / 2, 0, rnd.uniform(0, 3)))
    p0 = navy("p0", "PENGELUARAN KECIL", (-.4, -1.2, 6.25), .36)
    stamp_in(p0, fr(sid, 54.32), 1.0, 6)
    p1 = gold("p1", "RUTIN", (1.4, -1.3, 5.4), .4)
    stamp_in(p1, fr(sid, 55.04), 1.0, 6)
    p2 = red("p2", "BIKIN BOCOR", (-.5, -1.4, 4.5), .46)
    stamp_in(p2, fr(sid, 56.08), 1.0, 6)
    st_cam(sid, 53.13, 57.55, 2.9, 12.8, (-86, -94))
    A_["W"] = (wo, (0, 0, 1))


def r17(n, A_):
    """Coba catat sebulan aja, kamu pasti kaget: kartu CATATAN PENGELUARAN rokok 30 hari (total Rp1.050.000); pena
    raksasa; pelat CATAT SEBULAN + PASTI KAGET."""
    sid = "R17"
    stage("money")
    nb = card("nb", "catat_rok", 4.6, (-.7, .6, .35), .08, .92, sid, 57.6)
    pn = W.MB("pen")
    pn.cyl(0, 0, 0, 2.4, .1, "hd_navy", n=10)
    pn.cyl(0, 0, -.35, 0, .02, "hd_gold", n=10, r_top=.1)
    po = pn.build((1.7, -.3, 1.6))
    po.rotation_euler = (0, math.radians(-35), 0)
    pop_in(po, fr(sid, 58.0), 1.0, 6)
    for f in range(fr(sid, 58.2), fr(sid, 59.4), 3):
        po.location = (1.7 + .12 * math.sin(f * .9), -.3, 1.6 + .08 * math.cos(f * .7))
        po.keyframe_insert("location", frame=f)
    p0 = navy("p0", "CATAT SEBULAN", (.8, -1.2, 5.45), .4)
    stamp_in(p0, fr(sid, 58.04), 1.0, 6)
    p1 = red("p1", "PASTI KAGET", (1.1, -1.4, 4.3), .46)
    stamp_in(p1, fr(sid, 59.36), 1.0, 6)
    st_cam(sid, 57.55, 60.31, 2.6, 12.6, (-94, -88))
    A_["NB"] = (nb, (0, 0, 1.8))


def r18(n, A_):
    """Template Finance Business Tracker-nya udah aku siapin di link bio: HP raksasa berisi tracker bergulir; pelat
    TEMPLATE + FINANCE BUSINESS TRACKER + LINK DI BIO."""
    sid = "R18"
    stage("money")
    ph = SO.phone("ph", "scr_tracker", 4.4, (-.9, .6, .3), .12, sid, 60.35, n, .55, 60.9)
    p0 = navy("p0", "TEMPLATE", (1.2, -1.1, 5.0), .42)
    pop_in(p0, fr(sid, 60.35), 1.0, 6)
    p1 = dgreen("p1", "FINANCE BUSINESS TRACKER", (0, -1.25, 4.1), .36)
    stamp_in(p1, fr(sid, 60.66), 1.0, 6)
    p2 = gold("p2", "LINK DI BIO", (1.1, -1.4, 3.0), .56)
    stamp_in(p2, fr(sid, 62.72), 1.0, 6)
    ar = W.MB("ar")
    ar.prism_y([(-.5, 0), (.5, 0), (0, -.6)], -.12, .12, "hd_gold")
    ar.box(-.18, -.12, 0, .18, .12, .8, "hd_gold")
    ao = ar.build((2.1, -1.3, 1.8))
    pop_in(ao, fr(sid, 62.8), 1.0, 6)
    bob(ao, fr(sid, 62.8) + 6, n_all(n), .15, 16)
    st_cam(sid, 60.31, 63.97, 2.7, 12.6, (-93, -86))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


# ================================================================== CTA
def r19(n, A_):
    """Jujur aja, uang rokok di rumahmu sebulan habis berapa?: senja di depan RUMAH kampung — lampu teras menyala;
    bungkus rokok & karung beras di teras; tanda tanya merah raksasa di atas atap; pelat UANG ROKOK DI RUMAHMU +
    SEBULAN HABIS BERAPA?"""
    sid = "R19"
    info = kota(n)
    hx, hy, hz = info["house"]["door"]
    az = 98
    tgt = (hx, hy - 1.0, 3.6)
    camf = (tgt, az, 14, 20.0)
    camera(sid, [(63.97, (hx - 1, hy + 1, 3.3), 92, 12, 16), (66.0, tgt, az, 13, 18.5), (68.09, tgt, az, 14, 20.0)],
           lens=24)
    ST.sun_shift(fr(sid, 64.0), fr(sid, 66.0), 1.4, (1.0, .55, .32))
    sk = sack3d("sk", (hx - 3.0, hy + 1.6, G0 + .35), 1.8, math.pi + .2)
    pop_in(sk, fr(sid, 64.3), 1.0, 6)
    pk = pack3d("pk", (hx + 3.0, hy + 1.6, G0 + .35), 1.5, "pack_rok_a", "rk_pack_r", math.pi - .2)
    stamp_in(pk, fr(sid, 65.13), 1.0, 6)
    q = qmark("q", (hx + 5.2, hy + 1.2, G0 + 3.6), 3.0, face(az))
    stamp_in(q, fr(sid, 67.05), 1.0, 7)
    anim(q, "rotation_euler", fr(sid, 67.05), n_all(n), (math.pi / 2, 0, face(az) - .25),
         (math.pi / 2, 0, face(az) + .25), "inout")
    p0 = cp(gold, "p0", "UANG ROKOK DI RUMAHMU", camf, 0, .44, .05)
    stamp_in(p0, fr(sid, 64.94), 1.0, 6)
    p1 = cp(red, "p1", "SEBULAN HABIS BERAPA?", camf, 0, .26, .05)
    stamp_in(p1, fr(sid, 66.6), 1.0, 6)
    A_["Q"] = (q, (0, 0, 0))


def r20(n, A_):
    """Cerita di komen, aku baca satu-satu: HP kolom komentar bergulir; gelembung komentar membanjir."""
    sid = "R20"
    stage("money")
    ph = SO.phone("ph", "scr_comments_rok", 4.4, (0, .6, .3), 0.0, sid, 68.14, n, .6, 68.5)
    rnd = random.Random(4)
    for k in range(14):
        s = rnd.uniform(.26, .42)
        side = -1 if k % 2 else 1
        b = KC.bubble(f"bb{k}", (0, .2, 2.4), s, rot_z=side * -.12)
        f0 = fr(sid, 68.2 + .07 * k)
        key(b, "scale", 1, (.001,) * 3)
        key(b, "scale", f0, (.001,) * 3)
        anim(b, "scale", f0, f0 + 6, (.001,) * 3, (1, 1, 1), "back")
        anim(b, "location", f0, f0 + 9, (0, .2, 2.4), (side * rnd.uniform(1.6, 3.1), rnd.uniform(-.6, .4),
                                                       rnd.uniform(.9, 4.4)), "out")
    p0 = wheat("p0", "CERITA DI KOMEN", (0, -1.2, 5.0), .46)
    stamp_in(p0, fr(sid, 68.12), 1.0, 6)
    p1 = navy("p1", "AKU BACA SATU-SATU", (0, -1.4, 4.0), .4)
    pop_in(p1, fr(sid, 68.8), 1.0, 6)
    st_cam(sid, 68.09, 70.35, 2.6, 12.8, (-86, -92))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


def r21(n, A_):
    """Follow biar nggak ketinggalan, fren: dari warung sembako kamera mundur naik memperlihatkan seluruh kota (Jalan
    UMKM, kampung, kantor BPS, pelabuhan, bukit cengkeh, pabrik kretek)."""
    sid = "R21"
    info = kota(n)
    cx = info["hero"]["cx"]
    camera(sid, [(70.35, (cx, ROW_N - 3, 2.5), -96, 10, 18), (71.3, (cx + 20, ROW_N, 6), -98, 30, 130),
                 (72.4, (40, -10, 0), -96, 46, 540)], lens=24)
    A_["W"] = (anchor("w_a", (cx, ROW_N, G0 + 3)), (0, 0, 0))


SCENES = {f"R{i:02d}": globals()[f"r{i:02d}"] for i in range(1, 22)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
