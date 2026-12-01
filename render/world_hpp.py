"""Dunia iklan story "Kalkulator HPP / COGS" (Bedah Angka Usaha): studio krem hangat ala katalog produk
(lantai + dinding lengkung krem, lingkaran lembut di dinding, alas bundar bertepi emas), gerobak es teh jumbo,
gelas es teh jumbo (plastik bening, teh oranye, es batu, sedotan), tumpukan koin, blok biaya (sewa/gaji/listrik),
laptop berisi sheet asli produk, badge Google Sheets.
"""
import math
import random

import bpy

import lowpoly as lp
import world as W
import world_gta as G
import world_hdh as D
import world_hotel as H
import world_laundry as L
import world_psb as P
import world_vap as V

lp.PAL.update({
    "hp_cream": "#EAD7B2", "hp_cream2": "#E0C89C", "hp_wall": "#F1E2C4", "hp_circle": "#E6CFA6",
    "hp_gold": "#C9951F", "hp_gold2": "#E8BA43", "hp_green": "#2F5A1D", "hp_green2": "#5E8F3B",
    "hp_ink": "#2B2219", "hp_red": "#C24B40", "hp_white": "#FFFBF2", "hp_tea": "#C0561B", "hp_tea2": "#E58E32",
    "hp_ice": "#E6F4FF", "hp_cupg": "#F4FAFF", "hp_straw": "#E2463B", "hp_wood": "#B98A5A", "hp_wood2": "#8C6240",
    "hp_lap": "#2D2E33", "hp_lap2": "#D7D9DD", "hp_key": "#3B3C42", "hp_tent": "#D9443A", "hp_tent2": "#FFF6E6",
    "hp_bulb": "#FFD34D", "hp_bulb2": "#9A9DA3", "hp_shop": "#E9C98F", "hp_shop2": "#7A5236", "hp_win": "#8FB8D6",
})


def setup_light():
    """studio siang hangat: matahari lembut + langit krem (tidak ada objek biru)."""
    sc = bpy.context.scene
    nt = sc.world.node_tree
    for n in nt.nodes:
        if n.type == "BACKGROUND":
            n.inputs["Color"].default_value = lp.hex_rgba("#F6EBD6")
            n.inputs["Strength"].default_value = .5
    sun = bpy.data.objects.get("sun")
    if sun:
        sun.data.energy = 2.4
        sun.data.color = (1.0, .95, .86)
        sun.data.angle = math.radians(18)
        sun.rotation_euler = (math.radians(38), 0, math.radians(-28))
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    ld = bpy.data.lights.new("fill", "AREA")
    ld.energy = 3500
    ld.size = 30
    ld.color = (1.0, .93, .82)
    lo = bpy.data.objects.new("fill", ld)
    lp._link(lo)
    lo.location = (-14, -26, 22)
    lo.rotation_euler = (math.radians(55), 0, math.radians(-28))


def studio():
    """lantai krem + dinding lengkung (cove) di belakang (+Y) + lingkaran dekor di dinding."""
    mb = W.MB("studio")
    mb.box(-140, -140, -.4, 140, 16, 0, "hp_cream")
    prof = []
    r = 14.0
    for i in range(13):
        a = math.pi / 2 * i / 12
        prof.append((16 + r * math.sin(a), r - r * math.cos(a)))
    prof.append((30, 90))
    prof += [(34, 90), (34, -1)]
    mb.prism_x([(y, z) for y, z in prof], -140, 140, "hp_wall")
    mb.build()
    dc = W.MB("circles")
    for (x, z, rr) in ((-17, 26, 11), (19, 34, 13), (-30, 52, 9), (6, 58, 10)):
        n = 48
        vs = [(x + rr * math.cos(2 * math.pi * i / n), 29.9, z + rr * math.sin(2 * math.pi * i / n)) for i in range(n)]
        dc.poly(vs + [(x, 29.9, z)], [[n, i, (i + 1) % n] for i in range(n)], "hp_circle")
    dc.build()
    for k, (x, y, rr) in enumerate(((-15, 9, 7), (17, 10, 8))):
        dk = W.MB(f"flc{k}")
        n = 48
        vs = [(x + rr * math.cos(2 * math.pi * i / n), y + rr * math.sin(2 * math.pi * i / n), .01) for i in range(n)]
        dk.poly(vs + [(x, y, .01)], [[i, (i + 1) % n, n] for i in range(n)], "hp_cream2")
        dk.build()


