"""Tekstur video "Hadiah juara Persib Rp10,5 miliar belum dibayar": foto dokumentasi juara 2025/26, logo I.League /
BRI / BRI Super League, grafis klarifikasi I.League (foto Ferry Paulus), tangkapan berita, mockup jersey 2026/27,
kartu-kartu headline berita dan kartu kutipan pernyataan. Aset pihak ketiga TIDAK disimpan di repo — hanya skrip ini.

  python3 render/hdh_assets.py OUTDIR --dl DLDIR --web WEBDIR --bbt BBT_TEXDIR
"""
import argparse
import os
import shutil
import textwrap

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "PlusJakartaSans-800.ttf")
FONT7 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "PlusJakartaSans-700.woff")

# foto dokumentasi juara 2025/26 (urutan dipakai adegan)
PHOTOS = ["ph_katadata", "ph_viva_bri", "pc_poster_champions_web_cdce6e2e9d", "ph_antara_bali", "ph_jawapos",
          "ph_antara_mega", "pc_pawai_pandu_89fb9dbded", "ph_metrotv", "ph_detik_klok", "pc_bojan_nando_e4319b042f",
          "ph_bola", "ph_antara_mega2"]
ARTS = {"t0": ("art_suara", 520), "t2": ("art_ileague", 0), "t5": ("art_umuh", 0), "t8": ("art_vivabdg", 0),
        "t9": ("art_bola18", 0)}
NEWS = [  # (media, warna badge, tanggal, judul)
    ("Suara.com", "#E2231A", "25 Nov 2026",
     "I League Akui Rp10,5 M Hadiah Juara Persib Belum Dikasih, Ferry Paulus: Ada Sponsor Belum Bayar"),
    ("VIVA", "#D71920", "25 Nov 2026",
     "Persib Belum Terima Hadiah Rp10,5 Miliar, I.League Tegaskan Keterlambatan Bukan karena BRI"),
    ("Republik Bobotoh", "#1F4FD1", "26 Nov 2026",
     "I.League Buka Suara soal Hadiah Juara Persib Rp10,5 Miliar, BRI Ternyata Sudah Tuntaskan Kewajibannya"),
    ("Pikiran Rakyat", "#0A5BA8", "26 Nov 2026",
     "BRI Buka Suara soal Hadiah Juara Persib Rp10,5 Miliar, Tegaskan Tak Ada Kewajiban Tertunda ke iLeague"),
    ("infopersib", "#1F4FD1", "27 Nov 2026",
     "Hadiah Juara Persib Rp10,5 Miliar Belum Cair, Umuh Muchtar Pertanyakan Keberadaan Uang"),
    ("VIVA Bandung", "#D71920", "27 Nov 2026",
     "Kronologi Uang Juara Persib Tertahan, Ini Perkembangan Terbarunya!"),
]


def font(sz, bold=True):
    try:
        return ImageFont.truetype(FONT if bold else FONT7, sz)
    except OSError:
        return ImageFont.truetype(FONT, sz)


def logo(src, out, scale=1.0, pad=0):
    im = Image.open(src).convert("RGBA")
    im = im.crop(im.getbbox())
    if scale != 1.0:
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    if pad:
        c = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
        c.paste(im, (pad, pad))
        im = c
    im.save(out)


def photo(src, out, w=1400):
    im = Image.open(src).convert("RGB")
    if im.width > w:
        im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    im.save(out, quality=90)


