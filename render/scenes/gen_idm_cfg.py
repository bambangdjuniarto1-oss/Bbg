"""buat render/scenes/idm.json + render/scenes/idm_sfx.json — "Indomie Rp4.000: kok untung Indofood malah turun?".
Rumus 3K: KAIL (Rp4.000, dulu Rp2.000, panen untung? SALAH) -> KEJUTAN 1 (penjualan naik 14% jadi 64 T, untung bersih
turun; dari Rp100 cuma Rp9; sebungkus maks Rp380) -> KEJUTAN 2 (gandum 100% impor, 11 juta ton, bayar dolar; kurs
18.200; rupiah -1.000 = tagihan +3 T; utang dolar bengkak; 2 bungkus/hari = ~3 juta/tahun, dulu 1,5 juta) ->
PELAJARAN (bahan baku ikut dolar: terigu, gula, susu -> HPP naik diam-diam; cek tiap bulan; kalkulator link bio)
-> CTA (salah dolar, pabrik, atau kita? tulis di komen, follow).

  python3 render/scenes/gen_idm_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/idm_words.json"))
src = open("render/scenes_idm.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(I\d\d)", ([\d.]+)\)', src)]
T0 = dict(TL)
CITY = set(re.search(r"CITY = \{([^}]*)\}", src).group(1).replace('"', "").replace(" ", "").split(","))

CUES = [
    (4, "Indomie sekarang **4.000** sebungkus."),
    (5, "10 tahun lalu masih **2.000**."),
    (6, "Pasti **Indofood** lagi panen untung, kan?"),
    (1, "**Salah.**"),
    (2, "Sampai **September**,"),
    (4, "penjualan perusahaan pembuat Indomie"),
    (2, "naik **14%**."),
    (3, "Jadi **64 triliun**."),
    (4, "Tapi untung bersihnya malah"),
    (2, "**turun 13%**."),
    (7, "Dari setiap **100 rupiah** yang mereka jual,"),
    (6, "untung bersihnya cuma sekitar **9 rupiah**."),
    (5, "Kalau dihitung ke sebungkus **4.000**,"),
    (4, "paling banyak **380 perak**."),
    (4, "Terus duitnya ke mana?"),
    (2, "Ke **gandum**."),
    (5, "Gandum buat industri **100% impor**."),
    (5, "Setahun hampir **11 juta ton**"),
    (3, "dibayar pakai **dolar**."),
    (5, "Sekarang 1 dolar udah **18.200**."),
    (4, "Tiap rupiah melemah **1.000**,"),
    (6, "tagihan gandum kita nambah **3 triliun**."),
    (2, "**Belum selesai.**"),
    (6, "Indofood juga punya **utang dalam dolar**."),
    (2, "Rupiah melemah,"),
    (3, "utangnya ikut **bengkak**."),
    (7, "Buat kamu yang makan **2 bungkus** sehari"),
    (5, "setahun hampir **3 juta** rupiah."),
    (4, "Dulu cuma **1,5 juta**."),
    (4, "**Pelajaran** buat yang jualan:"),
    (5, "Bahan baku yang ikut **dolar**"),
    (5, "kayak **terigu**, **gula**, sama **susu**"),
    (5, "bisa bikin **HPP naik diam-diam**."),
    (3, "**Cek tiap bulan**."),
    (5, "Kalkulatornya ada di **link bio**."),
    (4, "Jadi Indomie naik itu"),
    (4, "salah **dolar**, salah **pabrik**,"),
    (3, "atau salah **kita**"),
    (6, "yang belum bisa nanem **gandum** sendiri?"),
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
    if T0["I23"] <= ws[0][0] < T0["I24"]:
        row.append(1600)                    # I23: plat LINK DI BIO di bawah HP
    SUBS.append(row)


def hero(t0, t1, text, sub="", count=None, style="gold", size=104, y=1480):
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y)
    if count:
        d["count"] = count
    return d


S = [
    ("I01", "Indomie **Rp4.000** sebungkus"),
    ("I02", "10 tahun lalu **Rp2.000**"),
    ("I03", "Indofood **panen untung?**"),
    ("I04", "**SALAH.**"),
    ("I05", "Penjualan **naik 14%**"),
    ("I06", "Jadi **Rp64 triliun**"),
    ("I07", "Untung bersih **malah turun**"),
    ("I08", "Dari Rp100, untung **cuma Rp9**"),
    ("I09", "Rp4.000 > untung **maks Rp380**"),
    ("I10", "Sisanya ke mana? **Gandum**"),
    ("I11", "Gandum industri **100% impor**"),
    ("I12", "11 juta ton, **bayar dolar**"),
    ("I13", "US$1 = **Rp18.200+**"),
    ("I14", "Rupiah **melemah Rp1.000**"),
    ("I15", "Tagihan gandum **+Rp3 T**"),
    ("I16", "**Belum selesai**"),
    ("I17", "Utang dolar **ikut bengkak**"),
    ("I18", "2 bungkus/hari = **Rp2,9 juta/thn**"),
    ("I19", "Dulu cuma **Rp1,5 juta**"),
    ("I20", "**Pelajaran** buat yang jualan"),
    ("I21", "Bahan baku ikut dolar = **HPP naik**"),
    ("I22", "**Cek tiap bulan**"),
    ("I23", "Kalkulator HPP • **link di bio**"),
    ("I24", "Salah **dolar, pabrik, atau kita?**"),
    ("I25", "**Tulis di komen**"),
    ("I26", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(0.62, 1.95, "Rp**4.000**", "per bungkus di warung (harga versi naskah)", size=132),
    hero(18.72, 19.95, "Rp**9** dari Rp100", "laba bersih 6,1 T / penjualan 64,4 T = 9,5%", style="gold", size=104),
    hero(43.03, 44.45, "+Rp**3** T", "± US$3 miliar tagihan gandum x Rp1.000 (hitungan kasar)",
         dict(t0=43.03, t1=43.5, frm=0, to=3, fmt="{}"), size=132),
]

COMMENTS = [dict(t=73.3, text="SALAH DOLAR, gandumnya kan bayar pakai dolar", y=1400),
            dict(t=73.65, text="SALAH KITA, tiap hari makan mi terus", y=1550),
            dict(t=74.0, text="SALAH PABRIK, harusnya bisa lebih efisien", y=1700)]

PUNCH = [(0.35, 1.2), (0.62, 1.1), (1.2, .5), (2.15, .6), (3.25, 1.0), (3.55, 1.2), (5.0, 1.0), (6.62, 1.4),
         (6.66, 1.2), (8.1, 1.0), (10.23, 1.0), (11.32, .8), (11.9, 1.1), (14.34, 1.2), (14.6, .6), (16.14, .9),
         (18.72, 1.3), (19.0, .7), (21.98, 1.0), (23.16, 1.2), (24.7, .6), (26.09, 1.1), (28.82, 1.3), (29.6, .6),
         (31.80, 1.1), (33.82, 1.0), (36.33, 1.2), (36.8, .6), (40.21, 1.2), (41.19, 1.0), (43.03, 1.3),
         (44.61, 1.4), (47.17, 1.0), (48.2, .5), (49.2, .5), (50.23, 1.2), (52.22, 1.0), (54.44, 1.2), (56.03, 1.1),
         (57.16, 1.2), (59.78, .7), (60.16, .7), (60.63, .7), (61.73, 1.2), (62.87, .8), (64.13, 1.1), (66.64, 1.1),
         (69.20, .8), (69.97, .8), (70.95, .8), (72.06, .9), (73.20, 1.0), (74.48, .8)]
FLASH = [(0.35, .18, "w"), (0.62, .16, "w"), (3.55, .16, "r"), (6.62, .24, "r"), (10.23, .16, "w"), (14.34, .2, "r"),
         (18.72, .18, "w"), (23.16, .16, "w"), (26.09, .16, "w"), (28.82, .2, "r"), (33.82, .16, "w"),
         (36.33, .2, "r"), (40.21, .18, "r"), (43.03, .22, "r"), (44.61, .24, "r"), (50.23, .2, "r"),
         (54.44, .18, "w"), (57.16, .18, "w"), (61.73, .2, "r"), (64.13, .14, "w"), (66.64, .14, "w"),
         (73.20, .14, "w")]
CHROMA = [(6.62, .4), (14.34, .3), (28.82, .3), (36.33, .3), (43.03, .35), (44.61, .4), (50.23, .35), (61.73, .3)]
PALE = [0, 0, "NONE"]


def lb(anchor, title, t, color="cyan", sub="", lift=60, until=None, dy=0):
    d = dict(anchor=anchor, title=title, sub=sub, color=color, t=t, lift=lift)
    if dy:
        d["dy"] = dy
    if until is not None:
        d["until"] = until
    return d


LABELS = {"I05": [lb("LK", "ICBP JAN-SEP 2026", 8.6, "cyan", "penjualan Rp64,45 T vs Rp56,27 T (IDX Channel, 30/10/2026)",
                     40, until=10.1)],
          "I07": [lb("B", "DATA LAPORAN: -14%", 14.9, "gold", "laba bersih Rp7,1 T > Rp6,1 T (VO: 13%)", 40,
                     until=15.35)],
          "I09": [lb("PK", "HITUNGAN KASAR", 23.5, "gold", "9,5% x Rp4.000 = Rp378", 40, until=24.5)],
          "I11": [lb("SH", "IMPOR GANDUM 2025", 29.0, "cyan", "10,84 juta ton (BPS, via Databoks)", 40, until=30.7)],
          "I13": [lb("KB", "JISDOR 4 DES 2026", 37.0, "cyan", "Rp18.417 per US$ (rekor Rp18.431, 3 Des)", 40,
                     until=38.4)],
          "I18": [lb("BW", "2 x Rp4.000 x 365", 54.7, "gold", "= Rp2,92 juta", 40, until=55.55)],
          "I19": [lb("KL", "2 x Rp2.000 x 365", 56.2, "gold", "= Rp1,46 juta", 40, until=57.05)]}
# adegan yang plate atasnya tertabrak bubble: gambar 3D digeser turun (piksel output) saat compose
SHIFT = {"I03": 260, "I10": 150, "I11": 250, "I12": 240, "I13": 300, "I14": 100,
         "I17": 110, "I19": 90, "I21": 70, "I23": 60, "I25": 40}

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=LABELS.get(sid, []), tilt=0,
                       theme="city" if sid in CITY else "neon"))
    if sid in SHIFT:
        scenes[-1]["shift_y"] = SHIFT[sid]

cfg = dict(scenes=scenes, hero=HERO, comments=COMMENTS, comment_scene="I25", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/idm.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat: tiap animasi berbunyi + suasana.
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
ev += [
    # I01 kota raksasa -> warmindo, bungkus raksasa menghentak
    [0.0, "boom", .32], [0.0, "riser", .16, .5], [0.05, "whoosh", .24, 1.0], [0.1, "bed", .1, 2.0],
    [0.35, "impact", .34], [0.38, "bass_drop", .22, .9], [0.62, "stamp", .36], [0.64, "cash", .24],
    [1.2, "pop", .24], [1.3, "sparkle", .16, .6], [1.5, "motor", .1, .8],
    # I02 2.000 vs 4.000, x2
    [2.1, "pop", .24], [2.3, "pop", .22], [2.4, "pop", .2], [3.25, "stamp", .32], [3.27, "coin", .22],
    [3.55, "stamp", .38], [3.57, "glitch", .2, .3], [3.6, "bass_drop", .2, .6],
    # I03 pabrik: koin mengalir
    [4.15, "whoosh", .22, .9], [4.3, "coins_pour", .24, 1.6], [4.6, "car", .08, 1.6], [5.0, "stamp", .34],
    [5.05, "ding", .22], [5.9, "cash", .2],
    # I04 SALAH
    [6.6, "siren", .2, .7], [6.62, "impact", .38], [6.64, "stamp", .4], [6.66, "glitch", .24, .4], [6.7, "boom", .26],
    # I05 laporan keuangan + berita
    [7.4, "news", .26], [7.65, "pop", .2], [8.1, "paper", .24], [8.12, "impact", .28], [9.0, "ticks", .14, .9],
    [10.23, "stamp", .34], [10.25, "ding", .22],
    # I06 batang penjualan
    [11.1, "riser", .16, .5], [11.2, "pop", .2], [11.32, "whoosh_rev", .2, .4], [11.6, "pop", .22],
    [11.9, "stamp", .34], [11.92, "cash", .24], [12.3, "sparkle", .16, .6],
    # I07 untung turun
    [13.4, "pop", .22], [14.2, "whoosh_rev", .22, .4], [14.34, "stamp", .36], [14.36, "bass_drop", .22, .9],
    [14.6, "pop", .2], [14.8, "glitch", .16, .25],
    # I08 100 koin -> 9
    [15.5, "ticks", .2, .7], [16.14, "stamp", .32], [16.3, "coin", .18], [16.6, "coin", .16], [17.0, "coin", .16],
    [18.72, "stamp", .36], [18.74, "coins_pour", .26, 1.0], [18.8, "whoosh", .24, .7], [19.0, "ding", .26],
    [19.3, "sparkle", .18, .6],
    # I09 minimarket
    [20.1, "notif", .1], [20.2, "crowd", .06, 4.0], [21.6, "paper", .18], [21.98, "stamp", .32], [22.0, "scan", .18, .5],
    [22.3, "ping", .18], [23.16, "stamp", .36], [23.18, "coin", .24], [23.5, "ticks", .14, .5],
    # I10 ke mana? gandum
    [24.7, "pop", .24], [25.0, "pop", .2], [25.9, "glitch", .2, .25], [25.95, "whoosh_rev", .2, .3],
    [26.0, "flutter", .22, .6], [26.09, "stamp", .36], [26.12, "sparkle", .2, .8],
    # I11 laut + kapal + crane
    [27.1, "whoosh", .24, 1.2], [27.2, "horn", .22], [27.4, "bed", .08, 3.3], [27.6, "clank", .2], [28.3, "chain", .2, .6],
    [28.82, "stamp", .38], [28.84, "boom", .24], [29.4, "chain", .18, .6], [29.6, "news", .24], [30.2, "clank", .18],
    # I12 silo + dolar
    [30.9, "whoosh", .2, .8], [31.2, "clank", .14], [31.80, "stamp", .34], [31.82, "impact", .22], [33.82, "stamp", .34],
    [33.9, "coins_pour", .24, 1.2], [34.0, "cash", .22],
    # I13 papan kurs
    [34.8, "whoosh", .22, .9], [35.0, "car", .08, 2.0], [35.6, "ticks", .2, .8], [36.33, "stamp", .38],
    [36.35, "glitch", .22, .4], [36.37, "bass_drop", .22, .8], [36.8, "news", .24],
    # I14 timbangan
    [38.6, "pop", .22], [38.7, "pop", .2], [39.6, "clank", .2], [40.21, "stamp", .36], [40.3, "clank", .26],
    [40.35, "impact", .26], [40.5, "coin", .2],
    # I15 tagihan +3 T
    [41.19, "paper", .24], [41.21, "impact", .3], [42.2, "ticks", .2, .6], [42.3, "cash", .2], [42.6, "cash", .2],
    [43.03, "stamp", .4], [43.05, "boom", .28], [43.08, "coins_pour", .22, .8],
    # I16 belum selesai: sirene
    [44.58, "siren", .3, 1.6], [44.61, "stamp", .4], [44.63, "impact", .3], [44.65, "glitch", .24, .4],
    # I17 utang dolar mengembang
    [46.5, "paper", .2], [47.17, "stamp", .34], [47.2, "pop", .24], [48.2, "riser", .14, .3], [48.6, "news", .22],
    [49.2, "riser", .16, .3], [50.0, "riser", .2, .3], [50.23, "stamp", .36], [50.25, "boom", .28],
    # I18 dapur
    [50.7, "bed", .08, 4.8], [51.0, "glass", .14, .3], [52.22, "stamp", .32], [52.25, "pop", .2], [52.35, "pop", .2],
    [53.2, "ticks", .16, .9], [54.44, "stamp", .36], [54.46, "cash", .26], [54.5, "coins_pour", .2, .6],
    # I19 warung senja
    [55.7, "news", .22], [55.8, "motor", .14, 1.2], [56.03, "stamp", .32], [56.05, "ding", .2],
    # I20 pelajaran
    [57.2, "pop", .22], [57.16, "stamp", .34], [57.25, "ding", .28], [57.3, "sparkle", .22, .9], [57.78, "pop", .2],
    # I21 terigu gula susu -> HPP naik
    [59.2, "pop", .2], [59.3, "sticker", .2], [59.78, "pop", .24], [60.16, "pop", .24], [60.63, "pop", .24],
    [60.8, "sticker", .18], [61.6, "riser", .18, .5], [61.73, "stamp", .36], [61.75, "bass_drop", .22, .9],
    [62.87, "stamp", .3], [62.9, "glitch", .14, .25],
    # I22 kalender
    [64.13, "impact", .3], [64.15, "stamp", .32], [64.3, "tick", .2], [64.45, "tick", .2], [64.6, "ding", .24],
    # I23 HP kalkulator + link bio
    [65.6, "notif", .26], [65.62, "stamp", .3], [66.0, "type", .16], [66.2, "pop", .2], [66.64, "stamp", .34],
    [66.66, "sparkle", .2, .7],
    # I24 dolar / pabrik / kita
    [68.4, "pop", .22], [69.20, "stamp", .32], [69.22, "coin", .24], [69.97, "stamp", .32], [70.0, "clank", .2],
    [70.95, "stamp", .32], [70.98, "pop", .2], [72.06, "flutter", .22, .6], [72.1, "sparkle", .2, .7],
    [72.3, "pop", .2],
    # I25 komentar
    [73.15, "pop", .24], [73.20, "stamp", .34], [73.3, "notif", .24], [73.65, "notif", .24], [74.0, "notif", .24],
    # I26 tarik mundur kota
    [74.45, "whoosh", .26, 1.8], [74.5, "riser", .18, 1.6], [74.6, "bed", .08, 2.0], [75.2, "horn", .12],
    [75.6, "sparkle", .18, .9], [76.1, "boom", .2],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/idm_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX")
