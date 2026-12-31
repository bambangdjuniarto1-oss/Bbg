"""Mesin render realistis frk: HDRI lighting + matahari terarah, AO/fast GI, distance fog (mist), emissive bloom, ACES tone mapping."""
import bpy, math, os
from mathutils import Vector
LIB = os.environ.get("FRK_LIB", "")

def setup(rx, ry, samples=2, hdri="the_sky_is_on_fire", sky_rot=270., sky=1.25, sun=(262, 24, 6.5, (1, .70, .44)), fog=(110, 3400, .93, (.95, .50, .36)), bloom=(.55, 1.15), exposure=.35, sat=1.10, interior=False, transp=20):
    sc = bpy.context.scene; r = sc.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y, r.resolution_percentage = rx, ry, 100; r.fps = 30; r.use_persistent_data = True
    r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGB"; r.image_settings.compression = 40; r.threads_mode = "AUTO"; r.compositor_device = "CPU"; r.use_compositing = True; r.use_sequencer = False
    c = sc.cycles; c.device = "CPU"; c.samples = samples; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.denoising_input_passes = "RGB_ALBEDO_NORMAL"; c.denoising_prefilter = "FAST"; c.denoising_quality = "HIGH"
    c.max_bounces = 4; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transmission_bounces = 3; c.transparent_max_bounces = transp; c.volume_bounces = 0; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 12; c.blur_glossy = 1.; c.use_light_tree = True
    c.use_fast_gi = True; c.fast_gi_method = "ADD"; c.seed = 0
    w = bpy.data.worlds.new("langit"); sc.world = w; w.use_nodes = True; nt = w.node_tree; N, L = nt.nodes, nt.links; bg = next(n for n in N if n.type == "BACKGROUND")
    w.light_settings.ao_factor = .10; w.light_settings.distance = 6 if not interior else 2
    if hdri:
        tc, mp, e = N.new("ShaderNodeTexCoord"), N.new("ShaderNodeMapping"), N.new("ShaderNodeTexEnvironment"); e.image = bpy.data.images.load(f"{LIB}/hdri/{hdri}.hdr", check_existing=True)
        mp.inputs["Rotation"].default_value[2] = math.radians(sky_rot); L.new(tc.outputs["Generated"], mp.inputs[0]); L.new(mp.outputs[0], e.inputs[0]); L.new(e.outputs[0], bg.inputs[0]); w.cycles.sampling_method = "MANUAL"; w.cycles.sample_map_resolution = 512
    else: bg.inputs[0].default_value = (.05, .06, .09, 1)
    bg.inputs[1].default_value = sky
    if sun:
        az, el, en, co = sun; l = bpy.data.lights.new("matahari", "SUN"); l.energy = en; l.color = co; l.angle = math.radians(1.2); o = bpy.data.objects.new("matahari", l); sc.collection.objects.link(o)
        a, b = math.radians(az), math.radians(el); d = -Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))); o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    vs = sc.view_settings; sc.display_settings.display_device = "sRGB"; vs.view_transform = "ACES 2.0"; vs.exposure = exposure
    comp(sc, fog, bloom, sat)

def comp(sc, fog, bloom, sat=1.2):
    vl = sc.view_layers[0]; vl.use_pass_mist = True
    g = bpy.data.node_groups.new("pasca", "CompositorNodeTree"); sc.compositing_node_group = g; g.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    N, L = g.nodes, g.links; rl = N.new("CompositorNodeRLayers"); out = N.new("NodeGroupOutput"); im = rl.outputs["Image"]
    if fog:
        a, b, mx, co = fog; m = sc.world.mist_settings; m.use_mist = True; m.start = a; m.depth = b - a; m.falloff = "LINEAR"
        mr = N.new("ShaderNodeMapRange"); L.new(rl.outputs["Mist"], mr.inputs[0]); mr.inputs[4].default_value = mx; p = N.new("ShaderNodeMath"); p.operation = "POWER"; L.new(mr.outputs[0], p.inputs[0]); p.inputs[1].default_value = .75
        # langit (mist = 1 persis) tidak ikut tertutup kabut penuh
        lt = N.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; L.new(rl.outputs["Mist"], lt.inputs[0]); lt.inputs[1].default_value = .9999; sk = N.new("ShaderNodeMapRange"); L.new(lt.outputs[0], sk.inputs[0]); sk.inputs[3].default_value = .12; sk.inputs[4].default_value = 1
        ml = N.new("ShaderNodeMath"); ml.operation = "MULTIPLY"; L.new(p.outputs[0], ml.inputs[0]); L.new(sk.outputs[0], ml.inputs[1])
        mx_ = N.new("ShaderNodeMix"); mx_.data_type = "RGBA"; L.new(ml.outputs[0], mx_.inputs[0]); L.new(im, mx_.inputs[6]); mx_.inputs[7].default_value = (*co, 1); im = mx_.outputs[2]
    if bloom:
        gl = N.new("CompositorNodeGlare")
        try: gl.inputs["Type"].default_value = "Bloom"
        except Exception as e: print("glare type", e)
        for k, v in (("Strength", bloom[0]), ("Threshold", bloom[1]), ("Size", .55), ("Smoothness", .3)):
            if k in gl.inputs: gl.inputs[k].default_value = v
        L.new(im, gl.inputs["Image"]); im = gl.outputs["Image"]
    hs = N.new("CompositorNodeHueSat"); hs.inputs["Saturation"].default_value = sat; L.new(im, hs.inputs["Image"]); im = hs.outputs["Image"]
    L.new(im, out.inputs[0])

def area(name, loc, tgt, size, power, color=(1, 1, 1), par=None, spread=None):
    l = bpy.data.lights.new(name, "AREA"); l.energy = power; l.color = color; l.size = size; o = bpy.data.objects.new(name, l); bpy.context.scene.collection.objects.link(o)
    if spread: l.spread = math.radians(spread)
    o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    if par: o.parent = par
    return o
