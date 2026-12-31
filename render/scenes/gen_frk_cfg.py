"""buat render/scenes/frk.json + render/scenes/frk_sfx.json — "Meme Freekitiw, Sule, dan hak potret" (FRK). Rumus 3K: KAIL
(wajah Sule di mana-mana, dapat Rp0) -> KEJUTAN (foto Ini Talkshow 2019 jadi meme; iklan paling murah; yang ketiban rezeki
Ozy) -> PELAJARAN (gratis buat UMKM, brand besar wajib izin tertulis, UU Hak Cipta Pasal 12) -> CTA (captionnya apa? follow).

  python3 render/scenes/gen_frk_cfg.py [WORDS.json]
"""
import json
import random
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/frk_words.json"))
src = open("render/scenes_frk.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(S\d\d)", ([\d.]+)\)', src)]
END = float(re.search(r"END_T = ([\d.]+)", src).group(1))

CUES = [
    "**Wajah Sule** sekarang ada **di mana-mana.**",
    "dari **stiker WhatsApp,**",
    "**promosi jualan,**",
    "sampai **logo usaha,**",
    "tapi Sule sendiri **ngaku**",
    "nggak dapat duit **sepeser pun.**",
    "Fotonya diambil dari acara",
    "**Ini Talkshow** tahun **2019,**",
    "lalu **diedit netizen,**",
    "sebagian **pakai AI,**",
    "jadi meme **Freekitiw,**",
    "pelesetan dari jargon **prikitiw.**",
    "Mulai ramai di **Threads**",
    "sejak **10 Desember.**",
    "Dan dalam **beberapa minggu,**",
    "pelaku **UMKM** ramai-ramai",
    "memakainya **buat jualan.**",
    "Buat UMKM, ini iklan",
    "**paling murah** sepanjang tahun.",
    "Nggak perlu **bayar endorse,**",
    "cukup pakai **wajah** yang semua orang",
    "sudah kenal,",
    "dan orang langsung **berhenti scroll.**",
    "Yang lucu, yang **ketiban rezeki,**",
    "justru **orang lain.**",
    "**Ozy Syahputra** bilang,",
    "orderan manggungnya **naik**",
    "gara-gara **meme ini,**",
    "padahal kabarnya di foto itu",
    "Sule memang lagi",
    "**menirukan gaya Ozy,**",
    "Sule sendiri **santai.**",
    "Katanya **UMKM** boleh pakai **gratis,**",
    "tapi kalau **perusahaan besar**",
    "masa iya **nggak mikir.**",
    "Dan Sule **ada benarnya**",
    "karena menurut **Undang-Undang Hak Cipta,**",
    "memakai **potret orang**",
    "untuk **iklan komersial,**",
    "butuh **persetujuan tertulis**",
    "dari **orangnya.**",
    "Artinya, **restu Sule** ke UMKM",
    "itu bentuk **kebaikan,**",
    "**bukan celah hukum**",
    "dan **brand besar** jelas",
    "nggak bisa numpang **tanpa izin.**",
    "Kalau **jualanmu** dikasih meme Freekitiw,",
    "**captionnya apa?**",
    "Tulis di **komen.**",
    "**Follow** biar nggak ketinggalan fren.",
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


# bubble kosong = kartu 3D di adegan itu sudah memuat judulnya sendiri
S = [
    ("S01", "Wajah **Sule** di mana-mana"),
    ("S02", ""),
    ("S03", ""),
    ("S04", ""),
    ("S05", ""),
    ("S06", ""),
    ("S07", ""),
    ("S08", "**UMKM** langsung gerak"),
    ("S09", ""),
    ("S10", ""),
    ("S11", ""),
    ("S12", "Yang ketiban rezeki **orang lain**"),
    ("S13", "Orderan **Ozy** naik"),
    ("S14", "Sule cuma **menirukan Ozy**"),
    ("S15", ""),
    ("S16", ""),
    ("S17", ""),
    ("S18", "Kebaikan, **bukan celah hukum**"),
    ("S19", ""),
    ("S20", "**Follow** biar nggak ketinggalan"),
]

HERO = []
CARDS = []
COMMENTS = [dict(t=80.3, text="Beli 2 Freekitiw es teh \U0001f602", y=1240, cps=40),
            dict(t=81.2, text="Laundry 3 kilo, Freekitiw wangi", y=1390, cps=40)]

KEYS = sorted({float(x) for x in re.findall(r"\bpop\(\w+, ([\d.]+)", src) if 0 < float(x) < END and float(x) != 69} |
              {float(x) for x in re.findall(r"(?:shake|flash)\(([\d.]+)", src)})
ANCH = [.02, 7.62, 8.52, 13.5, 15.06, 17.24, 18.6, 23.4, 30.72, 34.3, 35.6, 39.4, 47.7, 57.9, 62.62, 67.5, 72.6, 74.4, 77.0, 81.64, 82.74]
BIG = {t for t in KEYS if any(abs(t - a) < .12 for a in ANCH)}
PUNCH = [(t, 1.3 if t in BIG else .8) for t in KEYS]
RED = {t for t in KEYS if any(abs(t - a) < .12 for a in (34.3, 62.62, 67.5, 74.4, 77.0))}
FLASH = [(t, .18 if t in BIG else .10, "r" if t in RED else "w") for t in KEYS if t in BIG]
FLASH += [(t, .16, "w") for _, t in TL[1:]]
CHROMA = [(7.62, .25), (17.24, .3), (18.6, .25), (34.3, .3), (39.4, .3), (62.62, .3), (77.0, .25), (82.74, .3)]
PALE = [0, 0, "NONE"]

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city", bloom=.08, header={"S01": .3, "S08": .3, "S12": .25, "S13": .15, "S14": .15, "S18": .25, "S20": .3}.get(sid, 0)))
scenes[-1]["cta"] = .3

cfg = dict(scenes=scenes, hero=HERO, cards=CARDS, comments=COMMENTS, comment_scene="S19", bisubs=SUBS, sub_y=SUB_Y,
           sub_style=dict(en_size=58, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/frk.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX: pasar malam, meme, palu hakim (padat)
ev = []
for sid, t in TL[1:]:
    ev.append([t - .28, "whoosh" if int(sid[1:]) % 2 else "whoosh_low", .22, .55])
    ev.append([t, "impact", .10])
for t in KEYS:
    ev.append([t, "pop", .16])
    ev.append([t - .16, "swoosh", .10, .3])
ev += [
    # S01 terbang di atas Bundaran HI
    [0.0, "boom", .32], [0.0, "whoosh", .24, 1.4], [0.05, "crowd", .08, 1.8], [0.5, "horn", .05], [0.9, "car", .08], [1.25, "riser", .12, .7],
    # S02 stiker WA, jualan, logo
    [1.56, "notif", .24], [1.96, "notif", .18], [2.26, "sticker", .22], [2.6, "type", .10, 6], [3.06, "cash", .22], [3.36, "coin", .16], [3.94, "stamp", .28], [4.0, "sparkle", .16, 1.0],
    # S03 Rp0
    [5.42, "news", .2], [5.45, "paper", .18, .6], [6.3, "ticks", .16, 1.2], [7.5, "glitch", .16, .3], [7.62, "impact", .34], [7.64, "bass_drop", .26, .8], [7.9, "coin", .16], [8.05, "coin", .10],
    # S04 studio 2019: jepretan, tawa penonton
    [8.52, "shutter", .26], [8.63, "flash", .16], [8.74, "shutter", .2], [8.85, "shutter", .16], [8.96, "flash", .12], [9.4, "crowd", .08, 4.6], [11.3, "cheer", .13, 1.6], [12.24, "drum", .10, 1.0], [13.5, "stamp", .28], [13.52, "ding", .2],
    [14.2, "riser", .14, .8],
    # S05 edit + AI
    [15.06, "scan", .16, 1.0], [15.5, "type", .16, 12], [15.7, "sticker", .22], [15.98, "sticker", .22], [16.26, "sticker", .22], [16.9, "tick", .2], [17.24, "glitch", .26, .4], [17.26, "sparkle", .2, 1.0], [18.5, "riser", .18, .8],
    # S06 FREE + PRIKITIW
    [18.62, "impact", .26], [18.95, "boom", .34], [18.97, "bass_drop", .24, .8], [19.0, "cheer", .16, 1.6], [19.75, "whistle", .10], [20.9, "stamp", .26], [21.1, "ding", .16],
    # S07 Threads
    [21.94, "notif", .24], [22.3, "notif", .16], [22.64, "ping", .16], [23.0, "ticks", .14, .4], [23.4, "stamp", .32], [23.42, "impact", .24], [24.1, "notif", .14], [24.3, "notif", .14],
    # S08 pasar UMKM
    [24.8, "crowd", .10, 3.9], [25.2, "sizzle", .10, 2.0], [25.8, "motor", .07], [26.3, "ding", .12], [26.8, "cash", .18], [27.3, "coin", .14], [27.5, "coin", .12], [28.1, "cash", .18],
    # S09 biaya iklan Rp0
    [28.8, "sizzle", .10, 2.4], [29.4, "crowd", .06, 3.6], [30.5, "tick", .2], [30.72, "impact", .3], [30.74, "bass_drop", .22, .7], [31.2, "cash", .22], [31.5, "ding", .2], [32.3, "sparkle", .14, 1.0],
    # S10 tanpa endorse
    [33.6, "paper", .22, .7], [34.3, "stamp", .4], [34.32, "impact", .3], [34.36, "paper", .16, .4], [35.1, "whoosh_low", .2, .5], [35.6, "boom", .28], [35.62, "crowd", .12, 2.6], [36.8, "shutter", .18], [37.1, "shutter", .16], [37.4, "flash", .14],
    # S11 stop scroll
    [38.55, "swoosh", .22, .25], [38.75, "swoosh", .22, .25], [38.95, "swoosh", .22, .25], [39.15, "swoosh", .22, .25], [39.4, "glitch", .24, .3], [39.42, "impact", .34], [39.44, "bass_drop", .24, .7],
    # S12 rezeki pindah ke Ozy
    [40.6, "sparkle", .14, .8], [41.2, "coins_pour", .22, 1.8], [42.1, "cash", .22], [42.64, "ding", .22], [42.7, "whistle", .06],
    # S13 panggung Ozy
    [43.55, "cheer", .18, 2.0], [43.6, "drum", .14, 2.4], [44.6, "crowd", .10, 3.0], [45.2, "tick", .16], [45.4, "pop", .2], [45.65, "pop", .2], [45.9, "pop", .2], [46.05, "riser", .14, .8], [46.1, "boom", .24], [46.3, "cash", .2], [47.0, "flash", .12],
    # S14 meniru gaya Ozy
    [47.7, "shutter", .22], [48.74, "shutter", .2], [49.4, "pop", .2], [50.55, "ding", .22], [51.1, "sparkle", .16, .8], [51.4, "cheer", .12, .9],
    # S15 gratis untuk UMKM
    [52.3, "whoosh", .16, .6], [53.0, "cheer", .10, 1.4], [54.5, "sparkle", .14, 1.0], [55.4, "stamp", .28], [56.0, "cheer", .18, 1.4], [56.3, "cash", .18], [56.32, "bass_drop", .18, .7],
    # S16 perusahaan besar
    [57.04, "boom", .26], [57.9, "news", .16], [58.3, "tick", .16], [58.75, "tick", .18], [59.2, "tick", .2], [59.56, "glitch", .18, .3], [59.6, "ding", .12],
    # S17 hukum
    [60.34, "paper", .24, .7], [61.0, "heartbeat", .14], [62.62, "impact", .42], [62.64, "boom", .30], [62.9, "stamp", .26], [64.5, "type", .10, 12], [66.0, "tick", .16], [66.75, "paper", .2, .5], [66.9, "paper", .22, .7], [67.52, "stamp", .36],
    [68.55, "stamp", .44], [68.57, "impact", .3], [69.8, "ding", .16],
    # S18 kebaikan vs celah hukum
    [70.9, "crowd", .06, 3.2], [72.6, "sparkle", .22, 1.2], [72.62, "cheer", .14, 1.2], [74.4, "glitch", .22, .35], [74.42, "impact", .28], [75.2, "whoosh", .24, .5], [75.22, "boom", .22], [77.0, "stamp", .42], [77.02, "boom", .34],
    [77.04, "bass_drop", .24, .8], [78.3, "siren", .05, .9], [78.8, "stamp", .26],
    # S19 captionnya apa
    [79.6, "sticker", .2], [80.3, "notif", .22], [80.35, "type", .12, 12], [81.2, "notif", .2], [81.25, "type", .12, 12], [81.64, "ding", .24], [81.66, "bass_drop", .18, .6], [82.0, "crowd", .08, 1.0], [82.3, "riser", .16, .6],
    # S20 penutup di langit Jakarta
    [82.74, "boom", .32], [82.76, "bass_drop", .22, .8], [83.22, "pop", .24], [83.24, "cheer", .18, 2.0], [83.7, "sparkle", .18, 1.2], [84.2, "sparkle", .16, 1.0], [84.0, "whoosh", .16, 1.6], [85.5, "impact", .28], [85.55, "whistle", .06],
]
ev.sort(key=lambda e: e[0])
ev = [[max(0, round(e[0], 3))] + e[1:] for e in ev]
json.dump(ev, open("render/scenes/frk_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX,", len(KEYS), "hentakan")
