"""Tekstur video "Es kopi Rp20.000 vs upah barista" (KCF). Semua dibuat sendiri dengan PIL: papan menu kedai,
billboard iklan es kopi susu GENERIK, layar HP (utas keluhan barista, pernyataan maaf, banjir komentar, Finance
Business Tracker), kartu berita (judul + nama media sebagai TEKS, bukan logo), uang kertas ilustrasi (bukan desain
uang asli), kalender 2019, buku catatan biaya. Nama merek kopi hanya ditulis sebagai teks biasa.

  python3 render/kcf_assets.py OUTDIR
"""
import os
import random
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
F8 = os.path.join(FD, "PlusJakartaSans-800.ttf")
F7 = os.path.join(FD, "PlusJakartaSans-700.woff")
FS = os.path.join(FD, "RobotoSlab-700.woff")
INK = (24, 18, 14)
CREAM = (246, 236, 214)
BROWN = (92, 56, 34)
CARAMEL = (201, 134, 66)
RED = (214, 38, 46)
GREEN = (22, 150, 88)
GREY = (112, 116, 126)


def F(sz, kind="b"):
    p = {"b": F8, "m": F7, "s": FS}[kind]
    try:
        return ImageFont.truetype(p, sz)
    except OSError:
        return ImageFont.truetype(F8, sz)


def check(d, x, y, s, col, w=None):
    """tanda centang digambar (font tidak punya glyph ✓)."""
    d.line([(x, y + .55 * s), (x + .38 * s, y + .9 * s), (x + s, y + .1 * s)], fill=col, width=w or max(3, int(s * .18)),
           joint="curve")


def ctext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


def save(im, name):
    p = os.path.join(OUT, name)
    if name.endswith(".jpg"):
        im.convert("RGB").save(p, quality=92)
    else:
        im.save(p)


# ------------------------------------------------------------------ papan menu (kapur)
def menu_board():
    W, H = 1400, 900
    im = Image.new("RGB", (W, H), (30, 33, 30))
    d = ImageDraw.Draw(im)
    rnd = random.Random(3)
    for _ in range(2600):                     # tekstur kapur
        x, y = rnd.randrange(W), rnd.randrange(H)
        c = rnd.randrange(38, 52)
        d.point((x, y), fill=(c, c + 3, c))
    d.rectangle((14, 14, W - 15, H - 15), outline=(170, 120, 70), width=14)
    ctext(d, W / 2, 50, "MENU", F(110), (250, 244, 228))
    d.line((W / 2 - 170, 182, W / 2 + 170, 182), fill=(232, 176, 92), width=6)
    items = [("ES KOPI SUSU", "20K", True), ("AMERICANO", "18K", False), ("CAFFE LATTE", "25K", False),
             ("MATCHA LATTE", "25K", False), ("COKLAT", "22K", False), ("ES TEH LEMON", "15K", False)]
    for k, (n, p, hot) in enumerate(items):
        y = 230 + k * 104
        col = (255, 210, 110) if hot else (240, 236, 224)
        d.text((110, y), n, font=F(66), fill=col)
        d.text((W - 110 - d.textlength(p, font=F(70)), y - 2), p, font=F(70), fill=col)
        if hot:
            d.rounded_rectangle((W - 420, y + 4, W - 290, y + 70), 18, fill=(214, 38, 46))
            ctext(d, W - 355, y + 13, "BEST", F(40), (255, 255, 255))
    save(im, "menu_kcf.png")


