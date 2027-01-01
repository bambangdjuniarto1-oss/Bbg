"""Dunia PS6: stadion malam gaya GBLA (mangkuk dua tingkat + lintasan atletik + atap cincin), penonton biru, LED keliling, lampu sorot, kota sekitar,
   kembang api, asap, hujan, plus benda: jersey, piala, bintang, bola, magnet, gerbang. Semua dibuat prosedural; ringan untuk Cycles CPU."""
import bpy, bmesh, math, os, random
import numpy as np
from mathutils import Vector, Matrix
import frk_engine as E, frk_mat as FM, frk_props as Q, world_frk as WF
R, TAU = math.radians, math.tau
EXP = 2.5
def ring(off, t, a=47., b=66.):
    """titik superelips pada jarak off dari bibir lapangan"""
    c, s = math.cos(t), math.sin(t); return ((a + off) * math.copysign(abs(c) ** (2 / EXP), c), (b + off) * math.copysign(abs(s) ** (2 / EXP), s))
def ang(k):                                                  # sudut dengan jarak busur kira-kira rata
    return [TAU * i / k for i in range(k)]
def even(off, k):
    P = np.array([ring(off, t) for t in np.linspace(0, TAU, 1441)]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; s = np.linspace(0, d[-1], k, endpoint=False); return np.c_[np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1])], d[-1]
def loft(name, prof, mats, k=160, smooth=True):
    """prof: [(off, z, mat)] -> cincin tertutup mengikuti superelips"""
    bm = bmesh.new(); V = [[bm.verts.new((*ring(o, t), z)) for t in ang(k)] for o, z, _ in prof]
    for j in range(len(prof) - 1):
        for i in range(k): f = bm.faces.new((V[j][i], V[j][(i + 1) % k], V[j + 1][(i + 1) % k], V[j + 1][i])); f.material_index = prof[j][2]; f.smooth = False
    return WF.fin(bm, name, mats)
def tube(bm, a, b, r0, r1, mi=0, n=8):
    """batang lurus tanpa operator bmesh (jauh lebih cepat untuk ratusan batang)"""
    a, b = Vector(a), Vector(b); d = (b - a).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); A, B = ([bm.verts.new(p + (u * math.cos(TAU * i / n) + v * math.sin(TAU * i / n)) * r) for i in range(n)] for p, r in ((a, r0), (b, r1)))
    for i in range(n): f = bm.faces.new((A[i], A[(i + 1) % n], B[(i + 1) % n], B[i])); f.material_index = mi; f.smooth = True
    for c in (A[::-1], B): bm.faces.new(c).material_index = mi
def fbox(bm, c, s, mi=0, rz=0.):
    ca, sa = math.cos(rz), math.sin(rz); V = [bm.verts.new((c[0] + x * s[0] * ca - y * s[1] * sa, c[1] + x * s[0] * sa + y * s[1] * ca, c[2] + z * s[2])) for z in (-.5, .5) for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]
    for q in ((0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)): bm.faces.new([V[i] for i in q]).material_index = mi
def vcol(name, em=.3, rough=.8):
    m, t = FM.new(name)
    if t: a = t.n("Attribute", attribute_name="Col").outputs["Color"]; t.out(Base_Color=a, Roughness=rough, Emission_Color=a, Emission_Strength=em)
    return m
