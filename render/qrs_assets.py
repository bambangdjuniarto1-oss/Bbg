"""Tekstur video "QRIS: 800 transaksi per detik, bisnisnya dari mana?": standee & stiker QRIS (pola QR acak —
bukan kode yang bisa dipindai), logo QRIS / Bank Indonesia / bendera AS, layar HP (pembayaran berhasil, saldo,
tawaran pinjaman), kartu pembayaran generik, struk, kalender, kartu berita. Aset pihak ketiga TIDAK disimpan di repo.

  python3 render/qrs_assets.py OUTDIR --dl DLDIR --web WEBDIR
"""
import argparse
import os
import random
import textwrap

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
F8 = os.path.join(FD, "PlusJakartaSans-800.ttf")
F7 = os.path.join(FD, "PlusJakartaSans-700.woff")
RED = (226, 31, 38)
INK = (16, 20, 30)
ARTS = {"t0": ("art_antara", 0), "t1": ("art_infobank", 0), "t2": ("art_cnn", 0), "t4": ("art_republika", 0),
        "t5": ("art_cnbc", 0)}
NEWS = [  # (media, warna, tanggal, judul)
    ("ANTARA", "#1A4E9C", "6 Agu 2026", "Volume transaksi QRIS tembus 12,55 miliar pada semester I 2026"),
    ("Republika", "#0B8A3E", "8 Agu 2026", "Nilai Transaksi QRIS Capai Rp600,69 Triliun hingga Juni 2026"),
    ("Infobank", "#C8102E", "17 Agu 2026", "BI Bebaskan Tarif MDR QRIS Transaksi Rp100 Ribu Mulai 1 Oktober 2026"),
    ("CNN Indonesia", "#CC0000", "22 Apr 2025", "QRIS dan GPN Kena Senggol AS, Apa Alasannya?"),
    ("CNBC Indonesia", "#00346B", "21 Apr 2025", "Pemerintah AS Soroti QRIS & GPN Milik RI, Ini Sebabnya!"),
]


def font(sz, bold=True):
    try:
        return ImageFont.truetype(F8 if bold else F7, sz)
    except OSError:
        return ImageFont.truetype(F8, sz)


def qr_pattern(n=29, seed=7):
    """matriks modul ala QR: 3 finder, timing, sisanya acak (dekoratif)."""
    rnd = random.Random(seed)
    g = [[rnd.random() < .5 for _ in range(n)] for _ in range(n)]

    def finder(x0, y0):
        for y in range(-1, 8):
            for x in range(-1, 8):
                xx, yy = x0 + x, y0 + y
                if 0 <= xx < n and 0 <= yy < n:
                    edge = x in (0, 6) or y in (0, 6)
                    core = 2 <= x <= 4 and 2 <= y <= 4
                    g[yy][xx] = (edge or core) and 0 <= x <= 6 and 0 <= y <= 6
    finder(0, 0)
    finder(n - 7, 0)
    finder(0, n - 7)
    for k in range(8, n - 8):
        g[6][k] = g[k][6] = k % 2 == 0
    for y in range(n - 9, n - 4):                       # pola alignment kecil
        for x in range(n - 9, n - 4):
            dx, dy = x - (n - 7), y - (n - 7)
            g[y][x] = max(abs(dx), abs(dy)) != 1
    return g


def draw_qr(d, x0, y0, size, seed=7, col=INK):
    g = qr_pattern(29, seed)
    m = size / 29
    for y, row in enumerate(g):
        for x, v in enumerate(row):
            if v:
                d.rectangle([x0 + x * m, y0 + y * m, x0 + (x + 1) * m - .5, y0 + (y + 1) * m - .5], fill=col)


def tint(im, rgb):
    im = im.convert("RGBA")
    a = im.split()[3]
    c = Image.new("RGBA", im.size, rgb + (255,))
    c.putalpha(a)
    return c


def qris_logo(dl, out_dir):
    lg = Image.open(os.path.join(dl, "QRIS_Logo.png")).convert("RGBA")
    lg = lg.crop(lg.getbbox())
    lg.save(os.path.join(out_dir, "lg_qris.png"))
    tint(lg, (255, 255, 255)).save(os.path.join(out_dir, "lg_qris_w.png"))
    tint(lg, RED).save(os.path.join(out_dir, "lg_qris_r.png"))
    return lg


