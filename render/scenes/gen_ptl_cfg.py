"""buat render/scenes/ptl.json + render/scenes/ptl_sfx.json — "Pertalite Rp10.000, harga aslinya Rp18.000" (PTL).
Rumus 3K: KAIL (Rp10.000 vs harga asli ±Rp18.000; selisih ditalangi Pertamina, ditagih ke negara) -> KEJUTAN
(Rp71 T -> Rp253 T -> proyeksi Rp323 T; minyak & rupiah meleset dari asumsi; US$1 = defisit +Rp8,5 T) ->
PELAJARAN (wacana naik 2027 belum diputuskan; skenario A vs B; hitung ongkos usaha) -> CTA (A atau B di komen; follow).

  python3 render/scenes/gen_ptl_cfg.py [WORDS.json]
"""
import json
import random
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/ptl_words.json"))
src = open("render/scenes_ptl.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(S\d\d)", ([\d.]+)\)', src)]
END = float(re.search(r"END_T = ([\d.]+)", src).group(1))

CUES = [
    "Kamu isi **Pertalite Rp10.000** seliter,",
    "padahal **harga aslinya** sudah sekitar **Rp18.000.**",
    "**Selisih Rp8.000** itu **ditalangi dulu** oleh **Pertamina,**",
    "lalu **ditagih ke negara.**",
    "Di akhir tahun lalu, tagihan yang **belum dibayar**",
    "masih **Rp71 triliun.**",
    "Awal November kemarin, angkanya sudah **Rp253 triliun**",
    "dan diperkirakan **tembus Rp323 triliun**",
    "di **akhir Desember.**",
    "Penyebabnya, **harga minyak dunia** dan **rupiah**",
    "sama-sama **meleset** dari **asumsi APBN** tahun depan.",
    "Setiap harga minyak **naik 1 dolar** saja,",
    "**defisit** bisa bertambah sekitar **Rp8,5 triliun.**",
    "Makanya **wacana kenaikan Pertalite** tahun depan mulai dibahas,",
    "walaupun sampai sekarang **belum ada keputusan.**",
    "Skenario yang beredar **ada 2.**",
    "**Skenario A** langsung naik **Rp4.000** jadi **Rp14.000,**",
    "jadi **kagetnya cukup sekali** tapi **pukulannya berat.**",
    "**Skenario B** naik **bertahap Rp1.000-2.000,**",
    "jadi **lebih ringan** di awal",
    "tapi **harga barang** bisa ikut naik **berkali-kali.**",
    "Buat kamu yang **punya usaha,**",
    "apa pun skenarionya, **hitung dari sekarang**",
    "berapa tambahan **ongkos kirim** dan **bahan bakumu** dalam **sebulan.**",
    "Kalau memang **harus naik,**",
    "kamu pilih **langsung sekali jalan**",
    "atau **bertahap tapi berkali-kali,**",
    "**tulis A atau B** di komen",
    "sekalian **alasannya.**",
    "**Follow** biar nggak ketinggalan, fren.",
]
CUES = [(len(re.sub(r"\*\*", "", c).split()), c) for c in CUES]


def norm(x):
    return re.sub(r"[^0-9a-z]", "", x.lower())


assert sum(c[0] for c in CUES) == len(WORDS), (sum(c[0] for c in CUES), len(WORDS))
SUB_Y = 1700
SUBY = [(74.4, 99.0, 1735)]                         # S20-S21: kartu komentar di tengah-bawah
SUBS = []
i = 0
for k, (nw, txt) in enumerate(CUES):
    ws = WORDS[i:i + nw]
    plain = re.sub(r"\*\*", "", txt)
    assert norm("".join(w[2] for w in ws)) == norm(plain), ([w[2] for w in ws], plain)
    i += nw
    t0 = ws[0][0] - .06
    end = ws[-1][1] + .4
    if k + 1 < len(CUES):
        nxt = WORDS[i][0] - .06
        end = nxt if nxt - ws[-1][1] < .7 else ws[-1][1] + .45
    row = [round(max(0, t0), 3), round(end, 3), txt, ""]
    for a, b, y in SUBY:
        if a <= ws[0][0] < b:
            row.append(y)
    SUBS.append(row)


def hero(t0, t1, text, sub="", count=None, style="gold", size=110, y=1300):
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y, stroke=True)
    if count:
        d["count"] = count
    return d


