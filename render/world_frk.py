"""Diorama Jakarta Pusat 1:1 dari data OpenStreetMap (c) OpenStreetMap contributors: Bundaran HI, Thamrin, Sudirman, Monas.
   FRK_LIB=.../lib python3 render/world_frk.py OUT.blend      asal = tengah Bundaran HI, x timur, y utara, 1 = 1 m"""
import bpy, bmesh, json, math, os, random, sys
import numpy as np
from mathutils import Vector, Matrix
from mathutils.geometry import tessellate_polygon
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import frk_mat as FM
LIB = os.environ["FRK_LIB"]; LA0, LO0 = -6.19497, 106.82306; KX, KY = 111320 * math.cos(math.radians(LA0)), 110574
X0, X1, Y0, Y1 = -900, 900, -900, 2560
CEN = (-3, 0)
def xy(p): return ((p["lon"] - LO0) * KX, (p["lat"] - LA0) * KY)
def load(f): return json.load(open(f"{LIB}/osm/{f}.json"))["elements"]
def link(o): bpy.context.scene.collection.objects.link(o); return o

class MB:
    """penampung poligon -> satu mesh, dgn UV & atribut per muka"""
    def __init__(s): s.v, s.f, s.uv, s.a, s.mi = [], [], [], [], []
    def face(s, P, uv=None, at=(0, 0, (1, 1, 1)), mi=0):
        i = len(s.v); s.v += P; s.f.append(tuple(range(i, i + len(P)))); s.uv += uv or [(p[0], p[1]) for p in P]; s.a.append(at); s.mi.append(mi)
    def build(s, name, mats, smooth=False):
        me = bpy.data.meshes.new(name); me.from_pydata(s.v, [], s.f); uv = me.uv_layers.new(name="UVMap"); uv.data.foreach_set("uv", np.array(s.uv, "f").ravel())
        for n, k in (("seed", 0), ("win", 1)):
            me.attributes.new(n, "FLOAT", "FACE").data.foreach_set("value", np.array([a[k] for a in s.a], "f"))
        me.attributes.new("tint", "FLOAT_COLOR", "FACE").data.foreach_set("color", np.array([(*a[2], 1) for a in s.a], "f").ravel())
        me.polygons.foreach_set("material_index", s.mi)
        for m in mats: me.materials.append(m)
        if smooth: me.shade_smooth()
        return link(bpy.data.objects.new(name, me))

def clean(P):
    if math.dist(P[0], P[-1]) < .05: P = P[:-1]
    Q = [p for i, p in enumerate(P) if math.dist(p, P[i - 1]) > .12]
    if len(Q) < 3: return None
    A = sum(Q[i - 1][0] * Q[i][1] - Q[i][0] * Q[i - 1][1] for i in range(len(Q))) / 2
    return (Q if A > 0 else Q[::-1]), abs(A)

WALLS = ["#C9C2B4", "#B9B4AA", "#D8D2C4", "#A9A79F", "#CDBFA6", "#BFC4C6", "#8F9396", "#D9CDB8", "#B5A48C", "#E0DCD2"]
HOUSE = ["#D9D2BF", "#CFC3A8", "#E2DDD0", "#B9C2B8", "#C8B092", "#D8C6B4", "#A8B6BC", "#E6DAC0"]
TILE = ["#8E4A32", "#7B3F2C", "#9A5538", "#6E4335", "#84513C", "#5F4A44", "#A0603F", "#6B6F72"]
GLASS = ["#5F6E78", "#7B868C", "#4C5A66", "#8C8F8E", "#5C6A62", "#A09A8E"]

