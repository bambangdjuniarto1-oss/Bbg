"""buat render/scenes/hdh.json + render/scenes/hdh_sfx.json — "Hadiah juara Persib Rp10,5 miliar belum dibayar".
Rumus 3K: KORBAN (Rp10,5 M hadiah juara 2025/26 > 180 hari belum dibayar, padahal bobotoh > 16 sponsor) ->
KEJUTAN (alasan I.League: sponsor belum setor + somasi; padahal BRI sudah lunas; counterparty risk: yang tanda
tangan I.League, bukan Persib; janji pasti, dana tidak; liga profesional mengunci dana; bukan pertama kali — 2018)
-> KAIL (Rp10,5 M diparkir 6 bulan = ~Rp300 jt = 250 jersey hilang) -> CTA (SETUJU/NGGAK + follow, teaser part 3).
Warna overlay tegas: emas, merah, hijau, biru (tanpa pink/ungu).

  python3 render/scenes/gen_hdh_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/hdh_words.json"))
src = open("render/scenes_hdh.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(H\d\d)", ([\d.]+)\)', src)]
T0 = dict(TL)
CITY = set(re.search(r"CITY = \{([^}]*)\}", src).group(1).replace('"', "").replace(" ", "").split(","))

CUES = [
    (2, "**Rp10,5 miliar**."),
    (5, "Hadiah **juara Persib** yang udah"),
    (7, "lebih dari **180 hari** belum juga **dibayar**,"),
    (3, "padahal **kamu**, **bobotoh**,"),
    (4, "bayar Persib lebih besar"),
    (4, "dari **16 sponsornya** digabung."),
    (3, "Alasan **operator liga**,"),
    (1, "**I.League**,"),
    (7, "ada **sponsor** yang **belum menyetor** dana hadiah,"),
    (5, "dan mereka udah kirim **somasi**."),
    (4, "Padahal **sponsor utama** liganya,"),
    (1, "**BRI**,"),
    (4, "udah **melunasi** seluruh kewajibannya."),
    (3, "Di dunia bisnis,"),
    (5, "kondisi ini namanya **counterparty risk**,"),
    (4, "risiko **gagal bayar** mitra."),
    (5, "Yang **tanda tangan** kontrak sama"),
    (4, "sponsor itu **operator liga**,"),
    (2, "**bukan Persib**,"),
    (7, "jadi risikonya harusnya **ditanggung yang tanda tangan**."),
    (2, "Masalah keduanya,"),
    (3, "janji hadiahnya **pasti**,"),
    (5, "tapi sumber uangnya **nggak pasti**."),
    (5, "Di liga yang dikelola **profesional**,"),
    (4, "uang hadiah biasanya **dikunci**"),
    (6, "di **rekening khusus** sejak **awal musim**."),
    (5, "Dan ini **bukan pertama kali**."),
    (3, "**8 tahun lalu**,"),
    (6, "operator liga juga **telat bayar subsidi**"),
    (5, "klub dengan **alasan yang sama**,"),
    (5, "ada **mitra** yang **belum bayar**."),
    (4, "Kalau **Rp10,5 miliar** itu"),
    (4, "diparkir dengan **bunga 6%**,"),
    (7, "selama **6 bulan** nilainya sekitar **Rp300 juta**,"),
    (3, "setara **250 jersey**"),
    (6, "versi pemain yang **hilang begitu aja**."),
    (2, "Menurut **kamu**,"),
    (5, "uang hadiah liga harus **dikunci**"),
    (6, "di **rekening khusus** dari **awal musim**?"),
    (6, "Tulis **SETUJU** atau **NGGAK** di komentar."),
    (4, "Terus **follow** akun ini,"),
    (6, "karena di **part 3** kita bedah"),
    (5, "rencana Persib **melantai di bursa**,"),
    (7, "kapan kamu bisa punya **saham klubmu** sendiri."),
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


def lb(anchor, title, t, color="blue", sub="", lift=60, until=None, dy=0):
    d = dict(anchor=anchor, title=title, sub=sub, color=color, t=t, lift=lift)
    if dy:
        d["dy"] = dy
    if until is not None:
        d["until"] = until
    return d


def hero(t0, t1, text, sub="", count=None, style="gold", size=104, y=1480):
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y)
    if count:
        d["count"] = count
    return d


S = [
    ("H01", "Hadiah juara **Rp10,5 M**", []),
    ("H02", "**180+ hari** belum dibayar", []),
    ("H03", "Bobotoh > **16 sponsor**", [lb("BUS", "PAWAI JUARA 2025/26", 7.6, "blue", "Jl. Asia Afrika, Bandung", 50)]),
    ("H04", "Alasan **I.League**", [lb("FE", "FERRY PAULUS", 13.3, "red", "Direktur Utama I.League", 30)]),
    ("H05", "Sponsor **belum setor**", []),
    ("H06", "I.League kirim **somasi**", []),
    ("H07", "**BRI** sudah lunas", []),
    ("H08", "Klarifikasi resmi **I.League**", []),
    ("H09", "**Counterparty risk**", []),
    ("H10", "Siapa yang **tanda tangan**?", []),
    ("H11", "Risiko = **penanda tangan**", []),
    ("H12", "Janji pasti, **dana tidak**", []),
    ("H13", "Liga profesional: **dana dikunci**", []),
    ("H14", "**Bukan pertama kali**", []),
    ("H15", "2018 & 2026: **alasan sama**", []),
    ("H16", "Kalau diparkir: **bunga 6%**", []),
    ("H17", "= **250 jersey** hilang", []),
    ("H18", "Harus **dikunci** dari awal?", []),
    ("H19", "**SETUJU** atau **NGGAK**?", []),
    ("H20", "Part 3: Persib **ke bursa**", []),
]

HERO = [
    hero(0.12, 2.6, "Rp**10,5** miliar", "hadiah juara Super League 2025/26", style="gold", size=128),
    hero(4.35, 7.0, "**180+** hari", "hadiah juara belum dibayar", dict(t0=4.35, t1=5.3, frm=0, to=180, fmt="{}+"),
         style="red", size=124),
    hero(9.0, 12.3, "> **16** sponsor", "bobotoh bayar lebih dari gabungan sponsor", style="blue",
         size=112),
    hero(55.1, 59.25, "+Rp**300** juta", "bunga 6% x 6 bulan dari Rp10,5 miliar", dict(t0=55.1, t1=56.2, frm=0, to=300,
                                                                                  fmt="{}"), style="gold", size=112),
    hero(60.3, 64.2, "= **250** jersey", "versi pemain Rp1.191.919 • hilang begitu aja", dict(t0=60.3, t1=61.3, frm=0,
                                                                                       to=250, fmt="{}"),
         style="red", size=116),
]

COMMENTS = [dict(t=70.6, text="SETUJU! kunci dari awal", y=1400),
            dict(t=71.5, text="SETUJU, cukup 2018 aja", y=1550),
            dict(t=72.4, text="NGGAK, percaya operator", y=1700)]

PUNCH = [(0.05, .8), (1.95, .5), (2.70, .5), (4.40, .8), (5.20, .4), (7.10, .4), (8.20, .5), (11.0, .6), (12.40, .4),
         (13.0, .6), (15.12, .4), (16.60, .9), (17.78, .4), (18.62, 1.1), (19.35, .4), (21.20, .9), (22.95, .8),
         (24.20, .4), (25.70, .6), (28.15, 1.0), (29.95, .4), (30.70, .4), (31.90, .4), (33.40, .8), (35.05, 1.1),
         (36.75, .4), (37.75, .6), (39.10, .8), (40.48, .4), (44.20, .9), (44.50, .6), (46.20, .4), (48.40, .9),
         (49.45, .4), (51.60, .6), (52.25, .5), (53.95, .4), (55.10, .8), (56.60, .5), (59.38, .9), (60.40, .5),
         (62.80, .9), (64.35, .5), (66.40, .6), (68.00, .4), (68.50, .7), (69.35, .7), (70.40, .4), (72.00, .6),
         (74.20, .5)]
FLASH = [(0.05, .2, "w"), (4.40, .18, "r"), (16.60, .16, "r"), (18.62, .22, "r"), (21.20, .16, "w"), (28.15, .2, "r"),
         (35.05, .22, "r"), (44.20, .18, "w"), (48.40, .2, "r"), (59.38, .16, "w"), (62.80, .2, "r")]
CHROMA = [(0.05, .3), (18.62, .35), (28.15, .35), (35.05, .3), (48.40, .35), (62.80, .3)]
PALE = [0, 0, "NONE"]

scenes = []
for sid, bub, labels in S:
    t0 = T0[sid]
    for l_ in labels:
        l_["t"] = round(l_["t"] - t0, 3)
        if "until" in l_:
            l_["until"] = round(l_["until"] - t0, 3)
    scenes.append(dict(id=sid, bubble=bub, labels=labels, tilt=0, theme="city" if sid in CITY else "neon"))

cfg = dict(scenes=scenes, hero=HERO, comments=COMMENTS, comment_scene="H20", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/hdh.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat: tiap animasi berbunyi.
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
ev += [
    # KORBAN: trofi + foto juara, berita, pawai
    [0.0, "boom", .3], [0.05, "goal", .22, 2.4], [0.1, "sparkle", .22, .9], [0.3, "pop", .16], [0.5, "pop", .16],
    [0.7, "pop", .16], [0.9, "pop", .16], [1.1, "pop", .16], [1.95, "cash", .26],
    [2.70, "news", .24], [3.30, "news", .2], [3.90, "news", .2], [4.30, "riser", .26, .6], [4.40, "impact", .28],
    [4.55, "ticks", .18, .9], [5.20, "news", .2], [5.85, "news", .2], [6.6, "clank", .18],
    [7.1, "roar", .26, 2.6], [7.3, "drum", .22, 3.0], [8.2, "cheer", .24, 1.8], [10.0, "horn", .12],
    [10.8, "roar", .2, 1.6], [11.0, "impact", .2],
    # I.League & Ferry
    [12.5, "riser", .2, .5], [13.0, "pop", .24], [13.1, "sparkle", .18, .8], [14.3, "ding", .18],
    # sponsor belum setor + somasi
    [15.15, "pop", .2], [15.3, "pop", .18], [15.5, "coin", .18], [15.7, "coin", .16], [15.9, "coin", .14],
    [16.55, "glitch", .26, .35], [16.6, "stamp", .3], [16.8, "pop", .2],
    [17.8, "whoosh", .24, .7], [18.0, "paper", .22], [18.62, "stamp", .32], [18.65, "boom", .26],
    # BRI lunas + klarifikasi
    [19.4, "riser", .18, 1.0], [20.6, "swoosh", .2], [21.2, "ding", .28], [21.35, "sparkle", .22, .9],
    [22.0, "paper", .22], [22.1, "news", .2], [22.95, "stamp", .3], [23.05, "ding", .22],
    # counterparty risk
    [24.25, "pop", .18], [24.55, "pop", .18], [24.85, "pop", .18], [24.9, "chain", .22, .7], [25.7, "impact", .22],
    [27.95, "riser", .24, .5], [28.15, "chain", .3, .7], [28.2, "glitch", .28, .4], [28.25, "boom", .28],
    # kontrak & tanda tangan
    [30.0, "paper", .24], [30.7, "type", .2, 6], [31.6, "pop", .18], [31.9, "type", .2, 6], [32.6, "ding", .2],
    # bukan Persib, beban risiko
    [33.4, "stamp", .28], [33.5, "pop", .18], [34.6, "whoosh", .22, .5], [35.05, "boom", .32], [35.1, "clank", .3],
    [35.3, "pop", .2],
    # janji pasti vs sumber tidak pasti
    [36.8, "sparkle", .2, .8], [37.75, "ding", .26], [38.9, "pop", .2], [39.1, "glitch", .24, .35],
    [39.2, "stamp", .22], [39.5, "tick", .12], [39.9, "tick", .12],
    # brankas rekening khusus
    [40.5, "door", .22], [41.0, "pop", .2], [41.6, "cash", .22], [41.9, "cash", .2], [42.2, "cash", .2],
    [42.5, "cash", .2], [42.8, "cash", .2], [43.6, "whoosh", .2, .5], [44.2, "door", .3], [44.25, "clank", .3],
    [44.5, "ding", .24],
    # bukan pertama kali: mundur ke 2018
    [46.2, "whoosh_rev", .24, .8], [47.0, "ticks", .24, 1.4], [48.4, "boom", .3], [48.45, "glitch", .26, .4],
    [49.45, "news", .22], [49.9, "news", .22], [50.1, "pop", .18], [51.6, "impact", .24], [52.25, "stamp", .26],
    # diparkir + bunga
    [54.0, "car", .16, 1.2], [54.4, "pop", .2], [55.1, "riser", .2, .5], [55.15, "cash", .28], [55.9, "pop", .2],
    [56.6, "coins_pour", .28, 2.2], [56.7, "ticks", .16, 1.8], [58.9, "ding", .24],
    # 250 jersey hilang
    [59.38, "impact", .28], [59.5, "whoosh", .2, .5], [60.4, "flutter", .26, 1.4], [61.3, "ding", .2],
    [62.7, "riser", .22, .4], [62.8, "glitch", .3, .4], [62.85, "boom", .28], [63.0, "flutter", .24, 1.2],
    # pertanyaan di GBLA
    [64.35, "roar", .24, 2.6], [64.4, "door", .22], [66.4, "pop", .24], [66.5, "sparkle", .2, .8],
    # SETUJU / NGGAK
    [68.0, "pop", .22], [68.2, "pop", .22], [68.5, "clank", .26], [68.55, "ding", .26], [69.35, "clank", .26],
    [69.4, "glitch", .2, .3],
    # follow + part 3 bursa
    [70.6, "notif", .26], [71.5, "notif", .26], [71.7, "pop", .22], [72.0, "ding", .22], [72.4, "notif", .26],
    [72.5, "ticks", .16, 1.6], [74.2, "riser", .22, .8], [75.0, "whoosh", .22, 1.0], [75.6, "roar", .18, 1.8],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/hdh_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX")
