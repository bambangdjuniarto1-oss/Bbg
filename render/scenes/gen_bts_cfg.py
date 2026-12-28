"""buat render/scenes/bts.json + render/scenes/bts_sfx.json — "Tiga malam konser BTS di GBK" (BTS). Rumus 3K: KAIL
(3 malam, ±180.000 penonton, potensi omzet tiket ±Rp0,5 T) -> KEJUTAN (antrean war 540 ribu -> hampir 1 juta; tiket
Rp1,8 jt habis dalam menit; calo Rp30 jt untuk 2 tiket VIP, selisihnya nggak ke promotor) -> PELAJARAN (pajak hiburan
10% ±Rp50 M; uang muter ke hotel/ojol/makeup/pedagang; dampak > Rp600 M; karena ARMY) -> CTA (hari ke berapa, kota
mana? follow).

  python3 render/scenes/gen_bts_cfg.py [WORDS.json]
"""
import json
import random
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/bts_words.json"))
src = open("render/scenes_bts.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(S\d\d)", ([\d.]+)\)', src)]
END = float(re.search(r"END_T = ([\d.]+)", src).group(1))

CUES = [
    "**Tiga malam** konser BTS di **GBK.**",
    "Sekitar **180.000 penonton**",
    "dan potensi **omzet tiketnya**",
    "sekitar **setengah triliun** rupiah.",
    "Waktu **war tiket** hari pertama dibuka,",
    "yang ngantre lebih dari **540.000 orang.**",
    "Di war **hari ketiga,**",
    "antreannya malah tembus **hampir 1 juta.**",
    "Tiket **termurah 1,8 juta**",
    "**habis** dalam **hitungan menit.**",
    "Begitu barangnya **langka,**",
    "harganya **ikut lari.**",
    "Di tangan **calo,** tiket **VIP**",
    "sempat ditawarkan sampai **30 juta,**",
    "tapi **selisih** sebesar itu",
    "sama sekali **nggak masuk** ke kas promotor.",
    "Yang **menikmati** justru orang",
    "yang cuma **menang war.**",
    "Dari setiap **tiket resmi,**",
    "**10%** masuk ke **kas Jakarta**",
    "sebagai **pajak hiburan.**",
    "Jadi dari tiga malam ini",
    "ada sekitar **50 miliar**",
    "yang masuk ke **kas daerah.**",
    "Di luar stadion, uangnya **muter**",
    "ke **hotel, ojol, jasa makeup,**",
    "sampai **pedagang** di sekitar GBK,",
    "dan **Pemprov** memperkirakan",
    "**dampak ekonominya**",
    "lebih dari **600 miliar.**",
    "Semua itu terjadi bukan cuma",
    "karena **7 orang** di atas panggung,",
    "tapi karena **ARMY**",
    "yang **rela antre,** **menabung** berbulan-bulan",
    "dan datang dari **berbagai kota,**",
    "termasuk sekitar **30.000**",
    "dari **luar negeri.**",
    "**ARMY,** kamu nonton **hari ke berapa**",
    "dan datang dari **kota mana?**",
    "**Follow** biar nggak ketinggalan, fren.",
]


def norm(x):
    return re.sub(r"[^0-9a-z]", "", x.lower())


_cs, _i = [], 0
for c in CUES:
    tgt = norm(re.sub(r"\*\*", "", c))
    acc, j = "", _i
    while norm(acc) != tgt:
        assert j < len(WORDS) and len(norm(acc)) < len(tgt), (c, acc)
        acc += WORDS[j][2]
        j += 1
    _cs.append((j - _i, c))
    _i = j