def buildings():
    rnd = random.Random(7); T = MB(); R = MB(); n = 0; tops = []
    for e in load("b"):
        g = e.get("geometry") or next((m["geometry"] for m in e.get("members", []) if m.get("role") == "outer" and m.get("geometry")), None)
        if not g or len(g) < 4: continue
        c = clean([xy(p) for p in g])
        if not c: continue
        P, A = c; cx, cy = sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P); t = e.get("tags", {})
        if not (X0 + 12 < cx < X1 - 12 and Y0 + 12 < cy < Y1 - 12) or t.get("building") in ("roof", "bridge") or t.get("bridge") or "Halte" in t.get("name", "") or math.hypot(cx, cy) < 72: continue
        if any(not (X0 < p[0] < X1 and Y0 < p[1] < Y1) for p in P): continue
        try: h = float(str(t.get("height", "")).replace("m", "").strip())
        except ValueError: h = 0
        try: lv = float(t.get("building:levels", 0))
        except ValueError: lv = 0
        h = h or lv * 3.7 or (rnd.uniform(4.2, 7.5) if A < 260 else rnd.uniform(7, 14) if A < 900 else rnd.uniform(12, 22) if A < 3000 else rnd.uniform(18, 30))
        if t.get("name") == "Monumen Nasional" or t.get("man_made") == "obelisk": continue
        z0 = 0
        try: z0 = float(str(t.get("min_height", 0)).replace("m", ""))
        except ValueError: pass
        s = rnd.random(); n += 1; house = h < 9.5 and A < 420
        if h > 60: win, col = rnd.uniform(.80, .94), FM.hx(rnd.choice(GLASS + WALLS[:3]))
        elif h > 14: win, col = rnd.uniform(.5, .82), FM.hx(rnd.choice(WALLS))
        else: win, col = rnd.uniform(.30, .42), FM.hx(rnd.choice(HOUSE))
        at = (s, win, col); u = rnd.uniform(0, 40) // 1
        for i in range(len(P)):
            a, b = P[i], P[(i + 1) % len(P)]; L = math.dist(a, b)
            T.face([(*a, z0), (*b, z0), (*b, h), (*a, h)], [(u, 0), (u + L, 0), (u + L, h - z0), (u, h - z0)], at); u += L
        tl = (s, 0, FM.hx(rnd.choice(TILE)))
        if house and len(P) == 4:                                            # atap limas kampung
            l0, l1 = math.dist(P[0], P[1]), math.dist(P[1], P[2]); Q = P if l0 >= l1 else P[1:] + P[:1]; w, L = min(l0, l1), max(l0, l1)
            ov = .5; C = Vector((cx, cy)); E = [C + (Vector(p) - C) * (1 + ov / max(3, w / 2)) for p in Q]; hr = h + w * rnd.uniform(.24, .34)
            m1, m2 = (E[0] + E[3]) / 2, (E[1] + E[2]) / 2; d = (m2 - m1); k = min(.42, w * .45 / max(L, .1)); r1, r2 = m1 + d * k, m2 - d * k
            pt = lambda v, z: (v.x, v.y, z)
            for q in ([pt(E[0], h), pt(E[1], h), pt(r2, hr), pt(r1, hr)], [pt(E[2], h), pt(E[3], h), pt(r1, hr), pt(r2, hr)], [pt(E[1], h), pt(E[2], h), pt(r2, hr)], [pt(E[3], h), pt(E[0], h), pt(r1, hr)]):
                b0 = Vector(q[0][:2]); dx = (Vector(q[1][:2]) - b0).normalized(); R.face(q, [((Vector(p[:2]) - b0).dot(dx), (Vector(p[:2]) - b0).cross(dx) * -1) for p in q], tl)
        else:
            tr = tessellate_polygon([[Vector((*p, 0)) for p in P]]); gc = (s, 0, FM.hx("#6F7072" if rnd.random() < .7 else "#8A8780"))
            for q in tr:
                q = [P[i] for i in q]
                if (q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[1][1] - q[0][1]) * (q[2][0] - q[0][0]) < 0: q = q[::-1]
                R.face([(*p, h) for p in q], None, gc)
            if h > 20 and A > 350:                                           # ruang mesin/AC di atap
                for _ in range(rnd.randint(2, 6)):
                    f = rnd.uniform(.0, .45); p = P[rnd.randrange(len(P))]; bx, by = cx + (p[0] - cx) * f, cy + (p[1] - cy) * f; w, d, hh = rnd.uniform(2, 7), rnd.uniform(2, 7), rnd.uniform(1.5, 4.5)
                    B = [(bx - w / 2, by - d / 2), (bx + w / 2, by - d / 2), (bx + w / 2, by + d / 2), (bx - w / 2, by + d / 2)]
                    for i in range(4): R.face([(*B[i], h), (*B[(i + 1) % 4], h), (*B[(i + 1) % 4], h + hh), (*B[i], h + hh)], None, gc)
                    R.face([(*b, h + hh) for b in B], None, gc)
            if h > 90: tops.append((cx, cy, h, A))
    T.build("gedung", [FM.facade()]); R.build("atap", [FM.roofs()]); print("gedung", n, "menara", len(tops)); return tops