# ------------------------------------------------------------------ billboard iklan (generik)
def cup_icon(d, cx, cy, s, coffee=(150, 92, 52), milk=(236, 214, 180)):
    """ikon gelas es kopi susu datar (plastik bening, dua lapis, sedotan)."""
    top, bot, h = 120 * s, 88 * s, 300 * s
    d.polygon([(cx - top, cy - h / 2), (cx + top, cy - h / 2), (cx + bot, cy + h / 2), (cx - bot, cy + h / 2)],
              fill=(240, 244, 248))
    mid = cy - h * .02
    d.polygon([(cx - top * .93, cy - h * .38), (cx + top * .93, cy - h * .38), (cx + top * .88 - 6 * s, mid),
               (cx - top * .88 + 6 * s, mid)], fill=milk)
    d.polygon([(cx - top * .88 + 6 * s, mid), (cx + top * .88 - 6 * s, mid), (cx + bot * .94, cy + h / 2 - 8 * s),
               (cx - bot * .94, cy + h / 2 - 8 * s)], fill=coffee)
    for k in range(4):
        x = cx - 60 * s + k * 38 * s
        d.rounded_rectangle((x, cy - h * .34 + (k % 2) * 22 * s, x + 40 * s, cy - h * .34 + 40 * s + (k % 2) * 22 * s),
                            8 * s, fill=(255, 255, 255))
    d.rounded_rectangle((cx - top - 10 * s, cy - h / 2 - 22 * s, cx + top + 10 * s, cy - h / 2 + 6 * s), 10 * s,
                        fill=(250, 250, 252))
    d.polygon([(cx + 20 * s, cy - h / 2 - 20 * s), (cx + 44 * s, cy - h / 2 - 20 * s), (cx + 84 * s, cy - h / 2 - 150 * s),
               (cx + 60 * s, cy - h / 2 - 150 * s)], fill=(28, 28, 30))


def billboard():
    W, H = 1600, 900
    im = Image.new("RGB", (W, H), (246, 226, 188))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 110), fill=BROWN)
    d.rectangle((0, H - 90, W, H), fill=BROWN)
    d.ellipse((980, 120, 1520, 660), fill=(232, 176, 92))
    cup_icon(d, 1250, 470, 1.25)
    d.text((80, 170), "ES KOPI", font=F(190), fill=BROWN)
    d.text((80, 360), "SUSU", font=F(190), fill=BROWN)
    d.rounded_rectangle((80, 590, 800, 770), 40, fill=RED)
    ctext(d, 440, 610, "Rp20.000", F(120), (255, 255, 255))
    ctext(d, W / 2, 18, "SEGER TIAP PAGI", F(64), (246, 226, 188))
    ctext(d, W / 2, H - 78, "ANTAR · AMBIL · DINE-IN", F(54), (246, 226, 188))
    save(im, "bb_kcf.png")


# ------------------------------------------------------------------ layar HP
def phone_bg(W=720, H=1480, col=(250, 250, 252)):
    im = Image.new("RGB", (W, H), col)
    d = ImageDraw.Draw(im)
    d.text((40, 26), "08.47", font=F(30), fill=INK)
    d.text((W - 150, 26), "● ● ▮", font=F(26), fill=INK)
    return im, d


def post(d, x, y, W, user, txt, likes, rnd, av_col):
    d.ellipse((x, y, x + 74, y + 74), fill=av_col)
    ctext(d, x + 37, y + 14, user[0].upper(), F(38), (255, 255, 255))
    d.text((x + 94, y + 2), user, font=F(30), fill=INK)
    d.text((x + 94 + d.textlength(user, font=F(30)) + 14, y + 6), f"{rnd.randint(1, 9)}j", font=F(26, "m"), fill=GREY)
    lines = textwrap.wrap(txt, 30)
    for k, ln in enumerate(lines):
        d.text((x + 94, y + 48 + k * 46), ln, font=F(34, "m"), fill=(30, 30, 36))
    yy = y + 58 + len(lines) * 46
    d.text((x + 94, yy), f"{likes} suka   ·   {rnd.randint(40, 900)} balasan", font=F(26, "m"), fill=GREY)
    d.line((x, yy + 52, W - 30, yy + 52), fill=(228, 230, 234), width=2)
    return yy + 74