CUES = _cs
assert _i == len(WORDS)
SUB_Y = 1700
SUBY = []
SUBS = []
i = 0
for k, (nw, txt) in enumerate(CUES):
    ws = WORDS[i:i + nw]
    plain = re.sub(r"\*\*", "", txt)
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
    ("S01", "**3 malam** konser BTS di GBK"),
    ("S02", "**±180.000** penonton"),
    ("S03", "War tiket **hari pertama**"),
    ("S04", "War **hari ketiga**"),
    ("S05", "Habis dalam **menit**"),
    ("S06", "Langka = **harga lari**"),
    ("S07", "Harga di **tangan calo**"),
    ("S08", "Yang untung: **pemenang war**"),
    ("S09", "Pajak hiburan **10%**"),
    ("S10", "**±Rp50 M** ke kas daerah"),
    ("S11", "Uangnya **muter**"),
    ("S12", "Dampak **> Rp600 M**"),
    ("S13", "Bukan cuma **7 orang**"),
    ("S14", "Semua karena **ARMY**"),
    ("S15", "Kamu nonton **hari ke berapa?**"),
    ("S16", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(3.66, 6.3, "**180.000**", "penonton dalam 3 malam (perkiraan Kemenpar)", style="gold",
         count=dict(t0=3.66, t1=4.6, frm=0, to=180000, fmt="{}")),
    hero(8.5, 10.5, "**±Rp0,5 T**", "potensi omzet tiket 3 malam"),
    hero(14.4, 16.2, "**540.570**", "orang antre war presale hari pertama (CNN Indonesia)", style="gold",
         count=dict(t0=14.4, t1=15.3, frm=0, to=540570, fmt="{}")),
    hero(46.0, 48.1, "**±Rp50 M**", "10% pajak hiburan x ±Rp500 M omzet tiket",
         count=dict(t0=46.0, t1=46.8, frm=0, to=50, fmt="±Rp{} M")),
    hero(57.85, 59.2, "**> Rp600 M**", "perkiraan Pemprov DKI (Disway, 13/11/2026)",
         count=dict(t0=57.85, t1=58.5, frm=0, to=600, fmt="> Rp{} M")),
    hero(68.65, 70.8, "**±30.000**", "penonton dari luar negeri (Kemenpar: 30.700 wisman)",
         count=dict(t0=68.65, t1=69.4, frm=0, to=30000, fmt="±{}")),
]
CARDS = []
COMMENTS = [dict(t=71.6, text="Day 1, dari Bandung! \U0001f49c", y=1180, cps=40),
            dict(t=72.2, text="Day 3 dong, jauh-jauh dari Surabaya", y=1330, cps=40),
            dict(t=72.8, text="Day 2, terbang dari Medan \u2708\ufe0f", y=1480, cps=40)]

KEYS = sorted({float(x) for x in re.findall(r"plate\([^\n]*?sid, ([\d.]+)", src)} |
              {float(x) for x in re.findall(r"(?:stamp_in|pop_in)\([^\n]*?fr\(sid, ([\d.]+)", src)} |
              {float(x) for x in re.findall(r"card\([^\n]*?sid, ([\d.]+)", src)})
ANCH = [.2, 3.5, 6.54, 11.04, 16.34, 19.71, 20.85, 23.25, 24.26, 25.2, 26.6, 28.29, 30.54, 34.13, 37.86, 39.3, 42.0,
        48.22, 49.5, 51.21, 56.25, 60.79, 62.78, 71.56, 73.25]
BIG = {t for t in KEYS if any(abs(t - a) < .12 for a in ANCH)}
PUNCH = [(t, 1.3 if t in BIG else .9) for t in KEYS]
for t in (4.6, 15.3, 19.71, 46.8, 58.5, 62.78):
    PUNCH.append((t, 1.6))
RED = {t for t in KEYS if any(abs(t - a) < .12 for a in (19.71, 23.25, 26.6, 28.29, 37.86))}
FLASH = [(t, .2 if t in BIG else .14, "r" if t in RED else "w") for t in KEYS if t in BIG]
FLASH += [(4.6, .22, "w"), (15.3, .22, "w"), (46.8, .22, "w"), (58.5, .25, "w"), (69.4, .22, "w")]
CHROMA = [(11.04, .25), (19.71, .3), (23.25, .3), (28.29, .3), (37.86, .25), (60.79, .25), (62.78, .3)]
PALE = [0, 0, "NONE"]

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city"))
scenes[-1]["cta"] = .3

