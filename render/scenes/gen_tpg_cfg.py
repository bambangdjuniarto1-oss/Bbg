"""buat render/scenes/tpg.json + render/scenes/tpg_sfx.json — "Gorengan, tepung & bisnis dekat kekuasaan" (TPG).
Rumus 3K: KAIL (gorengan; tepungnya dulu hampir semua dari satu pabrik ber-hak istimewa; harus dekat kekuasaan biar
raksasa?) -> KEJUTAN 1 (1972 impor gandum lewat Bulog, digiling Bogasari milik Liem Sioe Liong; 1994: 90%) ->
KEJUTAN 2 (cengkeh/BPPC; Rp8.000 vs Rp5.000; riset kabar sakit -> saham jatuh lebih dalam; 1998: Salim lepas 100+
bisnis, utang Rp53 T, termasuk BCA) -> PELAJARAN (pabrik tetap jalan; pabrik lain masuk -> 57%; koneksi = cepat
besar, bertahan = pelanggan + angka sehat; catat tiap rupiah; template di link bio) -> CTA (kalah sama orang dalam?
cerita di komen; follow).
Kartu artikel 2D (cards) memuat angka bersumber, digambar terang & terbaca (bukan tekstur 3D yang tergrading).

  python3 render/scenes/gen_tpg_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/tpg_words.json"))
src = open("render/scenes_tpg.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(T\d\d)", ([\d.]+)\)', src)]
CITY = set(re.search(r"CITY = \{([^}]*)\}", src, re.S).group(1).replace('"', "").replace(" ", "").replace("\n", "")
           .split(","))

CUES = [
    (6, "**Gorengan** yang kamu beli tiap pagi,"),
    (5, "tepungnya dulu **hampir semua** digiling"),
    (8, "**satu pabrik** yang dapat **hak istimewa** dari negara."),
    (7, "Jadi, apa bisnis memang harus **dekat kekuasaan**"),
    (4, "biar bisa jadi **raksasa?**"),
    (3, "Sejak tahun **72,**"),
    (6, "gandum cuma boleh diimpor lewat **Bulog,**"),
    (4, "lalu digiling oleh **Bogasari**"),
    (4, "milik **Liem Sioe Liong,**"),
    (4, "**sahabat lama** Pak Harto."),
    (4, "Makanya, di tahun **94,**"),
    (5, "**90%** tepung di negeri ini"),
    (5, "datang dari **satu perusahaan** itu."),
    (4, "**Cengkeh** di rokok **kretek**"),
    (6, "yang diisap bapak-bapak di **pos ronda**"),
    (2, "juga begitu,"),
    (4, "karena tataniaganya dipegang **BPPC**"),
    (5, "yang dipimpin **putra bungsu presiden.**"),
    (4, "Harga dasarnya **8.000** sekilo,"),
    (5, "tapi petani cuma kebagian **5.000.**"),
    (4, "**Riset** ekonomi bahkan menemukan,"),
    (6, "setiap ada kabar Pak Harto **sakit,**"),
    (6, "saham perusahaan yang **dekat** dengan beliau"),
    (6, "**jatuh lebih dalam** dibanding yang lain."),
    (4, "Tapi di tahun **98**"),
    (2, "**kekuasaan berganti,**"),
    (4, "dan **Salim** harus melepas"),
    (4, "lebih dari **100 bisnis**"),
    (5, "untuk menutup utang **53 triliun,**"),
    (2, "termasuk **BCA.**"),
    (4, "Pabrik tepungnya **tetap jalan,**"),
    (6, "karena tukang gorengan **tetap butuh tepung,**"),
    (2, "siapa pun presidennya."),
    (6, "Bedanya, setelah **pabrik lain** boleh masuk,"),
    (4, "pangsanya turun jadi **57%.**"),
    (6, "Artinya, **koneksi** memang bikin **cepat besar,**"),
    (5, "tapi yang bikin **bertahan** itu"),
    (5, "**pelanggan** dan **angka yang sehat.**"),
    (6, "Kamu **nggak perlu** kenal orang istana,"),
    (4, "cukup mulai dari **nyatet**"),
    (6, "tiap rupiah yang **masuk** dan **keluar.**"),
    (4, "Template **Finance Business Tracker-nya**"),
    (6, "udah aku siapin di **link bio.**"),
    (4, "Kamu yang punya usaha,"),
    (4, "pernah nggak ngerasa **kalah**"),
    (5, "sama yang punya **orang dalam?**"),
    (3, "**Cerita** di komen,"),
    (3, "aku baca **satu-satu.**"),
    (5, "**Follow** biar nggak ketinggalan, fren."),
]


def norm(x):
    return re.sub(r"[^0-9a-z]", "", x.lower())


assert sum(c[0] for c in CUES) == len(WORDS), (sum(c[0] for c in CUES), len(WORDS))
SUBS = []
i = 0
for k, (nw, txt) in enumerate(CUES):
    ws = WORDS[i:i + nw]
    plain = re.sub(r"\*\*", "", txt).replace("72", "tujuh puluh dua")
    assert norm("".join(w[2] for w in ws)) == norm(plain), ([w[2] for w in ws], plain)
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
    ("T01", "Gorengan **tiap pagi**"),
    ("T02", "Tepungnya dari **1 pabrik**"),
    ("T03", "Pabrik ber-**hak istimewa**"),
    ("T04", "Harus **dekat kekuasaan?**"),
    ("T05", "1972: impor gandum **lewat Bulog**"),
    ("T06", "Digiling **Bogasari**"),
    ("T07", "Tahun **1994**"),
    ("T08", "**90%** tepung dari 1 perusahaan"),
    ("T09", "**Cengkeh** & kretek juga"),
    ("T10", "Tata niaga **BPPC**"),
    ("T11", "**Rp8.000** vs **Rp5.000**"),
    ("T12", "Riset: kabar **Pak Harto sakit**"),
    ("T13", "Saham dekat beliau **jatuh lebih dalam**"),
    ("T14", "1998: **kekuasaan berganti**"),
    ("T15", "Lepas **100+ bisnis**, utang **Rp53 T**"),
    ("T16", "Pabriknya **tetap jalan**"),
    ("T17", "**Pabrik lain** boleh masuk"),
    ("T18", "Pangsa turun ke **57%**"),
    ("T19", "Koneksi = **cepat besar**"),
    ("T20", "Bertahan = **pelanggan + angka sehat**"),
    ("T21", "Nggak perlu **orang dalam**"),
    ("T22", "Catat **tiap rupiah**"),
    ("T23", "Template • **link di bio**"),
    ("T24", "Pernah **kalah** sama orang dalam?"),
    ("T25", "**Cerita** di komen"),
    ("T26", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(32.47, 33.8, "Rp**8.000**/kg", "harga dasar cengkeh (Inpres 4/1996)", size=120, style="gold", y=1610),
    hero(35.24, 36.0, "Rp**5.000**", "bagian petani per kilo", size=130, style="red", y=1610),
    hero(61.92, 62.8, "**ANGKA SEHAT**", "catat pemasukan & pengeluaran", size=96, style="gold", y=1610),
]


def card(t0, t1, kicker, title, body="", src_="", accent="#B8322A", y=1440, ts=46):
    return dict(t0=t0, t1=t1, kicker=kicker, title=title, body=body, src=src_, accent=accent, y=y, title_size=ts)


CARDS = [
    card(11.75, 13.6, "Sejarah · 1972", "Bulog jadi pengimpor tunggal gandum",
         "Gandum impor digiling Bogasari, bagian grup usaha Salim.", "Sumber: jurnal sejarah UPI; arsip berita",
         "#2E5A86"),
    card(21.3, 23.7, "Data · 1994", "Bogasari kuasai 90,08% pasar tepung terigu", "",
         "Sumber: ANTARA, “Dominasi terigu Bogasari turun”", "#B7791F", 1500),
    card(29.0, 31.55, "Tata niaga cengkeh", "BPPC dipimpin Hutomo Mandala Putra",
         "Putra bungsu Presiden Soeharto (Tommy Soeharto).", "Sumber: Tirto.id", "#7A1F28"),
    card(39.3, 42.35, "Riset · 2001", "Kabar kesehatan Soeharto: saham grup yang dekat jatuh lebih dalam", "",
         "Fisman (2001), American Economic Review", "#2E5A86", 1500, 42),
    card(46.6, 50.05, "Krisis · 1998", "Salim serahkan ±108 perusahaan ke BPPN",
         "Nilainya Rp52,7 triliun, termasuk BCA.", "Sumber: perjanjian MSAA/JKPS, September 1998", "#B8322A"),
    card(57.15, 58.1, "Data · 2008", "Pangsa Bogasari turun ke 57%", "Dari 90,08% pada 1994.",
         "Sumber: ANTARA", "#2E8A4E", 1500),
]

COMMENTS = [dict(t=75.8, text="Kalah tender sama ordal", y=1420, cps=32),
            dict(t=76.05, text="Pelanggan > koneksi", y=1570, cps=32),
            dict(t=76.3, text="Langganan bikin awet", y=1720, cps=32)]

KEYS = sorted({float(x) for x in re.findall(r"stamp_in\([^\n]*?fr\(sid, ([\d.]+)\)", src)})
BIG = {0.08, 3.7, 4.86, 10.34, 11.6, 14.52, 19.12, 20.36, 23.88, 28.93, 32.5, 35.27, 38.42, 41.05, 43.02, 46.55,
       48.22, 49.6, 55.16, 57.07, 59.64, 60.68, 64.05, 70.92, 73.93}
PUNCH = [(t, 1.3 if t in BIG else .9) for t in KEYS]
RED = {13.12, 35.6, 38.42, 41.05, 44.18, 46.55, 56.6, 63.12, 64.05, 73.93}
FLASH = [(t, .22 if t in BIG else .15, "r" if t in RED else "w") for t in KEYS if t in BIG or t in RED]
CHROMA = [(38.42, .3), (41.05, .3), (44.18, .35), (46.55, .3), (64.05, .3), (73.93, .35)]
PALE = [0, 0, "NONE"]

# geser frame 3D ke bawah (px @1920) agar pelat judul di atas tidak tertutup bubble
SHIFT = {"T01": 110, "T02": 120, "T03": 60, "T04": 130, "T05": 140, "T06": 120, "T07": 90, "T08": 110,
         "T09": 140, "T11": 90, "T12": 230, "T13": 100, "T14": 145, "T15": 80, "T16": 190, "T17": 40,
         "T18": 110, "T19": 100, "T20": 200, "T21": 100, "T22": 110, "T23": 100, "T24": 240, "T25": 110}

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city" if sid in CITY else "neon"))
    if sid in SHIFT:
        scenes[-1]["shift_y"] = SHIFT[sid]
scenes[-1]["cta"] = .3

cfg = dict(scenes=scenes, hero=HERO, cards=CARDS, comments=COMMENTS, comment_scene="T25", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/tpg.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat: tiap pelat/animasi berbunyi + suasana.
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
for fn, tt_ in re.findall(r"(pop_in|stamp_in|slam|drop)\([^\n]*?fr\(sid, ([\d.]+)", src):
    t = float(tt_)
    if fn == "pop_in":
        ev.append([t, "pop", .18])
    elif fn == "stamp_in":
        ev.append([t, "stamp", .32])
    elif fn == "slam":
        ev += [[t + .2, "impact", .32], [t + .22, "bass_drop", .2, .8]]
    else:
        ev.append([t + .25, "clank", .18])
for c in CARDS:
    ev += [[c["t0"], "paper", .2], [c["t0"] + .05, "whoosh", .12, .35]]
ev += [
    # T01 kota pagi -> gerobak gorengan
    [0.0, "boom", .3], [0.0, "whoosh", .24, 1.2], [0.1, "crowd", .05, 2.4], [0.9, "sizzle", .3, 2.6],
    [1.2, "motor", .1, .9], [1.5, "spatula", .2], [1.75, "horn", .07],
    # T02 aliran tepung dari pabrik
    [1.9, "sizzle", .18, 1.0], [2.2, "whoosh", .26, 1.0], [3.0, "sparkle", .22, 1.2], [3.2, "mill", .18, 1.3],
    [3.6, "ping", .14], [3.75, "ping", .14], [3.9, "ping", .14], [4.05, "ping", .14],
    # T03 izin khusus
    [4.5, "paper", .22], [4.86, "gavel", .26], [5.7, "flutter", .16, .5],
    # T04 dekat kekuasaan
    [6.7, "sizzle", .12, 1.0], [8.7, "chain", .3, .8], [10.2, "riser", .14, .3], [10.36, "boom", .24],
    # T05 laut: gerbang Bulog
    [11.2, "ship_horn", .26, 1.9], [12.4, "glitch", .16, .3], [12.52, "glitch", .14, .3], [13.12, "gavel", .22],
    # T06 pabrik Bogasari
    [13.75, "mill", .26, 2.4], [14.0, "steam", .14, 1.4], [16.6, "chain", .26, .8], [17.2, "bass_drop", .2, .8],
    # T07 1994 konvoi truk
    [17.9, "car", .14, 2.2], [18.6, "horn", .08], [19.12, "boom", .26],
    # T08 donat 90%
    [20.36, "ticks", .18, .9], [21.25, "bass_drop", .22, .9], [22.9, "impact", .2],
    # T09 pos ronda kretek
    [23.85, "lighter", .26], [24.3, "crowd", .05, 2.6], [24.86, "whoosh", .14, .5], [26.0, "lighter", .16],
    # T10 BPPC
    [27.5, "crowd", .04, 3.0], [28.9, "clank", .26], [28.93, "gavel", .22], [30.3, "bass_drop", .2, .8],
    # T11 Rp8.000 vs Rp5.000
    [32.47, "cash", .2], [35.24, "coin", .2], [35.5, "glitch", .2, .3], [35.6, "impact", .22],
    # T12 bursa: kabar sakit
    [36.1, "ticks", .12, 2.0], [37.4, "news", .22], [38.42, "heartbeat", .4, 1.2], [38.45, "siren", .06, 1.0],
    # T13 saham jatuh
    [40.72, "whoosh_rev", .24, .7], [40.8, "bass_drop", .26, 1.2], [41.6, "whoosh_rev", .16, .5],
    # T14 1998
    [42.5, "riser", .16, .5], [43.02, "boom", .3], [43.3, "crowd", .1, 2.0], [44.2, "glitch", .2, .35],
    # T15 lepas 100+ bisnis
    [45.75, "ticks", .14, 1.2], [46.55, "impact", .24], [48.22, "cash", .22], [48.3, "boom", .22],
    [49.62, "bass_drop", .26, .9],
    # T16 pabrik tetap jalan -> gerobak
    [50.25, "mill", .24, 1.6], [51.2, "whoosh", .3, 1.6], [53.2, "sizzle", .3, 1.4], [53.6, "spatula", .2],
    # T17 pabrik lain masuk
    [55.15, "clank", .2], [55.3, "clank", .18], [55.45, "clank", .18], [55.6, "clank", .18], [55.75, "clank", .18],
    # T18 57%
    [56.6, "whoosh_rev", .2, .6], [56.65, "ticks", .14, .6], [57.07, "boom", .24],
    # T19 koneksi cepat besar
    [58.98, "chain", .26, .8], [59.6, "riser", .2, .4], [59.64, "whoosh", .26, .6],
    # T20 pelanggan & angka sehat
    [60.15, "sizzle", .26, 2.6], [60.6, "crowd", .08, 2.2], [61.3, "cash", .2], [61.95, "ding", .22],
    [62.07, "ding", .2], [62.19, "ding", .2],
    # T21 nggak perlu orang istana
    [63.1, "glitch", .18, .3], [64.05, "impact", .26],
    # T22 catat masuk-keluar
    [65.2, "type", .14, 8], [66.82, "coins_pour", .2, .7], [67.53, "coins_pour", .18, .7],
    # T23 template
    [68.1, "notif", .24], [68.5, "whoosh", .16, .4], [70.92, "sparkle", .24, .9], [71.0, "ding", .2],
    # T24 kalah sama orang dalam
    [71.75, "sizzle", .16, 1.6], [73.93, "bass_drop", .24, .9], [74.9, "glitch", .18, .3],
    # T25 komen
    [75.9, "notif", .22], [76.2, "notif", .22], [76.5, "notif", .22], [76.8, "notif", .22],
    # T26 tarik mundur kota
    [77.62, "whoosh", .26, 1.8], [77.65, "riser", .16, 1.4], [77.7, "crowd", .05, 2.4], [78.4, "ship_horn", .1, 1.6],
    [78.9, "sparkle", .18, .9], [79.6, "boom", .2],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/tpg_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX,", len(KEYS), "stamp")
