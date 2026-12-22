"""buat render/scenes/ps5.json + render/scenes/ps5_sfx.json — "Bobotoh nonton Persib dari kota mana?" (PS5).
Rumus 3K: KAIL (Bojongsoang sampai Washington DC; video kemarin 260 ribu+ penonton) -> KEJUTAN (kota dekat & jauh dari
komentar; komentar paling disukai: "Jakarta, aing Persib sejak lahir" 109 suka) -> PELAJARAN (loyalitas nggak ikut
alamat; identitas bisa diadopsi; komunitas dihargai membalas) -> CTA (kota kamu belum kesebut? komen; follow).

  python3 render/scenes/gen_ps5_cfg.py [WORDS.json]
"""
import json
import random
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/ps5_words.json"))
src = open("render/scenes_ps5.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(Q\d\d)", ([\d.]+)\)', src)]
END = float(re.search(r"END_T = ([\d.]+)", src).group(1))
CITY = {"Q03"}
GLOBE = {"Q01", "Q05", "Q14", "Q15"}

CUES = [
    "Dari **Bojongsoang** sampai **Washington DC,**",
    "kalian semua menjawab **pertanyaan yang sama.**",
    "Di **video kemarin** yang ditonton",
    "lebih dari **260.000 orang,**",
    "aku tanya, kalian nonton Persib **dari kota mana?**",
    "Yang **dekat** ada **Bojongsoang** dan **Pangalengan,**",
    "lalu **Ciamis, Cirebon, Jakarta,**",
    "**Tangerang, Kebumen, Binjai,**",
    "**Palembang, Ternate,** sampai **Papua.**",
    "Yang **jauh** ada **Washington DC,**",
    "**Taoyuan** di Taiwan, **Lebanon,**",
    "sampai **Afghanistan.**",
    "Itu pun **baru dari sebagian** komentar",
    "yang aku baca.",
    "Tapi komentar yang **paling banyak disukai**",
    "justru **bukan yang paling jauh.**",
    "Komentar itu cuma bilang,",
    "**Jakarta, aing Persib sejak lahir.**",
    "Ada juga yang bilang,",
    "**bukan darah Sunda,**",
    "tapi besar di Bandung dan **hidupnya Persib.**",
    "Buat kamu yang **punya usaha,**",
    "ada **3 pelajaran** dari sini.",
    "**Pertama,** loyalitas **nggak ikut alamat,**",
    "jadi pelanggan yang **pindah kota**",
    "akan **tetap mencarimu**",
    "kalau **brandmu** sudah jadi **bagian dari dirinya.**",
    "**Kedua,** identitas yang **kuat**",
    "bisa **diadopsi siapa saja,**",
    "nggak harus **lahir di tempat yang sama.**",
    "**Ketiga,** komunitas yang **dihargai** akan **membalas,**",
    "seperti komentar yang bilang,",
    "**bahas Persib wajib like dan komen.**",
    "**Kota kamu** belum kesebut?",
    "**tulis di komen,**",
    "nanti kita **lengkapi petanya** bareng-bareng.",
    "**Follow** biar nggak ketinggalan, fren.",
]
CUES = [(len(re.sub(r"\*\*", "", c).split()), c) for c in CUES]


def norm(x):
    return re.sub(r"[^0-9a-z]", "", x.lower())


assert sum(c[0] for c in CUES) == len(WORDS), (sum(c[0] for c in CUES), len(WORDS))
SUB_Y = 1700
SUBY = [(48.2, 70.7, 1735), (75.1, 99.0, 1250)]     # Q11-Q13 (kartu komentar di bawah), Q15 (CTA follow di bawah)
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


def hero(t0, t1, text, sub="", count=None, style="gold", size=104, y=1440):
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y, stroke=True)
    if count:
        d["count"] = count
    return d


