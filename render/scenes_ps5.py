"""Adegan "Bobotoh nonton Persib dari kota mana?" (PS5, Bedah Bisnis — rekap komentar video PS4).
Rumus 3K: KAIL (dari Bojongsoang sampai Washington DC, semua menjawab pertanyaan yang sama; video kemarin ditonton
260 ribu+ orang) -> KEJUTAN (kota dekat: Bojongsoang, Pangalengan, Ciamis ... Papua; kota jauh: Washington DC,
Taoyuan, Lebanon, Afghanistan; komentar paling banyak disukai justru "Jakarta, aing Persib sejak lahir" & "bukan darah
Sunda tapi besar di Bandung, hidupnya Persib") -> PELAJARAN (loyalitas nggak ikut alamat; identitas kuat bisa
diadopsi siapa saja; komunitas yang dihargai akan membalas) -> CTA (kota kamu belum kesebut? tulis di komen; follow).
Dunia: GLOBE 3D (peta dunia Natural Earth) + diorama kota Bandung (world_ps4) + peta Indonesia + panggung biru Persib.
Kartu komentar = potongan tangkapan layar komentar netizen (dibaca dari PSB_TEX, tidak disimpan di repo).

  PSB_TEX=DIR python3 render/scenes_ps5.py -- --scene Q01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]
"""
import json
import math
import os
import random
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_ps4 as S4  # noqa: E402  (helper PS4; TIMELINE-nya ditimpa di bawah)
import scenes_ps3 as S3  # noqa: E402
import scenes_kcf as KC  # noqa: E402
import scenes_tpg as ST  # noqa: E402
import scenes_gok as SG  # noqa: E402
import scenes_ojl as SO  # noqa: E402
import scenes_laundry as LW  # noqa: E402
import lowpoly as lp  # noqa: E402
import world as W  # noqa: E402
import world_gta as G  # noqa: E402
import world_vap as V  # noqa: E402
import world_kcf as WK  # noqa: E402
import world_jbt as WJ  # noqa: E402
import world_psb as P  # noqa: E402
import world_ps3 as WP  # noqa: E402
import world_ps4 as WP4  # noqa: E402
import world_ctd as C  # noqa: E402
import scenes_nkh as K  # noqa: E402
from scenes_nkh import TAIL, anim, key, pop_in  # noqa: E402

TIMELINE = [("Q01", 0.00), ("Q02", 5.15), ("Q03", 12.23), ("Q04", 15.11), ("Q05", 22.29), ("Q06", 28.77),
            ("Q07", 32.34), ("Q08", 35.94), ("Q09", 39.90), ("Q10", 44.07), ("Q11", 48.26), ("Q12", 56.22),
            ("Q13", 62.48), ("Q14", 70.77), ("Q15", 75.16)]
END_T = 76.75
CITY = {"Q03"}
GLOBE = {"Q01", "Q05", "Q14", "Q15"}
MAPS = {"Q04"}
K.TIMELINE, K.END_T, K.CITY = TIMELINE, END_T, CITY | GLOBE | MAPS
G0 = WP.G0
slam, face, pulse = SG.slam, SG.face, SG.pulse
stamp_in, drop = KC.stamp_in, KC.drop
CLAMP = KC.CLAMP
cam_pt, anchor = ST.cam_pt, ST.anchor
gold, navy, crm, wheat = KC.gold, KC.navy, ST.crm, ST.wheat
stage, logo, text3d, pos_badge, blue = S3.stage, S3.logo, S3.text3d, S3.pos_badge, S3.blue
star, mini_crowd, chat_bubble, label, confetti, flashes, shop, jersey = (
    S4.star, S4.mini_crowd, S4.chat_bubble, S4.label, S4.confetti, S4.flashes, S4.shop, S4.jersey)
TEX = os.environ.get("PSB_TEX", "")
LOCKED = S4.LOCKED

lp.PAL.update({"p5_heart": "#E0405E", "p5_bar": "#1F4FD1", "p5_bar2": "#2D6BFF", "p5_grey": "#8A93A6",
               "p5_atm": "#3D7BFF", "p5_truck": "#F2F5FA", "p5_road": "#2A3550", "p5_star": "#DCE6FF"})


def fr(sid, t):
    return K.fr(sid, t)


def camera(sid, keys, **kw):
    return K.camera(sid, keys, **kw)


def n_all(n):
    return n + TAIL


cp, cpic = S4.cp, S4.cpic


def hide(ob, t, sid, dur=5):
    """kecilkan sampai hilang mulai detik t (pasangan pop_in/stamp_in)."""
    f = fr(sid, t)
    s = tuple(ob.scale)
    anim(ob, "scale", f, f + dur, (1, 1, 1), (.001,) * 3, "in")
    return s


def card(name, img, cam, u, v, sid, t, t_out=None, hf=.085):
    """kartu komentar netizen (potongan SS) terkunci di layar; pop masuk + (opsional) hilang."""
    ob = cpic(name, img, cam, u, v, hf, border=.02, em=.85)
    pop_in(ob, fr(sid, t), 1.0, 8)
    if t_out:
        hide(ob, t_out, sid)
    return ob


def heart(name, loc, s=.3, key_="p5_heart", em=2.2):
    mb = W.MB(name)
    pts = []
    for i in range(28):
        a = 2 * math.pi * i / 28
        pts.append((s * 16 * math.sin(a) ** 3 / 16, s * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a)
                                                         - math.cos(4 * a)) / 16))
    mb.prism_y(pts[::-1], -.06 * s * 3, .06 * s * 3, key_)
    ob = mb.build(loc)
    V.glow(ob, {key_: em})
    return ob


def hearts_rise(name, sid, t0, t1, n, area, seed=3, s=.16):
    rnd = random.Random(seed)
    for k in range(n):
        x, y, z = rnd.uniform(area[0], area[2]), area[1], area[3]
        h = heart(f"{name}{k}", (x, y, z), s * rnd.uniform(.7, 1.3))
        f0 = fr(sid, t0 + (t1 - t0) * k / n)
        key(h, "scale", 1, (.001,) * 3)
        key(h, "scale", f0, (.001,) * 3)
        anim(h, "scale", f0, f0 + 5, (.001,) * 3, (1, 1, 1), "back")
        anim(h, "location", f0, f0 + 40, (x, y, z), (x + rnd.uniform(-.5, .5), y, z + rnd.uniform(2.5, 4.0)), "out")
        anim(h, "scale", f0 + 30, f0 + 40, (1, 1, 1), (.001,) * 3, "in")


