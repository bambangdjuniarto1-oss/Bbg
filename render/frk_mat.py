"""Material realistis: noise prosedural, bump mapping, roughness map, fresnel/clearcoat, emissive (dipakai dunia & adegan frk)."""
import bpy, os
TEX = os.environ.get("FRK_LIB", "") + "/tex"
lin = lambda x: x / 12.92 if x < .04045 else ((x + .055) / 1.055) ** 2.4
def hx(h): h = h.lstrip("#"); return tuple(lin(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))
def col(c): return hx(c) if isinstance(c, str) else tuple(c[:3])

class NT:
    """pembantu node ringkas"""
    def __init__(s, m): m.use_nodes = True; s.t = m.node_tree; s.N, s.L = s.t.nodes, s.t.links; s.b = next((n for n in s.N if n.type == "BSDF_PRINCIPLED"), None)
    def n(s, ty, **k):
        x = s.N.new("ShaderNode" + ty)
        for a, v in k.items(): setattr(x, a, v)
        return x
    def set(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.L.new(v, sock)
        else:
            try: sock.default_value = v
            except (TypeError, ValueError): sock.default_value = (*v, 1)
    def m(s, op, a, b=0, c=0):
        x = s.n("Math", operation=op)
        for i, v in enumerate((a, b, c)): s.set(x.inputs[i], v)
        return x.outputs[0]
    def noise(s, vec, sc, det=3, rough=.55, dim="3D"):
        x = s.n("TexNoise", noise_dimensions=dim); x.inputs["Scale"].default_value = sc; x.inputs["Detail"].default_value = det; x.inputs["Roughness"].default_value = rough
        if vec: s.L.new(vec, x.inputs["Vector"])
        return x.outputs[0]
    def ramp(s, v, a, b, lo=0., hi=1.):
        x = s.n("MapRange"); s.set(x.inputs[0], v)
        for i, q in enumerate((a, b, lo, hi)): s.set(x.inputs[i + 1], q)
        return x.outputs[0]
    def mix(s, f, a, b, bl="MIX"):
        x = s.n("Mix", data_type="RGBA", blend_type=bl); s.set(x.inputs[0], f); s.set(x.inputs[6], a); s.set(x.inputs[7], b); return x.outputs[2]
    def bump(s, h, st=.3, d=.02, nor=None):
        x = s.n("Bump"); x.inputs["Strength"].default_value = st; x.inputs["Distance"].default_value = d; s.L.new(h, x.inputs["Height"])
        if nor: s.L.new(nor, x.inputs["Normal"])
        return x.outputs[0]
    def pos(s): return s.n("NewGeometry").outputs["Position"]
    def img(s, path, vec=None, nc=False):
        x = s.n("TexImage"); x.image = bpy.data.images.load(path, check_existing=True)
        if nc: x.image.colorspace_settings.name = "Non-Color"
        if vec: s.L.new(vec, x.inputs[0])
        return x.outputs[0]
    def scale(s, vec, k):
        x = s.n("VectorMath", operation="SCALE"); s.L.new(vec, x.inputs[0]); x.inputs["Scale"].default_value = k; return x.outputs[0]
    def out(s, **k):
        for a, v in k.items(): s.set(s.b.inputs[a.replace("_", " ")], v)

def new(name):
    m = bpy.data.materials.get(name)
    if m: return m, None
    m = bpy.data.materials.new(name); return m, NT(m)

def pbr(name, tex, size=3., tint=None, rmul=1., wet=0., bump=.6, sat=1.):
    """tekstur PBR (albedo/rough/normal->bump) dipetakan dari posisi dunia (bidang datar) + genangan basah opsional"""
    m, t = new(name)
    if not t: return m
    p = t.scale(t.pos(), 1 / size); c = t.img(f"{TEX}/{tex}_d.jpg", p)
    if tint: c = t.mix(1, c, (*col(tint), 1), "MULTIPLY")
    big = t.noise(t.pos(), .05, 4); c = t.mix(.55, c, t.mix(big, (.55, .55, .55, 1), (1.25, 1.25, 1.25, 1)), "MULTIPLY")
    r = t.m("MULTIPLY", t.img(f"{TEX}/{tex}_r.jpg", p, True), rmul); h = t.img(f"{TEX}/{tex}_h.png" if os.path.exists(f"{TEX}/{tex}_h.png") else f"{TEX}/{tex}_h.jpg", p, True)
    if wet:                                                          # genangan: planar reflection
        w = t.ramp(t.noise(t.pos(), .11, 4, .6), .60 - wet * .28, .70 - wet * .22); c = t.mix(t.m("MULTIPLY", w, .62), c, (.012, .013, .016, 1)); r = t.m("ADD", t.m("MULTIPLY", r, t.m("SUBTRACT", 1, w)), t.m("MULTIPLY", w, .045))
        h = t.m("MULTIPLY", h, t.m("SUBTRACT", 1, w))
    t.out(Base_Color=c, Roughness=r, Normal=t.bump(h, bump, .03)); return m

def solid(name, c, rough=.5, metal=0., coat=0., noise=.12, nsc=6., em=0., bump=0., sheen=0., sss=0., spec=.5, obj=False):
    m, t = new(name)
    if not t: return m
    c = col(c); v = t.n("TexCoord").outputs["Object"] if obj else t.pos(); n = t.noise(v, nsc, 4)
    t.out(Base_Color=t.mix(n, tuple(x * (1 - noise) for x in c), tuple(min(1, x * (1 + noise)) for x in c)), Metallic=metal, Coat_Weight=coat, Coat_Roughness=.04, Specular_IOR_Level=spec,
          Roughness=t.ramp(n, .25, .75, max(.02, rough * .8), min(1, rough * 1.2)), Sheen_Weight=sheen)
    if bump: t.out(Normal=t.bump(t.noise(v, nsc * 8, 3), bump, .01))
    if em: t.out(Emission_Color=(*c, 1), Emission_Strength=em)
    if sss: t.out(Subsurface_Weight=sss, Subsurface_Scale=.02)
    return m

def emit(name, c, st=4.):
    m, t = new(name)
    if t: t.out(Base_Color=(*[x * .2 for x in col(c)], 1), Emission_Color=(*col(c), 1), Emission_Strength=st, Roughness=.4)
    return m

def image(name, path, em=.9, rough=.35, alpha=False, coat=.12):
    """papan/layar bergambar: sebagian memancar agar tetap terbaca di senja"""
    m, t = new(name)
    if not t: return m
    x = t.n("TexImage"); x.image = bpy.data.images.load(path, check_existing=True); x.extension = "CLIP" if alpha else "EXTEND"
    t.out(Base_Color=t.mix(1, x.outputs[0], (.10, .10, .10, 1), "MULTIPLY"), Specular_IOR_Level=0., Emission_Color=x.outputs[0], Emission_Strength=em, Roughness=1.)
    if alpha: t.out(Alpha=x.outputs[1])
    return m

def glass(name, c="#BFD6DE", rough=.03):
    m, t = new(name)
    if t: t.out(Base_Color=(*col(c), 1), Roughness=rough, Alpha=.28, Specular_IOR_Level=.9, Coat_Weight=.6)
    return m

def water(name="air", c="#0C2A33"):
    m, t = new(name)
    if t: t.out(Base_Color=(*col(c), 1), Roughness=.04, Specular_IOR_Level=.8, Normal=t.bump(t.noise(t.pos(), 1.6, 3), .25, .05))
    return m

def facade(name="fasad"):
    """fasad gedung prosedural: kisi jendela dari UV meter, jendela menyala acak, kaca memantul, dinding berbutir + bump"""
    m, t = new(name)
    if not t: return m
    uv = t.n("UVMap").outputs[0]; s = t.n("SeparateXYZ"); t.L.new(uv, s.inputs[0]); U, V = s.outputs[0], s.outputs[1]
    at = lambda n: t.n("Attribute", attribute_name=n)
    seed, win, tint = at("seed").outputs["Fac"], at("win").outputs["Fac"], at("tint").outputs["Color"]
    cw = t.ramp(win, .3, .95, 2.6, 1.55); fh = 3.7
    a, b = t.m("DIVIDE", U, cw), t.m("DIVIDE", V, fh); fu, fv = t.m("FRACT", a), t.m("FRACT", b)
    half = t.m("MULTIPLY", win, .5); hv = t.m("MULTIPLY", t.ramp(win, .3, .95, .24, .40), 1)
    mu = t.m("LESS_THAN", t.m("ABSOLUTE", t.m("SUBTRACT", fu, .5)), half); mv = t.m("LESS_THAN", t.m("ABSOLUTE", t.m("SUBTRACT", fv, .52)), hv)
    mu = t.m("MAXIMUM", mu, t.m("MULTIPLY", t.m("GREATER_THAN", seed, .66), t.m("GREATER_THAN", win, .45)))                       # pita jendela mendatar
    mv = t.m("MAXIMUM", mv, t.m("MULTIPLY", t.m("LESS_THAN", seed, .25), t.m("GREATER_THAN", win, .78)))                         # sirip tegak menerus
    w = t.m("MULTIPLY", mu, mv)
    cb = t.n("CombineXYZ"); t.set(cb.inputs[0], t.m("FLOOR", a)); t.set(cb.inputs[1], t.m("FLOOR", b)); t.set(cb.inputs[2], t.m("MULTIPLY", seed, 91.7))
    wn = t.n("TexWhiteNoise", noise_dimensions="3D"); t.L.new(cb.outputs[0], wn.inputs[0]); rv = wn.outputs["Value"]; rc = t.n("SeparateColor"); t.L.new(wn.outputs["Color"], rc.inputs[0])
    lit = t.m("MULTIPLY", w, t.m("GREATER_THAN", rv, t.ramp(seed, 0, 1, .84, .95)))
    lob = t.m("MULTIPLY", t.m("LESS_THAN", V, 5.2), t.m("MULTIPLY", mu, t.m("MULTIPLY", t.m("GREATER_THAN", win, .4), t.m("GREATER_THAN", rv, .45)))); lit = t.m("MAXIMUM", lit, lob)
    g = t.noise(t.pos(), .35, 5, .65); streak = t.n("CombineXYZ"); t.set(streak.inputs[0], t.m("MULTIPLY", U, .9)); t.set(streak.inputs[1], t.m("MULTIPLY", V, .04)); sk = t.noise(streak.outputs[0], 1., 4, .7)
    wall = t.mix(1, tint, t.mix(t.m("MULTIPLY", t.m("ADD", g, sk), .5), (.52, .50, .48, 1), (1.3, 1.28, 1.25, 1)), "MULTIPLY")
    gl = t.mix(rc.outputs[0], (.018, .032, .045, 1), (.055, .085, .105, 1))
    t.out(Base_Color=t.mix(w, wall, gl), Metallic=t.m("MULTIPLY", w, .55), Roughness=t.m("ADD", t.m("MULTIPLY", w, -.62), t.ramp(g, .3, .7, .64, .86)),
          Emission_Color=t.mix(rc.outputs[1], (1, .40, .12, 1), (1, .66, .36, 1)), Emission_Strength=t.m("MULTIPLY", lit, t.ramp(rc.outputs[2], 0, 1, .25, 1.5)),
          Normal=t.bump(t.m("ADD", t.m("MULTIPLY", w, -1), t.m("MULTIPLY", g, .15)), .5, .12), Specular_IOR_Level=.6)
    return m

def roofs(name="genteng"):
    """genteng kampung: warna per rumah + alur ombak (bump)"""
    m, t = new(name)
    if not t: return m
    c = t.n("Attribute", attribute_name="tint").outputs["Color"]; uv = t.n("UVMap").outputs[0]
    wv = t.n("TexWave", wave_type="BANDS", bands_direction="X"); wv.inputs["Scale"].default_value = 1.4; t.L.new(uv, wv.inputs[0])
    n = t.noise(t.pos(), .8, 5, .7); t.out(Base_Color=t.mix(1, c, t.mix(n, (.45, .42, .40, 1), (1.35, 1.3, 1.25, 1)), "MULTIPLY"), Roughness=.82, Normal=t.bump(t.m("ADD", wv.outputs[1], n), .7, .08)); return m
