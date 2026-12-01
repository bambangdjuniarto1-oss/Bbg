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
    print("ok", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
