"""Adegan "Pertalite Rp10.000, harga aslinya Rp18.000" (PTL, Bedah Bisnis).
Rumus 3K: KAIL (isi Pertalite Rp10.000/liter, harga aslinya ±Rp18.000; selisih Rp8.000 ditalangi Pertamina lalu
ditagih ke negara) -> KEJUTAN (tagihan belum dibayar: Rp71 T akhir 2025 -> Rp253 T per 6 Nov 2026 -> proyeksi
Rp323 T akhir Des 2026; harga minyak & rupiah meleset dari asumsi APBN; tiap US$1 = defisit +Rp8,5 T) ->
PELAJARAN (wacana naik 2027, belum diputuskan; skenario A langsung Rp14.000 vs B bertahap Rp1.000-2.000; pengusaha:
hitung tambahan ongkos kirim & bahan baku sebulan) -> CTA (pilih A atau B di komen; follow).
Dunia: kota diorama siang LUAS (world_ptl) di SEMUA adegan — SPBU mirip rujukan, kilang, terminal BBM + tanker,
anjungan lepas pantai, lapangan minyak, menara kantor pusat, gedung Kementerian Keuangan. Pelat tebal non-neon.

  PSB_TEX=DIR python3 render/scenes_ptl.py -- --scene S01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_ps4 as S4  # noqa: E402  (pelat terkunci kamera)
import scenes_kcf as KC  # noqa: E402
import scenes_tpg as ST  # noqa: E402
import scenes_gok as SG  # noqa: E402
import scenes_jbt as SJ  # noqa: E402
import scenes_laundry as LW  # noqa: E402
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_gta as G  # noqa: E402
import world_vap as V  # noqa: E402
import world_qrs as Q  # noqa: E402
import world_prk as R  # noqa: E402
import world_tpg as WT  # noqa: E402
import world_ptl as WP  # noqa: E402
import scenes_nkh as K  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in  # noqa: E402

TIMELINE = [("S01", 0.00), ("S02", 2.70), ("S03", 5.66), ("S04", 9.57), ("S05", 11.20), ("S06", 15.15),
            ("S07", 21.07), ("S08", 26.14), ("S09", 27.86), ("S10", 31.43), ("S11", 36.76), ("S12", 41.10),
            ("S13", 43.74), ("S14", 45.77), ("S15", 51.30), ("S16", 56.98), ("S17", 59.87), ("S18", 63.06),
            ("S19", 68.27), ("S20", 74.59), ("S21", 77.80)]
END_T = 80.4
CITY = {s for s, _ in TIMELINE}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY
S4.CITY = CITY
G0 = WP.G0
slam, face, pulse, vanish = SG.slam, SG.face, SG.pulse, SG.vanish
stamp_in, drop, bob = KC.stamp_in, KC.drop, KC.bob
gold, red, green, navy, crm = KC.gold, KC.red, KC.green, KC.navy, ST.crm
CLAMP = KC.CLAMP
LOCKED = S4.LOCKED
cp, cpic = S4.cp, S4.cpic
CAMF = ((0, 0, 0), -90, 14, 8.0)              # kerangka pelat terkunci (jarak pendek: selalu di depan kota)
TOT = WP.TOTEM

lp.PAL.update({"inv_a": "#F6F2E8", "inv_b": "#E6DFCF", "inv_r": "#D7262C", "inv_g": "#F2B8B4", "inv_g2": "#E58C86",
               "br_navy": "#1F4D8C", "br_rib": "#163866", "br_top": "#2C5C9E", "hm_head": "#2A2D33",
               "hm_wood": "#A0703E", "bar_g": "#3FA34D", "bar_r": "#D7262C", "bar_r2": "#F08A80", "step_c": "#F2B726",
               "sg_post": "#5A5F68", "dust": "#E8DCC4"})


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    kw.setdefault("lens", 24)
    return K.camera(sid, keys, **kw)


def kota(n, people=True):
    CLAMP[0] = None
    return WP.city_ptl(n + TAIL, people=people)


def hide(ob, t, sid, dur=5):
    f = fr(sid, t)
    s = tuple(ob.scale)
    key(ob, "scale", f, s)
    anim(ob, "scale", f, f + dur, s, (.001,) * 3, "in")


def plate(fn, name, body, u, v, sid, t, sr=.05, t_out=None):
    ob = cp(fn, name, body, CAMF, u, v, sr)
    stamp_in(ob, fr(sid, t), 1.0, 6)
    if t_out:
        hide(ob, t_out, sid)
    return ob


def wplate(fn, name, body, loc, size, az, sid, t, t_out=None):
    """pelat di dunia (menghadap kamera pada azimut az)."""
    ob = fn(name, body, loc, size, face(az))
    stamp_in(ob, fr(sid, t), 1.0, 6)
    if t_out:
        hide(ob, t_out, sid)
    return ob


def swap_price(spbu, sid, seq):
    """seq: [(t, nama)] kotak harga Pertalite di tiang SPBU berganti (loncat + kedip)."""
    cur = "10000"
    for t, nm in seq:
        f = fr(sid, t)
        a, b = spbu["price"][cur], spbu["price"][nm]
        key(a, "scale", f - 1, (1, 1, 1))
        key(a, "scale", f, (.001,) * 3)
        key(b, "scale", 1, (.001,) * 3)
        key(b, "scale", f - 1, (.001,) * 3)
        key(b, "scale", f, (1.35, 1.35, 1.35))
        anim(b, "scale", f, f + 5, (1.35, 1.35, 1.35), (1, 1, 1), "out")
        cur = nm
    return cur


def set_price(spbu, nm):
    for k, ob in spbu["price"].items():
        ob.scale = (1, 1, 1) if k == nm else (.001,) * 3


def bar(name, x, y, w, h, keys=("inv_a", "inv_b"), stripe="inv_r", step=.7):
    """tumpukan kertas tagihan (pivot dasar); berpita merah tiap 6 lapis."""
    mb = W.MB(name)
    z, k = 0.0, 0
    while z < h - 1e-3:
        z1 = min(h, z + step)
        key_ = stripe if k % 6 == 5 else keys[k % 2]
        mb.box(-w / 2 - (.06 if k % 2 else 0), -w / 2, z, w / 2 + (.06 if k % 2 else 0), w / 2, z1, key_)
        z, k = z1, k + 1
    ob = mb.build((x, y, G0))
    V.glow(ob, {keys[0]: .08})
    return ob


def grow(ob, f0, f1, kind="out"):
    key(ob, "scale", 1, (1, 1, .001))
    key(ob, "scale", f0, (1, 1, .001))
    anim(ob, "scale", f0, f1, (1, 1, .001), (1, 1, 1), kind)


def notes_fly(name, sid, t0, t1, n, p0, p1, h=1.6, seed=3, arc=14.0):
    rnd = random.Random(seed)
    for k in range(n):
        nt = G.img_plane(f"{name}{k}", "note_100", h=h, loc=p0, em=.6, center=True)
        nt.rotation_euler = (rnd.uniform(-.4, .4), rnd.uniform(-.3, .3), rnd.uniform(0, 6.28))
        fa = fr(sid, t0 + (t1 - t0) * k / n)
        fb = fa + 22
        key(nt, "scale", 1, (.001,) * 3)
        key(nt, "scale", fa - 1, (.001,) * 3)
        jx, jy = rnd.uniform(-2, 2), rnd.uniform(-2, 2)
        for f in range(fa, fb + 1):
            u = (f - fa) / (fb - fa)
            x = p0[0] + (p1[0] - p0[0]) * u + jx * math.sin(u * math.pi)
            y = p0[1] + (p1[1] - p0[1]) * u + jy * math.sin(u * math.pi)
            z = p0[2] + (p1[2] - p0[2]) * u + arc * math.sin(u * math.pi)
            key(nt, "location", f, (x, y, z))
            s = 1.0 if u < .85 else max(.001, (1 - u) / .15)
            key(nt, "scale", f, (s, s, s))
            nt.rotation_euler.z += .25
            nt.keyframe_insert("rotation_euler", frame=f)


def sign_ab(name, letter, sub, loc, fill_, az, s=1.0):
    """papan skenario A / B: tiang abu + papan huruf besar + keterangan."""
    x, y, z = loc
    rz = face(az)
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_p")
    for dx in (-1.6 * s, 1.6 * s):
        mb.box(dx - .18 * s, -.18 * s, 0, dx + .18 * s, .18 * s, 6.0 * s, "sg_post")
    mb.build(parent=root)
    a = fill_(name + "_l", letter, (0, 0, 5.2 * s), 3.2 * s, 0.0)
    a.parent = root
    b = navy(name + "_s", sub, (0, -.1 * s, 3.6 * s), .9 * s, 0.0) if sub else None
    if b:
        b.parent = root
    root.location = (x, y, z)
    root.rotation_euler.z = rz
    return root


def hammer(name, loc, s=1.0, az=-90):
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_m")
    mb.box(-.25 * s, -.25 * s, 0, .25 * s, .25 * s, 6.0 * s, "hm_wood")
    mb.box(-1.6 * s, -.9 * s, 6.0 * s, 1.6 * s, .9 * s, 7.8 * s, "hm_head")
    mb.build(parent=root)
    root.location = loc
    root.rotation_euler = (0, 0, face(az))
    return root


def dust_ring(name, loc, sid, t, r=6.0):
    ro = LW.ring(name, loc, 1.0, .35, "dust", 48, .6)
    f = fr(sid, t)
    key(ro, "scale", 1, (.001,) * 3)
    key(ro, "scale", f, (.001,) * 3)
    anim(ro, "scale", f, f + 16, (.3, .3, 1), (r, r, 1), "out")
    anim(ro, "scale", f + 16, f + 22, (r, r, 1), (.001,) * 3, "in")
    return ro


def queue_on(info, sid, t0, t1, n=None):
    """munculkan antrean motor/mobil satu per satu (dari depan ke belakang)."""
    q = info["queue"][:n] if n else info["queue"]
    for k, v in enumerate(q):
        s0 = v["s0"]
        if t0 is None:
            v.scale = (s0,) * 3
            continue
        f = fr(sid, t0 + (t1 - t0) * k / max(1, len(q) - 1))
        key(v, "scale", 1, (.001,) * 3)
        key(v, "scale", f - 1, (.001,) * 3)
        anim(v, "scale", f, f + 6, (.001,) * 3, (s0,) * 3, "back")


def barrel(name, loc, s=1.0):
    mb = W.MB(name)
    mb.cyl(0, 0, 0, 7.0 * s, 2.6 * s, "br_navy", n=24)
    for z in (1.4, 3.5, 5.6):
        mb.cyl(0, 0, z * s, (z + .3) * s, 2.68 * s, "br_rib", n=24)
    mb.cyl(0, 0, 7.0 * s, 7.15 * s, 2.5 * s, "br_top", n=24)
    mb.cyl(1.3 * s, 0, 7.15 * s, 7.4 * s, .4 * s, "br_rib", n=10)
    ob = mb.build(loc)
    return ob


def bar_lbl(name, body, loc, az, size=1.2, fn=None):
    return (fn or crm)(name, body, loc, size, face(az))


# ================================================================== ADEGAN
def s01(n, A_):
    """Kamu isi Pertalite Rp10.000 seliter: SPBU Pertamina (mirip rujukan) dari dekat — motor di pompa Pertalite,
    petugas berseragam merah mengisi; kamera meluncur ke tiang harga, kotak PERTALITE 10000 menyala."""
    sid = "S01"
    info = kota(n)
    sp = info["spbu"]
    queue_on(info, sid, None, None, 6)
    px, py, pz = sp["price_loc"]
    camera(sid, [(0.0, (119.0, 14.0, 1.8), -62, 9, 8.5), (1.2, (126.0, 13.0, 3.0), -78, 9, 13.0),
                 (2.8, (px - .6, py, pz - .4), -92, 4, 10.5)])
    pulse(sp["price"]["10000"], fr(sid, 1.64), fr(sid, 2.9), .12, 10)
    plate(green, "p0", "PERTALITE", 0, .52, sid, .62, .055)


def s02(n, A_):
    """padahal harga aslinya sekitar Rp18.000: di samping tiang harga dua batang naik — HARGA JUAL Rp10.000 (hijau)
    dan HARGA ASLI ±Rp18.000 (merah) hampir dua kali lebih tinggi."""
    sid = "S02"
    info = kota(n)
    queue_on(info, sid, None, None, 6)
    az = -100
    b1 = WP.W.MB("b1")
    b1.box(-1.2, -1.2, 0, 1.2, 1.2, 5.0, "bar_g")
    b1o = b1.build((140.0, 9.6, G0 + .06))
    b2 = WP.W.MB("b2")
    b2.box(-1.2, -1.2, 0, 1.2, 1.2, 5.0, "bar_g")
    b2.box(-1.2, -1.2, 5.0, 1.2, 1.2, 9.0, "bar_r")
    b2o = b2.build((144.0, 9.6, G0 + .06))
    V.glow(b1o, {"bar_g": .1})
    V.glow(b2o, {"bar_g": .1, "bar_r": .15})
    grow(b1o, fr(sid, 2.9), fr(sid, 3.5))
    grow(b2o, fr(sid, 4.2), fr(sid, 5.1))
    l1 = wplate(green, "l1", "Rp10.000", (140.0, 8.4, G0 + 5.4), .7, az, sid, 3.4)
    l2 = wplate(red, "l2", "Rp18.000", (144.0, 8.4, G0 + 9.4), .7, az, sid, 5.0)
    wplate(crm, "l1b", "HARGA JUAL", (140.0, 8.3, G0 + .5), .42, az, sid, 3.0)
    wplate(crm, "l2b", "HARGA ASLI", (144.0, 8.3, G0 + .5), .42, az, sid, 4.3)
    camera(sid, [(2.7, (145.0, 10.0, 7.5), -96, 6, 20.0), (5.7, (143.0, 9.6, 8.0), -104, 9, 25.0)])
    plate(red, "p0", "HARGA ASLINYA ±Rp18.000", 0, .52, sid, 4.45, .05)


def s03(n, A_):
    """Selisih Rp8.000 ditalangi dulu oleh Pertamina: potongan merah (selisih) berdenyut, kamera mundur sampai menara
    kantor pusat berlogo terlihat; lembaran uang terbang dari menara ke SPBU."""
    sid = "S03"
    info = kota(n)
    queue_on(info, sid, None, None, 6)
    b1 = WP.W.MB("b1")
    b1.box(-1.2, -1.2, 0, 1.2, 1.2, 5.0, "bar_g")
    W1 = b1.build((140.0, 9.6, G0 + .06))
    b2 = WP.W.MB("b2")
    b2.box(-1.2, -1.2, 0, 1.2, 1.2, 5.0, "bar_g")
    b2o = b2.build((144.0, 9.6, G0 + .06))
    gap = WP.W.MB("gap")
    gap.box(-1.25, -1.25, 0, 1.25, 1.25, 4.0, "bar_r")
    go = gap.build((144.0, 9.6, G0 + 5.06))
    for ob in (W1, b2o, go):
        V.glow(ob, {"bar_g": .1, "bar_r": .2})
    pulse(go, fr(sid, 5.7), fr(sid, 8.0), .1, 10)
    wplate(red, "lg", "Rp8.000", (144.0, 8.3, G0 + 9.6), .75, -104, sid, 6.2)
    tw = info["tower"]
    notes_fly("nt", sid, 7.4, 9.4, 26, (tw["annex"][0], tw["annex"][1] - 2, G0 + 8.0), (128.0, 18.0, G0 + 8.0),
              h=1.9, arc=16.0)
    camera(sid, [(5.66, (143.5, 9.6, 6.6), -104, 9, 18.0), (7.0, (124.0, 18.0, 9.0), -108, 14, 40.0),
                 (9.57, (100.0, 30.0, 18.0), -112, 16, 82.0)])
    plate(red, "p0", "SELISIH Rp8.000", 0, .52, sid, 5.8, .052)
    plate(navy, "p1", "DITALANGI PERTAMINA", 0, .44, sid, 8.5, .05)


def s04(n, A_):
    """lalu ditagih ke negara: lembar TAGIHAN terbang dari menara Pertamina ke gedung Kementerian Keuangan, menempel
    di depan gedung dengan stempel BELUM DIBAYAR."""
    sid = "S04"
    info = kota(n)
    tw = info["tower"]
    kk = info["kemenkeu"]
    cx, cy = WT.ISTANA_C
    inv = G.img_plane("inv", "invoice", h=7.0, loc=tw["face"], em=.6, center=True)
    p0 = (tw["face"][0], tw["face"][1] - 3, tw["face"][2] - 10)
    p1 = (cx, cy - 16.0, G0 + 12.0)
    fa, fb = fr(sid, 9.75), fr(sid, 10.9)
    key(inv, "scale", 1, (.001,) * 3)
    key(inv, "scale", fa - 1, (.001,) * 3)
    for f in range(fa, fb + 1):
        u = (f - fa) / (fb - fa)
        e = u * u * (3 - 2 * u)
        key(inv, "location", f, (p0[0] + (p1[0] - p0[0]) * e, p0[1] + (p1[1] - p0[1]) * e,
                                 p0[2] + (p1[2] - p0[2]) * e + 10 * math.sin(math.pi * u)))
        s = .45 + .55 * e
        key(inv, "scale", f, (s, s, s))
        inv.rotation_euler = (0, .4 * (1 - e) * math.sin(u * 9), face(-92) * e)
        inv.keyframe_insert("rotation_euler", frame=f)
    key(inv, "scale", fb + 1, (1.15, 1.15, 1.15))
    key(inv, "scale", fb + 5, (1, 1, 1))
    camera(sid, [(9.57, (20.0, 38.0, 20.0), -98, 18, 120.0), (11.2, (cx + 4, cy - 14, 11.0), -92, 10, 46.0)])
    plate(red, "p0", "DITAGIH KE NEGARA", 0, .52, sid, 9.85, .052)


DEBT = [("d1", -54.0, 7.9, "AKHIR 2025", "Rp71 T"), ("d2", -40.0, 28.2, "6 NOV 2026", "Rp253 T"),
        ("d3", -26.0, 36.0, "AKHIR DES 2026", "Rp323 T")]
DEBT_Y = 20.0


def debt_bars(sid, upto, grow_spec):
    """tiga tumpukan tagihan di halaman gedung Kementerian Keuangan. grow_spec: {idx: (t0, t1)}; idx < upto tampil
    penuh; idx 2 = proyeksi (pucat bergaris)."""
    obs = []
    for k, (nm, x, h, lb, val) in enumerate(DEBT[:upto]):
        ghost = k == 2
        b = bar(nm, x, DEBT_Y, 5.0, h, ("inv_g", "inv_g") if ghost else ("inv_a", "inv_b"),
                "inv_g2" if ghost else "inv_r")
        az = -92
        lab = bar_lbl(nm + "_l", lb, (x, DEBT_Y - 2.8, G0 + .2), az, 1.0)
        vl = (red if not ghost else crm)(nm + "_v", val, (x, DEBT_Y - 2.8, G0 + h + .6), 1.25, face(az))
        if k in grow_spec:
            t0, t1 = grow_spec[k]
            grow(b, fr(sid, t0), fr(sid, t1))
            f0, f1 = fr(sid, t0), fr(sid, t1)
            vz = vl.location.z
            key(vl, "location", 1, (vl.location.x, vl.location.y, G0 + .6))
            key(vl, "location", f0, (vl.location.x, vl.location.y, G0 + .6))
            anim(vl, "location", f0, f1, (vl.location.x, vl.location.y, G0 + .6), (vl.location.x, vl.location.y, vz),
                 "out")
            pop_in(vl, f0, 1.0, 6)
            pop_in(lab, max(1, f0 - 6), 1.0, 6)
        obs.append((b, vl, lab))
    return obs


def s05(n, A_):
    """Di akhir tahun lalu, tagihan yang belum dibayar masih Rp71 triliun: tumpukan tagihan pertama naik di halaman
    gedung Kementerian Keuangan."""
    sid = "S05"
    kota(n)
    debt_bars(sid, 1, {0: (13.0, 14.3)})
    cx, cy = WT.ISTANA_C
    camera(sid, [(11.2, (cx + 2, cy - 14, 9.0), -88, 10, 44.0), (15.15, (cx - 4, DEBT_Y, 7.0), -84, 9, 40.0)])
    plate(navy, "p0", "TAGIHAN BELUM DIBAYAR", 0, .52, sid, 12.3, .05)


def s06(n, A_):
    """Awal November kemarin angkanya sudah Rp253 triliun: tumpukan kedua menjulang 3,5x lebih tinggi; kamera naik."""
    sid = "S06"
    kota(n)
    debt_bars(sid, 2, {1: (17.0, 19.6)})
    camera(sid, [(15.15, (-46.0, DEBT_Y, 7.0), -84, 9, 42.0), (19.8, (-44.0, DEBT_Y, 15.0), -86, 12, 62.0),
                 (21.07, (-42.0, DEBT_Y, 16.0), -88, 13, 66.0)])
    plate(gold, "p0", "6 NOVEMBER 2026", 0, .52, sid, 15.5, .05)


def s07(n, A_):
    """dan diperkirakan tembus Rp323 triliun di akhir Desember: tumpukan ketiga (proyeksi, pucat) melampaui gedung;
    kamera mundur memperlihatkan ketiganya menjulang di atas gedung Kementerian Keuangan."""
    sid = "S07"
    kota(n)
    debt_bars(sid, 3, {2: (22.0, 24.0)})
    camera(sid, [(21.07, (-40.0, DEBT_Y, 16.0), -88, 13, 66.0), (24.2, (-40.0, DEBT_Y + 4, 18.0), -96, 15, 84.0),
                 (26.14, (-40.0, DEBT_Y + 6, 18.0), -100, 16, 90.0)])
    plate(red, "p0", "PROYEKSI AKHIR 2026", 0, .52, sid, 21.5, .05)


def s08(n, A_):
    """Penyebabnya, harga minyak dunia: dari laut — kapal tanker berlogo sandar di terminal BBM, kilang & suar di
    belakang; panah merah naik di atas tanker."""
    sid = "S08"
    info = kota(n)
    tx, ty = WP.TANKER_C
    ar = SJ.arrow3d("ar", (tx + 20, ty, 30.0), 9.0, "bar_r", em=.25)
    ar.rotation_euler.z = face(-70)
    pop_in(ar, fr(sid, 27.2), 1.0, 8)
    anim(ar, "location", fr(sid, 27.2), fr(sid, 27.9), (tx + 20, ty, 24.0), (tx + 20, ty, 32.0), "out")
    camera(sid, [(26.14, (tx - 6, ty + 6, 6.0), -68, 8, 70.0), (27.86, (tx + 8, ty + 12, 12.0), -76, 12, 92.0)])
    plate(gold, "p0", "HARGA MINYAK DUNIA", 0, .52, sid, 27.1, .052)
    c = cpic("ph", "ph_tanker", CAMF, .42, .1, .13, border=.04, em=.85)
    pop_in(c, fr(sid, 26.4), 1.0, 8)


def s09(n, A_):
    """dan rupiah sama-sama meleset dari asumsi APBN tahun depan: papan LED gedung pasar — garis harga minyak naik
    menembus garis asumsi, rupiah melemah."""
    sid = "S09"
    kota(n)
    cx, cy = WT.BURSA_C
    fy = cy - 7.0
    camera(sid, [(27.86, (cx, fy - 1.3, 9.0), -90, 4, 40.0), (31.43, (cx, fy - 1.3, 8.8), -86, 6, 34.0)])
    plate(red, "p0", "MELESET DARI ASUMSI APBN", 0, .52, sid, 28.85, .048)


def s10(n, A_):
    """Setiap harga minyak naik 1 dolar saja, defisit bisa bertambah sekitar Rp8,5 triliun: lapangan minyak — pompa
    angguk bergerak, tong minyak raksasa muncul dengan label +US$1; pelat DEFISIT +Rp8,5 T."""
    sid = "S10"
    info = kota(n)
    bx, by = 4.0, 128.0
    br = barrel("brl", (bx, by, G0), 1.0)
    pop_in(br, fr(sid, 32.0), 1.0, 9)
    tg = wplate(gold, "tg", "+US$1", (bx, by - 3.2, G0 + 8.4), 1.3, -88, sid, 32.55)
    camera(sid, [(31.43, (bx + 8, by + 8, 6.0), -78, 14, 56.0), (36.76, (bx + 2, by + 2, 6.0), -88, 11, 40.0)])
    plate(navy, "p0", "HARGA MINYAK +US$1", 0, .52, sid, 32.5, .05)


def s11(n, A_):
    """Makanya wacana kenaikan Pertalite tahun depan mulai dibahas: kotak harga Pertalite berganti ? ? ?, warga mulai
    mengantre motor ke SPBU."""
    sid = "S11"
    info = kota(n)
    sp = info["spbu"]
    swap_price(sp, sid, [(38.5, "q")])
    queue_on(info, sid, 37.0, 40.8)
    px, py, pz = sp["price_loc"]
    camera(sid, [(36.76, (px - .6, py, pz - .4), -92, 4, 11.0), (38.9, (px - 2, py, pz - 1), -100, 8, 16.0),
                 (41.1, (128.0, 6.0, 4.0), -118, 16, 46.0)])
    plate(red, "p0", "WACANA NAIK 2027", 0, .52, sid, 37.2, .052)


def s12(n, A_):
    """walaupun sampai sekarang belum ada keputusan: dari udara, antrean motor memanjang di boulevard sampai ke SPBU."""
    sid = "S12"
    info = kota(n)
    set_price(info["spbu"], "q")
    queue_on(info, sid, None, None)
    camera(sid, [(41.1, (96.0, 6.0, 2.0), -112, 26, 64.0), (43.74, (112.0, 10.0, 2.0), -100, 30, 70.0)])
    plate(navy, "p0", "BELUM ADA KEPUTUSAN", 0, .52, sid, 41.8, .052)


def s13(n, A_):
    """Skenario yang beredar ada 2: papan A (merah) dan B (biru) menghantam boulevard di depan SPBU."""
    sid = "S13"
    info = kota(n)
    set_price(info["spbu"], "q")
    queue_on(info, sid, None, None)
    az = -96
    a = sign_ab("sa", "A", "", (121.5, -1.0, G0), red, az, 1.0)
    b = sign_ab("sb", "B", "", (133.5, -1.0, G0), navy, az, 1.0)
    slam(a, fr(sid, 44.3), G0 + 20, G0, 7, 1.0)
    slam(b, fr(sid, 44.95), G0 + 20, G0, 7, 1.0)
    dust_ring("da", (121.5, -1.0, G0 + .2), sid, 44.55)
    dust_ring("db", (133.5, -1.0, G0 + .2), sid, 45.2)
    camera(sid, [(43.74, (127.0, 2.0, 5.0), -96, 22, 40.0), (45.77, (127.0, 2.0, 5.0), -92, 19, 34.0)])
    plate(gold, "p0", "2 SKENARIO", 0, .52, sid, 43.9, .055)


def s14(n, A_):
    """Skenario A, langsung naik Rp4.000 jadi Rp14.000: kotak harga menghantam 14000 (merah); kaget sekali tapi
    pukulannya berat — palu raksasa menghantam aspal di depan tiang harga."""
    sid = "S14"
    info = kota(n)
    sp = info["spbu"]
    set_price(sp, "q")
    sp["price"]["q"].scale = (1, 1, 1)
    queue_on(info, sid, None, None)
    for k, ob in sp["price"].items():
        if k != "q":
            ob.scale = (.001,) * 3
    f = fr(sid, 47.98)
    q, t14 = sp["price"]["q"], sp["price"]["14000"]
    key(q, "scale", f - 1, (1, 1, 1))
    key(q, "scale", f, (.001,) * 3)
    key(t14, "scale", 1, (.001,) * 3)
    key(t14, "scale", f - 1, (.001,) * 3)
    key(t14, "scale", f, (1.6, 1.6, 1.6))
    anim(t14, "scale", f, f + 6, (1.6, 1.6, 1.6), (1, 1, 1), "out")
    px, py, pz = sp["price_loc"]
    wplate(red, "up", "+Rp4.000", (px - 4.2, py - .6, pz + 1.6), .6, -100, sid, 47.3)
    hm = hammer("hm", (TOT[0] - 7.0, 2.0, G0), 1.1, -100)
    fh = fr(sid, 49.95)
    key(hm, "rotation_euler", 1, (0, -.35, face(-100)))
    key(hm, "rotation_euler", fh, (0, -.35, face(-100)))
    key(hm, "scale", 1, (.001,) * 3)
    key(hm, "scale", fh - 10, (.001,) * 3)
    anim(hm, "scale", fh - 10, fh - 4, (.001,) * 3, (1, 1, 1), "back")
    anim(hm, "rotation_euler", fh, fh + 6, (0, -.35, face(-100)), (0, 1.5, face(-100)), "in")
    key(hm, "rotation_euler", fh + 8, (0, 1.42, face(-100)))
    dust_ring("dh", (TOT[0] - 7.0 + 7.0, 2.0, G0 + .2), sid, 50.2, 8.0)
    camera(sid, [(45.77, (px - 1.5, py, pz - .6), -98, 5, 15.0), (48.4, (px - 1.0, py, pz - .4), -96, 4, 11.0),
                 (49.4, (TOT[0] - 3, 4.0, 4.0), -104, 16, 19.0), (51.3, (TOT[0] - 3, 4.0, 4.0), -100, 15, 18.0)])
    plate(red, "p0", "A: LANGSUNG Rp14.000", 0, .52, sid, 46.0, .05)
    plate(navy, "p1", "SEKALI KAGET, PUKULAN BERAT", 0, .44, sid, 49.3, .045)


def s15(n, A_):
    """Skenario B, naik bertahap Rp1.000-2.000, jadi lebih ringan di awal: tangga kuning tiga anak tangga di samping
    tiang; kotak harga naik 11000 lalu 12000."""
    sid = "S15"
    info = kota(n)
    sp = info["spbu"]
    set_price(sp, "q")
    queue_on(info, sid, None, None)
    swap_price(sp, sid, [(51.6, "10000"), (54.0, "11000"), (55.3, "12000")]) if False else None
    for k, ob in sp["price"].items():
        ob.scale = (.001,) * 3
    seq = [(51.4, "q", "10000"), (54.0, "10000", "11000"), (55.2, "11000", "12000")]
    sp["price"]["q"].scale = (1, 1, 1)
    for t, a, b in seq:
        f = fr(sid, t)
        A1, B1 = sp["price"][a], sp["price"][b]
        key(A1, "scale", f - 1, (1, 1, 1))
        key(A1, "scale", f, (.001,) * 3)
        key(B1, "scale", 1, (.001,) * 3)
        key(B1, "scale", f - 1, (.001,) * 3)
        key(B1, "scale", f, (1.3, 1.3, 1.3))
        anim(B1, "scale", f, f + 5, (1.3, 1.3, 1.3), (1, 1, 1), "out")
    az = -100
    for k, (t, lb) in enumerate(((53.3, "Rp11.000"), (54.6, "Rp12.000"), (55.9, "..."))):
        st = WP.W.MB(f"st{k}")
        st.box(-1.4, -1.4, 0, 1.4, 1.4, 1.6 * (k + 1), "step_c")
        so = st.build((134.0 + k * 3.0, 9.6, G0 + .06))
        grow(so, fr(sid, t), fr(sid, t + .4), "back")
        wplate(navy, f"sl{k}", lb, (134.0 + k * 3.0, 8.0, G0 + 1.6 * (k + 1) + .6), .5, az, sid, t + .2)
    px, py, pz = sp["price_loc"]
    camera(sid, [(51.3, (TOT[0] - 6, 9.6, 4.5), -100, 7, 19.0), (56.98, (TOT[0] - 5, 9.6, 4.8), -96, 8, 17.0)])
    plate(navy, "p0", "B: BERTAHAP Rp1.000-2.000", 0, .52, sid, 51.6, .046)
    plate(green, "p1", "LEBIH RINGAN DI AWAL", 0, .44, sid, 55.6, .046)


def s16(n, A_):
    """tapi harga barang bisa ikut naik berkali-kali: jalan UMKM — label harga di depan toko-toko naik tiga kali."""
    sid = "S16"
    info = kota(n)
    hx = info["hero"]["cx"]
    xs = sorted([s["cx"] for s in info["shops"] if s["facing"] < 0 and abs(s["cx"] - hx) < 26],
                key=lambda x: abs(x - hx))[:2]
    xs.sort()
    mx = sum(xs) / len(xs)
    for i, x0 in enumerate(xs):
        x = x0 + (1.4 if x0 < mx else -2.6)
        for j, (tex, t) in enumerate((("tag_beras", None), ("tag_beras2", 57.65), ("tag_beras3", 58.6))):
            tg = G.img_plane(f"tg{i}{j}", tex, h=2.2, loc=(x + .6, Q.ROW_N - 3.4, G0 + 2.6), em=.5)
            if t is None:
                hide(tg, 57.65, sid, 1)
            else:
                f = fr(sid, t)
                key(tg, "scale", 1, (.001,) * 3)
                key(tg, "scale", f - 1, (.001,) * 3)
                key(tg, "scale", f, (1.4, 1.4, 1.4))
                anim(tg, "scale", f, f + 5, (1.4, 1.4, 1.4), (1, 1, 1), "out")
                if j == 1:
                    hide(tg, 58.6, sid, 1)
        ar = SJ.arrow3d(f"ar{i}", (x + .6, Q.ROW_N - 3.45, G0 + 6.2), .8, "bar_r", em=.2)
        pop_in(ar, fr(sid, 57.7 + i * .12), 1.0, 6)
        bob(ar, fr(sid, 57.9), fr(sid, 60.0), .25, 18)
    camera(sid, [(56.98, (mx - 1.5, -22.0, 4.0), -86, 32, 22.0), (59.87, (mx + 1.0, -22.0, 4.0), -94, 30, 21.0)], lens=20)
    plate(red, "p0", "HARGA BARANG IKUT NAIK", 0, .52, sid, 57.3, .05)
    plate(navy, "p1", "BERKALI-KALI", 0, .44, sid, 58.6, .05)


def courier(name, loc, rot_z=0.0):
    mo = R.rider_motor(name, loc, rot_z, "bk_red", "c_navy", "bk_blk")
    mb = W.MB(name + "_box")
    mb.box(-1.55, -.42, 1.05, -.75, .42, 1.85, "q_cream")
    b = mb.build()
    b.parent = mo
    return mo


def s17(n, A_):
    """Buat kamu yang punya usaha, apa pun skenarionya: toko sembako di jalan UMKM — kurir motor berboks berangkat,
    karung & kardus di teras."""
    sid = "S17"
    info = kota(n)
    hx = info["hero"]["cx"]
    c1 = courier("cr1", (hx + 3.0, -24.2, G0), 0.0)
    anim(c1, "location", fr(sid, 60.6), fr(sid, 63.06), (hx + 3.0, -24.2, G0), (hx + 16.0, -29.0, G0), "in")
    c2 = courier("cr2", (hx - 4.0, -23.6, G0), 0.0)
    camera(sid, [(59.87, (hx, -22.0, 3.2), -80, 9, 20.0), (63.06, (hx + 3, -22.0, 3.0), -90, 8, 17.0)])
    plate(gold, "p0", "PUNYA USAHA?", 0, .52, sid, 60.3, .055)


def s18(n, A_):
    """hitung dari sekarang berapa tambahan ongkos kirim dan bahan bakumu dalam sebulan: kartu HITUNG DARI SEKARANG;
    label ONGKIR naik & BAHAN BAKU naik muncul tepat saat disebut; kurir mengisi bensin."""
    sid = "S18"
    info = kota(n)
    hx = info["hero"]["cx"]
    courier("cr2", (hx - 4.0, -23.6, G0), 0.0)
    camera(sid, [(63.06, (hx - 1, -22.0, 3.6), -98, 10, 22.0), (68.27, (hx - 1, -22.0, 3.8), -90, 11, 24.0)])
    c = cpic("hc", "hitung", CAMF, 0, .06, .36, border=.03, em=.85)
    pop_in(c, fr(sid, 63.2), 1.0, 9)
    t1 = cpic("t1", "tag_ongkir", CAMF, -.42, -.3, .065, border=.03, em=.85)
    stamp_in(t1, fr(sid, 65.27), 1.0, 6)
    t2 = cpic("t2", "tag_bahan", CAMF, .38, -.3, .065, border=.03, em=.85)
    stamp_in(t2, fr(sid, 66.3), 1.0, 6)


def s19(n, A_):
    """Kalau memang harus naik, kamu pilih langsung sekali jalan atau bertahap tapi berkali-kali?: papan A & B di
    atas antrean; A berdenyut saat 'langsung', B saat 'bertahap'; kamera naik."""
    sid = "S19"
    info = kota(n)
    set_price(info["spbu"], "q")
    queue_on(info, sid, None, None)
    az = -96
    a = sign_ab("sa", "A", "LANGSUNG", (121.5, -1.0, G0), red, az, 1.0)
    b = sign_ab("sb", "B", "BERTAHAP", (133.5, -1.0, G0), navy, az, 1.0)
    pulse(a, fr(sid, 70.3), fr(sid, 71.6), .12, 10)
    pulse(b, fr(sid, 72.5), fr(sid, 74.2), .12, 10)
    camera(sid, [(68.27, (127.0, 2.0, 6.0), -96, 20, 34.0), (74.59, (125.0, 6.0, 4.0), -100, 24, 58.0)])
    plate(gold, "p0", "KAMU PILIH MANA?", 0, .52, sid, 69.0, .055)


def s20(n, A_):
    """tulis A atau B di komen, sekalian alasannya: kota dari udara dengan SPBU & antrean; kartu komentar mengetik
    (compose)."""
    sid = "S20"
    info = kota(n)
    set_price(info["spbu"], "q")
    queue_on(info, sid, None, None)
    a = sign_ab("sa", "A", "", (121.5, -1.0, G0), red, -96, 1.0)
    b = sign_ab("sb", "B", "", (133.5, -1.0, G0), navy, -96, 1.0)
    camera(sid, [(74.59, (122.0, 8.0, 4.0), -100, 26, 62.0), (77.8, (110.0, 14.0, 4.0), -104, 32, 96.0)])
    plate(red, "p0", "TULIS A ATAU B", 0, .52, sid, 74.75, .055)
    plate(navy, "p1", "DI KOMEN", 0, .44, sid, 75.6, .055)


def s21(n, A_):
    """Follow biar nggak ketinggalan, fren: diorama utuh dari udara — lapangan minyak, kilang, kota, SPBU, laut,
    tanker; kamera mundur."""
    sid = "S21"
    info = kota(n)
    set_price(info["spbu"], "q")
    queue_on(info, sid, None, None)
    camera(sid, [(77.8, (100.0, 0.0, 4.0), -104, 34, 140.0), (80.4, (60.0, 0.0, 4.0), -100, 38, 300.0)])


def _wrap(sid, fn):
    def run(n, A):
        r = fn(n, A)
        cam = bpy.context.scene.camera
        if cam is not None:
            for ob, camf in LOCKED:
                ob.parent = cam
                ob.matrix_parent_inverse = S4.SJ._cam_matrix(camf).inverted()
        LOCKED.clear()
        S4.ROWS.clear()
        S4.STK["bottom"] = .56
        cam.data.clip_end = 4000
        _clear_cam(cam, sid)
        return r
    return run


def _clear_cam(cam, sid, pad=.9):
    """hapus objek statis (pohon, semak, tiang) yang ditembus kamera di sepanjang jalurnya."""
    from bpy_extras import anim_utils
    from mathutils import Vector
    ad = cam.animation_data
    bag = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot) if ad and ad.action else None
    if bag is None:
        return
    fc = {c.array_index: c for c in bag.fcurves if c.data_path == "location"}
    if len(fc) < 3:
        return
    n = int(max(k.co.x for k in fc[0].keyframe_points))
    pts = [Vector([fc[i].evaluate(f) for i in range(3)]) for f in range(1, n + 1)]
    lo = Vector([min(p[i] for p in pts) - 40 for i in range(3)])
    hi = Vector([max(p[i] for p in pts) + 40 for i in range(3)])
    gone = []
    for ob in [o for o in bpy.data.objects if o.parent is None and o.type in ("MESH", "EMPTY") and o != cam]:
        if ob.animation_data or not (lo.x < ob.location.x < hi.x and lo.y < ob.location.y < hi.y):
            continue
        obs = [o for o in [ob] + list(ob.children_recursive) if o.type == "MESH"]
        if not obs or any(o.animation_data for o in obs):
            continue
        cs = [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]
        a = Vector([min(c[i] for c in cs) - pad for i in range(3)])
        b = Vector([max(c[i] for c in cs) + pad for i in range(3)])
        if max(b - a) > 24:
            continue
        if any(a.x < p.x < b.x and a.y < p.y < b.y and a.z < p.z < b.z for p in pts):
            gone.append(ob.name)
            for o in list(ob.children_recursive) + [ob]:
                bpy.data.objects.remove(o, do_unlink=True)
    for ob in [o for o in bpy.data.objects if o.type == "MESH" and "tree" in o.name and not o.animation_data]:
        k = _cut_islands(ob, pts, pad)
        if k:
            gone.append(f"{ob.name}:{k}")
    if gone:
        print(sid, "clear_cam:", gone)


def _cut_islands(ob, pts, pad):
    """hapus pulau-pulau mesh (mis. satu pohon di mesh gabungan) yang ditembus titik kamera."""
    import bmesh
    from mathutils import Vector
    mw = ob.matrix_world
    inv = mw.inverted()
    loc = [inv @ p for p in pts]
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bm.verts.ensure_lookup_table()
    seen = set()
    kill = []
    for v0 in bm.verts:
        if v0.index in seen:
            continue
        isl = [v0]
        seen.add(v0.index)
        i = 0
        while i < len(isl):
            for e in isl[i].link_edges:
                w = e.other_vert(isl[i])
                if w.index not in seen:
                    seen.add(w.index)
                    isl.append(w)
            i += 1
        a = Vector([min(v.co[j] for v in isl) - pad for j in range(3)])
        b = Vector([max(v.co[j] for v in isl) + pad for j in range(3)])
        if any(a.x < p.x < b.x and a.y < p.y < b.y and a.z < p.z < b.z for p in loc):
            kill.append(isl)
    if kill:
        bmesh.ops.delete(bm, geom=[v for isl in kill for v in isl], context="VERTS")
        bm.to_mesh(ob.data)
    bm.free()
    return len(kill)


SCENES = {f"S{i:02d}": _wrap(f"S{i:02d}", globals()[f"s{i:02d}"]) for i in range(1, 22)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