def feed():
    W, H = 720, 2600
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 130), fill=(255, 255, 255))
    ctext(d, W / 2, 34, "Utas", F(50), INK)
    d.rounded_rectangle((34, 140, W - 34, 214), 37, fill=(240, 241, 244))
    d.text((70, 158), "cari:  kopi calf barista", font=F(32, "m"), fill=GREY)
    rnd = random.Random(5)
    posts = [("barista.pagi", "9 jam kerja, upahnya 100rb sehari. lembur bisa sampai 5 jam, tambahannya cuma 20rb.",
              "12,4rb"),
             ("eks.barista", "datang 30 menit lebih awal nggak dihitung. closing molor terus.", "8,1rb"),
             ("anak.bar", "udah 3 tahun kerja, statusnya masih 'training'.", "6,9rb"),
             ("pelanggan.setia", "be nice sama barista ya. mereka garda terdepan.", "15,2rb"),
             ("kopi.lover", "pantes antre terus, baristanya cuma 2 orang", "4,3rb"),
             ("tukang.ngopi", "semoga cepat dibenahi. aku masih mau beli kok.", "3,8rb")]
    cols = [(214, 38, 46), (92, 56, 34), (22, 150, 88), (40, 90, 200), (201, 134, 66), (120, 60, 160)]
    y = 250
    for k, (u, t, lk) in enumerate(posts):
        y = post(d, 34, y, W, u, t, lk, rnd, cols[k % len(cols)])
    save(im, "scr_feed.jpg")


def statement():
    W, H = 720, 1480
    im, d = phone_bg(W, H, (252, 249, 242))
    d.rounded_rectangle((34, 110, W - 34, 300), 30, fill=BROWN)
    ctext(d, W / 2, 140, "PERNYATAAN", F(52), (255, 244, 224))
    ctext(d, W / 2, 210, "RESMI", F(52), (255, 210, 120))
    ctext(d, W / 2, 360, "Kami mohon maaf", F(50), INK)
    body = ("kepada seluruh tim, baik yang masih aktif maupun yang sudah tidak bersama kami. Kami sedang meninjau "
            "status hubungan kerja serta skema kompensasi dan benefit seluruh tim.")
    for k, ln in enumerate(textwrap.wrap(body, 30)):
        ctext(d, W / 2, 440 + k * 50, ln, F(34, "m"), (60, 56, 52))
    y = 440 + 50 * len(textwrap.wrap(body, 30)) + 60
    for k, (t, c) in enumerate((("STATUS KERJA", RED), ("SKEMA GAJI", CARAMEL), ("BENEFIT", GREEN))):
        d.rounded_rectangle((90, y + k * 120, W - 90, y + k * 120 + 92), 46, fill=c)
        ctext(d, W / 2, y + k * 120 + 20, t + " DITINJAU", F(40), (255, 255, 255))
    ctext(d, W / 2, H - 110, "ilustrasi, diringkas dari pernyataan", F(26, "m"), GREY)
    save(im, "scr_maaf.jpg")


def comments():
    W, H = 720, 2200
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    ctext(d, W / 2, 34, "Komentar  (12.418)", F(40), INK)
    d.line((0, 110, W, 110), fill=(230, 230, 234), width=2)
    rnd = random.Random(9)
    cs = [("rina_k", "naikin gaji baristanya dong"), ("budi.s", "BPJS-nya mana min?"),
          ("tari", "lembur 5 jam 20rb itu beneran??"), ("ojan", "pantes baristanya pada resign"),
          ("sinta.ngopi", "aku tetap beli asal digaji layak"), ("fajar", "tolong dijawab min, jangan dihapus"),
          ("dewi", "kasian, mereka yang tiap pagi senyum"), ("arif", "bisnis rame tapi timnya capek"),
          ("lia", "semoga cepat dibenahi ya"), ("raka", "upah 100rb buat 9 jam, hmm")]
    cols = [(214, 38, 46), (92, 56, 34), (22, 150, 88), (40, 90, 200), (201, 134, 66), (120, 60, 160)]
    y = 140
    for k, (u, t) in enumerate(cs):
        d.ellipse((34, y, 104, y + 70), fill=cols[k % 6])
        ctext(d, 69, y + 12, u[0].upper(), F(36), (255, 255, 255))
        d.text((124, y), u, font=F(30), fill=INK)
        d.text((124, y + 44), t, font=F(34, "m"), fill=(36, 36, 42))
        d.text((W - 150, y + 20), f"{rnd.randint(80, 4000)} suka", font=F(24, "m"), fill=GREY)
        y += 184
    save(im, "scr_comments.jpg")


