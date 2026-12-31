"""Pustaka karakter manusia realistis (MakeHuman/MPFB, aset CC0) -> satu .blend per karakter.
   BLENDER_USER_RESOURCES=<profil mpfb> python3 render/frk_chars.py OUTDIR [nama...]"""
import bpy, sys, os, glob, importlib, math, random
from mathutils import Vector
OUT = sys.argv[1]; SEL = sys.argv[2:]
bpy.ops.preferences.addon_enable(module="bl_ext.user_default.mpfb")
P = "bl_ext.user_default.mpfb.services."
HS = importlib.import_module(P + "humanservice").HumanService
TS = importlib.import_module(P + "targetservice").TargetService
D = os.path.join(os.environ["BLENDER_USER_RESOURCES"], "extensions/.user/user_default/mpfb/data")

def find(kind, name, ext):
    r = glob.glob(f"{D}/{kind}/{name}/*.{ext}")
    if not r: raise SystemExit(f"tak ada {kind}/{name}")
    return sorted(r, key=len)[0]

# gender 0 = perempuan, 1 = laki-laki. warna = pengali pakaian (None = tekstur asli)
C = {
 "bapak":  dict(g=1, age=.62, mus=.5, w=.72, h=.45, skin="middleage_asian_male", cl=[("namuhekam_male_polo_shirt", (.55,.10,.13)), ("toigo_wool_pants", (.10,.10,.13)), ("shoes03", None)], hair=("short02", (.03,.03,.03)), brow="eyebrow006", tan=.72),
 "abang":  dict(g=1, age=.45, mus=.55, w=.5, h=.5, skin="young_asian_male", cl=[("namuhekam_male_polo_shirt", (.88,.62,.20)), ("cortu_cargo_pants", (.35,.32,.27)), ("shoes02", None)], hair=("short04", (.02,.02,.02)), brow="eyebrow001", tan=.62),
 "mas":    dict(g=1, age=.42, mus=.5, w=.45, h=.58, skin="young_asian_male", cl=[("male_casualsuit03", None), ("shoes04", None)], hair=("short01", (.05,.035,.03)), brow="eyebrow002", tan=.78),
 "ojol":   dict(g=1, age=.5, mus=.5, w=.56, h=.48, skin="middleage_asian_male", cl=[("male_casualsuit06", None), ("shoes01", None)], hair=("short01", (.02,.02,.02)), brow="eyebrow006", tan=.6),
 "kaos":   dict(g=1, age=.38, mus=.45, w=.42, h=.52, skin="young_asian_male", cl=[("male_casualsuit05", None), ("shoes05", None)], hair=("short03", (.03,.02,.02)), brow="eyebrow001", tan=.7),
 "bos":    dict(g=1, age=.66, mus=.5, w=.66, h=.58, skin="middleage_asian_male", cl=[("toigo_male_suit_3", (.16,.18,.26)), ("shoes06", None)], hair=("short02", (.06,.06,.065)), brow="eyebrow006", tan=.85),
 "kantor": dict(g=1, age=.45, mus=.5, w=.5, h=.6, skin="young_asian_male", cl=[("toigo_male_suit_tie_and_jacket", (.35,.37,.42)), ("shoes06", None)], hair=("short04", (.02,.02,.02)), brow="eyebrow001", tan=.82),
 "ibu":    dict(g=0, age=.62, mus=.4, w=.7, h=.4, skin="middleage_asian_female", cl=[("mindfront_kimono", (.62,.20,.34)), ("toigo_ballet_flats", (.1,.08,.08))], hair=None, hijab=(.72,.30,.40), brow="eyebrow010", tan=.6),
 "mbak":   dict(g=0, age=.42, mus=.4, w=.45, h=.5, skin="young_asian_female", cl=[("toigo_fisherman_sweater", (.80,.76,.68)), ("toigo_wool_pants", (.20,.25,.38)), ("toigo_flats", (.6,.5,.42))], hair=None, hijab=(.36,.44,.40), brow="eyebrow010", tan=.68),
 "neng":   dict(g=0, age=.38, mus=.4, w=.42, h=.55, skin="young_asian_female", cl=[("joepal_crude_t-shirt_female", (.16,.45,.52)), ("toigo_wool_pants", (.24,.33,.50)), ("shoes02", None)], hair=("long01", (.05,.03,.025)), brow="eyebrow010", tan=.74),
 "karir":  dict(g=0, age=.48, mus=.4, w=.45, h=.6, skin="young_asian_female", cl=[("toigo_female_suit", (.55,.12,.18)), ("toigo_flats", (.08,.06,.06))], hair=("toigo_curled_under_bob", (.03,.02,.02)), brow="eyebrow010", tan=.74),
 "cewek":  dict(g=0, age=.36, mus=.45, w=.45, h=.48, skin="young_asian_female", cl=[("toigo_fisherman_sweater", (.85,.72,.40)), ("toigo_wool_pants", (.16,.17,.22)), ("shoes05", None)], hair=("ponytail01", (.04,.025,.02)), brow="eyebrow010", tan=.8),
}