def standee(lg, out, name="WARUNG BU SRI", seed=7, W=720, H=1040):
    """standee akrilik QRIS: header merah + logo putih, nama merchant, kode QR, catatan bawah."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 1, H - 1], 44, fill=(255, 255, 255, 255))
    d.rounded_rectangle([0, 0, W - 1, 210], 44, fill=RED)
    d.rectangle([0, 150, W - 1, 210], fill=RED)
    w = tint(lg, (255, 255, 255))
    w.thumbnail((360, 130))
    im.alpha_composite(w, ((W - w.width) // 2, (210 - w.height) // 2))
    f = font(50)
    d.text(((W - f.getlength(name)) / 2, 236), name, font=f, fill=INK)
    q = 560
    draw_qr(d, (W - q) // 2, 318, q, seed)
    f2 = font(34, False)
    t = "SATU QRIS UNTUK SEMUA"
    d.text(((W - f2.getlength(t)) / 2, H - 120), t, font=f2, fill=(90, 96, 110))
    d.rounded_rectangle([W // 2 - 150, H - 60, W // 2 + 150, H - 44], 8, fill=RED)
    im.save(out)


def sticker(lg, out, seed=11, W=640):
    """stiker QRIS persegi untuk ditempel di dinding/etalase."""
    H = int(W * 1.22)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 1, H - 1], 36, fill=RED)
    d.rounded_rectangle([22, 150, W - 23, H - 23], 26, fill=(255, 255, 255, 255))
    w = tint(lg, (255, 255, 255))
    w.thumbnail((300, 100))
    im.alpha_composite(w, ((W - w.width) // 2, (150 - w.height) // 2))
    q = W - 120
    draw_qr(d, 60, 150 + (H - 173 - q) // 2, q, seed)
    im.save(out)


def qr_big(out, seed=3, S=1200):
    im = Image.new("RGBA", (S, S), (255, 255, 255, 255))
    draw_qr(ImageDraw.Draw(im), 60, 60, S - 120, seed)
    im.save(out)


def phone_screen(out, kind, W=720, H=1480):
    im = Image.new("RGB", (W, H), (245, 247, 250))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 70], fill=(20, 24, 34))
    d.text((40, 18), "09:41", font=font(30), fill="white")
    if kind == "pay":
        d.rectangle([0, 70, W, 640], fill=(16, 170, 90))
        d.ellipse([W / 2 - 110, 160, W / 2 + 110, 380], fill="white")
        d.line([(W / 2 - 55, 272), (W / 2 - 12, 318), (W / 2 + 62, 222)], fill=(16, 170, 90), width=26, joint="curve")
        t = "Pembayaran Berhasil"
        d.text(((W - font(48).getlength(t)) / 2, 420), t, font=font(48), fill="white")
        t = "Rp48.000"
        d.text(((W - font(110).getlength(t)) / 2, 490), t, font=font(110), fill="white")
        rows = [("Merchant", "Warung Bu Sri"), ("Metode", "QRIS"), ("Biaya", "Rp0"), ("Waktu", "12:04 WIB")]
        for k, (a, b) in enumerate(rows):
            y = 720 + k * 120
            d.text((60, y), a, font=font(40, False), fill=(110, 118, 132))
            d.text((W - 60 - font(44).getlength(b), y - 2), b, font=font(44), fill=INK)
            d.line([(60, y + 80), (W - 60, y + 80)], fill=(222, 226, 232), width=3)
        d.rounded_rectangle([60, H - 220, W - 60, H - 110], 40, fill=(16, 170, 90))
        t = "Selesai"
        d.text(((W - font(48).getlength(t)) / 2, H - 196), t, font=font(48), fill="white")
    elif kind == "scan":
        im.paste((14, 16, 22), [0, 70, W, H])
        d.text((60, 120), "Scan QRIS", font=font(54), fill="white")
        q = 470
        x0, y0 = (W - q) // 2, 420
        d.rectangle([x0 - 30, y0 - 30, x0 + q + 30, y0 + q + 30], fill="white")
        draw_qr(d, x0, y0, q, 7)
        for (cx, cy, sx, sy) in ((x0 - 60, y0 - 60, 1, 1), (x0 + q + 60, y0 - 60, -1, 1), (x0 - 60, y0 + q + 60, 1, -1),
                                 (x0 + q + 60, y0 + q + 60, -1, -1)):
            d.line([(cx, cy), (cx + sx * 110, cy)], fill=(255, 210, 40), width=16)
            d.line([(cx, cy), (cx, cy + sy * 110)], fill=(255, 210, 40), width=16)
        d.line([(x0 - 40, y0 + q * .55), (x0 + q + 40, y0 + q * .55)], fill=(255, 60, 60), width=8)
        t = "Arahkan kamera ke kode QR"
        d.text(((W - font(36, False).getlength(t)) / 2, y0 + q + 140), t, font=font(36, False), fill=(200, 205, 215))
    elif kind == "saldo":
        d.rectangle([0, 70, W, 600], fill=(31, 86, 232))
        d.text((60, 130), "Dompet Digital", font=font(44), fill="white")
        d.text((60, 250), "Saldo kamu", font=font(38, False), fill=(210, 222, 255))
        d.text((60, 300), "Rp1.250.000", font=font(96), fill="white")
        d.rounded_rectangle([60, 450, 330, 540], 30, fill=(255, 255, 255))
        d.text((92, 470), "Top Up", font=font(40), fill=(31, 86, 232))
        d.rounded_rectangle([370, 450, 660, 540], 30, fill=(255, 255, 255))
        d.text((410, 470), "Transfer", font=font(40), fill=(31, 86, 232))
        d.text((60, 660), "Riwayat transaksi", font=font(44), fill=INK)
        for k, (a, b) in enumerate([("Warung Bu Sri", "-Rp48.000"), ("Kopi Senja", "-Rp32.000"),
                                    ("Jaya Motor", "-Rp85.000"), ("Minimarket", "-Rp27.500"),
                                    ("Apotek Sehat", "-Rp56.000")]):
            y = 760 + k * 130
            d.ellipse([60, y, 140, y + 80], fill=(232, 238, 252))
            d.text((165, y + 14), a, font=font(38, False), fill=INK)
            d.text((W - 60 - font(38).getlength(b), y + 14), b, font=font(38), fill=(200, 40, 50))
    elif kind == "loan":
        d.rectangle([0, 70, W, H], fill=(14, 22, 48))
        d.rounded_rectangle([50, 300, W - 50, 1120], 50, fill=(255, 255, 255))
        d.rounded_rectangle([50, 300, W - 50, 470], 50, fill=(245, 180, 0))
        d.rectangle([50, 420, W - 50, 470], fill=(245, 180, 0))
        t = "PENAWARAN KHUSUS"
        d.text(((W - font(46).getlength(t)) / 2, 350), t, font=font(46), fill=INK)
        lines = ["Berdasarkan riwayat", "transaksi kamu, limit", "pinjaman tersedia:"]
        for k, ln in enumerate(lines):
            d.text(((W - font(42, False).getlength(ln)) / 2, 520 + k * 62), ln, font=font(42, False), fill=(70, 78, 96))
        t = "Rp5.000.000"
        d.text(((W - font(80).getlength(t)) / 2, 740), t, font=font(80), fill=INK)
        d.rounded_rectangle([110, 940, W - 110, 1050], 50, fill=(31, 86, 232))
        t = "Ajukan Sekarang"
        d.text(((W - font(46).getlength(t)) / 2, 966), t, font=font(46), fill="white")
    im.save(out, quality=92)


def card(out, W=1012, H=638, col1=(16, 44, 110), col2=(40, 110, 220)):
    """kartu pembayaran generik (tanpa merek)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = Image.new("RGB", (W, H))
    gd = ImageDraw.Draw(g)
    for x in range(W):
        t = x / W
        gd.line([(x, 0), (x, H)], fill=tuple(int(a + (b - a) * t) for a, b in zip(col1, col2)))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, W - 1, H - 1], 52, fill=255)
    im.paste(g, (0, 0), m)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([90, 210, 240, 320], 18, fill=(230, 196, 90))
    for k in range(3):
        d.line([(90, 238 + k * 28), (240, 238 + k * 28)], fill=(180, 146, 50), width=4)
    d.text((90, 400), "4821  0937  5512  8806", font=font(66), fill=(240, 244, 255))
    d.text((90, 520), "KARTU KREDIT", font=font(40), fill=(200, 214, 245))
    for k in range(4):                                     # simbol nirsentuh generik
        r = 30 + k * 26
        d.arc([W - 200 - r, 300 - r, W - 200 + r, 300 + r], -50, 50, fill=(235, 240, 255), width=12)
    d.text((90, 70), "BANK", font=font(56), fill="white")
    im.save(out)


