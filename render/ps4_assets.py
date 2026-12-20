"""Tekstur video "Persib: brand & bobotoh satu mesin" (PS4, Bedah Bisnis).
Foto berita/tokoh diunduh dari artikel media (og:image) dan TIDAK disimpan di repo — hanya skrip ini. Foto dipotong
(pita watermark kanal dibuang), lalu disusun jadi kartu berita bersumber, layar profil Instagram @persib (UI generik,
bukan tiruan aplikasi), akun media fans, pemutar lagu "Kami Biru", peta Indonesia (Natural Earth, domain publik),
dan kolom komentar asal kota. Folder tekstur PS3 ditautkan (logo resmi Persib, uang kertas generik, dll).

  python3 render/ps4_assets.py OUTDIR --base PS3_TEX --og OG_DIR --ne ne_50m_admin_0_countries.geojson \
      --followers 11102627
"""
import argparse
import json
import os
import random
import textwrap

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
F8 = os.path.join(FD, "PlusJakartaSans-800.ttf")
F7 = os.path.join(FD, "PlusJakartaSans-700.woff")
INK = (22, 28, 44)
GREY = (104, 112, 128)
BLUE = (31, 79, 209)
NAVY = (12, 29, 79)
CREAM = (244, 239, 230)
GOLD = (233, 185, 73)


def F(sz, kind="b"):
    try:
        return ImageFont.truetype({"b": F8, "m": F7}[kind], sz)
    except OSError:
        return ImageFont.truetype(F8, sz)


def ctext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


def cover(im, w, h, fy=.4):
    """potong-isi (object-fit: cover), titik fokus vertikal fy."""
    sc = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    x0 = (im.width - w) // 2
    y0 = int((im.height - h) * fy)
    return im.crop((x0, y0, x0 + w, y0 + h))


# ------------------------------------------------------------------ foto (sumber og:image, pita watermark dibuang)
PHOTOS = {  # nama: (file og, potong l,t,r,b dalam fraksi)
    "ph_bimo": ("bimo_kompas", (0, 0, 1, .86)),
    "ph_bimo_zlatan": ("bimo_zlatan_idn", (0, 0, 1, 1)),
    "ph_bimo_paz": ("bimo_paz_hr", (0, 0, 1, 1)),
    "ph_bimo_wc": ("bimo_wc", (0, 0, 1, 1)),
    "ph_nobar": ("nobar_pasupati", (0, 0, 1, .82)),
    "ph_tolic": ("tolic_metro", (0, 0, 1, 1)),
    "ph_tolic2": ("tolic_haru", (0, 0, 1, 1)),
    "ph_hodak": ("hodak_jp", (0, 0, 1, 1)),
    "ph_hodak_pc": ("hodak_metro", (0, 0, 1, 1)),
    "ph_bobotoh1": ("gbla_antara", (0, 0, 1, 1)),
    "ph_bobotoh2": ("hodak_psm", (0, 0, 1, 1)),
    "ph_tribun": ("tolic_energi", (0, 0, 1, 1)),
    "ph_juara": ("juara_viva", (0, 0, 1, 1)),
    "ph_juara2": ("konvoi_kata", (0, 0, 1, 1)),
    "ph_konvoi": ("konvoi_metro", (0, 0, 1, 1)),
    "ph_konvoi_bus": ("konvoi_jp", (0, 0, 1, 1)),
    "ph_tim": ("kandang_metro", (0, 0, 1, 1)),
    "ph_gol": ("hodak_cs", (0, 0, 1, 1)),
    "ph_launch": ("skuad_antara", (0, 0, .87, .9)),
    "ph_squad": ("hodak_angker", (0, 0, 1, 1)),
}


def photos(out, og):
    for nm, (src, (l, t, r, b)) in PHOTOS.items():
        im = Image.open(os.path.join(og, src + ".jpg")).convert("RGB")
        w, h = im.size
        im = im.crop((int(l * w), int(t * h), int(r * w), int(b * h)))
        if im.width < 1000:
            k = 1000 / im.width
            im = im.resize((1000, round(im.height * k)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 60, 2))
        im.save(os.path.join(out, nm + ".jpg"), quality=93)