def ribbon(mb, P, w, z, mi=0, closed=False):
    n = len(P); O = []
    for i in range(n):
        a, b = Vector(P[max(0, i - 1)]), Vector(P[min(n - 1, i + 1)]); d = (b - a)
        if d.length < 1e-4: d = Vector((1, 0))
        d.normalize(); q = Vector((-d.y, d.x)); p = Vector(P[i])
        k = 1
        if 0 < i < n - 1:
            d1 = (Vector(P[i]) - Vector(P[i - 1])).normalized(); k = 1 / max(.6, abs(q.dot(Vector((-d1.y, d1.x)))))
        O.append((p + q * w / 2 * k, p - q * w / 2 * k))
    for i in range(n - 1):
        a, b = O[i], O[i + 1]; q = [a[1], b[1], b[0], a[0]]
        for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):                  # selalu menghadap atas (tikungan tajam bisa terlipat)
            c = (t[1] - t[0]).cross(t[2] - t[0])
            if abs(c) > 1e-5: mb.face([(*p, z) for p in (t if c > 0 else t[::-1])], None, (0, 0, (1, 1, 1)), mi)

inside = lambda p, m=0: X0 + m < p[0] < X1 - m and Y0 + m < p[1] < Y1 - m
def clip(P):
    out, cur = [], []
    for i, p in enumerate(P):
        q = p
        if inside(p, 2):
            if not cur and i: cur.append(edge(p, P[i - 1]))
            cur.append(q)
        elif cur: cur.append(edge(cur[-1], p)); out.append(cur); cur = []
    if cur: out.append(cur)
    return [c for c in out if len(c) > 1]
def edge(a, b):
    lo, hi = 0, 1
    for _ in range(14):
        m = (lo + hi) / 2; q = (a[0] + (b[0] - a[0]) * m, a[1] + (b[1] - a[1]) * m); lo, hi = (m, hi) if inside(q, 1) else (lo, m)
    return (a[0] + (b[0] - a[0]) * lo, a[1] + (b[1] - a[1]) * lo)