def tracker():
    """Finance Business Tracker (template spreadsheet milik kreator): ringkasan + tabel biaya + grafik."""
    W, H = 720, 1480
    im, d = phone_bg(W, H, (255, 255, 255))
    d.rectangle((0, 80, W, 210), fill=(18, 120, 76))
    ctext(d, W / 2, 98, "FINANCE BUSINESS", F(46), (255, 255, 255))
    ctext(d, W / 2, 152, "TRACKER", F(46), (255, 232, 140))
    d.rectangle((0, 210, W, 264), fill=(232, 240, 236))
    for k, h in enumerate(("Pos", "Bulan ini", "Catat?")):
        d.text((30 + k * 250, 222), h, font=F(28), fill=(18, 90, 60))
    rows = [("Penjualan", "Rp96 jt", True), ("Bahan baku", "Rp38 jt", True), ("Sewa", "Rp9 jt", True),
            ("Gaji layak", "Rp24 jt", True), ("Lembur", "Rp3 jt", True), ("BPJS", "Rp2 jt", True),
            ("Cad. pesangon", "Rp1 jt", True), ("Listrik & air", "Rp3 jt", True)]
    for k, (a, b, ok) in enumerate(rows):
        y = 280 + k * 74
        if k % 2:
            d.rectangle((0, y - 8, W, y + 64), fill=(247, 249, 248))
        d.text((30, y + 8), a, font=F(30, "m"), fill=INK)
        d.text((290, y + 8), b, font=F(30, "m"), fill=INK)
        d.rounded_rectangle((560, y + 6, 640, y + 50), 12, fill=(22, 150, 88))
        check(d, 586, y + 12, 30, (255, 255, 255), 6)
    y = 280 + len(rows) * 74 + 20
    d.rounded_rectangle((30, y, W - 30, y + 120), 24, fill=(255, 244, 214))
    d.text((60, y + 16), "LABA BERSIH ASLI", font=F(30), fill=(140, 90, 20))
    d.text((60, y + 58), "Rp16 jt", font=F(48), fill=(18, 120, 76))
    y += 150
    for k, v in enumerate((.42, .55, .5, .68, .62, .8)):
        x = 60 + k * 104
        d.rectangle((x, y + 260 - v * 260, x + 70, y + 260), fill=(22, 150, 88) if k < 5 else (240, 160, 40))
    d.line((40, y + 262, W - 40, y + 262), fill=(180, 186, 190), width=3)
    ctext(d, W / 2, H - 90, "contoh angka, bukan data usaha mana pun", F(24, "m"), GREY)
    save(im, "scr_tracker.jpg")


def badge():
    S = 600
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((0, 0, S - 1, S - 1), fill=(18, 120, 76))
    d.ellipse((26, 26, S - 27, S - 27), outline=(255, 255, 255), width=10)
    d.rounded_rectangle((180, 120, 420, 330), 20, fill=(255, 255, 255))
    for k in range(3):
        d.rectangle((210, 160 + k * 52, 390, 172 + k * 52), fill=(18, 120, 76))
    ctext(d, S / 2, 360, "TEMPLATE", F(70), (255, 255, 255))
    ctext(d, S / 2, 440, "GRATIS CEK", F(44), (255, 232, 140))
    save(im, "kcf_badge.png")


# ------------------------------------------------------------------ kartu berita
def news_card(name, media, col, date, title, W=1200):
    ft, fb, fd = F(58), F(36), F(32, "m")
    lines = textwrap.wrap(title, 34)[:4]
    H = 130 + 74 * len(lines) + 46
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 1, H - 1], 34, fill=(255, 255, 255, 255))
    d.rounded_rectangle([0, 0, 18, H - 1], 9, fill=col)
    bw = int(fb.getlength(media)) + 44
    d.rounded_rectangle([52, 30, 52 + bw, 30 + 62], 31, fill=col)
    d.text((52 + 22, 40), media, font=fb, fill="white")
    d.text((52 + bw + 24, 44), date, font=fd, fill=GREY)
    for k, ln in enumerate(lines):
        d.text((52, 120 + 74 * k), ln, font=ft, fill=INK)
    save(im, name + ".png")