# ------------------------------------------------------------------ kartu berita bersumber
NEWS = {  # nama: (foto, kanal, tanggal, judul, fokus-y)
    "nw_zlatan": ("ph_bimo_zlatan", "IDN Times", "24 Mei 2026", "Ganindra Bimo kasih jersey Persib ke Zlatan Ibrahimovic", .3),
    "nw_paz": ("ph_bimo_paz", "VIVA.co.id", "30 Nov 2026", "Ganindra Bimo beri jersey Persib ke Nico Paz, bintang Como", .3),
    "nw_wc": ("ph_bimo_wc", "IDN Times", "20 Jul 2026", "Ganindra Bimo nonton final Piala Dunia 2026 pakai jersey Persib", .3),
    "nw_nobar": ("ph_nobar", "detikJabar", "19 Okt 2026", "Setia mendukung Persib lewat layar nobar di kolong flyover Pasupati", .5),
    "nw_gbla": ("ph_tim", "VIVA.co.id", "Des 2025", "Kandang Persib angker: 18 laga kandang beruntun tak terkalahkan di GBLA", .3),
    "nw_hodak": ("ph_hodak", "persib.co.id", "2025/26", "\u201cDukungan Bobotoh adalah keuntungan besar bagi kami setiap kali bermain di kandang\u201d", .3),
    "nw_tolic": ("ph_tribun", "Bola.com", "11 Sep 2026", "Igor Tolic: dukungan Bobotoh semakin luar biasa, lebih baik dari musim lalu", .45),
    "nw_sponsor": ("ph_launch", "Rakyat Merdeka", "25 Agu 2026", "Persib didukung 16 sponsor musim 2026/2027, 6 mitra baru bergabung", .45),
    "nw_juara": ("ph_juara", "VIVA.co.id", "24 Mei 2026", "Persib juara Super League 3 kali beruntun, bintang kelima di logo", .45),
    "nw_konvoi": ("ph_konvoi", "Metro TV", "24 Mei 2026", "Ribuan Bobotoh penuhi Jalan Asia Afrika rayakan Persib juara", .5),
}