def pedestal(name, r=2.4, loc=(0, 0, 0), h=.45):
    """alas bundar krem bertepi emas (seperti latar lingkaran katalog)."""
    mb = W.MB(name)
    mb.cyl(0, 0, 0, h, r, "hp_white", n=56)
    mb.cyl(0, 0, h - .06, h + .02, r + .06, "hp_gold", n=56)
    ob = mb.build(loc)
    return ob


def cup(name, s=1.0, loc=(0, 0, 0), label=True, rnd=None):
    """gelas es teh jumbo: plastik bening tirus, teh oranye bergradasi, es batu, segel, sedotan merah."""
    rnd = rnd or random.Random(7)
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    h, r0, r1 = 2.3 * s, .5 * s, .72 * s
    mb = W.MB(name + "_tea")
    mb.cyl(0, 0, .04 * s, h * .55, r0 * .95, "hp_tea", n=32, r_top=(r0 + (r1 - r0) * .55) * .95)
    mb.cyl(0, 0, h * .55, h * .86, (r0 + (r1 - r0) * .55) * .95, "hp_tea2", n=32, r_top=(r0 + (r1 - r0) * .86) * .95)
    tea = mb.build(parent=root)
    ic = W.MB(name + "_ice")
    for k in range(7):
        a = 2 * math.pi * k / 7 + rnd.uniform(-.3, .3)
        rr = (r1 * .55) * rnd.uniform(.3, 1.0)
        z = h * rnd.uniform(.7, .84)
        e = .2 * s
        ic.box(rr * math.cos(a) - e, rr * math.sin(a) - e, z, rr * math.cos(a) + e, rr * math.sin(a) + e, z + 2 * e,
               "hp_ice")
    ice = ic.build(parent=root)
    gl = W.MB(name + "_cup")
    gl.cyl(0, 0, 0, h, r0, "hp_cupg", n=40, r_top=r1)
    cupo = gl.build(parent=root)
    tp = W.MB(name + "_top")
    tp.cyl(0, 0, h - .02, h + .03 * s, r1 + .03 * s, "hp_white", n=40)
    tp.cyl(.18 * s, .05 * s, h * .45, h + 1.1 * s, .08 * s, "hp_straw", n=12)
    top = tp.build(parent=root)
    if label:
        lb = G.img_plane(name + "_lb", "lbl_esteh", h=.62 * s, loc=(0, -(r0 + (r1 - r0) * .35) - .03 * s, h * .22),
                         em=.0, lit=True)
        lb.parent = root
    root.location = loc
    return root


