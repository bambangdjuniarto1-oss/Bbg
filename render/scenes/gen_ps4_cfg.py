"""buat render/scenes/ps4.json + render/scenes/ps4_sfx.json — "Persib: brand & bobotoh satu mesin" (PS4).
Rumus 3K: KAIL (yang ngomongin Persib: aktor, musisi, akun media fans, bobotoh nobar — bukan karyawan; Ganindra
Bimo: jersey untuk Zlatan & Nico Paz, final Piala Dunia, sebagai bobotoh) -> KEJUTAN (IG 11 juta, nomor 2 Asia;
18 laga kandang tak terkalahkan; Hodak & Tolic soal dukungan bobotoh; brand + tim satu mesin; 16 sponsor) ->
PELAJARAN (identitas, ruang pelanggan bersuara, kualitas produk) -> CTA (dari kota mana? komen; follow).

  python3 render/scenes/gen_ps4_cfg.py [WORDS.json]
"""
import json
import re
import sys

WORDS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "render/scenes/ps4_words.json"))
src = open("render/scenes_ps4.py").read()
TL = [(a, float(b)) for a, b in re.findall(r'\("(P\d\d)", ([\d.]+)\)', src)]
END = float(re.search(r"END_T = ([\d.]+)", src).group(1))
CITY = set(re.search(r"CITY = \{([^}]*)\}", src, re.S).group(1).replace('"', "").replace(" ", "").split(","))

CUES = [
    "Coba lihat siapa aja yang **ngomongin Persib.**",
    "Ada **aktor,**",
    "**musisi** yang bikin **lagu khusus** buat Persib,",
    "**akun media fans** yang pengikutnya **jutaan,**",
    "sampai **Bobotoh biasa**",
    "yang bikin **nobar di kolong jembatan.**",
    "**Nggak satu pun** dari mereka",
    "**karyawan Persib.**",
    "**Ganindra Bimo** contohnya.",
    "Dia ngasih **jersey Persib**",
    "ke **Zlatan Ibrahimovic** dan **Nico Paz,**",
    "dan datang ke **final Piala Dunia**",
    "pakai **jersey Persib.**",
    "Semua itu dia lakukan",
    "**sebagai Bobotoh.**",
    "Semua suara itu bikin **Instagram Persib**",
    "tembus **11 juta pengikut,**",
    "**nomor 2 di Asia.**",
    "Tapi efeknya **nggak berhenti**",
    "di **media sosial.**",
    "**Musim lalu** Persib",
    "**nggak terkalahkan 18 laga beruntun** di **GBLA,**",
    "dan **pelatihnya** bilang",
    "**dukungan Bobotoh** adalah **keuntungan besar**",
    "setiap main di **kandang.**",
    "**Musim ini,** pelatih barunya bilang",
    "atmosfernya malah **lebih luar biasa**",
    "dari musim lalu.",
    "Di sinilah **brand** dan **tim**",
    "jadi **satu mesin.**",
    "**Prestasi** bikin Bobotoh **bangga,**",
    "rasa bangga bikin mereka **bersuara,**",
    "suara mereka **menarik sponsor,**",
    "dan **sponsor** bikin tim **makin kuat.**",
    "Buktinya, musim ini ada",
    "**16 sponsor.**",
    "Buat kamu yang **punya usaha,**",
    "ada **3 pelajaran** dari sini.",
    "**Pertama,** punya **identitas**",
    "yang bikin orang **bangga,**",
    "**bukan cuma logo.**",
    "**Kedua,** kasih **ruang pelanggan**",
    "ikut **bersuara,**",
    "karena **cerita mereka** lebih **dipercaya**",
    "daripada **iklanmu.**",
    "**Ketiga,** jaga **kualitas produk,**",
    "karena **brand** dan **produk** itu",
    "**satu mesin** yang saling mendorong.",
    "**Bobotoh,** kamu nonton Persib",
    "dari **kota mana?**",
    "**Tulis di komen,**",
    "kita lihat seberapa **luas birunya.**",
    "**Follow** biar nggak ketinggalan, fren.",
]
CUES = [(len(re.sub(r"\*\*", "", c).split()), c) for c in CUES]