BLUES = [(.02, .10, .62), (.03, .16, .80), (.015, .06, .42), (.05, .24, .95), (.02, .12, .70)]
def people(n, tail, em=.3, jump=.16, seed=3, gap=1.05, every=1, hi=True):
    """penonton = satu mesh per fase (badan + kepala + tangan terangkat), melompat bergantian"""
    rnd = np.random.default_rng(seed); rows = [(1.2 + i * .95, 2.6 + i * .62) for i in range(0, 22, every)] + ([(25.5 + i * .95, 20.2 + i * .80) for i in range(0, 20, every)] if hi else []); P = []
    for o, z in rows:
        L = even(o, 2)[1]; q, _ = even(o, int(L / gap)); q = q[rnd.random(len(q)) < .95]; P.append(np.c_[q + rnd.normal(0, .07, q.shape), np.full(len(q), z)])
    P = np.concatenate(P); ph = rnd.integers(0, 5, len(P)); cube = np.array([(x, y, z) for z in (0, 1) for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))], float); F = np.array([(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)]); obs = []; mat = vcol("penonton", em)
    for h in range(5):
        p = P[ph == h]; m = len(p); an = np.arctan2(p[:, 1], p[:, 0]); s = rnd.uniform(.9, 1.12, m); up = rnd.random(m) < .42
        col = np.array(BLUES)[rnd.integers(0, 5, m)] * rnd.uniform(.6, 1.25, (m, 1)); u = rnd.random(m); col[u < .10] = (.72, .74, .80); col[(u > .10) & (u < .15)] = (.85, .55, .05); skin = np.array([(.33, .17, .09), (.42, .24, .14), (.24, .12, .07)])[rnd.integers(0, 3, m)]
        V, C = [], []
        def add(sz, off, cl, sel=slice(None)):
            pp = p[sel]; ss = s[sel][:, None, None]; c = cube[None] * np.array(sz) + np.array((0, 0, 0)); c = np.repeat(c, len(pp), 0) * ss; a = an[sel]; ca, sa = np.cos(a)[:, None], np.sin(a)[:, None]; lx = c[:, :, 0] + off[0]; ly = c[:, :, 1] + off[1]; w = np.stack([lx * ca - ly * sa, lx * sa + ly * ca, c[:, :, 2] + off[2] * ss[:, :, 0]], -1) + pp[:, None, :]; V.append(w.reshape(-1, 3)); C.append(np.repeat(cl[sel], 5, 0))
        add((.30, .46, .95), (0, 0, .35), col); add((.22, .20, .26), (0, 0, 1.34), skin); add((.12, .12, .62), (-.05, .26, 1.15), col * .9, up); add((.12, .12, .62), (-.05, -.26, 1.15), col * .9, up)
        V = np.concatenate(V); C = np.concatenate(C); nb = len(V) // 8; FF = (F[None] + np.arange(nb)[:, None, None] * 8).reshape(-1, 4); me = bpy.data.meshes.new(f"pn{h}"); me.vertices.add(len(V)); me.vertices.foreach_set("co", V.ravel()); me.loops.add(FF.size); me.loops.foreach_set("vertex_index", FF.ravel()); me.polygons.add(len(FF)); me.polygons.foreach_set("loop_start", np.arange(0, FF.size, 4)); me.update(calc_edges=True)
        a = me.color_attributes.new("Col", "FLOAT_COLOR", "CORNER"); a.data.foreach_set("color", np.repeat(np.c_[C, np.ones(len(C))], 4, 0).ravel()); me.materials.append(mat); o = WF.link(bpy.data.objects.new(f"pn{h}", me)); obs.append(o)
        if jump:
            for f in range(1, n + tail + 3, 3): o.location.z = jump * abs(math.sin(f / 30 * 4.6 + h * 1.25)); o.keyframe_insert("location", frame=f)
    return obs
def pitch():
    m, t = FM.new("rumput")
    if t: c = t.img(Q.tx("lapangan")); g = t.noise(t.pos(), 3.5, 4); c = t.mix(1, c, t.mix(g, (.6, .6, .6, 1), (1.3, 1.3, 1.2, 1)), "MULTIPLY"); t.out(Base_Color=c, Roughness=.75, Emission_Color=c, Emission_Strength=.10, Normal=t.bump(t.noise(t.pos(), 30, 3), .5, .03))
    b = WF.MB(); b.face([(-39, -56.8, 0), (39, -56.8, 0), (39, 56.8, 0), (-39, 56.8, 0)], [(0, 0), (1, 0), (1, 1), (0, 1)]); return b.build("lap", [m])
