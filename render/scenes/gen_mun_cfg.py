"""buat render/scenes/mun.json + render/scenes/mun_sfx.json — "Manchester United: pendapatan rekor, tapi juru kunci
saat Natal" (MUN). Rumus 3K: KAIL (pendapatan rekor ±Rp16 T; Natal 2026 juru kunci, pertama dalam 90 tahun) -> KEJUTAN
(tetap rugi ±Rp1 T; biaya bunga & keuangan 3x laba operasional; utang warisan 2005; bunga ±Rp20 T; utang > Rp27 T) ->
PELAJARAN (kursi pelatih panas, 3x ganti pelatih, adaptasi dari awal) -> CTA (sejak era siapa? part 2; follow).

  python3 render/scenes/gen_mun_cfg.py [WORDS.json]
"""
import json
import random
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/mun_words.json"))
src = open("render/scenes_mun.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(S\d\d)", ([\d.]+)\)', src)]
END = float(re.search(r"END_T = ([\d.]+)", src).group(1))

CUES = [
    "**Musim lalu,** Manchester United mencetak",
    "**pendapatan tertinggi** sepanjang sejarah klub,",
    "sekitar **16 triliun rupiah.**",
    "Tapi, **Natal tahun ini,** mereka ada",
    "di **dasar klasemen** Liga Inggris",
    "untuk **pertama kalinya** dalam **90 tahun.**",
    "Yang lebih aneh, pendapatan sebesar itu",
    "tetap berakhir **rugi** sekitar **1 triliun rupiah.**",
    "Dari **operasional** MU sebenarnya **untung,**",
    "tapi untungnya **habis dimakan**",
    "**biaya bunga** dan **keuangan**",
    "yang **3 kali lebih besar.**",
    "Jadi, omzetnya memang **rekor,**",
    "tapi yang tersisa setelah **bayar cicilan**",
    "justru **minus.**",
    "Cicilan itu **warisan** dari tahun **2005,**",
    "waktu klub dibeli pakai **uang pinjaman.**",
    "Menurut hitungan **analis keuangan,**",
    "sejak saat itu **bunga** yang sudah dibayar",
    "sekitar **20 triliun rupiah,**",
    "uang yang sebenarnya bisa dipakai",
    "buat **beli pemain** atau **memperbaiki stadion.**",
    "Sekarang **total utangnya,**",
    "termasuk **cicilan transfer pemain,**",
    "sudah **lebih dari 27 triliun.**",
    "Di saat keuangan **seberat itu,**",
    "**kursi pelatih** juga nggak pernah tenang.",
    "Sepanjang tahun ini saja,",
    "MU sudah **3 kali ganti pelatih**",
    "dan tiap ganti pelatih,",
    "tim harus **beradaptasi lagi** dari awal.",
    "**Fans MU,** kamu dukung sejak **era siapa?**",
    "**Part 2** soal siapa yang **paling rugi**",
    "kalau MU beneran **degradasi lagi,**",
    "aku siapkan.",
    "**Follow** biar nggak ketinggalan, fren.",
]
CUES = [(len(re.sub(r"\*\*", "", c).split()), c) for c in CUES]


def norm(x):
    return re.sub(r"[^0-9a-z]", "", x.lower())


