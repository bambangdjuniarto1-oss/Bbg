"""Tekstur video "Rokok Rp26.000: yang paling untung bukan pabriknya" (cukai rokok & Gudang Garam).
Logo resmi PT Gudang Garam Tbk (dari pemberitaan), tangkapan berita sumber data, kartu ringkasan laporan keuangan
GGRM, rincian harga sebungkus, bungkus rokok GENERIK (tanpa merek) + pita cukai dekoratif (bukan replika pita asli),
billboard kota, kalender, layar produk Kalkulator HPP (dari tex iklan HPP). Aset pihak ketiga TIDAK disimpan di repo.

  python3 render/ggm_assets.py OUTDIR --dl DLDIR --web WEBDIR --hpp HPP_TEXDIR [--qrs QRS_TEXDIR]
"""
import argparse
import os
import shutil
import textwrap

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
F8 = os.path.join(FD, "PlusJakartaSans-800.ttf")
DJ = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DJB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
INK = (18, 22, 32)
RED = (200, 24, 36)
GOLD = (214, 168, 58)
GREEN = (22, 150, 82)

# tangkapan layar -> (nama tekstur, kotak kolom artikel x0, y0, x1, y1 pada lebar 1400)
ARTS = {"t2": ("art_si", (100, 100, 870, 1700)), "t3": ("art_inews", (150, 690, 1170, 2300)),
        "t4": ("art_ib", (180, 470, 880, 2100)), "t6": ("art_detik", (170, 600, 1040, 2300)),
        "t7": ("art_sw", (110, 470, 900, 2200)), "t1": ("art_we", (140, 60, 830, 1800))}
NEWS = [  # (nama, media, warna, tanggal, judul)
    ("art_kata", "KATADATA", (230, 120, 20), "Sep 2026",
     "Soroti Rokok Ilegal, GGRM Mengaku Cuma Dapat Net Sales Rp7.000 per Bungkus"),
    ("art_kata2", "KATADATA", (230, 120, 20), "Sep 2026",
     "Dari harga SKM Rp26.000 per bungkus, sekitar Rp19.000 disetor sebagai cukai & pajak"),
    ("art_cnbc", "CNBC Indonesia", (0, 52, 107), "27 Nov 2026",
     "Cukai hasil tembakau menyumbang Rp211,7 triliun ke negara pada 2025"),
]


def font(sz, bold=True):
    try:
        return ImageFont.truetype(F8 if bold else DJ, sz)
    except OSError:
        return ImageFont.truetype(DJB if bold else DJ, sz)


