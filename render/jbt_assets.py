"""Tekstur video "Paket BBQ malam tahun baru" (JBT). Semua dibuat sendiri dengan PIL (tanpa merek):
label kardus PAKET BBQ, struk HPP (6 jagung + sosis + bakso + arang 2 kg + bumbu olesan + tusuk & kemasan = Rp120.000),
label arang & bumbu, spanduk JAGUNG MANIS & OPEN PO, layar HP pre-order, layar template hitung HPP, kolom komentar.

  python3 render/jbt_assets.py OUTDIR [KCF_TEX_DIR]
"""
import os
import random
import shutil
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
KCF = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(OUT.rstrip("/")), "..", "kcf", "tex")
os.makedirs(OUT, exist_ok=True)
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
F8 = os.path.join(FD, "PlusJakartaSans-800.ttf")
F7 = os.path.join(FD, "PlusJakartaSans-700.woff")
INK = (24, 22, 20)
GREY = (110, 114, 124)
RED = (204, 40, 44)
ORANGE = (232, 118, 34)
GREEN = (30, 120, 70)
CORN = (242, 194, 48)

# rincian HPP satu paket (harga jelang tahun baru, ilustrasi)
HPP = [("Jagung manis", "6 bonggol x Rp5.000", 30000), ("Sosis", "1 pak 500 g", 32000),
       ("Bakso", "1 pak 500 g", 28000), ("Arang", "2 kg", 14000), ("Bumbu olesan", "mentega + saus", 9000),
       ("Tusuk & kemasan", "1 set", 7000)]


def F(sz, kind="b"):
    try:
        return ImageFont.truetype({"b": F8, "m": F7}[kind], sz)
    except OSError:
        return ImageFont.truetype(F8, sz)


def ctext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


def rtext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f), y), s, font=f, fill=fill)


def rp(v):
    return "Rp" + f"{v:,}".replace(",", ".")


def save(im, name):
    p = os.path.join(OUT, name)
    if name.endswith(".jpg"):
        im.convert("RGB").save(p, quality=92)
    else:
        im.save(p)


def corn_icon(d, x, y, s=1.0):
    d.ellipse((x - 26 * s, y - 70 * s, x + 26 * s, y + 70 * s), fill=CORN)
    for k in range(5):
        yy = y - 52 * s + k * 26 * s
        d.line((x - 22 * s, yy, x + 22 * s, yy), fill=(214, 160, 30), width=max(2, int(4 * s)))
    d.polygon([(x - 30 * s, y + 20 * s), (x - 6 * s, y + 96 * s), (x - 44 * s, y + 70 * s)], fill=(120, 170, 70))
    d.polygon([(x + 30 * s, y + 20 * s), (x + 6 * s, y + 96 * s), (x + 44 * s, y + 70 * s)], fill=(100, 150, 60))


def sosis_icon(d, x, y, s=1.0):
    d.rounded_rectangle((x - 70 * s, y - 20 * s, x + 70 * s, y + 20 * s), int(20 * s), fill=(196, 70, 46))
    for k in range(3):
        xx = x - 40 * s + k * 40 * s
        d.line((xx - 8 * s, y - 14 * s, xx + 8 * s, y + 14 * s), fill=(120, 30, 20), width=max(2, int(5 * s)))


def bakso_icon(d, x, y, s=1.0):
    d.line((x - 80 * s, y, x + 80 * s, y), fill=(200, 170, 120), width=max(2, int(6 * s)))
    for k in range(3):
        xx = x - 44 * s + k * 44 * s
        d.ellipse((xx - 22 * s, y - 22 * s, xx + 22 * s, y + 22 * s), fill=(150, 112, 84))


def paket():
    W, H = 1000, 700
    im = Image.new("RGB", (W, H), (214, 170, 112))
    d = ImageDraw.Draw(im)
    d.rectangle((30, 30, W - 30, H - 30), outline=(150, 100, 50), width=8)
    d.rounded_rectangle((70, 60, W - 70, 300), 30, fill=(204, 40, 44))
    ctext(d, W / 2, 78, "PAKET BBQ", F(150), (255, 255, 255))
    ctext(d, W / 2, 238, "MALAM TAHUN BARU", F(46), (255, 228, 170))
    corn_icon(d, 210, 470, 1.15)
    sosis_icon(d, 470, 430, 1.1)
    bakso_icon(d, 470, 540, 1.0)
    d.rounded_rectangle((640, 360, 920, 620), 28, fill=(30, 30, 34))
    ctext(d, 780, 378, "UNTUK", F(42), (255, 214, 120))
    ctext(d, 780, 430, "4-5", F(120), (255, 255, 255))
    ctext(d, 780, 556, "ORANG", F(46), (255, 214, 120))
    save(im, "paket_jbt.png")