def dense(P, st):
    out = [P[0]]
    for a, b in zip(P, P[1:]):
        k = max(1, int(math.dist(a, b) // st)); out += [(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k) for i in range(1, k + 1)]
    return out

ROADS = []
def roads():
    A = MB(); W = {"primary": 3.6, "secondary": 3.5, "tertiary": 3.4, "primary_link": 3.6, "tertiary_link": 3.4, "secondary_link": 3.4}
    for e in load("rd1"):
        t = e["tags"]; k = t["highway"]
        try: ln = float(t.get("lanes", 2))
        except ValueError: ln = 2
        w = ln * W.get(k, 3.4) + 1.2
        for P in clip([xy(p) for p in e["geometry"]]):
            z = .10 + (.03 if k == "primary" else .02 if k == "secondary" else .01) + (len(ROADS) % 11) * .0011; ribbon(A, P, w + 5.5, .05 + z * .1, 1); ribbon(A, P, w, z, 0); ROADS.append((k, P, w, ln, t))
            if k == "primary" and t.get("tunnel") is None and not t.get("junction") and "link" not in k and min(math.hypot(*q) for q in P) > 66:
                D = dense(P, 3)
                for l in range(1, int(ln)):
                    off = -w / 2 + .6 + l * (w - 1.2) / ln
                    for i in range(0, len(D) - 1, 3):
                        a, b = Vector(D[i]), Vector(D[i + 1]); d = (b - a)
                        if d.length < .5: continue
                        d.normalize(); q = Vector((-d.y, d.x)); ribbon(A, [tuple(a + q * off), tuple(b + q * off)], .16, z + .012, 2)
                for sg in (-1, 1):
                    O = []
                    for i in range(len(P)):
                        a, b = Vector(P[max(0, i - 1)]), Vector(P[min(len(P) - 1, i + 1)]); d = (b - a).normalized(); O.append(tuple(Vector(P[i]) + Vector((-d.y, d.x)) * sg * (w / 2 - .45)))
                    if "link" not in k: ribbon(A, O, .14, z + .011, 2)
    for e in load("rd2"):
        for P in clip([xy(p) for p in e["geometry"]]): ribbon(A, P, 5.2 if e["tags"]["highway"] == "residential" else 3.6, .078 + (len(ROADS) % 11) * .001, 3); ROADS.append(("small", P, 4, 1, {}))
    N = 96                                                                  # aspal mulus bundaran + marka lingkaran
    for i in range(N):
        a, b = i * math.tau / N, (i + 1) * math.tau / N; q = lambda r, t, z: (CEN[0] + r * math.cos(t), CEN[1] + r * math.sin(t), z)
        A.face([q(43, a, .15), q(72, a, .15), q(72, b, .15), q(43, b, .15)], None, (0, 0, (1, 1, 1)), 0)
        for r in (50, 57, 64):
            if i % 2: A.face([q(r, a, .165), q(r + .2, a, .165), q(r + .2, b, .165), q(r, b, .165)], None, (0, 0, (1, 1, 1)), 2)
    line = FM.solid("marka", "#D9D6CC", .55, noise=.35, nsc=3)
    A.build("jalan", [FM.pbr("aspal", "asphalt_02", 4, "#8C8E94", wet=.55), FM.pbr("trotoar", "concrete_pavers_02", 2.4, "#CFC8BC", wet=.25), line, FM.pbr("aspal2", "asphalt_04", 4, "#8A8782", wet=.2)])

def poly(mb, P, z, mi=0):
    c = clean(P)
    if not c: return
    P = c[0]
    for q in tessellate_polygon([[Vector((*p, 0)) for p in P]]): 
        q = [P[i] for i in q]
        if (q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[1][1] - q[0][1]) * (q[2][0] - q[0][0]) < 0: q = q[::-1]
        mb.face([(*p, z) for p in q], None, (0, 0, (1, 1, 1)), mi)

def tree_mesh(name, seed, h=9., r=3.6, n=5200, palm=False):
    rnd = random.Random(seed); bm = bmesh.new(); lf = []
    def tube(a, b, r0, r1, mi=0):
        d = (b - a); q = d.to_track_quat("Z", "Y"); ra = [bm.verts.new(a + q @ Vector((math.cos(k * 1.047) * r0, math.sin(k * 1.047) * r0, 0))) for k in range(6)]; rb = [bm.verts.new(b + q @ Vector((math.cos(k * 1.047) * r1, math.sin(k * 1.047) * r1, 0))) for k in range(6)]
        for k in range(6): bm.faces.new((ra[k], ra[(k + 1) % 6], rb[(k + 1) % 6], rb[k])).material_index = mi
    def leaf(c, dr, up, L, w):
        s = dr.cross(up)
        if s.length < 1e-3: return
        s.normalize(); bm.faces.new([bm.verts.new(p) for p in (c, c + dr * L * .5 + s * w, c + dr * L, c + dr * L * .5 - s * w)]).material_index = 1 + (rnd.random() < .35)
    if palm:
        tp = Vector((.3, .1, h)); tube(Vector(), Vector((.1, 0, h * .5)), .24, .19); tube(Vector((.1, 0, h * .5)), tp, .19, .16)
        for k in range(17):
            a = k * 2.399; el = rnd.uniform(-.1, 1.1); p = tp.copy(); d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
            for j in range(16):
                q = p + d * .24; side = d.cross(Vector((0, 0, 1))).normalized()
                for sg in (-1, 1): leaf(p, (side * sg + d * .7 - Vector((0, 0, .35))).normalized(), Vector((0, 0, 1)), 1.0 * (1 - abs(j - 7) / 12), .05)
                p = q; d = (d - Vector((0, 0, .085))).normalized()
    else:
        tube(Vector(), Vector((0, 0, h * .42)), .3, .2); C = []
        for k in range(rnd.randint(9, 13)):
            a = k * 2.399; R = r * math.sqrt(rnd.uniform(.05, .75)); c = Vector((math.cos(a) * R, math.sin(a) * R, h * rnd.uniform(.58, .9) - R * .18)); C.append((c, rnd.uniform(1.1, 1.9))); tube(Vector((0, 0, h * .4)), c, .12, .04)
        for _ in range(n):
            c, R = rnd.choice(C); d = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, .8))).normalized(); p = c + d * R * rnd.uniform(.72, 1.0) * (1 if d.z > -.2 else .8)
            leaf(p, (d + Vector((rnd.gauss(0, .6), rnd.gauss(0, .6), rnd.gauss(-.2, .5)))).normalized(), Vector((rnd.random(), rnd.random(), 1)), rnd.uniform(.32, .55), .12)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    def lm(nm, c):
        m, t = FM.new(nm)
        if t: oi = t.n("ObjectInfo").outputs["Random"]; t.out(Base_Color=t.mix(oi, (*FM.hx(c), 1), (*[x * 1.5 for x in FM.hx(c)], 1)), Roughness=.55, Subsurface_Weight=.0, Specular_IOR_Level=.4, Transmission_Weight=0.)
        return m
    for m in (FM.solid("batang", "#5B4A3A", .9, bump=.6), lm("daun1", "#3E5A26"), lm("daun2", "#5C7A2E")): me.materials.append(m)
    return me

