"""Tekstur video "Persib: hadiah juara cuma cukup gaji sebulan" (PS3, Bedah Bisnis).
Logo resmi Persib (diunduh, TIDAK disimpan di repo), peta Asia Tenggara dari data Natural Earth (domain publik),
layar kolom komentar, papan nama, tiket laga. Folder tekstur JBT ditautkan (uang kertas generik, layar tracker).

  python3 render/ps3_assets.py OUTDIR --base JBT_TEX --logo persib_logo.png --ne ne_50m_admin_0_countries.geojson
"""
import argparse
import json
import os
import random
import textwrap

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
F8 = os.path.join(FD, "PlusJakartaSans-800.ttf")
F7 = os.path.join(FD, "PlusJakartaSans-700.woff")
INK = (24, 22, 20)
GREY = (110, 114, 124)
BLUE = (31, 79, 209)


def F(sz, kind="b"):
    try:
        return ImageFont.truetype({"b": F8, "m": F7}[kind], sz)
    except OSError:
        return ImageFont.truetype(F8, sz)


def ctext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


# ------------------------------------------------------------------ peta
LON0, LON1, LAT0, LAT1 = 94.0, 122.0, -9.5, 17.5
CITIES = [("BANDUNG", 107.61, -6.91, (255, 214, 64)), ("BANGKOK", 100.50, 13.75, (255, 255, 255)),
          ("KUALA LUMPUR", 101.69, 3.14, (255, 255, 255)), ("SINGAPURA", 103.82, 1.35, (255, 255, 255))]
HL = {"Indonesia": (46, 96, 214), "Thailand": (70, 120, 190), "Malaysia": (70, 120, 190), "Singapore": (70, 120, 190)}


def sea_map(out, ne):
    W, H = 2000, int(2000 * (LAT1 - LAT0) / (LON1 - LON0))
    sc = 2

    def P(lon, lat):
        return ((lon - LON0) / (LON1 - LON0) * W * sc, (LAT1 - lat) / (LAT1 - LAT0) * H * sc)
    im = Image.new("RGB", (W * sc, H * sc), (10, 22, 52))
    d = ImageDraw.Draw(im)
    for k in range(0, W * sc, 80 * sc):                    # kisi lintang/bujur halus
        d.line((k, 0, k, H * sc), fill=(18, 34, 72), width=sc)
    for k in range(0, H * sc, 80 * sc):
        d.line((0, k, W * sc, k), fill=(18, 34, 72), width=sc)
    gj = json.load(open(ne))
    for ft in gj["features"]:
        nm = ft["properties"].get("ADMIN") or ft["properties"].get("NAME")
        g = ft["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        col = HL.get(nm, (34, 52, 92))
        for poly in polys:
            ring = poly[0]
            if not any(LON0 - 5 < x < LON1 + 5 and LAT0 - 5 < y < LAT1 + 5 for x, y in ring):
                continue
            d.polygon([P(x, y) for x, y in ring], fill=col, outline=(150, 180, 240), width=2 * sc)
    im = im.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    for nm, x, y, col in [("THAILAND", 101.0, 15.6, (220, 232, 255)), ("MALAYSIA", 102.2, 5.0, (220, 232, 255)),
                          ("INDONESIA", 113.5, -1.2, (255, 255, 255))]:
        px, py = (x - LON0) / (LON1 - LON0) * W, (LAT1 - y) / (LAT1 - LAT0) * H
        ctext(d, px, py, nm, F(44), col)
    json.dump({nm: [(x - LON0) / (LON1 - LON0), (LAT1 - y) / (LAT1 - LAT0)] for nm, x, y, _ in CITIES},
              open(os.path.join(out, "map_sea.json"), "w"))
    im.save(os.path.join(out, "map_sea.jpg"), quality=93)


# ------------------------------------------------------------------ komentar
def comments(out):
    W, H = 720, 2200
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    ctext(d, W / 2, 34, "Komentar  (8.264)", F(40), INK)
    d.line((0, 110, W, 110), fill=(230, 230, 234), width=2)
    rnd = random.Random(5)
    cs = [("ujang.bdg", "Akademi! biar pemain lokal jadi bintang"), ("rina_biru", "Stadion, rumput GBLA dulu bener-in"),
          ("asep.maung", "Pemain bintang biar tembus ACL"), ("dede", "akademi, investasi jangka panjang"),
          ("teh.euis", "stadion, biar nggak pindah-pindah kandang"), ("galih", "pemain bintang lah, jangan pelit"),
          ("kang.ade", "akademi + training ground"), ("putri", "noted: catat per pos"),
          ("bobotoh99", "stadion dulu, rumputnya mahal"), ("hadi", "akademi, hadiah cuma tambahan")]
    cols = [(31, 79, 209), (206, 40, 44), (24, 140, 84), (201, 134, 66), (120, 60, 160), (40, 40, 48)]
    y = 140
    for k, (u, t) in enumerate(cs):
        d.ellipse((34, y, 104, y + 70), fill=cols[k % 6])
        ctext(d, 69, y + 12, u[0].upper(), F(36), (255, 255, 255))
        d.text((124, y), u, font=F(30), fill=INK)
        for j, ln in enumerate(textwrap.wrap(t, 30)[:2]):
            d.text((124, y + 44 + j * 42), ln, font=F(32, "m"), fill=(36, 36, 42))
        d.text((W - 150, y + 4), f"{rnd.randint(80, 4000)} suka", font=F(24, "m"), fill=GREY)
        y += 200
    im.save(os.path.join(out, "scr_comments_ps3.jpg"), quality=92)


# ------------------------------------------------------------------ logo
def logo(out, src):
    im = Image.open(src).convert("RGBA")
    bb = im.getbbox()
    im = im.crop(bb)
    pad = int(max(im.size) * .04)
    c = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    c.paste(im, (pad, pad), im)
    c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    c.save(os.path.join(out, "lg_persib.png"))
    # versi dengan latar putih membulat (stiker) untuk jersey / papan
    w, h = c.size
    s = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle((0, 0, w + 79, h + 79), 60, fill=(255, 255, 255, 255))
    s.paste(c, (40, 40), c)
    s.save(os.path.join(out, "lg_persib_w.png"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--base", required=True)
    ap.add_argument("--logo", required=True)
    ap.add_argument("--ne", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for f in os.listdir(a.base):
        dst = os.path.join(a.out, f)
        if not os.path.exists(dst):
            os.symlink(os.path.join(os.path.abspath(a.base), f), dst)
    logo(a.out, a.logo)
    sea_map(a.out, a.ne)
    comments(a.out)
    print("tekstur PS3 ->", a.out)


if __name__ == "__main__":
    main()