def goal(y, face=1, x=0., s=1.):
    """gawang + jaring"""
    w, h, d = 3.66 * s, 2.44 * s, 1.8 * s; bm = bmesh.new(); A = [(-w, 0, 0), (-w, 0, h), (w, 0, h), (w, 0, 0)]
    for a, b in zip(A, A[1:]): tube(bm, a, b, .07 * s, .07 * s, 0)
    N = lambda a, b: tube(bm, a, b, .012 * s, .012 * s, 1, 4); k = 16
    for i in range(k + 1): u = -w + 2 * w * i / k; N((u, 0, h), (u, d, h * .9)); N((u, d, h * .9), (u, d, 0))
    for j in range(7): z = h * .9 * j / 6; N((-w, d, z), (w, d, z)); [N((sx, 0, z), (sx, d, z)) for sx in (-w, w)]
    o = WF.fin(bm, "gawang", [FM.solid("tiang_g", "#F4F6F8", .3, coat=.6, em=.3), FM.solid("jaring", "#DDE6F4", .8, em=.25)], (x, y, 0)); o.rotation_euler.z = 0 if face > 0 else math.pi; return o
def ribbon(name, off, z0, z1, img, rep=3, em=2.2, k=240, n=0, sp=.02):
    m, t = FM.new("rb_" + img)
    if t:
        mp = t.n("Mapping"); t.L.new(t.n("UVMap").outputs[0], mp.inputs[0]); x = t.n("TexImage"); x.image = bpy.data.images.load(Q.tx(img), check_existing=True); t.L.new(mp.outputs[0], x.inputs[0]); t.out(Base_Color=(0, 0, 0, 1), Emission_Color=x.outputs[0], Emission_Strength=em)
        for f in (1, n + 60): mp.inputs["Location"].default_value[0] = f * sp / 10; mp.inputs["Location"].keyframe_insert("default_value", index=0, frame=f)
    P, _ = even(off, k); b = WF.MB()
    for i in range(k): p, q = P[i], P[(i + 1) % k]; b.face([(*q, z0), (*p, z0), (*p, z1), (*q, z1)], [(-(i + 1) / k * rep, 0), (-i / k * rep, 0), (-i / k * rep, 1), (-(i + 1) / k * rep, 1)])
    return b.build(name, [m])