def skin_mat(name, src, tan):
    """kulit: tekstur + SSS (subsurface scattering) + bump pori prosedural + roughness bervariasi"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links
    b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    tx = N.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(src, check_existing=True)
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1
    c = (1.0, tan ** .55 * .94, tan ** .95 * .82); k = tan ** .45
    mx.inputs[7].default_value = (c[0] * k, c[1] * k, c[2] * k, 1)
    L.new(tx.outputs[0], mx.inputs[6]); L.new(mx.outputs[2], b.inputs["Base Color"])
    ns = N.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = 420; ns.inputs["Detail"].default_value = 3
    tc = N.new("ShaderNodeTexCoord"); L.new(tc.outputs["UV"], ns.inputs["Vector"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .22; bp.inputs["Distance"].default_value = .002
    L.new(ns.outputs[0], bp.inputs["Height"]); L.new(bp.outputs[0], b.inputs["Normal"])
    mr = N.new("ShaderNodeMapRange"); mr.inputs[3].default_value = .36; mr.inputs[4].default_value = .62
    L.new(ns.outputs[0], mr.inputs[0]); L.new(mr.outputs[0], b.inputs["Roughness"])
    b.inputs["Subsurface Weight"].default_value = .22; b.inputs["Subsurface Radius"].default_value = (1, .32, .16)
    b.inputs["Subsurface Scale"].default_value = .012; b.inputs["Specular IOR Level"].default_value = .45
    return m

lin = lambda c: tuple((x / 12.92 if x < .04045 else ((x + .055) / 1.055) ** 2.4) for x in c)
def tint(mat, col, gain=1.6):
    col = lin(col)
    nt = mat.node_tree; N, L = nt.nodes, nt.links
    b = next((n for n in N if n.type == "BSDF_PRINCIPLED"), None)
    if not b: return
    inp = b.inputs["Base Color"]
    if inp.links:
        src = inp.links[0].from_socket
        bw = N.new("ShaderNodeRGBToBW"); L.new(src, bw.inputs[0])
        mr = N.new("ShaderNodeMapRange"); mr.inputs[2].default_value = .55; mr.inputs[3].default_value = .45; mr.inputs[4].default_value = 1.15
        L.new(bw.outputs[0], mr.inputs[0])
        vm = N.new("ShaderNodeVectorMath"); vm.operation = "SCALE"; vm.inputs[0].default_value = col
        L.new(mr.outputs[0], vm.inputs["Scale"]); L.new(vm.outputs[0], inp)
    else: inp.default_value = (*col, 1)

def cloth(mat):
    """kain: sheen (fresnel rim) + bump tenun prosedural"""
    nt = mat.node_tree; N, L = nt.nodes, nt.links
    b = next((n for n in N if n.type == "BSDF_PRINCIPLED"), None)
    if not b: return
    for s, v in (("Sheen Weight", .35), ("Sheen Roughness", .4), ("Specular IOR Level", .25)): b.inputs[s].default_value = v
    if not b.inputs["Roughness"].links: b.inputs["Roughness"].default_value = .82
    if not b.inputs["Normal"].links:
        n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 260; n.inputs["Detail"].default_value = 2
        tc = N.new("ShaderNodeTexCoord"); L.new(tc.outputs["UV"], n.inputs["Vector"])
        bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .25; bp.inputs["Distance"].default_value = .004
        L.new(n.outputs[0], bp.inputs["Height"]); L.new(bp.outputs[0], b.inputs["Normal"])

def hijab(body, col):
    """kerudung: selubung dihitung dari permukaan kepala/leher/dada (ray) lalu dihaluskan, bukaan wajah oval"""
    import bmesh, numpy as np
    from mathutils.bvhtree import BVHTree
    dg = bpy.context.evaluated_depsgraph_get(); ev = body.evaluated_get(dg); me = ev.to_mesh()
    V = np.array([v.co[:] for v in me.vertices]); ztop = V[:, 2].max(); H = V[V[:, 2] > ztop - .20]
    cx = H[:, 0].mean(); cy = (H[:, 1].min() + H[:, 1].max()) / 2 + .015; bvh = BVHTree.FromObject(ev, dg)
    NA, NZ = 96, 34; A = np.arange(NA) / NA * 2 * math.pi - math.pi; Z = np.concatenate([[.004], np.linspace(-.006, -.235, NZ - 1)])
    R = np.zeros((NZ, NA)); dr = [Vector((math.sin(a), -math.cos(a), 0)) for a in A]; O = Vector((cx, cy, ztop))
    for i, z in enumerate(Z):
        for k in range(NA):
            o = O + Vector((0, 0, z)); h = bvh.ray_cast(o + dr[k] * .15, -dr[k], .15); R[i, k] = (h[0] - o).length if h[0] else 0
    R[0] = .012; w5 = np.max([np.roll(R, j, 1) for j in range(-6, 7)], 0); G = np.where((np.abs(A) > .9)[None], np.minimum(w5, R + .012), R)
    for i in range(NZ):
        if Z[i] < -.17: G[i] = np.maximum(G[i], G[[j for j in range(NZ) if -.215 < Z[j] < -.10 and Z[j] >= Z[i]]].max(0) * (.80 if Z[i] < -.2 else .9))
    for _ in range(6):
        G = (np.roll(G, 1, 1) + 2 * G + np.roll(G, -1, 1)) / 4; G[1:-1] = (G[:-2] + 2 * G[1:-1] + G[2:]) / 4
    G = np.maximum(G, R) + .012 + .002 * np.sin(A * 5 + Z[:, None] * 70)
    # mantel: turun di atas bahu lalu jatuh ke dada
    NM = 22; Zc = np.zeros((NM, NA)); Rc = np.zeros((NM, NA)); sx, sy = np.abs(np.sin(A)), np.abs(np.cos(A))
    Rm = .165 * sx ** 2 + .125 * sy ** 2
    for i in range(NM):
        f = (i + 1) / 13
        for k in range(NA):
            if f <= 1:
                r = G[-1, k] + (Rm[k] - G[-1, k]) * f; h = bvh.ray_cast(O + dr[k] * r + Vector((0, 0, -.17)), Vector((0, 0, -1)), .4)
                z = (h[0].z - ztop + .022) if h[0] else -.4; base = -.235 - f * .055; Zc[i, k] = max(min(z, -.2), base - f * .07 * sy[k])
            else:
                d = (f - 1) / .7; dep = .05 + .13 * max(0, math.cos(A[k])) ** 2 + .05 * max(0, -math.cos(A[k])); Zc[i, k] = Zc[12, k] - dep * d; r = Rm[k] + .012 * d
                o = O + Vector((0, 0, Zc[i, k])); h = bvh.ray_cast(o + dr[k] * .22, -dr[k], .22)
                if h[0] and sx[k] < .8: r = max(r, (h[0] - o).length + .022)
            Rc[i, k] = r
    for _ in range(5):
        for M in (Zc, Rc): M[:] = (np.roll(M, 1, 1) + 2 * M + np.roll(M, -1, 1)) / 4; M[1:-1] = (M[:-2] + 2 * M[1:-1] + M[2:]) / 4
    f = np.linspace(0, 1, NM)[:, None]; Rc += f * (.006 * np.sin(A * 8 + f * 3) + .003 * np.sin(A * 17 - f * 4))
    ZZ = np.concatenate([np.repeat(Z[:, None], NA, 1), Zc]); G = np.concatenate([G, Rc]); Z = np.concatenate([Z, np.full(NM, -.6)]); NZ += NM
    fz, fh, fw = -.130, .098, .72                                 # bukaan wajah
    bm = bmesh.new(); VV = []
    E = lambda a, z: ((a / fw) ** 2 + ((z - fz) / fh) ** 2)
    for i, z in enumerate(Z):
        row = []
        for k, a in enumerate(A):
            zz = ZZ[i, k]
            row.append(bm.verts.new((cx + math.sin(a) * G[i, k], cy - math.cos(a) * G[i, k], ztop + zz)))
        VV.append(row)
    bm.faces.new(VV[0][::-1])
    par = {VV[i][k]: (A[k], Z[i], i, k) for i in range(NZ) for k in range(NA)}
    for i in range(NZ - 1):
        for k in range(NA):
            j = (k + 1) % NA; a = A[k] + math.pi / NA; z = (Z[i] + Z[i + 1]) / 2
            if E(a, z) > 1: bm.faces.new((VV[i][k], VV[i + 1][k], VV[i + 1][j], VV[i][j]))
    for v in [v for v in bm.verts if not v.link_faces]: bm.verts.remove(v)
    for v in bm.verts:                                           # rapikan tepi jadi oval mulus
        if v.is_boundary and par[v][1] > -.3:
            a, z, i, k = par[v]; e = math.sqrt(E(a, z)); a2, z2 = a / e, fz + (z - fz) / e
            o = Vector((cx + math.sin(a2) * .3, cy - math.cos(a2) * .3, ztop + z2)); h = bvh.ray_cast(o, Vector((-math.sin(a2), math.cos(a2), 0)), .3)
            if h[0]: v.co = h[0] - Vector((-math.sin(a2), math.cos(a2), 0)) * .0075
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    hm = bpy.data.meshes.new("hijab"); bm.to_mesh(hm); bm.free()
    uv = hm.uv_layers.new(name=body.data.uv_layers[0].name)
    for l in hm.loops: c = hm.vertices[l.vertex_index].co; uv.data[l.index].uv = (math.atan2(c.x - cx, cy - c.y) / 6.28 + .5, (c.z - ztop) * 2)
    ho = bpy.data.objects.new("hijab", hm); bpy.context.scene.collection.objects.link(ho)
    for p in hm.polygons: p.use_smooth = True
    so = ho.modifiers.new("s", "SOLIDIFY"); so.thickness = .0035; so.offset = 1
    m = bpy.data.materials.new("hijab_" + body.name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (*lin(col), 1); b.inputs["Roughness"].default_value = .7
    cloth(m); hm.materials.append(m); ev.to_mesh_clear(); return ho

def build(nm):
    c = C[nm]
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module="bl_ext.user_default.mpfb")
    mi = TS.get_default_macro_info_dict()
    mi.update(gender=c["g"], age=c["age"], muscle=c["mus"], weight=c["w"], height=c["h"], proportions=.62, cupsize=.35, firmness=.5)
    mi["race"] = {"asian": .82, "caucasian": .10, "african": .08}
    body = HS.create_human(mask_helpers=True, detailed_helpers=True, extra_vertex_groups=True, feet_on_ground=True, scale=.1, macro_detail_dict=mi)
    TG = os.path.join(os.path.dirname(sys.modules["bl_ext.user_default.mpfb"].__file__), "data/targets/expression/units/asian")
    for t, w in c.get("ex", (("mouth-corner-puller", .75), ("mouth-part-later", .15), ("eye-left-slit", .15), ("eye-right-slit", .15))):
        f = glob.glob(f"{TG}/{t}*.target.gz")
        if f: TS.load_target(body, f[0], weight=w, name=t)
        else: print("tanpa target", t)
    HS.add_builtin_rig(body, "cmu_mb")
    add = lambda k, n, t, s=0: HS.add_mhclo_asset(find(k, n, "mhclo"), body, asset_type=t, subdiv_levels=s, material_type="MAKESKIN")
    add("eyes", "high-poly", "Eyes"); add("eyebrows", c["brow"], "Eyebrows"); add("eyelashes", "eyelashes01", "Eyelashes"); add("teeth", "teeth_base", "Teeth")
    parts = {}
    for n, col in c["cl"]:
        o = add("clothes", n, "Clothes")
        if n in ("toigo_fisherman_sweater", "namuhekam_male_polo_shirt", "joepal_crude_t-shirt_female", "elvs_crude_t-shirt_male"):
            dm = o.modifiers.new("gembung", "DISPLACE"); dm.mid_level = 0; dm.strength = .012
        for ms in o.material_slots:
            if col: tint(ms.material, col)
            cloth(ms.material)
    if c["hair"]:
        o = add("hair", c["hair"][0], "Hair")
        for ms in o.material_slots:
            tint(ms.material, c["hair"][1])
            b = next(n for n in ms.material.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Roughness"].default_value = .42
    dif = [f for f in glob.glob(f"{D}/skins/{c['skin']}/*") if f.lower().endswith((".png", ".jpg", ".jpeg")) and "thumb" not in f and not any(k in f.lower() for k in ("normal", "spec", "bump"))]
    sk = skin_mat("kulit_" + nm, sorted(dif, key=os.path.getsize)[-1], c["tan"])
    body.data.materials.clear(); body.data.materials.append(sk)
    rig = body.parent
    if c.get("hijab"):
        ho = hijab(body, c["hijab"])
        dt = ho.modifiers.new("dt", "DATA_TRANSFER"); dt.object = body; dt.use_vert_data = True; dt.data_types_verts = {"VGROUP_WEIGHTS"}; dt.vert_mapping = "POLYINTERP_NEAREST"
        for b in rig.data.bones: ho.vertex_groups.new(name=b.name)
        bpy.context.view_layer.objects.active = ho; ho.select_set(True)
        bpy.ops.object.datalayout_transfer(modifier="dt"); bpy.ops.object.modifier_apply(modifier="dt")
        ho.parent = rig; am = ho.modifiers.new("arm", "ARMATURE"); am.object = rig
        with bpy.context.temp_override(object=ho): bpy.ops.object.modifier_move_to_index(modifier="arm", index=0)
    # bakar shape key + masker, sisakan armature
    objs = sorted([o for o in bpy.data.objects if o.type == "MESH"], key=lambda o: o is not body)
    dg = bpy.context.evaluated_depsgraph_get()
    for o in objs:
        arm = [m for m in o.modifiers if m.type == "ARMATURE"]
        for m in arm: m.show_viewport = False
        for m in o.modifiers:
            if m.type == "SUBSURF" and o.name != "hijab": m.show_viewport = False
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    for o in objs:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        o.modifiers.clear(); 
        if o.data.shape_keys: o.shape_key_clear()
        o.data = me; am = o.modifiers.new("arm", "ARMATURE"); am.object = rig
        for p in me.polygons: p.use_smooth = True
    for im in bpy.data.images:
        if im.size[0] > 1024 and "kulit" not in im.name: im.scale(1024, 1024 * im.size[1] // im.size[0])
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; o.name = o.data.name = "ch_" + nm; rig.name = rig.data.name = "rig_" + nm
    for pb in rig.pose.bones: pb.rotation_mode = "QUATERNION"
    keep = {b.name for b in rig.data.bones}
    for g in list(o.vertex_groups):
        if g.name not in keep: o.vertex_groups.remove(g)
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=f"{OUT}/{nm}.blend", compress=True)
    print("CHAR", nm, len(o.data.vertices), len(o.data.polygons), [round(x, 2) for x in o.dimensions], [m.name for m in o.data.materials][:9])

os.makedirs(OUT, exist_ok=True)
for n in SEL or list(C): build(n)