S = [
    ("Q01", "Dari **Bandung** sampai **Amerika**"),
    ("Q02", "Video kemarin: **260 ribu+** penonton"),
    ("Q03", "Yang dekat: **Bojongsoang**"),
    ("Q04", "Lalu **se-Indonesia**"),
    ("Q05", "Yang jauh: **4 negara**"),
    ("Q06", "Baru **sebagian** komentar"),
    ("Q07", "Paling disukai **bukan** yang terjauh"),
    ("Q08", "Komentar teratas: **109 suka**"),
    ("Q09", "Bukan darah Sunda, **hidupnya Persib**"),
    ("Q10", "**3 pelajaran** buat usahamu"),
    ("Q11", "1. Loyalitas **nggak ikut alamat**"),
    ("Q12", "2. Identitas **bisa diadopsi**"),
    ("Q13", "3. Komunitas dihargai **membalas**"),
    ("Q14", "Kota kamu **belum kesebut?**"),
    ("Q15", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(7.95, 11.5, "**260.000+**", "penonton video kemarin", size=110, style="gold", y=1230,
         count=dict(t0=7.95, t1=8.9, frm=0, to=260000, fmt="{}")),
    hero(36.0, 39.8, "**109** suka", "komentar teratas · kolom komentar video kemarin", size=110, style="gold", y=1260,
         count=dict(t0=36.0, t1=36.7, frm=0, to=109, fmt="{}")),
]
CARDS = []
COMMENTS = []

KEYS = sorted({float(x) for x in re.findall(r"stamp_in\([^\n]*?fr\(sid, ([\d.]+)\)", src)} |
              {float(x) for x in re.findall(r"label\([^\n]*?sid, ([\d.]+)\)", src)})
ANCH = [.45, 1.82, 3.9, 7.99, 10.08, 12.3, 22.35, 28.8, 33.1, 36.0, 38.24, 40.5, 43.04, 46.52, 48.85, 52.35, 57.02,
        58.72, 63.26, 64.72, 67.8, 71.5, 72.55]
BIG = {t for t in KEYS if any(abs(t - a) < .12 for a in ANCH)}
PUNCH = [(t, 1.3 if t in BIG else .9) for t in KEYS]
for t in (.46, 2.35, 7.99, 36.0, 67.8):
    PUNCH.append((t + .15, 1.5))
FLASH = [(t, .2, "w") for t in KEYS if t in BIG]
CHROMA = [(2.35, .3), (7.99, .25), (23.59, .2), (36.0, .3), (67.8, .25)]
PALE = [0, 0, "NONE"]

SHIFT = {"Q02": 150, "Q06": 140, "Q07": 150, "Q08": 150, "Q09": 150, "Q10": 150, "Q11": 120, "Q12": 120, "Q13": 120}

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city" if sid in CITY else "neon"))
    if sid in SHIFT:
        scenes[-1]["shift_y"] = SHIFT[sid]
scenes[-1]["cta"] = .3

cfg = dict(scenes=scenes, hero=HERO, cards=CARDS, comments=COMMENTS, comment_scene="", bisubs=SUBS, sub_y=SUB_Y,
           sub_style=dict(en_size=58, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/ps5.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX: padat tapi rapi (tiap gerak berbunyi + suasana)
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
for fn, tt_ in re.findall(r"(pop_in|stamp_in|slam|drop|label|phone|xmark|card|gpin)\([^\n]*?(?:fr\(sid, |sid, )([\d.]+)",
                          src):
    t = float(tt_)
    if fn == "pop_in":
        ev.append([t, "pop", .13])
    elif fn in ("stamp_in", "label"):
        ev.append([t, "stamp", .24])
    elif fn == "slam":
        ev += [[t + .2, "impact", .3], [t + .22, "bass_drop", .2, .8]]
    elif fn == "card":
        ev += [[t, "notif", .2], [t + .03, "whoosh", .1, .3]]
    elif fn == "gpin":
        ev.append([t, "ping", .16])
    elif fn == "phone":
        ev.append([t + .1, "notif", .2])
    elif fn == "xmark":
        ev += [[t, "impact", .3], [t + .02, "glitch", .16, .3]]
    else:
        ev.append([t + .25, "clank", .14])
ev += [
    # Q01 globe: dentum pembuka, putaran kencang ke Amerika, busur
    [0.0, "boom", .3], [0.0, "riser", .14, .5], [.46, "bass_drop", .22, .8], [1.3, "whoosh", .26, 1.2],
    [2.35, "impact", .26], [2.4, "sparkle", .16, 1.0], [3.9, "ding", .18],
    # Q02 HP video kemarin + angka penonton + banjir komentar
    [5.2, "notif", .22], [7.95, "ticks", .2, .95], [8.9, "ding", .24], [9.7, "notif", .14], [9.95, "notif", .14],
    [10.2, "notif", .14], [10.45, "notif", .14], [10.7, "notif", .14], [10.08, "boom", .2],
    # Q03 kota Bandung: pin jatuh
    [12.23, "whoosh", .2, 1.0], [12.25, "crowd", .06, 2.8], [13.03, "impact", .22], [14.07, "impact", .22],
    # Q04 peta: kota demi kota (kamera melesat)
    [16.6, "whoosh", .1, .5], [18.6, "whoosh", .14, .5], [19.4, "whoosh", .1, .4], [20.1, "whoosh", .16, .6],
    [21.1, "whoosh", .12, .6], [22.0, "whoosh", .16, .5],
    # Q05 globe kota jauh
    [22.6, "whoosh", .24, .9], [23.6, "impact", .2], [23.9, "whoosh", .24, .9], [25.0, "impact", .2],
    [25.4, "whoosh", .2, .8], [26.45, "impact", .2], [26.6, "whoosh", .16, .7], [27.5, "impact", .22],
    [27.6, "sparkle", .16, 1.0],
    # Q06 dinding komentar bergulir
    [28.8, "flutter", .16, 1.2], [29.5, "ticks", .12, 2.4], [30.4, "ding", .16],
    # Q07 grafik suka
    [32.6, "riser", .14, .7], [33.1, "boom", .2], [34.6, "glitch", .14, .3],
    # Q08 komentar teratas
    [35.96, "boom", .28], [36.0, "ticks", .18, .7], [36.7, "ding", .24], [36.3, "sparkle", .2, 1.2],
    [37.4, "cheer", .14, 1.6], [38.24, "bass_drop", .2, .8],
    # Q09 bukan darah Sunda
    [40.5, "boom", .2], [40.6, "sparkle", .14, .8], [42.6, "notif", .2], [43.04, "cheer", .12, 1.2],
    # Q10 tiga pelajaran
    [44.2, "clank", .14], [44.9, "crowd", .06, 1.5],
    # Q11 loyalitas: truk pindahan, jalur kembali
    [49.0, "pop", .12], [50.6, "horn", .1, .5], [50.7, "whoosh", .12, 1.6], [52.6, "riser", .12, 1.0],
    [53.6, "ding", .2],
    # Q12 identitas diadopsi
    [57.0, "flutter", .14, .8], [58.3, "crowd", .08, 2.0], [60.5, "notif", .2],
    # Q13 komunitas membalas
    [62.8, "sparkle", .14, .8], [63.9, "whoosh", .12, .5], [64.9, "whoosh", .12, .5], [65.0, "ticks", .08, 5.0],
    [67.8, "boom", .24], [67.85, "sparkle", .16, 1.0], [68.0, "cheer", .12, 1.5],
    # Q14 globe CTA: pin abu bertanda tanya berkedip
    [70.8, "whoosh", .2, 1.0], [71.5, "impact", .2], [72.5, "ticks", .12, 1.4], [72.55, "ding", .2],
    # Q15 follow
    [75.16, "whoosh", .22, 1.0], [75.2, "riser", .12, 1.0], [75.4, "sparkle", .18, 1.0], [75.9, "boom", .2],
]
rn = random.Random(5)
for t0, t1, n_ in ((32.8, 35.6, 8), (37.4, 39.8, 9), (41.3, 44.0, 7), (64.9, 70.6, 10)):     # hati beterbangan
    for k in range(n_):
        ev.append([round(t0 + (t1 - t0) * k / n_ + rn.uniform(0, .08), 3), "pop", .07])
for t0, t1, n_ in ((36.0, 37.6, 9), (67.8, 69.6, 7)):                                     # kilat kamera
    for k in range(n_):
        ev.append([round(t0 + (t1 - t0) * k / n_ + rn.uniform(0, .08), 3), "tick", .1])
for sid, t in TL:
    if sid not in CITY | GLOBE | {"Q04"}:
        ev.append([t + .1, "sparkle", .06, .9])
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/ps5_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX,", len(KEYS), "stamp")