def struk():
    W, H = 1000, 1500
    im = Image.new("RGB", (W, H), (252, 250, 244))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 210), fill=(30, 30, 34))
    ctext(d, W / 2, 36, "HITUNG HPP", F(78), (255, 255, 255))
    ctext(d, W / 2, 132, "1 PAKET BBQ · 4-5 ORANG", F(44), (255, 200, 110))
    ctext(d, W / 2, 238, "harga jelang tahun baru", F(36, "m"), GREY)
    y = 320
    for a, b, v in HPP:
        d.text((60, y), a, font=F(52), fill=INK)
        d.text((60, y + 66), b, font=F(36, "m"), fill=GREY)
        rtext(d, W - 60, y + 14, rp(v), F(58), INK)
        for xx in range(50, W - 50, 24):
            d.line((xx, y + 128, xx + 12, y + 128), fill=(190, 190, 196), width=3)
        y += 150
    y += 30
    d.rounded_rectangle((40, y, W - 40, y + 200), 34, fill=(255, 232, 210))
    d.text((80, y + 30), "TOTAL HPP", font=F(58), fill=(120, 40, 30))
    rtext(d, W - 80, y + 92, "Rp120.000", F(96), RED)
    save(im, "struk_jbt.png")


def label(name, top, big, sub, bg, fg=(255, 255, 255), acc=(255, 214, 120), W=600, H=760):
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    d.rectangle((24, 24, W - 24, H - 24), outline=acc, width=10)
    ctext(d, W / 2, 80, top, F(56), acc)
    ctext(d, W / 2, 230, big, F(150 if len(big) < 7 else 104), fg)
    sz = 72
    while d.textlength(sub, font=F(sz)) > W - 90:
        sz -= 4
    ctext(d, W / 2, 560, sub, F(sz), acc)
    save(im, name)


def banner(name, txt, sub, bg, fg=(255, 255, 255), W=1600, H=420):
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    d.rectangle((16, 16, W - 16, H - 16), outline=(255, 255, 255), width=10)
    ctext(d, W / 2, 50, txt, F(200), fg)
    ctext(d, W / 2, 300, sub, F(70), (255, 228, 170))
    save(im, name)


def phone_po():
    W, H = 720, 1560
    im = Image.new("RGB", (W, H), (246, 247, 250))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 210), fill=(204, 40, 44))
    ctext(d, W / 2, 40, "PRE-ORDER", F(64), (255, 255, 255))
    ctext(d, W / 2, 128, "PAKET BBQ · 31 DES", F(40), (255, 220, 160))
    names = ["Bu Rina · Blok A2", "Mas Dimas · Blok C7", "Teh Euis · Gg. Melati", "Pak Ujang · RT 03",
             "Kak Sari · Blok B1", "Bang Aldi · Gg. Mawar", "Bu Tini · RT 05", "Kang Asep · Blok D4",
             "Mbak Yuni · Blok A9", "Pak Hadi · RT 02"]
    y = 250
    for k, nm in enumerate(names):
        d.rounded_rectangle((30, y, W - 30, y + 106), 22, fill=(255, 255, 255), outline=(226, 228, 234), width=3)
        d.ellipse((52, y + 22, 114, y + 84), fill=GREEN)
        d.line((66, y + 54, 80, y + 68), fill=(255, 255, 255), width=8)
        d.line((80, y + 68, 102, y + 38), fill=(255, 255, 255), width=8)
        d.text((136, y + 20), nm, font=F(36), fill=INK)
        d.text((136, y + 64), "1 paket · lunas DP", font=F(26, "m"), fill=GREY)
        y += 122
    d.rounded_rectangle((30, y + 10, W - 30, y + 110), 26, fill=(30, 30, 34))
    ctext(d, W / 2, y + 30, "10/10 PAKET TERPESAN", F(44), (255, 214, 120))
    save(im, "scr_po_jbt.jpg")