S = [
    ("S01", "Pertalite **Rp10.000** seliter"),
    ("S02", "Harga aslinya **±Rp18.000**"),
    ("S03", "Selisihnya **ditalangi Pertamina**"),
    ("S04", "Lalu **ditagih ke negara**"),
    ("S05", "Belum dibayar: **Rp71 T**"),
    ("S06", "6 Nov 2026: **Rp253 T**"),
    ("S07", "Akhir 2026: **Rp323 T?**"),
    ("S08", "Harga minyak **naik**"),
    ("S09", "Rupiah **melemah**"),
    ("S10", "+US$1 = defisit **+Rp8,5 T**"),
    ("S11", "Wacana **naik 2027**"),
    ("S12", "**Belum ada** keputusan"),
    ("S13", "Ada **2 skenario**"),
    ("S14", "A: **langsung Rp14.000**"),
    ("S15", "B: **naik bertahap**"),
    ("S16", "Harga barang **naik berkali-kali**"),
    ("S17", "Punya **usaha?**"),
    ("S18", "**Hitung** dari sekarang"),
    ("S19", "Kamu pilih **A atau B?**"),
    ("S20", "Tulis **A atau B** di komen"),
    ("S21", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(1.62, 2.66, "**Rp10.000**", "Pertalite per liter", count=dict(t0=1.62, t1=2.3, frm=0, to=10000, fmt="Rp{}")),
    hero(13.95, 15.1, "**Rp71 T**", "tagihan belum dibayar · akhir 2025",
         count=dict(t0=13.95, t1=14.6, frm=0, to=71, fmt="Rp{} T")),
    hero(19.15, 21.0, "**Rp253 T**", "per 6 November 2026", count=dict(t0=19.15, t1=19.9, frm=71, to=253, fmt="Rp{} T")),
    hero(23.6, 26.0, "**Rp323 T**", "proyeksi akhir Desember 2026", style="red",
         count=dict(t0=23.6, t1=24.4, frm=253, to=323, fmt="Rp{} T")),
    hero(35.6, 36.7, "**+Rp8,5 T**", "tambahan defisit tiap harga minyak naik US$1", style="red"),
    hero(48.35, 50.6, "**Rp14.000**", "skenario A: langsung naik Rp4.000", style="red",
         count=dict(t0=48.35, t1=48.95, frm=10000, to=14000, fmt="Rp{}")),
    hero(54.3, 56.9, "**+Rp1.000-2.000**", "skenario B: naik bertahap", style="blue", size=96),
]
CARDS = []
COMMENTS = [dict(t=75.0, text="A aja, sekali sakit langsung beres", y=1180, cps=40),
            dict(t=75.6, text="B, biar usaha kecil masih bisa napas", y=1330, cps=40),
            dict(t=76.2, text="B, asal harga di pasar nggak ikut lari", y=1480, cps=40)]

KEYS = sorted({float(x) for x in re.findall(r"plate\([^\n]*?sid, ([\d.]+)", src)} |
              {float(x) for x in re.findall(r"stamp_in\([^\n]*?fr\(sid, ([\d.]+)\)", src)})
ANCH = [.62, 4.45, 5.8, 9.85, 12.3, 15.5, 21.5, 27.1, 28.85, 32.5, 37.2, 41.8, 43.9, 46.0, 51.6, 57.3, 60.3, 69.0,
        74.75]
BIG = {t for t in KEYS if any(abs(t - a) < .12 for a in ANCH)}
PUNCH = [(t, 1.3 if t in BIG else .9) for t in KEYS]
for t in (14.3, 19.6, 24.0, 35.63, 47.98, 50.1):
    PUNCH.append((t, 1.6))
RED = {t for t in KEYS if any(abs(t - a) < .12 for a in (4.45, 5.8, 9.85, 21.5, 28.85, 37.2, 46.0, 57.3))}
FLASH = [(t, .2 if t in BIG else .14, "r" if t in RED else "w") for t in KEYS if t in BIG]
FLASH += [(24.0, .22, "r"), (50.1, .25, "w")]
CHROMA = [(5.1, .2), (24.0, .3), (28.83, .3), (35.63, .25), (47.98, .3), (50.1, .3)]
PALE = [0, 0, "NONE"]

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city"))
scenes[-1]["cta"] = .3

cfg = dict(scenes=scenes, hero=HERO, cards=CARDS, comments=COMMENTS, comment_scene="S20", bisubs=SUBS, sub_y=SUB_Y,
           sub_style=dict(en_size=58, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/ptl.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX: padat & tegas (tiap gerak berbunyi + suasana)
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
for fn, tt_ in re.findall(r"(pop_in|stamp_in|slam|wplate|plate|dust_ring)\([^\n]*?(?:fr\(sid, |sid, )([\d.]+)", src):
    t = float(tt_)
    if fn == "pop_in":
        ev.append([t, "pop", .14])
    elif fn in ("stamp_in", "plate", "wplate"):
        ev.append([t, "stamp", .22])
    elif fn == "slam":
        ev += [[t + .2, "impact", .3], [t + .22, "bass_drop", .2, .8]]
    elif fn == "dust_ring":
        ev.append([t, "whoosh_low", .14, .5])
ev += [
    # S01 SPBU: dentum pembuka, angka pompa berputar, suasana jalan
    [0.0, "boom", .3], [0.0, "riser", .12, .6], [0.0, "crowd", .05, 2.7], [.9, "ticks", .14, 1.5], [1.64, "ding", .24],
    [2.2, "horn", .06, .3],
    # S02 dua batang harga
    [2.9, "riser", .12, .6], [3.5, "clank", .16], [4.2, "riser", .16, .9], [5.1, "impact", .26],
    [5.12, "bass_drop", .18, .8],
    # S03 selisih ditalangi: uang beterbangan dari menara
    [5.7, "glitch", .12, .3], [7.0, "whoosh", .2, 1.0], [7.4, "flutter", .2, 2.0], [7.5, "paper", .14, 1.6],
    [8.84, "ding", .2],
    # S04 tagihan terbang ke gedung Kemenkeu
    [9.75, "whoosh", .26, 1.1], [10.9, "stamp", .32], [10.95, "impact", .22], [10.34, "paper", .12, .6],
    # S05-S07 tumpukan tagihan
    [13.0, "riser", .14, 1.3], [13.95, "ticks", .18, .6], [14.3, "impact", .28], [14.35, "bass_drop", .2, .8],
    [17.0, "riser", .16, 2.6], [19.15, "ticks", .2, .75], [19.6, "boom", .3], [19.65, "bass_drop", .22, .8],
    [22.0, "riser", .18, 2.0], [23.6, "ticks", .2, .8], [24.0, "boom", .32], [24.05, "glitch", .16, .35],
    [24.6, "impact", .2],
    # S08 tanker: klakson kapal, panah naik
    [26.14, "horn", .14, 1.0], [27.2, "whoosh", .22, .7], [27.9, "impact", .22],
    # S09 LED meleset
    [28.2, "tick", .1], [28.83, "glitch", .2, .45], [29.82, "impact", .18], [30.4, "notif", .14],
    # S10 lapangan minyak: pompa angguk berderit, tong +US$1, defisit
    [31.6, "clank", .07], [32.0, "clank", .2], [32.31, "ding", .2], [32.9, "clank", .07], [33.42, "riser", .14, 2.0],
    [34.2, "clank", .07], [35.63, "boom", .3], [35.65, "bass_drop", .22, .8],
    # S11-S12 wacana naik: tanda tanya, antrean motor
    [37.0, "ticks", .08, 3.8], [38.0, "horn", .08, .4], [38.5, "glitch", .22, .4], [39.4, "horn", .08, .4],
    [40.2, "horn", .07, .3], [41.1, "crowd", .08, 2.6], [42.14, "impact", .18], [42.6, "horn", .07, .4],
    # S13 dua papan
    [43.74, "riser", .14, .6],
    # S14 skenario A: harga menghantam 14000 + palu
    [47.3, "whoosh", .14, .4], [47.98, "impact", .3], [47.98, "glitch", .14, .3], [48.35, "ticks", .18, .6],
    [49.0, "whoosh", .24, .9], [50.1, "boom", .36], [50.12, "impact", .32], [50.2, "bass_drop", .26, .9],
    # S15 skenario B: anak tangga naik
    [51.4, "glitch", .12, .3], [53.3, "pop", .18], [53.35, "ding", .14], [54.0, "tick", .16], [54.6, "pop", .18],
    [54.65, "ding", .16], [55.2, "tick", .16], [55.9, "pop", .18], [55.95, "ding", .18],
    # S16 label harga naik berkali-kali
    [57.65, "stamp", .2], [58.6, "stamp", .22], [58.7, "riser", .1, .6],
    # S17 kurir berangkat
    [59.9, "crowd", .06, 3.0], [60.6, "horn", .1, .4], [60.7, "whoosh", .14, 1.8],
    # S18 kartu hitung
    [63.2, "paper", .2, .8], [63.25, "whoosh", .14, .4], [67.4, "ding", .22],
    # S19 pilih A atau B
    [70.4, "impact", .2], [72.05, "impact", .2], [73.0, "riser", .1, 1.2],
    # S20 kartu komentar mengetik
    [75.0, "notif", .2], [75.05, "ticks", .1, 2.5], [75.6, "notif", .18], [76.2, "notif", .18],
    # S21 follow
    [77.8, "whoosh", .22, 1.0], [77.85, "riser", .12, 1.0], [78.1, "sparkle", .18, 1.0], [78.6, "boom", .2],
]
rn = random.Random(5)
for t0, t1, n_ in ((37.0, 40.8, 14),):                                                  # motor antre bermunculan
    for k in range(n_):
        ev.append([round(t0 + (t1 - t0) * k / n_ + rn.uniform(0, .08), 3), "pop", .06])
for t0, t1, n_ in ((7.4, 9.4, 10),):                                                    # lembar uang
    for k in range(n_):
        ev.append([round(t0 + (t1 - t0) * k / n_ + rn.uniform(0, .08), 3), "tick", .07])
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/ptl_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX,", len(KEYS), "stamp")
