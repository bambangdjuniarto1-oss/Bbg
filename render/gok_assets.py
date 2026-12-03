"""Tekstur video "Gratis ongkir 12.12: ongkirnya pindah ke harga" (contoh brand lokal Dobujack).
Logo marketplace (Wikimedia Commons), tulisan DOBUJACK (huruf tebal merah seperti papan tokonya), potongan foto
referensi dari pengguna (toko Jl. Sultan Agung Bandung, interior, gudang), layar checkout, struk potongan seller,
mockup website toko vs halaman marketplace (ILUSTRASI harga), kartu berita sumber data, billboard 12.12.
Aset pihak ketiga TIDAK disimpan di repo.

  python3 render/gok_assets.py OUTDIR --dl DLDIR --ref REFDIR --hpp HPP_TEXDIR [--qrs QRS_TEXDIR] [--ggm GGM_TEXDIR]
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
RED = (214, 26, 38)
DRED = (178, 18, 30)
ORG = (238, 77, 45)          # oranye marketplace
GREEN = (22, 150, 82)
GREY = (110, 116, 128)

NEWS = [  # (nama, media, warna, tanggal, judul)
    ("art_kontan", "KONTAN", (200, 30, 40), "2026",
     "Biaya Marketplace Naik, Seller Mulai Lirik Toko Offline & Kanal Penjualan Mandiri"),
    ("art_kata", "KATADATA", (230, 120, 20), "2026",
     "Untung Makin Tipis, Seller Online Terimpit Biaya Berlapis di Marketplace"),
    ("art_metro", "Metrotvnews", (20, 60, 140), "2026",
     "Biaya admin Shopee 2026: fashion sampai 10%, biaya proses pesanan Rp1.250"),
]
# potongan foto referensi (lebar asli 1170): nama -> (file, kotak)
CROPS = {"ph_store": ("store_front", (0, 395, 1170, 1460)), "ph_street": ("streetview", (0, 260, 1170, 1300)),
         "ph_int": ("interior", (0, 430, 1170, 1230)), "ph_bags": ("bags", (0, 400, 1170, 1460)),
         "ph_wh1": ("wh1", (0, 520, 1170, 1720)), "ph_wh2": ("wh2", (0, 520, 1170, 1720)),
         "ph_wh3": ("wh3", (0, 520, 1170, 1720))}


def font(sz, bold=True):
    try:
        return ImageFont.truetype(F8 if bold else DJ, sz)
    except OSError:
        return ImageFont.truetype(DJB if bold else DJ, sz)


def ctext(d, cx, y, s, f, fill):
    d.text((cx - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


def rtext(d, rx, y, s, f, fill):
    d.text((rx - d.textlength(s, font=f), y), s, font=f, fill=fill)


def trim(im):
    bb = im.getbbox()
    return im.crop(bb) if bb else im


# ------------------------------------------------------------------ logo
def logos(dl, out):
    def lg(src, name, H=600, bg=None, pad=60):
        im = trim(Image.open(os.path.join(dl, src)).convert("RGBA"))
        k = H / im.height
        im = im.resize((int(im.width * k), H), Image.LANCZOS)
        if bg is None:
            im.save(os.path.join(out, name + ".png"))
            return
        c = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), bg)
        c.paste(im, (pad, pad), im)
        c.save(os.path.join(out, name + ".png"))
    lg("shopee.png", "lg_shopee", 900)                         # tas + wordmark (vertikal)
    lg("shopee2.png", "lg_shopee_w", 300, (255, 255, 255, 255))
    lg("tiktok2.png", "lg_tiktok_ic", 800)
    lg("tiktok.png", "lg_tiktok_w", 300, (255, 255, 255, 255))
    lg("tokped.png", "lg_tokped_w", 260, (255, 255, 255, 255))
    lg("tiktok.png", "lg_tiktok", 300)
    lg("tokped.png", "lg_tokped", 260)
    # papan gabungan TikTok Shop | Tokopedia (satu grup usaha) untuk gedung kedua
    a = trim(Image.open(os.path.join(dl, "tiktok.png")).convert("RGBA"))
    b = trim(Image.open(os.path.join(dl, "tokped.png")).convert("RGBA"))
    a = a.resize((int(a.width * 260 / a.height), 260))
    b = b.resize((int(b.width * 220 / b.height), 220))
    W = max(a.width, b.width) + 160
    c = Image.new("RGBA", (W, 260 + 220 + 200), (255, 255, 255, 255))
    c.paste(a, ((W - a.width) // 2, 60), a)
    c.paste(b, ((W - b.width) // 2, 60 + 260 + 80), b)
    c.save(os.path.join(out, "lg_tt_tp.png"))


def dobujack(out):
    """tulisan DOBUJACK tebal merah (mengikuti papan toko) - transparan, versi kartu putih & versi tembok."""
    f = font(300)
    tw = int(ImageDraw.Draw(Image.new("L", (1, 1))).textlength("DOBUJACK", font=f))
    im = Image.new("RGBA", (tw + 80, 400), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((40, 20), "DOBUJACK", font=f, fill=RED + (255,))
    im = trim(im)
    im.save(os.path.join(out, "lg_dbj.png"))
    c = Image.new("RGBA", (im.width + 160, im.height + 160), (255, 255, 255, 255))
    c.paste(im, (80, 80), im)
    c.save(os.path.join(out, "lg_dbj_w.png"))
    c = Image.new("RGBA", (im.width + 160, im.height + 160), (24, 24, 28, 255))
    c.paste(im, (80, 80), im)
    c.save(os.path.join(out, "lg_dbj_k.png"))


def crops(ref, out):
    for n, (f, box) in CROPS.items():
        p = os.path.join(ref, f + ".png")
        if os.path.exists(p):
            im = Image.open(p).convert("RGB").crop(box)
            im.save(os.path.join(out, n + ".jpg"), quality=92)


# ------------------------------------------------------------------ kartu & layar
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
    d.text((52 + bw + 24, 42), date, font=fd, fill=GREY)
    for k, ln in enumerate(lines):
        d.text((52, 112 + 70 * k), ln, font=ft, fill=INK)
    im.save(out)


def phone_frame(W=900, H=1800):
    im = Image.new("RGB", (W, H), (246, 246, 248))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 70], fill=(20, 20, 24))
    d.text((40, 16), "12:12", font=font(36), fill="white")
    return im, d


def checkout(out, W=900, H=1800):
    """layar checkout 12.12: subtotal Rp100.000, ongkir dicoret jadi Rp0, total Rp100.000."""
    im, d = phone_frame(W, H)
    d.rectangle([0, 70, W, 230], fill=ORG)
    d.text((50, 110), "Checkout", font=font(72), fill="white")
    d.rounded_rectangle([W - 260, 105, W - 40, 195], 45, fill="white")
    ctext(d, W - 150, 118, "12.12", font(56), ORG)
    # produk
    d.rounded_rectangle([40, 270, W - 40, 620], 30, fill="white")
    d.rounded_rectangle([70, 300, 330, 590], 20, fill=(30, 30, 34))
    d.polygon([(130, 360), (175, 330), (215, 345), (255, 330), (300, 360), (280, 410), (260, 400), (260, 560),
               (140, 560), (140, 400), (120, 410)], fill=(238, 238, 240))
    d.text((370, 320), "Kaos Lokal", font=font(54), fill=INK)
    d.text((370, 400), "Hitam, L  x1", font=font(42, False), fill=GREY)
    d.text((370, 500), "Rp100.000", font=font(64), fill=ORG)
    # rincian
    d.rounded_rectangle([40, 660, W - 40, 1280], 30, fill="white")
    rows = [("Subtotal", "Rp100.000", INK), ("Ongkos kirim", "Rp15.000", GREY), ("Gratis ongkir", "-Rp15.000", GREEN)]
    y = 700
    for a, b, c in rows:
        d.text((80, y), a, font=font(50, False), fill=INK)
        rtext(d, W - 80, y, b, font(52), c)
        if a == "Ongkos kirim":
            tw = d.textlength(b, font=font(52))
            d.line([(W - 80 - tw - 6, y + 34), (W - 74, y + 34)], fill=RED, width=7)
        y += 110
    d.line([(80, y + 10), (W - 80, y + 10)], fill=(220, 220, 226), width=4)
    d.text((80, y + 50), "Ongkir", font=font(62), fill=INK)
    rtext(d, W - 80, y + 40, "Rp0", font(96), GREEN)
    d.text((80, y + 170), "Total", font=font(62), fill=INK)
    rtext(d, W - 80, y + 160, "Rp100.000", font(80), ORG)
    d.rounded_rectangle([40, 1340, W - 40, 1480], 40, fill=(232, 250, 240))
    ctext(d, W / 2, 1375, "GRATIS ONGKIR", font(70), GREEN)
    d.rounded_rectangle([40, H - 220, W - 40, H - 80], 40, fill=ORG)
    ctext(d, W / 2, H - 190, "Buat Pesanan", font(70), "white")
    im.save(out)


def fee_card(out, W=1100, H=1500):
    """struk potongan seller untuk kaos Rp100.000 (tarif maksimal fashion, seller non-Star)."""
    im = Image.new("RGB", (W, H), (252, 250, 244))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 190], fill=INK)
    ctext(d, W / 2, 30, "KAOS Rp100.000", font(76), (255, 214, 90))
    ctext(d, W / 2, 122, "yang dipotong dari penjual", font(42, False), (220, 222, 228))
    rows = [("Admin fashion", "-Rp10.000", "sampai 10%"), ("Program gratis ongkir", "-Rp8.000", "sampai 8%"),
            ("Biaya proses pesanan", "-Rp1.250", "per pesanan")]
    y = 250
    for a, b, c in rows:
        d.text((60, y), a, font=font(52), fill=INK)
        rtext(d, W - 60, y, b, font(58), RED)
        d.text((60, y + 70), c, font=font(36, False), fill=GREY)
        y += 170
    d.line([(50, y), (W - 50, y)], fill=(60, 60, 66), width=5)
    y += 30
    d.text((60, y), "Total potongan", font=font(58), fill=INK)
    rtext(d, W - 60, y, "Rp19.250", font(66), RED)
    y += 120
    d.rounded_rectangle([50, y, W - 50, y + 150], 40, fill=GREEN)
    d.text((90, y + 40), "Masuk ke penjual", font=font(52), fill="white")
    rtext(d, W - 90, y + 32, "Rp80.750", font(66), "white")
    y += 200
    d.text((60, y), "Belum termasuk iklan & komisi afiliator.", font=font(36, False), fill=GREY)
    d.text((60, H - 90), "Tarif maksimal, seller non-Star. Sumber: Shopee Seller Edu, metrotvnews", font=font(30, False),
           fill=GREY)
    im.save(out)


def _shirt(d, x, y, w, col, coll=(255, 255, 255)):
    s = w / 200
    pts = [(30, 40), (75, 10), (100, 22), (125, 10), (170, 40), (150, 85), (135, 78), (135, 200), (65, 200), (65, 78),
           (50, 85)]
    d.polygon([(x + px * s, y + py * s) for px, py in pts], fill=col)
    d.arc([x + 80 * s, y + 4 * s, x + 120 * s, y + 34 * s], 0, 180, fill=coll, width=max(2, int(5 * s)))


def web_store(out, ref, W=1600, H=1000):
    """mockup WEBSITE toko (kanal mandiri/IG): harga Rp90.000. ILUSTRASI."""
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 70], fill=(232, 233, 236))
    for k, c in enumerate(((236, 95, 85), (240, 190, 70), (90, 200, 100))):
        d.ellipse([24 + k * 40, 22, 50 + k * 40, 48], fill=c)
    d.rounded_rectangle([170, 14, 1100, 56], 21, fill="white")
    d.text((196, 18), "dobujack.com", font=font(30, False), fill=INK)
    d.rectangle([0, 70, W, 190], fill="white")
    lg = Image.open(os.path.join(os.path.dirname(out), "lg_dbj.png"))
    lg = lg.resize((int(lg.width * 70 / lg.height), 70))
    im.paste(lg, (60, 95), lg)
    for k, t in enumerate(("NEW", "T-SHIRT", "HOODIE", "BAG", "SALE")):
        d.text((700 + k * 170, 112), t, font=font(34), fill=INK if t != "SALE" else RED)
    d.line([(0, 190), (W, 190)], fill=(225, 225, 230), width=3)
    hero = os.path.join(ref, "interior.png")
    if os.path.exists(hero):
        h = Image.open(hero).convert("RGB").crop((0, 520, 1170, 1000)).resize((W, 300))
        im.paste(h, (0, 190))
    d.rectangle([0, 190, 620, 490], fill=(16, 16, 18))
    d.text((60, 250), "BELI LANGSUNG", font=font(58), fill="white")
    d.text((60, 330), "DI WEBSITE", font=font(58), fill=(255, 214, 90))
    d.text((60, 420), "harga lebih hemat", font=font(36, False), fill=(220, 220, 226))
    items = [("T-Shirt Basic", "Rp90.000", (24, 24, 26)), ("T-Shirt Grey", "Rp90.000", (150, 150, 156)),
             ("Rugby Shirt", "Rp150.000", (30, 40, 80)), ("Vest Outdoor", "Rp220.000", (70, 80, 60))]
    for k, (n, p, c) in enumerate(items):
        x = 60 + k * 385
        d.rounded_rectangle([x, 520, x + 350, 800], 20, fill=(242, 242, 244))
        _shirt(d, x + 80, 545, 190, c)
        d.text((x + 10, 815), n, font=font(36), fill=INK)
        d.text((x + 10, 865), p, font=font(48), fill=RED if k == 0 else INK)
    d.rounded_rectangle([60, 518, 410, 802], 20, outline=RED, width=8)
    d.rounded_rectangle([W - 330, 930, W - 20, 990], 30, fill=(255, 236, 150))
    ctext(d, W - 175, 938, "ILUSTRASI HARGA", font(32), INK)
    im.save(out)


def mp_page(out, W=900, H=1800):
    """halaman produk MARKETPLACE generik: kaos yang sama Rp100.000 + badge gratis ongkir. ILUSTRASI."""
    im, d = phone_frame(W, H)
    d.rectangle([0, 70, W, 200], fill=ORG)
    d.rounded_rectangle([40, 100, W - 40, 170], 35, fill="white")
    d.text((80, 112), "Cari kaos lokal...", font=font(38, False), fill=GREY)
    d.rectangle([0, 200, W, 900], fill=(236, 236, 240))
    _shirt(d, 220, 260, 460, (24, 24, 26))
    d.rounded_rectangle([40, 230, 330, 300], 20, fill=RED)
    ctext(d, 185, 240, "12.12", font(46), "white")
    d.text((50, 930), "Rp100.000", font=font(96), fill=ORG)
    d.text((50, 1060), "Kaos Basic Brand Lokal", font=font(52), fill=INK)
    d.rounded_rectangle([50, 1160, 560, 1240], 20, fill=(222, 247, 236))
    d.text((80, 1172), "GRATIS ONGKIR", font=font(48), fill=GREEN)
    d.text((50, 1290), "4.9  |  2rb+ terjual", font=font(40, False), fill=GREY)
    d.rounded_rectangle([40, H - 220, W - 40, H - 80], 40, fill=ORG)
    ctext(d, W / 2, H - 190, "Beli Sekarang", font(70), "white")
    d.rounded_rectangle([W - 400, 1380, W - 40, 1450], 35, fill=(255, 236, 150))
    ctext(d, W - 220, 1390, "ILUSTRASI HARGA", font(38), INK)
    im.save(out)


def billboard(out, W=1600, H=900):
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, H], fill=ORG)
    d.text((80, 60), "12.12", font=font(330), fill="white")
    d.rounded_rectangle([80, 480, 1520, 690], 60, fill="white")
    ctext(d, 800, 500, "GRATIS ONGKIR", font(150), ORG)
    d.text((90, 740), "Ongkir Rp0  ·  tanpa minimum", font=font(76), fill=(255, 236, 200))
    im.save(out)


def tags(out):
    """papan harga toko (gaya foto: putih, tulisan hitam, harga merah)."""
    for n, a, b in (("tg_tee", "T-SHIRT", "90K"), ("tg_rugby", "RUGBY", "150K"), ("tg_vest", "VEST", "220K"),
                    ("tg_bag", "SLINGBAG", "90K"), ("tg_hood", "HOODIE", "250K")):
        im = Image.new("RGB", (500, 380), "white")
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 499, 379], outline=INK, width=10)
        ctext(d, 250, 40, a, font(86 if len(a) < 7 else 66), INK)
        ctext(d, 250, 170, b, font(150), RED)
        im.save(os.path.join(out, n + ".png"))


def margin_card(out, W=1200, H=900):
    im = Image.new("RGB", (W, H), (252, 250, 244))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 170], fill=INK)
    ctext(d, W / 2, 40, "UNTUNG SELLER BAJU", font(76), (255, 214, 90))
    for k, (lab, v, c) in enumerate((("Dulu", 50, GREEN), ("Sekarang", 25, RED))):
        y = 260 + k * 250
        d.text((60, y + 30), lab, font=font(60), fill=INK)
        d.rounded_rectangle([400, y, 400 + int(700 * v / 50), y + 150], 30, fill=c)
        d.text((430, y + 30), f"{v}%", font=font(90), fill="white")
    d.text((60, H - 110), "Sumber: Kontan (seller pakaian, biaya naik sejak Mei 2026)", font=font(34, False), fill=GREY)
    im.save(out)


def parcel_label(out, W=600, H=420):
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=8)
    d.rectangle([0, 0, W, 90], fill=INK)
    d.text((30, 14), "EKSPEDISI", font=font(56), fill="white")
    for k in range(46):
        w = (3, 6, 9)[k * 7 % 3]
        d.rectangle([30 + k * 12, 120, 30 + k * 12 + w, 260], fill=INK)
    d.text((30, 290), "Bandung  >  Jakarta", font=font(44), fill=INK)
    d.text((30, 350), "1 x Kaos", font=font(36, False), fill=GREY)
    im.save(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--dl", required=True)
    ap.add_argument("--ref", required=True)
    ap.add_argument("--hpp", required=True)
    ap.add_argument("--qrs", default=None)
    ap.add_argument("--ggm", default=None, help="tekstur GGM (bungkus rokok generik, pita)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    logos(a.dl, a.out)
    dobujack(a.out)
    crops(a.ref, a.out)
    for n, media, col, date, title in NEWS:
        news_card(media, col, date, title, os.path.join(a.out, n + ".png"))
    checkout(os.path.join(a.out, "scr_co.png"))
    fee_card(os.path.join(a.out, "fee_card.png"))
    web_store(os.path.join(a.out, "web_dbj.png"), a.ref)
    mp_page(os.path.join(a.out, "scr_mp.png"))
    billboard(os.path.join(a.out, "bb_gok.png"))
    tags(a.out)
    margin_card(os.path.join(a.out, "margin_card.png"))
    parcel_label(os.path.join(a.out, "parcel_lbl.png"))
    for f in ("scr_sheet.png", "gs_badge.png", "brand.png"):
        p = os.path.join(a.hpp, f)
        if os.path.exists(p):
            shutil.copy(p, os.path.join(a.out, f))
    if a.ggm:
        for f in ("pack_front.png", "pack_polos.png", "pita.png"):
            p = os.path.join(a.ggm, f)
            if os.path.exists(p):
                shutil.copy(p, os.path.join(a.out, f))
    if a.qrs:
        for f in os.listdir(a.qrs):
            if not f.startswith(("art_", "news")) and not os.path.exists(os.path.join(a.out, f)):
                shutil.copy(os.path.join(a.qrs, f), os.path.join(a.out, f))
    print("ok", len(os.listdir(a.out)))


if __name__ == "__main__":
    main()