def bowl(n, tail=12, crowd=True, em=.30, jump=.16, flood=1., seed=3, near=True, led=2.0):
    """stadion lengkap; lapangan berpusat di (0,0), panjang searah Y"""
    con = FM.solid("beton_st", "#3A4358", .8, noise=.25, nsc=.6); dk = FM.solid("beton_gl", "#161C2C", .7); wh = FM.solid("atap_pt", "#C9D4E8", .45, noise=.1, nsc=.2, em=.05); tr = FM.solid("lintasan", "#8A2F22", .8, noise=.2, nsc=3, em=.04); bl = FM.solid("kursi_b", "#0D3AA8", .6, em=.06)
    b = WF.MB(); b.face([(-600, -600, -.06), (600, -600, -.06), (600, 600, -.06), (-600, 600, -.06)]); b.build("tanah", [dk]); loft("lint", [(-11, -.03, 0), (0, -.02, 0), (0, 2.2, 1), (.6, 2.2, 1)], [tr, FM.solid("dinding_b", "#0A2F96", .5, em=.10)]); pitch(); [goal(y, f) for y, f in ((52.5, 1), (-52.5, -1))]
    pr = []
    for i in range(22): pr += [(.6 + i * .95, 2.2 + i * .62, 0), (.6 + (i + 1) * .95, 2.2 + i * .62, 1)]
    loft("trib1", pr + [(22, 15.6, 2), (22, 19.6, 2), (24.8, 19.6, 2)], [bl, con, dk]); pr = []
    for i in range(20): pr += [(24.8 + i * .95, 19.8 + i * .80, 0), (24.8 + (i + 1) * .95, 19.8 + i * .80, 1)]
    loft("trib2", pr + [(44.5, 36, 2), (46, 47, 2), (47.5, 47, 2), (51, 20, 2), (50, 0, 2)], [bl, con, FM.solid("fasad_st", "#1D2B57", .5, em=.08)])
    loft("atap", [(20, 45.2, 0), (20, 46.4, 0), (34, 50.5, 0), (49, 47.6, 0), (49, 46.6, 1), (34, 49.3, 1), (20, 45.2, 1)], [wh, con]); bm = bmesh.new(); P, _ = even(20.2, 56); O, _ = even(48.6, 56); M_, _ = even(34, 56)
    for p, m, o in zip(P, M_, O): tube(bm, (*p, 46.6), (*m, 53.5), .18, .18, 0, 5); tube(bm, (*m, 53.5), (*o, 47.5), .18, .18, 0, 5); tube(bm, (*m, 53.5), (*m, 50), .15, .15, 0, 5); tube(bm, (*o, 47), (*o, 0), .5, .6, 0, 6)
    WF.fin(bm, "rangka_a", [wh]); bm = bmesh.new(); O2, _ = even(50.9, 96); O3, _ = even(49.3, 200)
    for i, o in enumerate(O2): tube(bm, (*o, 2), (*o, 21 + 9 * abs(math.sin(i * .2))), .22, .22, i % 4 == 0, 4)
    for a, b_ in zip(O3, np.roll(O3, -1, 0)): tube(bm, (*a, 47.9), (*b_, 47.9), .28, .28, 0, 4)
    WF.fin(bm, "neon_luar", [FM.emit("nn2F7BFF", "#2F7BFF", 5), FM.emit("nnFFC22E", "#FFC22E", 5)]); ribbon("led1", 22.0, 16.4, 19.2, "led_keliling", 2, led, n=n); ribbon("led0", -.05, .55, 1.95, "led_keliling", 6, led * .8, n=n, sp=.05)
    if flood:
        bm = bmesh.new(); P, _ = even(19.6, 64)
        for i, p in enumerate(P):
            if i % 8 < 5: a = math.atan2(p[1], p[0]); fbox(bm, (p[0], p[1], 45.6), (.25, 3.2, .9), 0, a)
        WF.fin(bm, "lampu_st", [FM.emit("lampu_st", "#DCE8FF", 26 * flood)])
    L = E.area("lst", (0, 0, 60), (0, 0, 0), 60, 60000 * max(flood, .15), (.72, .82, 1))
    if crowd: people(n, tail, em, jump, seed)
    return L
def city(seed=5, k=1300):
    """kota Bandung malam di sekitar stadion: blok gedung berjendela menyala + lampu jalan + siluet gunung"""
    l = bpy.data.lights.new("bulan", "SUN"); l.energy = .55; l.color = (.45, .62, 1); o = WF.link(bpy.data.objects.new("bulan", l)); o.rotation_euler = (R(50), 0, R(-35)); rnd = random.Random(seed); b = WF.MB(); mt = FM.solid("gunung", "#0B1230", .9); bm = bmesh.new()
    for i in range(k):
        a = rnd.uniform(0, TAU); r = 150 + 1150 * rnd.random() ** .9; x, y = r * math.cos(a), r * math.sin(a); w, d = rnd.uniform(9, 26), rnd.uniform(9, 26); h = rnd.uniform(5, 16) if rnd.random() < .86 else rnd.uniform(22, 70); at = (rnd.random(), rnd.uniform(.35, .8), (rnd.uniform(.10, .22),) * 2 + (rnd.uniform(.2, .34),)); z = -.05
        C = [(x - w / 2, y - d / 2), (x + w / 2, y - d / 2), (x + w / 2, y + d / 2), (x - w / 2, y + d / 2)]
        for p, q, l in ((C[0], C[1], w), (C[1], C[2], d), (C[2], C[3], w), (C[3], C[0], d)): b.face([(*p, z), (*q, z), (*q, h), (*p, h)], [(0, 0), (l, 0), (l, h), (0, h)], at)
        b.face([(*c, h) for c in C], [(0, 0)] * 4, (at[0], 0., at[2]))
    b.build("kota", [FM.facade()])
    for i in range(3800): a = rnd.uniform(0, TAU); r = 128 + 1300 * rnd.random() ** .8; r = r if i % 2 else 128 + round((r - 128) / 60) * 60; fbox(bm, (r * math.cos(a), r * math.sin(a), 6), (1.2, 1.2, 1.2), rnd.choice((0, 0, 1)))
    WF.fin(bm, "lampu_kt", [FM.emit("jalan_k", "#FFB25A", 16), FM.emit("jalan_p", "#CFE0FF", 14)]); g = WF.MB(); k = 120; r0 = random.Random(2); H = [80 + 170 * abs(math.sin(i * .21 + 1)) * (.6 + .4 * math.sin(i * .083)) + r0.uniform(0, 26) for i in range(k)]
    for i in range(k): a, c = TAU * i / k, TAU * (i + 1) / k; g.face([(2300 * math.cos(a), 2300 * math.sin(a), -40), (2300 * math.cos(c), 2300 * math.sin(c), -40), (2300 * math.cos(c), 2300 * math.sin(c), H[(i + 1) % k]), (2300 * math.cos(a), 2300 * math.sin(a), H[i])])
    g.build("gunung", [mt])