def ctext(d, cx, y, s, f, fill):
    d.text((cx - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


def gg_logo(dl, out):
    """emblem resmi (gudang + rel) dipotong dari gambar berita, ditambah nama perusahaan; versi kartu + emblem."""
    im = Image.open(os.path.join(dl, "gg_art.jpg")).convert("RGB")
    em = im.crop((209, 91, 597, 414)).resize((388 * 3, 323 * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
    em.save(os.path.join(out, "lg_gg_em.png"))
    W, H = 1500, 1520
    c = Image.new("RGB", (W, H), "white")
    c.paste(em.resize((1164, 969)), ((W - 1164) // 2, 60))
    d = ImageDraw.Draw(c)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 118)
    ctext(d, W / 2, 1110, "PT GUDANG", f, RED)
    ctext(d, W / 2, 1260, "GARAM Tbk", f, RED)
    c.save(os.path.join(out, "lg_gg.png"))
    # papan nama lebar untuk gedung kantor pabrik
    W2, H2 = 2400, 600
    b = Image.new("RGB", (W2, H2), "white")
    b.paste(em.resize((560, 466)), (40, 67))
    d = ImageDraw.Draw(b)
    f2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 150)
    d.text((660, 120), "PT GUDANG", font=f2, fill=RED)
    d.text((660, 300), "GARAM Tbk", font=f2, fill=RED)
    b.save(os.path.join(out, "lg_gg_wide.png"))


def screenshots(web, out):
    for t, (n, box) in ARTS.items():
        p = os.path.join(web, t + ".png")
        if not os.path.exists(p):
            continue
        im = Image.open(p).convert("RGB")
        k = im.width / 1400
        x0, y0, x1, y1 = (int(v * k) for v in box)
        im = im.crop((x0, y0, x1, min(im.height, y1)))
        im.save(os.path.join(out, n + ".jpg"), quality=92)


def news_card(media, col, date, title, out, W=1200):
    ft, fb, fd = font(56), font(34), font(30, False)
    lines = textwrap.wrap(title, 36)[:4]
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
        d.text((52, 112 + 70 * k), ln, font=ft, fill=INK)
    im.save(out)


def lk_card(out, W=1200, H=1500):
    """ringkasan laporan keuangan GGRM (angka dari laporan keuangan yang dikutip media)."""
    im = Image.new("RGB", (W, H), (250, 249, 245))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 210], fill=(150, 18, 28))
    ctext(d, W / 2, 34, "LAPORAN KEUANGAN", font(64), (255, 236, 200))
    ctext(d, W / 2, 120, "PT Gudang Garam Tbk (GGRM)", font(46), "white")
    y = 260
    ctext(d, W / 2, y, "Januari - September", font(40), (90, 90, 96))
    rows = [("", "2025", "2026"), ("Pendapatan", "Rp67,33 T", "Rp61,49 T"), ("Laba bruto", "Rp6,30 T", "Rp9,00 T"),
            ("Laba bersih", "Rp1,11 T", "Rp4,52 T")]
    xs = [60, 560, 880]
    y = 340
    for r, row in enumerate(rows):
        if r:
            d.rectangle([40, y - 14, W - 40, y + 84], fill=(255, 255, 255) if r % 2 else (244, 240, 230))
        for c, v in enumerate(row):
            col = INK if c != 2 or r == 0 else (GREEN if r > 1 else RED)
            f = font(44 if r else 38) if c else font(42)
            if c:
                d.text((xs[c] + 140 - d.textlength(v, font=f) / 2, y + 6), v, font=f, fill=col)
            else:
                d.text((xs[c], y + 6), v, font=f, fill=col)
        y += 100
    d.rounded_rectangle([W - 330, y + 10, W - 40, y + 110], 40, fill=GREEN)
    ctext(d, W - 185, y + 26, "+308%", font(60), "white")
    d.text((60, y + 30), "laba bersih naik", font=font(44), fill=INK)
    y += 170
    d.line([(40, y), (W - 40, y)], fill=(200, 196, 188), width=4)
    y += 40
    ctext(d, W / 2, y, "Semester I (Jan - Jun)", font(40), (90, 90, 96))
    y += 80
    for lab, a, b in (("Produksi", "23,7 M btg", "20,5 M btg"),):
        d.text((60, y + 6), lab, font=font(42), fill=INK)
        d.text((xs[1] + 140 - d.textlength(a, font=font(42)) / 2, y + 6), a, font=font(42), fill=INK)
        d.text((xs[2] + 140 - d.textlength(b, font=font(42)) / 2, y + 6), b, font=font(42),
               fill=RED if lab == "Produksi" else GREEN)
        y += 96
    d.text((60, H - 80), "Sumber: laporan keuangan GGRM via iNews, Stockwatch, SurabayaInside", font=font(28, False),
           fill=(120, 120, 126))
    im.save(out)


def price_card(out, W=1100, H=1300):
    """rincian harga sebungkus SKM 12 batang Rp26.000 (paparan publik GGRM)."""
    im = Image.new("RGB", (W, H), (252, 250, 244))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 180], fill=INK)
    ctext(d, W / 2, 40, "SEBUNGKUS Rp26.000", font(72), (255, 214, 90))
    rows = [("Cukai", "Rp14.772", RED), ("PPN", "Rp2.822", RED), ("Pajak rokok", "Rp1.477", RED),
            ("Total ke negara", "Rp19.071", RED), ("Net sales pabrik", "~Rp7.000", GREEN)]
    y = 230
    for k, (a, b, c) in enumerate(rows):
        big = k >= 3
        if k == 3:
            d.line([(50, y - 18), (W - 50, y - 18)], fill=(60, 60, 60), width=4)
        f = font(56 if big else 48)
        d.text((60, y), a, font=f, fill=INK)
        d.text((W - 60 - d.textlength(b, font=f), y), b, font=f, fill=c)
        y += 110 if not big else 130
    d.text((60, H - 150), "SKM 12 batang. Cukai SKM gol. I Rp1.231/batang", font=font(32, False), fill=(110, 110, 116))
    d.text((60, H - 100), "Sumber: paparan publik GGRM, Sep 2026", font=font(32, False), fill=(110, 110, 116))
    im.save(out)


def pack(out, polos=False, W=600, H=900):
    """muka bungkus GENERIK 12 batang (tanpa merek dagang). polos=True: versi tanpa pita cukai, warna kusam."""
    im = Image.new("RGB", (W, H), (245, 242, 236) if not polos else (226, 222, 210))
    d = ImageDraw.Draw(im)
    top = (196, 22, 34) if not polos else (92, 96, 104)
    d.rectangle([0, 0, W, 360], fill=(28, 28, 30))                      # peringatan kesehatan (atas)
    ctext(d, W / 2, 70, "PERINGATAN:", font(54), "white")
    ctext(d, W / 2, 150, "MEROKOK", font(64), "white")
    ctext(d, W / 2, 240, "MEMBUNUHMU", font(64), "white")
    d.rectangle([0, 360, W, 640], fill=top)
    d.rectangle([0, 360, W, 384], fill=GOLD if not polos else (160, 156, 146))
    ctext(d, W / 2, 430, "KRETEK", font(108), "white")
    ctext(d, W / 2, 560, "FILTER", font(56), (255, 230, 170) if not polos else (220, 220, 220))
    d.rectangle([0, 640, W, 664], fill=GOLD if not polos else (160, 156, 146))
    ctext(d, W / 2, 720, "12 BATANG", font(60), INK)
    ctext(d, W / 2, 810, "18+", font(44), (120, 120, 120))
    im.save(out)


