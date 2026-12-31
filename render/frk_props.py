"""Properti & pemain frk: mobil, bus, lapak UMKM, baliho LED, ponsel, teks 3D, panggung, studio, karakter mocap, kerumunan."""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector, Matrix, Quaternion
import frk_mat as FM
import world_frk as WF
from world_frk import box, cyl, limb, ball, fin, link, inst
LIB = os.environ.get("FRK_LIB", ""); TEX = os.environ.get("FRK_TEX", ""); FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "PlusJakartaSans-800.ttf")
tx = lambda n: f"{TEX}/{n}.png"
def empty(name, loc=(0, 0, 0), rz=0.):
    o = bpy.data.objects.new(name, None); link(o); o.location = loc; o.rotation_euler.z = rz; o.empty_display_size = .1; return o
def model(n, loc, s=1., rz=0., nm=None):
    """model CC0 Poly Haven -> satu mesh gabungan, lalu di-instance"""
    k = "phm_" + n; me = bpy.data.meshes.get(k)
    if not me:
        p = f"{LIB}/models/{n}/{n}.blend"
        with bpy.data.libraries.load(p) as (a, b): b.objects = a.objects
        obs = [o for o in b.objects if o and o.type == "MESH"]; [link(o) for o in obs]; bpy.context.view_layer.update()
        if n in FIRST: obs = [o for o in obs if FIRST[n] in o.name] or obs
        bm = bmesh.new(); mats = []; dg = bpy.context.evaluated_depsgraph_get()
        uvn = "UVMap"; me = bpy.data.meshes.new(k); uvl = bm.loops.layers.uv.new(uvn)
        for o in obs:
            m = o.evaluated_get(dg).to_mesh(); m.transform(o.matrix_world); base = len(mats); mats += [s.material for s in o.material_slots] or [None]; t = bmesh.new(); t.from_mesh(m); tu = t.loops.layers.uv.active; vm = [bm.verts.new(v.co) for v in t.verts]; t.verts.index_update()
            for f in t.faces:
                try: g = bm.faces.new([vm[v.index] for v in f.verts])
                except ValueError: continue
                g.material_index = base + f.material_index; g.smooth = f.smooth
                if tu:
                    for l, q in zip(g.loops, f.loops): l[uvl].uv = q[tu].uv
            t.free()
        bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in mats]
        for o in b.objects:
            if o: bpy.data.objects.remove(o)
        zs = [v.co for v in me.vertices]; mn = min(v.z for v in zs); cx = (min(v.x for v in zs) + max(v.x for v in zs)) / 2; cy = (min(v.y for v in zs) + max(v.y for v in zs)) / 2; me.transform(Matrix.Translation((-cx, -cy, -mn)))
    return inst(me, loc, s, rz, nm or n)
FIRST = {"book_encyclopedia_set_01": "01", "potted_plant_02": "", "street_lamp_01": ""}

def quad(name, w, h, mat, loc=(0, 0, 0), rz=0., thick=0., two=False):
    """bidang gambar tegak menghadap -Y, asal di tengah bawah"""
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap"); v = [bm.verts.new(p) for p in ((-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h))]; f = bm.faces.new(v)
    for l, q in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = q
    mats = [mat]
    if thick: box(bm, (0, thick / 2 + .006 + thick * .02, h / 2), (w * 1.0 + thick * 1.2, thick, h + thick * 1.2), 1, 0, thick * .2); mats.append(FM.solid("bingkai", "#17181C", .3, .6))
    if two:
        v = [bm.verts.new((x, thick + .02 + thick * .04, z)) for x, z in ((w / 2, 0), (-w / 2, 0), (-w / 2, h), (w / 2, h))]; f = bm.faces.new(v)
        for l, q in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = q
    return fin(bm, name, mats, loc) if not rz else _rz(fin(bm, name, mats, loc), rz)
def _rz(o, a): o.rotation_euler.z = a; return o
def asp(n):
    im = bpy.data.images.load(tx(n), check_existing=True); return im.size[0] / im.size[1]
