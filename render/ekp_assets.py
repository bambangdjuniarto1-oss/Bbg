"""Tekstur video "Rp400 miliar muter di Bandung tiap Persib main" (EKP).
Foto (Adhitia, Graha Persib, GBLA, Illume Coffee) TIDAK disimpan di repo: disalin/dipangkas dari folder unduhan ke
OUTDIR. Skrip ini menggambar tekstur buatan sendiri: layar TV siaran nobar (ilustrasi), kalender jadwal main,
kartu kutipan, papan menu kafe.

  python3 render/ekp_assets.py OUTDIR
"""
import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")


def F(sz):
    return ImageFont.truetype(os.path.join(FD, "PlusJakartaSans-800.ttf"), sz)


def ctext(d, xy, s, f, fill):
    w = d.textlength(s, font=f)
    d.text((xy[0] - w / 2, xy[1]), s, font=f, fill=fill)


# ---------------------------------------------------------------- layar TV: siaran laga (ilustrasi generik)
def tv(name, seed=1, score="1 - 0", minute="67'"):
    W_, H_ = 1600, 900
    im = Image.new("RGB", (W_, H_), "#1E7A35")
    d = ImageDraw.Draw(im)
    # perspektif lapangan dari kamera tribun
    for k in range(12):
        y0 = 120 + k * 65
        d.rectangle((0, y0, W_, y0 + 65), fill="#23893C" if k % 2 else "#1D7633")
    d.rectangle((0, 0, W_, 120), fill="#0D1B3D")
    for k in range(60):                                      # penonton di tribun belakang
        x = k * 27 + 5
        d.ellipse((x, 60 + (k % 3) * 14, x + 18, 78 + (k % 3) * 14), fill=("#2F6BFF", "#F4F7FF", "#1F3F99")[k % 3])
    d.line((0, 135, W_, 135), fill="white", width=6)
    d.line((800, 135, 800, H_), fill="white", width=6)
    d.ellipse((620, 380, 980, 620), outline="white", width=6)
    rnd = random.Random(seed)
    for k in range(9):                                      # pemain biru vs merah
        for col in ("#1F56E8", "#D7262F"):
            x, y = rnd.uniform(120, 1480), rnd.uniform(190, 840)
            r = 14 + (y - 190) / 40
            d.ellipse((x - r, y - 2.6 * r, x + r, y), fill=col)
            d.ellipse((x - r * .6, y - 3.6 * r, x + r * .6, y - 2.5 * r), fill="#E8B98F")
    d.ellipse((790, 610, 812, 632), fill="white")
    # papan skor
    d.rounded_rectangle((40, 30, 560, 104), 14, fill="#0B1330")
    d.rectangle((40, 30, 230, 104), fill="#1F56E8")
    d.text((62, 44), "PERSIB", font=F(40), fill="white")
    d.text((250, 44), score, font=F(40), fill="#FFC21B")
    d.text((380, 44), "LAWAN", font=F(40), fill="white")
    d.rounded_rectangle((580, 30, 700, 104), 14, fill="#F5B402")
    d.text((598, 44), minute, font=F(40), fill="#0B1330")
    d.rounded_rectangle((1380, 30, 1560, 96), 12, fill="#E3262F")
    d.text((1404, 42), "LIVE", font=F(38), fill="white")
    im = im.filter(ImageFilter.GaussianBlur(.8))
    im.save(os.path.join(OUT, name + ".png"))


tv("tv_match", 1)
tv("tv_match2", 5, "2 - 1", "81'")


