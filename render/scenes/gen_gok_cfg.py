"""buat render/scenes/gok.json + render/scenes/gok_sfx.json — "Gratis ongkir 12.12: ongkirnya cuma pindah ke harga".
Rumus 3K: KORBAN (checkout 12.12 ongkir nol, kurir tetap dibayar) -> KEJUTAN 1 (kaos Rp100.000: admin 10rb + gratis
ongkir 8rb + proses pesanan Rp1.250 = Rp19.250 > cukai sebungkus rokok, belum iklan & afiliator) -> KEJUTAN 2 (harga
marketplace dipasang lebih mahal dari website; yang nggak naikin harga untungnya kepotong 50% -> 25%) -> CTA HPP +
link bio -> KAIL (setuju/nggak, part 2 harga coret).

  python3 render/scenes/gen_gok_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/gok_words.json"))
src = open("render/scenes_gok.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(O\d\d)", ([\d.]+)\)', src)]
T0 = dict(TL)
CITY = set(re.search(r"CITY = \{([^}]*)\}", src).group(1).replace('"', "").replace(" ", "").split(","))

CUES = [
    (3, "**12 Desember** nanti,"),
    (2, "kamu **checkout**,"),
    (2, "ongkirnya **nol**."),
    (3, "Kurirnya **tetap dibayar**."),
    (3, "**Duitnya dari mana?**"),
    (5, "Kita ikutin 1 kaos **Rp100.000**,"),
    (4, "kamu bayar **Rp100.000** pas."),
    (4, "Yang masuk ke penjual"),
    (3, "**nggak sampai segitu**."),
    (3, "**Admin fashion** dipotong"),
    (2, "sampai **Rp10.000**."),
    (4, "Ikut program **gratis ongkir**,"),
    (4, "dipotong lagi sampai **Rp8.000**."),
    (4, "Plus **biaya proses pesanan**"),
    (1, "**Rp1.250**,"),
    (3, "totalnya **Rp19.000 lebih**."),
    (4, "**Lebih gede** dari **cukai**"),
    (2, "**sebungkus rokok**."),
    (3, "Itu belum **iklan**"),
    (3, "dan belum **afiliator**."),
    (4, "Terus penjualnya **rela rugi?**"),
    (2, "**Nggak juga**."),
    (4, "Banyak yang pasang harga"),
    (2, "di **marketplace**,"),
    (5, "**lebih mahal** daripada di Instagram."),
    (3, "Jadi ongkirnya tetap"),
    (3, "**kamu yang bayar**."),
    (4, "Cuma sekarang namanya **harga**."),
    (5, "Yang nggak berani **naikin harga**,"),
    (3, "**untungnya** yang **kepotong**."),
    (4, "Ada **seller baju** yang"),
    (3, "untungnya turun dari"),
    (3, "**50%** jadi **25%**."),
    (4, "Buat kamu yang **jualan**,"),
    (4, "masukin **semua potongan** tadi"),
    (5, "ke **HPP** sebelum ikut **12.12**."),
    (5, "**Kalkulatornya** ada di **link bio**."),
    (4, "Jadi **gratis ongkir** itu"),
    (6, "cuma ongkir yang **dipindah ke harga**."),
    (3, "**Setuju** atau **nggak?**"),
    (3, "Tulis di **komen**."),
    (3, "Besok **part 2**,"),
    (3, "**harga coret** 12.12."),
    (4, "**Follow** biar nggak ketinggalan."),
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
    if T0["O18"] <= ws[0][0] < T0["O19"]:
        row.append(1600)                    # O18: plat LINK DI BIO di tengah layar
    SUBS.append(row)


def hero(t0, t1, text, sub="", count=None, style="gold", size=104, y=1480):
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y)
    if count:
        d["count"] = count
    return d


S = [
    ("O01", "**12.12**: ongkirnya **Rp0**"),
    ("O02", "Kurir **tetap dibayar**"),
    ("O03", "Duitnya **dari mana?**"),
    ("O04", "1 kaos **Rp100.000**"),
    ("O05", "Yang masuk ke penjual **nggak segitu**"),
    ("O06", "Admin fashion **-Rp10.000**"),
    ("O07", "Gratis ongkir **-Rp8.000**"),
    ("O08", "Proses pesanan **-Rp1.250**"),
    ("O09", "Total potongan **Rp19.250**"),
    ("O10", "Lebih gede dari **cukai rokok**"),
    ("O11", "Belum **iklan + afiliator**"),
    ("O12", "Penjual **rela rugi?**"),
    ("O13", "Marketplace **lebih mahal**"),
    ("O14", "Ongkir **pindah ke harga**"),
    ("O15", "Harga tetap = **untung kepotong**"),
    ("O16", "Untung **50% jadi 25%**"),
    ("O17", "Masukin ke **HPP** sebelum 12.12"),
    ("O18", "**Kalkulator HPP** • link di bio"),
    ("O19", "Gratis ongkir = **ongkir di harga**"),
    ("O20", "**SETUJU / NGGAK?**"),
    ("O21", "Part 2: **harga coret 12.12**"),
    ("O22", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(17.02, 18.45, "-Rp**10.000**", "admin fashion Kategori A: 10% (seller non-Star)", style="red", size=108),
    hero(21.91, 23.05, "-Rp**8.000**", "program Gratis Ongkir XTRA: tarif sampai 8%", style="red", size=108),
    hero(27.53, 29.1, "Rp**19.250**", "Rp10.000 + Rp8.000 + Rp1.250 dari kaos Rp100.000",
         dict(t0=27.53, t1=28.2, frm=0, to=19250, fmt="{}"), style="red", size=120),
    hero(52.9, 54.05, "**25**%", "untung seller baju dulu 50% (Kontan)",
         dict(t0=52.9, t1=53.3, frm=50, to=25, fmt="{}"), style="red", size=140),
]

COMMENTS = [dict(t=65.0, text="SETUJU, pantes di web tokonya lebih murah", y=1400),
            dict(t=65.6, text="NGGAK, aku tetap suka gratis ongkir", y=1550),
            dict(t=66.0, text="SETUJU! seller kejepit tiap tanggal kembar", y=1700)]

PUNCH = [(0.05, .8), (0.35, .6), (1.75, .7), (2.89, 1.2), (3.6, .4), (4.81, 1.0), (6.05, .6), (7.75, .5), (8.47, 1.0),
         (9.85, .5), (10.5, 1.0), (11.39, .8), (12.3, .9), (12.97, .5), (13.6, 1.1), (15.2, .5), (15.82, .9),
         (16.9, .5), (17.02, 1.2), (19.37, .5), (19.77, .8), (20.59, .9), (21.6, .5), (21.91, 1.2), (23.84, .5),
         (24.57, 1.1), (24.9, .4), (25.1, .4), (25.35, .4), (26.75, .9), (27.53, 1.3), (28.45, .8), (29.9, .9),
         (30.66, 1.0), (32.24, .9), (32.51, .8), (33.34, .8), (35.4, 1.0), (36.27, 1.1), (36.42, .8), (37.42, .5),
         (38.57, .6), (39.51, 1.0), (40.3, .4), (41.73, .7), (42.71, .6), (43.6, .5), (44.49, 1.2), (45.73, .5),
         (46.19, .7), (47.35, .5), (47.91, .9), (48.13, 1.0), (49.77, .6), (50.84, .6), (51.73, 1.0), (52.68, .8),
         (52.9, 1.3), (55.45, .4), (55.73, .4), (55.95, .4), (56.84, 1.1), (57.49, .8), (59.02, .5), (59.86, 1.1),
         (61.66, .8), (62.5, .5), (63.55, 1.2), (64.48, .9), (64.6, .6), (64.95, .6), (65.22, .5), (66.73, 1.1),
         (67.41, .5), (67.55, .9), (67.93, 1.0), (69.4, .6), (70.5, .4)]
FLASH = [(0.05, .18, "w"), (2.89, .18, "w"), (4.81, .14, "w"), (8.47, .16, "w"), (13.6, .2, "r"), (15.82, .22, "w"),
         (17.02, .2, "r"), (20.59, .22, "w"), (21.91, .2, "r"), (24.57, .16, "r"), (27.53, .24, "r"), (30.66, .18, "r"),
         (36.27, .2, "r"), (39.51, .16, "w"), (44.49, .22, "w"), (47.91, .22, "w"), (52.9, .24, "r"),
         (56.84, .18, "w"), (59.86, .16, "w"), (63.55, .2, "w"), (66.73, .18, "w"), (67.55, .18, "r")]
CHROMA = [(2.89, .3), (13.6, .3), (17.02, .3), (21.91, .3), (27.53, .4), (36.27, .3), (44.49, .35), (52.9, .4),
          (63.55, .3)]
PALE = [0, 0, "NONE"]

scenes = []


def lb(anchor, title, t, color="cyan", sub="", lift=60, until=None, dy=0):
    d = dict(anchor=anchor, title=title, sub=sub, color=color, t=t, lift=lift)
    if dy:
        d["dy"] = dy
    if until is not None:
        d["until"] = until
    return d


LABELS = {"O06": [lb("BAR", "SHOPEE SELLER", 15.6, "red", "biaya admin fashion Kat. A non-Star: 10%", 50, until=16.95)],
          "O07": [lb("VN", "TARIF 2026", 19.9, "green", "Gratis Ongkir XTRA: 1-8% per produk", 40, until=21.85)],
          "O08": [lb("TG", "SEJAK JULI 2025", 25.4, "cyan", "biaya proses pesanan Rp1.250/pesanan", 40)],
          "O13": [lb("LT", "ILUSTRASI", 40.5, "gold", "harga contoh, bukan harga resmi toko", 40)],
          "O16": [lb("MC", "KONTAN", 49.9, "red", "seller baju: dulu untung 50%, kini 25%", 40, until=52.6)]}
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=LABELS.get(sid, []), tilt=0,
                       theme="city" if sid in CITY else "neon"))

cfg = dict(scenes=scenes, hero=HERO, comments=COMMENTS, comment_scene="O20", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/gok.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat: tiap animasi berbunyi.
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
ev += [
    # O01 kota raksasa -> menara marketplace, HP checkout, ONGKIR Rp0
    [0.0, "boom", .3], [0.02, "riser", .18, 1.6], [0.3, "pop", .2], [0.35, "sticker", .26], [0.5, "car", .1, 2.4],
    [1.0, "horn", .08], [1.4, "whoosh", .2, .6], [1.75, "pop", .22], [1.8, "notif", .24], [1.95, "type", .14],
    [2.3, "tick", .2], [2.47, "tick", .2], [2.8, "riser", .14, .1], [2.89, "stamp", .34], [2.9, "ding", .28],
    [2.92, "sparkle", .2, .9],
    # O02 van keluar gudang, koin ke kurir
    [3.55, "motor", .16, 2.2], [3.7, "door", .16], [3.9, "horn", .12], [4.3, "car", .12, 1.4], [4.81, "stamp", .3],
    [4.85, "coins_pour", .26, .9], [4.9, "cash", .24], [5.3, "whoosh", .16, .5],
    # O03 toko: tanda tanya, kaos terangkat, Rp100.000
    [5.98, "door", .18], [6.05, "pop", .22], [6.1, "sparkle", .14, .6], [6.36, "ding", .2], [7.4, "pop", .14],
    [7.75, "whoosh", .2, .4], [7.8, "flutter", .2, .6], [8.0, "swoosh", .16, .6], [8.47, "stamp", .32],
    [8.5, "cash", .22], [9.2, "crowd", .08, .5],
    # O04 bayar Rp100.000 pas
    [9.72, "notif", .24], [9.85, "pop", .2], [10.1, "type", .14], [10.5, "stamp", .32], [10.52, "coin", .22],
    [11.0, "scan", .16], [11.39, "ding", .28], [11.41, "stamp", .28], [11.6, "sparkle", .16, .6],
    # O05 koin mengalir dari menara ke gudang, sebagian rontok
    [12.3, "stamp", .3], [12.4, "whoosh", .2, 1.0], [12.6, "coins_pour", .28, 1.8], [12.97, "pop", .22],
    [13.4, "coins_pour", .18, .8], [13.6, "stamp", .32], [13.62, "glitch", .2, .3], [14.15, "clank", .2],
    [14.3, "car", .1, .8],
    # O06 batang uang, potong admin
    [15.12, "ticks", .22, .4], [15.3, "pop", .2], [15.42, "sticker", .26], [15.45, "pop", .18], [15.75, "riser", .14, .1],
    [15.82, "glass", .2, .4], [15.83, "swoosh", .26, .4], [16.0, "whoosh", .22, .8], [16.9, "clank", .24],
    [16.95, "coin", .22], [17.02, "stamp", .34], [17.04, "boom", .26], [17.1, "cash", .2],
    # O07 van gratis ongkir, potong lagi
    [18.6, "pop", .2], [19.37, "car", .18, .8], [19.4, "pop", .2], [19.77, "stamp", .3], [19.8, "horn", .1],
    [20.5, "riser", .14, .1], [20.59, "glass", .2, .4], [20.6, "swoosh", .26, .4], [20.75, "whoosh", .22, .8],
    [21.6, "clank", .22], [21.65, "coin", .2], [21.91, "stamp", .34], [21.93, "boom", .26], [22.2, "cash", .18],
    # O08 gudang: packing, scan, Rp1.250 per paket
    [23.1, "crowd", .1, 3.4], [23.3, "paper", .16], [23.5, "paper", .14], [23.84, "pop", .22],
    [24.1, "scan", .26], [24.3, "ping", .2], [24.57, "stamp", .32], [24.6, "cash", .22], [24.9, "pop", .2],
    [25.12, "pop", .2], [25.34, "pop", .2], [25.56, "pop", .2], [25.9, "scan", .2], [26.1, "ping", .18],
    # O09 struk, total Rp19.250
    [26.7, "whoosh", .22, .3], [26.85, "paper", .26], [26.9, "impact", .26], [27.0, "clank", .18], [27.1, "clank", .18],
    [27.2, "clank", .18], [27.53, "stamp", .34], [27.55, "ticks", .2, .7], [27.6, "boom", .28], [28.25, "ding", .24],
    [28.45, "stamp", .28], [28.5, "glitch", .16, .25],
    # O10 jungkat-jungkit vs cukai rokok
    [29.3, "pop", .22], [29.6, "pop", .18], [29.9, "whoosh_low", .26, .6], [30.1, "impact", .3], [30.15, "clank", .2],
    [30.25, "pop", .22], [30.66, "stamp", .34], [30.7, "boom", .24], [31.2, "ding", .18],
    # O11 iklan + afiliator jatuh
    [32.24, "stamp", .32], [32.4, "whoosh", .2, .3], [32.51, "impact", .3], [32.7, "pop", .18], [33.2, "whoosh", .2, .3],
    [33.34, "impact", .3], [33.5, "pop", .18], [33.6, "notif", .2], [33.9, "glitch", .16, .3],
    # O12 toko offline, rela rugi? nggak juga
    [34.4, "car", .12, 2.0], [34.6, "crowd", .08, 2.2], [35.4, "stamp", .32], [35.42, "glitch", .18, .3],
    [36.27, "glass", .18, .3], [36.28, "stamp", .32], [36.42, "boom", .26], [36.45, "stamp", .3], [36.8, "horn", .08],
    # O13 website vs marketplace
    [37.42, "whoosh", .2, .4], [37.5, "pop", .22], [37.9, "type", .16], [38.24, "notif", .22], [38.57, "pop", .22],
    [39.5, "riser", .14, .1], [39.51, "stamp", .32], [39.55, "bass_drop", .16, .8], [40.04, "pop", .22],
    [40.3, "sticker", .22], [40.6, "cash", .18],
    # O14 van ke rumah pembeli, ONGKIR -> HARGA
    [41.15, "motor", .2, 2.6], [41.73, "pop", .24], [42.0, "car", .1, 1.4], [42.71, "pop", .22], [43.0, "horn", .14],
    [43.6, "whoosh", .16, .4], [43.9, "door", .16], [44.2, "paper", .2], [44.3, "whoosh_rev", .2, .3],
    [44.49, "stamp", .34], [44.52, "boom", .26], [44.6, "cash", .22], [45.0, "heart", .16],
    # O15 harga dikunci, untung menyusut
    [45.6, "pop", .2], [45.73, "pop", .22], [46.19, "chain", .28], [46.22, "clank", .2], [46.55, "pop", .22],
    [47.35, "whoosh_rev", .22, .9], [47.4, "pop", .2], [47.91, "glass", .2, .4], [47.92, "swoosh", .24, .4],
    [48.13, "stamp", .34], [48.15, "boom", .24],
    # O16 gudang, berita Kontan, 50% -> 25%
    [48.9, "crowd", .08, 5.0], [49.77, "news", .24], [49.8, "pop", .22], [50.84, "paper", .22], [50.9, "pop", .2],
    [51.73, "stamp", .3], [51.75, "ding", .2], [52.6, "riser", .14, .1], [52.68, "glitch", .22, .3],
    [52.7, "glass", .16, .3], [52.9, "stamp", .34], [52.92, "bass_drop", .22, 1.0], [52.95, "boom", .26],
    # O17 meja HPP: potongan masuk laptop
    [54.2, "type", .16], [54.8, "type", .14], [55.45, "pop", .2], [55.73, "pop", .2], [55.95, "pop", .2],
    [56.4, "whoosh", .16, .3], [56.5, "coin", .18], [56.6, "whoosh", .16, .3], [56.7, "coin", .18],
    [56.84, "stamp", .34], [56.86, "sparkle", .2, .8], [57.0, "type", .16], [57.49, "stamp", .3], [57.7, "ding", .2],
    # O18 kalkulator HPP, link di bio
    [58.95, "whoosh", .22, .4], [59.02, "notif", .26], [59.3, "pop", .22], [59.35, "sparkle", .18, .7],
    [59.86, "stamp", .34], [59.88, "boom", .22], [60.2, "ding", .22],
    # O19 ONGKIR terbang jadi HARGA
    [60.85, "whoosh", .24, 1.2], [61.0, "car", .1, 2.4], [61.66, "pop", .26], [62.5, "whoosh", .26, .8],
    [62.55, "coins_pour", .26, 1.0], [63.3, "glitch", .2, .25], [63.55, "stamp", .36], [63.57, "boom", .3],
    [63.7, "cheer", .1, 1.0],
    # O20 SETUJU / NGGAK + komentar
    [64.48, "stamp", .32], [64.6, "stamp", .26], [64.62, "ding", .22], [64.95, "stamp", .26], [64.97, "clank", .2],
    [65.0, "notif", .24], [65.22, "pop", .22], [65.6, "notif", .24], [66.0, "notif", .24],
    # O21 harga coret, part 2
    [66.3, "pop", .2], [66.73, "stamp", .34], [66.76, "sparkle", .2, .9], [67.41, "pop", .22], [67.55, "swoosh", .26, .3],
    [67.57, "glass", .14, .3], [67.93, "stamp", .32], [67.95, "cash", .22], [68.2, "pop", .2], [68.6, "riser", .14, .7],
    # O22 tarik mundur kota
    [69.35, "whoosh", .26, 2.0], [69.4, "pop", .22], [69.45, "riser", .18, 2.0], [69.6, "car", .1, 2.0],
    [70.3, "sparkle", .18, 1.2], [71.2, "ding", .22], [71.3, "boom", .2],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/gok_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX")