def pic(name, img, h, loc=(0, 0, 0), rz=0., em=.9, thick=.04, alpha=False, two=False):
    return quad(name, h * asp(img), h, FM.image(f"g_{img}_{em}", tx(img), em, alpha=alpha), loc, rz, 0 if alpha else thick, two)

def text(name, body, size, mat, side=None, ext=.12, bev=.02, loc=(0, 0, 0), rz=0., align="CENTER", space=1.):
    """teks 3D tebal berbevel; muka & sisi beda material"""
    c = bpy.data.curves.new(name, "FONT"); c.body = body; c.font = bpy.data.fonts.load(FONT, check_existing=True); c.size = size; c.extrude = ext * size; c.bevel_depth = bev * size; c.bevel_resolution = 2; c.align_x = align; c.align_y = "BOTTOM_BASELINE"; c.space_character = space; c.materials.append(mat)
    o = link(bpy.data.objects.new(name + "_t", c)); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    me.materials.clear(); me.materials.append(mat); me.materials.append(side or mat)
    me.polygons.foreach_set("material_index", [0 if p.normal.z > .9 else 1 for p in me.polygons]); me.transform(Matrix.Rotation(math.pi / 2, 4, "X")); return _rz(_loc(link(bpy.data.objects.new(name, me)), loc), rz)
def _loc(o, l): o.location = l; return o
def _pal():
    return dict(gold=FM.solid("emas", "#FFC23C", .24, .75, coat=.6, noise=.05, em=.55), white=FM.solid("putih_t", "#F4F2EE", .25, coat=.8, noise=.03, em=.6), pink=FM.emit("neon_pink", "#FF1690", 2.2), cyan=FM.emit("neon_cyan", "#18C8FF", 1.8), yellow=FM.emit("neon_kuning", "#FFC000", 1.7), red=FM.solid("merah_t", "#D3122A", .22, coat=1., em=.5), green=FM.solid("hijau_t", "#12A150", .22, coat=1., em=.45), dark=FM.solid("gelap_t", "#1A1B21", .25, .5, coat=.6), maroon=FM.solid("maroon_t", "#7A102C", .25, coat=.8), chrome=FM.solid("krom", "#C9CDD4", .1, 1.))
def P(k): return _pal()[k]

