"""buat render/scenes/qrs.json + render/scenes/qrs_sfx.json — "QRIS: 800 transaksi per detik, bisnisnya dari mana?".
Rumus 3K: KORBAN (800 scan/detik, Rp3,3 T/hari, ~72 jt pengguna, 51 jt merchant, rata-rata Rp48 rb, MDR 0% s.d.
Rp100 rb sejak Oktober) -> KEJUTAN (kalau gratis, bisnisnya dari mana: MDR 0,3-0,7% dibagi penerbit/penerima/
switching/asosiasi, BI Rp0; uang besar dari belakang: saldo mengendap + data -> pinjaman = loss leader) -> KAIL
(alasan AS protes: kartu 1-3% + EDC Rp3-5 jt vs stiker; semester I lewat kartu = Rp6-18 T) -> CTA (QRIS/cash + follow).
Warna overlay tegas: merah QRIS, emas, hijau, biru.

  python3 render/scenes/gen_qrs_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/qrs_words.json"))
src = open("render/scenes_qrs.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(Q\d\d)", ([\d.]+)\)', src)]
T0 = dict(TL)
CITY = set(re.search(r"CITY = \{([^}]*)\}", src).group(1).replace('"', "").replace(" ", "").split(","))

CUES = [
    (4, "**800 kali** setiap detik,"),
    (4, "orang Indonesia scan **QRIS**,"),
    (4, "dan sistem pembayaran buatan"),
    (4, "**Bank Indonesia** ini sempat"),
    (3, "bikin **Amerika protes**."),
    (4, "Kalau dihitung dari data"),
    (4, "**semester pertama** tahun ini,"),
    (4, "ada sekitar **Rp3,3 triliun**"),
    (5, "yang lewat QRIS **setiap hari**."),
    (5, "Penggunanya hampir **72 juta** orang,"),
    (5, "dan **merchantnya** sudah **51 juta**,"),
    (4, "hampir sebanyak penggunanya sendiri."),
    (4, "Tapi yang bikin **penasaran**,"),
    (4, "rata-rata sekali transaksi QRIS"),
    (4, "cuma sekitar **48 ribu**,"),
    (3, "dan sejak **Oktober**,"),
    (5, "semua transaksi sampai **100 ribu**"),
    (2, "potongannya **0%**."),
    (4, "Jadi kalau kebanyakan **gratis**,"),
    (3, "**bisnisnya dari mana?**"),
    (3, "Potongan atau **MDR**"),
    (4, "baru berlaku di transaksi"),
    (3, "yang **lebih besar**,"),
    (3, "**0,3 sampai 0,7%**,"),
    (5, "dan dibagi ke **bank penerbit**,"),
    (2, "**bank penerima**,"),
    (2, "**lembaga switching**,"),
    (2, "sampai **asosiasi**."),
    (3, "**Bank Indonesia** sendiri"),
    (4, "nggak ambil **sepeser pun**."),
    (4, "Uang yang **lebih besar**"),
    (4, "justru datang **dari belakang**,"),
    (4, "dari **saldo** yang **mengendap**"),
    (5, "di **dompet digital** dan **rekening**,"),
    (3, "sampai **data transaksi**"),
    (4, "yang bisa dipakai untuk"),
    (2, "menawarkan **pinjaman**."),
    (2, "Dalam bisnis,"),
    (4, "ini namanya **loss leader**,"),
    (3, "layanan dibuat **murah**"),
    (3, "supaya orang masuk"),
    (2, "ke **ekosistemnya**."),
    (3, "Dan ini alasan"),
    (3, "**Amerika** sempat **protes**."),
    (4, "Pembayaran lewat **jaringan kartu**"),
    (3, "bisa kena biaya"),
    (3, "**1 sampai 3%**,"),
    (3, "ditambah **mesin EDC**"),
    (4, "**3 sampai 5 juta**,"),
    (3, "sementara pedagang **QRIS**"),
    (3, "cukup **tempel stiker**."),
    (4, "Kalau transaksi semester pertama"),
    (3, "tadi lewat **kartu**,"),
    (6, "biayanya bisa **6 sampai 18 triliun**"),
    (3, "dalam **6 bulan**."),
    (4, "Kamu sendiri lebih sering"),
    (5, "bayar pakai **QRIS** atau **cash**?"),
    (3, "Tulis di komentar."),
    (4, "Terus **follow** akun ini,"),
    (3, "karena video berikutnya"),
    (4, "kita bedah **dompet digital**"),
    (5, "yang bagi-bagi **cashback** tiap hari,"),
    (3, "**uangnya dari mana**."),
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
    SUBS.append([round(max(0, t0), 3), round(end, 3), txt, ""])


def hero(t0, t1, text, sub="", count=None, style="gold", size=104, y=1480):
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y)
    if count:
        d["count"] = count
    return d


S = [
    ("Q01", "**800** scan per detik"),
    ("Q02", "Semua orang **scan QRIS**"),
    ("Q03", "Buatan **Bank Indonesia**"),
    ("Q04", "Sempat bikin **AS protes**"),
    ("Q05", "Data **semester I 2026**"),
    ("Q06", "**Rp3,3 T** lewat tiap hari"),
    ("Q07", "Hampir **72 juta** pengguna"),
    ("Q08", "**51 juta** merchant"),
    ("Q09", "Rata-rata cuma **Rp48 ribu**"),
    ("Q10", "Mulai Oktober: **MDR 0%**"),
    ("Q11", "Gratis? **Bisnisnya dari mana?**"),
    ("Q12", "**MDR** cuma di transaksi besar"),
    ("Q13", "MDR **dibagi 4 pihak**"),
    ("Q14", "**BI** ambil **Rp0**"),
    ("Q15", "Uang besar **dari belakang**"),
    ("Q16", "Data → **tawaran pinjaman**"),
    ("Q17", "Strategi **loss leader**"),
    ("Q18", "Kenapa **Amerika protes**?"),
    ("Q19", "Kartu: biaya **1-3%**"),
    ("Q20", "Mesin **EDC Rp3-5 juta**"),
    ("Q21", "QRIS: cukup **stiker**"),
    ("Q22", "Lewat kartu: **Rp6-18 T**"),
    ("Q23", "**QRIS** atau **cash**?"),
    ("Q24", "Next: **cashback** dompet digital"),
]

HERO = [
    hero(0.1, 2.55, "**800**x / detik", "transaksi QRIS tiap detik • semester I 2026",
         dict(t0=0.1, t1=1.3, frm=0, to=800, fmt="{}"), style="red", size=124),
    hero(14.3, 18.6, "Rp**3,3** T / hari", "Rp600,7 triliun dibagi 181 hari (Jan-Jun 2026)", style="gold", size=116),
    hero(19.4, 20.75, "**72** juta", "pengguna QRIS", dict(t0=19.4, t1=20.0, frm=0, to=72, fmt="{}"), style="blue",
         size=124),
    hero(22.05, 25.4, "**51** juta", "merchant • hampir sebanyak penggunanya", dict(t0=22.05, t1=22.8, frm=0, to=51,
                                                                                   fmt="{}"), style="red", size=124),
    hero(29.1, 30.9, "Rp**48** ribu", "rata-rata per transaksi (Rp600,7 T / 12,55 miliar)", style="green", size=116),
    hero(88.7, 91.1, "Rp**6-18** T", "biaya kartu 1-3% dari Rp600,7 T (6 bulan)", style="red", size=116),
]

COMMENTS = [dict(t=95.2, text="QRIS dong, receh juga bisa", y=1400),
            dict(t=96.0, text="Cash, biar nggak boros", y=1550),
            dict(t=96.8, text="QRIS! dompet ketinggalan aman", y=1700)]

PUNCH = [(0.05, .9), (0.6, .3), (1.2, .3), (1.9, .4), (2.65, .5), (4.45, .6), (7.35, .5), (8.72, 1.1), (10.1, .4),
         (12.0, .5), (13.9, .6), (14.3, .9), (17.3, .5), (18.75, .7), (19.43, .8), (20.85, .5), (22.07, .9),
         (25.5, .5), (27.5, .7), (29.16, .9), (31.4, .5), (32.4, .4), (33.4, .5), (34.77, 1.2), (36.9, .9),
         (37.8, 1.0), (39.3, .4), (40.0, .5), (41.6, .5), (42.55, 1.0), (44.5, .4), (46.09, .5), (46.79, .5),
         (47.57, .5), (48.68, .6), (49.7, .5), (51.05, 1.0), (52.4, .4), (54.38, .6), (55.36, .5), (56.0, .6),
         (59.0, .4), (59.4, .4), (61.65, .9), (62.25, .5), (64.95, 1.2), (66.0, .5), (67.05, .6), (69.1, .6),
         (70.8, .5), (71.85, .7), (72.8, 1.0), (74.4, .6), (76.0, .8), (77.3, 1.0), (78.4, 1.1), (79.5, .5),
         (80.2, .9), (81.0, .4), (83.1, 1.1), (84.5, .5), (85.6, .5), (86.9, .7), (87.78, .8), (88.76, 1.1),
         (89.8, .5), (91.2, .5), (92.86, .9), (93.6, .9), (95.0, .5), (97.4, .8), (98.6, .6)]
FLASH = [(0.05, .2, "w"), (8.72, .18, "r"), (14.3, .16, "w"), (34.77, .2, "w"), (37.8, .2, "r"), (42.55, .16, "r"),
         (51.05, .16, "w"), (61.65, .16, "w"), (64.95, .22, "r"), (72.8, .2, "r"), (77.3, .18, "r"), (78.4, .16, "w"),
         (83.1, .2, "w"), (88.76, .22, "r"), (97.4, .16, "w")]
CHROMA = [(0.05, .3), (8.72, .35), (37.8, .3), (64.95, .35), (72.8, .3), (88.76, .35)]
PALE = [0, 0, "NONE"]

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city" if sid in CITY else "neon"))

cfg = dict(scenes=scenes, hero=HERO, comments=COMMENTS, comment_scene="Q24", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/qrs.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat: tiap animasi berbunyi.
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
# Q01: rentetan scan 800/detik
t = .25
while t < 2.6:
    ev.append([round(t, 2), "scan", .1, .25])
    ev.append([round(t + .2, 2), "pop", .08])
    t += .16
ev += [
    [0.0, "boom", .3], [0.02, "riser", .2, .4], [0.1, "ticks", .2, 1.2], [1.3, "ding", .22],
    # kota: scan di mana-mana
    [2.7, "notif", .2], [3.0, "scan", .16, .3], [3.2, "pop", .14], [3.4, "notif", .18], [3.7, "pop", .14],
    [3.9, "scan", .14, .3], [4.1, "notif", .16], [2.7, "car", .1, 1.6], [3.3, "horn", .08],
    # BI
    [4.5, "riser", .22, 1.4], [5.9, "sparkle", .2, .9], [6.7, "ding", .22],
    # AS protes
    [7.35, "pop", .22], [7.5, "pop", .22], [7.9, "clank", .2], [8.3, "glitch", .22, .35], [8.42, "pop", .18],
    [8.54, "pop", .18], [8.7, "stamp", .32], [8.75, "boom", .26], [9.2, "siren", .1, .9],
    # semester I
    [10.1, "pop", .16], [10.2, "pop", .14], [10.3, "pop", .14], [10.4, "pop", .14], [10.6, "whoosh", .2, .5],
    [10.8, "news", .22], [11.6, "paper", .18], [11.9, "tick", .18], [12.06, "tick", .18], [12.22, "tick", .18],
    [12.38, "tick", .18], [12.54, "tick", .18], [12.7, "ding", .22],
    # Rp3,3 T / hari
    [13.9, "impact", .24], [14.0, "sparkle", .18, .8], [14.1, "coins_pour", .16, 4.0], [14.3, "cash", .3],
    [14.35, "riser", .16, .6], [15.3, "cash", .2], [16.4, "cash", .18], [17.3, "pop", .2], [17.4, "ding", .2],
    # 72 juta
    [18.75, "cheer", .22, 1.8], [18.8, "crowd", .16, 2.0], [19.0, "pop", .2], [19.4, "ticks", .18, .7],
    [20.0, "ding", .22],
    # 51 juta merchant
    [20.9, "whoosh", .2, .6]] + [[21.0 + .55 * k, "notif", .2] for k in range(7)] + [
    [22.07, "ticks", .16, .8], [22.8, "ding", .24], [24.0, "motor", .1, 1.4],
    # warung 48 ribu
    [25.6, "pop", .22], [25.65, "glitch", .14, .25], [26.7, "swoosh", .16], [27.3, "scan", .26, .6],
    [27.5, "ding", .28], [27.6, "cash", .24], [27.7, "pop", .18], [29.16, "coin", .22], [29.2, "impact", .16],
    # MDR 0% sejak Oktober
    [31.4, "paper", .22], [31.45, "pop", .2], [32.4, "paper", .2], [32.45, "pop", .18], [33.4, "pop", .2],
    [34.5, "riser", .2, .3], [34.77, "boom", .3], [34.8, "stamp", .26], [34.9, "sparkle", .2, .8],
    # gratis? dari mana
    [36.9, "stamp", .3], [37.0, "pop", .16], [37.8, "glitch", .26, .35], [37.85, "impact", .26],
    [37.9, "coins_pour", .14, 1.2], [38.5, "tick", .14], [38.9, "tick", .14],
    # MDR
    [39.3, "paper", .2], [40.0, "pop", .22], [41.6, "paper", .22], [41.7, "pop", .2], [42.45, "riser", .18, .2],
    [42.55, "stamp", .32], [42.6, "boom", .24], [43.75, "tick", .18],
    # dibagi 4 pihak
    [44.5, "pop", .2], [44.6, "coin", .2], [45.8, "pop", .18], [45.9, "coin", .2], [46.0, "coin", .18],
    [46.5, "pop", .18], [46.6, "coin", .2], [46.7, "coin", .18], [47.3, "pop", .18], [47.4, "coin", .2],
    [47.5, "coin", .18], [48.4, "pop", .18], [48.5, "coin", .2], [48.6, "coin", .18], [49.0, "ding", .2],
    # BI Rp0
    [49.65, "pop", .22], [49.7, "glass", .18, .8], [50.6, "whoosh", .18, .4], [50.95, "clank", .26],
    [51.05, "stamp", .3], [51.1, "coin", .2], [51.4, "swoosh", .18],
    # dari belakang: saldo mengendap
    [52.4, "whoosh", .22, 1.2], [53.4, "glass", .2, .9], [53.6, "glass", .18, .9], [54.38, "impact", .22],
    [55.1, "coins_pour", .3, 2.2], [56.0, "pop", .2], [56.6, "pop", .2], [56.7, "notif", .2], [57.75, "pop", .2],
    [58.0, "ding", .2],
    # data -> pinjaman
    [59.0, "pop", .2], [59.1, "pop", .16], [59.2, "pop", .16], [59.4, "ticks", .2, 1.5], [59.5, "glitch", .12, .3],
    [60.3, "glitch", .12, .3], [61.65, "whoosh", .22, .5], [61.75, "notif", .3], [62.25, "pop", .2],
    [62.3, "cash", .2],
    # loss leader + ekosistem
    [64.8, "riser", .2, .2], [64.95, "stamp", .34], [65.0, "boom", .3], [66.0, "door", .2], [66.2, "glass", .2, 1.0],
    [67.05, "pop", .2], [67.3, "crowd", .12, 3.0], [68.9, "sparkle", .22, 1.0], [69.1, "pop", .2],
    [69.3, "ding", .22],
    # AS protes (berita)
    [70.85, "news", .24], [71.05, "news", .22], [71.85, "pop", .22], [72.6, "glitch", .22, .35],
    [72.8, "stamp", .32], [72.85, "boom", .24],
    # kartu 1-3%
    [73.5, "whoosh", .26, .8], [74.35, "clank", .2], [73.6, "pop", .18], [75.9, "riser", .16, .2],
    [76.0, "glitch", .26, .3], [76.05, "cash", .26], [76.5, "swoosh", .2], [77.3, "stamp", .32],
    [77.35, "impact", .2],
    # EDC
    [78.4, "boom", .28], [78.45, "clank", .3], [78.9, "swoosh", .2], [79.5, "shutter", .26], [79.6, "tick", .18],
    [79.8, "tick", .18], [80.2, "stamp", .3], [80.25, "cash", .2],
    # stiker
    [81.0, "motor", .12, 1.4], [82.3, "whoosh", .28, .8], [83.1, "sticker", .36], [83.15, "impact", .18],
    [83.6, "ding", .26], [83.7, "sparkle", .2, .8],
    # Rp6-18 T
    [84.5, "riser", .2, 1.1], [85.2, "pop", .2], [85.3, "pop", .18], [85.6, "cash", .24], [86.2, "whoosh", .24, .7],
    [86.9, "clank", .22], [87.78, "glitch", .2, .3], [87.8, "riser", .18, .4], [88.2, "pop", .2], [88.76, "boom", .3],
    [88.8, "riser", .2, .4], [89.15, "pop", .22], [89.8, "pop", .2], [90.2, "ding", .22],
    # QRIS / cash
    [91.2, "pop", .22], [91.35, "pop", .22], [91.6, "sparkle", .18, .6], [92.86, "clank", .26], [92.9, "scan", .2, .4],
    [93.6, "clank", .26], [93.65, "cash", .24], [94.2, "notif", .2],
    # follow + teaser cashback
    [95.2, "notif", .26], [96.0, "notif", .26], [96.8, "notif", .26], [95.4, "whoosh", .2, 1.2], [97.4, "riser", .2, .8],
    [98.2, "impact", .2], [98.6, "coins_pour", .3, 2.6], [99.31, "cash", .26], [99.6, "sparkle", .22, 1.0],
    [100.6, "ding", .22], [101.3, "whoosh", .18, .9],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/qrs_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX")