# ---------------------------------------------------------------- kalender jadwal main
def calendar():
    W_, H_ = 1200, 1240
    im = Image.new("RGB", (W_, H_), "#F7F8FB")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W_, 210), fill="#1F56E8")
    ctext(d, (600, 36), "JADWAL PERSIB MAIN", F(70), "white")
    ctext(d, (600, 122), "= KALENDER JUALAN", F(56), "#FFC21B")
    days = ["SEN", "SEL", "RAB", "KAM", "JUM", "SAB", "MIN"]
    cw = W_ / 7
    for i, s in enumerate(days):
        ctext(d, (cw * i + cw / 2, 232), s, F(36), "#0B1330" if i < 5 else "#E3262F")
    match = {6, 13, 20, 27, 10, 24}
    start = 2
    for n in range(1, 32):
        k = n - 1 + start
        r, c = divmod(k, 7)
        x0, y0 = c * cw + 8, 290 + r * 155
        box = (x0, y0, x0 + cw - 16, y0 + 140)
        if n in match:
            d.rounded_rectangle(box, 18, fill="#1F56E8")
            ctext(d, ((box[0] + box[2]) / 2, y0 + 10), str(n), F(54), "white")
            bx, by = (box[0] + box[2]) / 2, y0 + 104
            d.ellipse((bx - 20, by - 20, bx + 20, by + 20), fill="white", outline="#0B1330", width=4)
            d.regular_polygon((bx, by, 9), 5, fill="#0B1330")
        else:
            d.rounded_rectangle(box, 18, fill="#E6E9F0")
            ctext(d, ((box[0] + box[2]) / 2, y0 + 10), str(n), F(54), "#3A4560")
    im.save(os.path.join(OUT, "cal_ekp.png"))


calendar()


# ---------------------------------------------------------------- kartu kutipan (parafrase, sumber jelas)
def quote_card(photo):
    W_, H_ = 1600, 900
    im = Image.new("RGB", (W_, H_), "#0B1330")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 16, H_), fill="#1F56E8")
    ph = Image.open(photo).convert("RGB")
    s = 900 / ph.height
    ph = ph.resize((int(ph.width * s), 900))
    ph = ph.crop((max(0, (ph.width - 600) // 2), 0, max(0, (ph.width - 600) // 2) + 600, 900))
    im.paste(ph, (16, 0))
    g = Image.new("L", (300, 900))
    for x in range(300):
        ImageDraw.Draw(g).line((x, 0, x, 900), fill=int(255 * x / 300))
    im.paste(Image.new("RGB", (300, 900), "#0B1330"), (316, 0), g)
    d.text((700, 70), "“", font=F(200), fill="#1F56E8")
    lines = ["Persib bagian dari", "denyut nadi Bandung,", "ikut mendorong", "ekonomi kreatif."]
    for i, l in enumerate(lines):
        d.text((700, 250 + i * 98), l, font=F(76), fill="#FFC21B" if i in (1,) else "white")
    d.text((700, 690), "Adhitia Putra Herawan", font=F(46), fill="white")
    d.text((700, 750), "Deputy CEO PT Persib Bandung Bermartabat", font=F(32), fill="#9FB4E8")
    d.text((700, 800), "(parafrase, peluncuran Bandros Jalan-Jalan Persib, Okt 2025)", font=F(26), fill="#7E8DB3")
    im.save(os.path.join(OUT, "quote_adh.png"))


if os.path.exists(os.path.join(OUT, "ph_adhitia.jpg")):
    quote_card(os.path.join(OUT, "ph_adhitia.jpg"))


# ---------------------------------------------------------------- papan kapur menu kafe
def chalk(name, title, rows):
    W_, H_ = 900, 1200
    im = Image.new("RGB", (W_, H_), "#1D2421")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W_ - 1, H_ - 1), outline="#7A5532", width=34)
    ctext(d, (450, 80), title, F(84), "#FFFFFF")
    d.line((140, 200, 760, 200), fill="#3FC6FF", width=6)
    for i, (a, b, col) in enumerate(rows):
        y = 260 + i * 210
        d.text((90, y), a, font=F(58), fill=col)
        d.text((90, y + 80), b, font=F(46), fill="#E9E4D8")
    im.save(os.path.join(OUT, name + ".png"))


chalk("menu_nobar", "MATCHDAY", [("PROMO NOBAR", "2 kopi + camilan", "#FFC21B"),
                                 ("PAKET JAM TANDING", "19.00 - 21.00", "#3FC6FF"),
                                 ("MENU BIRU", "blue latte / soda biru", "#6FA0FF"),
                                 ("KICK-OFF", "datang lebih awal", "#FFFFFF")])
print("ok")
