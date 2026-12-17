"""buat render/scenes/jbt.json + render/scenes/jbt_sfx.json — "Paket BBQ malam tahun baru" (JBT).
Rumus 3K: KAIL (modal 1,2 juta -> untung 450 rb; salah harga -> boncos) -> KONTEKS (bakar-bakaran di rumah, jagung
Tasik 1 ton sehari, sosis/bakso/frozen food) -> HITUNGAN (paket 4-5 orang; HPP Rp120 rb; jual Rp165 rb -> untung
Rp45 rb; 10 paket = Rp450 rb) -> KEJUTAN (jagung naik hampir 2x; ikut-ikutan Rp140 rb + 2 tak laku -> omzet
Rp1,12 jt < modal; belum bensin) -> PELAJARAN (pre-order; harga dari HPP) -> CTA (ketik 1/2/3; follow).

  python3 render/scenes/gen_jbt_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/jbt_words.json"))
src = open("render/scenes_jbt.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(J\d\d)", ([\d.]+)\)', src)]
CITY = set(re.search(r"CITY = \{([^}]*)\}", src, re.S).group(1).replace('"', "").replace(" ", "").replace("\n", "")
           .split(","))

CUES = [
    "**Modal 1,2 juta,**",
    "malam tahun baru bisa **untung 450 ribu.**",
    "Tapi **salah pasang harga** sedikit aja,",
    "kamu malah **boncos.**",
    "Buat kamu yang pengin cari **cuan tambahan,**",
    "**simak hitungannya.**",
    "Sekarang banyak **keluarga** milih",
    "**bakar-bakaran** di rumah",
    "daripada **kejebak macet.**",
    "Ada **pedagang jagung** di **Tasik**",
    "yang laku **1 ton** dalam **sehari**",
    "dan selain jagung,",
    "yang **paling dicari** itu",
    "**sosis, bakso,** sama **frozen food.**",
    "**1 paket** buat **4-5 orang**",
    "isinya **6 jagung, sosis,**",
    "**bakso, 2 kg arang,**",
    "**bumbu olesan,**",
    "plus **tusuk** dan **kemasan.**",
    "Pakai harga **jelang tahun baru**",
    "**HPP-nya** sekitar **120 ribu.**",
    "Kalau **dijual 165 ribu,**",
    "untungnya **45 ribu** per paket,",
    "jadi **10 paket**",
    "**untung 450 ribu** semalam.",
    "Tapi banyak yang **lupa,**",
    "harga jagung **jelang tahun baru**",
    "bisa **naik hampir 2 kali lipat.**",
    "Kalau kamu **ikut-ikutan**",
    "**jual 140 ribu,**",
    "lalu **2 paket nggak laku,**",
    "omzetmu cuma **1,12 juta.**",
    "Itu **lebih kecil** dari **modalnya,**",
    "dan **belum termasuk**",
    "**bensin** buat antar.",
    "Jadi **kuncinya ada 2,**",
    "buka **pre-order** dari sekarang",
    "biar nggak ada **stok sisa**",
    "dan **tentukan harga** dari **HPP**",
    "bukan dari **harga tetangga.**",
    "**Template** hitung **HPP-nya**",
    "udah aku siapin di **link bio.**",
    "**Malam tahun baru** ini",
    "kamu mau coba **jualan apa?**",
    "Ketik **1** buat **jagung bakar,**",
    "**2** buat **paket BBQ,**",
    "**3** buat **minuman hangat.**",
    "**Pilihan terbanyak**",
    "aku hitungin **modalnya**",
    "di **video berikutnya.**",
    "**Follow** biar nggak ketinggalan, fren.",
]
CUES = [(len(re.sub(r"\*\*", "", c).split()), c) for c in CUES]


def norm(x):
    return re.sub(r"[^0-9a-z]", "", x.lower())


assert sum(c[0] for c in CUES) == len(WORDS), (sum(c[0] for c in CUES), len(WORDS))
SUBY = [(32.4, 36.3, 1375), (36.25, 41.2, 1460), (56.6, 58.45, 930), (64.8, 68.0, 1460)]   # posisi subtitle khusus (struk J11, label batang J17)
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


def hero(t0, t1, text, sub="", count=None, style="gold", size=104, y=1480):
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y, stroke=True)
    if count:
        d["count"] = count
    return d


S = [
    ("J01", "Modal **Rp1,2 juta**"),
    ("J02", "Untung **Rp450 ribu** semalam"),
    ("J03", "Salah harga = **boncos**"),
    ("J04", "Cari **cuan tambahan**"),
    ("J05", "Keluarga **bakar-bakaran** di rumah"),
    ("J06", "Daripada **kejebak macet**"),
    ("J07", "Jagung Tasik **1 ton sehari**"),
    ("J08", "Paling dicari: **sosis, bakso**"),
    ("J09", "1 paket **4-5 orang**"),
    ("J10", "Isi **paket BBQ**"),
    ("J11", "HPP **Rp120 ribu**"),
    ("J12", "Jual 165 rb, **untung 45 rb**"),
    ("J13", "10 paket = **Rp450 ribu**"),
    ("J14", "Jagung naik **hampir 2x**"),
    ("J15", "Ikut-ikutan **jual 140 rb**"),
    ("J16", "Omzet cuma **Rp1,12 juta**"),
    ("J17", "Lebih kecil **dari modal**"),
    ("J18", "Belum termasuk **bensin**"),
    ("J19", "Kuncinya **ada 2**"),
    ("J20", "1. Buka **pre-order**"),
    ("J21", "2. Harga **dari HPP**"),
    ("J22", "Template • **link di bio**"),
    ("J23", "Ketik **1 / 2 / 3** di komen"),
    ("J24", "Pilihan terbanyak **aku hitung**"),
    ("J25", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(34.55, 36.3, "HPP Rp**120.000**", "6 komponen · harga jelang tahun baru", size=110, style="red", y=1610,
         count=dict(t0=34.55, t1=35.4, frm=30000, to=120000, fmt="{}")),
    hero(43.15, 45.6, "Rp**450.000**", "10 paket x Rp45.000", size=116, style="gold", y=1610,
         count=dict(t0=43.15, t1=44.4, frm=45000, to=450000, fmt="{}")),
    hero(55.05, 56.7, "Rp**1.120.000**", "8 paket x Rp140.000", size=110, style="gold", y=1610,
         count=dict(t0=55.05, t1=55.9, frm=140000, to=1120000, fmt="{}")),
    hero(57.75, 58.45, "RUGI **Rp80.000**", "modal Rp1.200.000 − omzet Rp1.120.000", size=104, style="red",
         y=1610),
]


def card(t0, t1, kicker, title, body="", src_="", accent="#B8322A", y=1440, ts=46):
    return dict(t0=t0, t1=t1, kicker=kicker, title=title, body=body, src=src_, accent=accent, y=y, title_size=ts)


CARDS = [
    card(15.4, 19.45, "Tasikmalaya · jelang tahun baru", "Pedagang jagung manis: 1 ton habis dalam sehari",
         "Dijual Rp10 ribu/kg di Indihiang, Kota Tasikmalaya.", "Sumber: detikJabar (31 Des 2024)", "#2E7D4F",
         1460, 42),
    card(26.9, 32.45, "Isi 1 paket · 4-5 orang", "6 jagung, sosis, bakso, arang 2 kg, bumbu olesan, tusuk & kemasan",
         "Contoh paket untuk bakar-bakaran di rumah.", "Ilustrasi hitungan", "#C9563A", 1460, 40),
    card(32.6, 34.5, "Rincian HPP · harga jelang tahun baru", "Jagung 30 rb + sosis 32 rb + bakso 28 rb",
         "Arang 14 rb + bumbu 9 rb + tusuk & kemasan 7 rb = Rp120.000", "Contoh hitungan, harga dibulatkan",
         "#B7791F", 1460, 40),
    card(46.8, 50.35, "Harga jagung manis jelang tahun baru", "Rp2.500-3.000 jadi ±Rp5.000 per bonggol",
         "Di Cirebon & Indramayu harga jagung disebut naik hingga 100%.", "Sumber: Kompas (2023), Suara Cirebon (2023)",
         "#B8322A", 1460, 42),
]

COMMENTS = [dict(t=78.0, text="2! paket BBQ, tetangga udah nanya", y=1420, cps=40),
            dict(t=78.22, text="1 jagung bakar, di Tasik laris", y=1570, cps=40),
            dict(t=78.44, text="3 wedang jahe, modal kecil", y=1720, cps=40)]

KEYS = sorted({float(x) for x in re.findall(r"stamp_in\([^\n]*?fr\(sid, ([\d.]+)\)", src)})
ANCH = [.85, 3.5, 7.41, 10.03, 11.9, 13.3, 17.52, 21.02, 26.92, 34.59, 37.0, 39.34, 43.2, 44.9, 49.41, 51.91,
        55.11, 57.81, 59.2, 61.04, 62.1, 65.14, 66.58, 70.14, 71.87, 77.9]
BIG = {t for t in KEYS if any(abs(t - a) < .12 for a in ANCH)}
PUNCH = [(t, 1.3 if t in BIG else .9) for t in KEYS]
RED = {t for t in KEYS if any(abs(t - a) < .12 for a in (7.41, 13.3, 49.41, 51.91, 53.45, 57.81, 59.2, 66.58))}
FLASH = [(t, .22 if t in BIG else .15, "r" if t in RED else "w") for t in KEYS if t in BIG or t in RED]
CHROMA = [(7.41, .35), (13.3, .3), (49.41, .3), (53.45, .3), (57.81, .35)]
PALE = [0, 0, "NONE"]

SHIFT = {"J05": 120, "J15": 130, "J18": 60, "J09": 150, "J10": 150, "J12": 150, "J13": 150, "J14": 150, "J16": 150,
         "J17": 150, "J19": 150, "J20": 150, "J21": 150, "J22": 150, "J23": 150, "J24": 100}

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city" if sid in CITY else "neon"))
    if sid in SHIFT:
        scenes[-1]["shift_y"] = SHIFT[sid]
scenes[-1]["cta"] = .3

cfg = dict(scenes=scenes, hero=HERO, cards=CARDS, comments=COMMENTS, comment_scene="J24", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/jbt.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat: tiap pelat/animasi berbunyi + suasana.
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
for fn, tt_ in re.findall(r"(pop_in|stamp_in|slam|drop|grow)\([^\n]*?fr\(sid, ([\d.]+)", src):
    t = float(tt_)
    if fn == "pop_in":
        ev.append([t, "pop", .18])
    elif fn == "stamp_in":
        ev.append([t, "stamp", .32])
    elif fn == "slam":
        ev += [[t + .2, "impact", .32], [t + .22, "bass_drop", .2, .8]]
    elif fn == "grow":
        ev.append([t, "coins_pour", .14, .8])
    else:
        ev.append([t + .25, "clank", .14])
for c in CARDS:
    ev += [[c["t0"], "paper", .2], [c["t0"] + .05, "whoosh", .12, .35]]
# kembang api: dentum + percik di adegan kota (malam tahun baru)
fw = []
for sid, t in TL:
    if sid in CITY:
        nxt = dict(TL).get(f"J{int(sid[1:]) + 1:02d}", 82.4)
        x = t + .35
        while x < nxt - .2:
            fw += [[round(x, 2), "boom", .07], [round(x + .08, 2), "sparkle", .06, .6]]
            x += 1.1
ev += fw
ev += [
    # J01 menyelam ke gang perumahan, uang menumpuk
    [0.0, "boom", .3], [0.0, "whoosh", .24, 1.3], [0.2, "crowd", .05, 2.3], [1.3, "flutter", .2, 1.0],
    [1.4, "cash", .22],
    # J02 kembang api beruntun
    [2.6, "riser", .14, .8], [2.7, "boom", .2], [3.02, "boom", .18], [3.34, "boom", .2], [3.66, "boom", .18],
    [3.98, "boom", .2], [4.3, "boom", .18], [4.62, "boom", .2], [3.5, "sparkle", .2, 1.2], [3.5, "cheer", .1, 1.6],
    # J03 harga salah -> boncos
    [6.0, "tick", .16], [6.5, "tick", .16], [7.0, "tick", .16], [7.41, "glitch", .2, .35], [7.45, "boom", .26],
    # J04 cuan tambahan: koin
    [8.6, "coins_pour", .16, 1.2], [9.1, "cash", .2], [10.03, "ding", .2],
    # J05 bakar-bakaran: desis bara, kipas, sorak anak
    [10.85, "sizzle", .2, 2.3], [11.0, "crowd", .06, 2.2], [11.9, "cheer", .08, 1.0],
    # J06 macet: klakson
    [13.2, "car", .14, .9], [13.3, "horn", .16], [13.6, "horn", .12],
    # J07 lapak jagung Tasik: ramai, hujan jagung
    [14.2, "crowd", .08, 5.2], [15.4, "cash", .16], [17.45, "flutter", .18, 1.2], [17.52, "boom", .2],
    [18.8, "ding", .18],
    # J08 frozen food
    [19.6, "crowd", .06, 4.6], [21.96, "sizzle", .14, 1.0], [23.54, "ice", .2],
    # J09 paket jatuh
    [25.4, "cheer", .1, 1.0],
    # J10 isi paket masuk satu-satu
    [26.92, "ticks", .16, .4], [28.62, "clank", .16], [29.8, "glass", .14], [30.64, "paper", .16],
    # J11 struk HPP
    [32.6, "paper", .2], [32.8, "type", .14, 6], [34.59, "cash", .22],
    # J12 harga jual & untung
    [37.0, "ding", .18], [39.34, "coins_pour", .16, 1.0], [39.4, "cash", .2],
    # J13 10 paket -> 450 rb
    [41.5, "ticks", .16, .9], [43.2, "coins_pour", .2, 1.5], [44.4, "cash", .24], [44.9, "sparkle", .2, .9],
    # J14 jagung naik 2x
    [45.7, "heartbeat", .18, 2.0], [48.7, "riser", .16, .8], [49.41, "boom", .26],
    # J15 ikut-ikutan 140 rb
    [50.6, "pop", .16], [50.85, "pop", .16], [51.1, "pop", .16], [51.91, "glitch", .18, .3],
    # J16 2 paket tak laku
    [53.45, "glitch", .2, .35], [53.9, "ping", .12], [54.2, "ping", .12], [55.11, "cash", .2],
    # J17 lebih kecil dari modal
    [57.6, "heartbeat", .2, .9], [57.81, "bass_drop", .24, 1.0],
    # J18 motor antar + bensin
    [58.5, "motor", .16, 2.3], [59.2, "glass", .14],
    # J19 kunci
    [61.0, "chain", .16, .6], [61.44, "ding", .2], [61.64, "ding", .2],
    # J20 pre-order
    [62.1, "notif", .22], [62.6, "notif", .18], [63.1, "notif", .18], [64.22, "ding", .22],
    # J21 harga dari HPP
    [65.2, "coins_pour", .14, .8], [65.98, "ding", .2], [66.9, "pop", .16], [67.18, "glitch", .18, .3],
    # J22 template
    [68.1, "notif", .22], [68.5, "sparkle", .2, .9], [70.14, "ding", .2],
    # J23 pilihan 1/2/3
    [71.2, "riser", .14, 1.0], [73.73, "sizzle", .14, .8], [75.04, "clank", .16], [76.42, "pour", .16, .8],
    # J24 komen
    [77.95, "notif", .22], [78.15, "notif", .22], [78.35, "notif", .22], [78.6, "notif", .2],
    # J25 tarik mundur kota
    [80.92, "whoosh", .26, 1.4], [81.0, "riser", .16, 1.2], [81.1, "crowd", .05, 1.3], [81.6, "boom", .22],
    [81.7, "sparkle", .18, .7],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/jbt_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX,", len(KEYS), "stamp")
