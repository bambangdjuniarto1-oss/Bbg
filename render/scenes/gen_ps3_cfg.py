"""buat render/scenes/ps3.json + render/scenes/ps3_sfx.json — "Persib: hadiah juara = gaji sebulan" (PS3).
Rumus 3K: KAIL (juara 3x beruntun, hadiah ±Rp11 M; pakar SBM ITB: gaji ±Rp10 M/bulan -> cukup 1 bulan) -> POS
(1 gaji: >1 M & >800 jt, x12 = 120 M; 2 stadion GBLA 30 th + ganti rumput; 3 laga kandang 1.200-3.000 personel;
4 perjalanan liga + Thailand/Singapura/Malaysia) -> KEJUTAN (denda AFC hampir 1 M; total ±160 M semusim =
4,7 M per laga) -> PELAJARAN (hadiah = tambahan, bukan pondasi; catat per pos; template di bio) -> CTA (CEO sehari).

  python3 render/scenes/gen_ps3_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/ps3_words.json"))
src = open("render/scenes_ps3.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(P\d\d)", ([\d.]+)\)', src)]
CITY = set(re.search(r"CITY = \{([^}]*)\}", src, re.S).group(1).replace('"', "").replace(" ", "").replace("\n", "")
           .split(","))

CUES = [
    "**Persib juara Liga 3 kali beruntun,**",
    "dan hadiah juaranya sekitar **11 miliar.**",
    "Kedengarannya **besar,**",
    "tapi menurut **pakar ekonomi**",
    "dari **SBM ITB,**",
    "**gaji pemain** dan **pelatih** Persib",
    "sekitar **10 miliar sebulan.**",
    "Artinya, **hadiah juara Liga**",
    "cuma cukup buat **bayar gaji 1 bulan.**",
    "**Pos paling besar,** jelas, **gaji.**",
    "Ada pemain yang **dikabarkan**",
    "digaji **1 miliar lebih** per bulan,",
    "dan pelatihnya di atas **800 juta.**",
    "Kalau **10 miliar,**",
    "dikali **12 bulan,**",
    "setahun habis sekitar **120 miliar**",
    "cuma buat **gaji.**",
    "**Pos kedua** adalah **stadion.**",
    "Sejak **2024,** Persib mengelola **GBLA**",
    "untuk **30 tahun,**",
    "dan **biaya pemeliharaannya**",
    "jadi **tanggungan Persib**",
    "termasuk rencana **ganti rumput total.**",
    "**Pos ketiga** adalah **laga kandang,**",
    "yang pengamanannya bisa melibatkan",
    "**1.200 sampai 3.000 personel.**",
    "**Pos keempat** adalah **perjalanan,**",
    "mulai dari **tandang di liga**",
    "sampai ke **Thailand, Singapura,** dan **Malaysia.**",
    "Yang **jarang dibahas,**",
    "musim lalu Persib juga kena",
    "**denda AFC hampir 1 miliar**",
    "gara-gara ulah **oknum suporter.**",
    "Kalau di total,",
    "berbagai sumber memperkirakan",
    "anggaran Persib sekitar **160 miliar semusim,**",
    "atau **4,7 miliar** setiap pertandingan.",
    "**Pelajarannya,**",
    "buat kamu yang **punya usaha,**",
    "**hadiah** dan **bonus** itu **tambahan,**",
    "**bukan pondasi.**",
    "Yang bikin bisnis **bertahan** itu",
    "**pemasukan rutin**",
    "dan **pengeluaran** yang **tercatat jelas per pos.**",
    "**Template Finance Business Tracker-nya**",
    "ada di **link bio.**",
    "Kalau kamu jadi **CEO Persib sehari**",
    "dan dapat tambahan **10 miliar,**",
    "mau dipakai **buat apa?**",
    "**Pemain bintang, stadion,** atau **akademi?**",
    "**Tulis di komen.**",
    "**Follow** biar nggak ketinggalan, fren.",
]
CUES = [(len(re.sub(r"\*\*", "", c).split()), c) for c in CUES]


def norm(x):
    return re.sub(r"[^0-9a-z]", "", x.lower())


assert sum(c[0] for c in CUES) == len(WORDS), (sum(c[0] for c in CUES), len(WORDS))
SUBY = [(14.1, 17.85, 1420)]   # (t0, t1, y) posisi subtitle khusus (P05: hindari petak bulan)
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


def hero(t0, t1, text, sub="", count=None, style="gold", size=104, y=1600):
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y, stroke=True)
    if count:
        d["count"] = count
    return d


S = [
    ("P01", "Juara **3x beruntun**"),
    ("P02", "Hadiah juara **±Rp11 miliar**"),
    ("P03", "Kata **pakar SBM ITB**"),
    ("P04", "Gaji **±Rp10 M / bulan**"),
    ("P05", "Hadiah = **gaji 1 bulan**"),
    ("P06", "Pos 1: **GAJI**"),
    ("P07", "Pemain **>Rp1 M**, pelatih **>Rp800 jt**"),
    ("P08", "10 M x 12 = **Rp120 M**"),
    ("P09", "Pos 2: **STADION**"),
    ("P10", "Kelola GBLA **30 tahun**"),
    ("P11", "Pemeliharaan **tanggungan Persib**"),
    ("P12", "Pos 3: **laga kandang**"),
    ("P13", "Pos 4: **perjalanan**"),
    ("P14", "Denda AFC **hampir Rp1 M**"),
    ("P15", "Total **±Rp160 M** semusim"),
    ("P16", "**Rp4,7 M** tiap laga"),
    ("P17", "Hadiah = **tambahan**, bukan pondasi"),
    ("P18", "Catat **per pos**"),
    ("P19", "Template • **link di bio**"),
    ("P20", "CEO sehari: **+Rp10 M**"),
    ("P21", "Mau dipakai **buat apa?**"),
    ("P22", "**Tulis di komen**"),
    ("P23", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(4.88, 6.3, "Rp**11.000.000.000**", "hadiah juara Liga 1 · perkiraan", size=92, style="gold",
         count=dict(t0=4.88, t1=5.7, frm=0, to=11000000000, fmt="{}")),
    hero(12.31, 14.0, "Rp**10 M** / bulan", "gaji pemain + pelatih · perkiraan pakar", size=104, style="red"),
    hero(30.2, 32.9, "Rp**120.000.000.000**", "Rp10 M x 12 bulan · cuma gaji", size=88, style="red",
         count=dict(t0=30.2, t1=31.2, frm=10000000000, to=120000000000, fmt="{}")),
    hero(48.68, 49.9, "**3.000** personel", "pengamanan 1 laga kandang", size=104, style="gold",
         count=dict(t0=48.68, t1=49.3, frm=1200, to=3000, fmt="{}")),
    hero(58.38, 61.2, "DENDA **±Rp1 M**", "AFC Champions League Two · ulah oknum", size=104, style="red"),
    hero(64.65, 66.8, "Rp**160.000.000.000**", "perkiraan anggaran semusim", size=88, style="gold",
         count=dict(t0=64.65, t1=65.6, frm=11000000000, to=160000000000, fmt="{}")),
    hero(67.27, 69.8, "Rp**4,7 M** / laga", "Rp160 M : 34 laga", size=108, style="gold"),
]


def card(t0, t1, kicker, title, body="", src_="", accent="#1F5BB8", y=1450, ts=42):
    return dict(t0=t0, t1=t1, kicker=kicker, title=title, body=body, src=src_, accent=accent, y=y, title_size=ts)


CARDS = [
    card(6.5, 10.0, "Hadiah juara Liga 1 2025/26", "Hadiah juara sekitar Rp10,5 miliar",
         "Dana hadiah disebut masih menunggu cair dari sponsor.", "Sumber: Viva.co.id (2026)", "#1F5BB8"),
    card(10.1, 12.2, "Pakar ekonomi · SBM ITB", "Gaji pemain & pelatih Persib ±Rp10 M per bulan",
         "Dosen SBM ITB Dzikri Firmansyah Hakam (perkiraan).", "Sumber: Metro TV (2026)", "#1F5BB8"),
    card(35.5, 38.0, "Stadion GBLA · Bandung", "Persib ambil alih pengelolaan GBLA sejak Juli 2024",
         "Biaya pemeliharaan stadion jadi tanggungan klub.", "Sumber: detikJabar (2024)", "#2E7D4F"),
    card(41.0, 43.8, "Renovasi rumput GBLA", "Ganti rumput total + lapisan pasir 30 cm",
         "Pengerjaan diperkirakan 2,5-4 bulan.", "Sumber: RRI, Bola.com (2026)", "#2E7D4F"),
    card(45.2, 47.3, "Pengamanan laga kandang", "1.240 polisi (vs PSIM) · 3.000 personel (vs Persija)",
         "Jumlah personel tergantung tingkat risiko laga.", "Sumber: RRI, Metro TV (2026)", "#B7791F"),
    card(56.8, 58.3, "AFC Champions League Two", "Total denda AFC hampir Rp1 miliar",
         "Akibat flare & pelanggaran oknum suporter.", "Sumber: Viva.co.id (2025)", "#B8322A"),
    card(61.5, 64.5, "Hitung-hitungan anggaran", "Anggaran ±Rp160 M per musim",
         "Dibagi 34 laga ≈ Rp4,7 M per pertandingan.", "Sumber: Kaidah.id, berbagai sumber", "#1F5BB8"),
]

COMMENTS = [dict(t=90.0, text="Akademi! investasi jangka panjang", y=1420, cps=40),
            dict(t=90.22, text="Stadion dulu, rumputnya biar mulus", y=1570, cps=40),
            dict(t=90.44, text="Pemain bintang, biar juara 4x", y=1720, cps=40)]

KEYS = sorted({float(x) for x in re.findall(r"stamp_in\([^\n]*?fr\(sid, ([\d.]+)\)", src)})
ANCH = [.55, 1.34, 4.88, 8.86, 12.31, 16.94, 17.92, 22.0, 25.3, 30.2, 33.4, 35.68, 38.16, 42.62, 47.42, 48.68,
        53.0, 56.8, 58.38, 64.65, 67.3, 71.2, 74.35, 79.24, 82.03, 85.12, 90.19]
BIG = {t for t in KEYS if any(abs(t - a) < .12 for a in ANCH)}
PUNCH = [(t, 1.3 if t in BIG else .9) for t in KEYS]
for t in (17.92, 33.4, 56.8):
    PUNCH.append((t + .2, 1.5))
RED = {t for t in KEYS if any(abs(t - a) < .12 for a in (12.31, 16.94, 30.2, 56.8, 57.68, 58.38, 64.65))}
FLASH = [(t, .22 if t in BIG else .15, "r" if t in RED else "w") for t in KEYS if t in BIG or t in RED]
CHROMA = [(16.94, .3), (30.2, .3), (56.8, .35), (58.38, .3), (64.65, .3)]
PALE = [0, 0, "NONE"]

SHIFT = {"P03": 220, "P04": 230, "P05": 230, "P06": 150, "P07": 150, "P08": 240, "P13": 210, "P15": 225,
         "P16": 160, "P17": 230, "P19": 140, "P20": 230, "P21": 150, "P22": 140}

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city" if sid in CITY else "neon"))
    if sid in SHIFT:
        scenes[-1]["shift_y"] = SHIFT[sid]
scenes[-1]["cta"] = .3

cfg = dict(scenes=scenes, hero=HERO, cards=CARDS, comments=COMMENTS, comment_scene="P22", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/ps3.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat: tiap pelat/animasi berbunyi + suasana.
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
for fn, tt_ in re.findall(r"(pop_in|stamp_in|slam|drop|grow)\([^\n]*?fr\(sid, ([\d.]+)", src):
    t = float(tt_)
    if fn == "pop_in":
        ev.append([t, "pop", .16])
    elif fn == "stamp_in":
        ev.append([t, "stamp", .28])
    elif fn == "slam":
        ev += [[t + .2, "impact", .32], [t + .22, "bass_drop", .2, .8]]
    elif fn == "grow":
        ev.append([t, "coins_pour", .14, .8])
    else:
        ev.append([t + .25, "clank", .14])
for c in CARDS:
    ev += [[c["t0"], "paper", .2], [c["t0"] + .05, "whoosh", .12, .35]]
for sid, t in TL:   # suasana stadion: sorak penonton di adegan arena
    if sid in ("P02", "P11", "P14"):
        nxt = dict(TL).get(f"P{int(sid[1:]) + 1:02d}", 92.4)
        ev.append([t + .05, "crowd", .1, nxt - t - .1])
ev += [
    # P01 menyelam ke GBLA: sorak, kembang api, trofi
    [0.0, "boom", .3], [0.0, "whoosh", .24, 1.3], [0.1, "crowd", .08, 2.8], [0.55, "cheer", .12, 1.4],
    [1.34, "boom", .22], [1.6, "sparkle", .16, 1.0], [2.2, "boom", .16],
    # P02 hadiah: uang
    [3.08, "cheer", .14, 1.6], [3.5, "coins_pour", .16, 1.2], [4.88, "cash", .24], [5.0, "sparkle", .16, .8],
    # P03 pakar: tanda tanya
    [6.6, "tick", .14], [6.9, "pop", .16], [8.18, "type", .1, .8], [8.86, "ding", .18],
    # P04 jersey & tumpukan uang
    [10.2, "flutter", .16, 1.0], [11.02, "clank", .14], [12.31, "cash", .24], [12.4, "coins_pour", .16, 1.0],
    # P05 batang & kalender: cuma 1 bulan
    [14.86, "riser", .12, .6], [15.2, "ticks", .14, .6], [16.7, "ticks", .14, .4], [16.94, "glitch", .18, .35],
    [17.2, "ding", .2],
    # P06 POS 1 slam
    [17.6, "riser", .16, .4], [19.67, "flutter", .18, 1.0], [19.7, "cash", .2],
    # P07 pemain vs pelatih
    [21.9, "coins_pour", .14, .9], [22.0, "cash", .2], [25.2, "coins_pour", .14, .9], [25.3, "cash", .2],
    # P08 12 bulan x tumpukan
    [26.4, "ticks", .16, 2.0], [27.78, "pop", .14], [29.26, "riser", .14, .9], [30.2, "boom", .26],
    [30.3, "coins_pour", .2, 1.5],
    # P09 POS 2 stadion: pin jatuh
    [33.05, "whoosh", .2, 1.0], [34.5, "crowd", .06, 1.0],
    # P10 30 tahun kalender
    [35.68, "ding", .18], [37.9, "ticks", .16, .8], [38.6, "ding", .2],
    # P11 rumput
    [39.3, "glitch", .12, .25], [40.6, "flutter", .14, 1.2], [41.6, "pour", .14, 1.2], [42.62, "ding", .2],
    # P12 personel berbaris
    [44.0, "crowd", .06, 5.5], [47.42, "ticks", .18, .5], [48.68, "ticks", .2, .7], [48.7, "boom", .2],
    # P13 peta perjalanan: pesawat
    [50.2, "whoosh_low", .22, 2.2], [52.3, "whoosh", .16, 1.4], [53.0, "ping", .16], [53.28, "ping", .16], [53.82, "ping", .16],
    # P14 denda AFC: amplop, flare
    [54.4, "sizzle", .12, 2.4], [55.6, "heartbeat", .18, 1.2], [56.8, "boom", .26], [58.38, "glitch", .2, .35],
    [58.4, "flutter", .2, 1.2],
    # P15 tumpukan anggaran
    [61.9, "coins_pour", .16, 1.4], [63.1, "ding", .16], [64.65, "boom", .24], [64.7, "cash", .24],
    # P16 34 laga
    [67.0, "ticks", .18, .9], [67.3, "cash", .22], [68.0, "sparkle", .14, .8],
    # P17 rumah & pondasi
    [70.0, "clank", .16], [71.2, "clank", .18], [72.4, "pop", .14], [74.35, "bass_drop", .22, 1.0],
    # P18 pasar UMKM: koin & kasir
    [75.2, "crowd", .06, 4.8], [76.0, "coins_pour", .14, 1.0], [77.4, "cash", .18], [79.24, "ding", .2],
    # P19 template
    [80.2, "notif", .22], [80.6, "sparkle", .18, .9], [82.03, "ding", .2],
    # P20 CEO sehari
    [83.24, "riser", .14, 1.0], [85.12, "cash", .24], [85.2, "coins_pour", .18, 1.0],
    # P21 pilihan
    [87.6, "pop", .18], [88.61, "pop", .18], [89.33, "pop", .18],
    # P22 komen
    [90.0, "notif", .22], [90.22, "notif", .22], [90.44, "notif", .22],
    # P23 tarik mundur kota + kembang api
    [90.8, "whoosh", .24, 1.2], [90.9, "riser", .14, 1.0], [91.0, "crowd", .06, 1.3], [91.3, "boom", .22],
    [91.4, "sparkle", .18, .8], [91.9, "boom", .18],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/ps3_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX,", len(KEYS), "stamp")
