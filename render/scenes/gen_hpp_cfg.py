"""buat render/scenes/hpp.json + render/scenes/hpp_sfx.json — iklan story IG "Kalkulator HPP / COGS".
Alur: es teh jumbo Rp5.000 laku -> modal Rp1.800 -> untung Rp3.200 -> sewa/gaji/listrik Rp125rb/hari ->
39 gelas cuma buat balik nol -> template Kalkulator HPP -> CTA ketuk link.

  python3 render/scenes/gen_hpp_cfg.py
"""
import json
import re

WORDS = json.load(open("render/scenes/hpp_words.json"))

CUES = [
    (4, "Es teh jumbo **Rp5.000**,"),
    (4, "laku keras di **mana-mana**."),
    (3, "Modal per gelasnya"),
    (2, "cuma **Rp1.800**."),
    (2, "Untung **Rp3.000-an**,"),
    (3, "kelihatan **gede** kan?"),
    (4, "Tapi ada **sewa**, **gaji**,"),
    (2, "dan **listrik**."),
    (6, "Kamu harus jual **39 gelas** sehari,"),
    (4, "cuma buat **balik nol**."),
    (5, "Saya hitung pakai **template** ini,"),
    (2, "**ketuk linknya**,"),
    (2, "hitung **punyamu**."),
]
assert sum(c[0] for c in CUES) == len(WORDS), (sum(c[0] for c in CUES), len(WORDS))
SUBS = []
i = 0
for k, (nw, txt) in enumerate(CUES):
    ws = WORDS[i:i + nw]
    plain = re.sub(r"\*\*", "", txt).split()
    assert [w[2] for w in ws] == plain, ([w[2] for w in ws], plain)
    i += nw
    t0 = ws[0][0] - .06
    end = ws[-1][1] + .4
    if k + 1 < len(CUES):
        nxt = WORDS[i][0] - .06
        end = nxt if nxt - ws[-1][1] < .7 else ws[-1][1] + .45
    row = [round(max(0, t0), 3), round(end, 3), txt, ""]
    if k >= len(CUES) - 3:  # H06-H07: laptop + tombol KETUK LINK menempati zona subtitle biasa, pindah ke celah atas
        row.append(475)
    SUBS.append(row)


def hero(t0, t1, text, sub="", count=None, style="gold", size=104, y=1480):
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y)
    if count:
        d["count"] = count
    return d


S = [
    ("H01", "Es teh jumbo **Rp5.000**"),
    ("H02", "Modal cuma **Rp1.800**"),
    ("H03", "Untung **Rp3.200** / gelas"),
    ("H04", "Tapi ada **biaya tetap**"),
    ("H05", "Jual **39 gelas** = balik nol"),
    ("H06", "**Kalkulator HPP** siap pakai"),
    ("H07", "**Ketuk link**, hitung HPP-mu"),
]

HERO = [
    hero(8.45, 10.95, "+Rp**3.200**", "Rp5.000 - Rp1.800 per gelas", style="green", size=120),
    hero(15.45, 19.85, "**39** gelas / hari", "Rp125rb / Rp3.200 per gelas = balik modal",
         dict(t0=15.45, t1=17.05, frm=0, to=39, fmt="{}"), style="red", size=116),
]

PUNCH = [(0.05, .6), (1.35, .7), (2.9, .3), (4.35, .4), (5.8, .8), (7.45, .4), (8.45, .9), (9.7, .4), (11.1, .4),
         (11.75, .7), (12.45, .7), (13.15, .8), (13.55, .5), (14.15, .4), (15.45, .3), (17.05, .6), (19.15, 1.1),
         (20.2, .4), (21.0, .4), (23.5, 1.0), (24.6, .3), (25.6, .3)]
FLASH = [(0.05, .14, "w"), (5.8, .12, "w"), (8.45, .12, "w"), (19.15, .18, "r"), (23.5, .14, "w")]
CHROMA = [(11.75, .25), (13.15, .25), (19.15, .3)]
PALE = [0, 0, "NONE"]

scenes = [dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city") for sid, bub in S]
cfg = dict(scenes=scenes, hero=HERO, comments=[], comment_scene="H07", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/hpp.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat
TL = [("H02", 4.30), ("H03", 7.40), ("H04", 11.05), ("H05", 14.10), ("H06", 19.95), ("H07", 23.35)]
ev = [[t - .25, "whoosh_low", .2, .55] for _, t in TL]
ev += [
    # H01 es teh laku keras
    [0.0, "impact", .26], [0.05, "crowd", .14, 4.2], [0.3, "glass", .14, .6], [1.35, "stamp", .3], [1.4, "cash", .26],
    [2.4, "cheer", .16, 1.4]] + [[2.9 + .18 * k, "pop", .2] for k in range(6)] + [
    # H02 modal
    [4.4, "pop", .2], [4.45, "glass", .16, .5]] + [[4.6 + .25 * k, "paper", .2] for k in range(4)] + [
    [4.62 + .25 * k, "tick", .16] for k in range(4)] + [
    [5.7, "riser", .16, .1], [5.8, "stamp", .32], [5.85, "coin", .2],
    # H03 untung
    [7.55, "coins_pour", .3, .95], [8.4, "riser", .14, .1], [8.45, "ding", .28], [8.5, "cash", .26],
    [8.55, "sparkle", .2, .9], [8.9, "pop", .18], [9.7, "cheer", .18, 1.2], [10.0, "coin", .2],
    # H04 sewa gaji listrik
    [11.1, "glitch", .18, .3], [11.15, "whoosh", .2, .5]] + [
    x for t in (11.75, 12.45, 13.15) for x in ([t, "whoosh", .18, .3], [t + .27, "impact", .3], [t + .28, "clank", .22],
                                               [t + .3, "coins_pour", .12, .4])] + [
    [13.55, "stamp", .3], [13.6, "boom", .2],
    # H05 39 gelas
    [14.2, "whoosh", .18, .5], [15.45, "ticks", .24, 1.6]] + [[15.45 + .2 * k, "pop", .14] for k in range(8)] + [
    [17.05, "ding", .26], [18.3, "tick", .16], [18.6, "tick", .16], [18.9, "tick", .16], [19.05, "riser", .18, .1],
    [19.15, "stamp", .34], [19.17, "boom", .3], [19.2, "glitch", .2, .3],
    # H06 template
    [20.15, "swoosh", .22], [20.3, "door", .14], [20.7, "notif", .22], [21.0, "pop", .22], [21.05, "sparkle", .22, .9],
    [21.6, "pop", .2], [22.0, "scan", .16, .4], [22.6, "ding", .2],
    # H07 CTA
    [23.4, "riser", .18, .1], [23.5, "stamp", .32], [23.55, "impact", .22], [23.9, "pop", .2], [24.3, "notif", .26],
    [24.9, "tick", .16], [25.4, "notif", .24], [25.9, "sparkle", .22, .9], [26.2, "ding", .24],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/hpp_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX")
