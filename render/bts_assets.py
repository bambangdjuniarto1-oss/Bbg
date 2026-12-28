"""Tekstur video BTS "Tiga malam konser BTS di GBK" (Bedah Bisnis).
Foto berita diunduh dari artikel media (og:image) TIDAK disimpan di repo — hanya skrip ini. Disusun jadi: kartu berita
bersumber (kanal + tanggal + judul asli), layar LED panggung (visual abstrak tinta + ungu; teks biasa), papan
'BORAHAE' mal, tiket generik CAT 3 / VIP, layar antrean war tiket, kartu harga resmi vs calo, kartu pajak hiburan,
papan tanda (PENUH, JASA MAKEUP, TITIK JEMPUT OJOL).

  python3 render/bts_assets.py OUTDIR --og OG_DIR
"""
import argparse
import math
import os
import random
import textwrap

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
F8 = os.path.join(FD, "PlusJakartaSans-800.ttf")
F7 = os.path.join(FD, "PlusJakartaSans-700.woff")
INK = (22, 24, 30)
GREY = (104, 108, 120)
PURP = (124, 77, 255)
PURP2 = (90, 44, 196)
LAV = (196, 170, 255)
RED = (200, 32, 44)
CREAM = (246, 243, 238)
WHITE = (255, 255, 255)
GOLD = (246, 196, 72)
GREEN = (34, 160, 80)
DARK = (16, 14, 24)


def F(sz, kind="b"):
    try:
        return ImageFont.truetype({"b": F8, "m": F7}[kind], sz)
    except OSError:
        return ImageFont.truetype(F8, sz)


def ctext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


def cover(im, w, h, fy=.4, fx=.5):
    sc = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    x0 = int((im.width - w) * fx)
    y0 = int((im.height - h) * fy)
    return im.crop((x0, y0, x0 + w, y0 + h))


# ------------------------------------------------------------------ kartu berita bersumber
NEWS = {  # nama: (og, kanal, tanggal, judul, fokus-y)
    "nw_cnn540": ("cnn_war540", "CNN Indonesia", "9 Jun 2026",
                  "Lebih dari 500 Ribu ARMY Ikut War Presale Tiket Konser BTS Jakarta", .35),
    "nw_cnn960": ("cnn_960", "CNN Indonesia", "19 Jun 2026", "War Tiket Konser BTS Jakarta Day 3, Antrean Tembus 960 Ribu", .5),
    "nw_cnnludes": ("cnn_ludes", "CNN Indonesia", "9 Jun 2026",
                    "Satu Jam Presale, Semua Tiket Konser BTS Jakarta Ludes Dipesan", .4),
    "nw_medcalo": ("medcom_calo", "Medcom", "10 Jun 2026",
                   "Kacau! Baru Sold Out, Tiket Konser BTS Jakarta 2026 Dijual Lagi 3 Kali Lipat", .2),
    "nw_cnbc20": ("cnbc_20jt", "CNBC Indonesia", "25 Des 2026",
                  "Kisah Haru Penggemar BTS, Rela Beli Tiket Konser Sampai Rp20 Juta", .35),
    "nw_kata180": ("kata_180rb", "Katadata", "28 Des 2026",
                   "Konser BTS Tarik 180 Ribu Penonton, Dampak Ekonomi hingga Rp 2,8 Triliun", .3),
    "nw_oke900": ("oke_900", "Okezone", "25 Des 2026", "Konser BTS Beri Dampak Ekonomi Rp900 Miliar hingga Hotel Penuh", .5),
    "nw_ddtc": ("ddtc_pajak", "DDTC News", "2026", "Pramono: Konser BTS di GBK atau JIS yang Penting Pajaknya buat Jakarta", .4),
    "nw_detikgbk": ("detik_gbk", "detikPop", "Des 2026",
                    "GBK Diserbu ARMY, Antrean Penukaran Tiket Konser BTS Mengular Sejak Pagi", .4),
    "nw_metrobdg": ("metro_bandung", "Metro TV", "24 Des 2026",
                    "Kompak Jadi ARMY, Ibu dan Anak Asal Bandung Antusias Nonton Konser BTS di Jakarta", .3),
    "nw_medharga": ("metro_harga", "Metro TV", "11 Jun 2026", "Daftar Harga Tiket Konser BTS di Jakarta 2026, Termurah Rp1,8 Juta", .7),
}
TEXT_NEWS = {
    "nw_disway600": ("Disway", "13 Nov 2026", "Pramono Yakin Jakarta Cuan Lebih Rp600 Miliar dari Konser BTS Selama 3 Hari"),
}