def stars_bg(name, n=420, r=60.0, seed=11):
    """bintang-bintang kecil di langit gelap (latar globe)."""
    rnd = random.Random(seed)
    mb = W.MB(name)
    for _ in range(n):
        a, b = rnd.uniform(0, 2 * math.pi), rnd.uniform(-.9, .9)
        x, y, z = r * math.cos(a) * math.cos(b), r * math.sin(a) * math.cos(b), r * math.sin(b)
        if y < -10:
            y = abs(y)
        s = rnd.uniform(.05, .14)
        mb.box(x - s, y - s, z - s, x + s, y + s, z + s, "p5_star")
    ob = mb.build()
    V.glow(ob, {"p5_star": 6.0})
    return ob


# ================================================================== GLOBE
R = 6.0


def _xyz(lat, lon, r=R):
    la, lo = math.radians(lat), math.radians(lon)
    return Vector((r * math.cos(la) * math.cos(lo), r * math.cos(la) * math.sin(lo), r * math.sin(la)))


def globe(sid, n):
    """globe 3D bertekstur peta dunia (equirectangular) + atmosfer biru + bintang. Return (root, pos)."""
    CLAMP[0] = None
    WJ.night_light(.25, "#050B1E", .3, "#040917", .6)
    nlon, nlat = 160, 80
    verts, faces, uvs = [], [], []
    for j in range(nlat + 1):
        lat = -90 + 180 * j / nlat
        for i in range(nlon + 1):
            lon = -180 + 360 * i / nlon
            verts.append(tuple(_xyz(lat, lon)))
    for j in range(nlat):
        for i in range(nlon):
            a = j * (nlon + 1) + i
            faces.append((a, a + 1, a + nlon + 2, a + nlon + 1))
            uvs.append([(i / nlon, j / nlat), ((i + 1) / nlon, j / nlat), ((i + 1) / nlon, (j + 1) / nlat),
                        (i / nlon, (j + 1) / nlat)])
    me = bpy.data.meshes.new("globe")
    me.from_pydata(verts, [], faces)
    ul = me.uv_layers.new(name="UV")
    li = 0
    for f in uvs:
        for c in f:
            ul.data[li].uv = c
            li += 1
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(G.img_mat("world_eq", 1.0))
    gl = bpy.data.objects.new("globe", me)
    lp._link(gl)
    # atmosfer: bola sedikit lebih besar, menyala di tepi (fresnel)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=R * 1.035)
    at = bpy.context.active_object
    at.name = "atm"
    bpy.ops.object.shade_smooth()
    m = bpy.data.materials.new("atm")
    m.use_nodes = True
    nt = m.node_tree
    for nd in list(nt.nodes):
        nt.nodes.remove(nd)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = .25
    pw = nt.nodes.new("ShaderNodeMath")
    pw.operation = "POWER"
    pw.inputs[1].default_value = 2.2
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = lp.hex_rgba("#3D7BFF")
    em.inputs["Strength"].default_value = 6.0
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lw.outputs["Facing"], pw.inputs[0])
    nt.links.new(pw.outputs[0], mx.inputs["Fac"])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    at.data.materials.append(m)
    stars_bg("stars")
    WJ.bloom(.7, .5, 1.0)
    pos = json.load(open(os.path.join(TEX, "globe.json"))) if TEX else {}
    return gl, pos


def face_lon(lon):
    """rotasi z globe supaya bujur lon menghadap kamera (-Y)."""
    return math.radians(-90 - lon)


def spin(gl, sid, keys):
    """keys = [(t, lon)], rotasi ditempuh lewat jalur terpendek, ease inout."""
    prev = None
    for k, (t, lon) in enumerate(keys):
        a = face_lon(lon)
        if prev is not None:
            while a - prev > math.pi:
                a -= 2 * math.pi
            while a - prev < -math.pi:
                a += 2 * math.pi
        if k == 0:
            key(gl, "rotation_euler", 1, (0, 0, a))
        else:
            t0 = keys[k - 1][0]
            anim(gl, "rotation_euler", fr(sid, t0), fr(sid, t), (0, 0, prev), (0, 0, a), "inout")
        prev = a


def gpin(gl, name, lat, lon, sid, t, s=.32, key_="psb_blue2"):
    pn = P.map_pin(name, (0, 0, 0), s, key_, 3.5)
    pn.parent = gl
    p = _xyz(lat, lon, R * .995)
    pn.location = p
    pn.rotation_mode = "QUATERNION"
    pn.rotation_quaternion = p.normalized().to_track_quat("Z", "Y")
    pop_in(pn, fr(sid, t), 1.0, 7)
    ro = LW.ring(name + "_r", (0, 0, 0), 1.0, .03, key_ if key_ != "psb_gold" else "psb_gold", 48, 3.0)
    ro.parent = gl
    ro.location = _xyz(lat, lon, R * 1.003)
    ro.rotation_mode = "QUATERNION"
    ro.rotation_quaternion = p.normalized().to_track_quat("Z", "Y")
    f = fr(sid, t)
    key(ro, "scale", 1, (.001,) * 3)
    key(ro, "scale", f, (.001,) * 3)
    anim(ro, "scale", f, f + 18, (.001,) * 3, (1.4, 1.4, 1.4), "out")
    anim(ro, "scale", f + 18, f + 24, (1.4, 1.4, 1.4), (.001,) * 3, "in")
    return pn


def garc(gl, name, a, b, sid, t0, t1, key_="psb_gold"):
    """busur lintas-globe dari a=(lat,lon) ke b, digambar antara t0..t1."""
    va, vb = _xyz(*a, 1.0).normalized(), _xyz(*b, 1.0).normalized()
    om = math.acos(max(-1, min(1, va.dot(vb))))
    pts = []
    for i in range(41):
        u = i / 40
        if om < 1e-4:
            v = va
        else:
            v = (va * math.sin((1 - u) * om) + vb * math.sin(u * om)) / math.sin(om)
        h = R * (1.01 + .32 * om / math.pi * 4 * u * (1 - u))
        pts.append(tuple(v * h))
    rc = P.route_curve(name, pts, key_, .035, 4.0)
    rc.parent = gl
    key(rc.data, "bevel_factor_end", 1, 0.0)
    key(rc.data, "bevel_factor_end", fr(sid, t0), 0.0)
    anim(rc.data, "bevel_factor_end", fr(sid, t0), fr(sid, t1), 0.0, 1.0, "inout")
    return rc