def edc_screen(out, W=600, H=420):
    im = Image.new("RGB", (W, H), (190, 220, 200))
    d = ImageDraw.Draw(im)
    d.text((30, 30), "SALE", font=font(56), fill=(20, 40, 30))
    d.text((30, 130), "Rp250.000", font=font(70), fill=(20, 40, 30))
    d.text((30, 260), "INSERT / SWIPE CARD", font=font(36, False), fill=(40, 60, 50))
    im.save(out)


def calendar(out, mon="OKT", day="1", year="2026", W=600, H=680):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 1, H - 1], 40, fill=(255, 255, 255))
    d.rounded_rectangle([0, 0, W - 1, 200], 40, fill=RED)
    d.rectangle([0, 150, W - 1, 200], fill=RED)
    t = f"{mon} {year}"
    d.text(((W - font(80).getlength(t)) / 2, 50), t, font=font(80), fill="white")
    d.text(((W - font(360).getlength(day)) / 2, 210), day, font=font(360), fill=INK)
    for x in (150, W - 150):
        d.ellipse([x - 22, -10, x + 22, 34], fill=(60, 66, 80))
    im.save(out)


def news_card(media, col, date, title, out, W=1200):
    ft, fb, fd = font(56), font(34), font(30, False)
    lines = textwrap.wrap(title, 37)[:4]
    H = 120 + 70 * len(lines) + 40
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 1, H - 1], 34, fill=(255, 255, 255, 255))
    d.rounded_rectangle([0, 0, 18, H - 1], 9, fill=col)
    bw = int(fb.getlength(media)) + 44
    d.rounded_rectangle([52, 30, 52 + bw, 30 + 58], 29, fill=col)
    d.text((52 + 22, 38), media, font=fb, fill="white")
    d.text((52 + bw + 24, 42), date, font=fd, fill=(110, 118, 130))
    for k, ln in enumerate(lines):
        d.text((52, 112 + 70 * k), ln, font=ft, fill=(18, 24, 38))
    im.save(out)


