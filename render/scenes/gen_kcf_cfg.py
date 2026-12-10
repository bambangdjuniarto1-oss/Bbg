"""buat render/scenes/kcf.json + render/scenes/kcf_sfx.json — "Es kopi Rp20.000 vs upah barista seharian" (KCF).
Rumus 3K: KAIL (es kopi Rp20.000; klaim barista: upah seharian = 5 gelas) -> KEJUTAN 1 (lagi ramai; garasi Bekasi 2019
-> 80+ outlet; klaim Rp100.000/9 jam = ±Rp11.000/jam; lembur 5 jam Rp20.000 = 1 gelas) -> KEJUTAN 2 (Rp100.000 =
standar hidup paling minimal versi Pemprov Jabar; perusahaan minta maaf + membenahi status kerja & gaji) -> PELAJARAN
(biaya nggak dicatat tetap ada; BPJS/lembur/pesangon = utang; catat semua biaya; untung beneran vs kelihatan;
template di link bio) -> CTA (naik Rp5.000, MASIH atau NGGAK? follow).

  python3 render/scenes/gen_kcf_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/kcf_words.json"))
src = open("render/scenes_kcf.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(K\d\d)", ([\d.]+)\)', src)]
T0 = dict(TL)
CITY = set(re.search(r"CITY = \{([^}]*)\}", src).group(1).replace('"', "").replace(" ", "").split(","))

CUES = [
    (4, "Es kopi **20 ribu**"),
    (5, "yang kamu beli **pagi ini.**"),
    (4, "Menurut **klaim** beberapa baristanya,"),
    (3, "upah mereka **seharian**"),
    (4, "cuma seharga **5 gelas.**"),
    (6, "Ini lagi ramai soal **Kopi Calf.**"),
    (5, "Mulai dari **garasi** di **Bekasi**"),
    (2, "tahun **2019,**"),
    (6, "sekarang outletnya sudah lebih dari **80.**"),
    (4, "Akun pekerjanya **mengklaim** upahnya"),
    (6, "**100 ribu** untuk **9 jam** kerja."),
    (5, "Sekitar **11 ribu** per jam."),
    (4, "**Lembur** sampai **5 jam,**"),
    (3, "dibayar **20 ribu.**"),
    (3, "Seharga **1 gelas.**"),
    (5, "Angka **100 ribu** sehari itu,"),
    (6, "persis yang dipakai **Pemprov Jawa Barat**"),
    (5, "sebagai **standar hidup paling minimal.**"),
    (3, "Calf **sudah menjawab.**"),
    (3, "Mereka **minta maaf,**"),
    (4, "dan bilang sedang **membenahi**"),
    (6, "**status kerja** dan **gaji** seluruh tim,"),
    (6, "sejalan dengan aturan ketenagakerjaan **tahun depan.**"),
    (2, "**Pelajaran** bisnisnya:"),
    (4, "biaya yang **nggak dicatat,**"),
    (4, "bukan berarti **nggak ada.**"),
    (3, "**BPJS, lembur, pesangon,**"),
    (6, "itu **utang** yang suatu hari **ditagih.**"),
    (5, "Kadang ditagihnya lewat **kolom komentar.**"),
    (5, "**Catat semua biaya** dari awal,"),
    (4, "termasuk **gaji yang layak,**"),
    (4, "biar kamu tahu bisnismu"),
    (6, "**beneran untung,** atau cuma **kelihatan untung.**"),
    (4, "Template **Finance Business Tracker-nya**"),
    (4, "ada di **link bio.**"),
    (4, "Kalau es kopinya naik **5.000**"),
    (4, "biar baristanya **digaji layak,**"),
    (4, "kamu **masih mau beli?**"),
    (6, "Tulis **MASIH** atau **NGGAK** di komen."),
    (5, "**Follow** biar nggak ketinggalan, fren."),
]


def norm(x):
    return re.sub(r"[^0-9a-z]", "", x.lower())


assert sum(c[0] for c in CUES) == len(WORDS), (sum(c[0] for c in CUES), len(WORDS))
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
    SUBS.append([round(max(0, t0), 3), round(end, 3), txt, ""])


def hero(t0, t1, text, sub="", count=None, style="gold", size=104, y=1480):
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y)
    if count:
        d["count"] = count
    return d


S = [
    ("K01", "Es kopi **Rp20.000**"),
    ("K02", "Upah seharian = **5 gelas?**"),
    ("K03", "Lagi ramai: **Kopi Calf**"),
    ("K04", "Mulai dari **garasi, 2019**"),
    ("K05", "Sekarang **80+ outlet**"),
    ("K06", "Klaim: **Rp100.000 / 9 jam**"),
    ("K07", "±**Rp11.000** per jam"),
    ("K08", "Lembur 5 jam = **Rp20.000**"),
    ("K09", "Seharga **1 gelas**"),
    ("K10", "**Rp100.000** sehari"),
    ("K11", ""),  # plate 3D PEMPROV/STANDAR HIDUP/PALING MINIMAL tinggi; bubble akan menutupinya
    ("K12", "Calf **sudah menjawab**"),
    ("K13", "Mereka **minta maaf**"),
    ("K14", "Status kerja + gaji **dibenahi**"),
    ("K15", "**Pelajaran** bisnisnya"),
    ("K16", "BPJS, lembur, pesangon = **utang**"),
    ("K17", "Ditagih di **kolom komentar**"),
    ("K18", "**Catat semua biaya**"),
    ("K19", "Untung beneran / **kelihatan untung?**"),
    ("K20", "Template • **link di bio**"),
    ("K21", "Naik **Rp5.000**, masih beli?"),
    ("K22", "**MASIH** atau **NGGAK?**"),
    ("K23", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(6.18, 7.05, "**5** GELAS", "upah seharian menurut klaim barista", size=140, style="gold", y=1610),
    hero(21.88, 23.35, "±Rp**11** rb", "Rp100.000 ÷ 9 jam (klaim akun pekerja)",
         dict(t0=21.88, t1=22.5, frm=100, to=11, fmt="{}"), size=128, style="gold", y=1610),
    hero(26.62, 27.95, "**1** GELAS", "upah lembur 5 jam (klaim)", size=140, style="red", y=1610),
]

COMMENTS = [dict(t=73.9, text="MASIH, asal baristanya beneran digaji layak", y=1400),
            dict(t=74.15, text="NGGAK, mending seduh sendiri di rumah", y=1550),
            dict(t=74.4, text="MASIH! 5 ribu buat keadilan mah oke", y=1700)]

KEYS = [0.38, 0.7, 1.83, 2.96, 4.44, 6.18, 8.12, 9.65, 10.9, 11.99, 13.22, 14.93, 15.9, 17.59, 19.16, 20.31,
        21.88, 24.18, 25.18, 26.62, 28.92, 30.59, 31.65, 33.03, 33.93, 35.87, 37.27, 39.74, 40.91, 41.24, 42.96,
        44.26, 45.23, 47.12, 48.4, 49.32, 50.24, 50.96, 52.18, 53.75, 54.89, 56.11, 57.26, 58.36, 59.77, 61.72,
        63.0, 64.57, 66.26, 68.82, 69.63, 70.95, 72.05, 72.77, 73.66, 74.65]
BIG = {0.7, 6.18, 9.65, 14.93, 17.59, 21.88, 26.62, 28.92, 33.03, 37.27, 45.23, 52.18, 61.72, 63.0, 66.26, 68.82,
       72.05, 72.77}
PUNCH = [(t, 1.3 if t in BIG else .9) for t in KEYS]
RED = {6.18, 17.59, 26.62, 33.93, 52.18, 63.0, 68.82, 72.77}
FLASH = [(t, .22 if t in BIG else .15, "r" if t in RED else "w") for t in KEYS if t in BIG or t in (2.96, 11.99,
                                                                                                    45.23, 74.65)]
CHROMA = [(6.18, .35), (17.59, .3), (26.62, .35), (33.93, .3), (52.18, .3), (63.0, .3), (68.82, .35)]
PALE = [0, 0, "NONE"]


def lb(anchor, title, t, color="cyan", sub="", lift=60, until=None, dy=0):
    d = dict(anchor=anchor, title=title, sub=sub, color=color, t=t, lift=lift)
    if dy:
        d["dy"] = dy
    if until is not None:
        d["until"] = until
    return d


LABELS = {"K03": [lb("PH", "UNGGAHAN THREADS", 8.6, "cyan", "akun barista & mantan barista (diberitakan media)", 40,
                     until=10.25)],
          "K06": [lb("PH", "KLAIM AKUN PEKERJA", 18.0, "gold", "belum diverifikasi independen", 40, until=19.1)],
          "K08": [lb("CLK", "KLAIM DI MEDSOS", 25.5, "gold", "lembur 3-5 jam, dibayar ±Rp20.000", 40, until=25.95)],
          "K11": [lb("PV", "WAGUB JABAR, 1/12/2026", 34.3, "cyan", "standar hidup minimal: Rp100 ribu per hari", 40,
                     until=34.9)],
          "K13": [lb("PH", "PERNYATAAN RESMI", 38.0, "cyan", "diringkas, bukan kutipan utuh", 40, until=39.1)]}
# geser frame 3D ke bawah (px @1920) agar plate judul di atas tidak tertutup bubble
SHIFT = {"K02": 120, "K03": 120, "K06": 90, "K07": 120, "K08": 140, "K09": 180, "K13": 170, "K15": 120,
         "K16": 60, "K17": 110, "K18": 110, "K19": 100, "K20": 100}

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=LABELS.get(sid, []), tilt=0,
                       theme="city" if sid in CITY else "neon"))
    if sid in SHIFT:
        scenes[-1]["shift_y"] = SHIFT[sid]

scenes[-1]["cta"] = .3  # tombol + FOLLOW di adegan penutup (detik relatif adegan)

cfg = dict(scenes=scenes, hero=HERO, comments=COMMENTS, comment_scene="K22", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/kcf.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat: tiap pelat/animasi berbunyi + suasana kafe.
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
# otomatis dari kode adegan: pop_in -> pop, stamp_in -> stamp (+ bass), slam -> impact, drop -> clank
for fn, tt_ in re.findall(r"(pop_in|stamp_in|slam|drop)\([^\n]*?fr\(sid, ([\d.]+)\)", src):
    t = float(tt_)
    if fn == "pop_in":
        ev.append([t, "pop", .2])
    elif fn == "stamp_in":
        ev.append([t, "stamp", .34])
    elif fn == "slam":
        ev += [[t + .2, "impact", .34], [t + .22, "bass_drop", .2, .8]]
    else:
        ev.append([t + .25, "clank", .2])
ev += [
    # K01 kota pagi -> outlet, gelas raksasa
    [0.0, "boom", .3], [0.0, "riser", .14, .4], [0.05, "whoosh", .24, 1.1], [0.1, "bed", .1, 2.4],
    [0.62, "ice", .32], [0.75, "cash", .22], [1.2, "motor", .1, .9], [1.6, "horn", .08], [1.9, "steam", .1, .8],
    # K02 lima gelas
    [2.5, "pop", .2], [3.4, "crowd", .05, 2.5], [6.2, "ice", .26], [6.3, "ding", .18], [6.4, "ice", .22],
    [6.6, "ice", .2],
    # K03 ramai
    [7.15, "whoosh", .22, .6], [7.7, "notif", .22], [8.0, "notif", .2], [8.3, "notif", .2], [8.6, "notif", .18],
    [7.9, "news", .22], [9.0, "notif", .18], [9.67, "bass_drop", .2, .8],
    # K04 garasi 2019
    [10.35, "whoosh", .22, .9], [10.6, "pour", .2, .9], [11.2, "steam", .1, .8], [11.6, "paper", .16],
    [12.01, "bass_drop", .18, .7], [12.4, "motor", .1, 1.0],
    # K05 80+ outlet
    [13.2, "whoosh", .26, 1.4], [13.3, "riser", .14, .3],
    [13.4, "ping", .18], [13.6, "ping", .16], [13.8, "ping", .16], [14.0, "ping", .16], [14.2, "ping", .16],
    [14.4, "ping", .16], [14.6, "ping", .16], [14.8, "ping", .16], [14.95, "boom", .26], [15.1, "sparkle", .2, .7],
    # K06 klaim Rp100.000 / 9 jam
    [15.9, "notif", .24], [16.6, "type", .14], [17.6, "glitch", .2, .3], [19.18, "cash", .24], [19.2, "flutter", .2, .5],
    [20.33, "tock", .3, 1.0], [20.33, "ticks", .16, .9],
    # K07 Rp11.000/jam
    [21.45, "tock", .26, 2.0], [21.5, "coin", .2], [21.7, "coin", .18], [21.9, "coin", .18], [22.1, "coin", .16],
    [22.3, "coin", .16], [22.5, "coin", .14], [21.9, "bass_drop", .2, .8],
    # K08 bar: lembur
    [23.45, "whoosh", .2, .6], [23.5, "steam", .22, 1.6], [23.6, "pour", .14, .9], [23.6, "ticks", .16, 2.2],
    [24.2, "bass_drop", .2, .7], [24.4, "news", .2], [25.2, "cash", .2], [25.4, "ice", .18],
    # K09 1 gelas
    [26.05, "flutter", .2, .5], [26.66, "ice", .3], [27.0, "glitch", .18, .3],
    # K10 Rp100.000 / hari
    [28.5, "cash", .22], [28.94, "bass_drop", .22, .9], [30.6, "glitch", .16, .3],
    # K11 Pemprov
    [31.15, "whoosh", .24, 1.0], [31.3, "flutter", .18, .5], [31.5, "car", .08, 2.5], [32.3, "news", .22],
    [33.05, "boom", .22], [33.95, "impact", .24],
    # K12-K13 menjawab, minta maaf
    [35.0, "whoosh", .2, .8], [35.2, "crowd", .06, 1.8], [35.9, "ding", .22], [37.05, "notif", .24],
    [37.3, "paper", .16], [37.5, "steam", .08, 1.2],
    # K14 dibenahi (centang)
    [39.2, "paper", .18], [39.86, "ding", .2], [41.03, "ding", .2], [41.36, "ding", .2], [42.6, "whoosh_rev", .16, .4],
    [42.98, "bass_drop", .2, .8], [44.28, "sparkle", .2, .8],
    # K15 pelajaran
    [45.25, "ding", .26], [45.3, "sparkle", .2, .9], [45.4, "paper", .18], [46.5, "whoosh", .16, .5],
    [48.42, "impact", .26],
    # K16 utang
    [49.6, "stamp", .2], [50.5, "stamp", .2], [51.2, "stamp", .2], [52.2, "bass_drop", .24, .9], [52.2, "boom", .22],
    [53.45, "flutter", .2, .5], [53.77, "glitch", .18, .3],
    # K17 kolom komentar
    [54.7, "notif", .22], [55.0, "notif", .2], [55.2, "notif", .2], [55.4, "notif", .2], [55.6, "notif", .2],
    [55.8, "notif", .2], [56.0, "notif", .2], [56.13, "bass_drop", .2, .7], [56.2, "notif", .18], [56.4, "notif", .18],
    # K18 catat semua biaya
    [57.3, "paper", .2], [57.6, "type", .16, 8], [58.15, "ding", .16], [58.45, "ding", .16], [58.75, "ding", .16],
    [59.05, "ding", .16], [59.8, "sparkle", .2, .8],
    # K19 untung beneran vs kelihatan
    [60.6, "coins_pour", .2, .6], [60.75, "coins_pour", .2, .6], [61.74, "ding", .22], [63.02, "glitch", .22, .3],
    [63.36, "coins_pour", .3, 1.0], [63.4, "impact", .26],
    # K20 template link bio
    [64.1, "notif", .24], [64.3, "whoosh", .16, .4], [65.2, "type", .14, 6], [66.28, "sparkle", .24, .9],
    [66.3, "ding", .2],
    # K21 harga naik
    [67.12, "whoosh", .22, .8], [67.25, "ice", .24], [68.48, "whoosh_rev", .2, .3], [68.84, "cash", .26],
    [68.86, "boom", .22], [69.05, "coin", .2], [70.97, "bass_drop", .2, .8],
    # K22 MASIH / NGGAK
    [71.95, "ice", .22], [72.07, "ding", .24], [72.79, "glitch", .22, .3], [72.82, "impact", .24],
    [73.7, "notif", .22], [73.9, "notif", .22], [74.15, "notif", .22], [74.4, "notif", .22],
    # K23 tarik mundur kota
    [74.62, "whoosh", .26, 1.8], [74.65, "riser", .16, 1.4], [74.7, "bed", .08, 2.4], [75.3, "horn", .1],
    [75.6, "motor", .1, 1.0], [76.0, "sparkle", .18, .9], [76.6, "boom", .2],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/kcf_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX")