GCAM = ((0, 0, 0), -90, 12, 21.0)


# ================================================================== KAIL
def q01(n, A_):
    """Dari Bojongsoang sampai Washington DC, kalian semua menjawab pertanyaan yang sama: GLOBE malam berbintang
    menghadap Indonesia; pin emas BOJONGSOANG menancap + gelombang cincin; globe berputar kencang ke Amerika sambil
    busur emas melintas dari Bandung ke WASHINGTON DC; pelat DARI BOJONGSOANG / SAMPAI WASHINGTON DC / PERTANYAAN
    YANG SAMA."""
    sid = "Q01"
    gl, pos = globe(sid, n)
    spin(gl, sid, [(0.0, 100.0), (1.3, 107.6), (2.5, -77.0), (5.15, -70.0)])
    gpin(gl, "pb", *pos["BOJONGSOANG"], sid, .46, .42, "psb_gold")
    garc(gl, "ab", pos["BANDUNG"], pos["WASHINGTON DC"], sid, 1.3, 2.4)
    gpin(gl, "pw", *pos["WASHINGTON DC"], sid, 2.35, .42, "psb_gold")
    camera(sid, [(0.0, (0, 0, -1.0), -90, 2, 30.0), (1.2, (0, 0, -.5), -90, 4, 19.5), (2.6, (0, 0, .4), -90, 14, 22.0),
                 (5.15, (0, 0, .4), -90, 16, 20.0)], lens=24)
    camf = ((0, 0, .4), -90, 16, 20.0)
    p0 = cp(navy, "p0", "DARI BOJONGSOANG", camf, -.06, .52, .05)
    stamp_in(p0, fr(sid, .45), 1.0, 6)
    p1 = cp(gold, "p1", "SAMPAI WASHINGTON DC", camf, .05, .4, .052)
    stamp_in(p1, fr(sid, 1.82), 1.0, 6)
    p2 = cp(blue, "p2", "PERTANYAAN YANG SAMA", camf, 0, -.52, .046)
    stamp_in(p2, fr(sid, 3.9), 1.0, 6)
    A_["G"] = (anchor("g_a", (0, 0, 0)), (0, 0, 0))


def q02(n, A_):
    """Di video kemarin yang ditonton lebih dari 260 ribu orang, aku tanya: kalian nonton Persib dari kota mana? HP
    besar memutar video kemarin (Siapa aja yang ngomongin Persib?) + angka penonton menghitung naik (overlay);
    puluhan gelembung komentar menyembur dari HP; tanda tanya emas raksasa; pelat VIDEO KEMARIN / DARI KOTA MANA?"""
    sid = "Q02"
    stage()
    ph = SO.phone("ph", "scr_prev", 5.0, (0, .3, .45), 0.0, sid, 5.2, n, .0, 6.0)
    rnd = random.Random(9)
    for k in range(26):
        x0 = rnd.uniform(-.8, .8)
        chat_bubble(f"bb{k}", (x0, -.2, 2.2), rnd.uniform(.2, .34), sid, 9.7 + .07 * k,
                    key_=("kc_bub", "hd_white", "psb_blue2")[k % 3],
                    dest=(x0 * 3.2 + rnd.uniform(-.4, .4), -.4, 2.6 + rnd.uniform(0, 3.0)), dur=20)
    for k, x in enumerate((-2.25, 2.25)):
        q = text3d(f"q{k}", "?", (x, -.3, 3.0 + .5 * k), 1.5, "psb_gold", 2.5)
        pop_in(q, fr(sid, 10.2 + .15 * k), 1.0, 8)
        anim(q, "rotation_euler", fr(sid, 10.2), n_all(n), (0, 0, -.25), (0, 0, .25), "inout")
    label(navy, "p0", "VIDEO KEMARIN", (0, -1.2, 6.55), .3, sid, 5.33)
    label(gold, "p1", "NONTON PERSIB DARI KOTA MANA?", (0, -1.35, .15), .26, sid, 10.08)
    camera(sid, [(5.15, (0, 0, 3.0), -86, 6, 12.6), (8.5, (0, 0, 3.0), -90, 6, 12.0), (12.23, (0, 0, 2.9), -93, 6, 11.4)],
           lens=24)
    A_["PH"] = (ph["root"], (0, 0, 2.5))


# ================================================================== KEJUTAN: kota dekat
def q03(n, A_):
    """Yang dekat ada Bojongsoang dan Pangalengan: diorama kota Bandung malam; pin emas raksasa BOJONGSOANG di dekat
    GBLA (stadion kandang Persib), kamera menyapu ke selatan ke perbukitan; pin PANGALENGAN; kartu komentar asli
    'aku bobotoh bojongsoang hadir'; pelat YANG DEKAT."""
    sid = "Q03"
    info = S4.kota(n, fw=False)
    sx, sy, _ = info["stadium"]["c"]
    pb = (sx + 46, sy - 30, G0)
    pg = (sx - 60, -236, G0)
    for nm, p, t in (("BOJONGSOANG", pb, 13.03), ("PANGALENGAN", pg, 14.07)):
        pn = P.map_pin("pn" + nm[:3], p, 9.0, "psb_gold", 3.5)
        drop(pn, fr(sid, t), 30.0, 8)
        ro = LW.ring("rg" + nm[:3], (p[0], p[1], p[2] + .5), 1.0, .3, "psb_gold", 64, 3.0)
        f = fr(sid, t + .2)
        key(ro, "scale", 1, (.001,) * 3)
        key(ro, "scale", f, (.001,) * 3)
        anim(ro, "scale", f, f + 22, (.001,) * 3, (30, 30, 1), "out")
        tx = WK._text("tx" + nm[:3], nm, (p[0], p[1] - 6, p[2] + 26), 6.0, "hd_white", 3.0, rot=(math.radians(90), 0, 0),
                      depth=.6)
        pop_in(tx, fr(sid, t + .1), 1.0, 7)
    tgt = (sx - 6, sy - 120, G0)
    camf = (tgt, -96, 42, 210.0)
    camera(sid, [(12.23, (sx + 20, sy - 10, G0 + 10), -84, 36, 170.0), (13.5, (sx + 20, sy - 40, G0), -88, 40, 180.0),
                 (15.11, tgt, -96, 42, 210.0)], lens=24)
    c = card("cb", "cm_bojongsoang", camf, 0, -.42, sid, 13.1)
    p0 = cp(navy, "p0", "YANG DEKAT", camf, 0, .52, .055)
    stamp_in(p0, fr(sid, 12.3), 1.0, 6)
    A_["C"] = (c, (0, 0, 0))