def norm(x):
    return re.sub(r"[^0-9a-z]", "", x.lower())


assert sum(c[0] for c in CUES) == len(WORDS), (sum(c[0] for c in CUES), len(WORDS))
SUB_Y = 1700
SUBY = [(88.7, 93.1, 1200), (93.1, 99.0, 1250)]     # P22 (kartu komentar di bawah), P23 (CTA follow di bawah)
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
    ("P01", "Siapa aja yang **ngomongin Persib?**"),
    ("P02", "**Aktor**, **musisi**, **akun fans**"),
    ("P03", "Bobotoh **nobar di kolong jembatan**"),
    ("P04", "**Bukan** karyawan Persib"),
    ("P05", "Contoh: **Ganindra Bimo**"),
    ("P06", "Jersey Persib untuk **Zlatan** & **Nico Paz**"),
    ("P07", "**Final Piala Dunia** pakai jersey Persib"),
    ("P08", "Semua **sebagai Bobotoh**"),
    ("P09", "IG Persib **11 juta+** · no. 2 Asia"),
    ("P10", "Efeknya **sampai ke jalan**"),
    ("P11", "**18 laga** kandang tak terkalahkan"),
    ("P12", "Bobotoh = **keuntungan besar**"),
    ("P13", "Atmosfer **makin luar biasa**"),
    ("P14", "Brand + tim = **satu mesin**"),
    ("P15", "Prestasi > bangga > **suara** > sponsor"),
    ("P16", "**16 sponsor** musim ini"),
    ("P17", "**3 pelajaran** buat usahamu"),
    ("P18", "1. **Identitas** yang dibanggakan"),
    ("P19", "2. Pelanggan **ikut bersuara**"),
    ("P20", "3. Jaga **kualitas produk**"),
    ("P21", "Nonton Persib **dari kota mana?**"),
    ("P22", "**Tulis di komen**"),
    ("P23", "**Follow** biar nggak ketinggalan"),
]

HERO = [
    hero(28.9, 31.7, "**11.102.627**", "pengikut IG @persib · Instastatistics, 20 Des 2026", size=104, style="gold",
         count=dict(t0=28.9, t1=29.9, frm=0, to=11102627, fmt="{}")),
    hero(36.7, 38.5, "**18** laga", "kandang beruntun tak terkalahkan · GBLA", size=110, style="gold",
         count=dict(t0=36.7, t1=37.4, frm=0, to=18, fmt="{}")),
    hero(63.27, 65.45, "**16** sponsor", "musim 2026/27 · 6 sponsor baru", size=110, style="gold",
         count=dict(t0=63.27, t1=63.9, frm=0, to=16, fmt="{}")),
]


def card(t0, t1, kicker, title, body="", src_="", accent="#1F5BB8", y=1180, ts=42):
    return dict(t0=t0, t1=t1, kicker=kicker, title=title, body=body, src=src_, accent=accent, y=y, title_size=ts)


CARDS = []   # sumber sudah tampil di kartu berita 3D (outlet + tanggal); daftar lengkap di caption

COMMENTS = [dict(t=89.2, text="Garut hadir, biru sampai pelosok", y=1420, cps=40),
            dict(t=89.45, text="Tasik hadir, Persib nu aing!", y=1570, cps=40),
            dict(t=89.7, text="Makassar jauh, tetap biru!", y=1720, cps=40)]

KEYS = sorted({float(x) for x in re.findall(r"stamp_in\([^\n]*?fr\(sid, ([\d.]+)\)", src)} |
              {float(x) for x in re.findall(r"label\([^\n]*?sid, ([\d.]+)\)", src)})
ANCH = [1.1, 1.97, 2.65, 5.03, 9.6, 12.65, 13.95, 16.87, 18.17, 19.9, 24.32, 28.9, 30.44, 33.73, 36.7, 41.0, 45.84,
        50.59, 51.76, 53.16, 55.33, 57.46, 59.5, 63.27, 67.56, 72.41, 77.53, 83.89, 88.8, 90.52]
