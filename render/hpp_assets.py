"""Tekstur iklan story "Kalkulator HPP / COGS" (Bedah Angka Usaha).

  python3 render/hpp_assets.py PRODUCT.png OUT_DIR

PRODUCT.png = gambar katalog produk 1080x1080 (laptop berisi sheet + badge Google Sheets).
Hasil: scr_sheet.png (layar sheet), gs_badge.png (badge bulat, latar transparan), brand.png (logo + BEDAH ANGKA USAHA),
prod_full.png (katalog utuh), lbl_esteh.png (stiker gelas), tag_*.png tidak dipakai (label pakai pelat 3D).
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size, bold=True):
    for p in ("render/fonts/PlusJakartaSans-800.ttf", FONT_B):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main(src, out):
    os.makedirs(out, exist_ok=True)
    im = Image.open(src).convert("RGB")
    W, H = im.size
    k = W / 1080
    # layar sheet di dalam laptop
    scr = im.crop((int(255 * k), int(470 * k), int(946 * k), int(858 * k)))
    # badge katalog menimpa pojok kanan atas bar judul: tutup dengan warna bar
    dr = ImageDraw.Draw(scr)
    bar = scr.getpixel((int(560 * k), int(8 * k)))
    dr.rectangle((int(600 * k), 0, scr.width, int(27 * k)), fill=bar)
    scr = scr.resize((scr.width * 2, scr.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    scr.save(os.path.join(out, "scr_sheet.png"))
    # badge Google Sheets bulat
    cx, cy, r = 940 * k, 395 * k, 92 * k
    bd = im.crop((int(cx - r), int(cy - r), int(cx + r), int(cy + r))).resize((512, 512), Image.LANCZOS)
    m = Image.new("L", (2048, 2048), 0)
    ImageDraw.Draw(m).ellipse((8, 8, 2040, 2040), fill=255)
    m = m.resize((512, 512), Image.LANCZOS)
    bd = bd.convert("RGBA")
    bd.putalpha(m)
    bd.save(os.path.join(out, "gs_badge.png"))
    # logo merek
    br = im.crop((int(58 * k), int(52 * k), int(400 * k), int(98 * k)))
    br = br.resize((br.width * 3, br.height * 3), Image.LANCZOS)
    br.save(os.path.join(out, "brand.png"))
    im.save(os.path.join(out, "prod_full.png"))
    # judul produk (potong dari katalog: Kalkulator HPP / COGS + subjudul)
    tt = im.crop((int(58 * k), int(120 * k), int(700 * k), int(400 * k)))
    tt.resize((tt.width * 2, tt.height * 2), Image.LANCZOS).save(os.path.join(out, "prod_title.png"))
    # stiker gelas es teh
    lb = Image.new("RGBA", (900, 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(lb)
    d.rounded_rectangle((10, 10, 890, 410), 60, fill=(255, 252, 240, 255), outline=(200, 150, 30, 255), width=14)
    f1, f2 = font(150), font(110)
    for txt, f, y in (("ES TEH", f1, 40), ("JUMBO", f2, 220)):
        w = d.textlength(txt, font=f)
        d.text(((900 - w) / 2, y), txt, font=f, fill=(150, 62, 14, 255))
    lb.save(os.path.join(out, "lbl_esteh.png"))
    esteh_screen(os.path.join(out, "scr_esteh.png"), scr.size)
    print("ok", out)


def esteh_screen(path, size):
    """layar tab RESEP gaya template (bar kuning, judul hijau, header emas) untuk contoh es teh jumbo; angka
    memakai harga satuan dari sheet produk (es batu Rp2/gram, cup Rp600, tutup + sedotan Rp300)."""
    W_, H_ = size
    im = Image.new("RGB", (W_, H_), "#FFFFFF")
    d = ImageDraw.Draw(im)
    reg = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    bold = FONT_B
    f = lambda s, b=False: ImageFont.truetype(bold if b else reg, s)  # noqa: E731
    sc = W_ / 1382
    S = lambda v: int(v * sc)  # noqa: E731
    d.rectangle((0, 0, W_, S(56)), fill="#FFF4A2")
    d.text((S(22), S(14)), "KALKULATOR HPP / COGS", font=f(S(26), True), fill="#1F1A10")
    x = S(470)
    for t in ("HOME", "MENU", "RESEP", "BAHAN BAKU"):
        col = "#B45F06" if t == "RESEP" else "#1F1A10"
        d.text((x, S(16)), t, font=f(S(22), True), fill=col)
        w = d.textlength(t, font=f(S(22), True))
        d.line((x, S(44), x + w, S(44)), fill=col, width=S(3))
        x += w + S(48)
    tt = "ES TEH JUMBO"
    ft = f(S(60), True)
    d.text(((W_ - d.textlength(tt, font=ft)) / 2, S(72)), tt, font=ft, fill="#274E13")
    # tabel resep
    x0, y0, rh = S(20), S(168), S(62)
    cols = [("Bahan", S(330)), ("Takaran", S(150)), ("Satuan", S(120)), ("Biaya", S(190))]
    rows = [("Teh tubruk", "5", "gram", "Rp200"), ("Gula pasir", "20", "gram", "Rp400"),
            ("Es batu kristal", "150", "gram", "Rp300"), ("Cup plastik", "1", "pcs", "Rp600"),
            ("Tutup + sedotan", "1", "pcs", "Rp300")]
    xs = [x0]
    for _, w in cols:
        xs.append(xs[-1] + w)
    d.rectangle((x0, y0, xs[-1], y0 + rh), fill="#F1C232")
    for i, (t, w) in enumerate(cols):
        fh = f(S(25), True)
        d.text((xs[i] + (w - d.textlength(t, font=fh)) / 2, y0 + S(17)), t, font=fh, fill="#1F1A10")
    for r, row in enumerate(rows):
        y = y0 + rh * (r + 1)
        for i, v in enumerate(row):
            fv = f(S(25))
            col = "#1155CC" if i in (1,) else "#1F1A10"
            if i == 0:
                d.text((xs[i] + S(14), y + S(17)), v, font=fv, fill=col)
            else:
                d.text((xs[i + 1] - S(14) - d.textlength(v, font=fv), y + S(17)), v, font=fv, fill=col)
    yt = y0 + rh * (len(rows) + 1)
    d.rectangle((x0, yt, xs[-1], yt + rh), fill="#FFE599")
    d.text((x0 + S(14), yt + S(16)), "HPP per porsi", font=f(S(26), True), fill="#1F1A10")
    v = "Rp1.800"
    d.text((xs[-1] - S(14) - d.textlength(v, font=f(S(28), True)), yt + S(15)), v, font=f(S(28), True), fill="#1F1A10")
    for k in range(len(rows) + 3):
        d.line((x0, y0 + rh * k, xs[-1], y0 + rh * k), fill="#1F1A10", width=S(2))
    for xx in xs:
        d.line((xx, y0, xx, yt + rh), fill="#1F1A10", width=S(2))
    # ringkasan kanan
    cx0, cx1 = S(840), W_ - S(20)
    cards = [("Harga Jual", "Rp5.000", "#1155CC", "#FFFFFF"), ("Profit per Porsi", "Rp3.200", "#1F1A10", "#FFFFFF"),
             ("Profit Margin", "64,0%", "#1F1A10", "#FFE599"), ("HPP % Harga Jual", "36,0%", "#1F1A10", "#FFFFFF")]
    ch = S(118)
    for k, (lab, val, vc, bg) in enumerate(cards):
        y = y0 + k * (ch + S(14))
        d.rectangle((cx0, y, cx1, y + ch), fill=bg, outline="#1F1A10", width=S(2))
        d.text((cx0 + S(18), y + S(12)), lab, font=f(S(23)), fill="#5B5246")
        d.text((cx0 + S(18), y + S(46)), val, font=f(S(50), True), fill=vc)
    im.save(path)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
