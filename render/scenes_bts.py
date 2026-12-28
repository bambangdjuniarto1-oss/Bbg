"""Adegan "Tiga malam konser BTS di GBK" (BTS, Bedah Bisnis).
Rumus 3K: KAIL (3 malam, ±180.000 penonton, potensi omzet tiket ±Rp0,5 T) -> KEJUTAN (antrean war tiket 540.570 hari
pertama, hampir 1 juta hari ketiga; tiket termurah Rp1,8 jt habis hitungan menit; calo menawarkan Rp30 jt untuk 2
tiket VIP, selisihnya nggak masuk kas promotor) -> PELAJARAN (pajak hiburan 10% -> ±Rp50 M ke kas daerah; uang muter
ke hotel, ojol, jasa makeup, pedagang; Pemprov: dampak > Rp600 M; semua karena ARMY: antre, nabung, datang dari
berbagai kota, ±30.000 dari luar negeri) -> CTA (nonton hari ke berapa, dari kota mana? follow).
Dunia: diorama SENAYAN malam konser (world_bts) — Stadion Utama GBK mirip aslinya, panggung 360 derajat, kota Jakarta.

  PSB_TEX=DIR python3 render/scenes_bts.py -- --scene S01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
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
import scenes_kcf as KC  # noqa: E402
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_vap as V  # noqa: E402
import world_gta as G  # noqa: E402
import world_jbt as WJ  # noqa: E402
import world_laundry as WL  # noqa: E402
import world_bts as WB  # noqa: E402
import scenes_nkh as K  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in  # noqa: E402

TIMELINE = [("S01", 0.00), ("S02", 3.28), ("S03", 10.62), ("S04", 16.34), ("S05", 20.49), ("S06", 25.10),
            ("S07", 27.83), ("S08", 35.32), ("S09", 39.12), ("S10", 44.17), ("S11", 49.24), ("S12", 54.83),
            ("S13", 59.32), ("S14", 62.34), ("S15", 70.94), ("S16", 73.97)]
END_T = 76.4
CITY = {s for s, _ in TIMELINE}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
S4.CITY = CITY
G0 = WB.G0
FZ = WB.FZ
face, pulse, stamp_in = SP.face, SP.pulse, SP.stamp_in
gold, red, green, navy, crm = SP.gold, SP.red, SP.green, SP.navy, SP.crm
cp, cpic, fr, camera, hide, grow = SP.cp, SP.cpic, SP.fr, SP.camera, SP.hide, SP.grow
CAMF = SP.CAMF

lp.PAL.update({"hd_purp": "#6E3FD6", "coin": "#E8B43A", "coin2": "#C8922A", "ph_body": "#15161B",
               "ph_bezel": "#2A2C33", "q_rope": "#C9A227", "q_post": "#9A9DA4", "calo_bag": "#3A2A1E",
               "bar_p": "#8A5CC7", "bar_g": "#3FA34D", "bar_r": "#D7262C", "pl_ar": "#E8E8EE"})


def purp(name, body, loc, size=.5, rot_z=0.0):
    return KC.sb(name, body, loc, size, "hd_purp", rot_z, em=.35)


INFO = {}


def kota(n, people=True, crowd=True, imgs=("scr_main", "scr_side")):
    SP.CLAMP[0] = None
    INFO.clear()
    INFO.update(WB.city_bts(n + TAIL, people=people, crowd=crowd, stage_imgs=imgs))
    return INFO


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


# ------------------------------------------------------------------ efek konser
def _emit(m):
    return m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]


def ls_wave(n, speed=.55, lo=1.2, hi=9.0, f0=1):
    """ombak cahaya lightstick keliling stadion: 8 sektor menyala bergantian."""
    for k, m in enumerate(INFO["gbk"]["ls_mats"]):
        inp = _emit(m)
        for f in range(f0, n + TAIL + 1, 3):
            ph = 2 * math.pi * (k / 8 - f / 30 * speed)
            inp.default_value = lo + (hi - lo) * max(0.0, math.cos(ph)) ** 3
            inp.keyframe_insert("default_value", frame=f)


def ls_pulse(n, bpm=124, lo=3.0, hi=7.0):
    """semua lightstick berdenyut seirama ketukan."""
    per = 30 * 60 / bpm
    for m in INFO["gbk"]["ls_mats"]:
        inp = _emit(m)
        for f in range(1, n + TAIL + 1, 2):
            u = (f % per) / per
            inp.default_value = lo + (hi - lo) * math.exp(-u * 5)
            inp.keyframe_insert("default_value", frame=f)


def beams_sweep(n, amp=.42, speed=.9, seed=2):
    rnd = random.Random(seed)
    st = INFO.get("stage")
    if not st:
        return
    for k, ob in enumerate(st["beams"]):
        ph = rnd.uniform(0, 2 * math.pi)
        a = amp * rnd.uniform(.7, 1.2)
        for f in range(1, n + TAIL + 1, 3):
            t = f / 30 * speed
            key(ob, "rotation_euler", f, (a * math.sin(t + ph), a * math.cos(t * .8 + ph * 1.3), 0))


def lasers_spin(n, sid, t0=None, speed=.5):
    obs = WB.lasers("lz")
    f0 = fr(sid, t0) if t0 is not None else 1
    for k, ob in enumerate(obs):
        r = tuple(ob.rotation_euler)
        key(ob, "scale", 1, (1, 1, .001) if t0 is not None else (1, 1, 1))
        if t0 is not None:
            key(ob, "scale", f0 - 1, (1, 1, .001))
            anim(ob, "scale", f0, f0 + 8, (1, 1, .001), (1, 1, 1), "out")
        for f in range(1, n + TAIL + 1, 3):
            key(ob, "rotation_euler", f, (r[0] + .12 * math.sin(f / 30 * 2.1 + k), 0, r[2] + speed * f / 30))
    return obs


def dance(n, bpm=124):
    """7 penampil siluet bergoyang & berpindah formasi di panggung tengah."""
    st = INFO.get("stage")
    if not st:
        return
    per = 30 * 60 / bpm
    for k, ob in enumerate(st["perf"]):
        z0 = ob.location.z
        p0 = tuple(ob.location)
        r0 = ob.rotation_euler.z
        for f in range(1, n + TAIL + 1, 2):
            u = (f % per) / per
            bounce = .12 * abs(math.sin(math.pi * u))
            sway = .25 * math.sin(2 * math.pi * f / (per * 2) + k)
            key(ob, "location", f, (p0[0], p0[1], z0 + bounce))
            key(ob, "rotation_euler", f, (0, .08 * math.sin(2 * math.pi * f / per + k), r0 + sway))


def fans_bounce(n, bpm=124, amp=.09):
    per = 30 * 60 / bpm
    for g, ob in enumerate(INFO["gbk"].get("fans", [])):
        for f in range(1, n + TAIL + 1, 2):
            u = ((f + g * per / 3) % per) / per
            key(ob, "location", f, (0, 0, amp * abs(math.sin(math.pi * u))))


def screens(sid, img_main, img_side):
    """ganti tekstur 4 layar LED panggung."""
    st = INFO.get("stage")
    if not st:
        return
    for k, ob in enumerate(st["screens"]):
        ob.data.materials[0] = G.img_mat(img_main if k < 2 else img_side, 1.3, False, None)


def fireworks(n, sid, t0, spots, seed=4):
    rnd = random.Random(seed)
    for k, p in enumerate(spots):
        WJ.firework(f"fw{k}", p, n + TAIL, fr(sid, t0) + rnd.randrange(0, 24), 40, WJ.FW_KEYS[k % len(WJ.FW_KEYS)],
                    7.0 * rnd.uniform(.85, 1.2), 44, k)


def coins_fly(name, sid, t0, t1, n, p0, p1, arc=40.0, seed=5, s=2.6):
    """koin emas mengalir dari p0 ke p1 dalam lengkung tinggi."""
    rnd = random.Random(seed)
    mb = W.MB(name + "_m")
    mb.cyl(0, 0, -.12 * s, .12 * s, .7 * s, "coin", n=14)
    mb.cyl(0, 0, .12 * s, .14 * s, .55 * s, "coin2", n=14)
    proto = mb.build()
    V.glow(proto, {"coin": .35, "coin2": .25})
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
        jx, jy = rnd.uniform(-5, 5), rnd.uniform(-5, 5)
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


def coin_stack(name, x, y, sid, t0, t1, n=18, s=1.6):
    obs = []
    for k in range(n):
        mb = W.MB(f"{name}{k}")
        mb.cyl(0, 0, 0, .34 * s, 1.0 * s, "coin", n=18)
        mb.cyl(0, 0, .34 * s, .36 * s, .8 * s, "coin2", n=18)
        ob = mb.build((x + (k % 3 - 1) * .05, y, G0 + k * .36 * s))
        V.glow(ob, {"coin": .35})
        f = fr(sid, t0 + (t1 - t0) * k / n)
        z = ob.location.z
        key(ob, "scale", 1, (.001,) * 3)
        key(ob, "scale", f - 1, (.001,) * 3)
        key(ob, "scale", f, (1, 1, 1))
        anim(ob, "location", f, f + 7, (ob.location.x, y, z + 6), (ob.location.x, y, z), "out")
        obs.append(ob)
    return obs


def phone(name, img, loc, h=16.0, rot_z=0.0):
    """ponsel raksasa berdiri (layar menghadap -Y lokal), pivot bawah-tengah."""
    w = h * .5
    mb = W.MB(name)
    mb.box(-w / 2 - .5, .05, -.5, w / 2 + .5, 1.0, h + .5, "ph_body")
    mb.box(-w / 2 - .25, -.02, -.25, w / 2 + .25, .06, h + .25, "ph_bezel")
    body = mb.build(loc, rot_z=rot_z)
    scr = G.img_plane(name + "_scr", img, h=h, w=w, loc=(0, -.05, 0), em=1.6)
    scr.parent = body
    return body, scr


def snake_queue(name, x0, y0, rows=7, per=24, dx=1.15, dy=2.6, seed=7):
    """antrean ular (tali pembatas + penonton) — ARMY berbaju ungu/hitam."""
    rnd = random.Random(seed)
    mb = W.MB(name)
    ppl = W.MB(name + "_p")
    for r in range(rows):
        y = y0 - r * dy
        for c in range(per):
            x = x0 + (c - per / 2) * dx
            if rnd.random() < .92:
                WB.fan(ppl, x + rnd.uniform(-.15, .15), y + rnd.uniform(-.2, .2), G0, 1.0, rnd.choice(WB.FAN_KEYS),
                       rnd.choice(WB.SKINS))
        for sy in (-1, 1):
            yy = y + sy * dy / 2
            for c in range(0, per + 1, 3):
                x = x0 + (c - per / 2) * dx
                mb.cyl(x, yy, G0, G0 + 1.0, .06, "q_post", n=6)
            mb.box(x0 - per / 2 * dx, yy - .03, G0 + .85, x0 + per / 2 * dx, yy + .03, G0 + .92, "q_rope")
    mb.build()
    return ppl.build()


def ticket3d(name, img, loc, w, rot_z=0.0):
    ob = G.img_plane(name, img, w=w, loc=(0, 0, 0), em=1.3, center=True)
    ob.location = loc
    ob.rotation_euler = (0, 0, rot_z)
    return ob


def no_lamps():
    for nm in ("cx_lamps", "cx_lampg"):
        ob = bpy.data.objects.get(nm)
        if ob:
            bpy.data.objects.remove(ob, do_unlink=True)


def calo_char(name, loc, rot):
    lk = dict(skin="skin2", top="c_black", sleeve="c_black", bottom="c_grey", shoe="shoe_dk", hair="cap",
              hair_col="c_black", acc=())
    parts = WL.character(name, lk, loc, rot, s=1.6)
    return parts


# ================================================================== ADEGAN
def s01(n, A_):
    """Tiga malam konser BTS di GBK: kamera turun dari langit Jakarta malam (menara Sudirman, SCBD) ke Stadion Utama
    GBK yang berpendar ungu; pelat 3 MALAM + tanggal."""
    sid = "S01"
    kota(n)
    ls_wave(n)
    beams_sweep(n)
    camera(sid, [(0.0, (60.0, -20.0, 20.0), -128, 30, 300.0), (1.8, (8.0, -4.0, 10.0), -112, 32, 190.0),
                 (3.28, (0.0, 0.0, 10.0), -98, 30, 118.0)])
    plate(gold, "p0", "3 MALAM KONSER", 0, .52, sid, .2, .055)
    plate(crm, "p1", "26 \u2022 27 \u2022 29 DES  \u2022  GBK", 0, .4, sid, 1.0, .042)


def s02(n, A_):
    """sekitar 180.000 penonton, potensi omzet tiket ±Rp0,5 T: kamera masuk mangkuk, lautan lightstick ungu ber-ombak,
    layar LED panggung menampilkan 180.000."""
    sid = "S02"
    kota(n, imgs=("scr_180", "scr_180s"))
    ls_wave(n, speed=.7)
    beams_sweep(n)
    fans_bounce(n)
    dance(n)
    # turun lewat bukaan atap (tepi dalam atap y≈33, z≈27), bukan menembus cincin atap
    camera(sid, [(3.28, (0.0, 0.0, 8.0), -96, 36, 70.0), (5.6, (0.0, 0.0, 9.0), -88, 46, 40.0),
                 (6.9, (0.0, 0.0, 9.0), -80, 23, 28.0), (10.62, (0.0, 0.0, 10.0), -64, 16, 36.0)])
    plate(purp, "p0", "PENONTON", 0, .52, sid, 3.5, .05, t_out=6.3)
    plate(gold, "p1", "POTENSI OMZET TIKET", 0, .52, sid, 6.54, .046)


def s03(n, A_):
    """Waktu war tiket hari pertama dibuka, yang ngantre > 540.000 orang: ponsel raksasa di plaza selatan GBK
    menampilkan ruang tunggu 540.570 + antrean ular ARMY di depannya; kartu berita CNN Indonesia."""
    sid = "S03"
    kota(n)
    fb = INFO["gbk"]["fac_ab"][1]
    py = -fb - 20.0
    ph, scr = phone("ph", "q_540", (0, py, G0), 18.0)
    pop_in(ph, fr(sid, 10.8), 1.0, 10)
    snake_queue("qu", 0, py - 6.0, rows=6, per=26)
    camera(sid, [(10.62, (0.0, py, 9.0), -90, 10, 46.0), (13.8, (0.0, py, 10.0), -96, 14, 54.0),
                 (16.34, (0.0, py, 11.0), -100, 20, 44.0)])   # jangan mundur masuk gedung selatan (y≈-124)
    plate(purp, "p0", "WAR TIKET HARI 1", 0, .52, sid, 11.04, .05)
    card("nw", "nw_cnn540", 0, -.1, .3, sid, 15.0)


def s04(n, A_):
    """Di war hari ketiga antreannya tembus hampir 1 juta: layar ponsel berganti 960.000, antrean makin panjang;
    kamera naik; kartu berita CNN (960 ribu)."""
    sid = "S04"
    kota(n)
    fb = INFO["gbk"]["fac_ab"][1]
    py = -fb - 20.0
    ph, scr = phone("ph", "q_960", (0, py, G0), 18.0)
    snake_queue("qu", 0, py - 6.0, rows=12, per=40, seed=9)
    pulse(ph, fr(sid, 18.84), fr(sid, 20.4), .05, 10)
    camera(sid, [(16.34, (0.0, py - 6, 6.0), -84, 34, 52.0), (18.8, (0.0, py - 8, 8.0), -90, 40, 66.0),
                 (20.49, (0.0, py - 6, 9.0), -94, 42, 72.0)])
    plate(purp, "p0", "WAR HARI 3", 0, .52, sid, 16.34, .05)
    plate(red, "p1", "HAMPIR 1 JUTA", 0, .4, sid, 19.71, .055)
    card("nw", "nw_cnn960", 0, -.16, .28, sid, 16.6, 18.7)


def s05(n, A_):
    """Tiket termurah Rp1,8 jt habis dalam hitungan menit: tiket CAT 3 raksasa melayang di atas GBK, cap SOLD OUT
    menghantam; jam pasir/stopwatch berputar."""
    sid = "S05"
    kota(n)
    ls_wave(n)
    c = (0.0, -30.0, 36.0)
    tk = ticket3d("tk", "tk_cat3", c, 15.5, 0.0)
    pop_in(tk, fr(sid, 20.6), 1.0, 10)
    key(tk, "rotation_euler", fr(sid, 20.6), (0, -.1, -.1))
    anim(tk, "rotation_euler", fr(sid, 20.6), fr(sid, 25.1), (0, -.1, -.1), (0, .06, .08))
    so = G.img_plane("so", "sg_soldout", w=9.5, loc=(0, 0, 0), em=1.4, center=True)
    so.location = (3.0, -31.0, 35.0)
    so.rotation_euler = (0, math.radians(-14), 0)
    stamp_in(so, fr(sid, 23.25), 1.0, 6)
    camera(sid, [(20.49, (0.0, -30.0, 33.0), -90, 6, 46.0), (25.1, (0.0, -30.0, 33.0), -94, 8, 40.0)])
    plate(gold, "p0", "TERMURAH Rp1,8 JT", 0, .52, sid, 20.85, .05)
    plate(red, "p1", "HABIS DALAM MENIT", 0, .4, sid, 24.26, .05)


def s06(n, A_):
    """Begitu barangnya langka, harganya ikut lari: tiket kecil tinggal satu, panah ungu melesat naik di atas stadion."""
    sid = "S06"
    kota(n)
    ls_pulse(n)
    ar = SJ.arrow3d("ar", (5.0, -40.0, 30.0), 14.0, "bar_r", down=False, em=.45)
    ar.rotation_euler.z = face(-90)
    pop_in(ar, fr(sid, 26.2), 1.0, 6)
    anim(ar, "location", fr(sid, 26.2), fr(sid, 27.8), (5.0, -40.0, 22.0), (5.0, -40.0, 40.0), "out")
    tk = ticket3d("tk", "tk_vip", (-7.0, -42.0, 32.0), 13.0)
    tk.rotation_euler.y = .12
    pop_in(tk, fr(sid, 25.2), 1.0, 8)
    camera(sid, [(25.1, (0.0, -40.0, 33.0), -90, 8, 46.0), (27.83, (0.0, -40.0, 37.0), -90, 6, 52.0)])
    plate(gold, "p0", "BARANG LANGKA", 0, .52, sid, 25.2, .05)
    plate(red, "p1", "HARGA IKUT LARI", 0, .4, sid, 26.6, .05)


def s07(n, A_):
    """Di tangan calo, tiket VIP sempat ditawarkan sampai Rp30 jt, tapi selisihnya nggak masuk kas promotor: sosok calo
    berjaket hitam di gerbang selatan mengipas tiket VIP; kartu harga resmi vs calo."""
    sid = "S07"
    kota(n)
    fa, fb = INFO["gbk"]["fac_ab"]
    gy = -fb - 4.5
    no_lamps()
    parts = calo_char("calo", (8.0, gy - 2.0, G0), 0.0)
    for k in range(4):
        t = ticket3d(f"tkf{k}", "tk_vip", (0, 0, 0), 1.6)
        t.parent = parts["armR"]
        t.location = (.15, -.35, -.45)
        t.rotation_euler = (math.radians(70), math.radians(-30 + 20 * k), 0)
    parts["armR"].rotation_euler = (-1.3, 0, -.2)
    for f in range(fr(sid, 28.0), fr(sid, 35.3), 6):
        key(parts["armR"], "rotation_euler", f, (-1.3 + .15 * math.sin(f * .5), 0, -.2))
    camera(sid, [(27.83, (8.0, gy - 2, 2.6), -100, 8, 11.0), (30.4, (8.0, gy - 2, 3.6), -88, 10, 13.0),
                 (35.32, (8.0, gy - 2, 4.6), -80, 12, 17.0)])
    plate(red, "p0", "CALO", 0, .52, sid, 28.29, .06, t_out=30.4)
    card("cd", "cd_calo", 0, .16, .3, sid, 30.54)
    plate(navy, "p1", "BUKAN KE PROMOTOR", 0, -.22, sid, 34.13, .046)


def s08(n, A_):
    """Yang menikmati justru orang yang cuma menang war: koin emas mengalir dari stadion ke kantong calo; kartu berita
    Medcom (dijual lagi 3x lipat)."""
    sid = "S08"
    kota(n)
    fa, fb = INFO["gbk"]["fac_ab"]
    gy = -fb - 4.5
    no_lamps()
    calo_char("calo", (8.0, gy - 2.0, G0), 0.0)
    mb = W.MB("bag")
    mb.box(-1.0, -.8, 0, 1.0, .8, 1.5, "calo_bag")
    mb.box(-1.05, -.85, 1.5, 1.05, .85, 1.62, "coin2")
    bag = mb.build((10.4, gy - 2.6, G0))
    coins_fly("cn", sid, 35.6, 38.6, 40, (0.0, 0.0, FZ + 24.0), (10.4, gy - 2.6, G0 + 1.6), arc=14.0, s=1.4)
    pulse(bag, fr(sid, 36.5), fr(sid, 39.0), .08, 8)
    camera(sid, [(35.32, (9.0, gy - 2, 5.0), -96, 18, 22.0), (39.12, (9.0, gy - 2, 3.0), -92, 12, 14.0)])
    card("nw", "nw_medcalo", 0, -.12, .28, sid, 35.5, 37.7)
    plate(gold, "p0", "YANG UNTUNG:", 0, .52, sid, 35.6, .046)
    plate(red, "p1", "SI PEMENANG WAR", 0, .4, sid, 37.86, .05)


def s09(n, A_):
    """Dari setiap tiket resmi 10% masuk kas Jakarta sebagai pajak hiburan: koin mengalir dari GBK ke Balai Kota DKI
    (barat laut); kartu tarif PBJT 10%."""
    sid = "S09"
    kota(n)
    ls_wave(n)
    bk = INFO["balai"]
    coins_fly("cn", sid, 40.0, 44.0, 46, (0.0, 0.0, FZ + 24.0), bk["top"], arc=60.0)
    camera(sid, [(39.12, (-40.0, 40.0, 10.0), -60, 34, 190.0), (44.17, (-110.0, 100.0, 8.0), -70, 30, 150.0)])
    plate(purp, "p0", "PAJAK HIBURAN", 0, .52, sid, 39.3, .05)
    card("cd", "cd_tax", 0, -.12, .34, sid, 40.56, 43.9)
    plate(gold, "p1", "10% KE KAS JAKARTA", 0, .4, sid, 42.0, .046)


def s10(n, A_):
    """Jadi dari tiga malam ini ±Rp50 M masuk kas daerah: tumpukan koin tumbuh di halaman Balai Kota; Monas ungu."""
    sid = "S10"
    kota(n)
    bc = INFO["balai"]["face"]
    coin_stack("cs", bc[0] - 4.0, bc[1] - 10.0, sid, 44.4, 47.6, 16)
    coin_stack("cs2", bc[0] + 4.0, bc[1] - 10.0, sid, 45.0, 48.0, 14)
    coins_fly("cn", sid, 44.2, 46.5, 20, (-60.0, 60.0, 50.0), (bc[0], bc[1] - 10.0, G0 + 6.0), arc=10.0, seed=7)
    camera(sid, [(44.17, (bc[0], bc[1] - 6, 6.0), -96, 14, 54.0), (49.24, (bc[0] + 4, bc[1] - 4, 8.0), -82, 16, 64.0)])
    plate(purp, "p0", "MASUK KAS DAERAH", 0, .52, sid, 48.22, .048)
    card("nw", "nw_ddtc", 0, .1, .26, sid, 44.3, 45.9)


def s11(n, A_):
    """Di luar stadion uangnya muter ke hotel, ojol, jasa makeup, pedagang: kamera menyusur plaza utara (tenda
    pedagang, stan makeup, titik jemput ojol berjaket hijau) lalu hotel 'KAMAR PENUH'."""
    sid = "S11"
    kota(n)
    vd = INFO["vendors"]
    ho = INFO["north"]["hotels"][1]
    sg = G.img_plane("sg_h", "sg_penuh", w=10.0, loc=(ho[0], ho[1] - .3, ho[2] - 14.0), em=1.6)
    stamp_in(sg, fr(sid, 51.21), 1.0, 6)
    mk = vd["makeup"]
    s2 = G.img_plane("sg_m", "sg_makeup", w=6.0, loc=(mk[0], mk[1] - .6, mk[2] + 1.6), em=1.5)
    stamp_in(s2, fr(sid, 52.1), 1.0, 6)
    oj = vd["ojol"]
    s3 = G.img_plane("sg_o", "sg_ojol", w=9.0, loc=(oj[0], oj[1] - 7.0, G0 + 4.0), em=1.5)
    stamp_in(s3, fr(sid, 51.82), 1.0, 6)
    s4 = G.img_plane("sg_v", "sg_merch", w=7.0, loc=(0.0, 60.0, G0 + 4.2), em=1.5)
    stamp_in(s4, fr(sid, 53.11), 1.0, 6)
    camera(sid, [(49.24, (92.0, 120.0, 38.0), -98, 6, 56.0), (51.05, (92.0, 120.0, 40.0), -90, 4, 46.0),
                 (51.7, (24.0, 80.0, 2.0), -92, 30, 26.0), (52.4, (-22.0, 72.0, 2.0), -88, 22, 18.0),
                 (54.83, (0.0, 78.0, 2.0), -92, 34, 30.0)])
    plate(gold, "p0", "UANGNYA MUTER", 0, .52, sid, 49.5, .05)
    plate(crm, "p1", "HOTEL \u2022 OJOL \u2022 MAKEUP", 0, .4, sid, 51.3, .042, t_out=52.8)
    plate(crm, "p2", "PEDAGANG SEKITAR GBK", 0, .4, sid, 53.11, .042)


def s12(n, A_):
    """Pemprov memperkirakan dampak ekonominya > Rp600 M: diorama Senayan utuh dari udara, gedung-gedung berpendar
    ungu; kartu berita Disway (judul)."""
    sid = "S12"
    kota(n)
    ls_wave(n)
    camera(sid, [(54.83, (10.0, 10.0, 10.0), -70, 34, 230.0), (59.32, (0.0, 0.0, 10.0), -86, 30, 280.0)])
    plate(purp, "p0", "DAMPAK EKONOMI", 0, .52, sid, 56.25, .05)
    card("nw", "nw_disway600", 0, .12, .2, sid, 55.0, 57.7)


def s13(n, A_):
    """Semua itu bukan cuma karena 7 orang di atas panggung: panggung 360 tengah, 7 penampil siluet di bawah sorot
    dan laser; layar ungu."""
    sid = "S13"
    kota(n, imgs=("scr_purple", "scr_purple_s"))
    beams_sweep(n, .5, 1.3)
    lasers_spin(n, sid)
    dance(n)
    ls_pulse(n)
    fans_bounce(n)
    camera(sid, [(59.32, (0.0, 0.0, FZ + 2.6), -70, 10, 15.0), (62.34, (0.0, 0.0, FZ + 3.0), -110, 14, 19.0)])
    plate(crm, "p0", "BUKAN CUMA 7 ORANG", 0, .52, sid, 60.79, .046)


def s14(n, A_):
    """tapi karena ARMY: rela antre, menabung berbulan-bulan, datang dari berbagai kota, termasuk ±30.000 dari luar
    negeri: tribun berombak lightstick, layar 'BORAHAE'; kartu berita Katadata (bandara)."""
    sid = "S14"
    kota(n, imgs=("scr_army", "scr_armys"))
    ls_wave(n, speed=.9, hi=10.0)
    beams_sweep(n)
    fans_bounce(n)
    dance(n)
    camera(sid, [(62.34, (0.0, 0.0, 10.0), -40, 18, 40.0), (66.0, (0.0, 0.0, 10.0), -10, 22, 42.0),
                 (70.94, (0.0, 0.0, 12.0), 30, 30, 52.0)])
    plate(purp, "p0", "KARENA ARMY", 0, .52, sid, 62.78, .06)
    plate(crm, "p1", "RELA ANTRE", 0, .4, sid, 63.51, .044, t_out=64.45)
    plate(crm, "p2", "NABUNG BERBULAN-BULAN", 0, .4, sid, 64.54, .044, t_out=66.5)
    plate(crm, "p3", "DARI BERBAGAI KOTA", 0, .4, sid, 66.61, .044, t_out=68.3)
    card("nw", "nw_kata180", 0, -.04, .24, sid, 66.9, 68.55)


def s15(n, A_):
    """ARMY, kamu nonton hari ke berapa, dan datang dari kota mana?: kembang api di atas GBK, kamera di atas atap."""
    sid = "S15"
    kota(n)
    ls_wave(n)
    beams_sweep(n)
    fireworks(n, sid, 70.9, [(-30, 20, 58), (25, 30, 64), (0, -30, 60), (40, -10, 56), (-20, -24, 66)])
    camera(sid, [(70.94, (0.0, 0.0, 18.0), -100, 24, 120.0), (73.97, (0.0, 0.0, 22.0), -92, 22, 110.0)])
    plate(purp, "p0", "HARI KE BERAPA?", 0, .52, sid, 71.56, .05)
    plate(gold, "p1", "DARI KOTA MANA?", 0, .4, sid, 73.25, .05)


def s16(n, A_):
    """Follow biar nggak ketinggalan, fren: diorama Senayan malam utuh, kembang api, kamera mundur."""
    sid = "S16"
    kota(n)
    ls_wave(n)
    fireworks(n, sid, 73.97, [(-30, 20, 58), (25, 30, 64), (0, -30, 60), (-80, 60, 50), (70, 60, 54)], seed=9)
    camera(sid, [(73.97, (0.0, 0.0, 12.0), -92, 26, 130.0), (76.4, (10.0, 10.0, 8.0), -100, 34, 300.0)])


def _fast(sid, fn):
    """ribuan pemancar kecil (lightstick, jendela, lampu) tidak dijadikan sumber cahaya sampel (render jauh lebih
    cepat); penerangan datang dari lampu area/spot + latar."""
    w = SP._wrap(sid, fn)

    def run(n, A):
        r = w(n, A)
        keep = set(os.environ.get("BTS_EMIT_KEEP", "none").split(","))
        for m in bpy.data.materials:
            k = m.name.split("_", 1)[1].rsplit("_", 1)[0] if m.name.startswith("m_") else ""
            if k not in keep and os.environ.get("BTS_FAST", "1") == "1":
                m.cycles.emission_sampling = "NONE"
        bpy.context.scene.cycles.transparent_max_bounces = int(os.environ.get("BTS_TBOUNCE", "6"))
        cy = bpy.context.scene.cycles
        cy.adaptive_threshold = float(os.environ.get("BTS_ATH", "0.05"))
        cy.max_bounces = int(os.environ.get("BTS_BOUNCE", "3"))
        cy.diffuse_bounces = min(cy.diffuse_bounces, cy.max_bounces)
        return r
    return run


SCENES = {f"S{i:02d}": _fast(f"S{i:02d}", globals()[f"s{i:02d}"]) for i in range(1, 17)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
