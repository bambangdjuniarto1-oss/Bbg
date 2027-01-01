"""buat render/scenes/ps6.json + render/scenes/ps6_sfx.json — "Persib 2026 dalam angka" (PS6). Rumus 3K: KAIL (3x juara beruntun,
peringkat 7 Asia di atas Al Nassr) -> KEJUTAN (55 laga, 6/6, bintang 5, 11 juta pengikut, 16 brand) -> PELAJARAN (prestasi + bobotoh =
brand menempel; tahun yang nggak selalu mulus) -> CTA (momen paling berkesan? follow).

  python3 render/scenes/gen_ps6_cfg.py [WORDS.json]
"""
import json
import random
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/ps6_words.json"))
src = open("render/scenes_ps6.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(S\d\d)", ([\d.]+)\)', src)]
END = float(re.search(r"END_T = ([\d.]+)", src).group(1))

CUES = [
    "Tahun **2026,**",
    "Persib jadi klub **pertama**",
    "di era **Liga Indonesia**",
    "yang juara **tiga kali beruntun.**",
    "Dan di **akhir tahun,**",
    "AFC menempatkan Persib",
    "di **peringkat 7 Asia**",
    "di atas klubnya",
    "**Cristiano Ronaldo.**",
    "Ini rekap **2026**",
    "**dalam angka**",
    "**55** pertandingan",
    "dalam setahun,",
    "**terbanyak** di antara klub Indonesia.",
    "**6 kemenangan** dari **6 laga**",
    "fase grup **ACL Two,**",
    "termasuk menaklukkan",
    "**FC Seoul 3-1.**",
    "dan **bintang kelima** di dada,",
    "**gelar terbanyak**",
    "di era **Liga Indonesia.**",
    "Di **luar lapangan,**",
    "angkanya juga **ikut naik.**",
    "Pengikut **Instagram** Persib",
    "tembus **11 juta,**",
    "**nomor 2** di Asia,",
    "dan musim ini **16 brand**",
    "ikut **menempel** di jersey,",
    "**6** di antaranya",
    "**pendatang baru.**",
    "**Prestasi** yang konsisten,",
    "ditambah **bobotoh**",
    "yang nggak pernah **berhenti bersuara,**",
    "itulah yang bikin **brand**",
    "mau **ikut menempel.**",
    "Tahun ini juga",
    "**nggak selalu mulus.**",
    "**Bojan Hodak** pergi,",
    "**pelatih baru** datang,",
    "dan Persib menutup tahun",
    "di **posisi 4,**",
    "tertinggal **7 poin**",
    "dengan **1 laga tunda.**",
    "Tapi, tim yang sama",
    "baru saja jadi **klub terbaik**",
    "**Asia Tenggara** versi AFC.",
    "Jadi **2027**",
    "masih **terbuka lebar.**",
    "**Bobotoh,** momen Persib 2026",
    "yang **paling berkesan**",
    "buat kamu **yang mana?**",
    "Tulis di **komen.**",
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
SUBY = [(42.6, 46.5, 1370)]  # adegan bobotoh: di atas spanduk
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


# judul tiap adegan sudah berupa teks 3D di dalam gambar, jadi bubble dikosongkan
S = [f"S{i:02d}" for i in range(1, 23)]
HERO, CARDS = [], []
COMMENTS = [dict(t=70.75, text="Waktu ngalahin FC Seoul di GBLA!", y=1160, cps=44), dict(t=71.25, text="Konvoi juara, merinding", y=1310, cps=44)]
KEYS = sorted({float(x) for x in re.findall(r"\bpop\(\w+, ([\d.]+)", src) if 0 < float(x) < END} | {float(x) for x in re.findall(r"(?:shake|flash)\(([\d.]+)", src)})
BIGT = [1.84, 5.20, 9.24, 10.06, 13.66, 17.08, 21.96, 24.97, 27.95, 35.78, 38.42, 41.68, 44.52, 48.0, 52.0, 55.04, 56.16, 61.04, 63.9, 68.96, 72.16]
BIG = {t for t in KEYS if any(abs(t - a) < .1 for a in BIGT)}
PUNCH = [(t, 1.25 if t in BIG else .7) for t in KEYS]
FLASH = [(t, .16 if t in BIG else .08, "r" if 51.9 < t < 56.3 else "w") for t in KEYS if t in BIG] + [(t, .14, "w") for _, t in TL[1:]]
CHROMA = [(t, .25) for t in (5.20, 10.06, 17.08, 24.97, 35.78, 52.0, 56.16, 61.04, 72.16)]
scenes = [dict(id=s, bubble="", labels=[], tilt=0, theme="city", bloom=.06, header=0) for s in S]
scenes[-1]["cta"] = .3
cfg = dict(scenes=scenes, hero=HERO, cards=CARDS, comments=COMMENTS, comment_scene="S21", bisubs=SUBS, sub_y=SUB_Y, sub_style=dict(en_size=58, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=[0, 0, "NONE"]), keywords=[])
json.dump(cfg, open("render/scenes/ps6.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX: stadion (padat, tiap angka punya bunyi)
ev = []
for sid, t in TL[1:]:
    ev += [[t - .28, "whoosh" if int(sid[1:]) % 2 else "whoosh_low", .22, .55], [t, "impact", .10]]
for t in KEYS:
    ev += [[t, "pop", .13], [t - .16, "swoosh", .09, .3]]
def kembang(t, g=.16):
    return [[t - .5, "whistle", g * .22], [t, "boom", g], [t + .12, "sparkle", g * .8, 1.1]]
ev += [
    # S01 terbang ke stadion
    [0.0, "boom", .34], [0.0, "whoosh", .26, 1.5], [0.02, "roar", .16], [0.34, "impact", .28], [0.36, "bass_drop", .22, .8], [0.9, "heli", .05, 1.4], [1.82, "stamp", .28], [1.84, "cheer", .20, 2.2], [2.6, "drum", .10, 1.6], [4.0, "riser", .16, .8],
    # S02 tiga piala
    [4.41, "stamp", .30], [4.42, "ding", .2], [4.74, "stamp", .32], [4.75, "ding", .22], [5.20, "stamp", .40], [5.21, "bass_drop", .26, .8], [5.22, "goal", .18], [5.25, "sparkle", .2, .9],
    # S03 papan peringkat
    [6.2, "scan", .12, 1.0], [7.0, "clank", .2], [7.34, "tick", .2], [7.46, "clank", .2], [7.8, "tick", .2], [7.9, "clank", .2], [8.24, "tick", .2], [8.4, "drum", .14, .8], [9.05, "riser", .2, .8], [9.24, "impact", .42], [9.26, "bass_drop", .26, .8], [9.3, "cheer", .2, 1.6], [9.35, "ding", .24],
    # S04 menindih peringkat 8
    [9.78, "whoosh_low", .26, .3], [10.06, "clank", .34], [10.06, "impact", .42], [10.08, "glass", .14], [10.3, "crowd", .12, 1.8], [11.26, "stamp", .34], [11.28, "bass_drop", .2, .7], [11.3, "roar", .14],
    # S05 rekap dalam angka
    [12.2, "star", .14], [12.4, "ping", .12], [12.6, "ping", .12, 1480], [12.8, "ping", .12, 1976], [13.0, "ping", .12, 1480], [13.2, "ping", .12, 2093], [13.4, "ping", .12, 2349], [13.62, "riser", .22, 1.0], [13.66, "impact", .42], [13.68, "boom", .30], [13.7, "sparkle", .2, 1.2], [14.96, "stamp", .32], [14.98, "ding", .2],
    # S06 55 bola jatuh + penghitung
    [15.9, "ticks", .22, 1.15], [15.94, "drum", .18, 1.2], [17.06, "ding", .28], [17.08, "impact", .40], [17.1, "bass_drop", .26, .8], [18.0, "paper", .2, .4], [18.2, "stamp", .22], [18.74, "cheer", .18, 1.6], [19.9, "drum", .10, .8],
    # S07 enam kemenangan
    *[[20.96 + i * .16, "ding", .20] for i in range(6)], *[[20.96 + i * .16, "clank", .12] for i in range(6)], [21.94, "impact", .40], [21.96, "bass_drop", .26, .8], [21.98, "goal", .18], [22.9, "stamp", .26], *kembang(22.0), *kembang(23.3),
    # S08 gol ke gawang Seoul
    [24.28, "tock", .34], [24.3, "whoosh", .28, .65], [24.5, "crowd", .14, .6], [24.95, "flutter", .3, .4], [24.97, "impact", .42], [24.98, "goal", .32], [25.0, "roar", .24], [25.02, "bass_drop", .24, .8], [25.5, "whistle", .10], [25.9, "shutter", .24], [25.92, "flash", .14], *kembang(25.9, .12),
    # S09 lima bintang
    *[[27.34 + i * .14, "star", .24] for i in range(4)], *[[27.34 + i * .14, "clank", .10] for i in range(4)], [27.9, "riser", .2, .7], [27.94, "impact", .42], [27.95, "star", .34], [27.97, "sparkle", .26, 1.3], [28.0, "cheer", .18, 1.6], *[[29.1 + i * .16, "tick", .22] for i in range(5)], [29.5, "stamp", .28], [30.2, "stamp", .24],
    # S10 batang naik
    *[[31.75 + i * .2, "swoosh", .20, .3] for i in range(6)], *[[31.78 + i * .2, "ping", .14, 880 * 1.12 ** i] for i in range(6)], [32.56, "stamp", .3], [32.7, "ding", .22], [32.9, "cheer", .12, 1.0],
    # S11 Instagram 11 juta
    [34.08, "notif", .28], [34.4, "pop", .16], [34.7, "notif", .18], [34.95, "pop", .16], [35.1, "ticks", .2, .65], [35.76, "impact", .40], [35.78, "bass_drop", .26, .8], [35.8, "sparkle", .22, 1.1], [35.82, "cheer", .16, 1.4], [36.64, "stamp", .30], [37.0, "notif", .16],
    # S12 brand menempel satu-satu
    [38.40, "impact", .32], *[[38.66 + i * .085, "sticker", .22] for i in range(16)], [39.5, "stamp", .24],
    # S13 enam pendatang baru
    *[[40.80 + i * .12, "ding", .18] for i in range(6)], *[[40.80 + i * .12, "sticker", .2] for i in range(6)], [41.66, "stamp", .34], [41.68, "sparkle", .2, 1.0],
    # S14 tribun bobotoh
    [42.7, "shutter", .24], [42.72, "flash", .14], [43.34, "stamp", .24], [43.6, "chant", .14], [43.9, "drum", .22, 2.6], [44.3, "roar", .22], [44.5, "stamp", .32], [44.52, "bass_drop", .2, .7], [44.6, "horn", .10], [45.0, "chant", .18], [45.5, "horn", .08], [45.9, "flash", .16], [45.9, "sizzle", .10, .8],
    # S15 magnet
    [46.6, "clank", .28], [46.62, "scan", .18, 1.2], *[[47.37 + i * .07, "clank", .13] for i in range(16)], [48.0, "impact", .34], [48.02, "bass_drop", .22, .7],
    # S16 hujan, petir
    [48.9, "sizzle", .14, 2.4], [49.28, "boom", .40], [49.3, "whoosh_low", .2, 1.0], [50.2, "glitch", .22, .35], [50.21, "boom", .32], [51.2, "sizzle", .14, 2.4], [51.42, "shutter", .22], [51.5, "heartbeat", .2], [52.0, "boom", .42], [52.1, "whoosh", .3, .5], [52.3, "door", .2], [52.6, "whoosh", .24, .3], [52.84, "stamp", .34], [52.86, "flash", .16], [53.1, "shutter", .16],
    # S17 klasemen
    [53.6, "sizzle", .12, 2.6], [53.84, "clank", .2], [54.04, "clank", .2], [54.24, "clank", .2], [55.04, "stamp", .36], [55.05, "impact", .30], [56.14, "glitch", .22, .3], [56.16, "boom", .42], [56.2, "sizzle", .10, 2.4], [57.24, "stamp", .28], [57.5, "tock", .18], [57.9, "tock", .18], [58.3, "riser", .22, 1.0],
    # S18 terbaik Asia Tenggara
    [58.76, "sparkle", .2, 1.2], [58.8, "crowd", .14, 3.4], [59.54, "clank", .18], [59.79, "clank", .18], [60.04, "clank", .18], [60.84, "stamp", .36], [60.86, "cheer", .18, 1.5], [61.02, "impact", .40], [61.04, "bass_drop", .28, .9], [61.05, "goal", .22], [61.1, "sparkle", .24, 1.3], *kembang(61.4), *kembang(62.0), *kembang(62.4, .12),
    # S19 gerbang 2027
    [62.9, "heartbeat", .22], [63.3, "door", .34], [63.35, "ship_horn", .08], [63.4, "whoosh_low", .3, 1.3], [63.9, "impact", .38], [63.92, "bass_drop", .26, .9], [64.2, "roar", .22], [64.54, "stamp", .3], [64.6, "cheer", .18, 1.2], *kembang(64.3), *kembang(64.9),
    # S20 galeri momen
    *[[65.7 + i * .62, "shutter", .18] for i in range(8)], *[[65.72 + i * .62, "paper", .10, .3] for i in range(8)], [65.7, "crowd", .10, 4.6], [68.5, "stamp", .24], [68.94, "stamp", .34], [68.96, "bass_drop", .22, .7], [70.1, "ding", .2], [70.3, "riser", .14, .6],
    # S21 komen
    [70.68, "stamp", .26], [70.75, "notif", .26], [70.8, "type", .14, 14], [71.25, "notif", .24], [71.3, "type", .12, 12], [71.9, "riser", .2, .8],
    # S22 penutup kembang api
    [72.14, "boom", .36], [72.16, "stamp", .34], [72.18, "bass_drop", .26, .9], [72.2, "roar", .24], [73.0, "whoosh", .22, 2.0], [73.3, "chant", .16], *[x for i in range(1, 12) for x in kembang(72.5 + i * .29, .13)], [75.4, "impact", .3],
]
ev.sort(key=lambda e: e[0])
ev = [[max(0, round(e[0], 3))] + e[1:] for e in ev]
json.dump(ev, open("render/scenes/ps6_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX,", len(KEYS), "hentakan")