# ---------------------------------------------------------------- efek
def _bulb(nm, c, st, r=1.):
    k = "kb_" + nm; me = bpy.data.meshes.get(k)
    if not me: bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r); me = bpy.data.meshes.new(k); bm.to_mesh(me); bm.free(); me.materials.append(FM.emit("kbm_" + nm, c, st))
    return me
def firework(f0, n, c, r, col="#FFD15A", k=90, seed=0, size=.5, rise=12):
    """roket naik lalu mekar; f0 = frame mekar"""
    rnd = random.Random(seed); me = _bulb(col.strip("#"), col, 22); obs = []; c = Vector(c); tr = WF.inst(me, c, size * .8); 
    for f, z in ((max(1, f0 - rise), -r * 2.2), (f0, 0)): tr.location = c + Vector((0, 0, z)); tr.keyframe_insert("location", frame=f)
    for f, h in ((0, True), (max(1, f0 - rise), False), (f0, True)): tr.hide_render = h; tr.keyframe_insert("hide_render", frame=f)
    for i in range(k):
        z = 1 - 2 * (i + .5) / k; a = i * 2.39996 + rnd.uniform(-.1, .1); q = math.sqrt(1 - z * z); d = Vector((q * math.cos(a), q * math.sin(a), z)) * r * rnd.uniform(.82, 1.05); o = WF.inst(me, c, size)
        for f, h in ((0, True), (f0, False), (f0 + 34, True)): o.hide_render = h; o.keyframe_insert("hide_render", frame=f)
        for g in (0, 3, 8, 16, 26, 34): u = 1 - math.exp(-g / 7); o.location = c + d * u + Vector((0, 0, -r * .00045 * g * g)); o.scale = (size * (1 - g / 36) * (1.3 if g < 4 else 1),) * 3; o.keyframe_insert("location", frame=f0 + g); o.keyframe_insert("scale", frame=f0 + g)
def smoke(n, tail, pts, size=6., col=(.25, .5, 1), dens=.5, seed=1):
    """asap suar: beberapa bidang beralfa yang mengembang pelan"""
    rnd = random.Random(seed); m, t = FM.new("asap_%d" % (col[2] * 100))
    if t: x = t.n("TexImage"); x.image = bpy.data.images.load(Q.tx("asap"), check_existing=True); x.extension = "CLIP"; t.out(Base_Color=(*col, 1), Roughness=1, Emission_Color=(*col, 1), Emission_Strength=.5, Alpha=t.m("MULTIPLY", x.outputs[1], dens), Specular_IOR_Level=0)
    for i, p in enumerate(pts):
        o = Q.quad(f"as{i}", 1, 1, m, p); s = size * rnd.uniform(.7, 1.3); d = Vector((rnd.uniform(-1, 1), 0, rnd.uniform(.5, 1.3)))
        for f, u in ((1, 0), (n + tail, 1)): o.location = Vector(p) + d * u * n / 30; o.scale = (s * (1 + u * .5),) * 3; o.rotation_euler.y = rnd.uniform(-.3, .3) + i; [o.keyframe_insert(c, frame=f) for c in ("location", "scale", "rotation_euler")]
        o.visible_shadow = False