NEWS = [
    ("nw_viral", "AyoJakarta", (200, 30, 40), "Des 2026",
     "Viral Curhatan Karyawan Kopi Calf, Mengaku Underpaid dan Overworked meski Bisnis Berkembang"),
    ("nw_lembur", "Jatim TIMES", (20, 70, 160), "10 Des 2026",
     "Ramai Keluhan Eks Barista Calf, Sebut Lembur 5 Jam dan Long Shift Beruntun"),
    ("nw_khl", "Pikiran Rakyat", (16, 110, 160), "Des 2026",
     "Wagub Jabar: Standar Hidup Masyarakat Setidaknya Butuh Rp100 Ribu per Hari"),
]


# ------------------------------------------------------------------ uang ilustrasi + kalender + buku catatan
def note(name, value, col1, col2, W=1200, H=560):
    im = Image.new("RGB", (W, H), col1)
    d = ImageDraw.Draw(im)
    for i in range(0, W + H, 14):                    # guilloche sederhana
        d.line((i, 0, i - H, H), fill=col2, width=2)
    d.rounded_rectangle((26, 26, W - 27, H - 27), 30, outline=(255, 255, 255), width=10)
    d.ellipse((W - 300, 50, W - 60, 290), fill=col2)
    ctext(d, W - 180, 110, "Rp", F(96), (255, 255, 255))
    d.text((80, 150), value, font=F(190), fill=(255, 255, 255))
    d.text((86, 360), "RUPIAH · ILUSTRASI", font=F(54), fill=(255, 240, 240))
    save(im, name)


def calendar():
    W, H = 600, 680
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 40, W - 1, H - 1), 36, fill=(255, 255, 255))
    d.rounded_rectangle((0, 40, W - 1, 230), 36, fill=RED)
    d.rectangle((0, 180, W - 1, 230), fill=RED)
    for x in (150, 450):
        d.rounded_rectangle((x - 18, 0, x + 18, 90), 14, fill=(60, 60, 66))
    ctext(d, W / 2, 96, "TAHUN", F(76), (255, 255, 255))
    ctext(d, W / 2, 290, "2019", F(220), INK)
    save(im, "cal_2019.png")


def ledger():
    W, H = 900, 1200
    im = Image.new("RGB", (W, H), (252, 246, 226))
    d = ImageDraw.Draw(im)
    for y in range(160, H, 76):
        d.line((0, y, W, y), fill=(170, 200, 230), width=3)
    d.line((110, 0, 110, H), fill=(230, 120, 120), width=4)
    d.text((140, 50), "CATATAN BIAYA", font=F(70, "s"), fill=(40, 50, 90))
    rows = [("Bahan baku", "v", GREEN), ("Sewa tempat", "v", GREEN), ("Listrik & air", "v", GREEN),
            ("Gaji layak", "?", RED), ("Lembur", "?", RED), ("BPJS", "?", RED), ("Pesangon", "?", RED)]
    for k, (a, b, c) in enumerate(rows):
        y = 180 + k * 136
        d.text((140, y), a, font=F(66, "s"), fill=(40, 50, 90))
        if b == "v":
            check(d, W - 160, y + 4, 70, c, 12)
        else:
            d.text((W - 150, y - 6), b, font=F(84), fill=c)
    save(im, "ledger.png")


def stubs():
    """pengganti logo pihak ketiga yang dibutuhkan kota QRIS (teks biasa, bukan logo resmi)."""
    dl = os.path.join(OUT, "_dl")
    os.makedirs(dl, exist_ok=True)
    im = Image.new("RGBA", (900, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((20, 10), "SCAN", font=F(240), fill=(20, 20, 24))
    im.save(os.path.join(dl, "QRIS_Logo.png"))
    im.save(os.path.join(dl, "bi_logo.png"))
    Image.new("RGBA", (600, 320), (200, 200, 200, 255)).save(os.path.join(dl, "Flag_of_the_United_States.png"))
    return dl


menu_board()
billboard()
feed()
statement()
comments()
tracker()
badge()
for n in NEWS:
    news_card(*n)
note("note_100.png", "100.000", (205, 52, 78), (176, 32, 58))
note("note_20.png", "20.000", (46, 140, 96), (30, 110, 74))
calendar()
ledger()
print("dl", stubs())
print("ok", sorted(f for f in os.listdir(OUT) if not f.startswith("_")))
