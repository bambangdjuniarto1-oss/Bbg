"""Adegan "Manchester United: pendapatan rekor, tapi juru kunci saat Natal" (MUN, Bedah Bisnis).
Rumus 3K: KAIL (pendapatan musim lalu rekor ±Rp16 T, tapi Natal 2026 MU juru kunci Liga Inggris, pertama dalam 90
tahun) -> KEJUTAN (tetap rugi ±Rp1 T; laba operasional habis dimakan biaya bunga & keuangan 3x lebih besar; utang
warisan pembelian 2005 pakai pinjaman; bunga ±Rp20 T sejak itu; total utang > Rp27 T) -> PELAJARAN (kursi pelatih
nggak tenang, 3x ganti pelatih tahun ini, tim adaptasi dari awal) -> CTA (sejak era siapa? part 2; follow).
Dunia: diorama kota Manchester (world_mun) — Old Trafford mirip aslinya, rumah teras bata, Town Hall + pasar Natal
Albert Square, Beetham Tower, kanal & pabrik bata, tram kuning. Klasemen resmi (BBC Sport), kartu berita media,
kartu laporan keuangan klub, foto pelatih/pemain/stadion (diunduh dari artikel; tidak disimpan di repo).

  PSB_TEX=DIR python3 render/scenes_mun.py -- --scene S01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_ptl as SP  # noqa: E402  (pelat/kamera/_wrap + _clear_cam)
import scenes_ps4 as S4  # noqa: E402
import scenes_jbt as SJ  # noqa: E402
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_vap as V  # noqa: E402
import world_ctd as C  # noqa: E402
import world_mun as WM  # noqa: E402
import scenes_nkh as K  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in  # noqa: E402

TIMELINE = [("S01", 0.00), ("S02", 8.73), ("S03", 15.38), ("S04", 21.31), ("S05", 29.48), ("S06", 34.73),
            ("S07", 39.97), ("S08", 46.59), ("S09", 51.46), ("S10", 56.67), ("S11", 60.54), ("S12", 63.67),
            ("S13", 67.02), ("S14", 70.25), ("S15", 74.11)]
END_T = 76.4
CITY = {s for s, _ in TIMELINE}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
S4.CITY = CITY
G0 = WM.G0
face, pulse, stamp_in = SP.face, SP.pulse, SP.stamp_in
gold, red, green, navy, crm = SP.gold, SP.red, SP.green, SP.navy, SP.crm
cp, cpic, fr, camera, hide, grow = SP.cp, SP.cpic, SP.fr, SP.camera, SP.hide, SP.grow
CAMF = SP.CAMF
OT = WM.STAD_C
BAR_C = (54.0, -150.0)            # halaman timur stadion: grafik batang 3D

lp.PAL.update({"bar_g": "#3FA34D", "bar_r": "#D7262C", "bar_r2": "#A3161B", "bar_o": "#C8642A", "coin": "#E8B43A",
               "coin2": "#C8922A", "chair_r": "#C8102E", "chair_k": "#2A2D33", "pl_red": "#DA291C",
               "pl_white": "#F4F4F4", "pl_blk": "#1E1E22", "gk_g": "#2FA84F"})


def kota(n, people=True, crowd=True):
    SP.CLAMP[0] = None
    return WM.city_mun(n + TAIL, people=people, crowd=crowd)


def plate(fn, name, body, u, v, sid, t, sr=.05, t_out=None):
    return SP.plate(fn, name, body, u, v, sid, t, sr, t_out)


def wplate(fn, name, body, loc, size, az, sid, t, t_out=None):
    return SP.wplate(fn, name, body, loc, size, az, sid, t, t_out)


def card(name, img, u, v, hf, sid, t, t_out=None, em=.92):
    c = cpic(name, img, CAMF, u, v, hf, border=.02, em=em)
    pop_in(c, fr(sid, t), 1.0, 9)
    if t_out:
        hide(c, t_out, sid)
    return c


def ot(p):
    return WM.to_world_ot(p)


def bar3(name, x, y, segs, w=4.0):
    """batang bertumpuk: segs = [(tinggi, warna)]; tiap segmen objek sendiri (pivot dasar segmen)."""
    out = []
    z = 0.0
    for k, (h, col) in enumerate(segs):
        mb = W.MB(f"{name}{k}")
        mb.box(-w / 2, -w / 2, 0, w / 2, w / 2, h, col)
        mb.box(-w / 2 - .05, -w / 2 - .05, h - .12, w / 2 + .05, w / 2 + .05, h, "pl_white")
        ob = mb.build((x, y, G0 + .05 + z))
        V.glow(ob, {col: .12})
        out.append(ob)
        z += h
    return out


def coins_fly(name, sid, t0, t1, n, p0, p1, arc=40.0, seed=5, s=3.2):
    """koin emas mengalir dari p0 ke p1 dalam lengkung tinggi."""
    rnd = random.Random(seed)
    mb = W.MB(name + "_m")
    mb.cyl(0, 0, -.12 * s, .12 * s, .7 * s, "coin", n=14)
    mb.cyl(0, 0, .12 * s, .14 * s, .55 * s, "coin2", n=14)
    proto = mb.build()
    V.glow(proto, {"coin": .25, "coin2": .2})
    proto.hide_render = True
    for k in range(n):
        ob = proto.copy()
        ob.name = f"{name}{k}"
        ob.hide_render = False
        lp._link(ob)
        fa = fr(sid, t0 + (t1 - t0) * k / n)
        fb = fa + 28
        key(ob, "scale", 1, (.001,) * 3)
        key(ob, "scale", fa - 1, (.001,) * 3)
        jx, jy = rnd.uniform(-6, 6), rnd.uniform(-6, 6)
        for f in range(fa, fb + 1, 2):
            u = (f - fa) / (fb - fa)
            x = p0[0] + (p1[0] - p0[0]) * u + jx * math.sin(u * math.pi)
            y = p0[1] + (p1[1] - p0[1]) * u + jy * math.sin(u * math.pi)
            z = p0[2] + (p1[2] - p0[2]) * u + arc * math.sin(u * math.pi)
            key(ob, "location", f, (x, y, z))
            sc = 1.0 if u < .9 else max(.001, (1 - u) / .1)
            key(ob, "scale", f, (sc, sc, sc))
            ob.rotation_euler = (1.2 + u * 6, u * 9 + k, 0)
            ob.keyframe_insert("rotation_euler", frame=f)


FORM = {  # formasi lokal stadion (x sepanjang lapangan, kiper di -x)
    "433": [(-13.2, 0), (-8, -6.5), (-8.6, -2.2), (-8.6, 2.2), (-8, 6.5), (-3.5, -3.5), (-4.2, 0), (-3.5, 3.5),
            (2.5, -5.5), (3.6, 0), (2.5, 5.5)],
    "343": [(-13.2, 0), (-8.4, -4.5), (-8.8, 0), (-8.4, 4.5), (-3.8, -7), (-4.4, -2.2), (-4.4, 2.2), (-3.8, 7),
            (2.2, -4.8), (3.6, 0), (2.2, 4.8)],
    "4231": [(-13.2, 0), (-8, -6.5), (-8.6, -2.2), (-8.6, 2.2), (-8, 6.5), (-5.2, -2.4), (-5.2, 2.4), (-1, -5.5),
             (-.6, 0), (-1, 5.5), (3.8, 0)],
}


def players(name, form="433", s=1.25):
    obs = []
    for k, (x, y) in enumerate(FORM[form]):
        mb = W.MB(f"{name}{k}")
        C.mini_person(mb, 0, 0, 0, s, "gk_g" if k == 0 else "pl_red", "skin1" if k % 3 else "skin2", "hair_blk")
        mb.cyl(0, 0, 0, .28 * s, .19 * s, "pl_white" if k else "pl_blk", n=8, r_top=.2 * s)   # celana
        ob = mb.build(ot((x, y, .05)))
        obs.append(ob)
    return obs


def move_form(obs, sid, t, form, dur=10, scatter=None):
    f = fr(sid, t)
    for k, ob in enumerate(obs):
        p0 = tuple(ob.location)
        x, y = FORM[form][k] if scatter is None else scatter[k]
        p1 = ot((x, y, .05))
        key(ob, "location", f, p0)
        anim(ob, "location", f, f + dur, p0, p1, "inout")


def chair(name, loc, s=1.0):
    mb = W.MB(name)
    mb.box(-.6 * s, -.55 * s, .55 * s, .6 * s, .55 * s, .75 * s, "chair_r")
    mb.box(-.6 * s, .45 * s, .75 * s, .6 * s, .6 * s, 1.9 * s, "chair_r")
    for sx in (-.5, .5):
        for sy in (-.45, .45):
            mb.box((sx - .05) * s, (sy - .05) * s, 0, (sx + .05) * s, (sy + .05) * s, .56 * s, "chair_k")
    ob = mb.build(loc)
    V.glow(ob, {"chair_r": .1})
    return ob


def shake(ob, f0, f1, amp=.12, period=4):
    r0 = tuple(ob.rotation_euler)
    for f in range(f0, f1 + 1, 2):
        a = amp * math.sin((f - f0) * 2 * math.pi / period)
        key(ob, "rotation_euler", f, (r0[0] + a * .4, r0[1] + a, r0[2] + a * .3))
    key(ob, "rotation_euler", f1 + 2, r0)


# ================================================================== ADEGAN
def s01(n, A_):
    """Musim lalu MU cetak pendapatan tertinggi sepanjang sejarah klub (±Rp16 T): kamera terbang dari pusat kota
    Manchester (Town Hall + pasar Natal, Beetham Tower, rumah teras bata) ke Old Trafford; logo resmi muncul."""
    sid = "S01"
    kota(n)
    camera(sid, [(0.0, (-46.0, 40.0, 14.0), -96, 24, 120.0), (3.6, (-24.0, -40.0, 8.0), -84, 30, 190.0),
                 (8.73, (OT[0] + 4, OT[1], 8.0), -62, 26, 104.0)])
    card("lg", "lg_mu_card", 0, .02, .16, sid, 1.15, 4.6, em=1.0)
    plate(gold, "p0", "PENDAPATAN REKOR", 0, .52, sid, 2.46, .055)
    plate(crm, "p1", "SEPANJANG SEJARAH KLUB", 0, .4, sid, 3.83, .045)


def s02(n, A_):
    """Tapi Natal tahun ini mereka di dasar klasemen, pertama dalam 90 tahun: pasar Natal Albert Square (pohon
    Natal berlampu, Town Hall); lalu tabel klasemen resmi (MU peringkat 20 menyala merah), lalu zoom zona bawah."""
    sid = "S02"
    kota(n)
    camera(sid, [(8.73, (-50.0, 30.0, 9.0), -90, 10, 54.0), (15.38, (-50.0, 34.0, 12.0), -88, 14, 44.0)])
    plate(gold, "p0", "NATAL 2026", 0, .52, sid, 9.48, .055, t_out=11.25)
    card("tb", "tbl_full", 0, -.06, .62, sid, 11.32, 12.95)
    card("tb2", "tbl_bottom", 0, -.12, .38, sid, 13.0)
    plate(red, "p1", "PERTAMA DALAM 90 TAHUN", 0, .52, sid, 13.86, .048)


def s03(n, A_):
    """Yang lebih aneh, pendapatan sebesar itu tetap berakhir rugi ±Rp1 T: muka timur Old Trafford (tulisan
    MANCHESTER UNITED, menara rangka putih, megastore, patung Trinity); kartu berita Al Jazeera soal rugi."""
    sid = "S03"
    info = kota(n)
    ex = WM.STAD_C[0] + info["stadium"]["east_x"]
    camera(sid, [(15.38, (ex - 8, OT[1], 10.0), 6, 12, 70.0), (21.31, (ex - 8, OT[1] + 2, 9.0), 14, 9, 58.0)])
    card("nw", "nw_ajl", 0, -.06, .3, sid, 16.19, 18.3)
    plate(red, "p0", "TETAP RUGI", 0, .52, sid, 18.51, .06)


def s04(n, A_):
    """Dari operasional MU untung, tapi habis dimakan biaya bunga & keuangan 3x lebih besar: dua batang 3D di halaman
    timur stadion — hijau (laba operasional £22,6 jt) & merah (biaya keuangan £69,6 jt, 3x lebih tinggi)."""
    sid = "S04"
    kota(n)
    az = -20
    bx, by = BAR_C
    g = bar3("bg", bx, by - 5.0, [(4.2, "bar_g")])[0]
    r = bar3("br", bx, by + 5.0, [(13.0, "bar_r")])[0]
    grow(g, fr(sid, 22.1), fr(sid, 23.0))
    grow(r, fr(sid, 26.24), fr(sid, 27.6))
    wplate(green, "lg", "+\u00a322,6 jt", (bx, by - 5.0, G0 + 7.9), 1.8, az, sid, 22.9)
    wplate(crm, "lg2", "LABA OPERASIONAL", (bx, by - 5.0, G0 + 5.5), .9, az, sid, 22.2)
    wplate(red, "lr", "\u2212\u00a369,6 jt", (bx, by + 5.0, G0 + 16.7), 1.8, az, sid, 27.5)
    wplate(crm, "lr2", "BIAYA BUNGA & KEUANGAN", (bx, by + 5.0, G0 + 14.3), .9, az, sid, 26.3)
    camera(sid, [(21.31, (bx, by, 4.0), az, 8, 30.0), (25.0, (bx, by, 9.0), az + 4, 6, 44.0),
                 (29.48, (bx, by, 10.0), az + 8, 6, 50.0)])
    plate(navy, "p0", "OPERASIONAL UNTUNG", 0, .52, sid, 22.59, .048, t_out=25.6)


def s05(n, A_):
    """Jadi omzetnya rekor, tapi yang tersisa setelah bayar cicilan justru minus: kartu laporan keuangan resmi
    (pendapatan £677,6 jt, laba operasional, biaya keuangan, rugi bersih £43 jt) di atas Old Trafford dari udara."""
    sid = "S05"
    kota(n)
    camera(sid, [(29.48, (OT[0], OT[1], 6.0), -40, 34, 110.0), (34.73, (OT[0], OT[1], 6.0), -62, 30, 96.0)])
    card("fn", "fin_pl", 0, -.14, .5, sid, 29.7)
    plate(green, "p0", "OMZET REKOR", 0, .52, sid, 30.3, .05, t_out=33.3)
    plate(red, "p1", "SISANYA MINUS", 0, .52, sid, 33.97, .055)


def s06(n, A_):
    """Cicilan itu warisan 2005, waktu klub dibeli pakai uang pinjaman: muka timur Old Trafford; foto asli spanduk
    suporter di stadion; pelat 2005 + DIBELI PAKAI UTANG."""
    sid = "S06"
    info = kota(n)
    ex = WM.STAD_C[0] + info["stadium"]["east_x"]
    camera(sid, [(34.73, (ex - 10, OT[1] - 4, 14.0), 20, 18, 92.0), (39.97, (ex - 10, OT[1], 10.0), 4, 10, 66.0)])
    plate(gold, "p0", "WARISAN 2005", 0, .52, sid, 35.89, .055)
    card("ph", "ph_glazer", 0, -.14, .25, sid, 36.9)
    plate(red, "p1", "DIBELI PAKAI UTANG", 0, .4, sid, 38.5, .05)


def s07(n, A_):
    """Menurut hitungan analis, bunga yang sudah dibayar sejak itu ±Rp20 T: kartu estimasi analis; lalu koin emas
    mengalir keluar dari Old Trafford ke menara-menara bank di pusat kota."""
    sid = "S07"
    kota(n)
    card("fi", "fin_int", 0, -.1, .36, sid, 40.27, 43.0)
    coins_fly("cn", sid, 42.3, 46.4, 56, (OT[0], OT[1] + 10, G0 + 16.0), (WM.BEET_C[0], WM.BEET_C[1], G0 + 40.0))
    camera(sid, [(39.97, (OT[0] + 6, OT[1], 8.0), -70, 26, 90.0), (42.6, (OT[0] + 10, OT[1] + 40, 10.0), -92, 30, 170.0),
                 (46.59, (25.0, -40.0, 14.0), -96, 30, 230.0)])
    plate(gold, "p0", "BUNGA SEJAK 2005", 0, .52, sid, 42.69, .05)


def s08(n, A_):
    """uang yang sebenarnya bisa buat beli pemain atau memperbaiki stadion: kamera masuk ke mangkuk Old Trafford;
    11 pemain berkostum merah muncul satu-satu di lapangan; lalu atap tua stadion."""
    sid = "S08"
    kota(n)
    pls = players("pl", "433")
    for k, ob in enumerate(pls):
        pop_in(ob, fr(sid, 49.03 + .06 * k), 1.0, 8)
    camera(sid, [(46.59, (OT[0], OT[1], 3.0), -58, 34, 78.0), (49.0, (OT[0], OT[1], 1.0), -72, 40, 52.0),
                 (51.46, (OT[0], OT[1] + 4, 6.0), -84, 28, 58.0)])
    plate(green, "p0", "BELI PEMAIN", 0, .52, sid, 49.03, .055)
    plate(navy, "p1", "PERBAIKI STADION", 0, .4, sid, 50.01, .05)


def s09(n, A_):
    """Sekarang total utangnya termasuk cicilan transfer pemain > Rp27 T: batang bertumpuk 3 lapis di halaman timur
    (utang lama £578 jt, kredit bergulir £200 jt, cicilan transfer £375 jt), lebih tinggi dari tribun."""
    sid = "S09"
    kota(n)
    bx, by = BAR_C
    az = -20
    segs = bar3("db", bx, by, [(15.0, "bar_r2"), (5.2, "bar_r"), (9.8, "bar_o")], w=5.0)
    grow(segs[0], fr(sid, 51.96), fr(sid, 52.9))
    grow(segs[1], fr(sid, 52.9), fr(sid, 53.4))
    grow(segs[2], fr(sid, 53.29), fr(sid, 54.4))
    side = (bx + 3.4, by - 9.5)
    wplate(crm, "l0", "UTANG LAMA \u00a3578 jt", (side[0], side[1], G0 + 7.0), 1.45, az, sid, 52.3)
    wplate(crm, "l1", "KREDIT \u00a3200 jt", (side[0], side[1], G0 + 17.2), 1.45, az, sid, 53.1)
    wplate(crm, "l2", "TRANSFER \u00a3375 jt", (side[0], side[1], G0 + 25.0), 1.45, az, sid, 53.6)
    cx, cy = bx + 1.8, by - 5.0
    camera(sid, [(51.46, (cx, cy, 10.0), az, 10, 54.0), (54.5, (cx, cy, 16.5), az + 4, 10, 78.0),
                 (56.67, (cx, cy, 17.5), az + 6, 11, 83.0)])
    plate(red, "p0", "TOTAL UTANG", 0, .52, sid, 51.63, .055)


def s10(n, A_):
    """Di saat keuangan seberat itu, kursi pelatih juga nggak pernah tenang: kartu berita TimesLIVE (Pochettino
    usai dibantai Liverpool); lalu kursi pelatih merah di pinggir lapangan bergetar."""
    sid = "S10"
    kota(n)
    cx, cy, cz = ot((3.0, -11.0, 0.0))
    ch = chair("ch", (cx, cy, cz + .05), 1.0)
    ch.rotation_euler.z = math.pi
    shake(ch, fr(sid, 58.73), fr(sid, 60.4), .1, 5)
    camera(sid, [(56.67, (cx, cy - 2, 3.0), 80, 24, 34.0), (58.6, (cx, cy, 1.0), 84, 12, 9.0),
                 (60.54, (cx, cy, 1.2), 92, 10, 7.5)])
    card("nw", "nw_tl", 0, -.06, .3, sid, 56.98, 58.55)
    plate(red, "p0", "KURSI PANAS", 0, .52, sid, 58.73, .06)


def s11(n, A_):
    """Sepanjang tahun ini MU sudah 3x ganti pelatih: 4 kartu foto (Amorim, Fletcher interim, Carrick, Pochettino)
    muncul berurutan di atas tribun Old Trafford."""
    sid = "S11"
    kota(n)
    camera(sid, [(60.54, (OT[0], OT[1], 6.0), -96, 22, 64.0), (63.67, (OT[0], OT[1], 6.0), -88, 20, 58.0)])
    plate(red, "p0", "3X GANTI PELATIH", 0, .52, sid, 61.8, .055)
    for k, (nm, t) in enumerate((("co_amorim", 60.9), ("co_fletcher", 61.35), ("co_carrick", 61.8), ("co_poch", 62.3))):
        u = -.39 if k % 2 == 0 else .39
        v = .1 if k < 2 else -.47
        card(f"c{k}", nm, u, v, .27, sid, t)


def s12(n, A_):
    """dan tiap ganti pelatih, tim harus beradaptasi lagi dari awal: 11 pemain di lapangan berpindah formasi,
    berantakan, lalu menyusun ulang (4-3-3 -> 3-4-3 -> 4-2-3-1)."""
    sid = "S12"
    kota(n)
    pls = players("pl", "433")
    rnd = random.Random(8)
    sc = [(rnd.uniform(-12, 12), rnd.uniform(-8, 8)) for _ in range(11)]
    move_form(pls, sid, 64.26, "433", 10, sc)
    move_form(pls, sid, 64.9, "343", 12)
    sc2 = [(rnd.uniform(-12, 12), rnd.uniform(-8, 8)) for _ in range(11)]
    move_form(pls, sid, 65.6, "343", 10, sc2)
    move_form(pls, sid, 66.15, "4231", 12)
    camera(sid, [(63.67, (OT[0], OT[1], 1.0), -90, 56, 44.0), (67.02, (OT[0], OT[1], 1.0), -84, 60, 40.0)])
    plate(gold, "p0", "ADAPTASI DARI AWAL", 0, .52, sid, 64.89, .05)



def road_crowd(n, seed=13):
    """hari pertandingan: Sir Matt Busby Way ditutup & dipenuhi suporter berbaju merah (kendaraan di ruas itu disembunyikan)."""
    from mathutils import Vector
    sc = bpy.context.scene
    obs = [o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith("mu_fans")]
    for f in sorted({1, (n + TAIL) // 2, n + TAIL}):
        sc.frame_set(f)
        for ob in obs:
            cs = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
            cx = sum(c.x for c in cs) / 8
            cy = sum(c.y for c in cs) / 8
            dx = max(c.x for c in cs) - min(c.x for c in cs)
            dy = max(c.y for c in cs) - min(c.y for c in cs)
            if max(dx, dy) < 14 and -7.5 < cx < 5.5 and -135 < cy < -45:
                ob.hide_render = True
    sc.frame_set(1)
    rnd = random.Random(seed)
    mb = W.MB("mu_road_crowd")
    for k in range(520):
        x = rnd.uniform(-5.4, 3.4)
        y = rnd.uniform(-122, -60)
        C.mini_person(mb, x, y, WM.G0 + .03, rnd.uniform(.92, 1.08), rnd.choice(WM.FAN_KEYS),
                      rnd.choice(("skin1", "skin2", "skin3")), "hair_blk")
    ob = mb.build()
    anim(ob, "location", 1, max(2, n + TAIL), (0, 0, 0), (0, -4.0, 0), "lin")
    return ob


def s13(n, A_):
    """Fans MU, kamu dukung sejak era siapa? Part dua soal...: suporter berkaos merah memadati Sir Matt Busby Way
    menuju Old Trafford; kartu komentar; pelat PART 2."""
    sid = "S13"
    kota(n)
    road_crowd(n)
    camera(sid, [(67.02, (-1.0, -100.0, 2.0), 98, 24, 34.0), (70.25, (-1.0, -112.0, 4.0), 94, 22, 50.0)])
    plate(gold, "p0", "PART 2", 0, .52, sid, 68.94, .065)


def s14(n, A_):
    """siapa yang paling rugi kalau MU beneran degradasi lagi: Old Trafford dari udara, panah merah besar menukik ke
    bawah di atasnya; foto pemain tertunduk."""
    sid = "S14"
    kota(n)
    ar = SJ.arrow3d("ar", (OT[0], OT[1], G0 + 30.0), 9.0, "bar_r", down=True, em=.25)
    ar.rotation_euler.z = face(-70)
    pop_in(ar, fr(sid, 72.59), 1.0, 8)
    anim(ar, "location", fr(sid, 72.59), fr(sid, 73.4), (OT[0], OT[1], G0 + 40.0), (OT[0], OT[1], G0 + 26.0), "out")
    camera(sid, [(70.25, (OT[0], OT[1], 14.0), -70, 22, 120.0), (74.11, (OT[0], OT[1], 18.0), -76, 18, 108.0)])
    plate(gold, "p0", "SIAPA PALING RUGI?", 0, .52, sid, 70.84, .05)
    card("ph", "ph_sad", 0, -.2, .22, sid, 71.2, 72.5)
    plate(red, "p1", "KALAU MU DEGRADASI", 0, .4, sid, 72.59, .05)


def s15(n, A_):
    """Follow biar nggak ketinggalan, fren: diorama Manchester utuh dari udara, kamera mundur."""
    sid = "S15"
    kota(n)
    camera(sid, [(74.11, (OT[0] + 10, OT[1] + 30, 6.0), -86, 30, 160.0), (76.4, (20.0, -20.0, 6.0), -96, 38, 330.0)])


SCENES = {f"S{i:02d}": SP._wrap(f"S{i:02d}", globals()[f"s{i:02d}"]) for i in range(1, 16)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