def rain(n, tail, c=(0, 0, 0), box=(9, 12, 10), k=900, seed=4):
    rnd = random.Random(seed); bm = bmesh.new()
    for i in range(k): x, y, z = rnd.uniform(-box[0], box[0]), rnd.uniform(-box[1], box[1]), rnd.uniform(0, 2 * box[2]); fbox(bm, (x, y, z), (.010, .010, rnd.uniform(.3, .7)))
    o = WF.fin(bm, "hujan", [FM.solid("air_h", "#BFD4FF", .2, em=.9)], c); me = o.data; q = WF.inst(me, c)
    for p, off in ((o, 0), (q, 2 * box[2])):
        for f in range(1, n + tail + 1): p.location = (c[0], c[1], c[2] - box[2] + (off - 18 * f / 30) % (4 * box[2]) - 2 * box[2]); p.keyframe_insert("location", frame=f)
        p.visible_shadow = False
def disc(r=6.5, h=.5, loc=(0, 0, 0), col="#2F7BFF", col2="#FFC22E"):
    """panggung bundar mengilap dengan dua cincin neon"""
    bm = bmesh.new(); WF.cyl(bm, (0, 0, 0), r, r, h * .55, 96, 0); WF.cyl(bm, (0, 0, h * .55), r * .93, r * .93, h * .45, 96, 0); o = WF.fin(bm, "pg", [FM.solid("pg_gl", "#0A1230", .10, .2, coat=1., noise=.05)], loc)
    for R_, z, c in ((r * 1.002, h * .48, col), (r * .935, h * .97, col2), (r * .6, h + .004, col)):
        b = bmesh.new(); V = [[b.verts.new((q * math.cos(a), q * math.sin(a), z + dz)) for a in ang(96)] for q, dz in ((R_ - .05, 0), (R_ + .03, 0), (R_ + .03, .05), (R_ - .05, .05))]
        for j in range(4):
            for i in range(96): b.faces.new((V[j][i], V[j][(i + 1) % 96], V[(j + 1) % 4][(i + 1) % 96], V[(j + 1) % 4][i]))
        WF.fin(b, "pgn", [FM.emit("nn" + c.strip("#"), c, 5)], loc)
    return o

# ---------------------------------------------------------------- benda
def lathe(name, prof, mat, s=1., loc=(0, 0, 0), k=48):
    bm = bmesh.new(); V = [[bm.verts.new((r * s * math.cos(a), r * s * math.sin(a), z * s)) for a in ang(k)] for r, z in prof]
    for j in range(len(prof) - 1):
        for i in range(k): f = bm.faces.new((V[j][i], V[j][(i + 1) % k], V[j + 1][(i + 1) % k], V[j + 1][i])); f.smooth = True
    return WF.fin(bm, name, [mat], loc)
def trophy(name, s=1., loc=(0, 0, 0)):
    g = FM.solid("piala", "#FFC53A", .14, 1., coat=.6, noise=.04, em=.22); o = lathe(name, [(0, .24), (.16, .24), (.10, .30), (.055, .42), (.06, .52), (.13, .60), (.27, .78), (.36, 1.02), (.40, 1.28), (.425, 1.30), (.425, 1.34), (.38, 1.34), (.33, 1.04), (.20, .78), (0, .70)], g, s, loc)
    b = bmesh.new(); WF.cyl(b, (0, 0, 0), .30, .28, .10, 40, 0); WF.cyl(b, (0, 0, .10), .22, .20, .14, 40, 0); WF.cyl(b, (0, 0, .13), .223, .212, .06, 40, 1)
    for sx in (-1, 1):
        P = [(sx * (.36 + .22 * math.sin(a)), 0, .98 + .24 * math.cos(a)) for a in np.linspace(.1, math.pi * .93, 10)]; [tube(b, p, q, .026, .026, 1, 10) for p, q in zip(P, P[1:])]
    h = WF.fin(b, name + "b", [FM.solid("alas_pl", "#0E1E5A", .15, .3, coat=1.), g]); h.scale = (s,) * 3; h.parent = o; return o