def news_card(out, og, nm, src_img, src, date, title, fy):
    W, H, PH = 1200, 1000, 620
    im = Image.new("RGB", (W, H), CREAM)
    ph = Image.open(os.path.join(og, src_img + ".jpg")).convert("RGB")
    if ph.width < 1100:
        ph = ph.resize((1100, round(ph.height * 1100 / ph.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.4, 50, 2))
    im.paste(cover(ph, W, PH, fy), (0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((0, PH, W, PH + 12), fill=PURP)
    d.text((56, PH + 44), src.upper(), font=F(34), fill=PURP2)
    tw = d.textlength(src.upper(), font=F(34))
    d.text((56 + tw + 24, PH + 46), "\u2022  " + date, font=F(30, "m"), fill=GREY)
    lines = textwrap.wrap(title, 40)[:3]
    fs = 52 if len(lines) <= 2 else 46
    for j, ln in enumerate(lines):
        d.text((56, PH + 108 + j * (fs + 12)), ln, font=F(fs), fill=INK)
    im.save(os.path.join(out, nm + ".jpg"), quality=93)


def text_card(out, nm, src, date, title):
    W, H = 1200, 700
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 150), fill=DARK)
    d.text((56, 52), src.upper(), font=F(52), fill=WHITE)
    d.rectangle((0, 150, W, 162), fill=PURP)
    d.text((56, 200), date, font=F(32, "m"), fill=GREY)
    for j, ln in enumerate(textwrap.wrap(title, 34)[:4]):
        d.text((56, 262 + j * 80), ln, font=F(62), fill=INK)
    im.save(os.path.join(out, nm + ".jpg"), quality=93)


# ------------------------------------------------------------------ layar LED panggung (abstrak)
def ink_screen(out, nm, W, H, seed, tint=(255, 255, 255), title=None, sub=None, figs=True):
    rnd = random.Random(seed)
    im = Image.new("RGB", (W, H), (235, 235, 238))
    d = ImageDraw.Draw(im)
    for k in range(42):                                            # cipratan tinta
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.uniform(H * .02, H * .2)
        d.ellipse((x - r, y - r * rnd.uniform(.6, 1.2), x + r, y + r), fill=(18, 18, 22))
    for k in range(260):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.uniform(2, H * .02)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(18, 18, 22))
    im = im.filter(ImageFilter.GaussianBlur(H * .012))
    d = ImageDraw.Draw(im)
    if figs:                                                       # 7 siluet berdiri (generik)
        for k in range(7):
            cx = W * (.28 + .074 * k)
            base = H * .78
            hh = H * rnd.uniform(.38, .44)
            d.rounded_rectangle((cx - hh * .1, base - hh * .82, cx + hh * .1, base), hh * .05, fill=(10, 10, 12))
            d.ellipse((cx - hh * .07, base - hh, cx + hh * .07, base - hh * .82), fill=(10, 10, 12))
    if tint != (255, 255, 255):
        ov = Image.new("RGB", (W, H), tint)
        im = Image.blend(im, ov, .38)
    d = ImageDraw.Draw(im)
    if title:
        f = F(int(H * .3))
        ctext(d, W / 2, H * .22, title, f, WHITE)
        if sub:
            ctext(d, W / 2, H * .62, sub, F(int(H * .11)), WHITE)
    im.save(os.path.join(out, nm + ".png"))