BIG = {t for t in KEYS if any(abs(t - a) < .12 for a in ANCH)}
PUNCH = [(t, 1.3 if t in BIG else .9) for t in KEYS]
for t in (12.65, 28.9, 36.7, 63.27):
    PUNCH.append((t + .2, 1.5))
FLASH = [(t, .2, "w") for t in KEYS if t in BIG]
CHROMA = [(12.65, .3), (28.9, .25), (50.59, .25), (63.27, .25)]
PALE = [0, 0, "NONE"]

SHIFT = {"P02": 150, "P03": 150, "P04": 150, "P05": 180, "P06": 150, "P07": 150, "P08": 150, "P09": 150,
         "P14": 130, "P15": 120, "P16": 150, "P18": 150, "P19": 150, "P20": 150, "P21": 60, "P22": 60}

scenes = []
for sid, bub in S:
    scenes.append(dict(id=sid, bubble=bub, labels=[], tilt=0, theme="city" if sid in CITY else "neon"))
    if sid in SHIFT:
        scenes[-1]["shift_y"] = SHIFT[sid]
scenes[-1]["cta"] = .3

cfg = dict(scenes=scenes, hero=HERO, cards=CARDS, comments=COMMENTS, comment_scene="P22", bisubs=SUBS, sub_y=SUB_Y,
           sub_style=dict(en_size=58, id_size=34, max_w=860),
           fx=dict(punch=PUNCH, flash=FLASH, chroma=CHROMA, pale=PALE), keywords=[])
