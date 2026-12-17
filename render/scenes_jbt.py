"""Adegan "Paket BBQ malam tahun baru" (JBT).
Rumus 3K: KAIL (modal 1,2 juta, malam tahun baru bisa untung 450 rb; salah pasang harga sedikit -> boncos) ->
KONTEKS (keluarga bakar-bakaran di rumah daripada kejebak macet; pedagang jagung di Tasik laku 1 ton sehari;
sosis, bakso, frozen food paling dicari) -> HITUNGAN (1 paket 4-5 orang: 6 jagung, sosis, bakso, 2 kg arang, bumbu,
tusuk & kemasan; HPP Rp120 rb; jual Rp165 rb -> untung Rp45 rb/paket; 10 paket = Rp450 rb semalam) -> KEJUTAN
(harga jagung jelang tahun baru naik hampir 2x; ikut-ikutan jual Rp140 rb + 2 paket tak laku -> omzet Rp1,12 jt <
modal Rp1,2 jt, belum bensin antar) -> PELAJARAN (kunci 2: buka pre-order; harga dari HPP, bukan harga tetangga;
template HPP di link bio) -> CTA (ketik 1/2/3; pilihan terbanyak dihitung di video berikutnya; follow).
Dunia: kota diorama MALAM TAHUN BARU (world_jbt) — perumahan dominan, bakar-bakaran, kembang api; studio malam.

  PSB_TEX=DIR python3 render/scenes_jbt.py -- --scene J01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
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
import world_prk as R  # noqa: E402
import world_vap as V  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_tpg as WT  # noqa: E402
import world_jbt as WJ  # noqa: E402
import scenes_nkh as K  # noqa: E402
import scenes_ojl as SO  # noqa: E402
import scenes_kcf as KC  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in, arc_move  # noqa: E402

TIMELINE = [("J01", 0.00), ("J02", 2.54), ("J03", 5.37), ("J04", 8.15), ("J05", 10.82), ("J06", 13.19),
            ("J07", 14.12), ("J08", 19.54), ("J09", 24.38), ("J10", 26.54), ("J11", 32.51), ("J12", 36.31),
            ("J13", 41.28), ("J14", 45.65), ("J15", 50.42), ("J16", 53.11), ("J17", 56.71), ("J18", 58.46),
            ("J19", 60.90), ("J20", 62.05), ("J21", 64.86), ("J22", 68.06), ("J23", 71.03), ("J24", 77.83),
            ("J25", 80.92)]
END_T = 82.4
CITY = {"J01", "J02", "J03", "J04", "J05", "J06", "J07", "J08", "J15", "J18", "J25"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
G0 = WJ.G0
ROW_N = Q.ROW_N
pulse, vanish, spin, face, slam = SG.pulse, SG.vanish, SG.spin, SG.face, SG.slam
ped, card, grow = SI.ped, SI.card, SI.grow
stamp_in, bob, drop, pin = KC.stamp_in, KC.bob, KC.drop, KC.pin
CLAMP = KC.CLAMP
cam_pt, anchor = ST.cam_pt, ST.anchor
LOCKED = []                                       # pelat kota yang dikunci ke kamera (tetap di layar saat kamera bergerak)


def cp(fn, name, body, cam, u, v, sr=.05, fwd=.3):
    ob = ST.cp(fn, name, body, cam, u, v, sr, fwd)
    LOCKED.append((ob, cam))
    return ob


def _cam_matrix(cam):
    from mathutils import Matrix, Vector
    from scenes import orbit
    tgt, az, el, dist = cam
    c = Vector(orbit(tgt, az, el, dist))
    f = (Vector(tgt) - c).normalized()
    r = f.cross(Vector((0, 0, 1))).normalized()
    up = r.cross(f)
    m = Matrix.Identity(4)
    for i in range(3):
        m[i][0], m[i][1], m[i][2], m[i][3] = r[i], up[i], -f[i], c[i]
    return m


def _lock_plates(sid):
    cam = bpy.context.scene.camera
    if sid in CITY and cam is not None:
        for ob, camf in LOCKED:
            ob.parent = cam
            ob.matrix_parent_inverse = _cam_matrix(camf).inverted()
    LOCKED.clear()
sb, gold, red, green, navy, crm, wheat = KC.sb, KC.gold, KC.red, KC.green, KC.navy, ST.crm, ST.wheat

lp.PAL.update({"jb_hpp": "#C9563A", "jb_untung": "#2E9B57", "jb_grey": "#8A8F98", "jb_fuel": "#D8342A",
               "jb_key": "#E3B04A", "jb_pod1": "#E3B04A", "jb_pod2": "#C9563A", "jb_pod3": "#3E6FC4",
               "jb_steam": "#F4F2EE", "jb_seg1": "#F2C230", "jb_seg2": "#C2452E", "jb_seg3": "#9C7A5E",
               "jb_seg4": "#3A3A3E", "jb_seg5": "#E07A2E", "jb_seg6": "#B9AE9C"})
SI.DARK.update({"jb_untung": "hd_green"})


def dgreen(name, body, loc, size=.5, rot_z=0.0):
    return sb(name, body, loc, size, "jb_untung", rot_z, "hd_white", em=.18, txt_em=.3)


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


INFO = {}


def kota(n, people=True, fw=True):
    CLAMP[0] = None
    INFO.clear()
    INFO.update(WJ.city_jbt(n_all(n), people=people, fw=fw))
    return INFO


def stage(theme="night", c=(0, 0, 2.4), s=1.5, lim=2.15, fw=True, n=120):
    CLAMP[0] = lim
    out = WJ.studio(c, s, theme=theme)
    if fw:                                               # kembang api kecil di langit belakang panggung
        spots = [(-9, 16, 16), (8, 17, 19), (0, 18, 24), (-14, 18, 22), (14, 16, 14)]
        WJ.fireworks(n_all(n), spots, seed=5, r=2.6)
    WJ.bloom(.45, .45, 1.2)
    return out


def st_cam(sid, t0, t1, z=2.4, d=12.6, sweep=(-84, -96), el=7):
    KC.st_cam(sid, t0, t1, z, d, sweep, el)


# ------------------------------------------------------------------ properti
def tag3d(name, body, loc, s=1.0, key_="jb_tag", txt="hd_ink", rot_z=0.0, em=.25):
    """label harga: kartu bersudut runcing kiri + lubang + tali; teks di muka -y. pivot tengah."""
    w, h, d = 3.2 * s, 1.2 * s, .14 * s
    mb = W.MB(name)
    prof = [(-w / 2, 0), (-w / 2 + .45 * s, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2 + .45 * s, h / 2)]
    mb.prism_y(prof, -d / 2, d / 2, key_)
    mb.disc_y(-w / 2 + .45 * s, -d / 2 - .005, 0, .1 * s, .01, "hd_ink", n=12)
    mb.box(-w / 2 - .5 * s, -.02, -.02, -w / 2 + .4 * s, .02, .02, "jb_table")
    ob = mb.build(loc)
    V.glow(ob, {key_: em})
    t = WK._text(name + "_t", body, (.2 * s, -d / 2 - .01, -.24 * s), .56 * s, txt, .2, depth=.03)
    t.parent = ob
    ob.rotation_euler.z = rot_z
    return ob


def arrow3d(name, loc, s=1.0, key_="hd_gold", down=False, em=.4):
    mb = W.MB(name)
    if down:
        mb.prism_y([(-.6 * s, 0), (.6 * s, 0), (0, -.75 * s)], -.15 * s, .15 * s, key_)
        mb.box(-.22 * s, -.15 * s, 0, .22 * s, .15 * s, 1.0 * s, key_)
    else:
        mb.prism_y([(-.6 * s, 0), (.6 * s, 0), (0, .75 * s)], -.15 * s, .15 * s, key_)
        mb.box(-.22 * s, -.15 * s, -1.0 * s, .22 * s, .15 * s, 0, key_)
    ob = mb.build(loc)
    V.glow(ob, {key_: em})
    return ob


def sosis3d(name, loc, s=1.0, rot=(0, 0, 0)):
    """sosis bakar ditusuk (rebah sepanjang x)."""
    mb = W.MB(name)
    WJ.ellip(mb, 0, 0, 0, .75 * s, .2 * s, .2 * s, "jb_sosis")
    for k in range(4):
        x = -.45 * s + k * .3 * s
        mb.box(x - .03 * s, -.205 * s, -.12 * s, x + .03 * s, -.18 * s, .12 * s, "bd_dark2")
    mb.box(-1.25 * s, -.02 * s, -.02 * s, -.6 * s, .02 * s, .02 * s, "jb_table")
    ob = mb.build(loc)
    ob.rotation_euler = rot
    return ob


def bakso3d(name, loc, s=1.0, rot=(0, 0, 0)):
    """sate bakso: 3 bola di tusuk (sepanjang x)."""
    mb = W.MB(name)
    mb.box(-1.1 * s, -.025 * s, -.025 * s, 1.1 * s, .025 * s, .025 * s, "jb_table")
    for k in range(3):
        mb.sphere(-.55 * s + k * .55 * s, 0, 0, .26 * s, "jb_bakso")
    ob = mb.build(loc)
    ob.rotation_euler = rot
    return ob


def bag3d(name, img, loc, h=1.2, key_="jb_coal", rot_z=0.0, em=.7):
    """kantong/stoples berlabel (arang, bumbu, frozen)."""
    w, d = h * .78, h * .42
    mb = W.MB(name)
    L.rbox(mb, -w / 2, -d / 2, 0, w / 2, d / 2, h, key_, c=.08 * h)
    ob = mb.build(loc)
    fp = G.img_plane(name + "_f", img, h=h * .86, loc=(0, -d / 2 - .012, h * .06), em=em)
    fp.parent = ob
    ob.rotation_euler.z = rot_z
    return ob


def skewers3d(name, loc, s=1.0):
    """seikat tusuk sate + tray kemasan foil."""
    mb = W.MB(name)
    mb.box(-.9 * s, -.55 * s, 0, .9 * s, .55 * s, .14 * s, "jb_grate")
    for k in range(9):
        x = -.4 * s + (k % 3) * .4 * s
        y = -.25 * s + (k // 3) * .1 * s
        mb.box(x - .02 * s, y - .02 * s, .14 * s, x + .02 * s, y + .02 * s, 1.5 * s, "jb_table")
    mb.cyl(0, -.15 * s, .7 * s, .8 * s, .3 * s, "jb_tent", n=12)
    return mb.build(loc)


def cup3d(name, loc, s=1.0, sid=None, n=120):
    """gelas minuman hangat (wedang) + uap mengepul."""
    mb = W.MB(name)
    mb.cyl(0, 0, 0, 1.2 * s, .5 * s, "jb_cup", n=20, r_top=.6 * s)
    mb.cyl(0, 0, 1.05 * s, 1.12 * s, .56 * s, "jb_tea", n=20)
    mb.disc_y(.68 * s, 0, .6 * s, .26 * s, .08 * s, "jb_cup", n=12)
    ob = mb.build(loc)
    WT.smoke_puffs(name + "_st", (loc[0], loc[1], loc[2] + 1.2 * s), n_all(n), 4, 3, 1.1 * s)
    return ob


def key3d(name, loc, s=1.0, rot=(0, 0, 0)):
    mb = W.MB(name)
    for k in range(16):
        a = k * 2 * math.pi / 16
        x, z = .55 * s * math.cos(a), .55 * s * math.sin(a)
        mb.box(x - .12 * s, -.1 * s, z - .12 * s, x + .12 * s, .1 * s, z + .12 * s, "jb_key")
    mb.box(.55 * s, -.1 * s, -.1 * s, 2.3 * s, .1 * s, .1 * s, "jb_key")
    for x in (1.6, 2.0):
        mb.box(x * s, -.1 * s, -.45 * s, (x + .16) * s, .1 * s, -.1 * s, "jb_key")
    ob = mb.build(loc)
    V.glow(ob, {"jb_key": .45})
    ob.rotation_euler = rot
    return ob


def jerrycan(name, loc, s=1.0, rot_z=0.0):
    mb = W.MB(name)
    L.rbox(mb, -.55 * s, -.25 * s, 0, .55 * s, .25 * s, 1.3 * s, "jb_fuel", c=.08 * s)
    mb.box(-.3 * s, -.08 * s, 1.3 * s, .3 * s, .08 * s, 1.5 * s, "jb_fuel")
    mb.cyl(.38 * s, 0, 1.3 * s, 1.6 * s, .1 * s, "q_white", n=10)
    ob = mb.build(loc)
    t = WK._text(name + "_t", "BENSIN", (0, -.27 * s, .5 * s), .26 * s, "hd_white", .3, depth=.02)
    t.parent = ob
    ob.rotation_euler.z = rot_z
    return ob


def money_stack(prefix, sid, t, n, loc, dt=.07, w=2.2, img="note_100"):
    """lembar uang jatuh menumpuk (tiap lembar = Rp100 rb)."""
    out = []
    for k in range(n):
        nb = WK.banknote(f"{prefix}{k}", img, w, (loc[0], loc[1], loc[2] + k * .06), (math.pi / 2, 0, (k % 3 - 1) * .05))
        drop(nb, fr(sid, t + dt * k), 4.0, 6)
        out.append(nb)
    return out


def stacked_bar(prefix, segs, base, unit, w=1.6, sid=None, d=1.2):
    """bar bertumpuk presisi: segs = [(nilai, key, t)] dari bawah ke atas. Return [(ob, z0, z1)]."""
    out = []
    z = base[2]
    for k, (v, key_, t) in enumerate(segs):
        mb = W.MB(f"{prefix}{k}")
        mb.box(-w / 2, -d / 2, 0, w / 2, d / 2, v * unit - .02, key_)
        ob = mb.build((base[0], base[1], z))
        V.glow(ob, {key_: .12})
        if t is not None:
            grow(ob, fr(sid, t), fr(sid, t) + 8)
        out.append((ob, z, z + v * unit))
        z += v * unit
    return out


def grid_lines(name, base, unit, vals, span=5.0, y=.78):
    gb = W.MB(name)
    gb.box(-span / 2 + base[0], base[1] - .9, base[2] - .06, span / 2 + base[0], base[1] + .9, base[2], "ch_base")
    for g in vals:
        z = base[2] + g * unit
        gb.box(-span / 2 + base[0], base[1] + y, z - .02, span / 2 + base[0], base[1] + y + .04, z + .02, "ch_grid")
    return gb.build()


def pop_list(items, sid, x=2.1, z0=6.0, dz=.62, size=.28):
    """daftar pelat bertumpuk (label isi paket) muncul satu-satu."""
    out = []
    for k, (txt, t, fn) in enumerate(items):
        p = fn(f"ls{k}", txt, (x, -1.2, z0 - k * dz), size)
        stamp_in(p, fr(sid, t), 1.0, 5)
        out.append(p)
    return out


def boxes_grid(prefix, sid, t, n=10, cols=5, gap=1.35, base=(0, .4, .45), s=1.0, dt=.09):
    out = []
    rows = (n + cols - 1) // cols
    for k in range(n):
        r, c = divmod(k, cols)
        x = base[0] + (c - (cols - 1) / 2) * gap
        z = base[2] + (rows - 1 - r) * .95 * s
        ob = WJ.paket3d(f"{prefix}{k}", (x, base[1], z), s, 0.0, .75)
        stamp_in(ob, fr(sid, t + dt * k), 1.0, 5)
        out.append(ob)
    return out


# ================================================================== KAIL
def j01(n, A_):
    """Modal 1,2 juta: dari langit kota malam tahun baru (kembang api) kamera menukik ke gang perumahan, ke rumah
    penjual PAKET BBQ (spanduk OPEN PO); 12 lembar Rp100 rb jatuh menumpuk di meja; pelat MODAL + Rp1,2 JUTA."""
    sid = "J01"
    info = kota(n)
    sx, sy, sz = info["seller"]["face"]
    az = -162
    tgt = (sx + .8, sy - 1.6, 2.4)
    camf = (tgt, az, 17, 15.0)
    camera(sid, [(0.0, (10, 20, 10), -120, 50, 330), (1.2, (sx, sy, 6), -150, 34, 46), (2.54, tgt, az, 17, 15.0)],
           lens=24)
    money_stack("mn", sid, 1.3, 12, (sx - 3.2, sy - 2.6, G0 + .15), .07, 1.6)
    p0 = cp(navy, "p0", "MODAL", camf, -.1, .44, .06)
    stamp_in(p0, fr(sid, .1), 1.0, 6)
    p1 = cp(gold, "p1", "Rp1,2 JUTA", camf, .1, .27, .07)
    stamp_in(p1, fr(sid, .85), 1.0, 6)
    A_["S"] = (anchor("s_a", (sx, sy, G0 + 2.4)), (0, 0, 0))


def j02(n, A_):
    """malam tahun baru bisa untung 450 ribu: kamera naik dari gang ke langit — kembang api meledak beruntun di atas
    perumahan; pelat MALAM TAHUN BARU + UNTUNG Rp450 RIBU."""
    sid = "J02"
    info = kota(n)
    sx, sy, sz = info["seller"]["face"]
    az = -94
    tgt = (sx + 10, sy + 30, 22.0)
    camf = (tgt, az, 8, 70.0)
    camera(sid, [(2.54, (sx + .8, sy - 1.6, 2.4), -162, 17, 15), (3.8, (sx + 6, sy + 16, 12), -110, 14, 46),
                 (5.37, tgt, az, 8, 70.0)], lens=24)
    rnd = random.Random(3)
    for k in range(7):                                   # kembang api tambahan tepat di depan kamera
        x, y, z = sx - 18 + k * 7 + rnd.uniform(-2, 2), sy + 34 + rnd.uniform(-6, 6), 24 + rnd.uniform(-4, 10)
        WJ.firework(f"fx{k}", (x, y, z), n_all(n), fr(sid, 2.7 + .32 * k), 30, WJ.FW_KEYS[k % 6], 5.5, 44, k)
    p0 = cp(navy, "p0", "MALAM TAHUN BARU", camf, -.05, .44, .055)
    stamp_in(p0, fr(sid, 2.6), 1.0, 6)
    p1 = cp(dgreen, "p1", "UNTUNG Rp450 RIBU", camf, .05, .26, .06)
    stamp_in(p1, fr(sid, 3.5), 1.0, 6)
    A_["F"] = (anchor("f_a", tgt), (0, 0, 0))


def j03(n, A_):
    """Tapi salah pasang harga sedikit aja, kamu malah boncos: lapak jagung di Jalan UMKM; LABEL HARGA raksasa
    berayun & berputar, lalu panah merah menukik; pelat SALAH PASANG HARGA + BONCOS!"""
    sid = "J03"
    info = kota(n)
    hx, hy, hz = info["stall"]["c"]
    az = -100
    tgt = (hx, hy - 2.0, 3.0)
    camf = (tgt, az, 12, 17.0)
    camera(sid, [(5.37, (hx + 4, hy - 4, 3), -88, 14, 22), (6.6, tgt, az, 13, 18), (8.15, tgt, az, 12, 17.0)],
           lens=24)
    tg = tag3d("tg", "HARGA?", (hx - 2.6, hy - 5.0, G0 + 4.6), 1.0, rot_z=face(az))
    stamp_in(tg, fr(sid, 6.0), 1.0, 6)
    anim(tg, "rotation_euler", fr(sid, 6.1), fr(sid, 7.4), (0, -.25, face(az)), (0, .25, face(az)), "inout")
    ar = arrow3d("ar", (hx + 2.4, hy - 5.0, G0 + 5.6), 1.4, "hd_red", True, .8)
    ar.rotation_euler.z = face(az)
    slam(ar, fr(sid, 7.41), G0 + 14, G0 + 4.2, 6, 1.0)
    p0 = cp(navy, "p0", "SALAH PASANG HARGA", camf, -.04, .44, .055)
    stamp_in(p0, fr(sid, 5.6), 1.0, 6)
    p1 = cp(red, "p1", "BONCOS!", camf, .12, .27, .075)
    stamp_in(p1, fr(sid, 7.41), 1.0, 6)
    A_["H"] = (anchor("h_a", (hx, hy, G0 + 3)), (0, 0, 0))


def j04(n, A_):
    """Buat kamu yang pengin cari cuan tambahan, simak hitungannya: rumah penjual — ibu dengan HP mencatat pesanan,
    koin melompat dari meja paket ke atas; pelat CUAN TAMBAHAN + SIMAK HITUNGANNYA."""
    sid = "J04"
    info = kota(n)
    sx, sy, sz = info["seller"]["face"]
    tx, ty, tz = info["seller"]["table"]
    az = -158
    tgt = (sx + .4, sy - 1.4, 2.2)
    camf = (tgt, az, 14, 11.5)
    camera(sid, [(8.15, (sx - 1, sy - 1.6, 2.4), -168, 16, 14), (10.82, tgt, az, 14, 11.5)], lens=24)
    SO.coin_arc("cn", sid, 8.6, 14, (tx, ty, tz + .5), (tx + 1.0, ty - 1.0, tz + 4.2), .07, .5, 3.0, 2, 20)
    p0 = cp(dgreen, "p0", "CUAN TAMBAHAN", camf, -.05, .44, .06)
    stamp_in(p0, fr(sid, 9.09), 1.0, 6)
    p1 = cp(gold, "p1", "SIMAK HITUNGANNYA", camf, .05, .27, .055)
    stamp_in(p1, fr(sid, 10.03), 1.0, 6)
    A_["S"] = (anchor("s_a", (sx, sy, G0 + 2.2)), (0, 0, 0))


# ================================================================== KONTEKS
def j05(n, A_):
    """Sekarang banyak keluarga milih bakar-bakaran di rumah: kamera meluncur rendah menyusuri gang perumahan —
    tiap depan rumah panggangan menyala, asap mengepul, keluarga mengipas bara, anak bersorak; kembang api di atas;
    pelat KELUARGA + BAKAR-BAKARAN DI RUMAH."""
    sid = "J05"
    info = kota(n)
    yl = WJ.LANES[0]
    camf = ((44.0, yl, 1.8), 196, 24, 21.0)
    camera(sid, [(10.82, (24.0, yl, 1.6), 188, 18, 18), (13.19, (44.0, yl, 1.8), 196, 24, 21.0)], lens=24)
    p0 = cp(navy, "p0", "KELUARGA", camf, -.12, .44, .06)
    stamp_in(p0, fr(sid, 11.35), 1.0, 6)
    p1 = cp(red, "p1", "BAKAR-BAKARAN DI RUMAH", camf, .04, .27, .05)
    stamp_in(p1, fr(sid, 11.9), 1.0, 6)
    A_["L"] = (anchor("l_a", (0, yl, G0 + 2)), (0, 0, 0))


def j06(n, A_):
    """daripada kejebak macet: boulevard padat — mobil berderet dua arah, lampu rem merah; pelat KEJEBAK MACET."""
    sid = "J06"
    info = kota(n, people=False)
    by = sum(Q.BLV[0]) / 2
    tgt = (-60.0, by, 1.6)
    camf = (tgt, 186, 18, 30.0)
    camera(sid, [(13.19, (-70.0, by, 2.0), 182, 24, 36), (14.12, tgt, 186, 18, 30.0)], lens=24)
    p0 = cp(red, "p0", "KEJEBAK MACET", camf, 0, .36, .065)
    stamp_in(p0, fr(sid, 13.3), 1.0, 5)
    A_["J"] = (anchor("j_a", tgt), (0, 0, 0))


def j07(n, A_):
    """Ada pedagang jagung di Tasik yang laku 1 ton dalam sehari: LAPAK JAGUNG di depan toko frozen food —
    gunungan jagung, antrean pembeli; hujan jagung menumpuk di depan lapak; pelat PEDAGANG JAGUNG · TASIK, LAKU 1 TON,
    SEHARI."""
    sid = "J07"
    info = kota(n)
    hx, hy, hz = info["stall"]["c"]
    az = -96
    tgt = (hx + .5, hy - 2.4, 2.6)
    camf = (tgt, az, 14, 19.0)
    camera(sid, [(14.12, (hx - 30, hy - 10, 18), -110, 34, 90), (14.95, tgt, az, 14.2, 19.5), (15.3, tgt, az, 14.2, 19.4),
                 (19.54, tgt, az, 14, 19.0)],
           lens=24)
    rnd = random.Random(4)
    for k in range(26):                                  # hujan jagung saat '1 ton'
        c = WJ.corn3d(f"cr{k}", (hx - 3.6 + rnd.uniform(-1.6, 1.6), hy - 5.6 + rnd.uniform(-.8, .8),
                                 G0 + .3 + (k % 6) * .18), 1.2, (math.pi / 2, 0, rnd.uniform(0, 3.1)), husk=k % 3 > 0)
        drop(c, fr(sid, 17.45 + .045 * k), 9.0, 7)
    p0 = cp(navy, "p0", "PEDAGANG JAGUNG · TASIK", camf, -.02, .44, .048)
    stamp_in(p0, fr(sid, 15.36), 1.0, 6)
    p1 = cp(gold, "p1", "LAKU 1 TON", camf, -.08, .27, .07)
    stamp_in(p1, fr(sid, 17.52), 1.0, 6)
    p2 = cp(red, "p2", "SEHARI", camf, .2, .14, .05)
    stamp_in(p2, fr(sid, 18.8), 1.0, 6)
    A_["H"] = (anchor("h_a", (hx, hy, G0 + 3)), (0, 0, 0))


def j08(n, A_):
    """dan selain jagung, yang paling dicari itu sosis, bakso, sama frozen food: muka toko FROZEN FOOD — sosis bakar,
    sate bakso & kantong frozen raksasa muncul satu-satu di depan toko; pelat PALING DICARI + FROZEN FOOD."""
    sid = "J08"
    info = kota(n)
    cx = info["hero"]["cx"]
    az = -86
    tgt = (cx + 3.0, ROW_N - 4.0, 3.2)
    camf = (tgt, az, 10, 16.0)
    camera(sid, [(19.54, (cx - 2, ROW_N - 4, 3), -100, 12, 18), (24.38, tgt, az, 10, 16.0)], lens=24)
    yy = ROW_N - 9.4
    so = sosis3d("ss", (cx + .4, yy, G0 + 4.4), 2.2, (0, .2, face(az)))
    stamp_in(so, fr(sid, 21.96), 1.0, 6)
    bob(so, fr(sid, 21.96) + 6, n_all(n), .12, 30)
    bk = bakso3d("bk", (cx + 4.0, yy, G0 + 2.9), 1.8, (0, -.2, face(az)))
    stamp_in(bk, fr(sid, 22.68), 1.0, 6)
    bob(bk, fr(sid, 22.68) + 6, n_all(n), .12, 34)
    fz = bag3d("fz", "frozen_jbt", (cx + 6.4, yy + .6, G0 + .3), 3.0, "jb_blue", face(az))
    stamp_in(fz, fr(sid, 23.54), 1.0, 6)
    p0 = cp(gold, "p0", "PALING DICARI", camf, -.08, .44, .06)
    stamp_in(p0, fr(sid, 21.02), 1.0, 6)
    p1 = cp(navy, "p1", "SOSIS · BAKSO · FROZEN FOOD", camf, .02, .27, .042)
    stamp_in(p1, fr(sid, 21.96), 1.0, 6)
    A_["F"] = (anchor("f_a", (cx, ROW_N, G0 + 3)), (0, 0, 0))


# ================================================================== HITUNGAN
def j09(n, A_):
    """1 paket buat 4-5 orang: kardus PAKET BBQ raksasa jatuh di panggung; lima orang muncul mengelilingi; pelat
    1 PAKET + 4-5 ORANG."""
    sid = "J09"
    stage(n=n)
    pk = WJ.paket3d("pk", (0, .6, .45), 3.2, 0.0, .8)
    slam(pk, fr(sid, 24.45), 9.0, .45, 6, 1.0)
    for k in range(5):
        a = math.radians(-150 + k * 30)
        x, y = 3.4 * math.cos(a), .6 + 1.6 * math.sin(a) + 1.0
        p = L.character(f"pp{k}", WJ.LOOKS[k], (x, y - 1.4, .45), 0.0, s=L.CH_S * (1.05 if k % 2 == 0 else .8))
        pop_in(p["body"], fr(sid, 25.4 + .1 * k), L.CH_S * (1.05 if k % 2 == 0 else .8), 6)
        L.pose(p, "cheer" if k % 2 else "wave")
    p0 = red("p0", "1 PAKET", (-1.0, -1.2, 5.6), .5)
    stamp_in(p0, fr(sid, 24.4), 1.0, 6)
    p1 = navy("p1", "4-5 ORANG", (1.1, -1.35, 4.65), .48)
    stamp_in(p1, fr(sid, 25.4), 1.0, 6)
    st_cam(sid, 24.38, 26.54, 2.4, 12.8, (-86, -92))
    A_["PK"] = (pk, (0, 0, 2.2))


def j10(n, A_):
    """isinya 6 jagung, sosis, bakso, 2 kg arang, bumbu olesan, plus tusuk dan kemasan: kardus terbuka di tengah;
    isi terbang masuk satu-satu tepat saat disebut; daftar pelat bertumpuk di kanan."""
    sid = "J10"
    stage(n=n)
    bx = WJ.paket3d("bx", (-.7, 1.2, .45), 2.4, 0.0, .8, open_=True)
    pop_in(bx, fr(sid, 26.6), 1.0, 6)
    items = []
    for k in range(6):                                   # 6 jagung berjajar di depan kardus
        c = WJ.corn3d(f"jg{k}", (-2.3 + k * .55, -.4, 1.0), 1.05, (math.pi / 2 - .15, 0, .1 * (k - 2.5)))
        drop(c, fr(sid, 26.92 + .05 * k), 4.0, 6)
        items.append(c)
    so = sosis3d("ss", (-2.0, -.9, 2.2), .9, (0, .3, 0))
    drop(so, fr(sid, 27.72), 4.0, 6)
    bk = bakso3d("bk", (0.0, -.9, 2.3), .8, (0, -.25, 0))
    drop(bk, fr(sid, 28.24), 4.0, 6)
    ar = bag3d("ar", "arang_jbt", (-2.6, 1.6, .45), 1.7, "jb_coal", .25)
    drop(ar, fr(sid, 28.62), 5.0, 6)
    bm = bag3d("bm", "bumbu_jbt", (1.2, 1.0, .45), 1.3, "jb_seg5", -.2)
    drop(bm, fr(sid, 29.8), 5.0, 6)
    sk = skewers3d("sk", (-1.0, -1.6, .45), .8)
    drop(sk, fr(sid, 30.64), 4.0, 6)
    pop_list([("6 JAGUNG", 26.92, gold), ("SOSIS", 27.72, red), ("BAKSO", 28.24, crm), ("ARANG 2 KG", 28.62, navy),
              ("BUMBU OLES", 29.8, red), ("TUSUK + KEMASAN", 30.64, crm)], sid, 2.6, 5.9, .66, .27)
    st_cam(sid, 26.54, 32.51, 2.6, 11.8, (-92, -86))
    A_["BX"] = (bx, (0, 0, 2.0))


def j11(n, A_):
    """Pakai harga jelang tahun baru, HPP-nya sekitar 120 ribu: STRUK HPP berdiri; bar bertumpuk PRESISI 6 komponen
    (jagung 30, sosis 32, bakso 28, arang 14, bumbu 9, tusuk & kemasan 7 rb) tumbuh -> total Rp120.000."""
    sid = "J11"
    stage("power", n=n)
    st = card("st", "struk_jbt", 4.8, (-1.6, .7, .45), .1, .9, sid, 32.6)
    unit = 4.2 / 1.2e5
    base = (1.6, .4, .45)
    grid_lines("gl", base, unit, [2e4, 4e4, 6e4, 8e4, 1e5, 1.2e5], 2.4)
    segs = [(30000, "jb_seg1", 33.0), (32000, "jb_seg2", 33.2), (28000, "jb_seg3", 33.4), (14000, "jb_seg4", 33.6),
            (9000, "jb_seg5", 33.8), (7000, "jb_seg6", 34.0)]
    sb_ = stacked_bar("sg", segs, base, unit, 1.5, sid)
    tot = red("tot", "Rp120.000", (1.5, -.6, sb_[-1][2] + .5), .36)
    stamp_in(tot, fr(sid, 34.59), 1.0, 6)
    p0 = navy("p0", "HARGA JELANG TAHUN BARU", (0, -1.2, 6.55), .3)
    stamp_in(p0, fr(sid, 32.67), 1.0, 6)
    p1 = sb("p1", "HPP / PAKET", (1.5, -1.1, 5.75), .28, "hd_ink", 0.0, "hd_white", em=.1, txt_em=.4)
    pop_in(p1, fr(sid, 33.77), 1.0, 6)
    st_cam(sid, 32.51, 36.31, 2.9, 13.4, (-88, -94))
    A_["TOT"] = (tot, (0, 0, 0))


def j12(n, A_):
    """Kalau dijual 165 ribu, untungnya 45 ribu per paket: bar bertumpuk PRESISI — HPP Rp120 rb + UNTUNG Rp45 rb =
    harga jual Rp165 rb; label harga 165 rb di puncak; pelat DIJUAL + UNTUNG / PAKET."""
    sid = "J12"
    stage("money", n=n)
    unit = 4.4 / 1.65e5
    base = (-.6, .4, .45)
    grid_lines("gl", base, unit, [4e4, 8e4, 1.2e5, 1.65e5], 3.2)
    sb_ = stacked_bar("sg", [(120000, "jb_hpp", 36.4), (45000, "jb_untung", 39.3)], base, unit, 1.8, sid)
    tg = tag3d("tg", "Rp165.000", (-.3, -.2, sb_[1][2] + .75), .62, "hd_gold", "hd_ink", -.08)
    stamp_in(tg, fr(sid, 37.0), 1.0, 6)
    l0 = crm("l0", "HPP Rp120.000", (2.3, -1.0, (sb_[0][1] + sb_[0][2]) / 2), .26)
    pop_in(l0, fr(sid, 36.6), 1.0, 6)
    l1 = dgreen("l1", "+Rp45.000", (2.0, -1.0, (sb_[1][1] + sb_[1][2]) / 2), .34)
    stamp_in(l1, fr(sid, 39.34), 1.0, 6)
    p0 = gold("p0", "DIJUAL Rp165.000", (-.4, -1.2, 6.3), .38)
    stamp_in(p0, fr(sid, 37.0), 1.0, 6)
    p1 = dgreen("p1", "UNTUNG / PAKET", (.6, -1.35, 5.45), .36)
    stamp_in(p1, fr(sid, 38.66), 1.0, 6)
    st_cam(sid, 36.31, 41.28, 2.9, 13.4, (-92, -86))
    A_["L1"] = (l1, (0, 0, 0))


def j13(n, A_):
    """jadi 10 paket untung 450 ribu semalam: 10 kardus paket muncul (2 x 5); dari tiap kardus koin melompat ke
    tumpukan; pelat 10 PAKET, UNTUNG Rp450.000, SEMALAM."""
    sid = "J13"
    stage("money", n=n)
    bxs = boxes_grid("bx", sid, 41.5, 10, 5, 1.45, (0, .6, .45), 1.15, .08)
    for k, b in enumerate(bxs):
        SO.coin_arc(f"c{k}_", sid, 43.2 + .05 * k, 2, (b.location.x, .4, b.location.z + .8), (0, -.6, 4.6), .05, .45,
                    1.6, k, 14)
    p0 = navy("p0", "10 PAKET", (-1.3, -1.2, 6.2), .42)
    stamp_in(p0, fr(sid, 41.5), 1.0, 6)
    p1 = dgreen("p1", "UNTUNG Rp450.000", (.3, -1.35, 5.3), .42)
    stamp_in(p1, fr(sid, 43.2), 1.0, 6)
    p2 = gold("p2", "SEMALAM", (1.5, -1.45, 4.4), .4)
    stamp_in(p2, fr(sid, 44.9), 1.0, 6)
    st_cam(sid, 41.28, 45.65, 2.8, 13.2, (-86, -92))
    A_["P1"] = (p1, (0, 0, 0))


# ================================================================== KEJUTAN
def j14(n, A_):
    """Tapi banyak yang lupa, harga jagung jelang tahun baru bisa naik hampir 2 kali lipat: dua bar PRESISI per
    bonggol — HARI BIASA Rp2.750 (kisaran 2.500-3.000) vs JELANG TAHUN BARU Rp5.000; panah merah naik; pelat
    BANYAK YANG LUPA + NAIK HAMPIR 2X."""
    sid = "J14"
    stage("red", n=n)
    unit = 4.0 / 5000
    bs = ST.bars_chart("b", [(2750, "jb_corn2", 46.9), (5000, "hd_red", 48.7)], (0, .3, .45), unit, 1.7, 3.3,
                       [1000, 2000, 3000, 4000, 5000], sid)
    c0 = WJ.corn3d("c0", (bs[0][1], .3, bs[0][2] + .4), 1.0, (math.pi / 2, 0, .3))
    stamp_in(c0, fr(sid, 47.1), 1.0, 6)
    c1 = WJ.corn3d("c1", (bs[1][1], .3, bs[1][2] + .4), 1.0, (math.pi / 2, 0, -.3))
    stamp_in(c1, fr(sid, 48.9), 1.0, 6)
    l0 = crm("l0", "HARI BIASA", (bs[0][1], -1.5, .3), .24)
    pop_in(l0, fr(sid, 46.9), 1.0, 6)
    l1 = crm("l1", "JELANG TAHUN BARU", (bs[1][1], -1.5, .3), .2)
    pop_in(l1, fr(sid, 47.63), 1.0, 6)
    v0 = gold("v0", "Rp2.500-3.000", (bs[0][1], -.9, bs[0][2] - .6), .24)
    stamp_in(v0, fr(sid, 47.2), 1.0, 6)
    v1 = red("v1", "Rp5.000", (bs[1][1], -.9, bs[1][2] - .7), .32)
    stamp_in(v1, fr(sid, 48.95), 1.0, 6)
    ar = arrow3d("ar", (0, -.4, 3.4), .9, "hd_red", False, .8)
    ar.rotation_euler.y = -.5
    stamp_in(ar, fr(sid, 49.41), 1.0, 6)
    p0 = navy("p0", "BANYAK YANG LUPA", (-.6, -1.2, 6.4), .36)
    stamp_in(p0, fr(sid, 45.87), 1.0, 6)
    p1 = red("p1", "NAIK HAMPIR 2X", (.6, -1.35, 5.5), .44)
    stamp_in(p1, fr(sid, 49.41), 1.0, 6)
    p2 = sb("p2", "PER BONGGOL", (-1.2, -1.1, 4.75), .24, "hd_ink", 0.0, "hd_white", em=.1, txt_em=.4)
    pop_in(p2, fr(sid, 47.1), 1.0, 6)
    st_cam(sid, 45.65, 50.42, 2.8, 13.0, (-90, -94))
    A_["V1"] = (v1, (0, 0, 0))


def j15(n, A_):
    """Kalau kamu ikut-ikutan jual 140 ribu: gang perumahan — meja paket tetangga berderet, label Rp140.000 muncul
    satu-satu di tiap rumah, lalu label di meja penjual ikut berubah jadi Rp140.000; pelat IKUT-IKUTAN + JUAL
    Rp140.000."""
    sid = "J15"
    info = kota(n)
    sx, sy, sz = info["seller"]["face"]
    az = -168
    tgt = (sx + 9, sy - 1.6, 2.8)
    camf = (tgt, az, 18, 24.0)
    camera(sid, [(50.42, (sx, sy - 1.6, 3), -160, 16, 16), (53.11, tgt, az, 18, 24.0)], lens=24)
    mb = W.MB("nb_tables")
    for k, dx in enumerate((8.0, 16.0, 24.0)):
        WJ.table_mb(mb, sx + dx - 1.4, sy - 1.6, sx + dx + 1.4, sy - .6, G0)
        for i in range(2):
            WJ.paket_mb(mb, sx + dx - .6 + i * 1.2, sy - 1.1, G0 + .93, .9)
    mb.build()
    for k, dx in enumerate((8.0, 16.0, 24.0)):
        tg = tag3d(f"tn{k}", "Rp140.000", (sx + dx, sy - 1.6, G0 + 3.4), .8, rot_z=face(az))
        stamp_in(tg, fr(sid, 50.6 + .25 * k), 1.0, 5)
    tg = tag3d("tme", "Rp140.000", (sx, sy - 2.2, G0 + 3.4), .9, "hd_red", "hd_white", face(az))
    stamp_in(tg, fr(sid, 51.91), 1.0, 6)
    p0 = cp(navy, "p0", "IKUT-IKUTAN", camf, -.1, .44, .06)
    stamp_in(p0, fr(sid, 50.81), 1.0, 6)
    p1 = cp(red, "p1", "JUAL Rp140.000", camf, .08, .27, .06)
    stamp_in(p1, fr(sid, 51.91), 1.0, 6)
    A_["S"] = (anchor("s_a", (sx, sy, G0 + 2.4)), (0, 0, 0))


def j16(n, A_):
    """lalu 2 paket nggak laku, omzetmu cuma 1,12 juta: 10 kardus — 8 dicentang hijau (laku), 2 terakhir memudar abu
    + silang merah; pelat 2 PAKET NGGAK LAKU, 8 x Rp140.000, OMZET Rp1,12 JUTA."""
    sid = "J16"
    stage("red", n=n)
    bxs = boxes_grid("bx", sid, 53.2, 10, 5, 1.45, (0, .6, .45), 1.15, .05)
    for k, b in enumerate(bxs):
        if k < 8:
            ck = Q.check_badge(f"ck{k}", (b.location.x, -.05, b.location.z + .45), .7, "jb_untung")
            stamp_in(ck, fr(sid, 53.9 + .06 * k), 1.0, 4)
        else:
            x = V.xmark(f"x{k}", (b.location.x, -.2, b.location.z + .4), .45, "hd_red", 2.5)
            stamp_in(x, fr(sid, 53.71 + .15 * (k - 8)), .45, 5)
    p0 = red("p0", "2 PAKET NGGAK LAKU", (0, -1.2, 6.4), .36)
    stamp_in(p0, fr(sid, 53.45), 1.0, 6)
    p1 = crm("p1", "8 x Rp140.000", (-1.0, -1.3, 5.5), .3)
    pop_in(p1, fr(sid, 54.37), 1.0, 6)
    p2 = gold("p2", "OMZET Rp1,12 JUTA", (.6, -1.45, 4.6), .4)
    stamp_in(p2, fr(sid, 55.11), 1.0, 6)
    st_cam(sid, 53.11, 56.71, 2.8, 13.2, (-92, -86))
    A_["P2"] = (p2, (0, 0, 0))


def j17(n, A_):
    """Itu lebih kecil dari modalnya: dua bar PRESISI — MODAL Rp1.200.000 vs OMZET Rp1.120.000; kurung merah selisih
    -Rp80.000; pelat LEBIH KECIL DARI MODAL."""
    sid = "J17"
    stage("red", n=n)
    unit = 4.2 / 1.2e6
    bs = ST.bars_chart("b", [(1.2e6, "jb_grey", 56.75), (1.12e6, "hd_red", 56.9)], (0, .3, .45), unit, 1.7, 3.3,
                       [2e5, 4e5, 6e5, 8e5, 1e6, 1.2e6], sid)
    gap = W.MB("gap")
    z0, z1 = bs[1][2], bs[0][2]
    x = bs[1][1] - 1.05
    gap.box(x - .06, -.25, z0, x + .06, -.15, z1, "hd_red")
    gap.box(x - .06, -.25, z1 - .05, x + .4, -.15, z1 + .05, "hd_red")
    gap.box(x - .06, -.25, z0 - .05, x + .4, -.15, z0 + .05, "hd_red")
    go = gap.build()
    V.glow(go, {"hd_red": 1.0})
    pop_in(go, fr(sid, 57.6), 1.0, 6)
    lg = red("lg", "-Rp80.000", (0, -.7, z1 + .75), .34)
    stamp_in(lg, fr(sid, 57.81), 1.0, 6)
    l0 = crm("l0", "MODAL", (bs[0][1], -1.5, .3), .26)
    pop_in(l0, fr(sid, 56.75), 1.0, 6)
    l1 = crm("l1", "OMZET", (bs[1][1], -1.5, .3), .26)
    pop_in(l1, fr(sid, 56.9), 1.0, 6)
    v0 = sb("v0", "Rp1.200.000", (bs[0][1], -.9, 2.0), .28, "hd_ink", 0.0, "hd_white", em=.1, txt_em=.4)
    stamp_in(v0, fr(sid, 57.0), 1.0, 6)
    v1 = gold("v1", "Rp1.120.000", (bs[1][1], -.9, 1.4), .28)
    stamp_in(v1, fr(sid, 57.2), 1.0, 6)
    p0 = red("p0", "LEBIH KECIL DARI MODAL", (0, -1.2, 6.4), .34)
    stamp_in(p0, fr(sid, 56.99), 1.0, 6)
    st_cam(sid, 56.71, 58.46, 2.8, 13.0, (-88, -92))
    A_["LG"] = (lg, (0, 0, 0))


def j18(n, A_):
    """dan belum termasuk bensin buat antar: motor antar membawa kardus paket melaju di gang perumahan malam;
    jeriken BENSIN merah melayang di atasnya, jarum bensin turun; pelat BELUM TERMASUK + BENSIN ANTAR."""
    sid = "J18"
    info = kota(n)
    yl = WJ.LANES[0]
    x0 = info["seller"]["x"] - 6
    mo = R.rider_motor("mo", (x0, yl - .8, G0), 0.0, "bk_red", "c_coral", "c_white", .95)
    pk = WJ.paket3d("mpk", (0, 0, 0), .9, 0.0, .6)
    pk.parent = mo
    pk.location = (-1.25, 0, 1.15)
    f0, f1 = 1, n_all(n)
    for f, x in ((f0, x0), (f1, x0 + 8.0 * (f1 - f0) / 30)):
        key(mo, "location", f, (x, yl - .8, G0))
    jc = jerrycan("jc", (x0 + 1.0, yl - 1.0, G0 + 3.2), .9, face(-170))
    stamp_in(jc, fr(sid, 59.2), 1.0, 6)
    for f, x in ((fr(sid, 59.2), x0 + 1.0 + 8.0 * (fr(sid, 59.2) - 1) / 30), (f1, x0 + 1.0 + 8.0 * (f1 - 1) / 30)):
        key(jc, "location", f, (x, yl - 1.0, G0 + 3.2))
    az = -170
    tgt = (x0 + 10, yl - .8, 2.4)
    camf = (tgt, az, 16, 14.0)
    camera(sid, [(58.46, (x0 + 1, yl - .8, 2.2), -176, 12, 12), (60.9, tgt, az, 16, 14.0)], lens=24)
    p0 = cp(navy, "p0", "BELUM TERMASUK", camf, -.08, .44, .06)
    stamp_in(p0, fr(sid, 58.64), 1.0, 6)
    p1 = cp(red, "p1", "BENSIN ANTAR", camf, .08, .27, .065)
    stamp_in(p1, fr(sid, 59.2), 1.0, 6)
    A_["M"] = (mo, (0, 0, 1.5))


# ================================================================== PELAJARAN
def j19(n, A_):
    """Jadi kuncinya ada 2: dua kunci emas raksasa berputar di atas balok 1 & 2; pelat KUNCINYA ADA 2."""
    sid = "J19"
    stage("power", n=n)
    for k, x in enumerate((-1.6, 1.6)):
        mb = W.MB(f"bl{k}")
        mb.box(-1.0, -.8, 0, 1.0, .8, 1.6, "jb_pod1" if k == 0 else "jb_pod3")
        ob = mb.build((x, .6, .45))
        grow(ob, fr(sid, 61.0 + .15 * k), fr(sid, 61.0 + .15 * k) + 8, 1.0)
        tx = WK._text(f"bn{k}", str(k + 1), (0, -.82, .3), .9, "hd_white", .3, depth=.05)
        tx.parent = ob
        ky = key3d(f"ky{k}", (x, .4, 3.2), .7, (0, 0, 0))
        stamp_in(ky, fr(sid, 61.44 + .2 * k), 1.0, 6)
        anim(ky, "rotation_euler", fr(sid, 61.5), n_all(n), (0, 0, -.35), (0, 0, .35), "inout")
    p0 = gold("p0", "KUNCINYA ADA 2", (0, -1.3, 6.0), .5)
    stamp_in(p0, fr(sid, 61.04), 1.0, 6)
    st_cam(sid, 60.9, 62.05, 2.6, 12.6, (-88, -92))
    A_["P0"] = (p0, (0, 0, 0))


def j20(n, A_):
    """buka pre-order dari sekarang biar nggak ada stok sisa: HP berisi daftar PRE-ORDER 10/10 terpesan; kardus
    paket bertanda centang muncul di samping; pelat 1. BUKA PRE-ORDER + NGGAK ADA STOK SISA."""
    sid = "J20"
    stage("money", n=n)
    ph = SO.phone("ph", "scr_po_jbt", 4.6, (-1.3, .6, .3), .1, sid, 62.1, n, .45, 62.8)
    for k in range(3):
        b = WJ.paket3d(f"bx{k}", (2.0, .4, .45 + k * .74), 1.05, .08 * (k - 1), .75)
        stamp_in(b, fr(sid, 63.0 + .25 * k), 1.0, 5)
    ck = Q.check_badge("ck", (2.0, -.3, 3.1), 1.3, "jb_untung")
    stamp_in(ck, fr(sid, 64.22), 1.0, 6)
    p0 = dgreen("p0", "1. BUKA PRE-ORDER", (.4, -1.2, 6.3), .4)
    stamp_in(p0, fr(sid, 62.1), 1.0, 6)
    p1 = navy("p1", "NGGAK ADA STOK SISA", (.6, -1.35, 5.45), .34)
    stamp_in(p1, fr(sid, 63.72), 1.0, 6)
    st_cam(sid, 62.05, 64.86, 2.7, 12.8, (-94, -88))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


def j21(n, A_):
    """dan tentukan harga dari HPP, bukan dari harga tetangga: kiri bar HPP Rp120 rb + untung Rp45 rb -> label
    Rp165.000 dicentang hijau; kanan label tetangga Rp140.000 disilang merah; pelat 2. HARGA DARI HPP + BUKAN HARGA
    TETANGGA."""
    sid = "J21"
    stage("power", n=n)
    unit = 2.8 / 1.65e5
    base = (-1.7, .4, .45)
    sb_ = stacked_bar("sg", [(120000, "jb_hpp", 65.2), (45000, "jb_untung", 65.5)], base, unit, 1.5, sid)
    l0 = crm("l0", "HPP", (-1.7, -.9, (sb_[0][1] + sb_[0][2]) / 2), .3)
    pop_in(l0, fr(sid, 65.4), 1.0, 6)
    tg = tag3d("tg", "Rp165.000", (-1.4, -.3, sb_[1][2] + .75), .55, "hd_gold", "hd_ink", .05)
    stamp_in(tg, fr(sid, 65.98), 1.0, 6)
    ck = Q.check_badge("ck", (-1.6, -.5, sb_[1][2] + 1.75), .9, "jb_untung")
    stamp_in(ck, fr(sid, 66.18), 1.0, 6)
    tn = tag3d("tn", "Rp140.000", (1.7, -.1, 2.4), .55, "jb_tag", "hd_ink", -.1)
    stamp_in(tn, fr(sid, 66.9), 1.0, 6)
    x = V.xmark("x", (1.8, -.4, 2.4), .9, "hd_red", 2.5)
    stamp_in(x, fr(sid, 67.18), .9, 6)
    l1 = crm("l1", "HARGA TETANGGA", (1.7, -1.3, 1.2), .24)
    pop_in(l1, fr(sid, 67.18), 1.0, 6)
    p0 = dgreen("p0", "2. HARGA DARI HPP", (-.3, -1.2, 6.4), .4)
    stamp_in(p0, fr(sid, 65.14), 1.0, 6)
    p1 = red("p1", "BUKAN HARGA TETANGGA", (.4, -1.35, 5.5), .34)
    stamp_in(p1, fr(sid, 66.58), 1.0, 6)
    st_cam(sid, 64.86, 68.06, 2.7, 13.0, (-88, -93))
    A_["TG"] = (tg, (0, 0, 0))


def j22(n, A_):
    """Template hitung HPP-nya udah aku siapin di link bio: HP raksasa berisi TEMPLATE HITUNG HPP bergulir; pelat
    TEMPLATE HITUNG HPP + LINK DI BIO + panah."""
    sid = "J22"
    stage("money", n=n)
    ph = SO.phone("ph", "scr_hpp_jbt", 4.6, (-1.4, .6, .3), .12, sid, 68.1, n, .5, 68.8)
    p0 = navy("p0", "TEMPLATE", (1.3, -1.1, 5.6), .42)
    pop_in(p0, fr(sid, 68.06), 1.0, 6)
    p1 = dgreen("p1", "HITUNG HPP", (1.3, -1.25, 4.7), .42)
    stamp_in(p1, fr(sid, 68.38), 1.0, 6)
    p2 = gold("p2", "LINK DI BIO", (1.5, -1.4, 3.3), .44)
    stamp_in(p2, fr(sid, 70.14), 1.0, 6)
    ao = arrow3d("ao", (1.6, -1.3, 1.6), 1.0, "hd_gold", True, .5)
    pop_in(ao, fr(sid, 70.2), 1.0, 6)
    bob(ao, fr(sid, 70.2) + 6, n_all(n), .15, 16)
    st_cam(sid, 68.06, 71.03, 2.7, 12.6, (-93, -86))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


# ================================================================== CTA
def j23(n, A_):
    """Malam tahun baru ini kamu mau coba jualan apa? Ketik 1 jagung bakar, 2 paket BBQ, 3 minuman hangat: tiga
    balok bernomor 1-2-3 dengan jagung bakar bertusuk, kardus paket BBQ, gelas minuman hangat beruap; kembang api di
    belakang; pelat MAU JUALAN APA? + label tiap pilihan."""
    sid = "J23"
    stage("night", n=n)
    blocks = []
    for k, (x, key_) in enumerate(((-2.6, "jb_pod1"), (0.0, "jb_pod2"), (2.6, "jb_pod3"))):
        mb = W.MB(f"pd{k}")
        mb.box(-1.1, -.85, 0, 1.1, .85, 1.5, key_)
        mb.box(-1.13, -.88, 1.4, 1.13, .88, 1.5, "hd_white")
        ob = mb.build((x, .5, .45))
        grow(ob, fr(sid, 71.2 + .12 * k), fr(sid, 71.2 + .12 * k) + 8, 1.0)
        tx = WK._text(f"pn{k}", str(k + 1), (0, -.87, .25), .9, "hd_white", .3, depth=.05)
        tx.parent = ob
        blocks.append(ob)
    c = WJ.corn3d("jc", (-2.6, .5, 3.0), 1.5, (0, .35, 0), husk=False, burnt=True)
    st = W.MB("jcs")
    st.box(-.03, -.03, -1.4, .03, .03, -.6, "jb_table")
    sto = st.build()
    sto.parent = c
    stamp_in(c, fr(sid, 73.73), 1.0, 6)
    pk = WJ.paket3d("pk", (0, .5, 1.95), 1.6, 0.0, .8)
    stamp_in(pk, fr(sid, 75.04), 1.0, 6)
    cu = cup3d("cu", (2.6, .5, 1.95), .9, sid, n)
    stamp_in(cu, fr(sid, 76.42), 1.0, 6)
    p0 = gold("p0", "MAU JUALAN APA?", (0, -1.2, 6.5), .44)
    stamp_in(p0, fr(sid, 71.87), 1.0, 6)
    for k, (txt, t, fn) in enumerate((("JAGUNG BAKAR", 73.73, gold), ("PAKET BBQ", 75.04, red),
                                       ("MINUMAN HANGAT", 76.42, navy))):
        x = (-2.6, 0.0, 2.6)[k]
        lb = fn(f"lb{k}", txt, (x, -1.3, 4.6 - (k % 2) * .55), .22)
        stamp_in(lb, fr(sid, t), 1.0, 6)
    kt = sb("kt", "KETIK DI KOMEN", (0, -1.1, 5.65), .28, "hd_ink", 0.0, "hd_white", em=.1, txt_em=.4)
    pop_in(kt, fr(sid, 73.23), 1.0, 6)
    camera(sid, [(71.03, (0, .5, 2.8), -86, 10, 13.6), (74.5, (0, .5, 2.9), -90, 9, 13.4),
                 (77.83, (0, .5, 2.9), -94, 8, 13.2)], lens=24)
    A_["P0"] = (p0, (0, 0, 0))


def j24(n, A_):
    """Pilihan terbanyak aku hitungin modalnya di video berikutnya: HP kolom komentar bergulir; gelembung komentar
    membanjir; pelat PILIHAN TERBANYAK + DIHITUNG DI VIDEO BERIKUTNYA."""
    sid = "J24"
    stage("night", n=n)
    ph = SO.phone("ph", "scr_comments_jbt", 4.4, (0, .6, .3), 0.0, sid, 77.9, n, .6, 78.3)
    rnd = random.Random(4)
    for k in range(14):
        s = rnd.uniform(.26, .42)
        side = -1 if k % 2 else 1
        b = KC.bubble(f"bb{k}", (0, .2, 2.4), s, rot_z=side * -.12)
        f0 = fr(sid, 78.0 + .07 * k)
        key(b, "scale", 1, (.001,) * 3)
        key(b, "scale", f0, (.001,) * 3)
        anim(b, "scale", f0, f0 + 6, (.001,) * 3, (1, 1, 1), "back")
        anim(b, "location", f0, f0 + 9, (0, .2, 2.4), (side * rnd.uniform(1.6, 3.1), rnd.uniform(-.6, .4),
                                                       rnd.uniform(.9, 4.4)), "out")
    p0 = wheat("p0", "PILIHAN TERBANYAK", (0, -1.2, 5.1), .44)
    stamp_in(p0, fr(sid, 77.9), 1.0, 6)
    p1 = navy("p1", "AKU HITUNG MODALNYA", (0, -1.4, 4.1), .38)
    pop_in(p1, fr(sid, 78.78), 1.0, 6)
    st_cam(sid, 77.83, 80.92, 2.6, 12.8, (-86, -92))
    A_["PH"] = (ph["root"], (0, 0, 3.0))


def j25(n, A_):
    """Follow biar nggak ketinggalan, fren: dari gang perumahan kamera mundur naik memperlihatkan seluruh kota malam
    tahun baru — ratusan rumah, panggangan menyala, kembang api di mana-mana."""
    sid = "J25"
    info = kota(n)
    sx, sy, sz = info["seller"]["face"]
    camera(sid, [(80.92, (sx, sy - 1.6, 2.5), -160, 17, 16), (81.7, (sx + 10, sy + 10, 6), -120, 30, 130),
                 (82.4, (20, 20, 0), -96, 46, 480)], lens=24)
    A_["S"] = (anchor("s_a", (sx, sy, G0 + 3)), (0, 0, 0))


def _wrap(sid, fn):
    def run(n, A):
        r = fn(n, A)
        _lock_plates(sid)
        return r
    return run


SCENES = {f"J{i:02d}": _wrap(f"J{i:02d}", globals()[f"j{i:02d}"]) for i in range(1, 26)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
