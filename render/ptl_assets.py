"""Aset 2D video PTL "Pertalite: siapa yang menalangi selisih harganya?".
Logo resmi Pertamina dan foto dari pengguna dibaca dari folder unggahan, hasilnya ditulis ke OUTDIR (tidak disimpan
di repo). Teks harga, papan LED, tagihan, dan label dibuat dengan Pillow.

  python3 render/ptl_assets.py OUTDIR --logo LOGO.jpg [--photos a.jpg,b.jpg,...]
"""
import argparse
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

INTER = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
RED, RED2, GREEN, BLUE, INK = (227, 30, 36), (190, 20, 28), (178, 190, 30), (0, 118, 194), (16, 40, 28)


def F(w, s):
    return ImageFont.truetype(INTER % w, s)


def logo_parts(path, out):
    """potong simbol & logo penuh, latar putih -> transparan (alpha dari jarak ke putih)."""
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(np.float32)
    d = 255 - a.min(axis=2)                                   # 0 = putih
    alpha = np.clip(d * 2.2, 0, 255).astype(np.uint8)
    rgba = np.dstack([a.astype(np.uint8), alpha])
    full = Image.fromarray(rgba, "RGBA")
    ys, xs = np.where(alpha > 20)
    box = (xs.min() - 6, ys.min() - 6, xs.max() + 7, ys.max() + 7)
    full = full.crop(box)
    full.save(os.path.join(out, "lg_ptm.png"))
    # simbol = kolom-kolom berwarna sebelum celah lebar ke tulisan
    col = (alpha[:, box[0]:box[2]] > 20).any(axis=0)
    gap_start = None
    run = 0
    for i, c in enumerate(col):
        if not c:
            run += 1
            if run > 25 and gap_start is None:
                gap_start = i - run
        else:
            run = 0
    sym = full.crop((0, 0, gap_start + 4, full.height))
    sym.save(os.path.join(out, "lg_ptm_sym.png"))
    # kartu putih berlogo (fasia kanopi, tangki, kantor)
    for nm, src, pad in (("lg_ptm_card", full, 40), ("lg_ptm_symcard", sym, 30)):
        c = Image.new("RGBA", (src.width + 2 * pad, src.height + 2 * pad), (255, 255, 255, 255))
        c.alpha_composite(src, (pad, pad))
        c.convert("RGB").save(os.path.join(out, nm + ".png"))
    return full, sym