IDN_T = (("CIAMIS", 15.45, "cm_ciamis"), ("CIREBON", 16.21, "cm_cirebon"), ("JAKARTA", 16.99, None),
         ("TANGERANG", 17.55, "cm_tangerang"), ("KEBUMEN", 18.25, "cm_kebumen"), ("BINJAI", 19.01, "cm_binjai"),
         ("PALEMBANG", 19.71, "cm_palembang"), ("TERNATE", 20.47, "cm_ternate"), ("PAPUA", 21.75, "cm_papua"))


def q04(n, A_):
    """lalu Ciamis, Cirebon, Jakarta, Tangerang, Kebumen, Binjai, Palembang, Ternate, sampai Papua: peta Indonesia;
    pin biru menancap TEPAT saat kotanya disebut + busur dari Bandung + nama kota; kartu komentar asli tiap kota
    muncul bergantian di tiga baris (Ciamis hadir bobotoh pisan, cirebonn hadirr, Tangerang hadir, Gombong kebumen,
    binjai hadir, PALEMBANG, Ternate tinggalkan jejak!, Hello Viking papua hadir)."""
    sid = "Q04"
    CLAMP[0] = None
    WJ.night_light(.6, "#0B1430", .4, "#081226", .7)
    gm = W.MB("gnd")
    gm.box(-80, -80, -.4, 80, 80, -.05, "p4_navy")
    gm.build()
    mp = P.map_floor("map", "map_idn5", 15.6, (0, 0, 0), 1.0)
    pos = json.load(open(os.path.join(TEX, "map_idn5.json"))) if TEX else {}

    def at(nm, z=.08):
        u, v = pos[nm]
        return (-mp["w"] / 2 + u * mp["w"], mp["h"] / 2 - v * mp["h"], z)
    WJ.bloom(.6, .5, 1.0)
    bp = P.map_pin("pbd", at("BANDUNG"), .55, "psb_gold", 3.0)
    pop_in(bp, fr(sid, 15.15), 1.0, 7)
    bx, by, _ = at("BANDUNG")
    camf = ((0, -3.1, 0), -90, 68, 12.0)          # jarak pendek: kartu selalu di depan peta walau kamera mendekat
    slot = 0
    shown = []
    for k, (nm, t, img) in enumerate(IDN_T):
        x, y, _ = at(nm)
        pn = P.map_pin(f"pn{k}", (x, y, .08), .4, "psb_blue2", 3.0)
        pop_in(pn, fr(sid, t), 1.0, 7)
        dd = math.hypot(x - bx, y - by)
        hgt = .25 + .22 * dd
        pts = [(bx + (x - bx) * u, by + (y - by) * u, .1 + hgt * 4 * u * (1 - u)) for u in [i / 16 for i in range(17)]]
        rc = P.route_curve(f"ac{k}", pts, "psb_blue2", .024, 3.0)
        key(rc.data, "bevel_factor_end", 1, 0.0)
        key(rc.data, "bevel_factor_end", fr(sid, t - .3), 0.0)
        key(rc.data, "bevel_factor_end", fr(sid, t + .05), 1.0)
        far = dd > 2.2
        lt = WK._text("lt" + nm, nm, (x, y + (.8 if far else -.7) * (1 if k % 2 else -1), .12), .5, "hd_white", 2.5,
                      rot=(0, 0, 0), depth=.03)
        pop_in(lt, fr(sid, t + .05), 1.0, 6)
        if img:
            v = (-.06, -.29, -.52)[slot % 3]
            c = card(f"c{k}", img, camf, 0, v, sid, t + .05)
            shown.append((c, slot))
            if len(shown) > 3:
                hide(shown[-4][0], t - .05, sid, 4)
            slot += 1
    def ct(nm, d=2.6):
        x, y, _ = at(nm)
        return (x, y - d, 0)
    camera(sid, [(15.11, ct("BANDUNG"), -90, 68, 15.0), (16.6, ct("CIREBON"), -90, 68, 13.5),
                 (18.3, ct("KEBUMEN"), -90, 68, 13.5), (19.0, ct("BINJAI"), -90, 66, 14.0),
                 (19.75, ct("PALEMBANG"), -90, 66, 14.0), (20.55, ct("TERNATE"), -90, 66, 14.0),
                 (21.8, ct("PAPUA"), -90, 66, 14.0), (22.29, (0, -3.1, 0), -90, 76, 26.0)], lens=24)
    A_["BD"] = (anchor("bd_a", at("BANDUNG")), (0, 0, 0))