def booth(name, loc=(0, 0, 0), rot_z=0.0, s=1.0, seller=True, cups=3, sign_size=.36):
    """gerobak es teh jumbo: kotak kayu beroda, kanopi bergaris merah-krem, papan nama, gelas di meja."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    mb = W.MB(name + "_cart")
    w, d, hh = 3.4, 1.5, 1.25
    L.rbox(mb, -w / 2, -d / 2, .35, w / 2, d / 2, .35 + hh, "hp_wood", c=.08)
    mb.box(-w / 2 - .06, -d / 2 - .06, .35 + hh, w / 2 + .06, d / 2 + .06, .45 + hh, "hp_wood2")
    mb.box(-w / 2 + .15, -d / 2 - .02, .55, w / 2 - .15, -d / 2, .35 + hh - .2, "hp_white")
    for x in (-w / 2 + .5, w / 2 - .5):
        mb.disc_y(x, -d / 2 - .1, .35, .35, .12, "hp_ink", n=16)
    for x in (-w / 2 + .1, w / 2 - .1):
        mb.box(x - .05, d / 2 - .25, .45 + hh, x + .05, d / 2 - .15, 3.4, "hp_wood2")
        mb.box(x - .05, -d / 2 + .15, .45 + hh, x + .05, -d / 2 + .25, 3.4, "hp_wood2")
    n = 8
    for i in range(n):
        x0 = -w / 2 - .25 + i * (w + .5) / n
        mb.box(x0, -d / 2 - .35, 3.4, x0 + (w + .5) / n, d / 2 + .1, 3.55, "hp_tent" if i % 2 == 0 else "hp_tent2")
        mb.box(x0, -d / 2 - .4, 3.0, x0 + (w + .5) / n, -d / 2 - .35, 3.55, "hp_tent" if i % 2 == 0 else "hp_tent2")
    mb.build(parent=root)
    sg = D.plate_sign(name + "_sg", "ES TEH JUMBO", (0, -d / 2 - .08, .75), sign_size, "hp_red", "hd_white", em=.25,
                      txt_em=.6, edge="hp_white")
    sg.parent = root
    for k in range(cups):
        x = (k - (cups - 1) / 2) * .9
        c = cup(f"{name}_c{k}", .42, (x, .1, .45 + hh), label=False)
        c.parent = root
    if seller:
        p = L.character(name + "_sl", "owner", (0, d / 2 + .6, 0), math.pi, 1.25)
        p["body"].parent = root
    root.location = loc
    root.rotation_euler.z = rot_z
    root.scale = (s, s, s)
    return root


def coin_stack(name, n, loc, s=1.0):
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    for i in range(n):
        c = P.coin(f"{name}_{i}", (0, 0, .0), s)
        c.rotation_euler = (math.pi / 2, 0, i * .7)
        c.location = (0, 0, .09 * s + i * .17 * s)
        c.parent = root
    root.location = loc
    return root


def bulb(name, loc, s=1.0, em=3.0):
    mb = W.MB(name)
    mb.sphere(0, 0, 1.25 * s, .75 * s, "hp_bulb")
    mb.cyl(0, 0, .2 * s, .62 * s, .32 * s, "hp_bulb2", n=16)
    mb.cyl(0, 0, 0, .22 * s, .2 * s, "hp_ink", n=12)
    ob = mb.build(loc)
    V.glow(ob, {"hp_bulb": em})
    return ob


def mini_shop(name, loc, s=1.0):
    """ruko mini (ikon SEWA)."""
    mb = W.MB(name)
    mb.box(-1.1 * s, -.8 * s, 0, 1.1 * s, .8 * s, 1.6 * s, "hp_shop")
    mb.prism_x([(-.95 * s, 1.6 * s), (.95 * s, 1.6 * s), (0, 2.4 * s)], -1.25 * s, 1.25 * s, "hp_shop2")
    mb.box(-.4 * s, -.82 * s, 0, .4 * s, -.78 * s, 1.0 * s, "hp_shop2")
    mb.box(-.95 * s, -.82 * s, .9 * s, -.55 * s, -.78 * s, 1.3 * s, "hp_win")
    mb.box(.55 * s, -.82 * s, .9 * s, .95 * s, -.78 * s, 1.3 * s, "hp_win")
    return mb.build(loc)


def laptop(name, loc=(0, 0, 0), s=1.0, open_a=1.83, em=1.0, img="scr_sheet"):
    """laptop perak; layar berisi sheet asli produk (scr_sheet). Return (root, lid)."""
    root = bpy.data.objects.new(name, None)
    lp._link(root)
    w, d = 4.6 * s, 3.1 * s
    mb = W.MB(name + "_base")
    L.rbox(mb, -w / 2, -d / 2, 0, w / 2, d / 2, .16 * s, "hp_lap2", c=.12 * s)
    mb.box(-w / 2 + .3 * s, -d / 2 + 1.05 * s, .16 * s, w / 2 - .3 * s, d / 2 - .25 * s, .18 * s, "hp_key")
    mb.box(-.7 * s, -d / 2 + .2 * s, .16 * s, .7 * s, -d / 2 + .85 * s, .17 * s, "hp_lap")
    mb.build(parent=root)
    lid = bpy.data.objects.new(name + "_lid", None)
    lp._link(lid)
    lid.parent = root
    lid.location = (0, d / 2 - .05 * s, .16 * s)
    sh = 2.95 * s
    lb = W.MB(name + "_bez")
    lb.box(-w / 2, 0, 0, w / 2, .1 * s, sh, "hp_lap")
    lb.box(-w / 2 - .02, .1 * s, -.02, w / 2 + .02, .16 * s, sh + .02, "hp_lap2")
    lb.build(parent=lid)
    sc = G.img_plane(name + "_scr", img, w=w - .3 * s, loc=(0, -.01, .14 * s), em=em)
    sc.parent = lid
    lid.rotation_euler.x = -(open_a - math.pi / 2)
    root.location = loc
    return root, lid


def badge(name, loc, r=1.2, em=.9):
    ob = G.img_plane(name, "gs_badge", h=2 * r, loc=loc, em=em, center=True)
    return ob