def star(name, r=.5, loc=(0, 0, 0), mat=None, d=.28):
    bm = bmesh.new(); P = [((r if i % 2 == 0 else r * .42) * math.sin(TAU * i / 10), (r if i % 2 == 0 else r * .42) * math.cos(TAU * i / 10)) for i in range(10)]; a, b = bm.verts.new((0, -r * d, 0)), bm.verts.new((0, r * d, 0)); V = [bm.verts.new((x, 0, z)) for x, z in P]
    for i in range(10): bm.faces.new((a, V[i], V[(i + 1) % 10])); bm.faces.new((b, V[(i + 1) % 10], V[i]))
    return WF.fin(bm, name, [mat or FM.solid("bintang", "#FFC22A", .16, .85, coat=.8, noise=.03, em=.5)], loc)
def ball_mesh():
    me = bpy.data.meshes.get("bola")
    if me: return me
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1.); i0 = bmesh.new(); bmesh.ops.create_icosphere(i0, subdivisions=1, radius=1.); C = [v.co.normalized() for v in i0.verts]; i0.free(); me = bpy.data.meshes.new("bola"); S = [(a + b).normalized() for i, a in enumerate(C) for b in C[i + 1:] if a.angle(b) < 1.2]
    for f in bm.faces:
        c = f.calc_center_median().normalized(); f.smooth = True; g = sorted((c.angle(v) for v in C))[:2]; f.material_index = 1 if g[0] < .345 else (2 if abs(g[0] - g[1]) < .022 else 0)
    bm.to_mesh(me); bm.free()
    for m in (FM.solid("bola_p", "#F6F8FC", .28, coat=.6, noise=.03, em=.14), FM.solid("bola_b", "#0E3FC8", .28, coat=.6, em=.1), FM.solid("bola_j", "#8A93A8", .6)): me.materials.append(m)
    return me
def football(loc, r=.11): return WF.inst(ball_mesh(), loc, r, 0, "bola")
def jersey(name, H=5., loc=(0, 0, 0), col="#0F45C8"):
    """kaus bola kosong berbentuk badan (penampang elips), lengan, kerah; asal di tengah bawah, menghadap -Y"""
    m, t = FM.new("kain_jersey")
    if t:
        v = t.n("TexCoord").outputs["Object"]; st = t.n("SeparateXYZ"); t.L.new(v, st.inputs[0]); w = t.m("GREATER_THAN", t.m("SINE", t.m("MULTIPLY", t.m("ADD", st.outputs[2], t.m("MULTIPLY", t.noise(v, .8, 2), .12)), 34 / H * 5)), .55); big = t.noise(v, 1.1, 3); c = t.mix(w, FM.hx(col) + (1,), FM.hx("#0A318F") + (1,)); weave = t.n("TexWave", wave_type="BANDS"); weave.inputs["Scale"].default_value = 40 / H * 5
        t.out(Base_Color=c, Roughness=.62, Sheen_Weight=.35, Emission_Color=c, Emission_Strength=.10, Normal=t.bump(t.m("ADD", t.m("MULTIPLY", big, 1.), t.m("MULTIPLY", weave.outputs[1], .01)), .7, .22))
    wt = FM.solid("putih_k", "#EEF2FA", .6, sheen=.3, em=.12); bm = bmesh.new(); k = 56; Z = [(0, .300, .150), (.015, .303, .155), (.2, .292, .150), (.45, .288, .152), (.66, .312, .158), (.80, .318, .150), (.90, .270, .118), (.955, .185, .095), (.985, .125, .085)]; V = []
    for z, a, b in Z: V.append([bm.verts.new((a * math.cos(u), b * math.sin(u) * (1 + .06 * math.sin(3 * u + z * 9)), z)) for u in ang(k)])
    for j in range(len(Z) - 1):
        for i in range(k): f = bm.faces.new((V[j][i], V[j][(i + 1) % k], V[j + 1][(i + 1) % k], V[j + 1][i])); f.smooth = True; f.material_index = 1 if j == 0 else 0
    for sx in (-1, 1):
        A, B = Vector((sx * .225, 0, .845)), Vector((sx * .50, 0, .56)); d = (B - A).normalized(); up = Vector((0, 1, 0)); sd = d.cross(up); W = []
        for u, r1, r2 in ((0, .115, .105), (.3, .118, .104), (.7, .112, .100), (.93, .108, .098), (.94, .110, .100), (1, .109, .099)): c = A.lerp(B, u); W.append([bm.verts.new(c + sd * r1 * math.cos(q) + up * r2 * math.sin(q)) for q in ang(28)])
        for j in range(5):
            for i in range(28): f = bm.faces.new((W[j][i], W[j][(i + 1) % 28], W[j + 1][(i + 1) % 28], W[j + 1][i])); f.smooth = True; f.material_index = 1 if j >= 3 else 0
    P = [(.118 * math.cos(u), .088 * math.sin(u), .99 - .035 * (1 if math.sin(u) < 0 else 0) * abs(math.sin(u))) for u in ang(28)]; [tube(bm, P[i], P[(i + 1) % 28], .014, .014, 1, 8) for i in range(28)]
    bmesh.ops.scale(bm, vec=(H,) * 3, verts=bm.verts); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return WF.fin(bm, name, [m, wt], loc)