def totem(out, full):
    """muka tiang harga SPBU (mirip foto rujukan): kepala putih berlogo + nomor SPBU, deret harga merah."""
    W_, H_ = 600, 1500
    im = Image.new("RGB", (W_, H_), (244, 244, 242))
    d = ImageDraw.Draw(im)
    lg = full.copy()
    sym_w = 300
    # simbol besar + tulisan
    sym = lg.crop((0, 0, int(lg.width * .27), lg.height))
    s = sym.resize((sym_w, int(sym.height * sym_w / sym.width)), Image.LANCZOS)
    im.paste(s, ((W_ - sym_w) // 2, 60), s)
    d.text((W_ / 2, 60 + s.height + 70), "PERTAMINA", font=F("Bold", 92), fill=INK, anchor="mm")
    d.text((W_ / 2, 60 + s.height + 190), "54.651.31", font=F("SemiBold", 70), fill=(40, 40, 40), anchor="mm")
    top = 60 + s.height + 260
    d.rectangle([0, top, W_, H_], fill=RED)
    rows = [("PERTAMAX", "TURBO 98", "13600"), ("PERTAMAX", "92", "12500"), ("PERTALITE", "", None),
            ("PERTAMINA", "DEX", "BELUM")]
    rh = (H_ - top - 30) / len(rows)
    for k, (a, b, p) in enumerate(rows):
        y = top + 15 + k * rh
        d.line([(0, y), (W_, y)], fill=(255, 255, 255), width=5)
        d.text((22, y + rh * .36), a, font=F("Black", 44), fill=(255, 255, 255), anchor="lm")
        if b:
            d.text((22, y + rh * .68), b, font=F("Black", 40), fill=(255, 255, 255), anchor="lm")
        bx = (330, y + rh * .22, W_ - 20, y + rh * .8)
        d.rectangle(bx, fill=(18, 18, 18), outline=(230, 230, 230), width=4)
        if p is None:
            import json
            json.dump({"box": [bx[0] / W_, bx[1] / H_, bx[2] / W_, bx[3] / H_], "W": W_, "H": H_},
                      open(os.path.join(out, "totem.json"), "w"))
        if p:
            d.text(((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2), p if p != "BELUM" else "BELUM ADA",
                   font=F("Bold", 58 if p != "BELUM" else 38), fill=(255, 196, 40), anchor="mm")
    im.save(os.path.join(out, "totem.png"))
    # kotak digit PERTALITE (ditumpuk di atas kotak kosong; bisa diganti saat harga berubah)
    for p, col in (("10000", (255, 196, 40)), ("14000", (255, 70, 60)), ("11000", (255, 140, 40)),
                   ("12000", (255, 110, 40)), ("?????", (255, 196, 40))):
        bw, bh = 250, int(rh * .58)
        c = Image.new("RGB", (bw, bh), (18, 18, 18))
        dc = ImageDraw.Draw(c)
        dc.rectangle([0, 0, bw - 1, bh - 1], outline=(230, 230, 230), width=4)
        dc.text((bw / 2, bh / 2), p if p != "?????" else "? ? ?", font=F("Bold", 64), fill=col, anchor="mm")
        c.save(os.path.join(out, f"px_{p if p != '?????' else 'q'}.png"))
    return top, rh


def sign(out, name, text, bg=RED, fg=(255, 255, 255), w=900, h=200, font="Black", size=120, border=None):
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    if border:
        d.rectangle([6, 6, w - 7, h - 7], outline=border, width=10)
    d.text((w / 2, h / 2), text, font=F(font, size), fill=fg, anchor="mm")
    im.save(os.path.join(out, name + ".png"))


def led_board(out):
    """papan LED gedung bursa: harga minyak dunia & rupiah vs asumsi APBN."""
    W_, H_ = 1920, 1100
    im = Image.new("RGB", (W_, H_), (8, 12, 22))
    d = ImageDraw.Draw(im)
    d.text((60, 70), "HARGA MINYAK DUNIA", font=F("Bold", 92), fill=(255, 255, 255), anchor="lm")
    d.text((60, 200), "US$ / BAREL", font=F("SemiBold", 60), fill=(150, 170, 200), anchor="lm")
    d.text((W_ - 60, 200), "\u25B2 NAIK", font=F("Black", 110), fill=(255, 92, 70), anchor="rm")
    # grafik naik
    pts = [(60, 520), (300, 500), (520, 470), (760, 480), (980, 410), (1220, 380), (1460, 300), (1700, 260),
           (1860, 230)]
    d.line([(60, 430), (1860, 430)], fill=(90, 110, 140), width=4)
    d.text((1860, 455), "ASUMSI APBN", font=F("SemiBold", 44), fill=(150, 170, 200), anchor="rm")
    d.line(pts, fill=(255, 92, 70), width=14, joint="curve")
    d.line([(0, 600), (W_, 600)], fill=(60, 70, 90), width=6)
    d.text((60, 700), "RUPIAH / US$", font=F("Bold", 92), fill=(255, 255, 255), anchor="lm")
    d.text((W_ - 60, 700), "\u25BC MELEMAH", font=F("Black", 100), fill=(255, 92, 70), anchor="rm")
    d.text((60, 900), "MELESET DARI ASUMSI APBN 2027", font=F("Black", 84), fill=(255, 200, 60), anchor="lm")
    im.save(os.path.join(out, "led_ptl.png"))


def invoice(out):
    """lembar tagihan kompensasi (kertas) yang terbang dari menara ke gedung negara."""
    W_, H_ = 900, 1200
    im = Image.new("RGB", (W_, H_), (250, 248, 242))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_, 160], fill=RED)
    d.text((W_ / 2, 80), "TAGIHAN", font=F("Black", 110), fill=(255, 255, 255), anchor="mm")
    d.text((60, 230), "DANA KOMPENSASI BBM", font=F("Bold", 56), fill=(30, 30, 30), anchor="lm")
    d.text((60, 310), "Kepada: NEGARA (APBN)", font=F("SemiBold", 50), fill=(60, 60, 60), anchor="lm")
    for k in range(6):
        y = 420 + k * 90
        d.line([(60, y), (W_ - 60, y)], fill=(200, 196, 186), width=4)
        d.rectangle([60, y + 20, 60 + 260 + (k * 53) % 200, y + 52], fill=(210, 206, 196))
        d.rectangle([W_ - 260, y + 20, W_ - 60, y + 52], fill=(210, 206, 196))
    d.text((60, 1000), "Selisih per liter", font=F("SemiBold", 50), fill=(60, 60, 60), anchor="lm")
    d.text((W_ - 60, 1000), "Rp8.000", font=F("Black", 70), fill=RED, anchor="rm")
    # stempel
    st = Image.new("RGBA", (660, 200), (0, 0, 0, 0))
    ds = ImageDraw.Draw(st)
    ds.rounded_rectangle([8, 8, 652, 192], 24, outline=(205, 30, 40, 230), width=12)
    ds.text((330, 100), "BELUM DIBAYAR", font=F("Black", 70), fill=(205, 30, 40, 230), anchor="mm")
    st = st.rotate(10, expand=True, resample=Image.BICUBIC)
    im.paste(st, (140, 620), st)
    im.save(os.path.join(out, "invoice.png"))


def price_tags(out):
    for nm, txt, bg in (("tag_beras", "Rp15.000", (255, 214, 64)), ("tag_beras2", "Rp15.500", (255, 170, 60)),
                        ("tag_beras3", "Rp16.200", (255, 120, 60)), ("tag_ongkir", "ONGKIR \u25B2", RED),
                        ("tag_bahan", "BAHAN BAKU \u25B2", RED)):
        w = 620 if len(txt) > 9 else 520
        im = Image.new("RGB", (w, 220), bg)
        d = ImageDraw.Draw(im)
        d.rectangle([6, 6, w - 7, 213], outline=(30, 30, 30), width=8)
        d.text((w / 2, 110), txt, font=F("Black", 96 if len(txt) <= 9 else 80),
               fill=(20, 20, 20) if bg[0] == 255 and bg[1] > 150 else (255, 255, 255), anchor="mm")
        im.save(os.path.join(out, nm + ".png"))


def hitung(out):
    """kartu hitungan pengusaha: ongkos kirim + bahan baku per bulan."""
    W_, H_ = 1000, 1240
    im = Image.new("RGB", (W_, H_), (252, 250, 244))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_, 170], fill=(24, 54, 110))
    d.text((W_ / 2, 85), "HITUNG DARI SEKARANG", font=F("Black", 70), fill=(255, 255, 255), anchor="mm")
    rows = [("Ongkos kirim / bulan", "+ ?"), ("Bahan baku / bulan", "+ ?"), ("Bensin kurir / bulan", "+ ?")]
    for k, (a, b) in enumerate(rows):
        y = 290 + k * 210
        d.text((60, y), a, font=F("Bold", 62), fill=(30, 30, 30), anchor="lm")
        d.text((W_ - 60, y), b, font=F("Black", 80), fill=RED, anchor="rm")
        d.line([(60, y + 90), (W_ - 60, y + 90)], fill=(210, 205, 195), width=5)
    d.rectangle([40, 960, W_ - 40, 1180], fill=(255, 236, 180))
    d.text((70, 1070), "Tambahan biaya", font=F("Bold", 64), fill=(30, 30, 30), anchor="lm")
    d.text((W_ - 70, 1070), "Rp ...", font=F("Black", 90), fill=RED, anchor="rm")
    im.save(os.path.join(out, "hitung.png"))


