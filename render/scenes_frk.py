"""Adegan "Wajah Sule, meme Freekitiw" (frk, Bedah Bisnis). Rumus 3K: KAIL (wajah di mana-mana, nggak dapat sepeser pun) ->
KEJUTAN (asal foto 2019, meme, UMKM, rezeki jatuh ke Ozy) -> PELAJARAN (gratis utk UMKM, brand besar wajib izin tertulis) -> CTA.
Dunia: diorama Jakarta 1:1 dari OpenStreetMap, orang realistis (MakeHuman + mocap CMU), render HDRI + ACES.
  FRK_LIB=.. FRK_TEX=.. python3 render/scenes_frk.py -- --scene S01 --out DIR [--res 864x1536] [--samples 4] [--frames a-b]"""
import argparse, json, math, os, random, sys
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_nkh as K
from scenes_nkh import anim, key, pop_in, ease, TAIL
import frk_engine as E, frk_mat as FM, frk_props as Q, world_frk as WF
from frk_props import Actor, P, crowd, empty, led, model, phone, pic, quad, stall, text
TIMELINE = [("S01", 0.00), ("S02", 1.54), ("S03", 5.36), ("S04", 8.46), ("S05", 15.04), ("S06", 18.60), ("S07", 21.92), ("S08", 24.80), ("S09", 28.72), ("S10", 33.56),
            ("S11", 38.50), ("S12", 40.48), ("S13", 43.52), ("S14", 47.64), ("S15", 52.24), ("S16", 57.04), ("S17", 60.30), ("S18", 70.68), ("S19", 79.54), ("S20", 82.68)]
END_T = 86.6
K.TIMELINE, K.END_T = TIMELINE, END_T
R = math.radians; TAU = math.tau
CAM = {}
def cam(sid, keys, lens=24, focus=None, fstop=2.8, fill=1., shake=0.):
    c, t = K.camera(sid, keys, lens); c.data.clip_end = 30000; c.data.clip_start = .05; l = lens if not isinstance(lens, list) else lens[0][1]; CAM.update(c=c, lens=l, sid=sid)
    if focus: c.data.dof.use_dof = True; c.data.dof.aperture_fstop = fstop; c.data.dof.focus_distance = focus if isinstance(focus, (int, float)) else 2; 
    if focus is not None and not isinstance(focus, (int, float)): c.data.dof.focus_object = focus
    if fill: a = E.area("fill", (0, 0, 0), (0, 0, -1), 1.6, 85 * fill, (1, .90, .80), c); a.location = (-.7, .9, .3); a.rotation_euler = (R(-12), R(-10), 0); a.data.specular_factor = 0.; a.visible_glossy = False; a.visible_camera = False
    return c
def fr(t): return K.fr(CAM["sid"], t)
def hud(o, u, v, d=3., tilt=(0, 0, 0), s=1.):
    """kunci benda ke kamera: u,v -1..1, d = jarak"""
    hh = d * 12 / CAM["lens"]; o.parent = CAM["c"]; o.location = (u * hh * 9 / 16, v * hh, -d); o.rotation_euler = (R(-90 + tilt[0]), R(tilt[1]), R(tilt[2])); o.scale = (s,) * 3; return o
def hsize(frac, d=3.): return frac * 2 * d * 12 / CAM["lens"]
EV = set()                                                   # frame kejutan: wajib dirender asli (tidak diinterpolasi)
def ev(t, a=-1, b=4): f = fr(t); EV.update(range(f + a, f + b + 1))
def pop(o, t, dur=10, t_out=None, spin=0.):
    ev(t); t_out and ev(t_out, 0, 7)
    s = tuple(o.scale); f = fr(t); pop_in(o, f, s, dur); o.hide_render = True; o.keyframe_insert("hide_render", frame=0); o.keyframe_insert("hide_render", frame=max(0, f - 1)); o.hide_render = False; o.keyframe_insert("hide_render", frame=f)
    for c in o.children_recursive: _vis(c, f)
    if spin: r = o.rotation_euler.z; anim(o, "rotation_euler", f, f + dur + 4, (o.rotation_euler.x, o.rotation_euler.y, r + spin), (o.rotation_euler.x, o.rotation_euler.y, r), "out")
    if t_out: g = fr(t_out); anim(o, "scale", g, g + 6, s, (.001,) * 3, "in"); [_vis(c, g + 7, False) for c in [o] + list(o.children_recursive)]
    return o
def _vis(o, f, on=True):
    o.hide_render = on; o.keyframe_insert("hide_render", frame=max(0, f - 1)); o.hide_render = not on; o.keyframe_insert("hide_render", frame=f)
def bob(o, n, ax=2, amp=.03, sp=2.2, ph=0.):
    b = o.delta_location[ax]
    for f in range(1, n + TAIL + 1, 3): o.delta_location[ax] = b + amp * math.sin(f / 30 * sp + ph); o.keyframe_insert("delta_location", frame=f)
def sway(o, n, amp=5, sp=1.6, ph=0.):
    for f in range(1, n + TAIL + 1, 3): o.delta_rotation_euler = (0, 0, R(amp) * math.sin(f / 30 * sp + ph)); o.keyframe_insert("delta_rotation_euler", frame=f)
def fly(o, t0, t1, a, b, arc=0., kind="inout"): K.arc_move(o, fr(t0), fr(t1), a, b, arc, kind)
def sparks(n, c, r, k=70, col="bohlam2", size=.011, seed=0, up=.5):
    """partikel emissive melayang (bloom)"""
    rnd = random.Random(seed); m = FM.emit("percik_" + col, {"bohlam2": "#FFB85A", "pink": "#FF4E9C", "gold": "#FFD15A"}[col], 14); me = bpy.data.meshes.new("pk"); import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=size); bm.to_mesh(me); bm.free(); me.materials.append(m)
    for i in range(k):
        p = Vector(c) + Vector((rnd.uniform(-r, r), rnd.uniform(-r, r), rnd.uniform(-r * .5, r))); o = WF.inst(me, p, rnd.uniform(.5, 1.6)); q = p + Vector((rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), up * rnd.uniform(.5, 1.6))) * n / 30
        for f, v in ((1, p), (n + TAIL, q)): o.location = v; o.keyframe_insert("location", frame=f)
def confetti(n, t, c, k=140, seed=0, v=5., col=("#FF2E8C", "#FFC22E", "#38E4FF", "#F4F2EE", "#7A102C"), g=5.5, size=.05):
    ev(t, 0, 5); rnd = random.Random(seed); f0 = fr(t); ms = []
    for h in col: m = bpy.data.meshes.new("cf"); s = size; m.from_pydata([(-s, -s * .6, 0), (s, -s * .6, 0), (s, s * .6, .01), (-s, s * .6, .01)], [], [(0, 1, 2, 3)]); m.materials.append(FM.solid("cf" + h.strip("#"), h, .3, coat=.4, em=.35)); ms.append(m)
    for i in range(k):
        o = WF.inst(rnd.choice(ms), c); a = rnd.uniform(0, TAU); e = rnd.uniform(.4, 1.4); vv = v * rnd.uniform(.4, 1.1); d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * vv; _vis(o, f0)
        for f in range(f0, n + TAIL + 4, 4):
            u = (f - f0) / 30; dr = (1 - math.exp(-1.6 * u)) / 1.6; o.location = Vector(c) + Vector((d.x * dr, d.y * dr, d.z * dr * 1.5 - g * .22 * u * u)); o.rotation_euler = (u * 7 + i, u * 5 + i * 2, u * 3); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
