"""buat render/scenes/bpt.json + render/scenes/bpt_sfx.json — "Gaji bupati vs ongkos politik" (BPT).
Rumus 3K: KAIL (gaji + tunjangan bupati Rp5,8 jt/bulan; ongkos jadi bupati sampai Rp30 M; sisanya siapa yang bayar?)
-> KEJUTAN 1 (5 tahun ~Rp350 jt; balik modal dari gaji > 400 tahun; survei KPK: 82% calon punya donatur, rata-rata
pengusaha setempat) -> KEJUTAN 2 (imbalan proyek & izin, dibayar APBD = pajak kamu; ICW: 354 dari 580 anggota DPR
terafiliasi bisnis) -> PELAJARAN (tiap modal nuntut balik, termasuk modal politik; hitung kapan balik modal; template
di link bio) -> CTA (berani nolak sponsor? cerita di komen; video berikutnya ongkos jadi anggota DPR; follow).
Kartu artikel 2D (cards) memuat angka bersumber, digambar terang & terbaca.

  python3 render/scenes/gen_bpt_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/bpt_words.json"))
src = open("render/scenes_bpt.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(B\d\d)", ([\d.]+)\)', src)]
CITY = set(re.search(r"CITY = \{([^}]*)\}", src, re.S).group(1).replace('"', "").replace(" ", "").replace("\n", "")
           .split(","))

CUES = [
    (5, "**Gaji bupati** di daerah kamu,"),
    (5, "kalau dijumlah sama **tunjangan jabatannya,**"),
    (4, "cuma **5,8 juta** sebulan."),
    (5, "Padahal, **ongkos** buat jadi bupati"),
    (4, "bisa sampai **30 miliar.**"),
    (5, "Terus, **sisanya** siapa yang **bayar?**"),
    (3, "**5 tahun** menjabat,"),
    (4, "gaji plus tunjangan jabatannya"),
    (4, "terkumpul sekitar **350 juta.**"),
    (4, "Kalau mau **balik modal,**"),
    (5, "**30 miliar** cuma dari gaji"),
    (5, "butuh lebih dari **400 tahun.**"),
    (3, "**Uang sebanyak itu,**"),
    (6, "jelas nggak semua dari **kantong sendiri.**"),
    (4, "**Survei KPK** menemukan **82%**"),
    (6, "calon kepala daerah mengaku **punya donatur**"),
    (4, "dan rata-rata **pengusaha setempat.**"),
    (5, "**Sponsor** itu nggak nyumbang **cuma-cuma.**"),
    (3, "Kata pimpinan **KPK,**"),
    (5, "imbalannya biasanya **proyek** dan **izin,**"),
    (6, "padahal proyek itu dibayar dari **APBD**"),
    (5, "yang isinya juga **pajak kamu.**"),
    (6, "Di **Senayan,** hubungannya malah **lebih terang.**"),
    (2, "**ICW** mencatat"),
    (5, "**354** dari **580** anggota DPR"),
    (2, "**terafiliasi bisnis.**"),
    (3, "Jadi banyak **pengusaha**"),
    (5, "yang nggak cuma **membiayai penguasa,**"),
    (4, "tapi **sekalian jadi penguasa.**"),
    (5, "Buat kamu yang **punya usaha,**"),
    (2, "**pelajarannya** sederhana."),
    (4, "Setiap **modal** yang keluar"),
    (3, "pasti **nuntut balik,**"),
    (3, "termasuk **modal politik.**"),
    (4, "Jadi biasakan **ngitung kapan**"),
    (6, "tiap rupiah di bisnismu **balik modal.**"),
    (4, "Template **Finance Business Tracker-nya**"),
    (6, "udah aku siapin di **link bio.**"),
    (2, "Jujur aja,"),
    (6, "kalau kamu yang **dibiayai 30 miliar,**"),
    (5, "kamu **berani nolak** permintaan sponsor?"),
    (3, "**Cerita** di komen,"),
    (3, "aku baca **satu-satu.**"),
    (4, "**Video berikutnya** aku hitung"),
    (4, "**ongkos jadi anggota DPR.**"),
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
    ("B01", "Gaji **bupati** kamu"),
    ("B02", "Gaji + tunjangan **Rp5,8 jt/bulan**"),
    ("B03", "Ongkos jadi bupati **Rp30 M**"),
    ("B04", "Sisanya **siapa yang bayar?**"),
    ("B05", "5 tahun ± **Rp350 juta**"),
    ("B06", "**Balik modal** dari gaji?"),
    ("B07", "Butuh **400+ tahun**"),
    ("B08", "Bukan dari **kantong sendiri**"),
    ("B09", "**82%** calon punya donatur"),
    ("B10", "Rata-rata **pengusaha setempat**"),
    ("B11", "Sponsor **nggak cuma-cuma**"),
    ("B12", "Imbalannya **proyek & izin**"),
    ("B13", "Dibayar dari **APBD**"),
    ("B14", "Isinya **pajak kamu**"),
    ("B15", "Senayan **lebih terang**"),
    ("B16", "**354 dari 580** anggota DPR"),
    ("B17", "Pengusaha **jadi penguasa**"),
    ("B18", "Buat kamu yang **punya usaha**"),
    ("B19", "Modal **nuntut balik**"),
    ("B20", "Hitung **kapan balik modal**"),
    ("B21", "Template • **link di bio**"),
    ("B22", "**Berani nolak** sponsor?"),
    ("B23", "**Cerita** di komen"),
    ("B24", "Next: ongkos jadi **anggota DPR**"),
    ("B25", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(15.4, 17.1, "Rp**352,8** JUTA", "Rp5,88 jt x 60 bulan", size=112, style="gold", y=1610),
    hero(21.45, 23.15, "± **425** TAHUN", "Rp30 M ÷ Rp70,56 jt per tahun", size=120, style="red", y=1610),
    hero(63.45, 64.9, "**MODAL BALIK?**", "uang, waktu, juga utang budi", size=96, style="gold", y=1610),
]


def card(t0, t1, kicker, title, body="", src_="", accent="#B8322A", y=1440, ts=46):
    return dict(t0=t0, t1=t1, kicker=kicker, title=title, body=body, src=src_, accent=accent, y=y, title_size=ts)


CARDS = [
    card(2.0, 5.85, "Aturan gaji kepala daerah", "Gaji pokok Rp2,1 jt + tunjangan jabatan Rp3,78 jt",
         "Total Rp5,88 juta per bulan, di luar biaya penunjang operasional.",
         "Sumber: PP 59/2000 & Keppres 68/2001", "#2E5A86", 1460, 42),
    card(6.5, 9.55, "Kajian Litbang Kemendagri", "Ongkos jadi bupati/wali kota ± Rp20–30 miliar",
         "Dikutip KPK dalam materi pendidikan antikorupsi politik.", "Sumber: ACLC KPK", "#B8322A", 1460, 42),
    card(27.8, 32.45, "Survei KPK · 2018", "82,3% calon kepala daerah mengaku punya donatur",
         "Donatur kebanyakan pengusaha.", "Sumber: KPK, dikutip Bisnis.com (2020)", "#B7791F", 1460, 42),
    card(38.0, 40.6, "Survei KPK · 2018", "Donatur berharap: izin dipermudah 95,4%, ikut tender proyek 90,7%", "",
         "Sumber: KPK, dikutip iNews & Bisnis.com (2020)", "#7A1F28", 1480, 40),
    card(50.75, 53.55, "ICW · Oktober 2024", "354 dari 580 anggota DPR 2024–2029 terafiliasi bisnis",
         "Sekitar 61% kursi.", "Sumber: ICW, dikutip Kontan & Bisnis.com", "#2E8A4E", 1460, 42),
]

COMMENTS = [dict(t=79.72, text="Jujur, susah nolak", y=1420, cps=40),
            dict(t=79.92, text="Modal sendiri aja deh", y=1570, cps=40),
            dict(t=80.12, text="Ditunggu video DPR!", y=1720, cps=40)]

KEYS = sorted({float(x) for x in re.findall(r"stamp_in\([^\n]*?fr\(sid, ([\d.]+)\)", src)})
ANCH = [3.66, 8.17, 10.85, 15.36, 18.22, 21.42, 25.48, 29.1, 36.45, 39.66, 42.02, 43.2, 46.64, 48.34, 50.66,
        56.94, 63.42, 68.6, 73.3, 76.6, 78.1, 84.4]
BIG = {t for t in KEYS if any(abs(t - a) < .12 for a in ANCH)}
PUNCH = [(t, 1.3 if t in BIG else .9) for t in KEYS]
RED = {t for t in KEYS if any(abs(t - a) < .12 for a in (8.17, 10.85, 25.48, 36.45, 42.02, 43.2, 56.94, 78.1))}
FLASH = [(t, .22 if t in BIG else .15, "r" if t in RED else "w") for t in KEYS if t in BIG or t in RED]
CHROMA = [(10.85, .3), (21.42, .3), (36.45, .3), (43.2, .35), (56.94, .35), (78.1, .35)]
PALE = [0, 0, "NONE"]

# geser frame 3D ke bawah (px @1920) agar pelat/pin di atas tidak tertutup bubble
SHIFT = {"B04": 110, "B10": 130, "B12": 60, "B17": 90, "B15": 40, "B24": 40}

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city" if sid in CITY else "neon"))
    if sid in SHIFT:
        scenes[-1]["shift_y"] = SHIFT[sid]
scenes[-1]["cta"] = .3

cfg = dict(scenes=scenes, hero=HERO, cards=CARDS, comments=COMMENTS, comment_scene="B23", bisubs=SUBS, sub_y=1190,
           sub_style=dict(en_size=60, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/bpt.json", "w"), ensure_ascii=False, indent=1)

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
        ev.append([t + .25, "clank", .18])
for c in CARDS:
    ev += [[c["t0"], "paper", .2], [c["t0"] + .05, "whoosh", .12, .35]]
ev += [
    # B01 menyelam ke pendopo kabupaten
    [0.0, "boom", .3], [0.0, "whoosh", .24, 1.4], [0.1, "crowd", .05, 1.6], [0.6, "car", .07, 1.2],
    [1.0, "horn", .06],
    # B02 slip gaji
    [1.75, "paper", .24], [2.4, "type", .1, 5], [3.66, "cash", .2], [4.0, "coin", .16], [4.3, "coin", .14],
    # B03 kampanye: massa, sorak, uang berhamburan
    [5.96, "crowd", .14, 3.4], [6.2, "cheer", .2, 1.8], [6.6, "drum", .14, 2.4], [7.0, "flutter", .2, .9],
    [7.5, "flutter", .18, .9], [8.0, "cheer", .18, 1.6], [8.17, "bass_drop", .26, 1.1],
    # B04 tanda tanya
    [9.7, "coin", .16], [10.0, "coins_pour", .14, .9], [10.6, "riser", .14, .3], [10.85, "boom", .26],
    # B05 5 tahun koin menumpuk
    [12.35, "ticks", .16, 2.6], [13.6, "coins_pour", .16, 1.4], [15.36, "cash", .22],
    # B06 batang perbandingan
    [17.3, "whoosh", .2, .7], [18.22, "bass_drop", .22, .9], [18.98, "glitch", .14, .3], [19.45, "ding", .2],
    # B07 85 periode
    [20.0, "ticks", .2, 1.4], [21.42, "boom", .24], [22.0, "heartbeat", .2, 1.2],
    # B08 blok uang jatuh di alun-alun
    [23.3, "whoosh_rev", .2, .6], [25.48, "glitch", .2, .3], [26.3, "pop", .16],
    # B09 donat 82%
    [27.4, "ticks", .16, 1.6], [29.1, "bass_drop", .24, .9], [32.12, "ding", .18],
    # B10 pin pengusaha + aliran koin
    [32.7, "ping", .18], [32.95, "ping", .16], [33.2, "ping", .16], [33.5, "coins_pour", .18, 1.4],
    # B11 rantai emas
    [35.15, "chain", .3, 1.0], [35.9, "clank", .2], [36.45, "impact", .24],
    # B12 proyek: crane, ekskavator, cap
    [37.7, "clank", .12], [38.0, "chain", .12, .8], [38.4, "steam", .08, 1.2], [39.66, "gavel", .22],
    [40.16, "gavel", .2],
    # B13 APBD: arus koin
    [41.0, "coins_pour", .2, 1.4], [42.02, "boom", .26],
    # B14 pajak kamu
    [42.6, "crowd", .06, 1.8], [42.8, "coin", .16], [43.0, "coin", .14], [43.2, "cash", .24], [43.4, "coin", .14],
    [43.7, "coins_pour", .16, .8],
    # B15 Senayan, lampu sorot
    [44.5, "riser", .14, 1.2], [45.6, "flash", .2], [46.64, "boom", .26],
    # B16 hemicycle 354/580
    [47.7, "ticks", .18, 2.4], [48.34, "bass_drop", .24, .9], [50.66, "stamp", .2], [52.54, "impact", .22],
    # B17 pengusaha duduk di kursi emas
    [53.7, "crowd", .06, 2.0], [54.5, "sparkle", .18, .9], [56.94, "glitch", .2, .35], [57.45, "impact", .26],
    [57.5, "bass_drop", .22, .9],
    # B18 jalan UMKM
    [59.3, "crowd", .08, 2.2], [59.5, "sizzle", .18, 2.0], [60.0, "motor", .08, 1.2], [60.48, "ding", .2],
    # B19 koin bumerang
    [62.0, "whoosh", .22, .7], [63.0, "whoosh_rev", .22, .7], [63.42, "coin", .2], [64.64, "impact", .22],
    # B20 hitung balik modal
    [66.2, "paper", .2], [66.6, "type", .12, 6], [67.4, "tock", .16], [67.7, "tock", .14], [68.0, "tock", .14],
    [68.6, "ding", .22],
    # B21 template
    [69.95, "notif", .22], [70.3, "sparkle", .2, .9], [73.3, "ding", .2],
    # B22 senja, berani nolak?
    [74.8, "heartbeat", .22, 1.4], [76.6, "bass_drop", .22, 1.0], [78.1, "boom", .26], [78.15, "glitch", .18, .3],
    # B23 komen
    [79.75, "notif", .22], [79.95, "notif", .22], [80.15, "notif", .22], [80.4, "notif", .2],
    # B24 kubah DPR + label harga
    [81.3, "whoosh", .24, 1.2], [83.3, "riser", .14, 1.0], [84.4, "chain", .26, .9], [84.45, "boom", .2],
    # B25 tarik mundur kota
    [86.62, "whoosh", .26, 1.8], [86.65, "riser", .16, 1.4], [86.7, "crowd", .05, 2.2], [87.6, "sparkle", .18, .9],
    [88.6, "boom", .2],
]
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/bpt_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX,", len(KEYS), "stamp")
