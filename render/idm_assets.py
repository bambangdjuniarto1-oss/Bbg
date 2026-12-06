"""Tekstur video "Indomie Rp4.000: kok untung Indofood malah turun?" (IDM).
Semua dibuat sendiri (PIL): bungkus & karton mi instan GENERIK (tanpa merek), ringkasan laporan keuangan ICBP 9M
2026 (diolah dari IDX Channel), kartu berita (judul + nama media sebagai teks, bukan logo), papan kurs, tagihan impor
gandum, sertifikat utang dolar, kalender "cek tiap bulan", papan harga warung.

  python3 render/idm_assets.py OUTDIR
"""
import math
import os
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
INK = (18, 22, 32)
GREY = (110, 116, 128)
RED = (214, 32, 40)
GREEN = (20, 150, 80)
BLUE = (31, 86, 232)
GOLD = (245, 180, 2)


def F(sz, bold=True):
    return ImageFont.truetype(os.path.join(FD, "PlusJakartaSans-800.ttf" if bold else "PlusJakartaSans-500.ttf")
                              if os.path.exists(os.path.join(FD, "PlusJakartaSans-500.ttf")) or bold
                              else os.path.join(FD, "PlusJakartaSans-800.ttf"), sz)


def ctext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


def rtext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f), y), s, font=f, fill=fill)


# ------------------------------------------------------------------ bungkus mi instan generik
def noodle_bowl(d, cx, cy, r, steam=True):
    d.ellipse((cx - r, cy - r * .35, cx + r, cy + r * .35), fill=(250, 250, 248))
    d.pieslice((cx - r, cy - r * .9, cx + r, cy + r * .9), 0, 180, fill=(232, 236, 244))
    d.ellipse((cx - r * .9, cy - r * .3, cx + r * .9, cy + r * .28), fill=(214, 150, 60))
    for k in range(9):                                      # mi keriting
        y = cy - r * .22 + k * r * .05
        pts = [(cx - r * .8 + i * r * .08, y + 6 * math.sin(i * 1.3 + k)) for i in range(21)]
        d.line(pts, fill=(246, 214, 120), width=max(3, int(r * .03)))
    d.ellipse((cx + r * .1, cy - r * .25, cx + r * .5, cy + .02 * r), fill=(255, 255, 255))     # telur
    d.ellipse((cx + r * .22, cy - r * .18, cx + r * .4, cy - r * .03), fill=(255, 190, 30))
    for k in range(5):                                      # daun bawang
        d.ellipse((cx - r * .6 + k * r * .12, cy - r * .2, cx - r * .52 + k * r * .12, cy - r * .12),
                  fill=(60, 160, 70))
    if steam:
        for k in range(3):
            x0 = cx - r * .4 + k * r * .4
            pts = [(x0 + 18 * math.sin(i * .7), cy - r * .45 - i * 14) for i in range(14)]
            d.line(pts, fill=(255, 255, 255), width=8)


def pack(name, base=(250, 196, 30), band=(220, 40, 36), title="MI GORENG", sub="RASA ORIGINAL"):
    W_, H_ = 1200, 800
    im = Image.new("RGB", (W_, H_), base)
    d = ImageDraw.Draw(im)
    for y in range(H_):                                     # gradasi halus
        t = y / H_
        d.line((0, y, W_, y), fill=tuple(int(c * (1 - .18 * t)) for c in base))
    d.polygon([(0, 0), (W_, 0), (W_, 210), (0, 300)], fill=band)
    d.polygon([(0, 300), (W_, 210), (W_, 240), (0, 330)], fill=(255, 255, 255))
    ctext(d, 600, 50, title, F(150), (255, 255, 255))
    ctext(d, 600, 360, sub, F(56), band)
    noodle_bowl(d, 600, 600, 300, steam=False)
    d.rounded_rectangle((900, 700, 1160, 780), 30, fill=(255, 255, 255))
    ctext(d, 1030, 712, "85 g", F(50), INK)
    for x in (0, W_ - 22):                                  # gerigi sambungan plastik
        for y in range(0, H_, 24):
            d.polygon([(x, y), (x + 22, y + 12), (x, y + 24)], fill=tuple(int(c * .8) for c in base))
    im.save(os.path.join(OUT, name + ".png"))


pack("pk_mie")                                              # bungkus utama (kuning-merah)
pack("pk_mie2", (226, 40, 40), (250, 196, 30), "MI KUAH", "RASA AYAM BAWANG")
pack("pk_mie3", (40, 120, 220), (250, 196, 30), "MI SOTO", "RASA SOTO")


def carton():
    W_, H_ = 1200, 800
    im = Image.new("RGB", (W_, H_), (196, 152, 98))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W_, 140), fill=(220, 40, 36))
    ctext(d, 600, 30, "MI INSTAN", F(90), (255, 255, 255))
    ctext(d, 600, 220, "40 BUNGKUS", F(120), INK)
    noodle_bowl(d, 600, 580, 230, steam=False)
    d.rectangle((0, 760, W_, 800), fill=(220, 40, 36))
    im.save(os.path.join(OUT, "carton_mie.png"))


carton()


