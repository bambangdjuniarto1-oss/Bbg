"""Adegan "Gorengan, tepung & bisnis yang dekat kekuasaan" (TPG).
Rumus 3K: KAIL (gorengan tiap pagi; tepungnya dulu hampir semua dari satu pabrik ber-hak istimewa; apa bisnis harus
dekat kekuasaan biar jadi raksasa?) -> KEJUTAN 1 (1972 impor gandum hanya lewat Bulog, digiling Bogasari milik Liem
Sioe Liong, sahabat lama Pak Harto; 1994: 90% tepung dari satu perusahaan) -> KEJUTAN 2 (cengkeh kretek: tata niaga
BPPC dipimpin putra bungsu presiden; harga dasar Rp8.000/kg, petani kebagian Rp5.000; riset: kabar Pak Harto sakit ->
saham perusahaan dekat beliau jatuh lebih dalam; 1998 kekuasaan berganti, Salim lepas 100+ bisnis untuk utang Rp53 T
termasuk BCA) -> PELAJARAN (pabrik tetap jalan karena tukang gorengan tetap butuh tepung; setelah pabrik lain boleh
masuk pangsa turun ke 57%; koneksi bikin cepat besar, yang bikin bertahan pelanggan & angka sehat; catat tiap rupiah;
template di link bio) -> CTA (pernah merasa kalah sama orang dalam? cerita di komen; follow).
Dunia: kota diorama TERLUAS (world_tpg) — 17 dari 26 adegan di kota; studio panggung TEBAL non-neon bertema.
Tokoh nyata TIDAK digambarkan: nama hanya teks pada pelat. Merek/lembaga hanya teks biasa.

  PSB_TEX=DIR python3 render/scenes_tpg.py -- --scene T01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_idm as SI  # noqa: E402
import scenes_gok as SG  # noqa: E402
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_laundry as L  # noqa: E402
import world_vap as V  # noqa: E402
import world_gta as G  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_idm as I  # noqa: E402
import world_amdk as A  # noqa: E402
import world_tahu as T  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_tpg as WT  # noqa: E402
import scenes_nkh as K  # noqa: E402
import scenes_ojl as SO  # noqa: E402
import scenes_kcf as KC  # noqa: E402
from scenes import orbit  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in  # noqa: E402

TIMELINE = [("T01", 0.00), ("T02", 1.85), ("T03", 4.40), ("T04", 6.55), ("T05", 11.15), ("T06", 13.70),
            ("T07", 17.85), ("T08", 20.25), ("T09", 23.80), ("T10", 27.45), ("T11", 31.65), ("T12", 36.05),
            ("T13", 39.20), ("T14", 42.45), ("T15", 44.80), ("T16", 50.20), ("T17", 54.15), ("T18", 56.15),
            ("T19", 58.15), ("T20", 60.10), ("T21", 62.85), ("T22", 64.65), ("T23", 68.05), ("T24", 71.70),
            ("T25", 75.75), ("T26", 77.60)]
END_T = 80.4
CITY = {"T01", "T02", "T03", "T05", "T06", "T07", "T09", "T10", "T12", "T14", "T15", "T16", "T17", "T20", "T21",
        "T24", "T26"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
G0 = WT.G0
pulse, vanish, spin, face, slam = SG.pulse, SG.vanish, SG.spin, SG.face, SG.slam
ped, card, grow = SI.ped, SI.card, SI.grow
stamp_in, bob, drop, pin = KC.stamp_in, KC.bob, KC.drop, KC.pin
CLAMP = KC.CLAMP

lp.PAL.update({"tp_wheat": "#C98A2E", "tp_mar": "#7A1F28", "tp_crm": "#F4E6CC", "pl_wheat2": "#7E5418",
               "pl_mar2": "#45101A", "pl_crm2": "#B9A27C", "ch_gold": "#E3A93C", "ch_grey": "#B9B3A6",
               "ch_c1": "#2E6FC4", "ch_c2": "#2E9A55", "ch_c3": "#E08A1E", "ch_c4": "#7A4FB8", "ch_c5": "#D23A3A",
               "ch_grid": "#5A4634", "ch_base": "#3A2618", "tag_r": "#E0262F", "x_red": "#E0262F",
               "kr_paper": "#F4F1EA", "kr_filter": "#C9853A", "kr_ember": "#FF5A1F", "chain": "#E3A93C"})
SI.DARK.update({"tp_wheat": "pl_wheat2", "tp_mar": "pl_mar2", "tp_crm": "pl_crm2"})
TAN_V, TAN_H = .5, .5 * 9 / 16          # kamera: sensor vertikal 24 mm, lensa 24 mm, potret 9:16


# ------------------------------------------------------------------ pelat
sb, gold, red, green, navy = KC.sb, KC.gold, KC.red, KC.green, KC.navy


def wheat(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "tp_wheat", rot_z, "hd_white", em=.18, txt_em=.3)


def mar(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "tp_mar", rot_z, "tp_crm", em=.15, txt_em=.3)


def crm(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "tp_crm", rot_z, "hd_ink", em=.15, txt_em=0.0)


def cam_pt(cam, u, v, fwd=.3):
    """titik dunia yang tampak di layar (u kiri-kanan, v bawah-atas; -1..1) pada jarak (1-fwd)*dist kamera."""
    tgt, az, el, dist = cam
    c = Vector(orbit(tgt, az, el, dist))
    f = (Vector(tgt) - c).normalized()
    r = f.cross(Vector((0, 0, 1))).normalized()
    up = r.cross(f)
    d = dist * (1 - fwd)
    return c + f * d + r * (u * d * TAN_H) + up * (v * d * TAN_V), d


def cp(fn, name, body, cam, u, v, sr=.05, fwd=.3):
    """pelat di kota, diletakkan menurut layar kamera: ukuran relatif jarak; tidak keluar bingkai kiri/kanan."""
    _, d = cam_pt(cam, 0, 0, fwd)
    size = sr * d
    half = d * TAN_H
    w = SI.D.text_w(body, size) + .84 * size + .28 * max(size, .35)
    if w > 1.8 * half:
        size *= 1.8 * half / w
        w = 1.8 * half
    lim = max(0.0, (.93 * half - w / 2) / half)
    u = max(-lim, min(lim, u))
    p, _ = cam_pt(cam, u, v, fwd)
    h = 1.75 * size
    return fn(name, body, (p.x, p.y, p.z - h / 2), size, face(cam[1]))


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


def kota(n, people=True):
    CLAMP[0] = None
    return WT.city_tpg(n_all(n), people=people)


def stage(theme="wheat", c=(0, 0, 2.4), s=1.5, lim=2.15):
    CLAMP[0] = lim
    return WT.studio(c, s, theme=theme)


def st_cam(sid, t0, t1, z=2.4, d=12.6, sweep=(-84, -96), el=7):
    KC.st_cam(sid, t0, t1, z, d, sweep, el)


def anchor(name, loc):
    an = bpy.data.objects.new(name, None)
    lp._link(an)
    an.location = loc
    return an


# ------------------------------------------------------------------ objek kecil
def ring_sector(name, r0, r1, a0, a1, key_, depth=.4, n=None, loc=(0, 0, 0)):
    """irisan donat tebal berdiri menghadap -y; sudut searah jarum jam dari jam 12 (derajat)."""
    n = n or max(2, int(abs(a1 - a0) / 4))
    mb = W.MB(name)
    vs = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        for r in (r1, r0):
            for y in (-depth / 2, depth / 2):
                vs.append((math.sin(a) * r, y, math.cos(a) * r))
    fs = []
    for i in range(n):
        b, c = 4 * i, 4 * (i + 1)
        fs += [(b, c, c + 2, b + 2), (b + 1, b + 3, c + 3, c + 1), (b, b + 1, c + 1, c), (b + 2, c + 2, c + 3, b + 3)]
    e = 4 * n
    fs += [(0, 2, 3, 1), (e, e + 1, e + 3, e + 2)]
    mb.poly(vs, fs, key_)
    ob = mb.build(loc)
    V.glow(ob, {key_: .22})
    return ob


def donut(prefix, loc, pct_slices, r0=1.15, r1=2.3, depth=.45, sid=None, t=None, dt=.012):
    """donat persen: pct_slices = [(a0_deg, a1_deg, key)], tiap irisan 6 derajat muncul berurutan."""
    out = []
    k = 0
    for (a0, a1, key_) in pct_slices:
        a = a0
        while a < a1 - 1e-6:
            b = min(a1, a + 6.0)
            ob = ring_sector(f"{prefix}{k}", r0, r1, a, b, key_, depth, loc=loc)
            if t is not None:
                pop_in(ob, fr(sid, t + dt * k), 1.0, 5)
            out.append((ob, a, b, key_))
            k += 1
            a = b
    hub = W.MB(prefix + "_hub")
    hub.disc_y(0, depth / 2 - .05, 0, r0 + .02, depth - .1, "ch_base", n=40)
    hub.disc_y(0, depth / 2 + .02, 0, r1 + .18, .14, "ch_base", n=48)
    hub.build(loc)
    return out


def mini_istana(name, loc, s=1.0):
    """istana mini (ilustrasi generik neoklasik): podium, gedung, 6 pilar, pedimen, bendera."""
    mb = W.MB(name)
    mb.box(-1.6 * s, -.9 * s, 0, 1.6 * s, .9 * s, .25 * s, "is_base")
    mb.box(-1.4 * s, -.2 * s, .25 * s, 1.4 * s, .8 * s, 1.55 * s, "is_white")
    for k in range(6):
        mb.cyl((-1.0 + k * .4) * s, -.55 * s, .25 * s, 1.35 * s, .085 * s, "is_white", n=10)
    mb.box(-1.25 * s, -.75 * s, 1.35 * s, 1.25 * s, -.2 * s, 1.55 * s, "is_cream")
    mb.prism_y([(-1.3 * s, 1.55 * s), (1.3 * s, 1.55 * s), (0, 2.05 * s)], -.75 * s, .8 * s, "is_white")
    mb.cyl(0, -.77 * s, 1.7 * s, 1.74 * s, .12 * s, "is_gold", n=12)
    mb.box(1.2 * s, .5 * s, 1.55 * s, 1.24 * s, .54 * s, 2.7 * s, "kp_pole")
    mb.box(1.24 * s, .51 * s, 2.45 * s, 1.7 * s, .53 * s, 2.7 * s, "flag_red")
    mb.box(1.24 * s, .51 * s, 2.2 * s, 1.7 * s, .53 * s, 2.45 * s, "tee")
    ob = mb.build(loc)
    V.glow(ob, {"is_gold": .4, "is_white": .05})
    return ob


def clove_bud(name, loc, s=1.0, rot=(0, 0, 0)):
    """bunga cengkeh kering raksasa: tangkai + 4 kelopak + kuncup bulat."""
    mb = W.MB(name)
    mb.cyl(0, 0, 0, 1.6 * s, .16 * s, "clove", n=8, r_top=.22 * s)
    for k in range(4):
        a = k * math.pi / 2 + .4
        mb.sphere(math.cos(a) * .2 * s, math.sin(a) * .2 * s, 1.72 * s, .16 * s, "clove2", sz=.22 * s)
    mb.sphere(0, 0, 1.95 * s, .26 * s, "clove", sz=.25 * s)
    ob = mb.build(loc)
    ob.rotation_euler = rot
    V.glow(ob, {"clove2": .1})
    return ob


def kretek_stick(name, loc, s=1.0, rot=(0, 0, 0)):
    mb = W.MB(name)
    mb.cyl(0, 0, 0, .9 * s, .17 * s, "kr_filter", n=14)
    mb.cyl(0, 0, .9 * s, 3.2 * s, .17 * s, "kr_paper", n=14)
    mb.cyl(0, 0, 3.2 * s, 3.32 * s, .165 * s, "kr_ember", n=14)
    for k in range(6):                                   # bintik cengkeh di kertas
        mb.sphere(.17 * s * math.cos(k * 2.1), .17 * s * math.sin(k * 2.1), (1.2 + k * .33) * s, .03 * s, "clove")
    ob = mb.build(loc)
    ob.rotation_euler = rot
    V.glow(ob, {"kr_ember": 2.5})
    return ob


def chain(name, p0, p1, n=7, s=.25, key_="chain"):
    """rantai emas (koneksi) dari p0 ke p1: mata rantai kotak bergantian 90 derajat."""
    out = []
    a, b = Vector(p0), Vector(p1)
    d = b - a
    yaw = math.atan2(d.y, d.x)
    pitch = math.atan2(d.z, math.hypot(d.x, d.y))
    for k in range(n):
        mb = W.MB(f"{name}{k}")
        L_, w_, t_ = 1.1 * s, .55 * s, .12 * s
        mb.box(-L_ / 2, -t_ / 2, w_ / 2 - t_, L_ / 2, t_ / 2, w_ / 2, key_)
        mb.box(-L_ / 2, -t_ / 2, -w_ / 2, L_ / 2, t_ / 2, -w_ / 2 + t_, key_)
        mb.box(-L_ / 2, -t_ / 2, -w_ / 2, -L_ / 2 + t_, t_ / 2, w_ / 2, key_)
        mb.box(L_ / 2 - t_, -t_ / 2, -w_ / 2, L_ / 2, t_ / 2, w_ / 2, key_)
        p = a + d * ((k + .5) / n)
        ob = mb.build((p.x, p.y, p.z))
        ob.rotation_euler = ((k % 2) * math.pi / 2, -pitch, yaw)
        V.glow(ob, {key_: .35})
        out.append(ob)
    return out


def dots_arc(name, p0, p1, sid, t, n=14, h=None, key_="ch_gold", r=.6, dur=.5):
    """jejak titik melengkung (aliran tepung) dari p0 ke p1, muncul berurutan."""
    a, b = Vector(p0), Vector(p1)
    h = h if h is not None else (b - a).length * .25
    out = []
    for k in range(n):
        u = (k + .5) / n
        p = a.lerp(b, u)
        p.z += 4 * h * u * (1 - u)
        mb = W.MB(f"{name}{k}")
        mb.sphere(0, 0, 0, r, key_)
        ob = mb.build((p.x, p.y, p.z))
        V.glow(ob, {key_: .9})
        pop_in(ob, fr(sid, t + dur * u), 1.0, 5)
        out.append(ob)
    return out


def decree(name, loc, s=1.0, rot_z=0.0):
    """surat izin khusus (ilustrasi): kertas krem, baris teks, cap merah bulat."""
    root = anchor(name, loc)
    mb = W.MB(name + "_p")
    L.rbox(mb, -1.0 * s, -.04 * s, 0, 1.0 * s, .04 * s, 2.6 * s, "tp_crm", c=.06 * s)
    for k in range(5):
        mb.box(-.75 * s, -.06 * s, (1.6 - k * .26) * s, (.75 - (k % 2) * .3) * s, -.04 * s, (1.68 - k * .26) * s,
               "ch_grid")
    mb.disc_y(.45 * s, -.07 * s, .5 * s, .32 * s, .04 * s, "hd_red", n=20)
    po = mb.build(parent=root)
    V.glow(po, {"tp_crm": .2, "hd_red": .3})
    t = WK._text(name + "_t", "IZIN KHUSUS", (0, -.08 * s, 2.05 * s), .26 * s, "tp_mar", .1, depth=.02)
    t.parent = root
    root.rotation_euler.z = rot_z
    return root


def bars_chart(prefix, items, base=(0, .2, .45), unit=1.0, w=1.5, gap=2.4, grid=None, sid=None):
    """bar presisi: items = [(nilai, key, t_tumbuh)]; tinggi = nilai*unit (persis proporsional); garis grid."""
    x0 = -(len(items) - 1) * gap / 2
    out = []
    gb = W.MB(prefix + "_axis")
    span = (len(items) - 1) * gap + w + 1.4
    gb.box(-span / 2, base[1] - .9, base[2] - .06, span / 2, base[1] + .9, base[2], "ch_base")
    for g in (grid or []):
        z = base[2] + g * unit
        gb.box(-span / 2, base[1] + .78, z - .025, span / 2, base[1] + .82, z + .025, "ch_grid")
    gb.build()
    for k, (val, key_, t) in enumerate(items):
        x = base[0] + x0 + k * gap
        b = SI.bar(f"{prefix}{k}", (x, base[1], base[2]), val * unit, key_, w)
        if t is not None:
            grow(b, fr(sid, t), fr(sid, t) + 12)
        out.append((b, x, base[2] + val * unit))
    return out


def gorengan_rain(prefix, sid, t, n, center, spread=3.0, s=.5, z0=8.0, seed=1):
    rnd = random.Random(seed)
    kinds = ("bakwan", "pisang", "tempe")
    out = []
    for k in range(n):
        x = center[0] + rnd.uniform(-spread, spread)
        y = center[1] + rnd.uniform(-spread * .4, spread * .4)
        g = WT.gorengan_big(f"{prefix}{k}", (x, y, center[2]), s * rnd.uniform(.8, 1.2), kinds[k % 3],
                            (rnd.uniform(-.6, .6), rnd.uniform(-.6, .6), rnd.uniform(0, 6)))
        drop(g, fr(sid, t + .06 * k), z0, 8)
        out.append(g)
    return out


def sun_shift(f0, f1, energy=2.2, col=(1.0, .62, .38)):
    sun = bpy.data.objects.get("sun")
    if not sun:
        return
    e0, c0 = sun.data.energy, tuple(sun.data.color)
    for f, e, c in ((1, e0, c0), (f0, e0, c0), (f1, energy, col)):
        sun.data.energy = e
        sun.data.color = c
        sun.data.keyframe_insert("energy", frame=f)
        sun.data.keyframe_insert("color", frame=f)


# ================================================================== KAIL
def t01(n, A_):
    """Gorengan yang kamu beli tiap pagi: dari udara kota diorama luas, kamera menukik ke pangkalan GEROBAK GORENGAN
    di depan toko tepung; tiga gorengan raksasa (bakwan, tempe, pisang) jatuh di jalan; pelat GORENGAN + TIAP PAGI."""
    sid = "T01"
    info = kota(n)
    cx = info["hero"]["cx"]
    az = -100
    tgt = (cx + .4, -26.6, 2.4)
    camf = (tgt, az, 14, 19.0)
    camera(sid, [(0.0, (70, -30, 0), -98, 56, 520), (0.95, (cx + 2, -26, 5), -102, 34, 90),
                 (1.35, tgt, az, 24, 34), (1.65, tgt, az, 15, 21.0), (1.85, tgt, az, 14, 19.0)], lens=24)
    for k, (dx, kind) in enumerate(((-3.6, "bakwan"), (0.2, "tempe"), (3.8, "pisang"))):
        g = WT.gorengan_big(f"gg{k}", (cx + dx, -29.6, G0 + .9), 1.35, kind, (1.05, 0, face(az) + (k - 1) * .25))
        slam(g, fr(sid, .45 + .14 * k), G0 + 18.0, G0 + .9, 6, 1.0)
    p0 = cp(gold, "p0", "GORENGAN", camf, 0, .62, .085)
    stamp_in(p0, fr(sid, .08), 1.0, 6)
    p1 = cp(wheat, "p1", "TIAP PAGI", camf, .25, .38, .06)
    pop_in(p1, fr(sid, 1.28), 1.0, 6)
    A_["CART"] = (info["corner"]["carts"][0]["root"], (0, 0, 1.6))


def t02(n, A_):
    """tepungnya dulu hampir semua digiling satu pabrik: dari wajan gerobak kamera naik tinggi; jejak titik emas
    mengalir dari PABRIK TEPUNG di pelabuhan ke SEMUA gerobak di kota; pelat TEPUNGNYA + HAMPIR SEMUA + 1 PABRIK."""
    sid = "T02"
    info = kota(n)
    cart = info["corner"]["carts"][0]
    cx = info["hero"]["cx"]
    mx, my, mz = info["port"]["mill"]
    camera(sid, [(1.85, (cx - 1.0, -24.4, 1.5), -112, 18, 9.5), (2.75, (40, -40, 10), -100, 40, 240),
                 (3.6, (150, -70, 14), -98, 34, 230), (4.4, (190, -80, 20), -96, 30, 205)], lens=24)
    sk = card("sk", "sack_tpg", 2.4, (cx - 1.6, -26.4, G0 + 1.4), face(-112) + .1, .95, sid, 1.95)
    bob(sk, fr(sid, 1.95) + 9, fr(sid, 3.0), .1, 30)
    p0 = cp(wheat, "p0", "TEPUNGNYA", ((cx - 1.0, -24.4, 1.5), -112, 18, 9.5), 0, .55, .085)
    pop_in(p0, fr(sid, 1.92), 1.0, 6)
    vanish(p0, fr(sid, 2.5), 4)
    camf = ((190, -80, 20), -96, 30, 205)
    p1 = cp(navy, "p1", "HAMPIR SEMUA", camf, -.2, .6, .045)
    pop_in(p1, fr(sid, 2.62), 1.0, 6)
    p2 = cp(gold, "p2", "DIGILING 1 PABRIK", camf, .1, .38, .055)
    stamp_in(p2, fr(sid, 3.7), 1.0, 6)
    targets = [c["root"].location for c in info["carts"]] + [cart["root"].location]
    for k, tl in enumerate(targets):
        dots_arc(f"da{k}", (mx, my - 6, mz + 6), (tl.x, tl.y, G0 + 3), sid, 3.0 + .06 * k, 16, None, "ch_gold", 1.1, .7)
    for k, tl in enumerate(targets):
        pp = pin(f"pn{k}", (tl.x, tl.y, G0 + 4.0), 3.2)
        pp.rotation_euler.z = face(-96)
        pop_in(pp, fr(sid, 3.6 + .05 * k), 1.0, 6)
    A_["MILL"] = (anchor("mill_a", (mx, my, mz)), (0, 0, 0))


def t03(n, A_):
    """yang dapat hak istimewa dari negara: ISTANA (ilustrasi generik); SURAT IZIN KHUSUS bercap merah terbang dari
    istana; rantai emas; pelat HAK ISTIMEWA + DARI NEGARA."""
    sid = "T03"
    info = kota(n)
    ix, iy, iz = info["istana"]["face"]
    az = -92
    tgt = (ix, 14.0, 9.0)
    camf = (tgt, az, 20, 52.0)
    camera(sid, [(4.4, (ix + 4, 10, 10), -104, 26, 84), (5.4, tgt, az, 22, 58), (6.55, tgt, az, 20, 52.0)], lens=24)
    dc = decree("dc", (ix, iy - 4, G0 + 6.0), 3.0, face(az))
    pop_in(dc, fr(sid, 4.55), 1.0, 9)
    anim(dc, "location", fr(sid, 4.55), fr(sid, 6.3), (ix, iy - 4, G0 + 6.0), (ix - 7.5, 6.0, G0 + 4.5), "inout")
    p0 = cp(gold, "p0", "HAK ISTIMEWA", camf, 0, .58, .07)
    stamp_in(p0, fr(sid, 4.86), 1.0, 6)
    p1 = cp(navy, "p1", "DARI NEGARA", camf, .25, .36, .05)
    pop_in(p1, fr(sid, 5.72), 1.0, 6)
    A_["IS"] = (info["istana"]["text"], (0, 0, 0))


def t04(n, A_):
    """Jadi, apa bisnis memang harus dekat kekuasaan biar bisa jadi raksasa?: panggung — gerobak kecil (kiri) dan
    istana mini (kanan) di cakram; rantai emas menyambung; dari cakram istana tumbuh pabrik raksasa; pelat BISNIS +
    DEKAT KEKUASAAN + = RAKSASA? + tanda tanya merah."""
    sid = "T04"
    stage("power")
    ped("pdL", 1.1, "tp_wheat", (-2.1, .3, 0))
    ped("pdR", 1.45, "hd_navy", (1.7, .5, 0))
    g = WT.gerobak("cart", (-2.1, .3, .45), .35, seed=2)
    g["root"].scale = (.8, .8, .8)
    pop_in(g["root"], fr(sid, 6.7), .8, 8)
    ist = mini_istana("ist", (1.2, .3, .45), .9)
    pop_in(ist, fr(sid, 8.4), 1.0, 8)
    ml = WT.new_mill("ml", (2.35, .9, .45), "ml_band5", .17)
    grow(ml, fr(sid, 10.2), fr(sid, 10.2) + 14, 1.0)
    ch = chain("ch", (-1.4, .2, 1.4), (.35, .2, 1.4), 6, .32)
    for k, c in enumerate(ch):
        pop_in(c, fr(sid, 8.7 + .05 * k), 1.0, 5)
    p0 = wheat("p0", "BISNIS", (-1.6, -1.1, 4.75), .48)
    pop_in(p0, fr(sid, 7.45), 1.0, 6)
    p1 = navy("p1", "DEKAT KEKUASAAN", (.5, -1.2, 5.75), .44)
    stamp_in(p1, fr(sid, 8.4), 1.0, 6)
    p2 = gold("p2", "= RAKSASA?", (.9, -1.35, 3.85), .58)
    stamp_in(p2, fr(sid, 10.34), 1.0, 6)
    st_cam(sid, 6.55, 11.15, 2.5, 12.6, (-84, -96))
    A_["ML"] = (ml, (0, 0, 2.0))


# ================================================================== KEJUTAN 1
def t05(n, A_):
    """Sejak tahun 72 gandum cuma boleh diimpor lewat Bulog: laut — garis pelampung impor dengan SATU gerbang BULOG;
    kapal-kapal lain menunggu (silang merah); satu kapal gandum lewat gerbang menuju dermaga; pelat 1972 +
    IMPOR GANDUM + HANYA LEWAT BULOG."""
    sid = "T05"
    info = kota(n)
    gx, gy, gz = info["buoy"]["gate"]
    az = -118
    tgt = (gx - 8, gy - 2, 8.0)
    camf = (tgt, az, 20, 92.0)
    camera(sid, [(11.15, (gx - 20, gy, 4), -128, 30, 150), (12.4, tgt, az, 22, 100), (13.7, tgt, az, 20, 92.0)],
           lens=24)
    sh = I.bulk_ship("mv", (gx - 46, gy, -.9), 56.0, 11.0, 0.0, True)
    sh.scale = (.55, .55, .55)
    anim(sh, "location", 1, n_all(n), (gx - 46, gy, -.9), (gx + 10, gy, -.9), "linear")
    for k, s in enumerate(info["ships_wait"][:3]):
        x = V.xmark(f"x{k}", (s.location.x, s.location.y, 12.0), 7.0, "x_red", 1.4)
        x.rotation_euler.z = face(az)
        stamp_in(x, fr(sid, 12.4 + .12 * k), 7.0, 5)
    p0 = cp(gold, "p0", "1972", camf, -.2, .62, .09)
    stamp_in(p0, fr(sid, 11.6), 1.0, 6)
    p1 = cp(wheat, "p1", "IMPOR GANDUM", camf, .15, .42, .05)
    pop_in(p1, fr(sid, 12.27), 1.0, 6)
    p2 = cp(red, "p2", "HANYA LEWAT BULOG", camf, 0, .24, .05)
    stamp_in(p2, fr(sid, 13.12), 1.0, 6)
    A_["GATE"] = (info["buoy"]["texts"][0], (0, 0, 2))


def t06(n, A_):
    """lalu digiling oleh Bogasari milik Liem Sioe Liong, sahabat lama Pak Harto: pelabuhan — kapal dibongkar, uap
    mengepul dari PABRIK TEPUNG berpapan BOGASARI; pelat nama (teks saja, tanpa wajah): BOGASARI, LIEM SIOE LIONG,
    rantai emas, SAHABAT LAMA PAK HARTO."""
    sid = "T06"
    info = kota(n)
    fx, fy, fz = info["port"]["mill_face"]
    az = -104
    tgt = (fx - 8, fy - 6, 26.0)
    camf = (tgt, az, 10, 66.0)
    camera(sid, [(13.7, (205, -112, 16), -118, 24, 110), (15.2, tgt, az, 12, 72), (17.85, tgt, az, 10, 66.0)],
           lens=24)
    I.steam_puffs("stm", (I.MILL_C[0] - 4, I.MILL_C[1], G0 + 36), n_all(n), 3.0, 5, 3)
    I.steam_puffs("stm2", (I.MILL_C[0] + 4, I.MILL_C[1] + 4, G0 + 36), n_all(n), 2.6, 5, 7)
    p0 = cp(wheat, "p0", "BOGASARI", camf, -.25, .66, .065)
    stamp_in(p0, fr(sid, 14.52), 1.0, 6)
    p1 = cp(navy, "p1", "LIEM SIOE LIONG", camf, .1, .44, .055)
    pop_in(p1, fr(sid, 15.36), 1.0, 6)
    p2 = cp(gold, "p2", "SAHABAT LAMA", camf, -.15, .22, .05)
    pop_in(p2, fr(sid, 16.8), 1.0, 6)
    p3 = cp(mar, "p3", "PAK HARTO", camf, .3, .03, .055)
    stamp_in(p3, fr(sid, 17.2), 1.0, 6)
    a, _ = cam_pt(camf, -.05, .34, .3)
    b, _ = cam_pt(camf, -.05, .12, .3)
    for k, c in enumerate(chain("ch", tuple(a), tuple(b), 4, 1.3)):
        pop_in(c, fr(sid, 16.6 + .05 * k), 1.0, 5)
    A_["MILL"] = (info["port"]["mill_sign"], (0, 0, 0))


def t07(n, A_):
    """Makanya, di tahun 94: konvoi truk karung tepung keluar pabrik memenuhi boulevard; kamera naik menyapu kota;
    pelat MAKANYA + 1994 menghentak."""
    sid = "T07"
    info = kota(n)
    b0, b1 = Q.BLV[1]
    for k in range(12):
        tr = A.tronton(f"cv{k}", "box", livery=False)
        tr.scale = (.62, .62, .62)
        tr.rotation_euler.z = math.pi
        x0 = 150 + k * 13
        anim(tr, "location", 1, n_all(n), (x0, b1 - 2.0, G0), (x0 - 85, b1 - 2.0, G0), "linear")
    az = -112
    tgt = (110, -60, 6)
    camf = (tgt, az, 26, 120.0)
    camera(sid, [(17.85, (150, -62, 4), -124, 16, 60), (19.0, tgt, az, 24, 105), (20.25, tgt, az, 26, 120.0)],
           lens=24)
    p0 = cp(navy, "p0", "MAKANYA", camf, -.2, .6, .05)
    pop_in(p0, fr(sid, 17.95), 1.0, 6)
    p1 = cp(gold, "p1", "1994", camf, .05, .36, .1)
    stamp_in(p1, fr(sid, 19.12), 1.0, 6)
    A_["P1"] = (p1, (0, 0, 0))


def t08(n, A_):
    """90% tepung di negeri ini datang dari satu perusahaan itu: donat presisi 90,08% emas vs 9,92% abu-abu (sapuan
    irisan); pelat 90% di tengah; karung tepung; pelat PANGSA TEPUNG 1994 + 1 PERUSAHAAN."""
    sid = "T08"
    stage("wheat")
    a90 = 360 * .9008
    donut("dn", (0, .6, 3.0), [(0, a90, "ch_gold"), (a90, 360, "ch_grey")], 1.2, 2.25, .5, sid, 20.36, .011)
    p0 = gold("p0", "90%", (0, -.1, 2.42), .78)
    stamp_in(p0, fr(sid, 20.36), 1.0, 6)
    p1 = navy("p1", "PANGSA TEPUNG 1994", (0, -1.2, 5.8), .36)
    pop_in(p1, fr(sid, 20.3), 1.0, 6)
    p2 = mar("p2", "1 PERUSAHAAN", (.0, -1.3, .75), .48)
    stamp_in(p2, fr(sid, 23.0), 1.0, 6)
    p3 = crm("p3", "LAINNYA 10%", (1.55, -.9, 4.65), .26)
    pop_in(p3, fr(sid, 21.6), 1.0, 6)
    sk = card("sk", "sack_tpg", 1.9, (-2.45, .3, .3), .2, .95, sid, 21.24)
    camera(sid, [(20.25, (0, 0, 2.8), -86, 7, 12.8), (22.0, (0, 0, 2.8), -90, 7, 12.2),
                 (23.8, (0, 0, 2.8), -94, 7, 12.4)], lens=24)
    A_["DN"] = (p0, (0, 0, 0))


# ================================================================== KEJUTAN 2
def t09(n, A_):
    """Cengkeh di rokok kretek yang diisap bapak-bapak di pos ronda juga begitu: POS RONDA kampung (bapak-bapak
    bersarung & berpeci, asap mengepul); kuncup CENGKEH raksasa dan batang KRETEK raksasa muncul; pelat CENGKEH +
    ROKOK KRETEK + JUGA BEGITU."""
    sid = "T09"
    info = kota(n)
    px, py, pz = info["pos"]["front"]
    az = -160
    tgt = (px + 1.0, py, 2.4)
    camf = (tgt, az, 14, 17.0)
    camera(sid, [(23.8, (px, py, 3.0), -152, 18, 24), (25.6, tgt, az, 15, 19), (27.45, tgt, az, 14, 17.0)], lens=24)
    cb = clove_bud("cb", (px - 3.2, py - 4.2, G0), 1.6, (0, -.25, 0))
    slam(cb, fr(sid, 23.9), G0 + 14, G0, 6, 1.0)
    kr = kretek_stick("kr", (px - 3.0, py + 4.0, G0 + 1.2), 1.0, (0, math.radians(68), face(az) - math.pi / 2))
    pop_in(kr, fr(sid, 24.86), 1.0, 8)
    WT.smoke_puffs("ksm", (px - 3.0 + 2.9, py + 4.0, G0 + 2.6), n_all(n), 5, 9, 1.0)
    p0 = cp(mar, "p0", "CENGKEH", camf, -.25, .62, .085)
    stamp_in(p0, fr(sid, 23.88), 1.0, 6)
    p1 = cp(crm, "p1", "ROKOK KRETEK", camf, .15, .42, .065)
    pop_in(p1, fr(sid, 24.85), 1.0, 6)
    p2 = cp(red, "p2", "JUGA BEGITU", camf, 0, .22, .07)
    stamp_in(p2, fr(sid, 26.82), 1.0, 6)
    A_["POS"] = (anchor("pos_a", (px, py, G0 + 2)), (0, 0, 0))


def t10(n, A_):
    """karena tataniaganya dipegang BPPC yang dipimpin putra bungsu presiden: utara — terasering kebun cengkeh,
    petani bercaping meratakan cengkeh di terpal biru; gerbang palang kompleks BPPC menutup; karung cengkeh masuk;
    pelat TATA NIAGA + BPPC + DIPIMPIN PUTRA BUNGSU PRESIDEN."""
    sid = "T10"
    info = kota(n)
    bx, by, bz = info["bppc"]["face"]
    gx, gy, gz = info["bppc"]["gate"]
    az = -98
    tgt = (bx + 6, by + 4, 7.0)
    camf = (tgt, az, 26, 64.0)
    camera(sid, [(27.45, (bx - 30, by + 6, 5), -76, 32, 90), (29.0, tgt, az, 28, 72), (31.65, tgt, az, 26, 64.0)],
           lens=24)
    rnd = random.Random(4)
    for k in range(10):                                     # karung cengkeh dari terpal ke gudang BPPC
        x0, y0 = bx - 36 + k * 3.0, 116.0
        sk = W.MB(f"cs{k}")
        L.rbox(sk, -.5, -.4, 0, .5, .4, 1.2, "q_brown2", c=.15)
        so = sk.build((x0, y0, G0))
        f0 = fr(sid, 27.6 + .12 * k)
        anim(so, "location", f0, f0 + 40, (x0, y0, G0), (bx - 6 + rnd.uniform(-3, 3), by - 5.5, G0), "inout")
        pop_in(so, f0, 1.0, 5)
    bar = W.MB("palang")
    bar.box(0, -.15, -.12, 7.2, .15, .12, "gate_r")
    bo = bar.build((gx - 4.0, gy - .05, G0 + 1.25))
    anim(bo, "rotation_euler", fr(sid, 28.9), fr(sid, 29.4), (0, -1.3, 0), (0, 0, 0), "out")
    p0 = cp(crm, "p0", "TATA NIAGA", camf, -.25, .68, .05)
    pop_in(p0, fr(sid, 27.85), 1.0, 6)
    vanish(p0, fr(sid, 28.75), 4)
    p1 = cp(mar, "p1", "BPPC", camf, .1, .48, .1)
    stamp_in(p1, fr(sid, 28.93), 1.0, 6)
    p2 = cp(navy, "p2", "DIPIMPIN", camf, -.2, .26, .045)
    pop_in(p2, fr(sid, 29.85), 1.0, 6)
    p3 = cp(gold, "p3", "PUTRA BUNGSU PRESIDEN", camf, .05, .08, .05)
    stamp_in(p3, fr(sid, 30.3), 1.0, 6)
    A_["BPPC"] = (info["bppc"]["text"], (0, 0, 0))


def t11(n, A_):
    """Harga dasarnya 8.000 sekilo, tapi petani cuma kebagian 5.000: dua bar PRESISI (8 : 5) di atas garis grid
    per Rp1.000; selisih Rp3.000 menyala merah di atas bar petani; petani bercaping + karung cengkeh."""
    sid = "T11"
    stage("clove")
    grid = [1, 2, 3, 4, 5, 6, 7, 8]
    bs = bars_chart("b", [(8, "ch_c3", 32.47), (5, "ch_c2", 35.25)], (-.55, .3, .45), .5, 1.55, 2.7, grid, sid)
    gap = SI.bar("gap", (bs[1][1], .3, bs[1][2]), 1.5, "hd_red", 1.55)
    pop_in(gap, fr(sid, 35.5), 1.0, 7)
    pulse(gap, fr(sid, 35.5) + 7, n_all(n), .05, 18)
    p0 = gold("p0", "Rp8.000/kg", (bs[0][1], -.75, bs[0][2] - .95), .42)
    stamp_in(p0, fr(sid, 32.5), 1.0, 6)
    p1 = green("p1", "Rp5.000", (bs[1][1], -.75, bs[1][2] - .95), .42)
    stamp_in(p1, fr(sid, 35.27), 1.0, 6)
    p2 = red("p2", "-Rp3.000", (bs[1][1] + .35, -.6, bs[1][2] + 1.3), .32)
    stamp_in(p2, fr(sid, 35.6), 1.0, 6)
    l0 = crm("l0", "HARGA DASAR", (bs[0][1], -1.5, .3), .28)
    pop_in(l0, fr(sid, 31.8), 1.0, 6)
    l1 = crm("l1", "BAGIAN PETANI", (bs[1][1], -1.5, .3), .28)
    pop_in(l1, fr(sid, 34.12), 1.0, 6)
    f = L.character("fm", dict(skin="skin3", top="c_olive", sleeve="c_olive", bottom="c_grey", shoe="shoe_dk",
                               hair="short", hair_col="hair_blk", acc=()), (2.75, .2, .45), -.3, s=1.05)
    WT.accessory(f, "caping")
    L.pose(f, "shrug")
    pop_in(f["body"], fr(sid, 34.1), 1.05, 7)
    cb = clove_bud("cb", (-2.8, .4, .45), .55, (0, .2, 0))
    pop_in(cb, fr(sid, 31.75), 1.0, 7)
    st_cam(sid, 31.65, 36.05, 2.3, 12.6, (-94, -86))
    A_["B1"] = (bs[1][0], (0, 0, 0))


def t12(n, A_):
    """Riset ekonomi bahkan menemukan, setiap ada kabar Pak Harto sakit: gedung BURSA EFEK dengan papan LED (indeks
    merah turun, ilustrasi); orang-orang di plaza menatap HP; pelat RISET EKONOMI + KABAR: PAK HARTO SAKIT."""
    sid = "T12"
    info = kota(n)
    fx, fy, fz = info["bursa"]["face"]
    az = -92
    tgt = (fx, fy - 2, 9.0)
    camf = (tgt, az, 6, 46.0)
    camera(sid, [(36.05, (fx - 6, fy - 4, 8), -104, 14, 72), (37.6, tgt, az, 8, 52), (39.2, tgt, az, 6, 46.0)],
           lens=24)
    rnd = random.Random(3)
    for k in range(8):                                     # penonton di plaza, menatap HP / papan
        p = L.character(f"vw{k}", WT.BUYERS[k % len(WT.BUYERS)], (fx - 9 + k * 2.4 + rnd.uniform(-.4, .4),
                                                              fy - 7 - rnd.uniform(0, 3), G0 + .1),
                        math.pi / 2 + rnd.uniform(-.4, .4), hold="phone" if k % 2 else None)
        if k % 3 == 0:
            L.pose(p, "think")
    p0 = cp(navy, "p0", "RISET EKONOMI", camf, -.2, .8, .045)
    pop_in(p0, fr(sid, 36.15), 1.0, 6)
    vanish(p0, fr(sid, 37.3), 4)
    p1 = cp(crm, "p1", "SETIAP ADA KABAR", camf, .1, .8, .045)
    pop_in(p1, fr(sid, 37.43), 1.0, 6)
    p2 = cp(red, "p2", "PAK HARTO SAKIT", camf, 0, .62, .055)
    stamp_in(p2, fr(sid, 38.42), 1.0, 6)
    A_["LED"] = (info["bursa"]["led"], (0, 0, 0))


def t13(n, A_):
    """saham perusahaan yang dekat dengan beliau jatuh lebih dalam dibanding yang lain: grafik batang MENGGANTUNG dari
    garis nol: DEKAT BELIAU jatuh dalam (merah), LAINNYA dangkal (abu-abu); panah turun; pelat JATUH LEBIH DALAM;
    label ILUSTRASI (arah temuan, bukan angka riset)."""
    sid = "T13"
    stage("power")
    z0 = 4.6
    ax = W.MB("ax")
    ax.box(-3.0, .1, z0 - .05, 3.0, .7, z0 + .05, "hd_white")
    for k in range(1, 5):
        ax.box(-3.0, .66, z0 - k * .8 - .02, 3.0, .7, z0 - k * .8 + .02, "ch_grid")
    V.glow(ax.build(), {"hd_white": .4})
    for k, (x, dep, key_, t) in enumerate(((-1.35, 3.2, "hd_red", 40.72), (1.45, 1.1, "ch_grey", 41.55))):
        b = W.MB(f"hb{k}")
        L.rbox(b, -.75, -.4, -dep, .75, .4, 0, key_, c=.08)
        bo = b.build((x, .4, z0 - .05))
        V.glow(bo, {key_: .25})
        key(bo, "scale", 1, (1, 1, .001))
        key(bo, "scale", fr(sid, t), (1, 1, .001))
        anim(bo, "scale", fr(sid, t), fr(sid, t) + 14, (1, 1, .001), (1, 1, 1), "out")
        ar = W.MB(f"ar{k}")
        ar.prism_y([(-.45, .0), (.45, .0), (0, -.55)], -.12, .12, key_)
        ar.box(-.16, -.12, 0, .16, .12, .7, key_)
        ao = ar.build((x, -.1, z0 - dep - .9))
        V.glow(ao, {key_: .4})
        pop_in(ao, fr(sid, t) + 12, 1.0, 6)
        bob(ao, fr(sid, t) + 18, n_all(n), .12, 20)
    l0 = red("l0", "DEKAT BELIAU", (-1.35, -.5, z0 + .3), .3)
    pop_in(l0, fr(sid, 39.3), 1.0, 6)
    l1 = crm("l1", "LAINNYA", (1.45, -.5, z0 + .3), .3)
    pop_in(l1, fr(sid, 41.55), 1.0, 6)
    p0 = gold("p0", "JATUH LEBIH DALAM", (0, -1.25, 5.95), .42)
    stamp_in(p0, fr(sid, 41.05), 1.0, 6)
    il = crm("il", "ILUSTRASI", (2.3, -.9, .55), .2)
    pop_in(il, fr(sid, 39.4), 1.0, 6)
    st_cam(sid, 39.20, 42.45, 2.9, 12.8, (-86, -94))
    A_["AX"] = (bpy.data.objects["hb0"], (0, 0, -1.5))


def t14(n, A_):
    """Tapi di tahun 98 kekuasaan berganti: istana; cahaya siang bergeser ke senja jingga; kerumunan berkumpul di
    depan gerbang; bendera; pelat 1998 + KEKUASAAN BERGANTI."""
    sid = "T14"
    info = kota(n)
    gx, gy, gz = info["istana"]["gate"]
    az = -96
    tgt = (gx, gy + 6, 9.0)
    camf = (tgt, az, 16, 62.0)
    camera(sid, [(42.45, (gx + 10, gy + 2, 8), -112, 22, 92), (43.6, tgt, az, 18, 70), (44.8, tgt, az, 16, 62.0)],
           lens=24)
    sun_shift(fr(sid, 43.4), fr(sid, 44.6))
    rnd = random.Random(9)
    for k in range(22):
        side = -1 if k % 2 else 1
        x0 = gx + side * rnd.uniform(16, 30)
        y0 = gy - rnd.uniform(2.5, 8)
        p = L.character(f"cr{k}", WT.BUYERS[k % len(WT.BUYERS)], (x0, y0, G0 + .1), 0.0)
        L.walk_to(p, [(x0, y0), (gx + side * rnd.uniform(1.5, 9), gy - rnd.uniform(1.5, 6))], 1 + rnd.randrange(10),
                  speed=rnd.uniform(1.8, 2.6))
        if k % 4 == 0:
            L.pose(p, "cheer")
    p0 = cp(gold, "p0", "1998", camf, -.15, .62, .1)
    stamp_in(p0, fr(sid, 43.02), 1.0, 6)
    p1 = cp(red, "p1", "KEKUASAAN BERGANTI", camf, .05, .38, .055)
    stamp_in(p1, fr(sid, 44.18), 1.0, 6)
    A_["IS"] = (info["istana"]["text"], (0, 0, 0))


def t15(n, A_):
    """dan Salim harus melepas lebih dari 100 bisnis untuk menutup utang 53 triliun, termasuk BCA: kota menara —
    100+ penanda merah bermunculan di atas gedung-gedung (ilustrasi sebaran); kamera naik ke menara berpapan BCA;
    pelat SALIM + LEPAS 100+ BISNIS + UTANG Rp53 T + TERMASUK BCA."""
    sid = "T15"
    info = kota(n)
    bk = info["bank"]
    tx, ty, tz = bk["top"]
    rnd = random.Random(15)
    tw = sorted(info["towers"], key=lambda q: (q[0] - 20) ** 2 + (q[1] - 40) ** 2)[:104]
    az = -96
    for k, (x, y, h) in enumerate(sorted(tw, key=lambda q: q[0])):
        p = pin(f"tg{k}", (x, y, G0 + h + 1.0), 3.4)
        p.rotation_euler.z = face(az)
        pop_in(p, fr(sid, 45.75 + .0105 * k), 1.0, 5)
    camw = ((40, 30, 20), az, 34, 230.0)
    camb = ((tx, ty - 8, tz - 8), az, 14, 70.0)
    camera(sid, [(44.8, (20, 20, 10), -104, 30, 170), (46.0, (40, 30, 20), az, 34, 222), (48.9, camw[0], az, 34, 230),
                 (49.6, camb[0], az, 16, 80), (50.2, camb[0], az, 14, 70.0)], lens=24)
    p0 = cp(mar, "p0", "SALIM", camw, -.3, .7, .05)
    stamp_in(p0, fr(sid, 45.18), 1.0, 6)
    p1 = cp(red, "p1", "LEPAS 100+ BISNIS", camw, 0, .5, .055)
    stamp_in(p1, fr(sid, 46.55), 1.0, 6)
    p2 = cp(gold, "p2", "UTANG Rp53 T", camw, .1, .3, .06)
    stamp_in(p2, fr(sid, 48.22), 1.0, 6)
    for o in (p0, p1, p2):
        vanish(o, fr(sid, 48.95), 5)
    p3 = cp(navy, "p3", "TERMASUK BCA", camb, 0, -.5, .06)
    stamp_in(p3, fr(sid, 49.6), 1.0, 6)
    rg = W.MB("bca_ring")
    for (x0, y0, x1, y1) in ((-8.2, -8.2, 8.2, -7.6), (-8.2, 7.6, 8.2, 8.2), (-8.2, -8.2, -7.6, 8.2),
                             (7.6, -8.2, 8.2, 8.2)):
        rg.box(x0, y0, 0, x1, y1, .6, "tag_r")
    ro = rg.build((tx, ty, G0 + bk["h"] + .2))
    V.glow(ro, {"tag_r": 1.2})
    pop_in(ro, fr(sid, 49.62), 1.0, 6)
    pulse(ro, fr(sid, 49.62) + 6, n_all(n), .05, 14)
    A_["BCA"] = (bk["texts"][0], (0, 0, 0))


# ================================================================== PELAJARAN
def t16(n, A_):
    """Pabrik tepungnya tetap jalan karena tukang gorengan tetap butuh tepung, siapa pun presidennya: pabrik
    mengepul + truk tepung keluar; kamera terbang melintasi kota ke pangkalan gorengan yang ramai; pelat TETAP JALAN,
    TUKANG GORENGAN, TETAP BUTUH TEPUNG, SIAPA PUN PRESIDENNYA."""
    sid = "T16"
    info = kota(n)
    fx, fy, fz = info["port"]["mill_face"]
    cx = info["hero"]["cx"]
    I.steam_puffs("stm", (I.MILL_C[0] - 4, I.MILL_C[1], G0 + 36), n_all(n), 3.0, 5, 3)
    azm, azh = -100, -104
    camm = ((fx, fy - 6, 24), azm, 12, 70.0)
    tgt = (cx + .5, -25.6, 2.6)
    camh = (tgt, azh, 13, 21.0)
    camera(sid, [(50.2, camm[0], azm, 14, 78), (51.0, camm[0], azm, 12, 70), (52.0, (80, -50, 8), -102, 42, 300),
                 (52.7, (cx + 6, -28, 4), -102, 34, 70), (53.3, tgt, azh, 18, 26), (54.15, tgt, azh, 13, 21.0)],
           lens=24)
    p0 = cp(green, "p0", "TETAP JALAN", camm, 0, .55, .06)
    stamp_in(p0, fr(sid, 50.78), 1.0, 6)
    p1 = cp(wheat, "p1", "TUKANG GORENGAN", camh, -.1, .66, .055)
    pop_in(p1, fr(sid, 52.6), 1.0, 6)
    p2 = cp(gold, "p2", "TETAP BUTUH TEPUNG", camh, .05, .46, .06)
    stamp_in(p2, fr(sid, 52.85), 1.0, 6)
    p3 = cp(navy, "p3", "SIAPA PUN PRESIDENNYA", camh, 0, .26, .05)
    pop_in(p3, fr(sid, 53.4), 1.0, 6)
    WT.cart_stall("xc", (cx - 9.0, -24.6, G0 + .1), .1, 21, n_all(n), 2, 1)
    A_["CART"] = (info["corner"]["carts"][0]["root"], (0, 0, 1.6))


def t17(n, A_):
    """Bedanya, setelah pabrik lain boleh masuk: lahan industri timur — lima PABRIK TEPUNG LAIN (pita warna berbeda)
    tumbuh dari tanah berurutan; truk masing-masing; pelat BEDANYA + PABRIK LAIN MASUK."""
    sid = "T17"
    info = kota(n)
    az = -104
    tgt = (210, 42, 9)
    camf = (tgt, az, 26, 112.0)
    camera(sid, [(54.15, (205, 40, 6), -112, 30, 130), (55.2, tgt, az, 27, 118), (56.15, tgt, az, 26, 112.0)],
           lens=24)
    for k, (x, y) in enumerate(WT.MILL_SPOTS):
        m = WT.new_mill(f"nm{k}", (x, y, G0), ("ml_band1", "ml_band2", "ml_band3", "ml_band4", "ml_band5")[k], .95)
        f0 = fr(sid, 55.15 + .14 * k)
        key(m, "scale", 1, (.95, .95, .001))
        key(m, "scale", f0, (.95, .95, .001))
        anim(m, "scale", f0, f0 + 9, (.95, .95, .001), (1.0, 1.0, 1.08), "out")
        anim(m, "scale", f0 + 9, f0 + 14, (1.0, 1.0, 1.08), (.95, .95, .95), "inout")
    p0 = cp(navy, "p0", "BEDANYA", camf, -.2, .66, .05)
    pop_in(p0, fr(sid, 54.27), 1.0, 6)
    p1 = cp(green, "p1", "PABRIK LAIN MASUK", camf, .05, .44, .06)
    stamp_in(p1, fr(sid, 55.16), 1.0, 6)
    A_["NM"] = (bpy.data.objects["nm2"], (0, 0, 8))


def t18(n, A_):
    """pangsanya turun jadi 57%: donat dari 90% menyusut ke 57% (irisan emas di atas 205 derajat lenyap, diganti
    warna pesaing); pelat 57% menghentak; pelat lama 90% (1994) dicoret; label 2008."""
    sid = "T18"
    stage("wheat")
    a57, a90 = 360 * .57, 360 * .9008
    sl = donut("dn", (0, .6, 3.0), [(0, a90, "ch_gold"), (a90, 360, "ch_grey")], 1.2, 2.25, .5)
    rnd = random.Random(2)
    comp = ("ch_c1", "ch_c2", "ch_c3", "ch_c4", "ch_c5")
    k_ = 0
    for (ob, a, b, key_) in sl:
        if b > a57 + 1e-6:
            f0 = fr(sid, 56.58 + .012 * k_)
            vanish(ob, f0, 4)
            nob = ring_sector(f"dc{k_}", 1.2, 2.25, a, b, comp[min(4, int((a - a57) / ((360 - a57) / 5)))], .5,
                              loc=(0, .6, 3.0))
            pop_in(nob, f0 + 3, 1.0, 5)
            k_ += 1
    p0 = gold("p0", "57%", (0, -.1, 2.42), .78)
    stamp_in(p0, fr(sid, 57.07), 1.0, 6)
    p9 = crm("p9", "DARI 90%", (-1.2, -1.0, 5.4), .34)
    pop_in(p9, fr(sid, 56.2), 1.0, 6)
    p1 = red("p1", "TURUN", (1.5, -1.1, 5.4), .44)
    stamp_in(p1, fr(sid, 56.6), 1.0, 6)
    p2 = navy("p2", "2008", (1.75, -1.0, .8), .36)
    pop_in(p2, fr(sid, 57.1), 1.0, 6)
    camera(sid, [(56.15, (0, 0, 2.8), -92, 7, 12.6), (58.15, (0, 0, 2.8), -87, 7, 12.0)], lens=24)
    A_["DN"] = (p0, (0, 0, 0))


def t19(n, A_):
    """Artinya, koneksi memang bikin cepat besar: rantai emas dari istana mini ke pabrik yang melesat tumbuh (garis
    kecepatan); pelat ARTINYA + KONEKSI + = CEPAT BESAR."""
    sid = "T19"
    stage("power")
    ped("pdL", 1.0, "hd_navy", (-2.1, .4, 0))
    ped("pdR", 1.35, "tp_wheat", (1.75, .4, 0))
    ist = mini_istana("ist", (-2.1, .4, .45), .62)
    pop_in(ist, fr(sid, 58.3), 1.0, 7)
    ml = WT.new_mill("ml", (1.75, .1, .45), "ml_band1", .2)
    f0 = fr(sid, 59.6)
    key(ml, "scale", 1, (1, 1, .001))
    key(ml, "scale", f0, (1, 1, .001))
    anim(ml, "scale", f0, f0 + 6, (1, 1, .001), (1, 1, 1.25), "out")
    anim(ml, "scale", f0 + 6, f0 + 11, (1, 1, 1.25), (1, 1, 1), "inout")
    for k in range(6):
        sp = W.MB(f"sp{k}")
        sp.box(-.03, -.03, 0, .03, .03, 1.4, "hd_white")
        so = sp.build((1.75 + (k - 2.5) * .55, -.9, .8 + (k % 3) * .4))
        V.glow(so, {"hd_white": 1.0})
        key(so, "scale", 1, (1, 1, .001))
        key(so, "scale", f0, (1, 1, .001))
        anim(so, "location", f0, f0 + 10, tuple(so.location), (so.location.x, -.9, so.location.z + 3.5), "out")
        anim(so, "scale", f0, f0 + 10, (1, 1, 1), (1, 1, .001), "in")
    for k, c in enumerate(chain("ch", (-1.3, .2, 1.3), (.9, .2, 1.3), 6, .32)):
        pop_in(c, fr(sid, 58.98 + .05 * k), 1.0, 5)
    p0 = navy("p0", "ARTINYA", (-1.4, -1.1, 5.7), .38)
    pop_in(p0, fr(sid, 58.23), 1.0, 6)
    p1 = gold("p1", "KONEKSI", (-.6, -1.2, 4.7), .5)
    stamp_in(p1, fr(sid, 58.99), 1.0, 6)
    p2 = red("p2", "= CEPAT BESAR", (.7, -1.35, 3.7), .5)
    stamp_in(p2, fr(sid, 59.64), 1.0, 6)
    st_cam(sid, 58.15, 60.10, 2.5, 12.6, (-92, -86))
    A_["ML"] = (ml, (0, 0, 2))


def t20(n, A_):
    """tapi yang bikin bertahan itu pelanggan dan angka yang sehat: pangkalan gorengan ramai — pembeli antre dan
    berdatangan, penjual menggoreng; centang hijau melayang; pelat BERTAHAN + PELANGGAN + ANGKA SEHAT."""
    sid = "T20"
    info = kota(n)
    cx = info["hero"]["cx"]
    az = -100
    tgt = (cx - 1.2, -25.2, 2.2)
    camf = (tgt, az, 14, 16.5)
    camera(sid, [(60.1, (cx - 2.0, -25.0, 1.8), -106, 16, 15), (61.6, tgt, az, 15, 17.5), (62.85, tgt, az, 14, 16.5)],
           lens=24)
    rnd = random.Random(20)
    for k in range(6):                                       # pelanggan berdatangan
        x0 = cx - 14 - k * 2.2
        p = L.character(f"cu{k}", WT.BUYERS[(k + 2) % len(WT.BUYERS)], (x0, -26.0 - (k % 2) * .8, G0 + .1), 0.0,
                        hold="phone" if k % 2 else None)
        L.walk_to(p, [(x0, -26.0 - (k % 2) * .8), (cx - 6.2 - k * .9, -25.4 - (k % 2) * .7)], 1 + 6 * k,
                  speed=rnd.uniform(1.4, 1.8))
    for k in range(3):
        ck = Q.check_badge(f"ck{k}", (cx - 4.6 + k * 2.4, -28.0, G0 + 4.4 + (k % 2) * .5), 1.0, "hd_green")
        ck.rotation_euler.z = face(az)
        stamp_in(ck, fr(sid, 61.95 + .12 * k), 1.0, 5)
        bob(ck, fr(sid, 61.95 + .12 * k) + 6, n_all(n), .12, 30)
    p0 = cp(green, "p0", "BERTAHAN", camf, -.2, .74, .065)
    stamp_in(p0, fr(sid, 60.68), 1.0, 6)
    p1 = cp(wheat, "p1", "PELANGGAN", camf, .2, .56, .05)
    pop_in(p1, fr(sid, 61.31), 1.0, 6)
    p2 = cp(gold, "p2", "+ ANGKA SEHAT", camf, 0, .38, .055)
    stamp_in(p2, fr(sid, 61.94), 1.0, 6)
    A_["CART"] = (info["corner"]["carts"][0]["root"], (0, 0, 1.6))


def t21(n, A_):
    """Kamu nggak perlu kenal orang istana: istana; silang merah besar muncul di depannya; pelat NGGAK PERLU +
    KENAL ORANG ISTANA."""
    sid = "T21"
    info = kota(n)
    ix, iy, iz = info["istana"]["face"]
    az = -90
    tgt = (ix, 16, 9.0)
    camf = (tgt, az, 14, 56.0)
    camera(sid, [(62.85, (ix, 16, 9), -98, 18, 70), (64.65, tgt, az, 14, 56.0)], lens=24)
    x = V.xmark("xm", (ix, 10.0, G0 + 9.0), 11.0, "x_red", 1.4)
    x.rotation_euler.z = face(az)
    stamp_in(x, fr(sid, 64.05), 11.0, 6)
    p0 = cp(red, "p0", "NGGAK PERLU", camf, -.15, .62, .06)
    stamp_in(p0, fr(sid, 63.12), 1.0, 6)
    p1 = cp(navy, "p1", "KENAL ORANG ISTANA", camf, .05, .42, .05)
    pop_in(p1, fr(sid, 63.5), 1.0, 6)
    A_["IS"] = (info["istana"]["text"], (0, 0, 0))


def t22(n, A_):
    """cukup mulai dari nyatet tiap rupiah yang masuk dan keluar: BUKU KAS GORENGAN raksasa (angka contoh); pena
    menulis; koin hijau masuk dari kiri, koin merah keluar ke kanan; pelat NYATET TIAP RUPIAH + MASUK + KELUAR."""
    sid = "T22"
    stage("wheat")
    lg = card("lg", "ledger_tpg", 4.4, (-.2, .7, .35), .06, .95, sid, 64.75)
    pen = W.MB("pen")
    pen.cyl(0, 0, 0, 2.2, .09, "tp_wheat", n=10)
    pen.cyl(0, 0, -.35, 0, .02, "ch_base", n=10, r_top=.09)
    po = pen.build((.3, -.3, 1.2))
    po.rotation_euler = (0, -.6, 0)
    pop_in(po, fr(sid, 65.2), 1.0, 7)
    for f in range(fr(sid, 65.4), n_all(n) + 1, 4):
        po.location = (.1 + .6 * math.sin(f * .55), -.3, 1.5 + .3 * math.cos(f * .31))
        po.keyframe_insert("location", frame=f)
    for k in range(6):
        c = WK.coin(f"ci{k}", (-3.2, -.4, 3.0), .5)
        f0 = fr(sid, 66.8 + .07 * k)
        pop_in(c, f0, 1.0, 4)
        anim(c, "location", f0, f0 + 12, (-3.6, -.4, 3.4 - k * .1), (-1.2, -.2, 2.0 - k * .15), "inout")
        c2 = WK.coin(f"co{k}", (1.2, -.4, 2.0), .5)
        f1 = fr(sid, 67.52 + .07 * k)
        pop_in(c2, f1, 1.0, 4)
        anim(c2, "location", f1, f1 + 12, (1.0, -.2, 2.0 - k * .15), (3.6, -.4, 3.2 - k * .1), "inout")
    p0 = wheat("p0", "NYATET TIAP RUPIAH", (0, -1.2, 5.75), .42)
    stamp_in(p0, fr(sid, 65.45), 1.0, 6)
    p1 = green("p1", "MASUK", (-2.0, -1.3, 4.7), .44)
    stamp_in(p1, fr(sid, 66.82), 1.0, 6)
    p2 = red("p2", "KELUAR", (1.9, -1.3, 4.7), .44)
    stamp_in(p2, fr(sid, 67.53), 1.0, 6)
    st_cam(sid, 64.65, 68.05, 2.6, 12.4, (-86, -93))
    A_["LG"] = (lg, (0, 0, 1.8))


def t23(n, A_):
    """Template Finance Business Tracker-nya udah aku siapin di link bio: HP raksasa berisi tracker bergulir; pelat
    TEMPLATE + FINANCE BUSINESS TRACKER + LINK DI BIO."""
    sid = "T23"
    stage("wheat")
    ph = SO.phone("ph", "scr_tracker", 4.4, (-.9, .6, .3), .12, sid, 68.1, n, .55, 68.8)
    p0 = navy("p0", "TEMPLATE", (1.2, -1.1, 5.7), .42)
    pop_in(p0, fr(sid, 68.15), 1.0, 6)
    p1 = wheat("p1", "FINANCE BUSINESS TRACKER", (0, -1.25, 4.75), .38)
    stamp_in(p1, fr(sid, 68.47), 1.0, 6)
    p2 = gold("p2", "LINK DI BIO", (1.1, -1.4, 3.6), .56)
    stamp_in(p2, fr(sid, 70.92), 1.0, 6)
    ar = W.MB("ar")
    ar.prism_y([(-.5, 0), (.5, 0), (0, -.6)], -.12, .12, "hd_gold")
    ar.box(-.18, -.12, 0, .18, .12, .8, "hd_gold")
    ao = ar.build((2.1, -1.3, 2.4))
    pop_in(ao, fr(sid, 71.0), 1.0, 6)
    bob(ao, fr(sid, 71.0) + 6, n_all(n), .15, 16)
    st_cam(sid, 68.05, 71.70, 2.7, 12.6, (-93, -86))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


# ================================================================== CTA
def t24(n, A_):
    """Kamu yang punya usaha, pernah nggak ngerasa kalah sama yang punya orang dalam?: kamera rendah dari gerobak
    gorengan mendongak ke menara-menara kota; pelat PUNYA USAHA? + KALAH + SAMA ORANG DALAM?"""
    sid = "T24"
    info = kota(n)
    cx = info["hero"]["cx"]
    az = -96
    tgt = (cx + .5, -18.0, 9.0)
    camf = (tgt, az, 4, 30.0)
    camera(sid, [(71.7, (cx - .5, -25.0, 2.0), -112, 12, 15), (73.2, (cx, -22, 5.5), -100, 7, 23),
                 (75.75, tgt, az, 4, 30.0)], lens=24)
    p0 = cp(wheat, "p0", "PUNYA USAHA?", camf, -.2, .7, .055)
    pop_in(p0, fr(sid, 72.46), 1.0, 6)
    p1 = cp(red, "p1", "KALAH", camf, .2, .5, .08)
    stamp_in(p1, fr(sid, 73.93), 1.0, 6)
    p2 = cp(navy, "p2", "SAMA ORANG DALAM?", camf, 0, .3, .055)
    stamp_in(p2, fr(sid, 74.9), 1.0, 6)
    A_["CART"] = (info["corner"]["carts"][0]["root"], (0, 0, 1.6))


def t25(n, A_):
    """Cerita di komen, aku baca satu-satu: HP kolom komentar bergulir; gelembung komentar membanjir; pelat CERITA
    DI KOMEN + AKU BACA SATU-SATU."""
    sid = "T25"
    stage("wheat")
    ph = SO.phone("ph", "scr_comments_tpg", 4.4, (0, .6, .3), 0.0, sid, 75.8, n, .6, 76.1)
    rnd = random.Random(4)
    for k in range(14):
        s = rnd.uniform(.26, .42)
        side = -1 if k % 2 else 1
        b = KC.bubble(f"bb{k}", (0, .2, 2.4), s, rot_z=side * -.12)
        f0 = fr(sid, 75.95 + .09 * k)
        key(b, "scale", 1, (.001,) * 3)
        key(b, "scale", f0, (.001,) * 3)
        anim(b, "scale", f0, f0 + 6, (.001,) * 3, (1, 1, 1), "back")
        anim(b, "location", f0, f0 + 9, (0, .2, 2.4), (side * rnd.uniform(1.6, 3.1), rnd.uniform(-.6, .4),
                                                       rnd.uniform(.9, 4.6)), "out")
    p0 = wheat("p0", "CERITA DI KOMEN", (0, -1.2, 5.7), .46)
    stamp_in(p0, fr(sid, 75.85), 1.0, 6)
    p1 = navy("p1", "AKU BACA SATU-SATU", (0, -1.4, 4.7), .4)
    pop_in(p1, fr(sid, 76.52), 1.0, 6)
    st_cam(sid, 75.75, 77.60, 2.6, 12.8, (-86, -92))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


def t26(n, A_):
    """Follow biar nggak ketinggalan, fren: dari gerobak gorengan kamera mundur naik memperlihatkan seluruh kota
    diorama (pelabuhan, pabrik, istana, bursa, bukit cengkeh)."""
    sid = "T26"
    info = kota(n)
    cx = info["hero"]["cx"]
    camera(sid, [(77.6, (cx, -25.0, 2.2), -104, 14, 17), (78.6, (cx + 30, -30, 4), -100, 34, 140),
                 (80.4, (60, -12, 0), -96, 46, 540)], lens=24)
    A_["CART"] = (info["corner"]["carts"][0]["root"], (0, 0, 1.6))


SCENES = {f"T{i:02d}": globals()[f"t{i:02d}"] for i in range(1, 27)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
