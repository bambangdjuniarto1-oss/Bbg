"""buat render/scenes/rok.json + render/scenes/rok_sfx.json — "Uang rokok vs uang beras" (ROK).
Rumus 3K: KAIL (nggak punya uang beli beras tapi rokok nggak putus; kisah Ustaz Solmed) -> KEJUTAN 1 (sebungkus
Rp35 rb = 2,5 kg beras; sebulan Rp1.050.000 vs garis kemiskinan Rp669.235) -> KEJUTAN 2 (BPS Maret 2026: rokok &
tembakau Rp94.180 > padi-padian Rp92.141; rokok kretek filter urutan kedua setelah beras di garis kemiskinan) ->
PELAJARAN (produk kebiasaan; pengeluaran kecil rutin bikin bocor; catat sebulan, template di link bio) -> CTA.
Kartu artikel 2D (cards) memuat angka bersumber, digambar terang & terbaca.

  python3 render/scenes/gen_rok_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/rok_words.json"))
src = open("render/scenes_rok.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(R\d\d)", ([\d.]+)\)', src)]
CITY = set(re.search(r"CITY = \{([^}]*)\}", src, re.S).group(1).replace('"', "").replace(" ", "").replace("\n", "")
           .split(","))

CUES = [
    (5, "Kamu pasti pernah lihat orang"),
    (5, "yang bilang **nggak punya uang**"),
    (3, "buat **beli beras,**"),
    (5, "tapi **rokoknya** nggak pernah **putus.**"),
    (5, "**Ustaz Solmed** bahkan pernah cerita,"),
    (4, "dia masuk **bisnis rokok**"),
    (4, "setelah ada orang datang"),
    (5, "**minta beras** sambil bawa **rokok.**"),
    (3, "Coba kita **hitung.**"),
    (4, "**Sebungkus** rokok **35 ribu**"),
    (5, "itu setara **2,5 kilo beras.**"),
    (3, "Kalau **sehari sebungkus,**"),
    (6, "sebulan habis **1 juta 50 ribu,**"),
    (5, "padahal **garis kemiskinan** per orang"),
    (4, "cuma **669 ribu** sebulan."),
    (6, "Dan ini **bukan** cerita **1-2 orang.**"),
    (5, "**Data BPS** Maret tahun ini"),
    (3, "menunjukkan orang Indonesia"),
    (5, "ternyata **lebih banyak** belanja **rokok**"),
    (2, "daripada **beras.**"),
    (5, "Di hitungan **garis kemiskinan** pun,"),
    (3, "**rokok kretek filter**"),
    (4, "ada di **urutan kedua,**"),
    (3, "persis setelah **beras.**"),
    (5, "Buat kamu yang **punya usaha,**"),
    (5, "ini pelajaran soal **produk kebiasaan.**"),
    (5, "Barang yang sudah jadi **kebiasaan**"),
    (6, "**tetap dibeli** walaupun **uang lagi sempit,**"),
    (5, "makanya **bisnis rokok susah mati.**"),
    (4, "Tapi buat **dompet** kita,"),
    (4, "**pengeluaran kecil** yang **rutin**"),
    (6, "justru paling **bikin bocor** tanpa terasa."),
    (4, "Coba **catat sebulan** aja,"),
    (3, "kamu **pasti kaget.**"),
    (4, "Template **Finance Business Tracker-nya**"),
    (6, "udah aku siapin di **link bio.**"),
    (2, "Jujur aja,"),
    (4, "**uang rokok** di rumahmu"),
    (3, "sebulan habis **berapa?**"),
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
    d = dict(t0=t0, t1=t1, text=text, sub=sub, style=style, size=size, y=y, stroke=True)
    if count:
        d["count"] = count
    return d


S = [
    ("R01", "Nggak punya uang **buat beras?**"),
    ("R02", "Tapi rokoknya **nggak putus**"),
    ("R03", "Ustaz Solmed **masuk bisnis rokok**"),
    ("R04", "Minta beras, **bawa rokok**"),
    ("R05", "Coba **kita hitung**"),
    ("R06", "Sebungkus = **2,5 kg beras**"),
    ("R07", "Sebulan **Rp1,05 juta**"),
    ("R08", "Garis kemiskinan **Rp669 ribu**"),
    ("R09", "Bukan **1–2 orang**"),
    ("R10", "**Data BPS** Maret 2026"),
    ("R11", "Rokok **> beras**"),
    ("R12", "Rokok **urutan kedua**"),
    ("R13", "**Produk kebiasaan**"),
    ("R14", "Tetap dibeli **walau sempit**"),
    ("R15", "Bisnis rokok **susah mati**"),
    ("R16", "Pengeluaran kecil **bikin bocor**"),
    ("R17", "**Catat sebulan**"),
    ("R18", "Template • **link di bio**"),
    ("R19", "Uang rokok **di rumahmu?**"),
    ("R20", "**Cerita** di komen"),
    ("R21", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(20.0, 22.85, "Rp**1.050.000**", "30 hari x Rp35.000", size=116, style="red", y=1610,
         count=dict(t0=20.05, t1=21.7, frm=35000, to=1050000, fmt="{}")),
    hero(59.3, 60.3, "= **75 KG** BERAS", "Rp1.050.000 ÷ Rp14.000/kg", size=112, style="gold", y=1610),
]


def card(t0, t1, kicker, title, body="", src_="", accent="#B8322A", y=1440, ts=46):
    return dict(t0=t0, t1=t1, kicker=kicker, title=title, body=body, src=src_, accent=accent, y=y, title_size=ts)


CARDS = [
    card(6.7, 9.35, "Kisah Ustaz Solmed", "Mulai bisnis rokok herbal (2020) setelah tetangga minta beras sambil "
         "bawa rokok", "", "Sumber: CNN Indonesia (2024)", "#2E5A86", 1460, 40),
    card(24.6, 27.1, "BPS · Maret 2026", "Garis kemiskinan Rp669.235 per orang per bulan",
         "Naik 9,86% dari Rp609.160 (Maret 2025).", "Sumber: BPS", "#B7791F", 1460, 42),
    card(34.3, 36.8, "BPS · Susenas Maret 2026", "Rokok & tembakau Rp94.180 vs padi-padian Rp92.141",
         "Rata-rata pengeluaran per kapita per bulan.", "Sumber: BPS, dikutip Databoks & RRI", "#B8322A", 1460, 42),
    card(39.4, 42.65, "BPS · Garis kemiskinan Maret 2026", "Perkotaan: beras 20,52%, rokok kretek filter 10,83%",
         "Perdesaan: beras 24,60%, rokok kretek filter 10,18%.", "Sumber: BPS", "#7A1F28", 1460, 40),
]

COMMENTS = [dict(t=68.2, text="Bapakku sehari 2 bungkus", y=1420, cps=40),
            dict(t=68.42, text="Baru sadar habis segini", y=1570, cps=40),
            dict(t=68.64, text="Mulai catat dari sekarang", y=1720, cps=40)]

KEYS = sorted({float(x) for x in re.findall(r"stamp_in\([^\n]*?fr\(sid, ([\d.]+)\)", src)})
ANCH = [3.3, 4.86, 8.45, 11.42, 13.06, 15.2, 17.3, 24.5, 28.31, 30.1, 33.8, 39.82, 45.8, 48.9, 51.9, 56.08, 59.36,
        62.72, 66.6, 67.05]
BIG = {t for t in KEYS if any(abs(t - a) < .12 for a in ANCH)}
PUNCH = [(t, 1.3 if t in BIG else .9) for t in KEYS]
RED = {t for t in KEYS if any(abs(t - a) < .12 for a in (4.86, 11.42, 15.2, 28.31, 33.8, 39.82, 51.9, 56.08, 59.36,
                                                          66.6))}
FLASH = [(t, .22 if t in BIG else .15, "r" if t in RED else "w") for t in KEYS if t in BIG or t in RED]
CHROMA = [(4.86, .3), (15.2, .3), (28.31, .35), (33.8, .3), (39.82, .3), (56.08, .35), (66.6, .35)]
PALE = [0, 0, "NONE"]

# geser frame 3D ke bawah (px @1920) agar pelat/pin di atas tidak tertutup bubble
SHIFT = {}

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city" if sid in CITY else "neon"))
    if sid in SHIFT:
        scenes[-1]["shift_y"] = SHIFT[sid]
scenes[-1]["cta"] = .3

cfg = dict(scenes=scenes, hero=HERO, cards=CARDS, comments=COMMENTS, comment_scene="R20", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/rok.json", "w"), ensure_ascii=False, indent=1)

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
ev += [
    # R01 menyelam ke warung sembako
    [0.0, "boom", .3], [0.0, "whoosh", .24, 1.4], [0.1, "crowd", .05, 3.6], [0.6, "motor", .07, 1.4],
    [1.2, "horn", .05], [3.3, "impact", .26],
    # R02 perokok: korek, bungkus berjatuhan
    [4.05, "lighter", .26], [4.3, "tick", .14], [4.47, "tick", .14], [4.64, "tick", .14], [4.81, "tick", .14],
    [4.98, "tick", .14], [5.15, "tick", .14], [5.32, "tick", .14], [5.49, "tick", .14], [5.66, "tick", .14],
    # R03 pabrik kretek
    [6.4, "mill", .1, 2.8], [6.6, "steam", .1, 2.0], [9.0, "whoosh_low", .2, .5],
    # R04 rumah: minta beras sambil merokok
    [9.5, "crowd", .04, 2.6], [10.0, "lighter", .22], [10.5, "glass", .14], [11.42, "glitch", .18, .3],
    # R05 kalkulator
    [12.8, "type", .2, 5], [13.06, "ding", .2],
    # R06 timbangan
    [14.6, "clank", .2], [15.3, "chain", .14, .6], [17.2, "clank", .22], [17.4, "chain", .14, .6],
    [18.2, "ding", .22],
    # R07 kalender 30 hari + penghitung
    [19.95, "ticks", .2, 1.1], [20.05, "coins_pour", .16, 1.6], [21.7, "cash", .26], [21.72, "bass_drop", .2, .9],
    # R08 bar vs garis kemiskinan
    [22.9, "whoosh", .2, .7], [24.45, "coin", .18], [25.2, "scan", .16, .8], [25.6, "heartbeat", .2, 1.4],
    # R09 perokok di mana-mana + pin
    [27.2, "whoosh", .22, 1.0], [27.3, "crowd", .07, 2.6], [27.7, "ping", .16], [28.0, "ping", .14],
    [28.3, "ping", .14], [28.6, "ping", .14], [28.9, "ping", .14],
    # R10 kantor BPS
    [30.0, "news", .2], [30.6, "scan", .16, 1.2],
    # R11 rokok > padi-padian
    [33.3, "whoosh", .18, .6], [34.6, "pop", .2], [35.6, "pop", .18], [35.82, "ding", .18],
    # R12 podium
    [37.0, "riser", .14, 1.6], [38.55, "impact", .2], [39.82, "boom", .26], [41.45, "impact", .2],
    # R13 warung sembako
    [42.75, "crowd", .07, 4.4], [43.4, "cash", .18], [45.0, "lighter", .16], [45.8, "sparkle", .2, .9],
    # R14 pembeli silih berganti
    [47.6, "crowd", .06, 3.2], [49.0, "cash", .2], [49.9, "coin", .16], [50.0, "cash", .18], [50.8, "coin", .14],
    # R15 pabrik kretek, panah naik
    [51.0, "mill", .1, 2.0], [51.3, "riser", .16, .7], [51.9, "boom", .26],
    # R16 dompet bocor: koin menetes
    [53.6, "coin", .14], [53.82, "coin", .13], [54.04, "coin", .13], [54.26, "coin", .13], [54.48, "coin", .13],
    [54.7, "coin", .13], [54.92, "coin", .13], [55.14, "coin", .13], [55.36, "coin", .13], [55.58, "coin", .13],
    [55.8, "coin", .13], [56.02, "coin", .13], [56.24, "coin", .12], [56.46, "coin", .12], [56.68, "coin", .12],
    [56.9, "coin", .12], [56.08, "glitch", .18, .3],
    # R17 catatan pengeluaran
    [57.6, "paper", .24], [58.1, "type", .14, 6], [59.36, "bass_drop", .24, 1.0],
    # R18 template
    [60.35, "notif", .22], [60.7, "sparkle", .2, .9], [62.72, "ding", .2],
    # R19 senja di rumah
    [64.0, "heartbeat", .2, 2.6], [64.3, "pop", .16], [66.6, "impact", .22], [67.05, "boom", .26],
    # R20 komen
    [68.15, "notif", .22], [68.35, "notif", .22], [68.55, "notif", .22], [68.8, "notif", .2],
    # R21 tarik mundur kota
    [70.35, "whoosh", .26, 1.6], [70.4, "riser", .16, 1.2], [70.5, "crowd", .05, 1.9], [71.4, "sparkle", .18, .9],
    [71.9, "boom", .2],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/rok_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX,", len(KEYS), "stamp")