def purple_screen(out, nm, W, H, title, sub=None, seed=1):
    rnd = random.Random(seed)
    im = Image.new("RGB", (W, H), (40, 16, 90))
    d = ImageDraw.Draw(im)
    for y in range(H):
        c = int(40 + 60 * y / H)
        d.line((0, y, W, y), fill=(c, 20 + c // 4, 120 + c))
    for k in range(160):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.uniform(2, 9)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(210, 180, 255))
    im = im.filter(ImageFilter.GaussianBlur(2))
    d = ImageDraw.Draw(im)
    fs = int(H * .34)
    f = F(fs)
    while d.textlength(title, font=f) > W * .9:
        fs -= 6
        f = F(fs)
    ctext(d, W / 2, H * .2, title, f, WHITE)
    if sub:
        ctext(d, W / 2, H * .64, sub, F(int(H * .12)), (235, 225, 255))
    im.save(os.path.join(out, nm + ".png"))


# ------------------------------------------------------------------ tiket generik
def ticket(out, nm, cat, price, col, w=1400, h=560):
    im = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, int(w * .72), h), fill=col)
    for k in range(18):
        x = int(w * .72)
        d.ellipse((x - 8, 14 + k * 30, x + 8, 30 + k * 30), fill=(230, 230, 236))
    d.text((60, 52), "KONSER  \u2022  SUGBK JAKARTA", font=F(40), fill=WHITE)
    d.text((60, 120), "BTS WORLD TOUR", font=F(92), fill=WHITE)
    d.text((60, 222), "26 \u2022 27 \u2022 29 DES 2026", font=F(46, "m"), fill=(240, 230, 255))
    d.text((60, 330), cat, font=F(120), fill=WHITE)
    d.text((int(w * .76), 80), "HARGA", font=F(40, "m"), fill=GREY)
    d.text((int(w * .76), 130), price, font=F(84), fill=INK)
    d.text((int(w * .76), 260), "harga resmi,", font=F(34, "m"), fill=GREY)
    d.text((int(w * .76), 300), "belum pajak", font=F(34, "m"), fill=GREY)
    for k in range(26):                                            # barcode
        x = int(w * .76) + k * 11
        d.rectangle((x, 400, x + (3 if k % 3 else 6), 500), fill=INK)
    im.save(os.path.join(out, nm + ".png"))


# ------------------------------------------------------------------ layar antrean war tiket (generik)
def queue_screen(out, nm, num, day):
    W, H = 900, 1500
    im = Image.new("RGB", (W, H), (248, 247, 252))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 170), fill=PURP2)
    ctext(d, W / 2, 56, "RUANG TUNGGU", F(56), WHITE)
    ctext(d, W / 2, 240, f"War tiket {day}", F(48, "m"), GREY)
    ctext(d, W / 2, 330, "Orang dalam antrean", F(52), INK)
    f = F(150)
    ctext(d, W / 2, 440, num, f, PURP2)
    d.rounded_rectangle((90, 720, W - 90, 770), 25, fill=(226, 220, 240))
    d.rounded_rectangle((90, 720, 90 + int((W - 180) * .06), 770), 25, fill=PURP)
    ctext(d, W / 2, 820, "Jangan tutup atau refresh halaman", F(36, "m"), GREY)
    for k in range(5):
        d.rounded_rectangle((120, 940 + k * 100, W - 120, 1010 + k * 100), 16, fill=(236, 233, 245))
    im.save(os.path.join(out, nm + ".png"))


# ------------------------------------------------------------------ kartu angka
def price_card(out):
    W, H = 1200, 900
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 130), fill=DARK)
    d.text((56, 40), "TIKET VIP KONSER BTS JAKARTA", font=F(48), fill=WHITE)
    d.text((56, 190), "Harga resmi", font=F(44, "m"), fill=GREY)
    d.text((56, 250), "Rp4,5 jt", font=F(120), fill=GREEN)
    d.text((56, 390), "per tiket, belum pajak & biaya", font=F(34, "m"), fill=GREY)
    d.text((640, 190), "Di tangan calo", font=F(44, "m"), fill=GREY)
    d.text((640, 250), "Rp30 jt", font=F(120), fill=RED)
    d.text((640, 390), "ditawarkan untuk 2 tiket VIP", font=F(34, "m"), fill=GREY)
    d.rectangle((56, 480, W - 56, 486), fill=(220, 214, 204))
    d.text((56, 530), "Selisihnya nggak masuk kas promotor.", font=F(50), fill=INK)
    d.text((56, 610), "Yang untung: penjual yang menang war.", font=F(50), fill=INK)
    d.text((56, 770), "Sumber: Medcom (10/6/2026), Katadata, CNBC Indonesia", font=F(30, "m"), fill=GREY)
    im.save(os.path.join(out, "cd_calo.jpg"), quality=93)