cfg = dict(scenes=scenes, hero=HERO, cards=CARDS, comments=COMMENTS, comment_scene="S15", bisubs=SUBS, sub_y=SUB_Y,
           sub_style=dict(en_size=58, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/bts.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX: arena konser (riuh, sorak, ketukan)
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
for fn, tt_ in re.findall(r"(pop_in|stamp_in|wplate|plate|card)\([^\n]*?(?:fr\(sid, |sid, )([\d.]+)", src):
    t = float(tt_)
    if fn in ("pop_in", "card"):
        ev.append([t, "pop", .14])
    else:
        ev.append([t, "stamp", .22])
ev += [
    # S01 langit Jakarta -> GBK: dentum, sorak stadion dari jauh
    [0.0, "boom", .3], [0.0, "riser", .12, .8], [0.0, "bed", .06, 3.3], [1.2, "whoosh", .18, 1.4],
    [2.3, "cheer", .12, 1.2],
    # S02 dalam stadion: sorak 180.000, lightstick
    [3.28, "roar", .14, 3.0], [3.66, "ticks", .18, .9], [4.6, "impact", .3], [4.62, "bass_drop", .2, .8],
    [4.8, "sparkle", .14, 1.2], [6.54, "chant", .08, 3.6], [8.5, "cash", .18], [9.14, "impact", .24],
    # S03 war tiket: notifikasi, ketikan, ruang tunggu
    [10.62, "notif", .2], [10.9, "type", .12, 14], [12.2, "tick", .1], [13.0, "tick", .1], [14.4, "ticks", .18, .9],
    [15.3, "impact", .3], [15.32, "bass_drop", .2, .8], [15.0, "news", .16],
    # S04 hampir 1 juta
    [16.6, "news", .16], [17.0, "type", .1, 10], [18.84, "riser", .16, .9], [19.71, "boom", .32],
    [19.73, "bass_drop", .24, .9], [19.75, "glitch", .14, .3],
    # S05 tiket + SOLD OUT
    [20.6, "sparkle", .16, 1.0], [21.4, "cash", .16], [23.25, "stamp", .34], [23.27, "impact", .26],
    [24.26, "ticks", .2, 1.0],
    # S06 harga lari
    [25.2, "whoosh", .16, .5], [26.2, "riser", .18, 1.4], [27.4, "impact", .26],
    # S07 calo
    [27.83, "whoosh_low", .14, .5], [28.29, "glitch", .18, .4], [28.3, "impact", .24], [29.0, "paper", .14, .6],
    [30.54, "cash", .2], [30.6, "impact", .2], [31.44, "flutter", .12, 1.2], [34.13, "glitch", .18, .4],
    [34.15, "bass_drop", .18, .8],
    # S08 koin ke kantong calo
    [35.5, "news", .16], [35.6, "coins_pour", .2, 3.0], [37.86, "impact", .28], [37.88, "cash", .2],
    # S09 pajak 10%: koin ke Balai Kota
    [39.3, "whoosh", .18, 1.0], [40.0, "coins_pour", .16, 4.0], [40.56, "paper", .16, .6], [42.0, "ding", .2],
    # S10 tumpukan koin di Balai Kota
    [44.2, "whoosh", .14, .6], [44.4, "chain", .1, 3.0], [46.0, "ticks", .18, .8], [46.8, "boom", .3],
    [46.82, "bass_drop", .2, .8], [48.22, "ding", .2],
    # S11 hotel, ojol, makeup, pedagang
    [49.24, "whoosh", .18, .8], [51.21, "stamp", .26], [51.6, "whoosh", .14, .4], [51.82, "pop", .2], [52.1, "sparkle", .14, .6],
    [52.3, "shutter", .14], [53.11, "cash", .18], [53.5, "crowd", .06, 1.3],
    # S12 dampak ekonomi
    [54.83, "whoosh_low", .18, .8], [55.0, "news", .16], [56.25, "riser", .14, 1.6], [57.85, "ticks", .18, .7],
    [58.5, "boom", .32], [58.52, "bass_drop", .22, .9],
    # S13 panggung: sorak, kick, laser
    [59.32, "roar", .16, 3.0], [59.4, "drum", .14, 2.8], [60.79, "impact", .26], [61.6, "flash", .14],
    # S14 ARMY: chant + sorak
    [62.34, "chant", .14, 8.2], [62.78, "goal", .16, 2.0], [63.51, "pop", .14], [64.54, "coin", .14],
    [66.61, "whoosh", .14, .5], [66.9, "news", .14], [68.65, "ticks", .16, .8], [69.4, "impact", .26],
    [69.6, "cheer", .14, 1.4],
    # S15 kembang api + komentar
    [70.94, "boom", .22], [71.2, "sparkle", .18, 1.6], [71.6, "notif", .2], [71.65, "type", .1, 12],
    [72.2, "notif", .18], [72.8, "notif", .18], [72.0, "boom", .16], [73.1, "boom", .18], [73.25, "impact", .22],
    # S16 follow
    [73.97, "whoosh", .22, 1.0], [74.0, "riser", .12, 1.0], [74.4, "sparkle", .18, 1.0], [74.6, "boom", .22],
    [74.9, "cheer", .12, 1.4],
]
rn = random.Random(5)
for t0, t1, n_ in ((35.6, 38.6, 12), (40.0, 44.0, 14), (44.4, 47.6, 10)):                      # koin berdenting
    for k in range(n_):
        ev.append([round(t0 + (t1 - t0) * k / n_ + rn.uniform(0, .08), 3), "coin", .07])
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/bts_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX,", len(KEYS), "stamp")