# ---------------------------------------------------------------- kendaraan
def car_mesh(name, color, kind="suv"):
    me = bpy.data.meshes.get(name)
    if me: return me
    L, W, H = {"suv": (4.4, 1.78, 1.72), "sedan": (4.6, 1.8, 1.45), "van": (4.5, 1.72, 1.86)}[kind]
    prof = {"suv": [(-2.2, .42, .78), (-2.12, .40, .98), (-1.25, .38, 1.08), (-.62, .38, 1.66), (.4, .38, 1.72), (1.6, .38, 1.68), (2.08, .40, 1.12), (2.2, .45, .85)], "sedan": [(-2.3, .40, .66), (-2.2, .36, .82), (-1.1, .34, .96), (-.35, .34, 1.40), (.55, .34, 1.45), (1.35, .34, 1.12), (2.15, .36, 1.02), (2.3, .42, .8)], "van": [(-2.25, .42, .85), (-2.15, .4, 1.05), (-1.6, .38, 1.2), (-.95, .38, 1.80), (.4, .38, 1.86), (1.9, .38, 1.84), (2.15, .4, 1.25), (2.25, .45, .9)]}[kind]
    bm = bmesh.new(); belt = {"suv": 1.06, "sedan": .94, "van": 1.14}[kind]; rows = []
    for i, (x, z0, z1) in enumerate(prof):
        t = W / 2 * (.90 if i in (0, len(prof) - 1) else 1.); top = max(0, z1 - belt); g = t - top * .30; zb = min(z1, belt); ring = [(-t * .92, z0), (-t, z0 + .18), (-t, zb - .1), (-t * .985, zb), (-g, z1 - .03), (-g * .82, z1), (g * .82, z1), (g, z1 - .03), (t * .985, zb), (t, zb - .1), (t, z0 + .18), (t * .92, z0)]; rows.append([bm.verts.new((y, x, z)) for y, z in ring])
    for a, b in zip(rows, rows[1:]):
        for k in range(12): bm.faces.new((a[k], b[k], b[(k + 1) % 12], a[(k + 1) % 12]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.faces.ensure_lookup_table(); gl = []
    for i in range(len(rows) - 1):
        a, b = prof[i], prof[i + 1]
        for k in range(12):
            f = bm.faces[i * 12 + k]; f.smooth = True
            if k in (3, 7) and max(a[2], b[2]) > belt + .3: gl.append(f)
            if k in (5,) and abs(a[2] - b[2]) > .28 and min(a[2], b[2]) > belt - .12: gl.append(f)
    r = bmesh.ops.inset_individual(bm, faces=gl, thickness=.045, depth=-.012)
    for f in gl: f.material_index = 1
    for x in (-1.38, 1.38):
        for s in (-1, 1):
            q = bmesh.ops.create_cone(bm, cap_ends=True, segments=26, radius1=.34, radius2=.34, depth=.24, matrix=Matrix.Translation((s * (W / 2 - .1), x, .34)) @ Matrix.Rotation(math.pi / 2, 4, "Y"))
            for f in {f for v in q["verts"] for f in v.link_faces}: f.material_index = 2
            q = bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=.2, radius2=.2, depth=.262, matrix=Matrix.Translation((s * (W / 2 - .1), x, .34)) @ Matrix.Rotation(math.pi / 2, 4, "Y"))
            for f in {f for v in q["verts"] for f in v.link_faces}: f.material_index = 3
    y0 = prof[0][0]; y1 = prof[-1][0]; zl = prof[1][2] - .17
    for s in (-1, 1): box(bm, (s * W * .36, y0 + .03, zl), (.36, .14, .15), 4, 0, .03); box(bm, (s * W * .38, y1 - .02, zl + .1), (.28, .12, .2), 5, 0, .03); box(bm, (s * (W / 2 + .08), -.72, belt + .08), (.18, .1, .13), 0, 0, .03)
    box(bm, (0, y0 + .02, zl - .12), (W * .5, .12, .16), 2, 0, .02); box(bm, (0, y0 + .0, .5), (W * .3, .06, .12), 3)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in (FM.solid("cat_" + color.strip("#"), color, .28, .35, coat=1., noise=.03), FM.solid("kaca_mobil", "#0C1116", .04, .3, coat=1.), FM.solid("ban", "#121214", .8), FM.solid("velg", "#A9ADB4", .25, 1.), FM.emit("lampu_depan", "#FFF0D2", 16), FM.emit("lampu_rem", "#FF1A12", 7)): me.materials.append(m)
    return me
def bus_mesh():
    me = bpy.data.meshes.get("tj")
    if me: return me
    bm = bmesh.new(); box(bm, (0, 0, 1.75), (2.5, 12, 2.9), 0, 0, .18); box(bm, (0, 0, 2.05), (2.54, 11.2, 1.15), 1, 0, .05); box(bm, (0, -6.0, 2.0), (2.2, .1, 1.5), 1, 0, .05); box(bm, (0, -6.03, 2.95), (1.8, .08, .3), 4); box(bm, (0, 0, .75), (2.53, 11.9, .3), 5, 0, .05)
    for y in (-3.8, 3.6):
        for s in (-1, 1):
            q = bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=.48, radius2=.48, depth=.3, matrix=Matrix.Translation((s * 1.13, y, .48)) @ Matrix.Rotation(math.pi / 2, 4, "Y"))
            for f in {f for v in q["verts"] for f in v.link_faces}: f.material_index = 2
    for s in (-1, 1): box(bm, (s * .95, -6.02, 1.0), (.4, .1, .2), 3)
    me = bpy.data.meshes.new("tj"); bm.to_mesh(me); bm.free()
    for m in (FM.solid("cat_bus", "#E8ECEF", .25, coat=1.), FM.solid("kaca_mobil", "#0C1116", .04, .3, coat=1.), FM.solid("ban", "#121214", .8), FM.emit("lampu_depan", "#FFF0D2", 16), FM.emit("led_bus", "#FFA020", 5), FM.solid("strip_bus", "#1C5FB0", .3, coat=1.)): me.materials.append(m)
    return me