json.dump(cfg, open("render/scenes/ps4.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- SFX padat: tiap pelat/animasi berbunyi + suasana.
ev = []
for sid, t in TL[1:]:
    ev.append([t - .25, "whoosh_low", .2, .55])
for fn, tt_ in re.findall(r"(pop_in|stamp_in|slam|drop|label|pic|news|phone|xmark)\([^\n]*?(?:fr\(sid, |sid, )([\d.]+)",
                          src):
    t = float(tt_)
    if fn in ("pop_in",):
        ev.append([t, "pop", .15])
    elif fn in ("stamp_in", "label"):
        ev.append([t, "stamp", .26])
    elif fn == "slam":
        ev += [[t + .2, "impact", .3], [t + .22, "bass_drop", .2, .8]]
    elif fn in ("pic", "news"):
        ev += [[t, "paper", .2], [t + .03, "whoosh", .12, .35]]
    elif fn == "phone":
        ev.append([t + .1, "notif", .2])
    elif fn == "xmark":
        ev += [[t, "impact", .3], [t + .02, "glitch", .16, .3]]
    else:
        ev.append([t + .25, "clank", .14])
for c in CARDS:
    ev += [[c["t0"], "paper", .18], [c["t0"] + .05, "whoosh", .12, .35]]
for sid, t in TL:   # suasana stadion/kota: sorak penonton
    nxt = dict(TL).get(f"P{int(sid[1:]) + 1:02d}", END)
    if sid in ("P11", "P12", "P13"):
        ev.append([t + .05, "crowd", .14, nxt - t - .1])
    elif sid in ("P01", "P10", "P17"):
        ev.append([t + .05, "crowd", .06, nxt - t - .1])
ev += [
    # P01 kota luas: menyelam, gelembung obrolan
    [0.0, "boom", .28], [0.0, "whoosh", .24, 1.4], [0.3, "notif", .14], [0.6, "notif", .14], [0.9, "notif", .16],
    [1.1, "sparkle", .14, .8],
    # P02 aktor, musisi (alunan), akun fans
    [2.7, "ding", .14], [3.4, "sparkle", .12, .7], [5.05, "notif", .2], [6.1, "ticks", .14, .5],
    # P03 jembatan + nobar
    [7.6, "clank", .16], [7.9, "crowd", .1, 2.6], [9.1, "cheer", .14, 1.2],
    # P04 bukan karyawan
    [11.9, "pop", .16], [12.65, "boom", .22],
    # P05-P08 Ganindra Bimo
    [13.9, "riser", .12, .6], [15.6, "flutter", .16, .9], [16.87, "cheer", .1, 1.0], [18.17, "cheer", .1, .9],
    [19.9, "crowd", .1, 2.2], [20.95, "sparkle", .14, .8], [24.32, "boom", .2], [24.4, "sparkle", .16, 1.0],
    # P09 IG: angka naik, podium
    [27.4, "notif", .22], [28.9, "ticks", .18, 1.0], [29.9, "ding", .22], [30.44, "boom", .2], [30.64, "cheer", .12, 1.1],
    # P10 konvoi di jalan
    [32.5, "cheer", .14, 2.4], [33.6, "horn", .12, .6],
    # P11 18 laga
    [36.7, "ticks", .2, .9], [37.5, "boom", .22],
    # P12/P13 pelatih + tribun
    [39.66, "paper", .14], [41.0, "boom", .2], [41.1, "cheer", .16, 1.4], [44.6, "paper", .14], [45.84, "boom", .2],
    [45.9, "cheer", .18, 1.8],
    # P14 roda gigi
    [48.62, "clank", .2], [49.55, "clank", .2], [49.7, "ticks", .12, 1.2], [50.59, "bass_drop", .22, 1.0],
    # P15 siklus
    [51.76, "ding", .18], [53.16, "ding", .18], [55.33, "ding", .18], [57.46, "ding", .18], [59.5, "riser", .14, .6],
    [60.1, "boom", .2],
    # P16 16 sponsor
    [61.1, "ticks", .16, 2.0], [63.27, "boom", .24], [63.3, "sparkle", .16, 1.0],
    # P17 3 pelajaran di kota
    [65.7, "notif", .12], [66.2, "notif", .12], [67.56, "ding", .18],
    # P18-P20 pelajaran
    [69.4, "clank", .14], [71.33, "cheer", .1, 1.2], [72.41, "ding", .2], [75.14, "notif", .14], [75.6, "notif", .14],
    [76.53, "sparkle", .14, .8], [78.64, "glitch", .14, .3], [80.55, "clank", .18], [82.35, "clank", .18],
    [81.0, "ding", .2], [83.89, "bass_drop", .22, 1.0], [85.15, "riser", .12, .8],
    # P21/P22 peta biru
    [86.5, "ping", .18], [87.1, "ticks", .16, 1.6], [89.2, "notif", .22], [89.45, "notif", .22], [89.7, "notif", .22],
    [90.4, "whoosh", .14, .8], [91.31, "sparkle", .18, 1.2],
    # P23 tarik mundur kota + kembang api
    [93.13, "whoosh", .24, 1.2], [93.2, "riser", .14, 1.0], [93.3, "crowd", .08, 2.0], [93.6, "boom", .22],
    [93.7, "sparkle", .18, .8], [94.3, "boom", .18],
]
# lapisan padat tambahan: kilat kamera, kembang api konvoi, busur peta, konfeti
import random as _r
_rn = _r.Random(7)
for t0, t1, n_ in ((13.9, 15.25, 10), (19.5, 22.3, 12)):
    for k in range(n_):
        ev.append([round(t0 + (t1 - t0) * k / n_ + _rn.uniform(0, .08), 3), "tick", .1])
for t in (32.2, 32.9, 33.5, 34.2, 34.7):
    ev += [[t, "boom", .14], [t + .12, "sparkle", .1, .5]]
for nm, t in (("JAKARTA", 87.1), ("SURABAYA", 87.45), ("MEDAN", 87.6), ("MAKASSAR", 87.75), ("DENPASAR", 87.85),
              ("PALEMBANG", 87.95), ("BALIKPAPAN", 88.05), ("PONTIANAK", 88.15), ("JAYAPURA", 88.25), ("PADANG", 88.45),
              ("MANADO", 88.55), ("AMBON", 88.7)):
    ev.append([t - .2, "whoosh", .06, .3])
for sid, t in TL:
    if sid not in CITY and sid not in ("P21", "P22"):
        ev.append([t + .1, "sparkle", .06, .9])
ev.sort(key=lambda e: e[0])
json.dump(ev, open("render/scenes/ps4_sfx.json", "w"), indent=0)
print(len(SUBS), "subtitle,", len(ev), "SFX,", len(KEYS), "stamp")
