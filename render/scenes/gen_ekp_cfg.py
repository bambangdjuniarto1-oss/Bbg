"""buat render/scenes/ekp.json + render/scenes/ekp_sfx.json — "Rp400 miliar muter di Bandung tiap Persib main".
Rumus 3K: KAIL (Rp400 M tiap laga) -> KEJUTAN 1 (stadion 12 M cuma 3%, nobar kafe/warkop 15 M, rumah 60 M, merch 13 M,
total 100 M) -> KEJUTAN 2 (uang pindah tangan 4x: warkop -> grosir kopi -> ojol, 100 M jadi 400 M) -> PELAJARAN
(denyut nadi Bandung, jadwal main = kalender jualan, promo nobar, momen bukan logo, rame belum tentu untung, HPP)
-> CTA (masuk akal atau kegedean? follow).

  python3 render/scenes/gen_ekp_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/ekp_words.json"))
src = open("render/scenes_ekp.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(E\d\d)", ([\d.]+)\)', src)]
T0 = dict(TL)
CITY = set(re.search(r"CITY = \{([^}]*)\}", src).group(1).replace('"', "").replace(" ", "").split(","))
NIGHT = {"E06", "E07", "E08", "E14", "E20"}          # set malam berdiri sendiri: gaya teks kota

CUES = [
    (3, "**400 miliar** rupiah"),
    (3, "muter di **Bandung**"),
    (3, "setiap **Persib main**."),
    (4, "Itu kata **Deputy CEO**"),
    (2, "**Persib** sendiri."),
    (3, "**GBLA** rata-rata keisi"),
    (3, "**24 ribu** orang."),
    (4, "Satu bobotoh bisa habis"),
    (4, "**500 ribu** sekali datang."),
    (3, "Totalnya **12 miliar**."),
    (2, "Cuma **3%**."),
    (5, "**Nobar** di kafe sama warkop"),
    (4, "anggap **250 ribu** orang,"),
    (3, "masing-masing **60 ribu**."),
    (2, "**15 miliar**."),
    (4, "Yang nonton **di rumah**"),
    (4, "anggap **3 juta** orang"),
    (3, "jajan **20 ribu**."),
    (2, "**60 miliar**."),
    (4, "Yang nyumbang **paling gede**"),
    (5, "justru yang **nggak ke stadion**."),
    (3, "Tambah **jersey**, **merchandise**,"),
    (4, "sama operasional **13 miliar**."),
    (3, "Totalnya **100 miliar**."),
    (3, "Biar jadi **400**,"),
    (4, "uangnya harus **pindah tangan**."),
    (5, "50 ribu kamu di **warkop**"),
    (3, "dipakai belanja **kopi**,"),
    (4, "terus dipakai bayar **ojol**."),
    (5, "Kalau tiap rupiah pindah tangan"),
    (2, "**empat kali**,"),
    (4, "**100 miliar** jadi **400**."),
    (2, "**Pelajaran bisnisnya**."),
    (4, "Pak Adhitia sendiri bilang,"),
    (4, "Persib itu bagian dari"),
    (3, "**denyut nadi Bandung**"),
    (5, "yang ikut dorong **ekonomi kreatif**."),
    (5, "Jadi **jadwal Persib main** itu"),
    (5, "**kalender jualan gratis** buat kamu."),
    (3, "Bikin **promo nobar**,"),
    (3, "**paket jam tanding**,"),
    (3, "**menu warna biru**."),
    (2, "**Pakai momennya**,"),
    (2, "**bukan logonya**."),
    (2, "Ingat, **rame**,"),
    (3, "**belum tentu untung**."),
    (3, "Hitung dulu **HPP-nya**."),
    (5, "Kalkulatornya ada di **link bio**."),
    (4, "**Empat kali pindah tangan**"),
    (3, "dalam satu laga."),
    (4, "**Masuk akal** atau **kegedean?**"),
    (3, "Tulis di **komen**."),
    (5, "**Follow** biar nggak ketinggalan, fren."),
]
assert sum(c[0] for c in CUES) == len(WORDS), (sum(c[0] for c in CUES), len(WORDS))
SUBS = []
i = 0
for k, (nw, txt) in enumerate(CUES):
    ws = WORDS[i:i + nw]
    plain = re.sub(r"\*\*", "", txt)
    assert " ".join(w[2] for w in ws) == plain, ([w[2] for w in ws], plain)
    i += nw
    t0 = ws[0][0] - .06
    end = ws[-1][1] + .4
    if k + 1 < len(CUES):
        nxt = WORDS[i][0] - .06
        end = nxt if nxt - ws[-1][1] < .7 else ws[-1][1] + .45
    row = [round(max(0, t0), 3), round(end, 3), txt, ""]
    if T0["E23"] <= ws[0][0] < T0["E24"]:
        row.append(1600)                    # E23: plat LINK DI BIO di bawah HP
    SUBS.append(row)


def hero(t0, t1, text, sub="", count=None, style="gold", size=104, y=1480):
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y)
    if count:
        d["count"] = count
    return d


S = [
    ("E01", "**Rp400 miliar** tiap Persib main"),
    ("E02", "Kata **Deputy CEO Persib**"),
    ("E03", "GBLA: **24 ribu** penonton"),
    ("E04", "1 bobotoh **Rp500 ribu**"),
    ("E05", "Stadion **cuma 3%**"),
    ("E06", "Nobar **kafe & warkop**"),
    ("E07", "250rb x 60rb = **Rp15 M**"),
    ("E08", "Nobar **di rumah**"),
    ("E09", "3 juta x 20rb = **Rp60 M**"),
    ("E10", "Paling gede: **yang di rumah**"),
    ("E11", "Jersey + merch + operasional **13 M**"),
    ("E12", "Total **Rp100 miliar**"),
    ("E13", "100 M jadi 400 M? **Pindah tangan**"),
    ("E14", "Rp50rb: **warkop > kopi > ojol**"),
    ("E15", "4x pindah tangan = **Rp400 M**"),
    ("E16", "**Pelajaran bisnis**"),
    ("E17", "Persib = **denyut nadi Bandung**"),
    ("E18", "Dorong **ekonomi kreatif**"),
    ("E19", "Jadwal main = **kalender jualan**"),
    ("E20", "Promo nobar • **paket • menu biru**"),
    ("E21", "Pakai **momennya**, bukan logonya"),
    ("E22", "Rame **belum tentu untung**"),
    ("E23", "**Hitung HPP** • link di bio"),
    ("E24", "**4x pindah tangan** dalam 1 laga"),
    ("E25", "**MASUK AKAL / KEGEDEAN?**"),
    ("E26", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(0.05, 1.6, "Rp**400** M", "berputar di Bandung tiap Persib main (versi naskah)",
         dict(t0=0.05, t1=.75, frm=0, to=400, fmt="{}"), size=132),
    hero(31.77, 33.55, "**60 M** > 15 M > 12 M", "rumah vs nobar vs stadion", style="gold", size=96),
    hero(50.52, 51.55, "Rp**400** M", "Rp100 M x 4 kali pindah tangan",
         dict(t0=50.52, t1=51.0, frm=100, to=400, fmt="{}"), size=132),
]

COMMENTS = [dict(t=79.4, text="MASUK AKAL, warkop deket GBLA rame tiap Persib main", y=1400),
            dict(t=80.0, text="KEGEDEAN, 3 juta yang jajan di rumah kebanyakan", y=1550),
            dict(t=80.6, text="MASUK AKAL! omzet kafe gue naik tiap nobar", y=1700)]

PUNCH = [(0.05, 1.3), (1.7, .5), (3.96, .8), (5.62, 1.0), (6.98, .9), (7.47, .5), (9.39, .6), (10.74, 1.2),
         (13.8, .4), (14.05, .4), (14.3, .4), (14.79, 1.2), (15.51, .5), (16.46, .6), (17.24, 1.1), (18.6, .7),
         (18.65, 1.3), (20.05, .7), (20.39, .7), (21.07, 1.1), (22.78, .7), (23.7, 1.0), (23.80, 1.2), (25.07, .6),
         (26.58, 1.1), (27.63, .7), (29.11, .6), (29.69, 1.2), (31.2, .4), (31.5, .5), (31.77, 1.1), (32.52, .9),
         (34.08, .7), (35.02, .7), (35.80, .7), (36.36, 1.2), (38.82, 1.3), (40.44, .7), (40.88, 1.0), (42.25, .9),
         (43.26, .9), (44.71, .8), (45.84, .8), (47.29, .9), (48.29, .5), (48.49, .5), (48.69, .5), (48.89, .5),
         (49.59, .7), (50.52, 1.4), (52.16, 1.0), (53.34, 1.0), (55.96, 1.1), (57.52, 1.1), (59.24, .9), (60.10, .9),
         (60.86, 1.1), (62.49, .8), (63.33, .7), (64.51, .8), (66.21, .9), (67.17, 1.2), (69.08, .8), (69.73, 1.1),
         (71.22, 1.0), (73.31, 1.0), (75.13, 1.0), (76.91, 1.0), (78.62, .8), (79.26, 1.0), (80.36, .5), (81.42, .6)]
FLASH = [(0.05, .2, "w"), (5.62, .14, "w"), (10.74, .18, "w"), (14.79, .18, "w"), (18.65, .2, "r"), (21.07, .16, "w"),
         (23.70, .22, "w"), (26.58, .16, "w"), (29.69, .18, "w"), (31.77, .18, "w"), (36.36, .16, "w"),
         (38.82, .22, "w"), (42.25, .16, "w"), (50.52, .26, "w"), (52.2, .2, "w"), (55.96, .16, "w"),
         (60.86, .18, "w"), (67.17, .2, "r"), (69.73, .2, "r"), (73.31, .16, "w"), (76.91, .18, "w"),
         (79.26, .16, "r")]
CHROMA = [(0.05, .35), (18.65, .3), (23.7, .3), (38.82, .35), (50.52, .4), (67.17, .3), (69.73, .3)]
PALE = [0, 0, "NONE"]


def lb(anchor, title, t, color="cyan", sub="", lift=60, until=None, dy=0):
    d = dict(anchor=anchor, title=title, sub=sub, color=color, t=t, lift=lift)
    if dy:
        d["dy"] = dy
    if until is not None:
        d["until"] = until
    return d


LABELS = {"E02": [lb("AD", "ADHITIA PUTRA HERAWAN", 6.3, "cyan", "Deputy CEO PT Persib Bandung Bermartabat", 40,
                     until=8.8)],
          "E05": [lb("PIE", "HITUNGAN KASAR", 17.9, "gold", "asumsi angka dari naskah, bukan data resmi", 40,
                     until=18.6)],
          "E06": [lb("IL", "ILLUME COFFEE", 19.7, "gold", "Margahayu, Bandung", 40, until=21.0)],
          "E17": [lb("QC", "PARAFRASE", 54.0, "cyan", "peluncuran Bandros Jalan-Jalan Persib, Okt 2025", 40,
                     until=55.6)]}
# adegan yang plate atasnya tertabrak bubble: gambar 3D digeser turun (piksel output) saat compose
SHIFT = {"E05": 120, "E08": 260, "E09": 260, "E12": 260, "E19": 150, "E20": 260}

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=LABELS.get(sid, []), tilt=0,
                       theme="city" if (sid in CITY or sid in NIGHT) else "neon"))
    if sid in SHIFT:
        scenes[-1]["shift_y"] = SHIFT[sid]

cfg = dict(scenes=scenes, hero=HERO, comments=COMMENTS, comment_scene="E25", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/ekp.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat: tiap animasi berbunyi + suasana stadion.
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
ev += [
    # E01 kota raksasa, Rp400 M, koin ke seluruh kota
    [0.0, "boom", .34], [0.0, "bass_drop", .26, 1.2], [0.02, "riser", .16, 1.4], [0.05, "stamp", .36],
    [0.08, "roar", .14, 4.6], [0.3, "drum", .12, 4.0], [0.7, "sparkle", .2, .8],
    [1.6, "coins_pour", .26, 2.2], [1.9, "whoosh", .2, 1.0], [2.83, "ding", .2], [3.4, "chant", .12, 1.8],
    [3.96, "pop", .24], [4.0, "stamp", .26],
    # E02 Deputy CEO
    [5.2, "paper", .2], [5.62, "impact", .3], [5.64, "flash", .22], [6.27, "pop", .22], [6.98, "stamp", .32],
    [7.0, "sparkle", .18, .7], [7.47, "pop", .2],
    # E03 antrean GBLA
    [8.9, "bed", .16, 4.6], [9.0, "drum", .14, 4.0], [9.39, "pop", .22], [10.0, "whistle", .1],
    [10.74, "stamp", .36], [10.76, "ticks", .22, .7], [10.8, "cheer", .18, 1.4], [12.0, "chant", .12, 1.5],
    # E04 PKL + Rp500 rb
    [13.5, "crowd", .14, 2.9], [13.8, "pop", .22], [14.05, "pop", .22], [14.3, "pop", .22], [14.5, "pop", .22],
    [14.7, "pop", .22], [14.79, "stamp", .34], [14.81, "cash", .26], [15.0, "coin", .2], [15.51, "pop", .2],
    [15.6, "horn", .08],
    # E05 hitung 12 M, cuma 3%
    [16.46, "pop", .22], [16.6, "ticks", .2, .5], [17.24, "stamp", .34], [17.26, "cash", .24], [17.8, "whoosh", .18, .4],
    [17.9, "pop", .2], [18.6, "glitch", .2, .3], [18.65, "stamp", .36], [18.67, "bass_drop", .2, .8],
    # E06 jalan kafe malam
    [19.45, "crowd", .12, 2.8], [19.6, "car", .1, 1.6], [20.05, "pop", .24], [20.39, "pop", .24], [20.6, "chant", .1, 1.4],
    [21.07, "stamp", .34], [21.1, "cheer", .18, 1.2], [21.6, "horn", .08],
    # E07 interior Illume: GOL
    [22.3, "bed", .1, 1.4], [22.78, "pop", .24], [22.8, "cash", .2], [23.5, "whistle", .1],
    [23.7, "goal", .34, 2.4], [23.8, "stamp", .36], [23.82, "boom", .24], [24.0, "sparkle", .18, .7],
    # E08 nobar rumah & gang
    [24.95, "crowd", .1, 4.0], [25.07, "pop", .22], [25.6, "paper", .14], [26.58, "stamp", .34], [26.6, "ding", .2],
    [27.63, "pop", .24], [27.7, "coin", .2], [28.3, "cheer", .24, 1.2],
    # E09 Rp60 M
    [29.11, "pop", .22], [29.15, "ticks", .22, .5], [29.69, "stamp", .36], [29.71, "cash", .26], [29.75, "boom", .22],
    # E10 batang tumbuh, paling gede
    [31.2, "whoosh_rev", .2, .4], [31.35, "whoosh_rev", .2, .4], [31.5, "riser", .18, .3], [31.77, "stamp", .34],
    [31.8, "sparkle", .22, .8], [32.52, "stamp", .32], [32.55, "glitch", .16, .25],
    # E11 jersey, merch, operasional
    [34.08, "pop", .26], [34.1, "flutter", .2, .5], [35.02, "pop", .26], [35.04, "flutter", .18, .4],
    [35.80, "pop", .24], [35.9, "clank", .2], [36.36, "stamp", .34], [36.4, "cash", .24],
    # E12 total 100 M
    [38.2, "pop", .2], [38.35, "whoosh", .22, .5], [38.6, "clank", .2], [38.7, "clank", .2], [38.82, "stamp", .38],
    [38.84, "bass_drop", .24, 1.0], [38.86, "coins_pour", .22, .8],
    # E13 pindah tangan antar-distrik
    [40.44, "pop", .24], [40.88, "stamp", .32], [41.9, "coins_pour", .22, 1.2], [42.25, "stamp", .32],
    [42.3, "whoosh", .2, .6],
    # E14 Rp50rb: warkop -> grosir -> ojol
    [43.26, "stamp", .32], [43.3, "cash", .22], [44.42, "whoosh", .2, .5], [44.71, "stamp", .3], [45.3, "whoosh", .22, .8],
    [45.84, "stamp", .3], [45.9, "cash", .2], [46.5, "whoosh", .22, .7], [47.0, "motor", .18, 1.0], [47.29, "stamp", .3],
    [47.32, "coin", .22],
    # E15 x1..x4 -> Rp400 M
    [48.29, "coin", .22], [48.49, "coin", .22], [48.69, "coin", .24], [48.89, "coin", .26], [48.74, "pop", .2],
    [49.59, "pop", .22], [50.3, "riser", .2, .3], [50.52, "stamp", .4], [50.54, "boom", .3], [50.6, "cheer", .18, 1.0],
    # E16 bohlam pelajaran
    [51.7, "pop", .22], [52.0, "ding", .26], [52.16, "stamp", .32], [52.2, "sparkle", .22, .9],
    # E17 kutipan + detak
    [53.3, "paper", .22], [53.34, "impact", .28], [55.6, "heart", .3], [55.96, "stamp", .32], [56.2, "heart", .22],
    # E18 gelombang detak kota
    [56.4, "heart", .3], [56.95, "heart", .26], [57.5, "heart", .24], [57.52, "stamp", .34], [57.6, "sparkle", .2, .9],
    [58.05, "heart", .2],
    # E19 kalender
    [59.24, "impact", .3], [59.3, "paper", .2], [60.10, "stamp", .32], [60.86, "stamp", .36], [60.9, "ding", .24],
    # E20 promo di bar
    [62.3, "crowd", .08, 3.4], [62.49, "stamp", .32], [63.33, "stamp", .3], [64.51, "stamp", .3], [64.6, "pop", .18],
    [64.67, "pop", .18], [64.74, "pop", .18], [64.81, "pop", .18], [64.88, "pop", .18], [65.0, "sparkle", .16, .6],
    # E21 momen vs logo
    [66.0, "pop", .22], [66.21, "stamp", .32], [66.23, "ding", .24], [66.6, "pop", .2], [67.17, "stamp", .36],
    [67.19, "glass", .2, .4],
    # E22 rame belum tentu untung
    [68.4, "crowd", .16, 1.2], [69.08, "stamp", .3], [69.6, "whoosh_rev", .22, .5], [69.73, "stamp", .34],
    [69.75, "bass_drop", .2, .8], [69.94, "pop", .2],
    # E23 HPP + link bio
    [70.9, "notif", .26], [71.22, "stamp", .32], [71.5, "pop", .22], [71.6, "type", .16], [72.3, "type", .14],
    [73.31, "stamp", .34], [73.33, "sparkle", .2, .7],
    # E24 4x pindah tangan
    [74.6, "coins_pour", .2, .6], [75.05, "coins_pour", .2, .6], [75.13, "stamp", .34], [75.5, "coins_pour", .2, .6],
    [75.95, "coins_pour", .2, .6], [75.15, "ding", .16], [75.6, "ding", .16], [76.05, "ding", .16], [76.5, "ding", .16],
    [76.91, "stamp", .34], [77.0, "chant", .14, 1.3],
    # E25 masuk akal / kegedean
    [78.4, "stamp", .32], [78.62, "stamp", .28], [78.64, "ding", .22], [79.26, "stamp", .28], [79.28, "clank", .2],
    [79.4, "notif", .24], [80.0, "notif", .24], [80.36, "pop", .22], [80.6, "notif", .24],
    # E26 tarik mundur kota
    [81.4, "whoosh", .26, 1.8], [81.45, "riser", .18, 1.8], [81.6, "roar", .14, 2.0], [82.6, "sparkle", .18, 1.0],
    [83.1, "boom", .2],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/ekp_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX")