def inst(me, loc, s=1., rz=0., nm=None):
    o = link(bpy.data.objects.new(nm or me.name, me)); o.location = loc; o.scale = (s,) * 3 if not isinstance(s, tuple) else s; o.rotation_euler.z = rz; return o

def box(bm, c, s, mi=0, rz=0, bev=0):
    M = Matrix.Translation(c) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Diagonal((*s, 1)); r = bmesh.ops.create_cube(bm, size=1, matrix=M); fs = {f for v in r["verts"] for f in v.link_faces}
    if bev:
        q = bmesh.ops.bevel(bm, geom=list({e for f in fs for e in f.edges}), offset=bev, segments=2, affect="EDGES"); fs = set(q["faces"]) | {f for v in q["verts"] for f in v.link_faces}
    for f in fs: f.material_index = mi
def cyl(bm, c, r0, r1, h, n=24, mi=0, smooth=True):
    r = bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r0, radius2=r1, depth=h, matrix=Matrix.Translation((c[0], c[1], c[2] + h / 2)))
    for f in {f for v in r["verts"] for f in v.link_faces}: f.material_index = mi; f.smooth = smooth and len(f.verts) == 4
def fin(bm, name, mats, loc=(0, 0, 0)):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    o = link(bpy.data.objects.new(name, me)); o.location = loc; return o

def limb(bm, a, b, r0, r1, mi=0, n=14):
    a, b = Vector(a), Vector(b); d = b - a; M = Matrix.Translation((a + b) / 2) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()
    r = bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r0, radius2=r1, depth=d.length, matrix=M)
    for f in {f for v in r["verts"] for f in v.link_faces}: f.material_index = mi; f.smooth = True
    for p, q in ((a, r0), (b, r1)): ball(bm, p, q, mi)
def ball(bm, c, r, mi=0, s=(1, 1, 1)):
    q = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=r, matrix=Matrix.Translation(c) @ Matrix.Diagonal((*s, 1)))
    for f in {f for v in q["verts"] for f in v.link_faces}: f.material_index = mi; f.smooth = True