assert sum(c[0] for c in CUES) == len(WORDS), (sum(c[0] for c in CUES), len(WORDS))
SUB_Y = 1700
SUBY = [(67.0, 70.25, 1735)]                        # S13: kartu komentar di tengah-bawah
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
    ("S01", "Pendapatan MU **rekor**"),
    ("S02", "Natal 2026: **juru kunci**"),
    ("S03", "Tapi tetap **rugi**"),
    ("S04", "Untungnya **dimakan bunga**"),
    ("S05", "Omzet rekor, sisanya **minus**"),
    ("S06", "Warisan **2005**"),
    ("S07", "Bunga sejak 2005: **±Rp20 T**"),
    ("S08", "Bisa buat **beli pemain**"),
    ("S09", "Total utang **> Rp27 T**"),
    ("S10", "Kursi pelatih **panas**"),
    ("S11", "**3x** ganti pelatih"),
    ("S12", "Adaptasi **dari awal**"),
    ("S13", "Sejak **era siapa?**"),
    ("S14", "Kalau MU **degradasi?**"),
    ("S15", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(6.5, 8.6, "**Rp16 T**", "pendapatan 2025/26 · £677,6 jt · rekor klub",
         count=dict(t0=6.5, t1=7.3, frm=0, to=16, fmt="Rp{} T")),
    hero(19.3, 21.2, "**\u2212Rp1 T**", "rugi bersih 2025/26 · £43 jt", style="red"),
    hero(27.84, 29.35, "**3x lebih besar**", "biaya keuangan £69,6 jt vs laba operasional £22,6 jt", style="red", size=96),
    hero(44.61, 46.5, "**±Rp20 T**", "estimasi bunga yang dibayar sejak 2005", style="red",
         count=dict(t0=44.61, t1=45.3, frm=0, to=20, fmt="±Rp{} T")),
    hero(55.15, 56.6, "**> Rp27 T**", "±£1,15 miliar, termasuk cicilan transfer pemain", style="red"),
]
CARDS = []
COMMENTS = [dict(t=67.75, text="Era Fergie, nggak pernah pindah", y=1180, cps=40),
            dict(t=68.35, text="Sejak Ronaldo-Rooney 2008", y=1330, cps=40),
            dict(t=68.95, text="Zaman Beckham, sampai sekarang", y=1480, cps=40)]

KEYS = sorted({float(x) for x in re.findall(r"plate\([^\n]*?sid, ([\d.]+)", src)} |
              {float(x) for x in re.findall(r"(?:stamp_in|pop_in)\([^\n]*?fr\(sid, ([\d.]+)", src)} |
              {float(x) for x in re.findall(r"card\([^\n]*?sid, ([\d.]+)", src)})
ANCH = [2.46, 9.48, 11.32, 13.86, 18.51, 22.59, 30.3, 33.97, 35.89, 38.5, 42.69, 49.03, 51.63, 58.73, 61.8, 64.89,
        68.94, 72.59]
BIG = {t for t in KEYS if any(abs(t - a) < .12 for a in ANCH)}
PUNCH = [(t, 1.3 if t in BIG else .9) for t in KEYS]
for t in (7.3, 19.3, 27.84, 45.3, 55.15):
    PUNCH.append((t, 1.6))
RED = {t for t in KEYS if any(abs(t - a) < .12 for a in (13.86, 18.51, 33.97, 38.5, 58.73, 72.59))}
FLASH = [(t, .2 if t in BIG else .14, "r" if t in RED else "w") for t in KEYS if t in BIG]
FLASH += [(19.3, .22, "r"), (27.84, .22, "r"), (55.15, .25, "r")]
CHROMA = [(11.32, .25), (18.51, .3), (27.84, .3), (33.97, .25), (55.15, .3), (72.59, .3)]
PALE = [0, 0, "NONE"]

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city"))
scenes[-1]["cta"] = .3