def shake(t, amp=.05, dur=9):
    ev(t, 0, 7); c = CAM["c"]; f0 = fr(t); rnd = random.Random(int(t * 100))
    for f in range(f0, f0 + dur + 1): k = (1 - (f - f0) / dur) ** 2 * amp; c.delta_location = (rnd.uniform(-k, k), 0, rnd.uniform(-k, k)); c.keyframe_insert("delta_location", frame=f)
def flash(t, loc, e=600, col=(1, .8, .5), size=1.):
    ev(t, -1, 1); l = bpy.data.lights.new("fl", "POINT"); l.color = col; l.shadow_soft_size = size; o = WF.link(bpy.data.objects.new("fl", l)); o.location = loc; f = fr(t)
    for g, v in ((1, 0), (f - 1, 0), (f, e), (f + 10, 0)): l.energy = v; l.keyframe_insert("energy", frame=max(1, g))

# ---------------------------------------------------------------- dunia
def world(n, cars=40, sky=1.25, sun=None, fog=None, hero_sun=True, seed=1, **k):
    bpy.ops.wm.open_mainfile(filepath=f"{E.LIB}/jakarta.blend"); bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"; kw = dict(k)
    if sun: kw["sun"] = sun
    if fog: kw["fog"] = fog
    E.setup(*RES, SMP, sky=sky, **kw)
    sn = bpy.data.objects["matahari"]; cl = bpy.data.collections.new("tembus")                     # gedung tidak menutup matahari: jalanan dapat cahaya emas
    for nm in ("gedung", "atap"): cl.objects.link(bpy.data.objects[nm])
    sn.light_linking.blocker_collection = cl
    for co in cl.collection_objects: co.light_linking.link_state = "EXCLUDE"
    if cars: Q.traffic(n + TAIL, seed, count=cars, skip=lambda x, y: -210 < y < -48 and abs(x) < 30)
STR = -108.                                                                   # pusat jalan UMKM (Thamrin, selatan Bundaran HI, CFD)
IMGS = ["sp_seblak", "sp_bakso", "sp_kopi", "sp_jus", "sp_batagor", "sp_dimsum"]; TENDA = ["#D92B3A", "#E8821A", "#2C6FB5", "#1F9A55", "#7A3FB0", "#E0348A"]
ok = lambda x, y: all(math.hypot(x - a, y - b) > c for a, b, c in AVOID)
def street(n, people=26, seed=3, lamps=True, y0=-170, y1=-62, walkdir=None, chars=None, free=()):
    """pasar UMKM malam-senja: dua deret lapak saling berhadapan, lampu gantung, meja kursi, pejalan kaki"""
    rnd = random.Random(seed); k = 0; y = y0
    while y <= y1:
        for sd in (-1, 1):
            if (k % 6, sd) not in free: stall(f"lp{k}", IMGS[k % 6], (4 + sd * 5.6, y, .12), math.pi / 2 if sd < 0 else -math.pi / 2, TENDA[k % 6], seed=k, lampu=lamps and k % 2 == 0)
            k += 1
        y += 4.7
    Q.string_lights(y0 - 3, y1 + 4, -.7, 8.7, 4.7, 7)
    pts = [(4 + rnd.uniform(-2.5, 2.5), rnd.uniform(y0, y1), 0 if rnd.random() < .5 else math.pi) for _ in range(people)]
    T_ = (n + TAIL) / 30; crowd([p for p in pts if all(ok(p[0], p[1] + (1 if p[2] else -1) * 1.35 * T_ * u / 6) for u in range(7))], n + TAIL, seed, True, chars)
    crowd([(4 + sd * rnd.uniform(3.2, 3.6), y0 + i * 4.7 + rnd.uniform(-1, 1), sd * math.pi / 2 + rnd.uniform(-.4, .4)) for i in range(int((y1 - y0) / 4.7)) for sd in (-1, 1) if rnd.random() < .7 and ok(4 + sd * 3.4, y0 + i * 4.7)], n + TAIL, seed + 9, False)
    for i in range(int((y1 - y0) / 4.7)):                                      # penjual di balik meja
        for sd in (-1, 1):
            if rnd.random() < .75: crowd([(4 + sd * 5.7, y0 + i * 4.7 + rnd.uniform(-.8, .8), -sd * math.pi / 2)], n + TAIL, seed + i * 2 + sd, False, ["bapak", "ibu", "abang", "neng"])
AVOID = []
def face_led(name, img, w, x, y, d, z, em=1.6):
    """videotron menempel di fasad gedung: tembak sinar dari (x,y,z) arah d"""
    sc = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get(); dg.update(); h = sc.ray_cast(dg, Vector((x, y, z)), Vector((*d, 0)).normalized(), distance=700)
    if not h[0]: print("LED meleset", name); return None
    p, nr = h[1], h[2]; nr = Vector((nr.x, nr.y, 0)).normalized() if abs(nr.z) < .9 else -Vector((*d, 0)).normalized(); rz = math.atan2(nr.y, nr.x) + math.pi / 2; hh = w / Q.asp(img); return led(name, img, w, (p.x + nr.x * 1.4, p.y + nr.y * 1.4, z - hh / 2), rz, em)
def hi_leds():
    """videotron meme raksasa mengelilingi Bundaran HI"""
    led("L1", "bb_seblak", 33, (-35, 44, 15), R(16), 1.5, 15); led("L2", "bb_ongkir", 33, (30, 46, 15), R(-16), 1.5, 15); face_led("L3", "meme", 46, -98, 20, (0, 1), 84); face_led("L4", "bb_laundry", 40, 84, 20, (0, 1), 88)
    led("L5", "bb_kopi", 19, (-34, -74, 9), R(26), 1.6, 9); led("L6", "bb_laundry", 19, (38, -78, 9), R(-28), 1.6, 9); face_led("L7", "crowd", 34, -57, 20, (0, 1), 150)

# ---------------------------------------------------------------- set dalam ruang
def room(bg=(.02, .02, .03), sky=0., fogc=None, bloom=(.4, 1.2), exposure=.1):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"; E.setup(*RES, SMP, hdri=None, sun=None, fog=None, bloom=bloom, exposure=exposure, sat=1.08, interior=True)
    next(x for x in bpy.context.scene.world.node_tree.nodes if x.type == "BACKGROUND").inputs[0].default_value = (*bg, 1)