def photos(out, paths):
    names = ["ph_kilang", "ph_tanker", "ph_spbu", "ph_kantor"]
    for nm, p in zip(names, paths):
        im = Image.open(p).convert("RGB")
        if max(im.size) < 700:
            im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS).filter(ImageFilter.SHARPEN)
        im.save(os.path.join(out, nm + ".jpg"), quality=92)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--logo", required=True)
    ap.add_argument("--photos", default="")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    full, sym = logo_parts(a.logo, a.out)
    totem(a.out, full)
    sign(a.out, "sg_pertalite", "PERTALITE", bg=(0, 150, 70), size=130)
    sign(a.out, "sg_pertamax", "PERTAMAX", bg=(0, 90, 170), size=130)
    sign(a.out, "sg_kilang", "KILANG MINYAK", bg=(250, 250, 248), fg=INK, size=110, w=1100, border=RED)
    sign(a.out, "sg_lapangan", "LAPANGAN MINYAK", bg=(250, 250, 248), fg=INK, size=100, w=1150, border=RED)
    sign(a.out, "sg_tbbm", "TERMINAL BBM", bg=(250, 250, 248), fg=INK, size=110, w=1000, border=RED)
    sign(a.out, "sg_kemenkeu", "KEMENTERIAN KEUANGAN", bg=(24, 54, 110), fg=(255, 255, 255), size=84, w=1300,
         font="Bold")
    sign(a.out, "sg_toko", "TOKO SEMBAKO", bg=(24, 120, 70), size=110, w=1000)
    led_board(a.out)
    invoice(a.out)
    price_tags(a.out)
    hitung(a.out)
    if a.photos:
        photos(a.out, a.photos.split(","))
    print("ok", len(os.listdir(a.out)))


if __name__ == "__main__":
    main()