def magnet(name, r=1., loc=(0, 0, 0)):
    bm = bmesh.new(); P = [(r * math.cos(a), 0, r * math.sin(a)) for a in np.linspace(0, math.pi, 49)]; w = r * .30
    def seg(p, q, mi):
        d = (Vector(q) - Vector(p)); M = Matrix.Translation((Vector(p) + Vector(q)) / 2) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4() @ Matrix.Diagonal((w * 2, w * 2, d.length * 1.5, 1)); g = bmesh.ops.create_cube(bm, size=1, matrix=M); [setattr(f, "material_index", mi) for v in g["verts"] for f in v.link_faces]
    for p, q in zip(P, P[1:]): seg(p, q, 0)
    for sx in (-1, 1): seg((sx * r, 0, 0), (sx * r, 0, -r * .55), 0); seg((sx * r, 0, -r * .55), (sx * r, 0, -r * .95), 1)
    return WF.fin(bm, name, [FM.solid("magnet_m", "#D8142C", .2, .2, coat=1., em=.25), FM.solid("magnet_p", "#E8EDF5", .18, .9, em=.15)], loc)
GARM = ("namuhekam_male_polo", "joepal_crude", "male_casualsuit", "toigo_fisherman", "mindfront_kimono"); DYED = set()
def bobotoh():
    """baju semua karakter & figuran dicelup biru"""
    for m in bpy.data.materials:
        if m.name in DYED or not (any(g in m.name for g in GARM) or m.name.startswith("hijab")) or not m.node_tree: continue
        b = next((x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"), None); DYED.add(m.name)
        if not b: continue
        nt = m.node_tree; s = b.inputs["Base Color"]; c = (.02, .11, .62, 1) if "hijab" not in m.name else (.75, .78, .86, 1)
        if s.is_linked:
            src = s.links[0].from_socket; bw = nt.nodes.new("ShaderNodeRGBToBW"); nt.links.new(src, bw.inputs[0]); mr = nt.nodes.new("ShaderNodeMapRange"); nt.links.new(bw.outputs[0], mr.inputs[0]); mr.inputs[1].default_value = 0; mr.inputs[2].default_value = .5; mr.inputs[3].default_value = .45; mr.inputs[4].default_value = 1.5
            mx = nt.nodes.new("ShaderNodeVectorMath"); mx.operation = "SCALE"; mx.inputs[0].default_value = c[:3]; nt.links.new(mr.outputs[0], mx.inputs["Scale"]); nt.links.new(mx.outputs[0], s)
        else: s.default_value = c