def monumen_hi():
    """Monumen Selamat Datang: dua figur melambai di atas pelat bertumpu pilar ramping, kolam bundar + air mancur"""
    st = FM.pbr("granit", "granite_tile", 3, "#A8A29A", wet=.35); bz = FM.solid("perunggu", "#5B4630", .38, .85, noise=.35, nsc=3, bump=.3); con = FM.solid("beton_tugu", "#C9C4BA", .55, noise=.2, nsc=1.5, bump=.2)
    bm = bmesh.new(); cx, cy = CEN
    for r0, r1, z, h, mi in ((44, 43.6, 0, .5, 0), (41.5, 41.5, .5, .25, 0), (14, 13.6, .3, .9, 0), (9, 8.6, 1.2, .7, 0)): cyl(bm, (cx, cy, z), r0, r1, h, 96, mi)
    for sx in (-1, 1):
        for sy in (-.9, 0, .9): box(bm, (cx + sx * 2.1, cy + sy * 1.7, 1.9 + 9), (.62, .5, 18), 1, 0, .06)
    box(bm, (cx, cy, 20.3), (6.6, 5.2, .85), 1, 0, .12); box(bm, (cx, cy, 21.05), (4.6, 3.2, .7), 1, 0, .1)
    fin(bm, "tugu_hi", [st, con])
    bm = bmesh.new()                                                     # figur 7 m menghadap utara (seperti aslinya)
    for sx, fem in ((-1.0, 0), (1.0, 1)):
        X = cx + sx; Z = 21.4; Y = cy
        if fem:
            q = bmesh.ops.create_cone(bm, cap_ends=True, segments=18, radius1=.62, radius2=.5, depth=3.0, matrix=Matrix.Translation((X, Y, Z + 1.5)))
            for f in {f for v in q["verts"] for f in v.link_faces}: f.smooth = True
        else:
            limb(bm, (X - .32, Y - .15, Z), (X - .26, Y, Z + 3.1), .26, .4); limb(bm, (X + .32, Y + .3, Z), (X + .26, Y, Z + 3.1), .26, .4)
        limb(bm, (X, Y, Z + 3.1), (X, Y, Z + 4.9), .52 if not fem else .44, .62 if not fem else .5); limb(bm, (X, Y, Z + 5.2), (X, Y, Z + 5.7), .2, .2); ball(bm, (X, Y, Z + 6.15), .42, 0, (.9, 1, 1.15))
        o = -1 if sx < 0 else 1
        limb(bm, (X + o * .62, Y, Z + 5.0), (X + o * 1.15, Y + .15, Z + 6.2), .2, .17); limb(bm, (X + o * 1.15, Y + .15, Z + 6.2), (X + o * 1.0, Y + .25, Z + 7.6), .17, .12); ball(bm, (X + o * .98, Y + .25, Z + 7.85), .2, 0, (.7, .5, 1.3))
        limb(bm, (X - o * .62, Y, Z + 5.0), (X - o * .7, Y + .1, Z + 3.7), .2, .16); limb(bm, (X - o * .7, Y + .1, Z + 3.7), (X - o * .45, Y + .6, Z + 3.3), .16, .11)
    fin(bm, "patung_hi", [bz])
    W = MB(); N = 72; r = 41
    for i in range(N): a, b = i * math.tau / N, (i + 1) * math.tau / N; W.face([(cx, cy, .82), (cx + r * math.cos(a), cy + r * math.sin(a), .82), (cx + r * math.cos(b), cy + r * math.sin(b), .82)])
    W.build("kolam_hi", [FM.water()])
    # air mancur: tetes sebagai kabut partikel mesh kecil memancar
    m = FM.emit("semburan", "#DDEBF5", .35); bm = bmesh.new(); rnd = random.Random(3)
    for k in range(48):
        a = k * math.tau / 48; R = 37 if k % 2 else 26; tz = 7 if k % 2 else 12; ax, ay = cx + R * math.cos(a), cy + R * math.sin(a)
        for j in range(46):
            u = j / 45; inward = (1 if k % 2 else .6) * 9 * u; z = .9 + tz * 4 * u * (1 - u) + rnd.gauss(0, .06); p = (ax - math.cos(a) * inward + rnd.gauss(0, .05 + .25 * u), ay - math.sin(a) * inward + rnd.gauss(0, .05 + .25 * u), z)
            q = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rnd.uniform(.03, .075) * (1 + u), matrix=Matrix.Translation(p))
    fin(bm, "mancur_hi", [m])