# ================================================================== KEJUTAN: kota jauh
def q05(n, A_):
    """Yang jauh ada Washington DC, Taoyuan di Taiwan, Lebanon, sampai Afghanistan: GLOBE berputar dari kota ke
    kota; busur emas dari Bandung ke tiap kota + pin + gelombang; kartu komentar asli (Washington DC tetap biru, kota
    Taoyuan Taiwan, Afghanistan hadirr); pelat YANG JAUH + nama kota bergantian."""
    sid = "Q05"
    gl, pos = globe(sid, n)
    bd = pos["BANDUNG"]
    stops = (("WASHINGTON DC", 23.59, "cm_washington"), ("TAOYUAN", 24.95, "cm_taoyuan"), ("LEBANON", 26.43, None),
             ("AFGHANISTAN", 27.49, "cm_afghanistan"))
    spin(gl, sid, [(22.29, 107.6), (23.4, -77.0), (24.75, 121.3), (26.2, 35.5), (27.3, 69.2), (28.77, 75.0)])
    gpin(gl, "pbd", *bd, sid, 22.35, .38, "psb_gold")
    camf = ((0, 0, .9), -90, 22, 20.5)
    prev = None
    for k, (nm, t, img) in enumerate(stops):
        la, lo = pos[nm]
        garc(gl, f"ar{k}", bd, (la, lo), sid, t - 1.0, t - .05)
        gpin(gl, f"pn{k}", la, lo, sid, t - .05, .4, "psb_gold")
        pl = cp(gold if k % 2 == 0 else blue, f"nm{k}", nm, camf, 0, -.3, .05)
        stamp_in(pl, fr(sid, t), 1.0, 6)
        nxt = stops[k + 1][1] if k + 1 < len(stops) else None
        if nxt:
            hide(pl, nxt - .1, sid, 4)
        if img:
            c = card(f"c{k}", img, camf, 0, -.45, sid, t + .05)
            if prev is not None:
                hide(prev, t - .05, sid, 4)
            prev = c
    camera(sid, [(22.29, (0, 0, .2), -90, 10, 23.0), (28.77, (0, 0, .9), -90, 22, 20.5)], lens=24)
    p0 = cp(navy, "p0", "YANG JAUH", camf, 0, .52, .055)
    stamp_in(p0, fr(sid, 22.35), 1.0, 6)
    A_["G"] = (anchor("g_a", (0, 0, 0)), (0, 0, 0))


CARDS = ("washington", "sareung", "tangerang_lahir", "ternate", "darah_sunda", "binjai", "bojongsoang", "taoyuan",
         "narasi", "kebumen", "afghanistan", "tangerang", "ciamis", "papua", "wajib_like", "jakarta", "cirebon",
         "palembang")