CARC = [("#E9EAEC", "suv"), ("#1B1C20", "suv"), ("#8E1522", "sedan"), ("#B9BDC4", "van"), ("#23426F", "sedan"), ("#D8D9DB", "van"), ("#3C3F45", "sedan"), ("#E2A21B", "van")]
def traffic(n, seed=1, lanes=None, count=46, skip=lambda x, y: False):
    """arus kendaraan mengikuti geometri jalan asli OSM, kecepatan tetap"""
    rnd = random.Random(seed); R = [P for e in WF.load("rd1") if e["tags"]["highway"] in ("primary", "secondary") for P in [[WF.xy(p) for p in e["geometry"]]]]; far = []
    R = [P for P in R if min(math.hypot(*p) for p in P) < 700 and sum(math.dist(a, b) for a, b in zip(P, P[1:])) > 70]
    W = [6. if min(math.hypot(*p) for p in P) < 130 else 2. if min(math.hypot(*p) for p in P) < 330 else .5 for P in R]
    for i in range(int(count * .36)):                                          # putaran Bundaran HI, searah jarum jam (lajur kiri)
        c = rnd.choice(CARC); me = car_mesh(f"mb_{c[0]}_{c[1]}", *c) if rnd.random() > .09 else bus_mesh(); o = inst(me, (0, 0, .15), 1, 0, "mobil"); r = 47.5 + 6. * (i % 4); a0 = math.tau * (i * .6180 + rnd.uniform(-.02, .02)); w = (8.5 + (i % 4)) / r
        for f in range(1, n + 1, 6):
            q = a0 - w * f / 30; x, y = r * math.cos(q), r * math.sin(q); o.location = (x, y, .16); o.rotation_euler.z = q; o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); o.hide_render = skip(x, y); o.keyframe_insert("hide_render", frame=f)
    for i in range(count):
        P = rnd.choices(R, W)[0]; T = sum(math.dist(a, b) for a, b in zip(P, P[1:])); v = rnd.uniform(6, 11); off = rnd.choice((-3.4, 0, 3.2)); s0 = rnd.uniform(0, T); me = bus_mesh() if rnd.random() < .08 else car_mesh("mb_%s_%s" % rnd.choice(CARC)[::1], *CARC[0]) if 0 else None
        if me is None or me.name != "tj": c = rnd.choice(CARC); me = car_mesh(f"mb_{c[0]}_{c[1]}", *c) if rnd.random() > .07 else bus_mesh()
        o = inst(me, (0, 0, .13), 1, 0, "mobil")
        for f in range(1, n + 1, 6):
            d = (s0 + v * f / 30) % T; k = 0
            while k < len(P) - 2 and d > math.dist(P[k], P[k + 1]): d -= math.dist(P[k], P[k + 1]); k += 1
            a, b = Vector(P[k]), Vector(P[k + 1]); u = (b - a).normalized(); q = Vector((-u.y, u.x)); p = a + u * d + q * off; o.location = (p.x, p.y, .13); r = math.atan2(u.y, u.x) + math.pi / 2; pr = o.rotation_euler.z
            while r - pr > math.pi: r -= math.tau
            while r - pr < -math.pi: r += math.tau
            if f > 1 and (Vector(o.location) - far[-1] if far else Vector()).length > 40: o.hide_render = False
            o.rotation_euler.z = r; o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); hid = skip(p.x, p.y); o.hide_render = hid; o.keyframe_insert("hide_render", frame=f)

