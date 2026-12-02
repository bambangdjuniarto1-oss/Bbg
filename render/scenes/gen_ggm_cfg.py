"""buat render/scenes/ggm.json + render/scenes/ggm_sfx.json — "Rokok Rp26.000: yang paling untung bukan pabriknya".
Rumus 3K ala video sponsor Persib: KORBAN (kamu beli sebungkus) -> KEJUTAN 1 (Rp19.000 ke negara, pabrik Rp7.000, untung
bersih Rp1.700, negara 11x) -> hitung punyamu (Rp7 jt/tahun, Rp211 T) -> KEJUTAN 2 (disengaja, tapi 3,2 miliar batang
hilang & laba +308%) -> pelajaran UMKM + CTA Kalkulator HPP -> KAIL part 2 (rokok tanpa pita cukai) -> komentar + follow.

  python3 render/scenes/gen_ggm_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/ggm_words.json"))
src = open("render/scenes_ggm.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(G\d\d)", ([\d.]+)\)', src)]
T0 = dict(TL)
CITY = set(re.search(r"CITY = \{([^}]*)\}", src).group(1).replace('"', "").replace(" ", "").split(","))

CUES = [
    (5, "Setiap kamu beli **sebungkus rokok**"),
    (2, "**26 ribu**,"),
    (6, "ada satu pihak yang **paling untung**,"),
    (4, "dan itu **bukan pabriknya**."),
    (4, "Dari 26 ribu itu,"),
    (4, "**19 ribu** langsung disetor"),
    (4, "ke **negara** lewat **cukai**."),
    (5, "Pabriknya cuma pegang **7 ribu**,"),
    (4, "itu pun belum dipotong"),
    (2, "**tembakau**, **cengkeh**,"),
    (3, "**gaji buruh**, **distribusi**,"),
    (2, "dan **iklan**."),
    (3, "Kalau dihitung dari"),
    (4, "laporan keuangan **Gudang Garam**,"),
    (4, "untung bersihnya cuma sekitar"),
    (4, "**1.700 rupiah** per bungkus."),
    (5, "Artinya, **negara** dapat hampir **11**"),
    (5, "**kali lipat** dari untung pabriknya."),
    (3, "Sekarang **hitung punyamu**."),
    (2, "**Sebungkus sehari**,"),
    (4, "setahun kamu setor hampir"),
    (5, "**7 juta rupiah** ke negara."),
    (4, "Tahun lalu, negara mengumpulkan"),
    (3, "**211 triliun rupiah**"),
    (4, "dari **cukai hasil tembakau**."),
    (5, "Cukai setinggi ini memang **disengaja**"),
    (4, "supaya orang **mengurangi rokok**."),
    (4, "Tapi lihat yang terjadi."),
    (3, "Dalam **6 bulan**,"),
    (4, "penjualan **Gudang Garam** hilang"),
    (3, "**3,2 miliar batang**."),
    (1, "Anehnya,"),
    (4, "labanya sampai September justru"),
    (2, "naik **308%**."),
    (2, "**Harga dinaikkan**,"),
    (5, "**cukai** tahun ini **nggak naik**,"),
    (3, "dan **biaya ditekan**."),
    (3, "**Jualan lebih sedikit**,"),
    (5, "tapi untung per bungkus **lebih tebal**."),
    (4, "**Pelajarannya** buat usaha kecil:"),
    (3, "Yang bikin **selamat**"),
    (3, "bukan jualan **sebanyak-banyaknya**,"),
    (4, "tapi **tahu persis** untung"),
    (6, "dari **setiap barang** yang kamu jual."),
    (5, "Saya bikin **kalkulator HPP** sederhana"),
    (3, "buat ngitung itu."),
    (4, "**Linknya ada di bio**."),
    (5, "Lalu **3,2 miliar batang** tadi"),
    (3, "pindah **ke mana?**"),
    (4, "Sebagian lari ke rokok"),
    (3, "**tanpa pita cukai**."),
    (5, "Itu yang saya bedah di"),
    (2, "**part 2**."),
    (4, "Menurutmu, **cukai harus turun**"),
    (4, "biar **rokok ilegal** kalah?"),
    (4, "Komen **SETUJU** atau **NGGAK**."),
    (3, "**Follow**, part 2-nya"),
    (5, "cuma ada di **akun ini**."),
]
assert sum(c[0] for c in CUES) == len(WORDS), (sum(c[0] for c in CUES), len(WORDS))
SUBS = []
i = 0
for k, (nw, txt) in enumerate(CUES):
    ws = WORDS[i:i + nw]
    plain = re.sub(r"\*\*", "", txt).replace("Follow,", "Follow")
    assert " ".join(w[2] for w in ws) == plain, ([w[2] for w in ws], plain)
    i += nw
    t0 = ws[0][0] - .06
    end = ws[-1][1] + .4
    if k + 1 < len(CUES):
        nxt = WORDS[i][0] - .06
        end = nxt if nxt - ws[-1][1] < .7 else ws[-1][1] + .45
    row = [round(max(0, t0), 3), round(end, 3), txt, ""]
    if T0["G20"] <= ws[0][0] < T0["G21"]:
        row.append(1600)                    # G20: plat LINK DI BIO di tengah layar, subtitle turun ke bawah
    SUBS.append(row)


def hero(t0, t1, text, sub="", count=None, style="gold", size=104, y=1480):
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y)
    if count:
        d["count"] = count
    return d


S = [
    ("G01", "Sebungkus rokok **Rp26.000**"),
    ("G02", "Siapa yang **paling untung**?"),
    ("G03", "**Rp19.000** langsung ke negara"),
    ("G04", "Pabrik cuma pegang **Rp7.000**"),
    ("G05", "Data: **laporan keuangan GGRM**"),
    ("G06", "Untung bersih **~Rp1.700**/bungkus"),
    ("G07", "Negara dapat **11x lipat**"),
    ("G08", "**Hitung punyamu**"),
    ("G09", "Setahun **~Rp7 juta** ke negara"),
    ("G10", "Cukai rokok 2025: **Rp211 T**"),
    ("G11", "Cukai tinggi itu **disengaja**"),
    ("G12", "Tapi lihat **6 bulan** ini"),
    ("G13", "Hilang **3,2 miliar batang**"),
    ("G14", "Laba justru **+308%**"),
    ("G15", "Harga naik, **cukai 2026 tetap**"),
    ("G16", "Jual sedikit, **untung tebal**"),
    ("G17", "Pelajaran buat **usaha kecil**"),
    ("G18", "Bukan **jualan sebanyak-banyaknya**"),
    ("G19", "**Tahu untung** tiap barang"),
    ("G20", "**Kalkulator HPP** • link di bio"),
    ("G21", "3,2 miliar batang **ke mana?**"),
    ("G22", "Rokok **tanpa pita cukai**"),
    ("G23", "Cukai turun? **SETUJU / NGGAK**"),
    ("G24", "Part 2 **cuma di akun ini**"),
]

HERO = [
    hero(1.55, 3.1, "Rp**26.000**", "harga sebungkus rokok (SKM, 12 batang)",
         dict(t0=1.55, t1=2.2, frm=0, to=26000, fmt="{}"), style="gold", size=120),
    hero(9.05, 10.3, "Rp**19.071**", "cukai Rp14.772 + PPN Rp2.822 + pajak rokok Rp1.477",
         dict(t0=9.05, t1=9.9, frm=0, to=19071, fmt="{}"), style="red", size=116),
    hero(22.75, 25.0, "Rp**1.700**", "laba bersih per bungkus (laba S1 2026 / produksi)", style="green", size=120),
    hero(27.1, 29.9, "**11**x", "Rp19.071 ke negara vs Rp1.700 ke pabrik",
         dict(t0=27.1, t1=27.6, frm=0, to=11, fmt="{}"), style="red", size=150),
    hero(35.13, 36.4, "Rp**6,96** jt", "Rp19.071 x 365 hari", style="red", size=116),
    hero(39.22, 43.2, "Rp**211** T", "cukai hasil tembakau 2025 (CNBC Indonesia)",
         dict(t0=39.22, t1=40.0, frm=0, to=211, fmt="{}"), style="gold", size=124),
    hero(53.92, 55.7, "-**3,2** M batang", "produksi S1 2026: 23,7 M -> 20,5 M batang", style="red", size=104),
    hero(59.68, 61.4, "+**308**%", "laba bersih Jan-Sep 2026 vs 2025",
         dict(t0=59.68, t1=60.3, frm=0, to=308, fmt="{}"), style="green", size=140),
]

COMMENTS = [dict(t=96.1, text="SETUJU, biar rokok ilegal mati", y=1400),
            dict(t=97.0, text="NGGAK, rokok itu harus mahal", y=1550),
            dict(t=97.8, text="SETUJU! warung juga kena imbas", y=1700)]

PUNCH = [(0.05, .8), (1.55, 1.0), (3.3, .4), (4.31, .7), (4.85, .6), (5.42, 1.0), (6.6, .8), (6.84, .5), (9.04, 1.2),
         (10.45, .5), (11.19, .6), (11.94, .5), (12.55, .5), (13.59, 1.0), (15.38, .5), (16.0, .5), (16.45, .5),
         (17.09, .5), (17.61, .6), (18.15, .5), (19.62, 1.0), (21.35, .5), (22.74, 1.1), (25.9, .6), (27.09, 1.3),
         (28.66, .6), (30.1, .4), (31.86, .6), (32.4, .6), (33.45, .5), (34.6, .4), (35.12, 1.0), (36.5, .4),
         (39.21, 1.3), (41.5, .5), (43.45, .6), (43.6, .8), (45.21, 1.0), (46.85, .5), (47.31, .6), (49.43, .6),
         (51.07, .7), (52.2, .5), (53.91, 1.3), (55.9, .6), (57.4, .5), (59.33, .6), (59.67, 1.3), (61.6, .8),
         (62.95, .8), (64.53, .8), (66.0, .5), (66.64, .6), (67.99, .8), (69.8, .4), (71.95, .5), (72.8, .4),
         (73.6, .4), (74.02, .6), (74.9, 1.0), (76.3, .7), (76.83, .5), (77.2, .5), (77.6, .5), (77.97, .5),
         (78.35, .5), (79.7, .5), (80.06, .9), (80.67, .6), (83.14, 1.1), (85.71, 1.2), (87.2, .8), (88.3, .9),
         (89.29, .8), (89.47, 1.0), (91.11, 1.2), (93.22, .9), (93.6, .4), (94.25, .4), (96.05, 1.0), (97.64, 1.0),
         (99.19, .7), (100.4, .5)]
FLASH = [(0.05, .18, "w"), (1.55, .16, "w"), (5.42, .2, "r"), (9.04, .22, "r"), (13.59, .16, "w"), (22.74, .16, "w"),
         (27.09, .22, "r"), (35.12, .18, "r"), (39.21, .22, "w"), (45.21, .18, "w"), (53.91, .24, "r"),
         (59.67, .2, "w"), (74.9, .2, "r"), (83.14, .2, "w"), (85.71, .22, "r"), (89.47, .22, "r"),
         (91.11, .18, "w"), (96.05, .16, "w"), (97.64, .16, "r")]
CHROMA = [(5.42, .3), (9.04, .35), (27.09, .35), (53.91, .4), (59.67, .3), (85.71, .35), (89.47, .35)]
PALE = [0, 0, "NONE"]

scenes = []


def lb(anchor, title, t, color="cyan", sub="", lift=60, until=None, dy=0):
    d = dict(anchor=anchor, title=title, sub=sub, color=color, t=t, lift=lift)
    if dy:
        d["dy"] = dy
    if until is not None:
        d["until"] = until
    return d


LABELS = {"G03": [lb("KD", "KATADATA", 10.8, "red", "public expose GGRM: net sales ~Rp7.000/bungkus", 50)],
          "G05": [lb("SW", "STOCKWATCH.ID", 18.9, "cyan", "laporan keuangan GGRM", 50)],
          "G10": [lb("KAS", "CNBC INDONESIA", 40.2, "gold", "CHT 2025: Rp211,7 triliun", 40)],
          "G13": [lb("IN", "iNEWS", 52.8, "red", "produksi S1 2026 turun 3,2 miliar batang", 50)],
          "G14": [lb("SI", "SURABAYA INSIDE", 56.7, "green", "laba GGRM Jan-Sep 2026 +308%", 50)],
          "G15": [lb("DT", "DETIK FINANCE", 62.9, "cyan", "tarif cukai rokok 2026 tidak naik", 50)]}
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=LABELS.get(sid, []), tilt=0,
                       theme="city" if sid in CITY else "neon"))

cfg = dict(scenes=scenes, hero=HERO, comments=COMMENTS, comment_scene="G23", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/ggm.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat: tiap animasi berbunyi.
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
ev += [
    # G01 kota -> warung, Rp26.000
    [0.0, "boom", .28], [0.02, "riser", .18, 1.3], [0.2, "car", .1, 2.0], [0.9, "horn", .07], [1.0, "pop", .18],
    [1.1, "paper", .16], [1.5, "stamp", .32], [1.55, "cash", .26], [1.6, "ticks", .16, .6], [2.25, "ding", .22],
    # G02 tanda tanya + mahkota vs pabrik dicoret
    [3.3, "pop", .22], [3.35, "sparkle", .16, .7], [4.2, "pop", .18], [4.31, "ding", .24], [4.35, "sparkle", .2, .9],
    [4.85, "whoosh", .2, .3], [5.0, "clank", .28], [5.02, "impact", .2], [5.42, "glitch", .26, .3],
    [5.44, "stamp", .32], [5.5, "boom", .2],
    # G03 bungkus raksasa, hujan koin ke negara
    [6.6, "whoosh", .2, .3], [6.75, "impact", .3], [6.84, "pop", .2], [7.6, "news", .2], [8.9, "riser", .18, .2],
    [9.04, "stamp", .34], [9.06, "boom", .26], [9.1, "coins_pour", .3, 2.2], [10.45, "clank", .2],
    [10.6, "cash", .22], [11.19, "pop", .22], [11.2, "ding", .2], [11.94, "pop", .2],
    # G04 pabrik: 7 koin, potongan satu per satu
    [12.6, "car", .1, 2.4], [12.7, "coin", .18], [12.85, "coin", .18], [13.0, "coin", .18], [13.15, "coin", .18],
    [13.3, "coin", .18], [13.45, "coin", .18], [13.59, "stamp", .3], [13.62, "cash", .22], [14.0, "clank", .1, .5],
    [15.38, "pop", .22], [15.4, "glitch", .14, .2], [15.45, "coin", .2], [16.0, "pop", .22], [16.05, "coin", .2],
    [16.45, "pop", .22], [16.5, "coin", .2], [17.09, "pop", .22], [17.14, "coin", .2], [17.61, "pop", .22],
    [17.66, "coin", .2], [17.0, "horn", .08],
    # G05 laporan keuangan
    [18.15, "pop", .2], [18.2, "sparkle", .16, .6], [18.6, "notif", .2], [19.5, "whoosh", .2, .3],
    [19.62, "impact", .3], [19.65, "paper", .24], [20.4, "type", .14],
    # G06 Rp1.700
    [21.35, "pop", .2], [21.45, "pop", .16], [22.74, "coin", .28], [22.76, "stamp", .28], [22.8, "ding", .22],
    [23.1, "sparkle", .14, .8],
    # G07 x11
    [25.9, "riser", .22, 1.0], [26.2, "pop", .2], [26.8, "clank", .22], [27.0, "riser", .14, .1],
    [27.09, "boom", .32], [27.1, "stamp", .32], [28.66, "pop", .22], [28.7, "coin", .16], [28.9, "pop", .18],
    # G08 warung lagi
    [30.1, "car", .1, 1.8], [31.86, "pop", .22], [31.9, "cash", .2], [32.4, "stamp", .28], [32.45, "tick", .2],
    # G09 365 bungkus
    [33.45, "ticks", .2, 1.2], [33.9, "pop", .2], [34.6, "coins_pour", .22, 1.4], [35.0, "riser", .14, .12],
    [35.12, "stamp", .32], [35.14, "cash", .28], [35.2, "boom", .2],
    # G10 KAS NEGARA Rp211 T
    [36.5, "car", .1, 2.4], [36.6, "whoosh", .2, 2.4], [37.8, "riser", .2, 1.4], [39.21, "boom", .34],
    [39.22, "stamp", .32], [39.25, "coins_pour", .24, 2.2], [39.3, "sparkle", .2, 1.0], [41.5, "pop", .22],
    [41.55, "news", .2],
    # G11 pita cukai disengaja
    [43.45, "pop", .2], [43.6, "whoosh", .2, .25], [43.82, "sticker", .34], [43.85, "impact", .22],
    [45.21, "stamp", .32], [45.24, "clank", .2], [46.85, "whoosh_rev", .2, .5], [47.31, "pop", .22],
    [47.35, "bass_drop", .18, 1.0],
    # G12 6 bulan
    [49.4, "pop", .14], [49.5, "pop", .14], [49.6, "pop", .14], [49.43, "glitch", .18, .3], [50.8, "pop", .2]] + [
    [round(51.0 + .17 * k, 2), "tick", .22] for k in range(6)] + [
    [52.0, "ding", .2],
    # G13 3,2 miliar batang hilang
    [52.2, "riser", .16, 1.6], [52.5, "notif", .2], [52.6, "pop", .18], [52.9, "pop", .18], [53.85, "glitch", .26, .35],
    [53.91, "glass", .3, 1.2], [53.93, "boom", .3], [53.95, "stamp", .3], [54.1, "flutter", .2, .8],
    # G14 +308%
    [55.9, "pop", .22], [55.95, "sparkle", .14, .5], [56.4, "notif", .2], [57.35, "pop", .2], [57.4, "whoosh", .16, .4],
    [59.2, "riser", .2, .4], [59.33, "whoosh", .22, .7], [59.67, "stamp", .34], [59.68, "boom", .28],
    [59.7, "cheer", .14, 1.4], [59.9, "cash", .22],
    # G15 harga naik, cukai tetap, biaya ditekan
    [61.6, "stamp", .3], [61.62, "whoosh", .18, .3], [62.6, "notif", .2], [62.95, "stamp", .3], [63.62, "clank", .22],
    [64.53, "stamp", .3], [64.56, "whoosh_rev", .18, .4],
    # G16 10 -> 6 bungkus, koin menebal
    [66.0, "pop", .16], [66.1, "pop", .16], [66.2, "pop", .16], [66.64, "glitch", .16, .2], [66.7, "pop", .2],
    [66.85, "pop", .2], [67.0, "pop", .2], [67.15, "pop", .2], [67.5, "pop", .2], [67.99, "coins_pour", .26, .8],
    [68.1, "cash", .24], [68.93, "ding", .22],
    # G17 Jalan UMKM
    [69.8, "whoosh", .2, 1.4], [70.0, "motor", .12, 1.6], [70.6, "horn", .08], [71.0, "notif", .16],
    # G18 gunungan kardus
    [71.95, "impact", .18], [72.23, "impact", .18], [72.51, "impact", .18], [72.79, "impact", .2],
    [73.07, "impact", .2], [73.35, "impact", .22], [74.02, "pop", .22], [74.85, "glitch", .24, .3],
    [74.9, "stamp", .32], [74.95, "boom", .24],
    # G19 label untung tiap barang
    [75.5, "pop", .2], [75.55, "paper", .14], [76.3, "stamp", .28]] + [
    [round(76.83 + .38 * k, 2), "coin", .22] for k in range(5)] + [[round(76.85 + .38 * k, 2), "pop", .16]
                                                                      for k in range(5)] + [
    [78.8, "ding", .22],
    # G20 CTA kalkulator HPP
    [79.7, "whoosh", .22, .5], [79.8, "riser", .16, .8], [80.06, "stamp", .32], [80.1, "sparkle", .22, 1.0],
    [80.67, "pop", .24], [80.7, "ding", .24], [81.4, "type", .16], [82.0, "tick", .16], [82.3, "tick", .16],
    [83.14, "stamp", .34], [83.16, "boom", .22], [83.2, "notif", .26], [83.64, "pop", .22], [84.0, "sparkle", .16, .8],
    # G21 3,2 miliar batang ke mana?
    [84.95, "car", .12, 2.6], [85.2, "horn", .1], [85.6, "riser", .14, .12], [85.71, "stamp", .32],
    [85.73, "boom", .3], [86.5, "whoosh", .2, 1.4], [87.2, "pop", .24], [87.3, "glitch", .2, .4],
    # G22 rokok ilegal, part 2
    [88.2, "whoosh", .2, .3], [88.42, "impact", .3], [88.45, "siren", .12, 1.6], [88.99, "pop", .2],
    [89.29, "glitch", .24, .3], [89.31, "clank", .24], [89.47, "stamp", .32], [89.5, "boom", .24],
    [91.0, "riser", .16, .12], [91.11, "stamp", .34], [91.15, "sparkle", .22, 1.0],
    # G23 komen SETUJU / NGGAK
    [92.4, "whoosh", .18, .4], [93.22, "stamp", .3], [93.6, "pop", .2], [94.25, "pop", .2], [96.05, "stamp", .3],
    [96.07, "ding", .24], [96.1, "notif", .24], [97.0, "notif", .24], [97.64, "stamp", .3], [97.66, "clank", .2],
    [97.8, "notif", .24],
    # G24 tarik mundur
    [99.0, "whoosh", .24, 2.0], [99.19, "pop", .22], [99.2, "riser", .16, 2.2], [99.4, "car", .1, 2.6],
    [100.3, "sparkle", .18, 1.4], [101.5, "ding", .22], [101.6, "boom", .2],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/ggm_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX")