def q06(n, A_):
    """Itu pun baru dari sebagian komentar yang aku baca: dinding komentar asli bergulir naik terus (dua kolom miring
    seperti layar feed) di panggung; pelat BARU SEBAGIAN / DARI KOMENTAR YANG AKU BACA."""
    sid = "Q06"
    stage()
    f0, f1 = fr(sid, 28.77), n_all(n)
    for k, nm in enumerate(CARDS):
        col = k % 2
        x = -1.25 if col == 0 else 1.25
        z0 = -3.2 + (k // 2) * 1.0 + col * .5
        c = P.photo(f"w{k}", "cm_" + nm, .62, (x, -.2 + .3 * col, z0), (.12 if col == 0 else -.12), em=1.0, border=.03)
        c.rotation_euler.x = math.radians(-8)
        anim(c, "location", f0, f1, (x, -.2 + .3 * col, z0), (x, -.2 + .3 * col, z0 + 4.2), "linear")
    label(navy, "p0", "BARU SEBAGIAN", (0, -1.5, 6.6), .32, sid, 28.8)
    label(gold, "p1", "DARI KOMENTAR YANG AKU BACA", (0, -1.6, .2), .22, sid, 30.4)
    camera(sid, [(28.77, (0, 0, 3.0), -88, 5, 12.2), (32.34, (0, 0, 3.0), -91, 5, 11.2)], lens=24)
    A_["P0"] = (anchor("p0_a", (0, 0, 3.0)), (0, 0, 0))


# ================================================================== paling banyak disukai
BARS = (("?", 109, "psb_gold"), ("SUNDA", 45, "p5_bar"), ("LIKE", 35, "p5_bar"), ("PALEMBANG", 23, "p5_bar"),
        ("TANGERANG", 20, "p5_bar"), ("WASHINGTON", 0, "p5_grey"))


def q07(n, A_):
    """Tapi komentar yang paling banyak disukai justru bukan yang paling jauh: grafik batang jumlah suka komentar
    (data dari kolom komentar): batang emas misteri '?' 109 suka menjulang, batang lain 45/35/23/20, WASHINGTON DC
    (paling jauh) nyaris kosong + tanda silang; hati merah beterbangan; pelat PALING BANYAK DISUKAI / BUKAN YANG PALING
    JAUH."""
    sid = "Q07"
    stage()
    for k, (nm, v, c) in enumerate(BARS):
        x = -2.5 + k * 1.0
        hgt = .12 + 4.0 * v / 109
        mb = W.MB(f"bar{k}")
        mb.box(-.36, -.36, 0, .36, .36, 1.0, c)
        b = mb.build((x, 0, .45))
        V.glow(b, {c: 1.4 if c == "psb_gold" else .8})
        f = fr(sid, 32.6 + .08 * k)
        key(b, "scale", 1, (1, 1, .001))
        key(b, "scale", f, (1, 1, .001))
        anim(b, "scale", f, f + 14, (1, 1, .001), (1, 1, hgt), "out")
        num = text3d(f"nv{k}", "?" if nm == "?" else str(v), (x, -.4, .45 + hgt + .15), .7 if nm == "?" else .26,
                     "psb_gold" if nm == "?" else "hd_white", 2.5)
        pop_in(num, f + 12, 1.0, 6)
        tag = text3d(f"tg{k}", nm if nm != "?" else "", (x, -.42, .62), .11, "hd_white", 2.0)
        pop_in(tag, f + 4, 1.0, 6)
        hh = heart(f"hb{k}", (x, -.42, .45 + hgt + (1.05 if nm == "?" else .62)), .12)
        pop_in(hh, f + 14, 1.0, 6)
    xm = S4.xmark("xw", (2.5, -.6, 1.0), .5, sid, 34.6)
    hearts_rise("hr", sid, 32.8, 35.6, 18, (-2.8, -.6, 2.8, .6), seed=7)
    label(navy, "p0", "PALING BANYAK DISUKAI", (0, -1.2, 6.55), .3, sid, 33.1)
    label(crm, "p1", "BUKAN YANG PALING JAUH", (0, -1.4, -.25), .24, sid, 34.52)
    camera(sid, [(32.34, (0, 0, 2.8), -86, 6, 12.6), (35.94, (0, 0, 2.8), -92, 6, 11.6)], lens=24)
    A_["X"] = (xm, (0, 0, 0))


def q08(n, A_):
    """Komentar itu cuma bilang: Jakarta, aing Persib sejak lahir — kartu komentar asli raksasa (109 suka) muncul
    dengan sorot lampu, mahkota bintang emas, ledakan hati + kilat kamera; pelat KOMENTAR TERATAS / AING PERSIB SEJAK
    LAHIR."""
    sid = "Q08"
    stage()
    camf = ((0, 0, 3.0), -90, 5, 11.6)
    c = cpic("cj", "cm_jakarta", camf, 0, .02, .1, border=.02, em=.85)
    stamp_in(c, fr(sid, 36.0), 1.0, 7, 1.18)
    for k in range(5):
        a = math.pi * (.2 + .15 * k)
        s_ = star(f"cr{k}", (1.6 * math.cos(a), -.6, 4.55 + .55 * math.sin(a)), .18 + .06 * (k == 2))
        pop_in(s_, fr(sid, 36.3 + .05 * k), 1.0, 6)
    hearts_rise("hr", sid, 37.4, 39.8, 22, (-2.6, -.8, 2.6, 1.8), seed=4, s=.2)
    flashes("fl", sid, 36.0, 37.6, 14, (-2.8, -1.0, 1.0, 2.8, -.4, 5.4))
    label(navy, "p0", "KOMENTAR TERATAS", (0, -1.2, 6.55), .3, sid, 35.98)
    label(gold, "p1", "AING PERSIB SEJAK LAHIR", (0, -1.4, .3), .26, sid, 38.24)
    camera(sid, [(35.94, (0, 0, 3.0), -88, 5, 12.4), (39.9, (0, 0, 3.0), -91, 5, 11.6)], lens=24)
    A_["C"] = (c, (0, 0, 0))


def q09(n, A_):
    """Ada juga yang bilang: bukan darah Sunda, tapi besar di Bandung dan hidupnya Persib — kartu komentar asli (45
    suka) + kartu 'Bobotoh mah sareung manah na oge sareng getih na'; jersey Persib berputar di belakang; hati naik;
    pelat BUKAN DARAH SUNDA / HIDUPNYA PERSIB."""
    sid = "Q09"
    stage()
    camf = ((0, 0, 3.0), -90, 5, 11.6)
    j = jersey("js", (0, 1.4, 1.4), .9, "11", sid, 39.95)
    anim(j, "rotation_euler", fr(sid, 39.95), n_all(n), (0, 0, -.5), (0, 0, .5), "inout")
    c1 = cpic("cd", "cm_darah_sunda", camf, 0, .06, .115, border=.02, em=.85)
    stamp_in(c1, fr(sid, 40.5), 1.0, 7, 1.18)
    c2 = card("cs", "cm_sareung", camf, 0, -.2, sid, 42.6, hf=.1)
    hearts_rise("hr", sid, 41.3, 44.0, 16, (-2.6, -.8, 2.6, 1.6), seed=8)
    label(navy, "p0", "BUKAN DARAH SUNDA", (0, -1.2, 6.55), .3, sid, 40.84)
    label(gold, "p1", "HIDUPNYA PERSIB", (0, -1.4, .25), .3, sid, 43.04)
    camera(sid, [(39.9, (0, 0, 3.0), -88, 5, 12.4), (44.07, (0, 0, 3.0), -91, 5, 11.6)], lens=24)
    A_["C"] = (c1, (0, 0, 0))


# ================================================================== PELAJARAN
def q10(n, A_):
    """Buat kamu yang punya usaha, ada 3 pelajaran dari sini: toko biru TOKOMU di panggung + tiga lencana emas 1-2-3
    jatuh berurutan; pelat BUAT YANG PUNYA USAHA / 3 PELAJARAN."""
    sid = "Q10"
    stage()
    so = shop("shop", (0, .7, .45), .95)
    pop_in(so, fr(sid, 44.2), 1.0, 8)
    stx = text3d("sht", "TOKOMU", (0, .6, 2.85), .3, "hd_navy", .4)
    pop_in(stx, fr(sid, 44.3), 1.0, 6)
    for k in range(3):
        bd = pos_badge(f"b{k}", k + 1, (-1.9 + 1.9 * k, -.5, 4.3), .42)
        slam(bd, fr(sid, 46.5 + .2 * k), 10.0, 4.3, 6, 1.0)
    cr = mini_crowd("cr", 18, -2.4, 2.4, -1.0, -.1, .45, .5)
    pop_in(cr, fr(sid, 44.9), 1.0, 8)
    label(navy, "p0", "BUAT YANG PUNYA USAHA", (0, -1.2, 6.55), .28, sid, 44.1)
    label(gold, "p1", "3 PELAJARAN", (0, -1.4, .2), .34, sid, 46.52)
    S4.st_cam(sid, 44.07, 48.26, 2.8, 12.6, (-86, -93))
    A_["SO"] = (so, (0, 0, 1.0))


def truck(name, loc, s=1.0):
    mb = W.MB(name)
    mb.box(-1.0 * s, -.45 * s, .25 * s, .5 * s, .45 * s, 1.3 * s, "p5_truck")
    mb.box(.5 * s, -.45 * s, .25 * s, 1.0 * s, .45 * s, .95 * s, "psb_blue")
    mb.box(.55 * s, -.46 * s, .62 * s, .95 * s, .46 * s, .9 * s, "jb_win")
    for x in (-.6, .65):
        mb.disc_y(x * s, -.47 * s, .22 * s, .22 * s, .06 * s, "p5_road", n=16)
    ob = mb.build(loc)
    return ob


def house(mb, x, y, z, s, key_="roof_orange"):
    mb.box(x - .5 * s, y - .4 * s, z, x + .5 * s, y + .4 * s, z + .7 * s, "p4_shop2")
    mb.prism_x([(y - .5 * s, z + .7 * s), (y + .5 * s, z + .7 * s), (y, z + 1.15 * s)], x - .55 * s, x + .55 * s, key_)


def q11(n, A_):
    """Pertama, loyalitas nggak ikut alamat: pelanggan yang pindah kota tetap mencarimu kalau brandmu sudah jadi
    bagian dirinya — lencana 1; KOTA LAMA (kiri) & KOTA BARU (kanan); truk pindahan melaju; jalur biru menyala dari
    rumah baru kembali ke TOKOMU; kartu komentar asli 'Tinggal ditangerang, lahir diserang Bobotoh luar'; pelat
    LOYALITAS NGGAK IKUT ALAMAT / TETAP MENCARIMU."""
    sid = "Q11"
    stage()
    bd = pos_badge("b1", 1, (-2.2, -.2, 5.6), .42)
    slam(bd, fr(sid, 48.3), 10.0, 5.6, 6, 1.0)
    mb = W.MB("hs")
    for k in range(3):
        house(mb, -2.3 + .5 * (k % 2), .9 - .7 * k, .45, .55, ("roof_red", "roof_orange", "roof_brown")[k])
        house(mb, 2.3 - .5 * (k % 2), .9 - .7 * k, .45, .55, ("roof_blue", "roof_dk", "roof_orange")[k])
    hs = mb.build()
    pop_in(hs, fr(sid, 48.4), 1.0, 8)
    so = shop("shop", (0, 1.3, .45), .6)
    pop_in(so, fr(sid, 48.6), 1.0, 8)
    rd = W.MB("rd")
    rd.box(-3.0, -.95, .45, 3.0, -.55, .5, "p5_road")
    rd.build()
    tr = truck("tr", (-2.6, -.75, .5), .55)
    anim(tr, "location", fr(sid, 50.6), fr(sid, 52.4), (-2.6, -.75, .5), (2.4, -.75, .5), "inout")
    pts = [(2.0 + (0 - 2.0) * u, -.2 + (1.0 + .2) * u, .6 + 1.6 * 4 * u * (1 - u)) for u in [i / 20 for i in range(21)]]
    rc = P.route_curve("ret", pts, "psb_gold", .05, 5.0)
    key(rc.data, "bevel_factor_end", 1, 0.0)
    key(rc.data, "bevel_factor_end", fr(sid, 52.6), 0.0)
    anim(rc.data, "bevel_factor_end", fr(sid, 52.6), fr(sid, 53.6), 0.0, 1.0, "inout")
    for k, (t_, x) in enumerate(((49.0, -2.1), (49.2, 2.1))):
        lb = text3d(f"kl{k}", ("KOTA LAMA", "KOTA BARU")[k], (x, -.5, 2.0), .17, "hd_white", 2.0)
        pop_in(lb, fr(sid, t_), 1.0, 6)
    camf = ((0, 0, 2.8), -90, 6, 11.6)
    card("ct", "cm_tangerang_lahir", camf, 0, -.56, sid, 54.3, hf=.09)
    label(navy, "p0", "LOYALITAS", (.4, -1.2, 6.6), .32, sid, 48.85)
    label(gold, "p1", "NGGAK IKUT ALAMAT", (0, -1.25, 4.85), .26, sid, 49.45)
    label(blue, "p2", "TETAP MENCARIMU", (0, -1.4, 3.75), .22, sid, 52.35)
    S4.st_cam(sid, 48.26, 56.22, 2.8, 12.6, (-86, -93))
    A_["SO"] = (so, (0, 0, 1.0))


def q12(n, A_):
    """Kedua, identitas yang kuat bisa diadopsi siapa saja, nggak harus lahir di tempat yang sama: lencana 2; jersey
    Persib raksasa; orang-orang dari berbagai daerah (warna kulit & rambut beragam) berdatangan memakai biru yang sama;
    kartu komentar asli 'Hello Viking papua hadir :)'; pelat IDENTITAS YANG KUAT / BISA DIADOPSI SIAPA SAJA."""
    sid = "Q12"
    stage()
    bd = pos_badge("b2", 2, (-2.2, -.2, 5.6), .42)
    slam(bd, fr(sid, 56.25), 10.0, 5.6, 6, 1.0)
    j = jersey("js", (0, .9, 1.0), 1.0, "12", sid, 57.0)
    anim(j, "rotation_euler", fr(sid, 57.0), n_all(n), (0, 0, -.4), (0, 0, .4), "inout")
    rnd = random.Random(5)
    for k in range(5):
        mb = W.MB(f"pp{k}")
        for i in range(6):
            C.mini_person(mb, rnd.uniform(-.6, .6), rnd.uniform(-.4, .2), 0, .62, "psb_blue",
                          ("skin1", "skin2")[(i + k) % 2], "hair_blk")
        x = (-2.4, -1.25, 0, 1.25, 2.4)[k]
        ob = mb.build((x, -.6, .45))
        f = fr(sid, 58.3 + .25 * k)
        key(ob, "location", 1, (x * 2.2, -2.6, .45))
        key(ob, "location", f, (x * 2.2, -2.6, .45))
        anim(ob, "location", f, f + 16, (x * 2.2, -2.6, .45), (x, -.6, .45), "out")
    camf = ((0, 0, 2.8), -90, 6, 11.6)
    card("cp", "cm_papua", camf, 0, -.56, sid, 60.5, hf=.09)
    label(navy, "p0", "IDENTITAS YANG KUAT", (.4, -1.2, 6.6), .28, sid, 57.02)
    label(gold, "p1", "BISA DIADOPSI SIAPA SAJA", (0, -1.25, 4.85), .22, sid, 58.72)
    S4.st_cam(sid, 56.22, 62.48, 2.8, 12.6, (-86, -93))
    A_["J"] = (j, (0, 0, 1.5))


def q13(n, A_):
    """Ketiga, komunitas yang dihargai akan membalas — seperti komentar 'Bahas persib wajib like dan komen. Done':
    lencana 3; logo resmi Persib di tengah dikelilingi kerumunan; panah emas dua arah (dihargai -> membalas);
    hati merah mengalir dari kerumunan ke logo; kartu komentar asli 'Narasi keren' lalu 'Bahas persib wajib like dan
    komen'; pelat KOMUNITAS DIHARGAI / AKAN MEMBALAS."""
    sid = "Q13"
    stage()
    bd = pos_badge("b3", 3, (-2.2, -.2, 5.6), .42)
    slam(bd, fr(sid, 62.5), 10.0, 5.6, 6, 1.0)
    lg = logo("lg", 1.5, (0, .4, 2.3), em=1.2)
    pop_in(lg, fr(sid, 62.8), 1.0, 9)
    cr = mini_crowd("cr", 40, -2.6, 2.6, -.8, .6, .45, .55)
    pop_in(cr, fr(sid, 63.3), 1.0, 9)
    for k, (a, b) in enumerate((((-1.4, -.3, 1.4), (-.7, -.3, 2.6)), ((.7, -.3, 2.6), (1.4, -.3, 1.4)))):
        pts = [(a[0] + (b[0] - a[0]) * u, a[1], a[2] + (b[2] - a[2]) * u + .5 * 4 * u * (1 - u))
               for u in [i / 16 for i in range(17)]]
        rc = P.route_curve(f"ar{k}", pts, "psb_gold", .05, 5.0)
        f0 = fr(sid, (63.9, 64.9)[k])
        key(rc.data, "bevel_factor_end", 1, 0.0)
        key(rc.data, "bevel_factor_end", f0, 0.0)
        anim(rc.data, "bevel_factor_end", f0, f0 + 12, 0.0, 1.0, "inout")
    hearts_rise("hr", sid, 64.9, 70.6, 30, (-2.6, -.7, 2.6, .9), seed=2)
    camf = ((0, 0, 2.8), -90, 6, 11.6)
    c1 = card("cn", "cm_narasi", camf, 0, -.56, sid, 64.2, 67.6, hf=.09)
    c2 = cpic("cw", "cm_wajib_like", camf, 0, -.56, .09, border=.02, em=.85)
    stamp_in(c2, fr(sid, 67.8), 1.0, 7, 1.18)
    flashes("fl", sid, 67.8, 69.6, 12, (-2.8, -1.0, .2, 2.8, -.4, 1.6))
    label(navy, "p0", "KOMUNITAS DIHARGAI", (.4, -1.2, 6.6), .28, sid, 63.26)
    label(gold, "p1", "AKAN MEMBALAS", (0, -1.25, 4.85), .28, sid, 64.72)
    S4.st_cam(sid, 62.48, 70.77, 2.8, 12.6, (-86, -93))
    A_["LG"] = (lg, (0, 0, 1.0))


# ================================================================== CTA
def q14(n, A_):
    """Kota kamu belum kesebut? Tulis di komen, nanti kita lengkapi petanya bareng-bareng: GLOBE berputar pelan;
    semua pin kota yang sudah disebut menyala + busur dari Bandung; pin-pin abu bertanda tanya berkedip di tempat yang
    masih kosong; pelat KOTA KAMU BELUM KESEBUT? / TULIS DI KOMEN / LENGKAPI PETANYA."""
    sid = "Q14"
    gl, pos = globe(sid, n)
    bd = pos["BANDUNG"]
    spin(gl, sid, [(70.77, 80.0), (75.16, 125.0)])
    gpin(gl, "pbd", *bd, sid, 70.8, .4, "psb_gold")
    for k, nm in enumerate(("WASHINGTON DC", "TAOYUAN", "LEBANON", "AFGHANISTAN")):
        garc(gl, f"ar{k}", bd, pos[nm], sid, 70.8, 71.6)
        gpin(gl, f"pn{k}", *pos[nm], sid, 71.5, .34, "psb_gold")
    rnd = random.Random(3)
    qs = ((-6.2, 106.8), (1.3, 103.8), (3.1, 101.7), (22.3, 114.2), (35.7, 139.7), (-33.9, 151.2), (51.5, -.1),
          (25.2, 55.3), (21.4, 39.8), (37.6, 127.0), (14.6, 121.0), (-37.8, 145.0), (52.5, 13.4), (24.5, 54.4),
          (-8.6, 115.2), (5.5, 95.3), (-0.9, 119.9), (-5.1, 119.4), (3.6, 98.7), (-2.5, 140.7))
    for k, (la, lo) in enumerate(qs):
        pn = gpin(gl, f"q{k}", la, lo, sid, 72.5 + .06 * k, .26, "p5_grey")
        pulse(pn, fr(sid, 73.4) + 3 * k, n_all(n), .15, 16)
    camera(sid, [(70.77, (0, 0, .4), -90, 10, 22.0), (75.16, (0, 0, .6), -90, 14, 19.5)], lens=24)
    camf = ((0, 0, .6), -90, 14, 19.5)
    p0 = cp(navy, "p0", "KOTA KAMU", camf, -.06, .52, .05)
    stamp_in(p0, fr(sid, 70.8), 1.0, 6)
    p1 = cp(gold, "p1", "BELUM KESEBUT?", camf, .05, .4, .058)
    stamp_in(p1, fr(sid, 71.5), 1.0, 6)
    p2 = cp(blue, "p2", "TULIS DI KOMEN", camf, 0, -.5, .05)
    stamp_in(p2, fr(sid, 72.55), 1.0, 6)
    A_["G"] = (anchor("g_a", (0, 0, 0)), (0, 0, 0))


def q15(n, A_):
    """Follow biar nggak ketinggalan, fren: globe dengan semua pin menyala, kamera mundur; logo resmi Persib
    melayang di depan; tombol + FOLLOW (overlay)."""
    sid = "Q15"
    gl, pos = globe(sid, n)
    bd = pos["BANDUNG"]
    spin(gl, sid, [(75.16, 125.0), (76.75, 150.0)])
    key(gl, "location", 1, (0, 0, 0))
    gpin(gl, "pbd", *bd, sid, 75.0, .4, "psb_gold")
    for k, nm in enumerate(("WASHINGTON DC", "TAOYUAN", "LEBANON", "AFGHANISTAN")):
        garc(gl, f"ar{k}", bd, pos[nm], sid, 74.0, 74.5)
        gpin(gl, f"pn{k}", *pos[nm], sid, 75.0, .34, "psb_gold")
    lg = logo("lg", 4.2, (0, -8.5, 2.0), em=1.3)
    pop_in(lg, fr(sid, 75.2), 1.0, 10)
    camera(sid, [(75.16, (0, 0, .6), -90, 14, 19.5), (76.75, (0, 0, 1.6), -90, 10, 26.0)], lens=24)
    A_["LG"] = (lg, (0, 0, 2.0))


# ------------------------------------------------------------------ bungkus
def _wrap(sid, fn):
    def run(n, A):
        r = fn(n, A)
        if sid not in CITY | GLOBE | MAPS:
            S4.stage_fx(sid, n)
        cam = bpy.context.scene.camera
        if cam is not None:
            for ob, camf in LOCKED:
                ob.parent = cam
                ob.matrix_parent_inverse = S4.SJ._cam_matrix(camf).inverted()
        LOCKED.clear()
        S4.ROWS.clear()
        S4.STK["bottom"] = .56
        return r
    return run


SCENES = {f"Q{i:02d}": _wrap(f"Q{i:02d}", globals()[f"q{i:02d}"]) for i in range(1, 16)}
K.SCENES = SCENES

if __name__ == "__main__":
    K.main()
