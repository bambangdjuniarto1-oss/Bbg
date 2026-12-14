"""Tekstur video "Uang rokok vs uang beras" (ROK). Semua dibuat sendiri dengan PIL:
bungkus rokok GENERIK (tanpa merek: pita warna + tulisan 'KRETEK FILTER' + kotak peringatan teks saja), label karung
BERAS generik, buku CATATAN PENGELUARAN sebulan (30 hari x Rp35.000 = Rp1.050.000), layar HP kolom komentar. Tracker &
lencana TEMPLATE disalin dari tekstur KCF (milik kreator).

  python3 render/rok_assets.py OUTDIR [KCF_TEX_DIR]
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


def F(sz, kind="b"):
    try:
        return ImageFont.truetype({"b": F8, "m": F7}[kind], sz)
    except OSError:
        return ImageFont.truetype(F8, sz)


def ctext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


def rtext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f), y), s, font=f, fill=fill)


def save(im, name):
    p = os.path.join(OUT, name)
    if name.endswith(".jpg"):
        im.convert("RGB").save(p, quality=92)
    else:
        im.save(p)


def pack(name, band, band2):
    """muka bungkus rokok generik (tanpa merek)."""
    W, H = 600, 880
    im = Image.new("RGB", (W, H), (246, 244, 238))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 300), fill=(30, 30, 34))                    # kotak peringatan (teks saja)
    ctext(d, W / 2, 60, "PERINGATAN", F(64), (255, 255, 255))
    for k, ln in enumerate(("MEROKOK", "MEMBUNUHMU")):
        ctext(d, W / 2, 150 + k * 66, ln, F(54), (255, 255, 255))
    d.rectangle((0, 300, W, 330), fill=band2)
    d.polygon([(0, 560), (W, 470), (W, H), (0, H)], fill=band)
    d.ellipse((W / 2 - 90, 380, W / 2 + 90, 520), outline=band, width=14)
    ctext(d, W / 2, 415, "12", F(64), band)
    ctext(d, W / 2, 640, "KRETEK", F(92), (255, 255, 255))
    ctext(d, W / 2, 745, "FILTER", F(70), (255, 236, 190))
    save(im, name)


def beras():
    W, H = 800, 1000
    im = Image.new("RGB", (W, H), (248, 246, 240))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 120, W, 520), fill=(32, 118, 70))
    ctext(d, W / 2, 170, "BERAS", F(190), (255, 255, 255))
    ctext(d, W / 2, 400, "MEDIUM", F(78), (255, 232, 160))
    for k in range(5):                                                 # bulir padi sederhana
        x = 220 + k * 90
        d.ellipse((x - 18, 610, x + 18, 680), fill=(214, 166, 58))
    d.line((180, 700, 620, 700), fill=(214, 166, 58), width=10)
    ctext(d, W / 2, 760, "5 KG", F(150), (204, 40, 44))
    save(im, "beras_rok.png")


def catatan():
    """buku catatan pengeluaran rokok sebulan: 30 baris Rp35.000, total Rp1.050.000."""
    W, H = 1100, 1560
    im = Image.new("RGB", (W, H), (252, 249, 238))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 190), fill=(204, 40, 44))
    ctext(d, W / 2, 34, "CATATAN PENGELUARAN", F(64), (255, 255, 255))
    ctext(d, W / 2, 118, "ROKOK · 1 BULAN", F(46), (255, 228, 170))
    d.line((120, 190, 120, H), fill=(240, 160, 160), width=4)
    rows = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, None, 28, 29, 30]
    y = 230
    for r in rows:
        if r is None:
            ctext(d, W / 2, y - 6, "· · ·", F(52), GREY)
        else:
            d.text((150, y), f"Hari {r}", font=F(44, "m"), fill=INK)
            d.text((420, y), "1 bungkus", font=F(44, "m"), fill=GREY)
            rtext(d, W - 70, y, "Rp35.000", F(46), INK)
        d.line((60, y + 66, W - 40, y + 66), fill=(208, 216, 232), width=3)
        y += 78
    y += 20
    d.rounded_rectangle((60, y, W - 40, y + 210), 36, fill=(255, 232, 214))
    d.text((110, y + 30), "TOTAL 30 HARI", font=F(54), fill=(120, 40, 30))
    rtext(d, W - 90, y + 100, "Rp1.050.000", F(96), RED)
    save(im, "catat_rok.png")


def comments():
    W, H = 720, 2200
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    ctext(d, W / 2, 34, "Komentar  (9.312)", F(40), INK)
    d.line((0, 110, W, 110), fill=(230, 230, 234), width=2)
    rnd = random.Random(6)
    cs = [("ibu.warung", "suamiku sebulan bisa 900rb sendiri"), ("dodi", "baru sadar, itu 75 kilo beras"),
          ("sari.usaha", "pantes warungku rokok paling laku"), ("bang.rt", "udah 3 bulan berhenti, tabungan naik"),
          ("ayu", "satu bungkus = 2,5 kilo beras, ngeri"), ("pak.ojol", "sehari 2 bungkus, nggak berani ngitung"),
          ("kiki", "langsung catat mulai hari ini"), ("hendra", "produk kebiasaan, pelajaran mahal"),
          ("nita", "pengeluaran kecil yang bikin bocor"), ("ojan", "jujur, sebulan 1 juta lebih")]
    cols = [(206, 40, 44), (92, 56, 34), (24, 140, 84), (40, 90, 200), (201, 134, 66), (120, 60, 160)]
    y = 140
    for k, (u, t) in enumerate(cs):
        d.ellipse((34, y, 104, y + 70), fill=cols[k % 6])
        ctext(d, 69, y + 12, u[0].upper(), F(36), (255, 255, 255))
        d.text((124, y), u, font=F(30), fill=INK)
        for j, ln in enumerate(textwrap.wrap(t, 30)[:2]):
            d.text((124, y + 44 + j * 42), ln, font=F(32, "m"), fill=(36, 36, 42))
        d.text((W - 150, y + 4), f"{rnd.randint(80, 4000)} suka", font=F(24, "m"), fill=GREY)
        y += 200
    save(im, "scr_comments_rok.jpg")


def led_bps():
    """papan LED gedung BPS (menggantikan papan bursa): ringkasan data Maret 2026."""
    W, H = 1600, 900
    im = Image.new("RGB", (W, H), (10, 14, 26))
    d = ImageDraw.Draw(im)
    d.text((70, 50), "DATA BPS · MARET 2026", font=F(78), fill=(255, 255, 255))
    d.text((70, 160), "rata-rata pengeluaran per orang per bulan", font=F(44, "m"), fill=(150, 170, 210))
    rows = [("Rokok & tembakau", "Rp94.180", (255, 92, 84)), ("Padi-padian (beras dll.)", "Rp92.141", (120, 220, 150)),
            ("Garis kemiskinan", "Rp669.235", (255, 214, 102))]
    y = 290
    for a, b, col in rows:
        d.rectangle((60, y - 18, W - 60, y + 132), outline=(40, 52, 84), width=4)
        d.text((100, y + 20), a, font=F(64), fill=(235, 238, 245))
        rtext(d, W - 100, y + 12, b, F(84), col)
        y += 190
    save(im, "led_bursa.png")


def stubs():
    for nm in ("scr_tracker.jpg", "kcf_badge.png"):
        src = os.path.join(KCF, nm)
        if os.path.exists(src):
            shutil.copy(src, os.path.join(OUT, nm))


if __name__ == "__main__":
    pack("pack_rok_a.png", (196, 32, 40), (214, 166, 58))
    pack("pack_rok_b.png", (32, 70, 150), (214, 166, 58))
    pack("pack_rok_c.png", (30, 110, 66), (230, 230, 230))
    beras()
    catatan()
    comments()
    led_bps()
    stubs()
    print("tekstur ROK ->", OUT)