def monas():
    M = (463, 2163); wm = FM.pbr("marmer", "marble_01", 6, "#EDE6DA", rmul=.6); g = FM.solid("emas_monas", "#F0B43C", .22, 1., em=.5); bm = bmesh.new(); X, Y = M
    box(bm, (X, Y, 1.5), (80, 80, 3), 0, .0, .3); q = bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=12, radius2=33, depth=17, matrix=Matrix.Translation((X, Y, 11)) @ Matrix.Rotation(math.pi / 4, 4, "Z"))
    prev = None
    for i in range(15):
        u = i / 14; w = 4.6 * (1 - u) ** 1.7 + 2.0; z = 17 + u * 95; R = [bm.verts.new((X + sx * w, Y + sy * w, z)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        if prev:
            for k in range(4): bm.faces.new((prev[k], prev[(k + 1) % 4], R[(k + 1) % 4], R[k]))
        prev = R
    box(bm, (X, Y, 113.5), (11, 11, 4), 0, 0, .4); cyl(bm, (X, Y, 115.5), 2.2, 3.4, 3, 20, 1)
    ball(bm, (X, Y, 121.5), 3.6, 1, (1, 1, 1.1)); q = bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=3.2, radius2=.1, depth=8.5, matrix=Matrix.Translation((X + .4, Y, 128)))
    for f in {f for v in q["verts"] for f in v.link_faces}: f.material_index = 1; f.smooth = True
    fin(bm, "monas", [wm, g])

def base():
    """pelat diorama terpotong rapi dgn lapisan tanah + lantai studio memantul"""
    bm = bmesh.new(); W, D = X1 - X0, Y1 - Y0; c = ((X0 + X1) / 2, (Y0 + Y1) / 2)
    box(bm, (*c, -9.1), (W + 6, D + 6, 18), 0, 0, 1.2); box(bm, (*c, -30), (W + 2, D + 2, 24), 1, 0, 1.); box(bm, (*c, -48), (W + 10, D + 10, 12), 2, 0, 1.5)
    fin(bm, "alas", [FM.solid("tanah1", "#6B5A46", .95, nsc=.3, noise=.4, bump=.7), FM.solid("tanah2", "#4A3B2E", .95, nsc=.2, noise=.4, bump=.7), FM.solid("kayu_alas", "#1E1A18", .25, coat=.8)])
    G = MB(); G.face([(X0, Y0, 0), (X1, Y0, 0), (X1, Y1, 0), (X0, Y1, 0)]); G.build("lahan", [FM.pbr("lahan", "patterned_concrete_pavers", 7, "#9A948A", wet=.12)])
    F = MB(); F.face([(-9000, -9000, -54), (9000, -9000, -54), (9000, 9000, -54), (-9000, 9000, -54)]); m = FM.solid("lantai", "#20242C", .16, nsc=.01); F.build("lantai", [m])

def green_water():
    A = MB()
    for f, z, mi in (("g_epark", .035, 0), ("g_grass", .045, 0), ("wat", .06, 1)):
        for e in load(f):
            for g in ([e["geometry"]] if e.get("geometry") else [m["geometry"] for m in e.get("members", []) if m.get("role") == "outer" and m.get("geometry")]):
                P = [xy(p) for p in g]
                if f == "wat" and math.dist(P[0], P[-1]) > 1:
                    for c in clip(P): ribbon(A, c, 11 if e["tags"].get("waterway") == "river" else 4, .055, 1)
                elif all(inside(p, 1) for p in P) and math.hypot(*P[0]) > 50: poly(A, P, z, mi); (f != "wat") and GREEN.append(P)
    A.build("hijau", [FM.pbr("rumput", "leafy_grass", 5, "#7E9A55"), FM.water("kali", "#1B2A26")])
GREEN = []

def trees():
    rnd = random.Random(11); T = [tree_mesh(f"pohon{i}", i, 8.5 + i * 1.2, 3.2 + i * .35) for i in range(3)]; PL = [tree_mesh("palem", 9, 9, palm=True)]; n = 0
    occ = set(); ob = bpy.data.objects["gedung"].data; co = np.empty(len(ob.vertices) * 3, "f"); ob.vertices.foreach_get("co", co); co = co.reshape(-1, 4, 3)
    for q in co:                                                            # hindari dinding gedung
        for u in np.linspace(0, 1, 6): p = q[0] + (q[1] - q[0]) * u; occ.add((int(p[0] // 5), int(p[1] // 5)))
    rd = set()
    for k, P, w, ln, t in ROADS:
        for p in dense(P, 3):
            if k != "small":
                for a in np.linspace(-w / 2, w / 2, 5):
                    for b in np.linspace(-w / 2, w / 2, 5): rd.add((int((p[0] + a) // 3), int((p[1] + b) // 3)))
    def put(x, y, palm=False, big=1.):
        nonlocal n
        if not inside((x, y), 6) or (int(x // 5), int(y // 5)) in occ or (int(x // 3), int(y // 3)) in rd or math.hypot(x - CEN[0], y - CEN[1]) < 60 or (abs(x) < 24 and -260 < y < 0): return
        inst(rnd.choice(PL if palm else T), (x, y, 0), rnd.uniform(.75, 1.15) * big, rnd.uniform(0, 6.3)); n += 1
    for e in load("tre"): put(*xy(e))
    for k, P, w, ln, t in ROADS:
        if k == "small":
            if rnd.random() < .5: p = rnd.choice(P); put(p[0] + 4, p[1] + 3, big=.7)
            continue
        D = dense(P, 11 if k == "primary" else 16)
        for i in range(1, len(D)):
            a, b = Vector(D[i - 1]), Vector(D[i]); d = (b - a)
            if d.length < 4: continue
            d.normalize(); q = Vector((-d.y, d.x))
            for sg in (-1, 1): p = b + q * sg * (w / 2 + 2.6); put(p.x, p.y, palm=(k == "primary" and i % 3 == 0))
    for P in GREEN:
        xs, ys = [p[0] for p in P], [p[1] for p in P]; A = (max(xs) - min(xs)) * (max(ys) - min(ys))
        from mathutils.geometry import intersect_point_tri_2d as I
        tr = [[Vector(P[i]) for i in q] for q in tessellate_polygon([[Vector((*p, 0)) for p in P]])] if len(P) > 3 else []
        for _ in range(min(420, int(A / 130))):
            p = Vector((rnd.uniform(min(xs), max(xs)), rnd.uniform(min(ys), max(ys))))
            if any(I(p, *q) for q in tr) and math.dist(p, (463, 2163)) > 85: put(p.x, p.y, rnd.random() < .12, 1.1)
    print("pohon", n)

def lamps():
    bm = bmesh.new(); m = [FM.solid("tiang", "#2B2E33", .4, .7), FM.emit("lampu_jalan", "#FFD9A0", 14)]
    cyl(bm, (0, 0, 0), .11, .07, 9, 8, 0); limb(bm, (0, 0, 9), (1.8, 0, 9.6), .06, .05, 0, 6); limb(bm, (0, 0, 9), (-1.8, 0, 9.6), .06, .05, 0, 6); box(bm, (1.9, 0, 9.55), (.8, .25, .12), 1); box(bm, (-1.9, 0, 9.55), (.8, .25, .12), 1)
    L = fin(bm, "lampu", m); n = 0
    for k, P, w, ln, t in ROADS:
        if k != "primary" or t.get("junction"): continue
        D = dense(P, 34)
        for i in range(1, len(D) - 1):
            a, b = Vector(D[i - 1]), Vector(D[i + 1]); d = (b - a).normalized(); q = Vector((-d.y, d.x)); p = Vector(D[i]) - q * (w / 2 + .8)
            if (abs(p.x) < 24 and -200 < p.y < -40): continue
            inst(L.data, (p.x, p.y, 0), 1, math.atan2(q.y, q.x)); n += 1
    print("lampu", n)

if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True); base(); tops = buildings(); green_water(); roads(); monumen_hi(); monas(); trees(); lamps()
    sc = bpy.context.scene; sc["tops"] = json.dumps(sorted(tops, key=lambda t: math.hypot(t[0], t[1]))[:60])
    bpy.ops.wm.save_as_mainfile(filepath=sys.argv[1], compress=True); print("WORLD OK", len(bpy.data.objects))