def pita(out, W=900, H=260):
    """pita cukai DEKORATIF (pola guilloche sederhana) - bukan replika pita asli."""
    import math
    im = Image.new("RGB", (W, H), (214, 236, 214))
    d = ImageDraw.Draw(im)
    for k in range(0, W, 6):
        yv = H / 2 + 70 * math.sin(k / 38)
        d.line([(k, yv - 40), (k + 6, H / 2 + 70 * math.sin((k + 6) / 38) - 40)], fill=(120, 170, 130), width=3)
        d.line([(k, H - yv + 40), (k + 6, H - (H / 2 + 70 * math.sin((k + 6) / 38)) + 40)], fill=(150, 120, 170),
               width=3)
    d.rectangle([4, 4, W - 5, H - 5], outline=(40, 110, 60), width=8)
    ctext(d, W / 2, 60, "CUKAI", font(88), (30, 90, 50))
    ctext(d, W / 2, 160, "HASIL TEMBAKAU", font(44), (30, 90, 50))
    im.save(out)


def billboard(out, W=1600, H=900):
    im = Image.new("RGB", (W, H), (12, 14, 22))
    d = ImageDraw.Draw(im)
    pk = Image.open(out.replace("bb_ggm.png", "pack_front.png")).resize((400, 600))
    im.paste(pk, (110, 150))
    d.text((600, 150), "SEBUNGKUS", font=font(90), fill="white")
    d.text((600, 270), "Rp26.000", font=font(190), fill=(255, 205, 60))
    d.rounded_rectangle([600, 520, 1500, 680], 40, fill=RED)
    d.text((640, 545), "Rp19.000 ke negara", font=font(80), fill="white")
    d.text((600, 720), "cukai + pajak", font=font(60, False), fill=(200, 200, 210))
    im.save(out)


def calendar6(out, W=1200, H=900):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 1, H - 1], 50, fill=(255, 255, 255, 255))
    d.rounded_rectangle([0, 0, W - 1, 200], 50, fill=RED)
    d.rectangle([0, 120, W - 1, 200], fill=RED)
    ctext(d, W / 2, 50, "SEMESTER I 2026", font(90), "white")
    for k, m in enumerate(("JAN", "FEB", "MAR", "APR", "MEI", "JUN")):
        c, r = k % 3, k // 3
        x0, y0 = 60 + c * 370, 250 + r * 320
        d.rounded_rectangle([x0, y0, x0 + 340, y0 + 290], 30, fill=(244, 240, 232))
        ctext(d, x0 + 170, y0 + 90, m, font(100), INK)
    im.save(out)


def setahun(out, W=1100, H=1200):
    im = Image.new("RGB", (W, H), (252, 250, 244))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 170], fill=INK)
    ctext(d, W / 2, 40, "SEBUNGKUS SEHARI", font(76), (255, 214, 90))
    rows = [("Belanja rokok", "Rp26.000 x 365"), ("", "= Rp9,49 juta"), ("Ke negara", "Rp19.071 x 365"),
            ("", "= Rp6,96 juta")]
    y = 240
    for a, b in rows:
        d.text((60, y), a, font=font(54), fill=INK)
        f = font(62)
        d.text((W - 60 - d.textlength(b, font=f), y), b, font=f, fill=RED if "6,96" in b else INK)
        y += 130
    d.rounded_rectangle([60, y + 40, W - 60, y + 220], 50, fill=RED)
    ctext(d, W / 2, y + 80, "~Rp7 juta / tahun", font(84), "white")
    im.save(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--dl", required=True)
    ap.add_argument("--web", required=True)
    ap.add_argument("--hpp", required=True)
    ap.add_argument("--qrs", default=None, help="tekstur kota QRS (standee, banner) dipakai Jalan UMKM")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    gg_logo(a.dl, a.out)
    screenshots(a.web, a.out)
    for n, media, col, date, title in NEWS:
        news_card(media, col, date, title, os.path.join(a.out, n + ".png"))
    lk_card(os.path.join(a.out, "lk_gg.png"))
    price_card(os.path.join(a.out, "price_card.png"))
    pack(os.path.join(a.out, "pack_front.png"))
    pack(os.path.join(a.out, "pack_polos.png"), polos=True)
    pita(os.path.join(a.out, "pita.png"))
    billboard(os.path.join(a.out, "bb_ggm.png"))
    calendar6(os.path.join(a.out, "cal6.png"))
    setahun(os.path.join(a.out, "setahun.png"))
    for f in ("scr_sheet.png", "gs_badge.png", "scr_esteh.png", "brand.png"):
        p = os.path.join(a.hpp, f)
        if os.path.exists(p):
            shutil.copy(p, os.path.join(a.out, f))
    if a.qrs:
        for f in os.listdir(a.qrs):
            if not f.startswith(("art_", "news")) and not os.path.exists(os.path.join(a.out, f)):
                shutil.copy(os.path.join(a.qrs, f), os.path.join(a.out, f))
    print("ok", sorted(os.listdir(a.out)))


if __name__ == "__main__":
    main()