# ---------------------------------------------------------------- lapak UMKM
def stall(name, img, loc, rz=0., col="#D92B3A", kind=0, lampu=True, seed=0):
    """tenda lapak: rangka, atap kain bergaris, meja/gerobak kayu + etalase kaca, spanduk meme, lampu bohlam, isi dagangan"""
    rnd = random.Random(seed); rt = empty(name, loc, rz); W, D, H = 3.6, 2.6, 2.45
    def lamp():
        l = bpy.data.lights.get("LP_L") or bpy.data.lights.new("LP_L", "AREA"); l.energy = 55; l.color = (1, .72, .42); l.size = 1.6; lo = link(bpy.data.objects.new(name + "_L", l)); lo.location = (0, -.7, H + .1); lo.parent = rt
    if img in LAPAK:
        for me, lc in LAPAK[img]: o = inst(me, lc); o.parent = rt
        if lampu: lamp()
        return rt
    bm = bmesh.new()
    for sx in (-1, 1):
        for sy in (-1, 1): cyl(bm, (sx * (W / 2 - .06), sy * (D / 2 - .06), 0), .03, .03, H, 8, 0)
    NX = 12; g = []                                                      # atap kain lengkung bergaris
    for i in range(NX + 1):
        x = -W / 2 - .2 + (W + .4) * i / NX; row = []
        for j, (y, z) in enumerate(((-D / 2 - .5, H - .16), (-D / 2 - .5, H + .06), (-D / 4, H + .48), (0, H + .72), (D / 4, H + .5), (D / 2 + .2, H + .05))): row.append(bm.verts.new((x, y, z + .025 * math.sin(i * 1.9 + j))))
        g.append(row)
    for i in range(NX):
        for j in range(5): f = bm.faces.new((g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1])); f.material_index = 1 if i % 2 else 2; f.smooth = True
    box(bm, (0, -.55, .45), (3.0, .8, .9), 3, 0, .02); box(bm, (0, -.55, .93), (3.15, .95, .06), 4, 0, .015); box(bm, (0, -.92, .5), (2.9, .03, .5), 4)
    for sx in (-1, 1): cyl(bm, (sx * 1.1, -.3, 0), .02, .02, .2, 8, 0)
    # etalase
    box(bm, (-.85, -.6, 1.30), (1.1, .5, .02), 0); box(bm, (-.85, -.6, 1.66), (1.15, .55, .03), 0)
    for sx in (-1.39, -.31):
        for sy in (-.85, -.35): box(bm, (sx, sy, 1.31), (.025, .025, .7), 0)
    o = fin(bm, name + "_b", [FM.solid("rangka", "#C4C8CE", .3, .9), FM.solid("kain_" + col.strip("#"), col, .85, sheen=.3, bump=.3), FM.solid("kain_putih", "#ECE6DA", .85, sheen=.3, bump=.3), _wood(), FM.solid("meja_top", "#B7BCC2", .25, .8)]); o.parent = rt
    b = quad(name + "_s", 3.4, 1.02, FM.image("g_" + img, tx(img), .75), (0, -D / 2 - .53, H - .02), 0, .03); b.parent = rt; b2 = quad(name + "_s2", 2.7, .5, FM.image("g_" + img, tx(img), .75), (0, -.97, .22)); b2.parent = rt
    bm = bmesh.new(); fc = rnd.choice((["#C8641E", "#E0A12E", "#7E3B16"], ["#D8332E", "#F1C40F", "#5FA83A"], ["#F2E2C4", "#D89A5B", "#9A4A22"], ["#F06292", "#FFD54F", "#8BC34A"]))
    for zz in (.97, 1.32):
        for i in range(13): x = -1.3 + (i % 7) * .15; y = -.72 + (i // 7) * .2; ball(bm, (x + rnd.uniform(-.02, .02), y, zz + .05), rnd.uniform(.05, .07), rnd.randrange(3), (1, 1, .8))
    for i in range(6): cyl(bm, (.0 + i * .2, -.72 + (i % 2) * .22, .96), .035, .045, .14, 12, rnd.randrange(3)); 
    cyl(bm, (1.15, -.5, .96), .2, .23, .24, 20, 3); cyl(bm, (1.15, -.5, 1.2), .23, .06, .06, 20, 3)
    q = fin(bm, name + "_i", [FM.solid("mk" + c.strip("#"), c, .4, coat=.4, sss=.1, noise=.3, nsc=30) for c in fc] + [FM.solid("panci", "#C9CDD2", .18, 1.)]); q.parent = rt
    bm = bmesh.new()
    for i in range(7): x = -1.6 + i * .533; z = H - .12 - .13 * (1 - ((i - 3) / 3) ** 2); ball(bm, (x, -D / 2 - .45, z - .06), .038, 0)
    bl = fin(bm, name + "_l", [FM.emit("bohlam", "#FFC46B", 22)]); bl.parent = rt
    LAPAK[img] = [(c.data, tuple(c.location)) for c in rt.children]
    if lampu: lamp()
    return rt
LAPAK = {}
def _wood():
    m, t = FM.new("kayu_g")
    if t:
        v = t.n("TexCoord").outputs["Object"]; c = t.img(f"{LIB}/tex/wood_table_001_d.jpg", v); x = m.node_tree.nodes[-1]; x.projection = "BOX"; x.projection_blend = .2; t.out(Base_Color=c, Roughness=.5, Coat_Weight=.2)
    return m
def furn(x, y, rz=0., seed=0):
    """meja plastik + kursi"""
    rnd = random.Random(seed); model("round_wooden_table_01", (x, y, .13), .62, rnd.random())
    for k in range(3): a = rz + k * 2.1; model("plastic_monobloc_chair_01", (x + math.cos(a) * .95, y + math.sin(a) * .95, .13), 1, a - math.pi / 2 + rnd.uniform(-.3, .3))
def string_lights(y0, y1, x0, x1, z=5.2, step=7):
    me = bpy.data.meshes.get("lampu_gantung")
    if not me:
        bm = bmesh.new(); P_ = lambda u: (x0 + (x1 - x0) * u, (u > .5) * 0., z - 4.4 * u * (1 - u))
        for i in range(17): p = P_(i / 16); ball(bm, (p[0], 0, p[2] - .06), .05, 0)
        for i in range(16): limb(bm, P_(i / 16), P_((i + 1) / 16), .008, .008, 1, 4)
        for x in (x0, x1): cyl(bm, (x, 0, 0), .05, .04, z + .1, 8, 1)
        o = fin(bm, "lampu_gantung", [FM.emit("bohlam2", "#FFB85A", 20), FM.solid("kabel", "#1A1A1C", .6)]); me = o.data; me.name = "lampu_gantung"; o.location.y = y0; y0 += step
    y = y0
    while y < y1: inst(me, (0, y, 0)); y += step
def led(name, img, w, loc, rz=0., em=1.5, pole=0.):
    h = w / asp(img); o = quad(name, w, h, FM.image(f"led_{img}", tx(img), em, .3), loc, rz, max(.12, w * .02))
    if pole:
        bm = bmesh.new()
        for s in (-1, 1): cyl(bm, (s * w * .3, w * .02, -pole), .22, .22, pole + .2, 12, 0)
        p = fin(bm, name + "_p", [FM.solid("rangka_g", "#3A3D44", .4, .8)]); p.parent = o
    return o
def phone(name, img, h, loc=(0, 0, 0), rz=0., em=1.05):
    """ponsel realistis: bodi titanium membulat, kaca, bezel tipis"""
    w = h * asp(img); rt = empty(name, loc, rz); bm = bmesh.new(); box(bm, (0, .035 * h, h / 2), (w * 1.05, .045 * h, h * 1.025), 0, 0, .017 * h); box(bm, (w * .535, .035 * h, h * .66), (.012 * h, .015 * h, h * .1), 0, 0, .003 * h); b = fin(bm, name + "_b", [FM.solid("titanium", "#23252B", .22, .9, coat=.5)]); b.parent = rt
    m = bmesh.new(); uv = m.loops.layers.uv.new("UVMap"); r = .045 * h; pts = [(sx * (w / 2 - r) + r * math.cos(a), sz * (h / 2 - r) + r * math.sin(a) + h / 2) for sx, sz, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in [math.radians(a0 + k * 11.25) for k in range(9)]]
    f = m.faces.new([m.verts.new((x, .0118 * h, z)) for x, z in pts][::1]); f.normal_update()
    if f.normal.y > 0: f.normal_flip()
    for l in f.loops: l[uv].uv = (l.vert.co.x / w + .5, l.vert.co.z / h)
    s = fin(m, name + "_s", [FM.image(f"hp_{img}", tx(img), em, .06, coat=1.)]); s.parent = rt; rt["scr"] = s.name; return rt

# ---------------------------------------------------------------- pemain (mocap) & kerumunan
def _acts():
    if not bpy.data.actions.get("walk1"):
        with bpy.data.libraries.load(f"{LIB}/motions.blend") as (a, b): b.actions = a.actions
class Actor:
    def __init__(s, ch, act, loc=(0, 0, 0), rz=0., off=0, spd=1., scale=1.):
        _acts()
        with bpy.data.libraries.load(f"{LIB}/chars/{ch}.blend") as (a, b): b.objects = a.objects
        for o in b.objects: link(o)
        s.rig = next(o for o in b.objects if o.type == "ARMATURE"); s.me = next(o for o in b.objects if o.type == "MESH"); s.ac = bpy.data.actions[act]; s.rig.hide_render = True
        for pb in s.rig.pose.bones: pb.rotation_mode = "QUATERNION"
        s.rig.animation_data_create(); n = s.ac["n"]; t = s.rig.animation_data.nla_tracks.new(); off = off % n; st = t.strips.new(act, 1, s.ac)
        st.action_slot = s.ac.slots[0]; st.action_frame_start = 1; st.action_frame_end = n; st.scale = 1 / spd; st.repeat = 30 if s.ac["cyc"] else 3; st.frame_start_ui = 1 - off / spd; st.extrapolation = "HOLD"
        s.rig.location = loc; s.rig.rotation_euler.z = rz; s.rig.scale = (scale,) * 3; s.spd = spd
    def walk(s, n, v=None):
        """maju sesuai kecepatan langkah asli supaya kaki tidak meluncur"""
        v = v or s.ac["speed"] * s.spd * s.rig.scale[0]; d = Vector((math.sin(s.rig.rotation_euler.z), -math.cos(s.rig.rotation_euler.z), 0)); p = s.rig.location.copy()
        for f in (1, n): s.rig.location = p + d * v * (f - 1) / 30; s.rig.keyframe_insert("location", frame=f)
        return s
    def reach(s, side, pt, w=1.):
        """IK tangan ke titik lokal (ruang badan: x kanan-kiri, -y depan)"""
        e = empty(s.rig.name + side + "_ik"); e.parent = s.rig; e.location = pt; c = s.rig.pose.bones[side + "ForeArm"].constraints.new("IK"); c.target = e; c.chain_count = 2; c.influence = w; return e
    def look(s, pt_local): return s
    def hold_phone(s, img, side="Right"):
        sg = -1 if side == "Right" else 1; s.reach(side, (sg * .10, -.34, 1.14)); p = phone(s.rig.name + "_hp", img, .17, (0, 0, 0)); p.parent = s.rig; p.location = (sg * .06, -.38, 1.15); p.rotation_euler = (math.radians(-28), 0, math.pi); return p

def crowd_lib():
    return f"{LIB}/crowd.blend"
def crowd(pts, n, seed=0, walk=True, chars=None, scale=1.):
    """pts: [(x, y, rz)] -> figuran; jalan (tukar 8 fase mesh) atau berdiri"""
    rnd = random.Random(seed); chars = chars or ["bapak", "abang", "mas", "ojol", "kaos", "ibu", "neng", "cewek", "kantor"]; want = set(); L = []
    for x, y, rz in pts:
        c = rnd.choice(chars); w = walk if isinstance(walk, bool) else rnd.random() < walk; L.append((c, w, x, y, rz)); want |= {f"cw_{c}_{k}" for k in range(8)} if w else {f"ci_{c}_{k}" for k in range(3)}
    need = [w for w in want if w not in bpy.data.meshes]
    if need:
        with bpy.data.libraries.load(crowd_lib()) as (a, b): b.meshes = [m for m in a.meshes if m in need]
    for c, w, x, y, rz in L:
        me = bpy.data.meshes[f"cw_{c}_0" if w else f"ci_{c}_{rnd.randrange(3)}"]; o = inst(me, (x, y, .13), rnd.uniform(.96, 1.05) * scale, rz, "figuran")
        if w:
            ph = rnd.uniform(0, 8); T = me["period"]; v = me["speed"]; CR.append((o, c, ph, T)); d = Vector((math.sin(rz), -math.cos(rz), 0)); p = o.location.copy()
            for f in (1, n): o.location = p + d * v * (f - 1) / 30; o.keyframe_insert("location", frame=f)
        else: 
            for f in range(1, n + 12, 12): o.rotation_euler.z = rz + .08 * math.sin(f * .08 + x * 3); o.keyframe_insert("rotation_euler", frame=f)
    if _swap not in bpy.app.handlers.frame_change_pre: bpy.app.handlers.frame_change_pre.append(_swap)
CR = []
def _swap(sc, dg=None):
    for o, c, ph, T in CR: o.data = bpy.data.meshes[f"cw_{c}_{int((sc.frame_current / T * 8 + ph) % 8)}"]

def bake_crowd(out):
    """bakar 8 fase jalan + 3 pose diam per karakter ke satu pustaka"""
    keep = set(); W = {"bapak": "walk1", "abang": "walk4", "mas": "walk3", "ojol": "walk2", "kaos": "walk4", "ibu": "walk2", "neng": "walk1", "cewek": "walk3", "kantor": "walk4", "bos": "walk1"}
    for c, a in W.items():
        s = Actor(c, a); s.rig.animation_data_clear(); s.rig.animation_data_create()
        dm = s.me.modifiers.new("d", "DECIMATE"); dm.ratio = .38; bpy.context.view_layer.objects.active = s.me; bpy.ops.object.select_all(action="DESELECT"); s.me.select_set(True); bpy.ops.object.modifier_move_to_index(modifier="d", index=0); bpy.ops.object.modifier_apply(modifier="d")
        def snap(act, f, nm):
            s.rig.animation_data.action = bpy.data.actions[act]; s.rig.animation_data.action_slot = s.rig.animation_data.action.slots[0]; bpy.context.scene.frame_set(int(f), subframe=f % 1); me = bpy.data.meshes.new_from_object(s.me.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.name = nm; keep.add(me); return me
        n = s.ac["n"] - 1
        for k in range(8): m = snap(a, 1 + n * k / 8, f"cw_{c}_{k}"); m["period"] = n; m["speed"] = s.ac["speed"]
        for k, (ac, f) in enumerate((("talk1", 60 + hash(c) % 7 * 30), ("wave1", 30), ("talk2", 150))): snap(ac, f, f"ci_{c}_{k}")
    for im in bpy.data.images:
        if im.size[0] > 512: im.scale(512, 512 * im.size[1] // im.size[0]); im.pack()
    bpy.data.libraries.write(out, keep, fake_user=True, compress=True); print("CROWD", len(keep))
if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True); bake_crowd(crowd_lib())