# ------------------------------------------------------------------ ringkasan laporan keuangan (diolah)
def laporan():
    W_, H_ = 1400, 1500
    im = Image.new("RGB", (W_, H_), (250, 250, 247))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W_, 250), fill=(14, 30, 75))
    d.text((70, 50), "LAPORAN KEUANGAN", font=F(84), fill=(255, 255, 255))
    d.text((70, 155), "9 BULAN 2026  •  s.d. 30 SEPTEMBER", font=F(46), fill=(255, 200, 40))
    d.text((70, 300), "PT Indofood CBP Sukses Makmur Tbk", font=F(54), fill=INK)
    d.text((70, 372), "produsen Indomie  •  kode saham ICBP", font=F(40, False), fill=GREY)
    y = 480
    d.rectangle((60, y, W_ - 60, y + 90), fill=(232, 236, 244))
    d.text((90, y + 22), "dalam triliun rupiah", font=F(38, False), fill=GREY)
    rtext(d, 930, y + 20, "9M 2025", F(44), INK)
    rtext(d, 1320, y + 20, "9M 2026", F(44), INK)
    rows = [("Penjualan neto", "56,27", "64,45", "+14,5%", GREEN),
            ("Laba usaha", "12,74", "13,67", "+7%", GREEN),
            ("Laba bersih*", "7,1", "6,1", "-14%", RED)]
    y += 120
    for a, b, c, p, col in rows:
        d.text((90, y + 20), a, font=F(54), fill=INK)
        rtext(d, 930, y + 20, b, F(60), GREY)
        rtext(d, 1320, y + 20, c, F(70), INK)
        d.rounded_rectangle((1000, y + 120, 1320, y + 190), 30, fill=col)
        ctext(d, 1160, y + 128, p, F(46), (255, 255, 255))
        d.line((90, y + 220, W_ - 90, y + 220), fill=(214, 218, 226), width=4)
        y += 250
    d.text((90, y + 30), "* diatribusikan kepada pemilik entitas induk", font=F(36, False), fill=GREY)
    d.text((90, y + 90), "Diolah dari IDX Channel, 30/10/2026", font=F(36, False), fill=GREY)
    im.save(os.path.join(OUT, "lapkeu.png"))


laporan()


# ------------------------------------------------------------------ kartu berita (judul asli + nama media sbg teks)
def news_card(name, media, col, date, title, W=1200):
    ft, fb, fd = F(58), F(36), F(32, False)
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
    im.save(os.path.join(OUT, name + ".png"))


NEWS = [
    ("nw_icbp", "IDX Channel", (200, 30, 40), "30 Okt 2026",
     "Laba Produsen Indomie (ICBP) Turun 14 Persen Jadi Rp6,1 Triliun hingga Kuartal III"),
    ("nw_kurs", "KONTAN", (200, 30, 40), "2 Des 2026",
     "Jeblok ke Rekor Baru, Kurs Rupiah Tembus Rp 18.425 Per Dolar AS"),
    ("nw_gandum", "Databoks", (230, 120, 20), "2026",
     "Australia Negara Pemasok Biji Gandum Terbesar untuk Indonesia pada 2025"),
    ("nw_indf", "KONTAN", (200, 30, 40), "Nov 2026",
     "Laba INDF dan ICBP Turun pada Kuartal III-2026, Cermati Rekomendasi Analis"),
    ("nw_dapur", "Kompas.com", (20, 70, 160), "15 Mei 2026",
     "Rupiah Melemah Mulai Hantam Dapur Warga: Harga Tahu, Tempe, hingga Mi Instan Terancam Naik"),
]
for n in NEWS:
    news_card(*n)


# ------------------------------------------------------------------ papan kurs LED
def kurs():
    W_, H_ = 1600, 900
    im = Image.new("RGB", (W_, H_), (6, 6, 10))
    d = ImageDraw.Draw(im)
    for y in range(0, H_, 6):
        d.line((0, y, W_, y), fill=(14, 14, 20), width=1)
    ctext(d, W_ / 2, 60, "KURS HARI INI", F(80), (255, 196, 40))
    ctext(d, W_ / 2, 190, "USD / IDR", F(130), (240, 240, 240))
    ctext(d, W_ / 2, 360, "18.200+", F(300), (255, 60, 80))
    ctext(d, W_ / 2, 750, "JISDOR 4 DES 2026: Rp18.417", F(64), (255, 196, 40))
    im.save(os.path.join(OUT, "kurs_idm.png"))


kurs()