def jersey_cutout(src, out):
    """foto produk jersey berlatar putih -> PNG alfa (latar putih & bayangan lantai dibuang)."""
    im = Image.open(src).convert("RGB")
    w, h = im.size
    px = im.load()
    mask = Image.new("L", (w, h), 0)
    mp = mask.load()
    # flood fill dari tepi: piksel terang & tak berwarna = latar
    from collections import deque
    seen = bytearray(w * h)
    q = deque([(x, 0) for x in range(w)] + [(x, h - 1) for x in range(w)] + [(0, y) for y in range(h)] +
              [(w - 1, y) for y in range(h)])

    def bg(c):
        r, g, b = c
        return min(r, g, b) > 200 and max(r, g, b) - min(r, g, b) < 28
    while q:
        x, y = q.popleft()
        i = y * w + x
        if seen[i]:
            continue
        seen[i] = 1
        if not bg(px[x, y]):
            continue
        mp[x, y] = 255
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h and not seen[ny * w + nx]:
                q.append((nx, ny))
    alpha = Image.eval(mask, lambda v: 255 - v).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    rgba = im.convert("RGBA")
    rgba.putalpha(alpha)
    # buang bayangan lantai: potong di celah baris kosong pertama di bawah badan jersey
    al = alpha.point(lambda v: 255 if v > 40 else 0)
    rows = [sum(1 for x in range(0, w, 4) if al.getpixel((x, y))) for y in range(h)]
    top = next(y for y in range(h) if rows[y])
    cut = h
    for y in range(top + h // 3, h):
        if rows[y] == 0:
            cut = y
            break
    al = al.crop((0, 0, w, cut))
    rgba = rgba.crop((0, 0, w, cut)).crop(al.getbbox())
    rgba = rgba.resize((rgba.width * 2, rgba.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2))
    rgba.save(out)


def news_card(media, col, date, title, out, W=1200):
    """kartu headline berita (gaya daftar berita), latar putih, badge media berwarna."""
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


def quote_card(bri_logo, out, W=1400, H=900):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 1, H - 1], 46, fill=(255, 255, 255, 255))
    d.rounded_rectangle([0, 0, W - 1, 150], 46, fill=(0, 82, 156, 255))
    d.rectangle([0, 100, W - 1, 150], fill=(0, 82, 156, 255))
    lg = Image.open(bri_logo).convert("RGBA")
    lg = lg.crop(lg.getbbox())
    # logo BRI biru -> putih di header
    r, g, b, a = lg.split()
    white = Image.merge("RGBA", (a.point(lambda v: 255), a.point(lambda v: 255), a.point(lambda v: 255), a))
    white.thumbnail((360, 86))
    im.alpha_composite(white, (60, 32))
    fh = font(40)
    tag = "KLARIFIKASI RESMI I.LEAGUE"
    d.text((W - 60 - fh.getlength(tag), 52), tag, font=fh, fill=(255, 214, 64))
    fq = font(66)
    q = ("“BRI sebagai title sponsor telah memenuhi seluruh kewajiban dan komitmen kerja samanya "
         "secara penuh, tepat waktu, dan profesional.”")
    for k, ln in enumerate(textwrap.wrap(q, 34)):
        d.text((70, 205 + 92 * k), ln, font=fq, fill=(14, 26, 54))
    fs = font(36, False)
    d.text((70, H - 92), "Pernyataan I.League, 25 November 2026", font=fs, fill=(90, 100, 118))
    im.save(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--dl", required=True)
    ap.add_argument("--web", required=True)
    ap.add_argument("--bbt", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for f in os.listdir(a.bbt):                       # dunia Bandung & logo sponsor dari video sebelumnya
        shutil.copy(os.path.join(a.bbt, f), os.path.join(a.out, f))
    for k, n in enumerate(PHOTOS, 1):
        photo(os.path.join(a.dl, n + ".jpg"), os.path.join(a.out, f"jr{k:02d}.jpg"))
    photo(os.path.join(a.dl, "ileague_press.jpg"), os.path.join(a.out, "ferry_press.jpg"))
    im = Image.open(os.path.join(a.dl, "ileague_press.jpg")).convert("RGB")
    im.crop((30, 0, 396, 563)).resize((732, 1126), Image.LANCZOS).save(os.path.join(a.out, "ferry.jpg"), quality=92)
    logo(os.path.join(a.dl, "ileague_logo.png"), os.path.join(a.out, "lg_ileague.png"), .6)
    logo(os.path.join(a.dl, "bri.png"), os.path.join(a.out, "lg_bri.png"), .7)
    logo(os.path.join(a.dl, "competition95.png"), os.path.join(a.out, "lg_brisl.png"), .5)
    jersey_cutout(os.path.join(a.dl, "j_fka.jpg"), os.path.join(a.out, "jersey_mock.png"))
    for key, (n, top) in ARTS.items():
        p = os.path.join(a.web, key + ".png")
        if os.path.exists(p):
            im = Image.open(p).convert("RGB")
            im.crop((0, top, im.width, min(im.height, top + 2600))).save(os.path.join(a.out, n + ".jpg"), quality=90)
    for k, (m, c, dt, t) in enumerate(NEWS, 1):
        news_card(m, c, dt, t, os.path.join(a.out, f"news{k:02d}.png"))
    quote_card(os.path.join(a.dl, "bri.png"), os.path.join(a.out, "quote_bri.png"))
    print("ok", len(os.listdir(a.out)))


if __name__ == "__main__":
    main()
