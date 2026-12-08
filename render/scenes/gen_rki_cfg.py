"""buat render/scenes/rki.json + render/scenes/rki_sfx.json — "Rokok ilegal: setorannya Rp0, duitnya ke kantong siapa?"
(part 2 cukai rokok). Rumus 3K: KAIL (Rp19.000/bungkus ke negara; ada yang Rp0) -> KEJUTAN 1 (pangsa 6,9% -> 13,9%,
2x; bocor Rp25 T s/d ~Rp60 T) -> KEJUTAN 2 (sita 1,7 miliar batang vs belasan miliar beredar ~1 dari 10; pabrik legal +
pekerja rugi; Rp25 T = 1,7 juta beasiswa; kenapa beli? jauh lebih murah tanpa cukai) -> PELAJARAN (jangan perang harga,
hitung HPP, menang selain harga; kalkulator link bio) -> CTA (salah pembeli, penjual, atau pengawas? komen, follow).

  python3 render/scenes/gen_rki_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/rki_words.json"))
src = open("render/scenes_rki.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(R\d\d)", ([\d.]+)\)', src)]
T0 = dict(TL)
CITY = set(re.search(r"CITY = \{([^}]*)\}", src).group(1).replace('"', "").replace(" ", "").split(","))

CUES = [
    (3, "Di **part 1**,"),
    (7, "negara dapat **Rp19.000** dari tiap bungkus rokok."),
    (6, "Tapi ada bungkus yang setorannya **Rp0.**"),
    (5, "Duitnya pindah ke **kantong siapa?**"),
    (3, "Namanya **rokok ilegal**"),
    (5, "yang nggak pakai **pita cukai.**"),
    (2, "Tahun **2023,**"),
    (2, "pangsanya **6,9%.**"),
    (4, "Tahun lalu udah **13,9%.**"),
    (4, "Naik **dua kali lipat.**"),
    (3, "Berapa yang **bocor?**"),
    (4, "Tergantung siapa yang ngitung."),
    (6, "Ada yang bilang **Rp25 triliun** setahun."),
    (6, "Ada yang bilang hampir **Rp60 triliun.**"),
    (2, "Sampai **Oktober,**"),
    (6, "Bea Cukai nyita **1,7 miliar batang.**"),
    (4, "Tapi kata Kementerian Keuangan,"),
    (6, "yang masih beredar **belasan miliar batang.**"),
    (7, "Kira-kira cuma **satu dari sepuluh** yang ketangkep."),
    (5, "Yang rugi **bukan cuma negara.**"),
    (5, "**Pabrik legal** sama pekerjanya juga."),
    (6, "**Rp25 triliun** itu menurut riset CME,"),
    (7, "cukup buat sekitar **1,7 juta beasiswa** setahun."),
    (5, "Terus kenapa orang **tetap beli?**"),
    (1, "**Simpel.**"),
    (8, "Harganya **jauh lebih murah** karena nggak bayar cukai."),
    (4, "**Pelajaran** buat yang jualan:"),
    (7, "kalau saingan bisa jual **jauh lebih murah,**"),
    (4, "jangan ikut **perang harga.**"),
    (3, "Hitung dulu **HPP-mu,**"),
    (6, "terus cari cara **menang selain harga.**"),
    (5, "Kalkulatornya ada di **link bio.**"),
    (5, "Menurut kamu ini **salah siapa?**"),
    (4, "**Pembelinya,** **penjualnya,** atau **pengawasnya?**"),
    (3, "Tulis di **komen.**"),
    (5, "**Follow** biar nggak ketinggalan, fren."),
]
assert sum(c[0] for c in CUES) == len(WORDS), (sum(c[0] for c in CUES), len(WORDS))
SUBS = []
i = 0
for k, (nw, txt) in enumerate(CUES):
    ws = WORDS[i:i + nw]
    plain = re.sub(r"\*\*", "", txt)
    assert " ".join(w[2] for w in ws) == plain, ([w[2] for w in ws], plain)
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
    ("R01", "**Rp19.000**/bungkus ke negara"),
    ("R02", "Ada yang setorannya **Rp0**"),
    ("R03", "Duitnya ke **kantong siapa?**"),
    ("R04", "**Rokok ilegal** = tanpa pita cukai"),
    ("R05", "Pangsa **6,9% > 13,9%**"),
    ("R06", "Naik **2x lipat**"),
    ("R07", "Negara **bocor berapa?**"),
    ("R08", "**Rp25 T** atau **~Rp60 T** setahun"),
    ("R09", "Disita **1,7 miliar batang**"),
    ("R10", "Masih beredar **belasan miliar**"),
    ("R11", "Cuma **±1 dari 10** ketangkep"),
    ("R12", "**Pabrik legal + pekerja** ikut rugi"),
    ("R13", "Rp25 T = **1,7 juta beasiswa**"),
    ("R14", "Kenapa **tetap beli?**"),
    ("R15", "Tanpa cukai = **jauh lebih murah**"),
    ("R16", "**Pelajaran** buat yang jualan"),
    ("R17", "**Jangan ikut perang harga**"),
    ("R18", "Hitung HPP, **menang selain harga**"),
    ("R19", "Kalkulator HPP • **link di bio**"),
    ("R20", "Menurutmu **salah siapa?**"),
    ("R21", "**Tulis di komen**"),
    ("R22", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(6.03, 7.45, "Rp**0**", "setoran cukai dari bungkus tanpa pita", size=150, style="red", y=1610),
    hero(20.95, 21.85, "**2X**", "survei UGM via Kemenperin", size=150, style="red"),
    hero(28.77, 30.6, "~Rp**60** T", "CITA: Rp59,86 T (cukai + PPN + pajak rokok)",
         dict(t0=28.77, t1=29.4, frm=25, to=60, fmt="{}"), size=128, style="red"),
]

COMMENTS = [dict(t=77.5, text="SALAH PEMBELI, maunya yang murah terus", y=1400),
            dict(t=77.75, text="SALAH PENJUAL, tahu ilegal tetap dijual", y=1550),
            dict(t=78.0, text="SALAH PENGAWAS, kok masih belasan miliar beredar", y=1700)]

KEYS = [0.45, 1.63, 3.49, 5.24, 6.03, 8.32, 10.07, 11.65, 13.63, 15.95, 18.81, 19.3, 20.95, 22.34, 23.2, 26.09,
        28.77, 29.25, 30.97, 32.3, 32.76, 34.22, 35.6, 37.41, 38.06, 40.53, 41.54, 42.65, 44.95, 46.4, 47.2, 50.58,
        53.73, 55.85, 57.76, 58.93, 59.85, 62.27, 64.4, 65.0, 66.81, 68.29, 70.0, 71.39, 73.15, 74.15, 75.1, 76.08,
        77.4, 78.55]
BIG = {6.03, 10.07, 20.95, 22.34, 28.77, 32.76, 38.06, 40.53, 46.4, 50.58, 55.85, 58.93, 64.4, 73.15}
PUNCH = [(t, 1.3 if t in BIG else .9) for t in KEYS]
RED = {6.03, 10.07, 20.95, 22.34, 28.77, 38.06, 46.4, 58.93, 64.4, 73.15}
FLASH = [(t, .22 if t in BIG else .15, "r" if t in RED else "w") for t in KEYS if t in BIG or t in (1.63, 13.63,
                                                                                                    59.85, 68.29)]
CHROMA = [(6.03, .4), (10.07, .3), (20.95, .35), (28.77, .3), (38.06, .3), (46.4, .3), (58.93, .3), (64.4, .35)]
PALE = [0, 0, "NONE"]


def lb(anchor, title, t, color="cyan", sub="", lift=60, until=None, dy=0):
    d = dict(anchor=anchor, title=title, sub=sub, color=color, t=t, lift=lift)
    if dy:
        d["dy"] = dy
    if until is not None:
        d["until"] = until
    return d


LABELS = {"R05": [lb("B1", "SURVEI UGM via KEMENPERIN", 19.7, "cyan", "pangsa rokok ilegal (Fortune IDN, 30/10/2026)",
                     40, until=20.5)],
          "R08": [lb("PB", "CITA: Rp59,86 T", 29.7, "gold", "cukai Rp47 T + PPN + pajak rokok (Kontan, 14/9/2026)", 40,
                     until=30.65)],
          "R09": [lb("SZ", "DJBC JAN-OKT 2026", 34.3, "cyan", "17.108 penindakan (DDTCNews, 16/11/2026)", 40,
                     until=35.05)],
          "R11": [lb("CG", "HITUNGAN KASAR", 41.2, "gold", "estimasi lain (UGM ~40 miliar): ±1 dari 24", 40,
                     until=42.3)],
          "R13": [lb("TG", "RISET CME", 51.6, "cyan", "Rp25 T ≈ 1,7-1,8 juta beasiswa (Bisnis, 9/4/2026)", 40,
                     until=53.3)]}
SHIFT = {"R02": 140, "R05": 190, "R06": 150, "R12": 170, "R17": 300, "R21": 110}

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=LABELS.get(sid, []), tilt=0,
                       theme="city" if sid in CITY else "neon"))
    if sid in SHIFT:
        scenes[-1]["shift_y"] = SHIFT[sid]

cfg = dict(scenes=scenes, hero=HERO, comments=COMMENTS, comment_scene="R21", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/rki.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat: tiap animasi berbunyi + suasana.
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
ev += [
    # R01 kota -> warung, bungkus raksasa, koin ke negara
    [0.0, "boom", .32], [0.0, "riser", .16, .5], [0.05, "whoosh", .24, 1.1], [0.1, "bed", .1, 2.4],
    [0.2, "pop", .2], [0.45, "impact", .34], [0.48, "bass_drop", .22, .9], [1.05, "pop", .24], [1.63, "stamp", .36],
    [1.65, "cash", .24], [1.9, "coins_pour", .22, 1.4], [2.5, "motor", .1, .9], [3.49, "pop", .22],
    [3.7, "car", .08, 1.0],
    # R02 Rp19.000 vs Rp0
    [4.9, "pop", .22], [4.95, "coin", .2], [5.24, "impact", .32], [5.3, "whoosh_rev", .18, .3], [5.7, "pop", .2],
    [6.03, "stamp", .4], [6.05, "glitch", .24, .4], [6.07, "bass_drop", .24, .9], [6.5, "tick", .14],
    # R03 malam: kapal, kardus, koin ke mobil boks
    [7.62, "whoosh", .22, .8], [7.7, "coins_pour", .24, 1.3], [7.8, "bed", .08, 1.6], [8.0, "horn", .1],
    [8.32, "stamp", .34], [8.35, "glitch", .16, .3], [8.6, "motor", .12, .8],
    # R04 rokok ilegal + sirene
    [9.5, "pop", .24], [9.55, "siren", .18, 1.8], [10.07, "stamp", .4], [10.09, "impact", .3], [10.1, "boom", .22],
    [11.3, "flutter", .2, .5], [11.47, "pop", .22], [11.65, "stamp", .36], [11.67, "glitch", .2, .3],
    # R05 batang pangsa
    [13.3, "pop", .2], [13.63, "pop", .24], [15.48, "riser", .14, .5], [15.95, "stamp", .32], [15.97, "ding", .2],
    [16.6, "news", .24], [17.5, "ticks", .14, .7], [18.29, "pop", .22], [18.81, "riser", .2, .5],
    [19.3, "stamp", .38], [19.32, "bass_drop", .22, .8], [19.7, "paper", .16],
    # R06 2x
    [20.6, "whoosh_rev", .22, .4], [20.65, "pop", .22], [20.95, "stamp", .42], [20.97, "boom", .3],
    [21.0, "glitch", .2, .3],
    # R07 kas negara bocor
    [21.95, "coins_pour", .26, 1.2], [22.0, "whoosh", .2, .8], [22.34, "stamp", .38], [22.36, "impact", .26],
    [23.05, "coins_pour", .22, 1.0], [23.2, "pop", .22], [24.15, "coins_pour", .2, 1.0], [24.4, "ticks", .12, .6],
    # R08 Rp25 T vs ~Rp60 T
    [25.7, "pop", .2], [26.09, "stamp", .34], [26.1, "coins_pour", .22, .8], [26.4, "news", .22], [26.83, "pop", .2],
    [28.2, "pop", .2], [28.5, "whoosh_rev", .16, .3], [28.77, "stamp", .4], [28.8, "coins_pour", .28, 1.2],
    [28.82, "boom", .26], [29.25, "news", .22], [29.4, "cash", .22],
    # R09 razia gudang
    [30.75, "siren", .26, 4.2], [30.8, "whoosh", .22, .9], [30.97, "pop", .22], [31.2, "clank", .16],
    [31.65, "clank", .16], [32.1, "clank", .16], [32.3, "stamp", .36], [32.32, "impact", .26], [32.55, "clank", .16],
    [32.76, "stamp", .4], [32.78, "bass_drop", .22, .8], [33.0, "clank", .16], [33.45, "clank", .16],
    [33.6, "news", .24], [34.22, "pop", .22],
    # R10 beredar: penanda merah
    [35.15, "whoosh", .24, 1.2], [35.2, "car", .1, 3.0], [35.6, "news", .24], [37.4, "ping", .22], [37.58, "ping", .2],
    [37.76, "ping", .2], [37.94, "ping", .2], [38.06, "stamp", .4], [38.08, "boom", .26], [38.12, "ping", .2],
    [38.3, "ping", .18], [38.5, "horn", .1],
    # R11 1 dari 10
    [39.8, "ticks", .2, .6], [39.85, "pop", .2], [40.53, "impact", .36], [40.55, "stamp", .38], [40.6, "clank", .26],
    [41.54, "whoosh", .22, .6], [41.56, "pop", .22], [41.7, "flutter", .18, .5],
    # R12 pabrik legal ikut rugi
    [42.4, "whoosh", .22, 1.0], [42.5, "bed", .08, 4.4], [42.65, "pop", .22], [43.5, "clank", .12],
    [44.95, "stamp", .34], [45.98, "pop", .24], [46.4, "stamp", .4], [46.42, "bass_drop", .24, .9],
    [46.45, "whoosh_rev", .16, .3],
    # R13 beasiswa
    [47.2, "stamp", .34], [47.22, "cash", .22], [48.78, "pop", .2], [49.9, "coins_pour", .24, 1.0],
    [50.58, "stamp", .38], [50.6, "sparkle", .22, 1.0], [50.7, "pop", .14], [51.0, "pop", .14], [51.3, "pop", .14],
    [51.6, "pop", .14], [51.9, "pop", .14], [52.43, "pop", .22], [52.5, "ding", .2],
    # R14 warung: kenapa tetap beli? simpel
    [53.4, "whoosh", .2, .8], [53.45, "crowd", .06, 3.0], [53.73, "stamp", .32], [54.3, "paper", .18],
    [55.0, "motor", .12, .8], [55.85, "stamp", .42], [55.87, "impact", .28],
    # R15 harga legal vs ilegal
    [56.8, "pop", .2], [57.0, "pop", .22], [57.1, "riser", .14, .3], [57.3, "pop", .18], [57.76, "stamp", .34],
    [57.78, "cash", .22], [58.35, "glitch", .18, .3], [58.93, "stamp", .4], [58.95, "boom", .24],
    # R16 pelajaran
    [59.85, "stamp", .36], [59.88, "ding", .28], [59.95, "sparkle", .22, .9], [60.6, "pop", .2],
    # R17 perang harga
    [62.0, "pop", .22], [62.27, "pop", .22], [62.6, "pop", .2], [63.4, "whoosh_rev", .2, .5], [63.5, "coin", .2],
    [63.8, "coin", .18], [64.1, "coin", .16], [64.4, "impact", .38], [64.42, "stamp", .4], [64.45, "glitch", .22, .4],
    [65.0, "stamp", .36], [65.02, "bass_drop", .2, .7],
    # R18 HPP + menang selain harga
    [66.6, "notif", .24], [66.81, "stamp", .34], [67.2, "type", .16], [67.75, "whoosh_rev", .18, .4],
    [68.29, "stamp", .38], [68.3, "sparkle", .2, .6], [68.55, "ding", .22], [68.85, "pop", .22],
    # R19 link bio
    [69.95, "notif", .26], [70.0, "stamp", .32], [70.5, "pop", .2], [71.39, "stamp", .36], [71.41, "sparkle", .2, .7],
    # R20 salah siapa
    [72.3, "whoosh", .2, .6], [73.15, "stamp", .38], [73.17, "impact", .24], [74.15, "stamp", .32], [74.2, "pop", .2],
    [75.1, "stamp", .32], [75.15, "pop", .2], [76.08, "stamp", .32], [76.1, "siren", .12, .6],
    # R21 komen
    [77.35, "pop", .24], [77.4, "stamp", .34], [77.5, "notif", .24], [77.75, "notif", .24], [78.0, "notif", .24],
    # R22 tarik mundur kota
    [78.5, "whoosh", .26, 1.8], [78.55, "riser", .18, 1.6], [78.6, "bed", .08, 2.4], [79.3, "horn", .12],
    [79.7, "sparkle", .18, .9], [80.3, "boom", .2],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/rki_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX")