def news_card(out, nm, ph, src, date, title, fy):
    W, H, PH = 1200, 1000, 640
    im = Image.new("RGB", (W, H), CREAM)
    im.paste(cover(Image.open(os.path.join(out, ph + ".jpg")).convert("RGB"), W, PH, fy), (0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((0, PH, W, PH + 12), fill=BLUE)
    d.text((56, PH + 44), src.upper(), font=F(34), fill=BLUE)
    tw = d.textlength(src.upper(), font=F(34))
    d.text((56 + tw + 24, PH + 46), "\u2022  " + date, font=F(30, "m"), fill=GREY)
    lines = textwrap.wrap(title, 40)[:3]
    fs = 52 if len(lines) <= 2 else 46
    for j, ln in enumerate(lines):
        d.text((56, PH + 108 + j * (fs + 12)), ln, font=F(fs), fill=INK)
    im.save(os.path.join(out, nm + ".jpg"), quality=93)


# ------------------------------------------------------------------ layar profil Instagram @persib (UI generik)
def fmt_jt(n):
    return f"{n / 1e6:.1f}".replace(".", ",") + " jt"


def ig_screen(out, followers):
    W, H = 720, 1560
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    ctext(d, W / 2, 40, "Instagram", F(40), INK)
    d.line((0, 112, W, 112), fill=(232, 234, 240), width=2)
    lg = Image.open(os.path.join(out, "lg_persib.png")).convert("RGBA")
    av = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
    ImageDraw.Draw(av).ellipse((0, 0, 199, 199), fill=(245, 247, 252, 255), outline=BLUE, width=8)
    lg.thumbnail((128, 128), Image.LANCZOS)
    av.alpha_composite(lg, ((200 - lg.width) // 2, (200 - lg.height) // 2))
    im.paste(av, (40, 150), av)
    for k, (v, lab) in enumerate(((("8.900+"), "postingan"), (fmt_jt(followers), "pengikut"), ("150", "mengikuti"))):
        x = 330 + k * 130
        ctext(d, x, 196, v, F(36 if k != 1 else 40), BLUE if k == 1 else INK)
        ctext(d, x, 248, lab, F(24, "m"), GREY)
    d.text((40, 372), "persib", font=F(44), fill=INK)
    d.ellipse((200, 382, 232, 414), fill=BLUE)
    d.text((209, 382), "\u2713", font=F(24), fill=(255, 255, 255))
    d.text((40, 432), "PERSIB Bandung \u2022 Akun resmi klub", font=F(28, "m"), fill=GREY)
    d.rounded_rectangle((40, 490, W - 40, 560), 16, fill=BLUE)
    ctext(d, W / 2, 506, "Ikuti", F(34), (255, 255, 255))
    grid = ["ph_juara", "ph_konvoi", "ph_bobotoh1", "ph_tim", "ph_gol", "ph_konvoi_bus", "ph_tribun", "ph_launch",
            "ph_juara2", "ph_bobotoh2", "ph_squad", "ph_hodak"]
    s = (W - 4) // 3
    for k, g in enumerate(grid):
        t = cover(Image.open(os.path.join(out, g + ".jpg")).convert("RGB"), s, s, .4)
        im.paste(t, ((k % 3) * (s + 2), 600 + (k // 3) * (s + 2)))
    im.save(os.path.join(out, "scr_ig_persib.jpg"), quality=93)


def fans_screen(out):
    """akun media fans (generik, tanpa nama akun nyata) — banyak unggahan bobotoh."""
    W, H = 720, 1560
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    ctext(d, W / 2, 40, "Akun media fans", F(38), INK)
    d.line((0, 112, W, 112), fill=(232, 234, 240), width=2)
    d.ellipse((40, 150, 240, 350), fill=NAVY, outline=GOLD, width=8)
    ctext(d, 140, 214, "FANS", F(46), (255, 255, 255))
    for k, (v, lab) in enumerate((("24 rb", "postingan"), ("JUTAAN", "pengikut"), ("1", "mengikuti"))):
        x = 330 + k * 130
        ctext(d, x, 196, v, F(34), BLUE if k == 1 else INK)
        ctext(d, x, 248, lab, F(24, "m"), GREY)
    d.text((40, 372), "Media fans Persib", font=F(40), fill=INK)
    d.text((40, 428), "Bukan akun resmi klub \u2022 dari Bobotoh", font=F(28, "m"), fill=GREY)
    grid = ["ph_bobotoh2", "ph_tribun", "ph_konvoi", "ph_nobar", "ph_bobotoh1", "ph_juara2", "ph_konvoi_bus", "ph_gol",
            "ph_tim", "ph_juara", "ph_squad", "ph_launch"]
    s = (W - 4) // 3
    for k, g in enumerate(grid):
        t = cover(Image.open(os.path.join(out, g + ".jpg")).convert("RGB"), s, s, .45)
        im.paste(t, ((k % 3) * (s + 2), 520 + (k // 3) * (s + 2)))
    im.save(os.path.join(out, "scr_fans.jpg"), quality=93)


def music_screen(out):
    """pemutar lagu generik: "Kami Biru" — Yannahead (lagu yang dinyanyikan Bobotoh di GBLA)."""
    W, H = 720, 1560
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    ctext(d, W / 2, 60, "Sedang diputar", F(32, "m"), (180, 196, 236))
    d.rounded_rectangle((70, 170, W - 70, 170 + W - 140), 36, fill=BLUE)
    lg = Image.open(os.path.join(out, "lg_persib.png")).convert("RGBA")
    lg.thumbnail((330, 330), Image.LANCZOS)
    im.paste(lg, ((W - lg.width) // 2, 170 + (W - 140 - lg.height) // 2 - 40), lg)
    ctext(d, W / 2, 170 + W - 140 - 110, "KAMI BIRU", F(58), (255, 255, 255))
    d.text((70, 820), "Kami Biru", font=F(62), fill=(255, 255, 255))
    d.text((70, 900), "Yannahead \u2022 musisi Bandung", font=F(34, "m"), fill=(190, 204, 240))
    d.rounded_rectangle((70, 1010, W - 70, 1022), 6, fill=(60, 84, 150))
    d.rounded_rectangle((70, 1010, 70 + int((W - 140) * .62), 1022), 6, fill=GOLD)
    d.ellipse((70 + int((W - 140) * .62) - 16, 1000, 70 + int((W - 140) * .62) + 16, 1032), fill=GOLD)
    d.ellipse((W / 2 - 80, 1140, W / 2 + 80, 1300), fill=(255, 255, 255))
    d.rectangle((W / 2 - 26, 1180, W / 2 - 8, 1260), fill=NAVY)
    d.rectangle((W / 2 + 8, 1180, W / 2 + 26, 1260), fill=NAVY)
    d.polygon([(150, 1220), (210, 1180), (210, 1260)], fill=(190, 204, 240))
    d.polygon([(W - 150, 1220), (W - 210, 1180), (W - 210, 1260)], fill=(190, 204, 240))
    ctext(d, W / 2, 1380, "Dinyanyikan Bobotoh di GBLA", F(30, "m"), (190, 204, 240))
    im.save(os.path.join(out, "scr_music.jpg"), quality=93)


# ------------------------------------------------------------------ peta Indonesia + kota asal Bobotoh
LON0, LON1, LAT0, LAT1 = 94.5, 141.5, -11.5, 6.5
CITIES = [("BANDUNG", 107.61, -6.91), ("JAKARTA", 106.85, -6.21), ("BOGOR", 106.80, -6.60), ("BEKASI", 107.00, -6.24),
          ("TASIKMALAYA", 108.22, -7.33), ("GARUT", 107.90, -7.21), ("CIREBON", 108.55, -6.73),
          ("SUKABUMI", 106.93, -6.92), ("SEMARANG", 110.42, -6.97), ("YOGYAKARTA", 110.37, -7.80),
          ("SURABAYA", 112.75, -7.25), ("DENPASAR", 115.22, -8.65), ("MEDAN", 98.67, 3.59), ("PADANG", 100.35, -0.95),
          ("PALEMBANG", 104.75, -2.98), ("LAMPUNG", 105.26, -5.43), ("PONTIANAK", 109.33, -0.03),
          ("BALIKPAPAN", 116.83, -1.27), ("MAKASSAR", 119.43, -5.15), ("MANADO", 124.84, 1.47),
          ("BATAM", 104.03, 1.13), ("JAYAPURA", 140.72, -2.53), ("KUPANG", 123.60, -10.17), ("AMBON", 128.18, -3.70)]


def idn_map(out, ne):
    W = 2400
    H = int(W * (LAT1 - LAT0) / (LON1 - LON0) * 1.0)
    sc = 2

    def P(lon, lat):
        return ((lon - LON0) / (LON1 - LON0) * W * sc, (LAT1 - lat) / (LAT1 - LAT0) * H * sc)
    im = Image.new("RGB", (W * sc, H * sc), (14, 30, 70))
    d = ImageDraw.Draw(im)
    gj = json.load(open(ne))
    for ft in gj["features"]:
        nm = ft["properties"].get("ADMIN") or ft["properties"].get("NAME")
        g = ft["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        col = (62, 104, 196) if nm == "Indonesia" else (30, 48, 92)
        for poly in polys:
            ring = poly[0]
            if not any(LON0 - 5 < x < LON1 + 5 and LAT0 - 5 < y < LAT1 + 5 for x, y in ring):
                continue
            d.polygon([P(x, y) for x, y in ring], fill=col, outline=(120, 156, 228), width=2 * sc)
    im = im.resize((W, H), Image.LANCZOS)
    json.dump({nm: [(x - LON0) / (LON1 - LON0), (LAT1 - y) / (LAT1 - LAT0)] for nm, x, y in CITIES},
              open(os.path.join(out, "map_idn.json"), "w"))
    im.save(os.path.join(out, "map_idn.jpg"), quality=93)


# ------------------------------------------------------------------ komentar asal kota
def comments(out):
    W, H = 720, 2200
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    ctext(d, W / 2, 34, "Komentar  (12.408)", F(40), INK)
    d.line((0, 110, W, 110), fill=(230, 230, 234), width=2)
    rnd = random.Random(7)
    cs = [("ujang.bdg", "Bandung! nonton langsung di GBLA"), ("rina_biru", "Tasikmalaya, nobar tiap laga"),
          ("asep.maung", "Bekasi, biru di tanah rantau"), ("dede.sby", "Surabaya, tetap Persib!"),
          ("teh.euis", "Garut hadir, wilujeng"), ("galih", "Makassar, nonton dari layar HP"),
          ("kang.ade", "Batam, bobotoh perantau"), ("putri", "Jakarta, tiap minggu ke Bandung"),
          ("bobotoh99", "Medan, salam dari Sumatra"), ("hadi", "Denpasar, biru sampai Bali")]
    cols = [(31, 79, 209), (12, 29, 79), (233, 185, 73), (46, 125, 79), (90, 110, 160), (40, 40, 48)]
    y = 140
    for k, (u, t) in enumerate(cs):
        d.ellipse((34, y, 104, y + 70), fill=cols[k % 6])
        ctext(d, 69, y + 12, u[0].upper(), F(36), (255, 255, 255))
        d.text((124, y), u, font=F(30), fill=INK)
        for j, ln in enumerate(textwrap.wrap(t, 30)[:2]):
            d.text((124, y + 44 + j * 42), ln, font=F(32, "m"), fill=(36, 36, 42))
        d.text((W - 150, y + 4), f"{rnd.randint(80, 4000)} suka", font=F(24, "m"), fill=GREY)
        y += 200
    im.save(os.path.join(out, "scr_comments_ps4.jpg"), quality=92)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--base", required=True)
    ap.add_argument("--og", required=True)
    ap.add_argument("--ne", required=True)
    ap.add_argument("--followers", type=int, default=11102627)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for f in os.listdir(a.base):
        dst = os.path.join(a.out, f)
        if not os.path.exists(dst):
            os.symlink(os.path.realpath(os.path.join(a.base, f)), dst)
    photos(a.out, a.og)
    for nm, spec in NEWS.items():
        news_card(a.out, nm, *spec)
    ig_screen(a.out, a.followers)
    fans_screen(a.out)
    music_screen(a.out)
    idn_map(a.out, a.ne)
    comments(a.out)
    print("ok", len(os.listdir(a.out)))


if __name__ == "__main__":
    main()
