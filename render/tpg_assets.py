"""Tekstur video "Gorengan, tepung & bisnis yang dekat kekuasaan" (TPG). Semua dibuat sendiri dengan PIL: billboard
iklan gorengan GENERIK, papan LED bursa (kode grup generik, ilustrasi), buku kas usaha gorengan (masuk/keluar,
contoh angka), layar HP kolom komentar. Nama lembaga/perusahaan hanya muncul sebagai teks biasa di adegan, tidak ada
logo atau desain merek yang ditiru. Tracker & lencana TEMPLATE disalin dari tekstur KCF (milik kreator).

  python3 render/tpg_assets.py OUTDIR [KCF_TEX_DIR]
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
INK = (26, 22, 18)
CREAM = (248, 240, 222)
WHEAT = (226, 170, 64)
RED = (206, 40, 44)
GREEN = (24, 140, 84)
GREY = (112, 116, 126)
NAVY = (22, 34, 70)


def F(sz, kind="b"):
    try:
        return ImageFont.truetype({"b": F8, "m": F7}[kind], sz)
    except OSError:
        return ImageFont.truetype(F8, sz)


def ctext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


def save(im, name):
    p = os.path.join(OUT, name)
    if name.endswith(".jpg"):
        im.convert("RGB").save(p, quality=92)
    else:
        im.save(p)


def gorengan_icon(d, cx, cy, s):
    """tiga gorengan bergaya datar: bakwan (bulat bergerigi), tempe (persegi), pisang (lonjong)."""
    d.ellipse((cx - 1.1 * s, cy - .55 * s, cx - .1 * s, cy + .45 * s), fill=(214, 150, 60), outline=(150, 92, 30),
              width=max(2, int(s * .06)))
    d.rounded_rectangle((cx - .2 * s, cy - .5 * s, cx + .6 * s, cy + .3 * s), int(.12 * s), fill=(232, 176, 82),
                        outline=(160, 100, 34), width=max(2, int(s * .06)))
    d.ellipse((cx + .35 * s, cy - .1 * s, cx + 1.35 * s, cy + .45 * s), fill=(240, 186, 86), outline=(160, 100, 34),
              width=max(2, int(s * .06)))


def billboard():
    W, H = 1600, 900
    im = Image.new("RGB", (W, H), (196, 52, 40))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 170), fill=(250, 214, 92))
    ctext(d, W / 2, 30, "GORENGAN HANGAT", F(108), (120, 30, 22))
    ctext(d, W / 2, 240, "BAKWAN · TEMPE · TAHU ISI", F(84), CREAM)
    ctext(d, W / 2, 360, "PISANG GORENG", F(84), CREAM)
    gorengan_icon(d, W / 2 - 60, 600, 190)
    d.rounded_rectangle((W - 520, 520, W - 70, 820), 40, fill=(250, 214, 92))
    ctext(d, W - 295, 548, "MULAI", F(56), (120, 30, 22))
    ctext(d, W - 295, 620, "Rp1.000", F(110), (120, 30, 22))
    d.text((40, H - 70), "iklan ilustrasi", font=F(34, "m"), fill=(250, 214, 150))
    save(im, "bb_tpg.png")


def tri_down(d, x, y, s, col):
    d.polygon([(x, y), (x + s, y), (x + s / 2, y + s * .8)], fill=col)


def led_bursa():
    """papan LED bursa: indeks turun + daftar grup (kode generik, ilustrasi)."""
    W, H = 1600, 900
    im = Image.new("RGB", (W, H), (10, 14, 26))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 150), fill=(18, 24, 44))
    d.text((40, 32), "BURSA SAHAM", font=F(80), fill=(240, 240, 240))
    tri_down(d, W - 560, 62, 64, (255, 70, 70))
    d.text((W - 470, 40), "2,9%", font=F(80), fill=(255, 70, 70))
    rows = [("GRUP DEKAT ISTANA A", "8,4%", (255, 70, 70)), ("GRUP DEKAT ISTANA B", "7,1%", (255, 70, 70)),
            ("PERUSAHAAN LAIN C", "2,2%", (255, 150, 120)), ("PERUSAHAAN LAIN D", "1,6%", (255, 150, 120))]
    for k, (a, b, c) in enumerate(rows):
        y = 190 + k * 160
        d.rectangle((30, y, W - 30, y + 140), fill=(20, 26, 44) if k % 2 else (14, 20, 36))
        d.text((60, y + 28), a, font=F(70), fill=(230, 230, 230))
        tri_down(d, W - 400, y + 52, 56, c)
        d.text((W - 320, y + 28), b, font=F(70), fill=c)
    d.text((40, H - 62), "ilustrasi", font=F(32, "m"), fill=(140, 150, 170))
    save(im, "led_bursa.png")


def ledger():
    """buku kas usaha gorengan: kolom MASUK (hijau) dan KELUAR (merah), contoh angka."""
    W, H = 1200, 1500
    im = Image.new("RGB", (W, H), (252, 248, 236))
    d = ImageDraw.Draw(im)
    for y in range(250, H, 92):
        d.line((40, y, W - 40, y), fill=(210, 222, 236), width=3)
    d.line((150, 180, 150, H - 30), fill=(232, 120, 120), width=4)
    ctext(d, W / 2, 40, "BUKU KAS GORENGAN", F(70), INK)
    d.text((180, 172), "Keterangan", font=F(44), fill=GREY)
    d.text((W - 420, 172), "Rupiah", font=F(44), fill=GREY)
    rows = [("Jual gorengan", "+850.000", GREEN), ("Tepung terigu 25 kg", "-230.000", RED),
            ("Minyak goreng", "-180.000", RED), ("Gas 3 kg (2 tabung)", "-44.000", RED),
            ("Pisang, tahu, tempe", "-160.000", RED), ("Plastik & cabai", "-36.000", RED),
            ("Jual gorengan sore", "+420.000", GREEN), ("Upah bantu goreng", "-100.000", RED)]
    for k, (a, b, c) in enumerate(rows):
        y = 262 + k * 92
        d.text((180, y + 10), a, font=F(50, "m"), fill=INK)
        d.text((W - 60 - d.textlength(b, font=F(52)), y + 8), b, font=F(52), fill=c)
    y = 262 + len(rows) * 92 + 40
    d.rounded_rectangle((120, y, W - 80, y + 150), 30, fill=(255, 236, 190))
    d.text((160, y + 34), "SISA HARI INI", font=F(54), fill=(130, 84, 20))
    d.text((W - 120 - d.textlength("+520.000", font=F(72)), y + 30), "+520.000", font=F(72), fill=GREEN)
    ctext(d, W / 2, H - 80, "contoh angka", F(36, "m"), GREY)
    save(im, "ledger_tpg.png")


def comments():
    W, H = 720, 2200
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    ctext(d, W / 2, 34, "Komentar  (8.204)", F(40), INK)
    d.line((0, 110, W, 110), fill=(230, 230, 234), width=2)
    rnd = random.Random(9)
    cs = [("warung.bu.tin", "pernah, kalah tender sama yang kenal orang dalam"), ("dimas", "orang dalam itu nyata bang"),
          ("sari.frozen", "aku fokus ke pelanggan aja, pelan tapi tahan"), ("rudi.gorengan", "30 tahun jualan, pelanggan setia"),
          ("ayu", "baru tau tepung dulu cuma dari satu pabrik"), ("bang.jek", "yang penting catat duit masuk keluar"),
          ("kiki", "koneksi cepet, tapi bisa ilang"), ("hendra", "pelajaran sejarah paling seru"),
          ("nita", "langsung bikin buku kas"), ("ojan", "pernah! tapi sekarang malah lebih awet")]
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
    save(im, "scr_comments_tpg.jpg")


def sack_label():
    """label karung tepung GENERIK (tanpa merek)."""
    W, H = 600, 700
    im = Image.new("RGB", (W, H), (246, 244, 238))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 90), fill=(34, 80, 168))
    d.rectangle((0, H - 90, W, H), fill=(34, 80, 168))
    ctext(d, W / 2, 150, "TEPUNG", F(120), (34, 80, 168))
    ctext(d, W / 2, 290, "TERIGU", F(120), (34, 80, 168))
    for k in range(5):                                           # bulir gandum sederhana
        x = 190 + k * 55
        d.line((x + 12, 540, x + 12, 430), fill=WHEAT, width=8)
        for j in range(3):
            d.ellipse((x, 420 + j * 26, x + 24, 446 + j * 26), fill=WHEAT)
    ctext(d, W / 2, 548, "25 KG", F(64), RED)
    save(im, "sack_tpg.png")


def stubs():
    for nm in ("scr_tracker.jpg", "kcf_badge.png"):
        src = os.path.join(KCF, nm)
        if os.path.exists(src):
            shutil.copy(src, os.path.join(OUT, nm))
        else:
            print("PERINGATAN: tidak ada", src)


if __name__ == "__main__":
    billboard()
    led_bursa()
    ledger()
    comments()
    sack_label()
    stubs()
    print("tekstur ->", OUT)