def beam(p, t, col, e, r=.5, ang=16, vol=True, L=9.):
    """lampu sorot + kerucut cahaya semu"""
    l = bpy.data.lights.new("sp", "SPOT"); l.energy = e; l.color = FM.col(col); l.spot_size = R(ang * 2); l.spot_blend = .5; l.shadow_soft_size = .15; o = WF.link(bpy.data.objects.new("sp", l)); o.location = p; o.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
    if vol:
        import bmesh
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=28, radius1=L * math.tan(R(ang * .8)), radius2=.05, depth=L, matrix=__import__("mathutils").Matrix.Translation((0, 0, -L / 2))); me = bpy.data.meshes.new("cone"); bm.to_mesh(me); bm.free(); me.shade_smooth()
        m, tt = FM.new("sinar_" + col.strip("#"))
        if tt:
            lw = tt.n("LayerWeight"); lw.inputs[0].default_value = .35; f = tt.m("POWER", tt.m("SUBTRACT", 1, lw.outputs["Facing"]), 2.2); z = tt.n("SeparateXYZ"); tt.L.new(tt.n("TexCoord").outputs["Generated"], z.inputs[0]); tr = tt.n("BsdfTransparent"); em = tt.n("Emission"); em.inputs[0].default_value = (*FM.col(col), 1); em.inputs[1].default_value = 1.6; mx = tt.n("MixShader"); tt.set(mx.inputs[0], tt.m("MULTIPLY", tt.m("MULTIPLY", f, tt.m("POWER", z.outputs[2], 1.6)), .30)); tt.L.new(tr.outputs[0], mx.inputs[1]); tt.L.new(em.outputs[0], mx.inputs[2]); out = next(x for x in tt.N if x.type == "OUTPUT_MATERIAL"); tt.L.new(mx.outputs[0], out.inputs[0])
        me.materials.append(m); c = WF.link(bpy.data.objects.new("cone", me)); c.parent = o; c.visible_shadow = False; c.visible_diffuse = False
    return o
def swing(o, n, amp=.3, sp=1.2, ph=0.):
    r = o.rotation_euler.copy()
    for f in range(1, n + TAIL + 1, 3): o.rotation_euler = (r.x + amp * math.sin(f / 30 * sp + ph), r.y + amp * .7 * math.cos(f / 30 * sp * .8 + ph), r.z); o.keyframe_insert("rotation_euler", frame=f)
def floor_gloss(c="#15161C", rough=.12, size=60):
    F = WF.MB(); s = size; F.face([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)]); m, t = FM.new("lantai_g")
    if t: n = t.noise(t.pos(), .7, 5); t.out(Base_Color=(*FM.col(c), 1), Roughness=t.ramp(n, .3, .7, rough * .5, rough * 2.2), Specular_IOR_Level=.8, Coat_Weight=.4)
    F.build("lt", [m])