def tax_card(out):
    W, H = 1200, 900
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 130), fill=PURP2)
    d.text((56, 40), "PAJAK HIBURAN DKI JAKARTA", font=F(50), fill=WHITE)
    d.text((56, 190), "Tarif PBJT jasa kesenian & hiburan", font=F(44, "m"), fill=GREY)
    d.text((56, 250), "10%", font=F(150), fill=PURP2)
    d.text((420, 290), "dari tiap tiket resmi", font=F(54), fill=INK)
    d.rectangle((56, 470, W - 56, 476), fill=(220, 214, 204))
    d.text((56, 520), "\u00b1Rp500 M omzet tiket \u00d7 10%", font=F(56), fill=INK)
    d.text((56, 610), "= sekitar Rp50 miliar ke kas daerah", font=F(64), fill=PURP2)
    d.text((56, 770), "Hitungan kasar dari estimasi omzet tiket 3 malam", font=F(30, "m"), fill=GREY)
    im.save(os.path.join(out, "cd_tax.jpg"), quality=93)


def sign(out, nm, text, bg, fg=WHITE, w=1000, h=300):
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    fs = int(h * .5)
    f = F(fs)
    while d.textlength(text, font=f) > w * .9:
        fs -= 4
        f = F(fs)
    ctext(d, w / 2, (h - fs * 1.25) / 2, text, f, fg)
    im.save(os.path.join(out, nm + ".png"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--og", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for nm, (src, ch, date, title, fy) in NEWS.items():
        news_card(a.out, a.og, nm, src, ch, date, title, fy)
    for nm, (ch, date, title) in TEXT_NEWS.items():
        text_card(a.out, nm, ch, date, title)
    for src, nm in (("oke_900", "ph_army"), ("detik_gbk", "ph_queue"), ("kata_180rb", "ph_airport"),
                    ("metro_bandung", "ph_bandung"), ("detik_kebaya", "ph_kebaya"), ("cnn_960", "ph_war")):
        im = Image.open(os.path.join(a.og, src + ".jpg")).convert("RGB")
        if im.width < 1100:
            im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
        im.save(os.path.join(a.out, nm + ".jpg"), quality=93)
    ink_screen(a.out, "scr_main", 1580, 560, 3)
    ink_screen(a.out, "scr_side", 1260, 560, 5)
    ink_screen(a.out, "scr_purple", 1580, 560, 7, tint=(110, 60, 220))
    ink_screen(a.out, "scr_purple_s", 1260, 560, 9, tint=(110, 60, 220))
    purple_screen(a.out, "scr_180", 1580, 560, "180.000", "PENONTON \u2022 3 MALAM")
    purple_screen(a.out, "scr_180s", 1260, 560, "180.000", "PENONTON")
    purple_screen(a.out, "scr_army", 1580, 560, "THANK YOU, ARMY", "JAKARTA \u2022 2026", seed=4)
    purple_screen(a.out, "scr_armys", 1260, 560, "BORAHAE", "JAKARTA", seed=6)
    purple_screen(a.out, "bb_borahae", 1600, 330, "WELCOME ARMY \u2022 BORAHAE JAKARTA", seed=8)
    ticket(a.out, "tk_cat3", "CAT 3", "Rp1,8 jt", (110, 60, 200))
    ticket(a.out, "tk_vip", "VIP", "Rp4,5 jt", (30, 22, 50))
    queue_screen(a.out, "q_540", "540.570", "hari pertama")
    queue_screen(a.out, "q_960", "960.000", "hari ketiga")
    price_card(a.out)
    tax_card(a.out)
    sign(a.out, "sg_penuh", "KAMAR PENUH", (200, 32, 44))
    sign(a.out, "sg_makeup", "JASA MAKEUP", (124, 77, 255))
    sign(a.out, "sg_ojol", "TITIK JEMPUT OJOL", (34, 150, 74))
    sign(a.out, "sg_merch", "MERCH & JAJANAN", (30, 22, 50))
    sign(a.out, "sg_soldout", "SOLD OUT", (200, 32, 44))
    print("ok", len(os.listdir(a.out)))


if __name__ == "__main__":
    main()