# ------------------------------------------------------------------ tagihan impor gandum
def tagihan():
    W_, H_ = 1000, 1040
    im = Image.new("RGB", (W_, H_), (252, 251, 246))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W_, 200), fill=(176, 120, 40))
    ctext(d, W_ / 2, 40, "TAGIHAN", F(80), (255, 255, 255))
    ctext(d, W_ / 2, 128, "IMPOR GANDUM / TAHUN", F(46), (255, 236, 190))
    rows = [("Volume", "± 11 juta ton"), ("Harga", "± US$270/ton"), ("Total", "± US$3 miliar")]
    y = 260
    for a, b in rows:
        d.text((70, y), a, font=F(52, False), fill=GREY)
        rtext(d, W_ - 70, y, b, F(56), INK)
        y += 110
    d.line((70, y + 10, W_ - 70, y + 10), fill=(200, 200, 200), width=5)
    ctext(d, W_ / 2, y + 60, "Rupiah melemah Rp1.000", F(54), INK)
    ctext(d, W_ / 2, y + 150, "+ Rp3 TRILIUN", F(110), RED)
    ctext(d, W_ / 2, y + 330, "hitungan kasar", F(40, False), GREY)
    for k in range(24):                                      # tepi sobekan bawah
        x = k * W_ / 24
        d.polygon([(x, H_), (x + W_ / 48, H_ - 26), (x + W_ / 24, H_)], fill=(30, 30, 40))
    im.save(os.path.join(OUT, "tagihan.png"))


tagihan()


# ------------------------------------------------------------------ sertifikat utang dolar
def obligasi():
    W_, H_ = 1500, 1000
    im = Image.new("RGB", (W_, H_), (236, 244, 232))
    d = ImageDraw.Draw(im)
    d.rectangle((24, 24, W_ - 24, H_ - 24), outline=(30, 110, 60), width=18)
    d.rectangle((60, 60, W_ - 60, H_ - 60), outline=(196, 160, 60), width=6)
    ctext(d, W_ / 2, 120, "SURAT UTANG", F(110), (30, 90, 50))
    ctext(d, W_ / 2, 270, "dalam DOLAR AS", F(70), INK)
    ctext(d, W_ / 2, 420, "US$", F(260), (30, 110, 60))
    ctext(d, W_ / 2, 760, "dibayar pakai dolar  •  dicatat dalam rupiah", F(44, False), GREY)
    d.ellipse((W_ - 300, 800, W_ - 120, 920), outline=(196, 40, 40), width=10)
    ctext(d, W_ - 210, 832, "SAH", F(44), (196, 40, 40))
    im.save(os.path.join(OUT, "obligasi.png"))


obligasi()


# ------------------------------------------------------------------ kalender "cek tiap bulan"
def cal12():
    W_, H_ = 1200, 1240
    im = Image.new("RGB", (W_, H_), (247, 248, 251))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W_, 220), fill=(31, 86, 232))
    ctext(d, W_ / 2, 34, "CEK HPP", F(90), (255, 255, 255))
    ctext(d, W_ / 2, 140, "TIAP BULAN", F(60), (255, 200, 40))
    names = ["JAN", "FEB", "MAR", "APR", "MEI", "JUN", "JUL", "AGU", "SEP", "OKT", "NOV", "DES"]
    for i, nm in enumerate(names):
        r, c = divmod(i, 3)
        x0, y0 = 60 + c * 370, 270 + r * 240
        d.rounded_rectangle((x0, y0, x0 + 330, y0 + 210), 26, fill=(31, 86, 232) if i < 11 else (232, 236, 244))
        ctext(d, x0 + 165, y0 + 20, nm, F(64), (255, 255, 255) if i < 11 else (60, 70, 96))
        if i < 11:
            d.line([(x0 + 110, y0 + 140), (x0 + 150, y0 + 180), (x0 + 230, y0 + 105)], fill=(255, 200, 40), width=20)
    im.save(os.path.join(OUT, "cal12.png"))


cal12()


# ------------------------------------------------------------------ papan harga warung (kapur)
def board_warung():
    W_, H_ = 1000, 1000
    im = Image.new("RGB", (W_, H_), (29, 36, 33))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W_ - 1, H_ - 1), outline=(122, 85, 50), width=34)
    ctext(d, W_ / 2, 70, "HARGA MI", F(96), (255, 255, 255))
    d.line((200, 200, 800, 200), fill=(63, 198, 255), width=6)
    d.text((110, 270), "2016", font=F(80), fill=(200, 200, 200))
    rtext(d, 890, 270, "Rp2.000", F(96), (200, 200, 200))
    d.line((560, 320, 900, 320), fill=(230, 60, 60), width=10)
    d.text((110, 470), "2026", font=F(90), fill=(255, 200, 40))
    rtext(d, 890, 460, "Rp4.000", F(120), (255, 200, 40))
    ctext(d, W_ / 2, 700, "per bungkus", F(60, False), (233, 228, 216))
    im.save(os.path.join(OUT, "board_mie.png"))


board_warung()


# ------------------------------------------------------------------ papan nama warmindo (latar kuning, tulisan merah)
def sign_warmindo():
    W_, H_ = 2000, 420
    im = Image.new("RGB", (W_, H_), (250, 200, 30))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W_, 40), fill=(214, 32, 40))
    d.rectangle((0, H_ - 40, W_, H_), fill=(214, 32, 40))
    ctext(d, 760, 80, "WARMINDO", F(210), (200, 24, 32))
    d.rounded_rectangle((1560, 110, 1940, 310), 40, fill=(214, 32, 40))
    ctext(d, 1750, 130, "24 JAM", F(110), (255, 255, 255))
    im.save(os.path.join(OUT, "sg_warmindo.png"))


sign_warmindo()
print("ok", sorted(os.listdir(OUT)))