def receipt(out, amount, fee, W=520, H=760, tag="MDR 0%"):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W - 1, H - 40], fill=(252, 252, 248))
    for x in range(0, W, 40):                              # tepi sobek bawah
        d.polygon([(x, H - 40), (x + 20, H - 2), (x + 40, H - 40)], fill=(252, 252, 248))
    d.text(((W - font(40).getlength("STRUK QRIS")) / 2, 40), "STRUK QRIS", font=font(40), fill=INK)
    d.line([(40, 110), (W - 40, 110)], fill=(170, 170, 170), width=3)
    d.text((40, 150), "Total", font=font(36, False), fill=(90, 96, 110))
    d.text((40, 200), amount, font=font(72), fill=INK)
    d.text((40, 330), "Potongan", font=font(36, False), fill=(90, 96, 110))
    d.text((40, 380), fee, font=font(64), fill=RED if fee != "Rp0" else (16, 150, 80))
    d.rounded_rectangle([40, 520, W - 40, 620], 30, fill=(16, 150, 80) if "0%" == tag[-2:] else RED)
    d.text(((W - font(48).getlength(tag)) / 2, 540), tag, font=font(48), fill="white")
    im.save(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--dl", required=True)
    ap.add_argument("--web", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    lg = qris_logo(a.dl, a.out)
    bi = Image.open(os.path.join(a.dl, "bi_logo.png")).convert("RGBA")
    bi.crop(bi.getbbox()).save(os.path.join(a.out, "lg_bi.png"))
    us = Image.open(os.path.join(a.dl, "Flag_of_the_United_States.png")).convert("RGBA")
    us.save(os.path.join(a.out, "flag_us.png"))
    names = ["WARUNG BU SRI", "JAYA MOTOR", "KOPI SENJA", "APOTEK SEHAT", "MINIMARKET", "BAKSO PAK DIN",
             "LAUNDRY KILAT", "BARBERSHOP", "TOKO MAKMUR", "SATE MADURA", "ROTI HANGAT", "BUAH SEGAR"]
    for k, nm in enumerate(names):
        standee(lg, os.path.join(a.out, f"qstand{k:02d}.png"), nm, seed=7 + k)
    standee(lg, os.path.join(a.out, "qstand_big.png"), "SCAN DI SINI", seed=21)
    for k in range(4):
        sticker(lg, os.path.join(a.out, f"qstick{k}.png"), seed=31 + k)
    qr_big(os.path.join(a.out, "qr_big.png"))
    for kind in ("pay", "scan", "saldo", "loan"):
        phone_screen(os.path.join(a.out, f"scr_{kind}.jpg"), kind)
    card(os.path.join(a.out, "card.png"))
    card(os.path.join(a.out, "card2.png"), col1=(40, 40, 46), col2=(110, 110, 124))
    edc_screen(os.path.join(a.out, "edc_scr.jpg"))
    calendar(os.path.join(a.out, "cal_okt.png"))
    receipt(os.path.join(a.out, "rc_small.png"), "Rp48.000", "Rp0", tag="MDR 0%")
    receipt(os.path.join(a.out, "rc_big.png"), "Rp500.000", "Rp3.500", tag="MDR 0,7%")
    for key, (n, top) in ARTS.items():
        p = os.path.join(a.web, key + ".png")
        if os.path.exists(p):
            im = Image.open(p).convert("RGB")
            im.crop((0, top, im.width, min(im.height, top + 2600))).save(os.path.join(a.out, n + ".jpg"), quality=90)
    for k, (m, c, dt, t) in enumerate(NEWS, 1):
        news_card(m, c, dt, t, os.path.join(a.out, f"news{k:02d}.png"))
    print("ok", len(os.listdir(a.out)))


if __name__ == "__main__":
    main()
