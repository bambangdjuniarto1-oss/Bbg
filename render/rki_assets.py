"""Tekstur video "Rokok ilegal: setorannya Rp0, duitnya ke mana?" (RKI, part 2 cukai rokok).
Semua dibuat sendiri (PIL): kartu berita (judul + nama media sebagai teks, bukan logo), papan LED kampanye cek pita
cukai, layar HP kalkulator. Bungkus rokok GENERIK (dipakai ulang dari GGM: pack_front / pack_polos / pita).

  python3 render/rki_assets.py OUTDIR [SRC_TEX_DIR]
"""
import os
import shutil
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
SRC = sys.argv[2] if len(sys.argv) > 2 else None
os.makedirs(OUT, exist_ok=True)
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
INK = (18, 22, 32)
GREY = (110, 116, 128)
RED = (214, 32, 40)
GOLD = (245, 180, 2)


def F(sz, bold=True):
    p = os.path.join(FD, "PlusJakartaSans-800.ttf" if bold else "PlusJakartaSans-500.ttf")
    if not os.path.exists(p):
        p = os.path.join(FD, "PlusJakartaSans-800.ttf")
    return ImageFont.truetype(p, sz)


def ctext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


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
    ("nw_share", "Fortune IDN", (200, 30, 40), "30 Okt 2026",
     "Rokok Ilegal Merajalela, Negara Terancam Kehilangan Cukai Rp40 Triliun"),
    ("nw_cme", "Bisnis.com", (20, 70, 160), "9 Apr 2026",
     "Riset: Rokok Ilegal Tekan Penerimaan Negara Rp25 Triliun per Tahun"),
    ("nw_cita", "KONTAN", (200, 30, 40), "14 Sep 2026",
     "CITA: Rokok Ilegal Marak, Potensi Penerimaan Negara Hilang Rp59,86 Triliun"),
    ("nw_sita", "DDTCNews", (16, 120, 90), "16 Nov 2026",
     "DJBC Tindak 17.108 Kasus Rokok Ilegal, Sitaan Capai 1,7 Miliar Batang"),
    ("nw_beredar", "Bisnis.com", (20, 70, 160), "12 Jan 2026",
     "Segini Jumlah Batang Rokok Ilegal yang Ditindak 2025, Belasan Miliar Masih Berkeliaran"),
]
for n in NEWS:
    news_card(*n)


def billboard():
    """papan LED kampanye umum (bukan materi resmi instansi)."""
    W_, H_ = 1600, 900
    im = Image.new("RGB", (W_, H_), (8, 10, 22))
    d = ImageDraw.Draw(im)
    for y in range(0, H_, 6):
        d.line((0, y, W_, y), fill=(14, 18, 36))
    d.rectangle((0, 0, W_, 44), fill=RED)
    d.rectangle((0, H_ - 44, W_, H_), fill=RED)
    ctext(d, W_ / 2, 110, "SEBELUM BELI ROKOK", F(92), (255, 255, 255))
    ctext(d, W_ / 2, 250, "CEK PITA CUKAI", F(190), GOLD)
    # pita cukai sederhana (ilustrasi generik)
    d.rounded_rectangle((420, 520, 1180, 700), 26, fill=(28, 150, 90))
    d.rounded_rectangle((444, 544, 1156, 676), 18, outline=(230, 255, 240), width=6)
    ctext(d, W_ / 2, 568, "PITA CUKAI", F(84), (240, 255, 246))
    ctext(d, W_ / 2, 760, "TANPA PITA = ILEGAL", F(78), (255, 120, 120))
    im.save(os.path.join(OUT, "bb_rki.png"))


billboard()

if SRC:
    for f in ("pack_front.png", "pack_polos.png", "pita.png", "scr_sheet.png", "gs_badge.png"):
        if os.path.exists(os.path.join(SRC, f)):
            shutil.copy(os.path.join(SRC, f), os.path.join(OUT, f))
print("ok", sorted(os.listdir(OUT)))