def phone_hpp():
    W, H = 720, 1560
    im = Image.new("RGB", (W, H), (246, 247, 250))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 210), fill=(30, 110, 66))
    ctext(d, W / 2, 40, "TEMPLATE", F(64), (255, 255, 255))
    ctext(d, W / 2, 128, "HITUNG HPP JUALAN", F(42), (220, 255, 220))
    d.text((40, 240), "Bahan", font=F(30), fill=GREY)
    rtext(d, W - 40, 240, "Biaya", F(30), GREY)
    y = 290
    for a, b, v in HPP:
        d.rounded_rectangle((26, y, W - 26, y + 88), 16, fill=(255, 255, 255), outline=(226, 228, 234), width=3)
        d.text((48, y + 22), a, font=F(32, "m"), fill=INK)
        rtext(d, W - 48, y + 20, rp(v), F(34), INK)
        y += 100
    rows = [("HPP / paket", "Rp120.000", RED), ("Untung", "Rp45.000", GREEN), ("HARGA JUAL", "Rp165.000", INK)]
    y += 20
    for a, b, col in rows:
        d.rounded_rectangle((26, y, W - 26, y + 100), 20, fill=(255, 240, 222) if col == INK else (255, 255, 255))
        d.text((48, y + 28), a, font=F(36), fill=INK)
        rtext(d, W - 48, y + 22, b, F(44), col)
        y += 116
    save(im, "scr_hpp_jbt.jpg")


def comments():
    W, H = 720, 2200
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    ctext(d, W / 2, 34, "Komentar  (6.418)", F(40), INK)
    d.line((0, 110, W, 110), fill=(230, 230, 234), width=2)
    rnd = random.Random(8)
    cs = [("rina.dapur", "2! paket BBQ, tetangga udah pada nanya"), ("asep.tsk", "1 jagung bakar, di Tasik laris"),
          ("dimas", "3, minuman hangat modalnya kecil"), ("bu.tini", "2, mau buka PO dari sekarang"),
          ("ujang", "1! tahun lalu habis 200 bonggol"), ("sari.jualan", "2, HPP-ku ternyata 118 rb"),
          ("aldi", "3 wedang jahe mantap"), ("euis", "1 jagung manis keju"), ("kiki", "2, makasih templatenya"),
          ("hadi", "1, jangan ikut harga tetangga noted")]
    cols = [(206, 40, 44), (92, 56, 34), (24, 140, 84), (40, 90, 200), (201, 134, 66), (120, 60, 160)]
    y = 140
    for k, (u, t) in enumerate(cs):
        d.ellipse((34, y, 104, y + 70), fill=cols[k % 6])
        ctext(d, 69, y + 12, u[0].upper(), F(36), (255, 255, 255))
        d.text((124, y), u, font=F(30), fill=INK)
        for j, ln in enumerate(textwrap.wrap(t, 30)[:2]):
            d.text((124, y + 44 + j * 42), ln, font=F(32, "m"), fill=(36, 36, 42))
        d.text((W - 150, y + 4), f"{rnd.randint(60, 3000)} suka", font=F(24, "m"), fill=GREY)
        y += 200
    save(im, "scr_comments_jbt.jpg")


def stubs():
    for nm in ("scr_tracker.jpg", "kcf_badge.png", "note_100.png", "note_20.png"):
        src = os.path.join(KCF, nm)
        if os.path.exists(src):
            shutil.copy(src, os.path.join(OUT, nm))


if __name__ == "__main__":
    paket()
    struk()
    label("arang_jbt.png", "ARANG", "2 KG", "BATOK KELAPA", (34, 34, 38))
    label("bumbu_jbt.png", "BUMBU", "OLES", "MENTEGA + SAUS", (196, 64, 34))
    label("frozen_jbt.png", "FROZEN", "SOSIS", "500 GRAM", (32, 70, 150))
    banner("ban_jagung.png", "JAGUNG MANIS", "BAKAR · REBUS · BONGGOLAN", (30, 110, 66))
    banner("ban_po.png", "OPEN PO", "PAKET BBQ MALAM TAHUN BARU", (204, 40, 44))
    phone_po()
    phone_hpp()
    comments()
    stubs()
    print("tekstur JBT ->", OUT)