cfg = dict(scenes=scenes, hero=HERO, cards=CARDS, comments=COMMENTS, comment_scene="S13", bisubs=SUBS, sub_y=SUB_Y,
           sub_style=dict(en_size=58, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/mun.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX: padat & tegas (tiap gerak berbunyi + suasana)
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
    # S01 terbang dari pusat kota ke Old Trafford: dentum, suasana kota, nyanyian stadion mendekat, angka Rp16 T
    [0.0, "boom", .3], [0.0, "riser", .12, .6], [0.0, "crowd", .05, 4.0], [1.15, "ding", .2], [1.2, "sparkle", .1, .8],
    [3.6, "whoosh", .18, 1.4], [5.2, "chant", .09, 3.5], [6.5, "ticks", .18, .8], [7.3, "impact", .3],
    [7.32, "bass_drop", .2, .8],
    # S02 pasar Natal, tabel klasemen, juru kunci
    [8.73, "sparkle", .16, 1.2], [8.8, "crowd", .06, 2.4], [11.25, "whoosh", .2, .5], [11.32, "paper", .16, .6],
    [12.95, "glitch", .16, .3], [13.86, "impact", .28], [13.88, "bass_drop", .2, .8], [14.2, "heartbeat", .14, 1.1],
    # S03 muka timur OT, berita rugi
    [15.38, "chant", .06, 2.4], [16.19, "news", .16], [18.51, "impact", .3], [18.53, "bass_drop", .22, .8],
    [19.3, "glitch", .14, .3],
    # S04 batang laba vs biaya keuangan
    [22.1, "riser", .1, .9], [23.0, "ding", .2], [24.72, "whoosh_low", .14, .6], [26.24, "riser", .16, 1.4],
    [27.6, "impact", .26], [27.84, "boom", .3], [27.86, "glitch", .14, .3],
    # S05 kartu laporan keuangan
    [29.7, "paper", .18, .6], [30.3, "cash", .16], [33.97, "glitch", .2, .4], [34.0, "bass_drop", .2, .8],
    # S06 warisan 2005, foto spanduk
    [36.9, "shutter", .16], [38.5, "chain", .18, .8], [38.52, "impact", .2],
    # S07 estimasi bunga, koin mengalir keluar
    [40.27, "paper", .16, .6], [42.3, "coins_pour", .2, 4.0], [44.61, "ticks", .18, .7], [45.3, "boom", .3],
    [45.32, "bass_drop", .2, .8],
    # S08 masuk stadion, pemain muncul, perbaiki stadion
    [46.59, "whoosh", .2, 1.0], [46.8, "crowd", .06, 2.0], [49.0, "whistle", .16, .6], [50.01, "clank", .16],
    [50.4, "clank", .08],
    # S09 tumpukan utang
    [51.96, "riser", .14, 2.4], [52.9, "clank", .16], [53.4, "clank", .16], [54.4, "impact", .24], [55.15, "boom", .32],
    [55.17, "bass_drop", .22, .8],
    # S10 berita Pochettino, kursi pelatih bergetar
    [56.98, "news", .16], [58.6, "whoosh", .14, .4], [58.73, "heartbeat", .2, 1.7], [58.75, "impact", .22],
    # S11 kartu pelatih
    [60.9, "shutter", .14], [61.35, "shutter", .14], [61.8, "shutter", .14], [62.3, "shutter", .14], [62.05, "impact", .2],
    # S12 formasi berubah
    [64.26, "whistle", .14, .5], [64.9, "swoosh", .16, .4], [65.6, "swoosh", .14, .4], [66.15, "swoosh", .16, .4],
    [66.5, "ding", .16],
    # S13 suporter ke stadion, kartu komentar
    [67.02, "chant", .1, 3.2], [67.75, "notif", .2], [67.8, "type", .1, 2.4], [68.35, "notif", .18], [68.95, "notif", .18],
    [68.94, "impact", .22],
    # S14 part 2: panah turun degradasi
    [70.25, "whoosh_low", .18, .8], [71.2, "shutter", .14], [72.59, "whoosh_rev", .18, .6], [73.0, "boom", .32],
    [73.02, "bass_drop", .24, .9],
    # S15 follow
    [74.11, "whoosh", .22, 1.0], [74.15, "riser", .12, 1.0], [74.4, "sparkle", .18, 1.0], [74.9, "boom", .2],
]
rn = random.Random(5)
for t0, t1, n_ in ((42.3, 46.4, 16),):                                                  # koin berdenting
    for k in range(n_):
        ev.append([round(t0 + (t1 - t0) * k / n_ + rn.uniform(0, .08), 3), "coin", .07])
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/mun_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX,", len(KEYS), "stamp")