def stage(n, imgs, seed=0, crowd_n=60, title=None):
    """panggung hajatan malam: tiga LED, rangka, lampu sorot, penonton"""
    room(); floor_gloss(); bm = WF.bmesh.new(); WF.box(bm, (0, 3, .6), (15, 7, 1.2), 0, 0, .05); WF.box(bm, (0, -.55, 1.12), (15, .08, .06), 1); WF.box(bm, (0, -.55, .1), (15, .08, .06), 2)
    for x in (-7.6, 7.6):
        for y in (-.2, 6): [WF.box(bm, (x + a, y + b, 4), (.06, .06, 8), 3) for a in (-.15, .15) for b in (-.15, .15)]
    for z in (7.6, 8.): WF.box(bm, (0, -.2, z), (15.4, .07, .07), 3); WF.box(bm, (0, .1, z), (15.4, .07, .07), 3)
    WF.fin(bm, "pgg", [FM.solid("panggung", "#17181D", .25, coat=.6), FM.emit("neon_pink", "#FF1690", 2.2), FM.emit("neon_cyan", "#18C8FF", 1.8), FM.solid("rangka", "#C4C8CE", .3, .9)]); L = []
    for (img, w, x, z, rz) in imgs: L.append(led("ld" + img, img, w, (x, 5.6, z), rz, 1.35))
    cs = ["#FF3A9A", "#4AC8FF", "#FFB43A", "#A55CFF"]
    for i in range(8): b = beam((-7 + i * 2, 0, 7.8), (-7 + i * 2 + (i % 3 - 1) * 2.4, -4, 0), cs[i % 4], 900, ang=11, L=10); swing(b, n, .28, 1.5, i * .8)
    for x in (-3, 3): beam((x, -7, 7), (0, -3, 1), "#FFE2C0", 2600, ang=22, vol=False)
    rnd = random.Random(seed); crowd([(rnd.uniform(-6.5, 6.5), -3.2 - (i // 9) * 1.05 + rnd.uniform(-.3, .3), math.pi + rnd.uniform(-.3, .3)) for i in range(crowd_n)], n + TAIL, seed, False); return L
def studio(n):
    room(bg=(.03, .02, .03)); floor_gloss("#3A1420", .1, 30); wd = FM.solid("panel_kayu", "#6B3A22", .4, coat=.5, noise=.4, nsc=2, bump=.2); bm = WF.bmesh.new()
    for i in range(23): WF.box(bm, (-5.5 + i * .5, 3.6, 2.4), (.34, .22, 4.8), 0, 0, .03)
    WF.box(bm, (0, 3.9, 2.5), (14, .2, 5), 1); WF.box(bm, (0, 1.2, .11), (9.4, 4.6, .22), 2, 0, .05); WF.box(bm, (0, -1.1, .12), (9.4, .06, .08), 3); WF.box(bm, (0, 3.45, 4.62), (11.5, .1, .08), 3); WF.box(bm, (0, 3.45, .5), (11.5, .1, .06), 4)
    WF.box(bm, (1.5, .75, .62), (1.6, .8, .84), 0, 0, .04); WF.box(bm, (1.5, .75, 1.06), (1.8, 1., .07), 2, 0, .03); WF.fin(bm, "studio", [wd, FM.solid("dinding_s", "#5A1230", .8), FM.solid("dek", "#241016", .16, coat=.8), FM.emit("neon_pink", "#FF1690", 2.2), FM.emit("neon_kuning", "#FFC000", 1.7)])
    led("bgt", "bg_talk", 6.4, (0, 3.3, 2.15), 0, 1.0); model("Sofa_01", (-.95, 1.0, .22), 1.3, 0); model("potted_plant_02", (-4., 1.9, .22), 1.5); model("potted_plant_02", (4.1, 1.9, .22), 1.5); model("Television_01", (2.7, .2, .22), 1.4, -.4); model("plastic_thermos", (1.0, .6, 1.1), .6); model("vintage_video_camera", (1.9, -4.2, 1.35), 3.2, math.pi)
    for i, (x, c) in enumerate(((-4, "#FFD9A8"), (-1.4, "#FFE9D0"), (1.6, "#FFE9D0"), (4.2, "#FF9AC8"))): beam((x, -3.2, 5.4), (x * .4, 1, 1), c, 1100, ang=24, vol=i in (0, 3), L=7)
    E.area("rimL", (-6, 3, 3.6), (0, .5, 1), 1.4, 160, (1, .35, .7)); E.area("rimR", (6, 3, 3.6), (0, .5, 1), 1.4, 160, (.35, .7, 1))
def law(n):
    room(bg=(.035, .028, .022), bloom=(.3, 1.3)); m = _marble(); bm = WF.bmesh.new(); WF.box(bm, (0, 0, .72), (5.2, 2.4, .12), 0, 0, .03); WF.box(bm, (0, .2, .35), (4.4, 1.6, .7), 0, 0, .03); WF.fin(bm, "meja", [m]); floor_gloss("#2A211A", .1, 40); wd = FM.solid("rak", "#3B2114", .35, coat=.5, noise=.4, nsc=1.5); bm = WF.bmesh.new()
    for i in range(7): WF.box(bm, (0, 5, .4 + i * .85), (13, .6, .06), 0)
    for i in range(9): WF.box(bm, (-6.4 + i * 1.6, 5, 2.9), (.08, .6, 5.6), 0)
    WF.fin(bm, "rak", [wd]); rnd = random.Random(2); bm = WF.bmesh.new()
    for r in range(6):
        x = -6.3
        while x < 6.3:
            w = rnd.uniform(.07, .14); h = rnd.uniform(.5, .72); WF.box(bm, (x + w / 2, 4.9, .43 + r * .85 + h / 2), (w * .94, .42, h), rnd.randrange(5)); x += w
    WF.fin(bm, "buku", [FM.solid(f"bk{i}", c, .5, coat=.3, noise=.3) for i, c in enumerate(("#3E1018", "#17263A", "#263020", "#4A3418", "#202024"))]); model("marble_bust_01", (-1.75, .35, .78), 1.7, .25); E.area("k", (-3.5, -3.5, 4.2), (0, 0, 1), 1.6, 330, (1, .82, .6)); E.area("r", (4, 2.5, 3), (0, 0, 1), 1.2, 260, (.5, .7, 1)); E.area("b", (0, 2.6, 6), (0, 5, 2.5), 3, 260, (1, .7, .42))
def _marble():
    m, t = FM.new("marmer_m")
    if t: c = t.img(f"{E.LIB}/tex/marble_01_d.jpg", t.scale(t.pos(), .5)); t.out(Base_Color=c, Roughness=.12, Coat_Weight=.6)
    return m

# ---------------------------------------------------------------- ADEGAN
SUNS = (268, 21, 6.5, (1, .70, .44))
def s01(n):
    world(n, 130, fog=(260, 3600, .93, (.95, .50, .36)), sun=(250, 24, 6.5, (1, .70, .44)), seed=4); hi_leds()
    cam("S01", [(0, (-4, 10, 30), -78, 26, 330), (.8, (-4, 0, 26), -86, 17, 205), (1.54, (-4, 0, 24), -92, 9, 128)], 24, fill=0)
def s02(n):
    world(n, 0); street(n, 30, 5); c = cam("S02", [(1.54, (4, STR + 10, 2.0), -92, 3, 7.5), (3.4, (4, STR + 14, 2.0), -86, 4, 7.5), (5.36, (4, STR + 19, 2.1), -90, 3, 7.5)], 28, focus=2.2, fstop=2.2)
    a = hud(phone("hp1", "ph_wa", hsize(.60, 2.2), (0, 0, 0)), 0, -.30, 2.2, (0, 0, 8)); pop(a, 1.56, 9, 3.0); bob(a, n, 1, .012)
    b = hud(phone("hp2", "ph_shop", hsize(.60, 2.2), (0, 0, 0)), 0, -.30, 2.2, (0, 0, -8)); pop(b, 3.04, 9, 3.9); g = hud(pic("lg", "logo", hsize(.40, 2.2), em=.95, alpha=True), 0, -.18, 2.2); pop(g, 3.92, 11, None, 5.)
    for i, (im, u, v, t) in enumerate((("st_scarf", -.60, .40, 1.8), ("st_meme", .62, .30, 2.1), ("st_real", -.55, -.62, 2.45), ("st_scarf", .62, -.72, 2.75), ("st_meme", -.62, .36, 4.2), ("st_scarf", .62, .34, 4.45), ("st_real", .6, -.6, 4.7))):
        s = hud(pic(f"s{i}", im, hsize(.17, 2.05), em=.9, alpha=True), u, v, 2.05, (0, 0, (-1) ** i * 9)); pop(s, t, 9, 3.0 if t < 3 else None); sway(s, n, 5, 3, i)
def s03(n):
    world(n, 0); AVOID[:] = [(3.5, STR - 4, 2.4), (3.6, STR - 7.5, 2.2)]; street(n, 22, 8); a = Actor("mas", "talk1", (2.9, STR - 4.4, .13), R(12), 40); a.hold_phone("ph_shop"); Actor("ibu", "laugh1", (4.3, STR - 3.8, .13), R(-30), 60)
    cam("S03", [(5.36, (3.6, STR - 4, 1.25), -88, 4, 4.6), (8.46, (3.6, STR - 4, 1.32), -93, 3, 3.7)], 30, focus=2.6, fstop=5.6)
    c = hud(pic("nw", "nw_duit", hsize(.34, 2.0), em=.85), 0, .21, 2.0, (0, 0, -3)); pop(c, 5.42, 10); bob(c, n, 1, .008)
    z = hud(text("rp0", "Rp0", hsize(.17, 1.9), P("gold"), P("gold")), 0, -.42, 1.9); pop(z, 7.62, 9, None, 2.6); flash(7.64, (3.6, STR - 7, 2), 500)
def s04(n):
    studio(n); Actor("mas", "talk1", (.35, -.45, .22), R(14), 80); Actor("neng", "laugh1", (-1.35, -.35, .22), R(28), 30); Actor("bapak", "talk2", (1.45, 1.5, .22), R(-10), 120); Actor("cewek", "talk2", (-.5, -.6, .22), R(5), 210); crowd([(-1.9 + i * .62, -4.3 - (i % 2) * .6, math.pi) for i in range(7)], n + TAIL, 4, False)
    cam("S04", [(8.46, (0, .6, 2.1), -100, 8, 11), (11.1, (0, .8, 1.9), -92, 5, 8.2), (13.4, (0, .8, 1.85), -84, 4, 7.2), (15.04, (0, .8, 1.85), -80, 4, 6.8)], 24, fill=2.2)
    k = hud(pic("asli", "asli", hsize(.33, 2.4), em=.9), 0, .16, 2.4, (0, 0, -4)); pop(k, 8.52, 11); bob(k, n, 1, .01); y = hud(text("th", "2019", hsize(.13, 2.2), P("yellow"), P("dark")), 0, -.40, 2.2); pop(y, 13.5, 9, None, 1.5)
    for i in range(4): flash(8.6 + i * .11, (-2 + i * 1.4, -4, 2.4), 260, (1, 1, 1))
def s05(n):
    world(n, 0); street(n, 20, 11); model("round_wooden_table_01", (3.6, STR - 6, .13), .8); lp = model("classic_laptop", (3.6, STR - 6, .94), 1., 0)
    cam("S05", [(15.04, (3.6, STR - 6, 1.5), -84, 5, 3.4), (18.6, (3.6, STR - 6, 1.5), -95, 3, 2.9)], 28, focus=2.2, fstop=2.2)
    e = hud(pic("ui", "edit_ui", hsize(.36, 2.2), em=1.0, thick=.05), 0, .17, 2.2, (0, 0, 0)); pop(e, 15.06, 9)
    for i, (im, u, v) in enumerate((("st_scarf", -.62, -.44), ("st_real", .62, -.44), ("st_meme", .0, -.42))): s = hud(pic(f"e{i}", im, hsize(.17, 2.0), em=.9, alpha=True), u, v, 2.0, (0, 0, (-1) ** i * 8)); pop(s, 15.7 + i * .28, 8); sway(s, n, 6, 3, i)
    a = hud(text("ai", "PAKAI AI", hsize(.075, 1.9), P("cyan"), P("dark")), 0, .02, 1.8); pop(a, 17.24, 8); sparks(n, (3.6, STR - 7, 1.6), 2.2, 60, "pink")
def s06(n):
    world(n, 30); X, Y = 3.5, -66.; m, sd = P("pink"), P("chrome"); f = text("free", "FREE", 5.2, P("yellow"), P("maroon"), loc=(X, Y, .2)); q = text("prik", "PRIKITIW", 3.1, m, P("maroon"), loc=(X, Y - .2, .2)); z = text("gab", "FREE\nKITIW", 5.0, m, P("maroon"), loc=(X, Y, 6.2)); g = pic("mm", "st_meme", 6.6, (X, Y + 1.5, 13.4), 0, .85, alpha=True)
    CAM["sid"] = "S06"; cam("S06", [(18.6, (X, Y, 7.0), -97, 2, 34), (20.4, (X, Y, 7.6), -88, 1.5, 30), (21.92, (X, Y, 8.4), -84, 2, 33)], 26, fill=0)
    pop(f, 18.62, 9, 20.92); pop(g, 18.9, 12); pop(q, 19.74, 10, 20.92); fly(f, 18.62, 19.7, (X, Y, 5.6), (X, Y, 5.2), 0); fly(q, 20.4, 20.9, (X, Y - .2, .8), (X, Y - .2, 3.0), 0, "in"); pop(z, 20.94, 9); confetti(n, 20.94, (X, Y - 4, 8), 170, 2, 16, size=.16, g=12); shake(20.94, .35); flash(20.95, (X, Y - 8, 6), 16000, (1, .4, .7), 2)
    E.area("neon", (X, Y - 6, 1), (X, Y, 6), 6, 500, (1, .3, .6)); crowd([(X - 12 + i * 2.7, Y - 9 + (i % 3) * 2, math.pi + .1 * (i % 5 - 2)) for i in range(10) if abs(i * 2.7 - 12) > 5], n + TAIL, 3, False)
def s07(n):
    world(n, 130, fog=(260, 3600, .93, (.95, .50, .36)), seed=7); hi_leds(); cam("S07", [(21.92, (-4, 0, 34), -70, 14, 190), (24.8, (-4, 0, 34), -108, 11, 165)], 24, fill=.5)
    a = hud(phone("th", "threads", hsize(.56, 2.4), em=1.1), 0, -.36, 2.4, (0, 0, 6)); pop(a, 21.94, 10); bob(a, n, 1, .01); d = hud(text("tg", "10 DES", hsize(.10, 2.2), P("yellow"), P("dark")), 0, -.56, 2.2); pop(d, 23.4, 8, None, 1.6)
def s08(n):
    EV.update(range(1, n + TAIL + 1));    world(n, 0); street(n, 46, 21); Actor("neng", "walk1", (3.2, STR + 24, .13), 0, 4).walk(n + TAIL); Actor("mas", "walk4", (4.4, STR + 24.6, .13), 0, 18).walk(n + TAIL); Actor("mbak", "walk2", (5.6, STR + 22, .13), 0, 9).walk(n + TAIL); Actor("ojol", "walk3", (2.2, STR + 3, .13), math.pi, 2).walk(n + TAIL)
    cam("S08", [(24.8, (6.4, STR + 12, 2.3), -124, 12, 12), (26.7, (6.0, STR + 18, 2.1), -112, 6, 9.5), (28.72, (2.4, STR + 24, 2.0), -66, 5, 9.5)], 24, fill=.6); sparks(n, (4, STR + 14, 3), 6, 60)
    sc = bpy.context.scene; ys = []                                            # buang untaian lampu yang ditembus kamera di detik pertama
    for f in range(1, 31): sc.frame_set(f); ys.append(sc.camera.matrix_world.translation.y)
    for o in [o for o in bpy.data.objects if o.data and o.data.name == "lampu_gantung" and min(ys) - .3 < o.location.y < max(ys) + .3]: print("DONE buang", o.name, round(o.location.y, 1)); bpy.data.objects.remove(o)
def s09(n):
    world(n, 0); AVOID[:] = [(5.5, STR - .5, 4.6)]; street(n, 18, 31); y = STR - .5; Actor("ibu", "talk2", (7.6, y + .5, .13), R(-60), 20); Actor("cewek", "talk1", (6.5, y - .9, .13), R(125), 90); Actor("abang", "laugh2", (6.3, y + 1.3, .13), R(60), 140); Actor("mbak", "wave1", (7.4, y + 2.6, .13), R(-50), 30)
    cam("S09", [(28.72, (7.6, y + .6, 1.9), 206, 8, 7.8), (31.2, (7.8, y + .5, 1.9), 192, 6, 6.6), (33.56, (7.9, y + .4, 1.9), 180, 5, 6.2)], 24, focus=5., fstop=4.5, fill=1.3)
    b = hud(pic("bb", "bb_seblak", hsize(.25, 3.), em=.9), 0, .40, 3., (0, 0, 3)); pop(b, 28.8, 10); bob(b, n, 1, .01); t = hud(text("ik", "BIAYA IKLAN", hsize(.052, 2.4), P("white"), P("dark")), 0, -.33, 2.4); pop(t, 30.5, 8); z = hud(text("rp", "Rp0", hsize(.13, 2.4), P("gold"), P("maroon")), 0, -.55, 2.4); pop(z, 30.72, 9, None, 2.4)
def s10(n):
    world(n, 30); X, Y = 4, -70; led("wall", "crowd", 17, (X, Y + 4, 2.4), 0, 1.25); bm = WF.bmesh.new(); WF.box(bm, (X, Y + 4.6, .8), (24, 1.6, 1.6), 0, 0, .08); WF.fin(bm, "kaki", [P("dark")]); rnd = random.Random(4); crowd([(X + rnd.uniform(-9, 9), Y - 2 - rnd.uniform(0, 9), math.pi + rnd.uniform(-.3, .3)) for _ in range(26)], n + TAIL, 6, False)
    Actor("abang", "wave1", (X - 1.7, Y - 9.4, .13), math.pi - .3, 10); Actor("mbak", "talk1", (X + 1.5, Y - 9.8, .13), math.pi + .4, 60)
    cam("S10", [(33.56, (X, Y, 4.6), -100, 5, 20), (35.2, (X, Y, 5.0), -90, 3, 17), (38.5, (X, Y, 5.6), -82, 3, 19)], 24, fill=.9)
    c = hud(pic("inv", "kontrak", hsize(.44, 2.6), em=.55), 0, -.04, 2.6, (0, 0, -6)); pop(c, 33.6, 9, 35.1); st = hud(text("x", "TANPA\nENDORSE", hsize(.085, 2.4), P("red"), P("white")), 0, .12, 2.35, (0, 0, 12)); pop(st, 34.3, 7, 35.1); shake(34.32, .05); w = hud(text("wj", "WAJAH INI", hsize(.085, 2.4), P("yellow"), P("maroon")), 0, -.36, 2.4); pop(w, 35.6, 9)
def s11(n):
    world(n, 0); street(n, 24, 41); cam("S11", [(38.5, (4, STR, 1.9), -86, 3, 6), (40.48, (4, STR + 1, 1.9), -91, 3, 5.2)], 28, focus=2.0, fstop=2.2)
    a = hud(phone("sc", "ph_shop", hsize(.70, 2.0)), 0, -.12, 2.0, (0, 0, 0)); pop(a, 38.44, 5); s = bpy.data.objects[a["scr"]]; m = s.data.materials[0]; nt = m.node_tree; im = next(x for x in nt.nodes if x.type == "TEX_IMAGE"); im.extension = "REPEAT"; tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); nt.links.new(tc.outputs["UV"], mp.inputs[0]); nt.links.new(mp.outputs[0], im.inputs[0]); L = mp.inputs["Location"]
    f1 = fr(39.35)
    for f in range(1, f1 + 1): u = f / f1; L.default_value = (0, -3 * (1 - (1 - u) ** 2.4) , 0); L.keyframe_insert("default_value", frame=f)
    t = hud(text("stop", "STOP!", hsize(.12, 1.8), P("red"), P("white")), 0, .30, 1.75, (0, 0, 7)); pop(t, 39.38, 7); shake(39.38, .04); s1 = hud(pic("b", "st_meme", hsize(.30, 1.7), em=.95, alpha=True), .18, -.30, 1.7, (0, 0, -6)); pop(s1, 39.42, 8)
def coin_mesh():
    me = bpy.data.meshes.get("koin")
    if not me: bm = WF.bmesh.new(); WF.cyl(bm, (0, 0, -.012), .1, .1, .024, 28, 0); WF.cyl(bm, (0, 0, -.015), .075, .075, .03, 28, 0); me = bpy.data.meshes.new("koin"); bm.to_mesh(me); bm.free(); me.materials.append(P("gold")); me.transform(WF.Matrix.Rotation(math.pi / 2, 4, "X"))
    return me
def coins(n, t0, t1, a, b, k=60, arc=2., spread=.4, seed=0, s=1.):
    rnd = random.Random(seed)
    for i in range(k):
        o = WF.inst(coin_mesh(), a, s); u = i / k; ta = t0 + (t1 - t0) * u; f0, f1 = fr(ta), fr(ta + .75); p = Vector(a) + Vector([rnd.uniform(-spread, spread) for _ in range(3)]); q = Vector(b) + Vector([rnd.uniform(-spread, spread) for _ in range(3)]); _vis(o, f0); K.arc_move(o, f0, f1, tuple(p), tuple(q), arc * rnd.uniform(.7, 1.3), "lin")
        for f in (f0, f1): o.rotation_euler = (i, f * .35, i * 2); o.keyframe_insert("rotation_euler", frame=f)
        _vis(o, f1 + 1, False)
def s12(n):
    world(n, 0); AVOID[:] = [(4, STR - 6, 2.4)]; street(n, 40, 51); cam("S12", [(40.48, (4, STR - 5, 1.85), -84, 3, 7.2), (43.52, (4, STR - 5, 1.85), -96, 3, 6.6)], 24, fill=1.1); pic("ps", "pot_sule", 1.55, (3.02, STR - 5, 1.15), R(-12), .85); o = pic("po", "pot_ozy", 1.75, (4.95, STR - 5, 1.08), R(12), .85); pop(o, 41.7, 10)
    coins(n, 41.9, 43.3, (3.0, STR - 5.3, 2.6), (4.95, STR - 5.3, 1.7), 80, .8, .22, 3, .9); sparks(n, (4, STR - 6, 2), 2.5, 40, "gold")
def s13(n):
    stage(n, [("tv_ozy", 4.2, 0, 1.75, 0), ("nw_ozy", 3.5, -5, 2.0, R(12)), ("q_ozy", 3.5, 5, 2.0, R(-12))], 3, 66); cam("S13", [(43.52, (0, 3, 3.6), -98, 3, 17), (45.4, (0, 3, 3.5), -90, 2, 13), (47.64, (0, 3, 3.6), -83, 4, 12)], 24, fill=.2)
    for i, h in enumerate((.35, .55, .85, 1.25, 1.8)):
        bm = WF.bmesh.new(); WF.box(bm, (0, 0, h / 2), (.5, .5, h), 0, 0, .04); b = WF.fin(bm, f"bar{i}", [P("green") if i < 4 else P("gold")], (-1.6 + i * .8, .4, 1.2)); b.scale = (1, 1, .001); anim(b, "scale", fr(45.2 + i * .16), fr(45.2 + i * .16) + 11, (1, 1, .001), (1, 1, 1), "back")
    t = hud(text("nk", "ORDERAN NAIK", hsize(.058, 3.), P("yellow"), P("maroon")), 0, .43, 3.); pop(t, 45.9, 9); confetti(n, 46.0, (0, .5, 4), 150, 4, 8)
def s14(n):
    stage(n, [("pot_ozy", 2.9, -1.62, 2.0, R(6)), ("pot_sulezy", 2.9, 1.62, 2.0, R(-6))], 5, 54); a = text("mirip", "=", 1.1, P("yellow"), P("maroon"), loc=(0, 4.6, 3.5)); cam("S14", [(47.64, (-.9, 4, 3.4), -97, 2, 9.5), (49.6, (.7, 4, 3.4), -87, 2, 10), (52.24, (0, 4, 3.4), -90, 2, 12.8)], 24, fill=.2); pop(a, 49.9, 9, None, 3.1)
    t = hud(text("mn", "CUMA MENIRUKAN", hsize(.050, 3.), P("pink"), P("dark")), 0, -.36, 3.); pop(t, 48.9, 9); flash(47.7, (-3, 1, 4), 900); flash(49.9, (2, 1, 4), 900)
def s15(n):
    world(n, 0); AVOID[:] = [(4, STR - 1, 3), (4, STR - 6, 2.4)]; street(n, 18, 61); gate((4, STR + 3.2, 0), "bg_gratis", 5.2)
    for i, (c, a, x, y, r) in enumerate((("ibu", "wave1", 3.0, -1.3, 10), ("bapak", "laugh1", 3.9, -.5, 0), ("mbak", "wave1", 4.75, -1.2, -8), ("abang", "dance2", 5.6, -.2, -15), ("neng", "laugh2", 2.2, .1, 20))): Actor(c, a, (x, STR + y, .13), R(r), 20 + i * 37)
    cam("S15", [(52.24, (3.9, STR - .6, 1.6), -97, 4, 6.4), (54.6, (3.95, STR - .4, 2.1), -89, 2, 6.0), (57.04, (3.95, STR - .4, 2.4), -85, 2, 6.8)], 24, fill=1.3)
    c = hud(pic("q", "q_gratis", hsize(.30, 3.), em=.9), 0, .40, 3., (0, 0, -3)); pop(c, 52.4, 10, 54.2); confetti(n, 54.1, (4, STR - 1, 2.6), 160, 6, 5)
def gate(loc, img, w):
    x, y, z = loc; h = w / Q.asp(img); led("gb", img, w, (x, y, 4.0), 0, 1.2); bm = WF.bmesh.new()
    for s in (-1, 1): WF.box(bm, (x + s * w / 2, y + .2, 2.9), (.34, .34, 5.8), 0, 0, .05); WF.box(bm, (x + s * w / 2, y + .02, 2.9), (.06, .02, 5.4), 1)
    WF.fin(bm, "gapura", [P("maroon"), P("yellow")])
def tower(n, **k):
    """lobi menara korporat: plaza granit, kanopi, logo merek besar fiktif"""
    world(n, 26, **k); X, Y = 3.5, -70.; bm = WF.bmesh.new(); WF.box(bm, (X, Y + 9, 6), (26, 10, 12), 0, 0, .1); WF.box(bm, (X, Y + 3.8, 5.6), (22, .2, 9.6), 1); [WF.box(bm, (X - 11 + i * 2.2, Y + 3.6, 5.6), (.14, .3, 9.8), 2) for i in range(11)]; WF.box(bm, (X, Y + 1.8, 5.1), (12, 4.4, .3), 2, 0, .05); [WF.box(bm, (X, Y - .4 + i * .5, .1 + i * .14), (15 - i, .6, .24), 0) for i in range(4)]; WF.box(bm, (X, Y + 8.6, 40), (24, 9, 56), 3)
    WF.fin(bm, "menara_b", [FM.pbr("granit", "granite_tile", 3, "#A8A29A", wet=.35), FM.solid("kaca_g", "#16222E", .05, .5, coat=1.), P("chrome"), FM.solid("kaca_g2", "#24384A", .08, .7, coat=1.)]); led("corp", "bg_corp", 7.6, (X, Y + 3.2, 6.0), 0, 1.6); E.area("lobi", (X, Y + 1.5, 4.8), (X, Y + 1, 0), 6, 900, (1, .86, .68)); return X, Y
def s16(n):
    X, Y = tower(n); Actor("bos", "talk2", (X, Y - 2.6, .13), R(5), 200); Actor("kantor", "talk1", (X - 1.5, Y - 2.1, .13), R(22), 60); Actor("karir", "talk1", (X + 1.5, Y - 2.1, .13), R(-22), 160)
    cam("S16", [(57.04, (X, Y, 7.6), -97, -6, 15), (58.6, (X, Y - 1.5, 3.6), -91, 1, 9), (60.3, (X, Y - 2.2, 2.0), -86, 3, 6.6)], 24, fill=1.4); c = hud(pic("q", "q_besar", hsize(.30, 3.), em=.8), 0, .23, 3., (0, 0, 3)); pop(c, 57.9, 10)
def s17(n):
    law(n); p = quad("uu", 1.5, 1.95, FM.image("g_uu", Q.tx("uu"), .55), (.25, .25, .80), 0, .04); p.rotation_euler.x = R(-8); pop(p, 60.34, 9, 66.75); model("book_encyclopedia_set_01", (1.75, .3, .78), .55, .3); g = palu((-.95, -.55, .78))
    k = quad("kt", 1.2, 1.56, FM.image("g_kontrak", Q.tx("kontrak"), .5), (.15, -.75, .86)); k.rotation_euler.x = R(-52); pop(k, 66.9, 10)
    cam("S17", [(60.3, (.1, 0, 1.6), -104, 10, 5.6), (62.6, (.2, .1, 1.75), -92, 5, 3.6), (66.6, (.25, .1, 1.7), -86, 5, 3.1), (68.0, (.15, -.4, 1.5), -90, 24, 3.4), (70.68, (.15, -.4, 1.5), -95, 27, 3.1)], 24, fill=.35)
    f = fr(62.62); [anim(g, "rotation_euler", a, b, (0, R(x), .4), (0, R(y), .4), e) for a, b, x, y, e in ((f - 12, f - 4, 0, -38, "out"), (f - 4, f, -38, 0, "in"))]; shake(62.62, .03); t = hud(text("wj", "IZIN TERTULIS", hsize(.052, 2.), P("red"), P("white")), 0, -.36, 1.9, (0, 0, 4)); pop(t, 67.5, 8); shake(67.52, .03); s = cap((.62, -.72, 1.42)); _vis(s, fr(67.7)); [_vis(c, fr(67.7)) for c in s.children]; fly(s, 68.2, 68.55, (.62, -.9, 2.1), (.62, -.90, 1.12), 0, "in"); s.rotation_euler.x = R(38)
def palu(loc):
    bm = WF.bmesh.new(); WF.limb(bm, (0, 0, .22), (.62, 0, .16), .028, .035, 0); q = WF.bmesh.ops.create_cone(bm, cap_ends=True, segments=28, radius1=.1, radius2=.1, depth=.34, matrix=WF.Matrix.Translation((0, 0, .22))); [setattr(f, "smooth", len(f.verts) == 4) for f in {f for v in q["verts"] for f in v.link_faces}]
    for z in (.1, .34): WF.cyl(bm, (0, 0, z - .02), .108, .108, .04, 28, 1)
    b = WF.fin(bm, "palu", [FM.solid("mahoni", "#5A2412", .22, coat=1., noise=.4, nsc=8, obj=True), P("gold")], loc); bm = WF.bmesh.new(); WF.cyl(bm, (0, 0, 0), .2, .19, .05, 32, 0); WF.fin(bm, "alas_p", [FM.solid("mahoni", "#5A2412", .22)], loc); return b
def cap(loc):
    bm = WF.bmesh.new(); WF.box(bm, (0, 0, .03), (.34, .2, .06), 0, 0, .02); WF.limb(bm, (0, 0, .06), (0, 0, .3), .035, .05, 1); WF.ball(bm, (0, 0, .33), .065, 1); return WF.fin(bm, "cap", [P("red"), FM.solid("mahoni", "#5A2412", .22, coat=1.)], loc)
def s18(n):
    ev(75.2, -1, 1);    X, Y = tower(n); Actor("ibu", "wave1", (X - .95, Y - 14.75, .13), R(12), 15); Actor("bapak", "laugh1", (X + .5, Y - 14.6, .13), R(-6), 60); b1 = Actor("bos", "talk2", (X - .4, Y - 5.2, .13), 0, 260); Actor("kantor", "talk1", (X + 1.3, Y - 4.8, .13), R(-14), 90)
    for i in range(4): model("concrete_road_barrier", (X - 3.3 + i * 2.2, Y - 7.2, .13), 1.2, 0)
    w = led("izin", "bg_izin", 2.9, (X, Y - 7.85, .95), 0, 1.5); pop(w, 77.0, 10); st = stall("lpx", "sp_bakso", (X - 2.7, Y - 12.6, .12), R(20), TENDA[1], seed=3); pop(st, 69, 1, 74.98); g = quad("gg", 2.6, .585, FM.image("led_bg_gratis", Q.tx("bg_gratis"), 1.2), (X + 1.75, Y - 12.2, 1.9), R(-12), .06); pop(g, 69, 1, 74.98)
    cam("S18", [(70.68, (X - .2, Y - 14.4, 1.7), -98, 4, 6.0), (75.18, (X, Y - 14.2, 1.7), -84, 4, 5.4), (75.21, (X, Y - 6.2, 2.6), -99, 9, 7.9), (79.54, (X, Y - 6.2, 2.3), -86, 4, 6.9)], 24, fill=1.4)
    h = hud(text("hati", "KEBAIKAN", hsize(.066, 3.), P("yellow"), P("maroon")), 0, .40, 3.); pop(h, 72.6, 9, 74.2); q = hud(text("clh", "BUKAN CELAH HUKUM", hsize(.045, 3.), P("red"), P("white")), 0, .40, 2.9, (0, 0, 4)); pop(q, 74.4, 8, 76.3); shake(77.02, .06); confetti(n, 72.6, (X, Y - 15, 2.4), 70, 3, 4)
def s19(n):
    world(n, 0); AVOID[:] = [(4, STR - 2, 3), (4, STR - 6, 2.4)]; street(n, 30, 71); a = Actor("neng", "laugh1", (3.1, STR - 2, .13), R(12), 100); Actor("abang", "talk1", (4.5, STR - 1.7, .13), R(-20), 40).hold_phone("ph_wa", "Left"); Actor("mbak", "talk2", (5.6, STR - 1.2, .13), R(-32), 200); a.hold_phone("ph_shop")
    cam("S19", [(79.54, (4.1, STR - 1.8, 1.45), -84, 4, 5.4), (82.68, (4.1, STR - 1.8, 1.5), -95, 3, 4.6)], 26, focus=4.6, fstop=2., fill=1.1); b = hud(pic("m", "meme", hsize(.24, 2.8), em=.9), 0, .42, 2.8, (0, 0, -3)); pop(b, 79.6, 9); t = hud(text("cp", "CAPTIONNYA?", hsize(.055, 2.6), P("yellow"), P("maroon")), 0, .12, 2.6, (0, 0, 3)); pop(t, 81.64, 8)
def s20(n):
    world(n, 130, fog=(300, 4200, .92, (.95, .50, .36)), seed=9); hi_leds(); z = text("fk", "FREEKITIW", 11, P("pink"), P("maroon"), loc=(-4, -58, 13)); cam("S20", [(82.68, (-4, -30, 26), -97, 9, 120), (84.4, (-4, 20, 30), -88, 17, 215), (86.6, (-4, 160, 0), -80, 27, 560)], 24, fill=0); pop(z, 82.74, 10)
    for i in range(3): confetti(n, 83.2 + i * .5, (-40 + i * 36, -50, 34), 70, i, 60, size=.8, g=40)

def crisp():
    """alfa rambut & baju dibuat tegas supaya tidak berbintik di sampel rendah"""
    for m in bpy.data.materials:
        k = m.name.split(".")[1] if m.name.startswith("Human.") else ""
        if not k or k.startswith(("eye", "high-poly")): continue
        nt = m.node_tree; b = next((x for x in nt.nodes if x.type == "BSDF_PRINCIPLED"), None); hair = k.startswith(("short", "long", "ponytail", "toigo_curled"))
        if b and b.inputs["Alpha"].is_linked:
            g = nt.nodes.new("ShaderNodeMath"); g.operation = "GREATER_THAN"; g.inputs[1].default_value = .28 if hair else .5; nt.links.new(b.inputs["Alpha"].links[0].from_socket, g.inputs[0]); nt.links.new(g.outputs[0], b.inputs["Alpha"])
        if hair and b: b.inputs["Roughness"].default_value = .6; b.inputs["Specular IOR Level"].default_value = .18

SC = {f"S{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 21)}
RES, SMP = (864, 1536), 4
def main():
    global RES, SMP
    ap = argparse.ArgumentParser(); ap.add_argument("--scene", required=True); ap.add_argument("--out", required=True); ap.add_argument("--res", default="864x1536"); ap.add_argument("--samples", type=int, default=4); ap.add_argument("--frames"); ap.add_argument("--sparse", action="store_true"); a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
    RES, SMP = tuple(map(int, a.res.split("x"))), a.samples; t0, t1, gf, n = K.scene_range(a.scene); CAM["sid"] = a.scene; SC[a.scene](n); sc = bpy.context.scene; sc.cycles.use_light_tree = False; nt = n + TAIL; crisp();
    for m in bpy.data.materials: m.cycles.emission_sampling = "NONE"                 # cahaya datang dari HDRI/matahari/lampu area, bukan tiap jendela
    sc.frame_start, sc.frame_end = 1, nt; os.makedirs(f"{a.out}/frames", exist_ok=True)
    json.dump({"scene": a.scene, "t0": t0, "t1": t1, "global_f0": gf, "n": n, "tail": TAIL, "fps": 30, "res": list(RES), "frames": {f: {} for f in range(1, nt + 1)}}, open(f"{a.out}/anchors.json", "w"))
    todo = [f for q in a.frames.split(",") for f in range(int(q.split("-")[0]), int(q.split("-")[-1]) + 1) if f <= nt] if a.frames else [f for f in range(1, nt + 1) if not a.sparse or f % 2 or f == nt or f in EV]; import time; todo = list(todo); print("TODO", a.scene, len(todo), "/", nt, flush=True)
    for f in todo:
        p = f"{a.out}/frames/{f:04d}.png"
        if os.path.exists(p) and not a.frames: continue
        t = time.time(); sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True); print("F", a.scene, f, round(time.time() - t, 1), flush=True)
    import resource; print("RAM", a.scene, round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 1), "GB"); print("DONE", a.scene, nt)
if __name__ == "__main__": main()
