"""Tekstur video MUN "Manchester United: pendapatan rekor, tapi juru kunci saat Natal" (Bedah Bisnis).
Foto berita/tokoh diunduh dari artikel media (og:image) dan logo resmi klub (SVG Wikipedia) TIDAK disimpan di repo —
hanya skrip ini. Disusun jadi: kartu berita bersumber (kanal + tanggal + judul asli), tabel klasemen Premier League
per Natal 2026 (data BBC Sport), kartu laporan keuangan 2025/26 (rilis resmi klub), kartu utang, kartu estimasi
bunga sejak 2005, kartu pelatih 2026.

  python3 render/mun_assets.py OUTDIR --og OG_DIR --crest crest.png --table table_bbc.json
"""
import argparse
import json
import os
import textwrap

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
F8 = os.path.join(FD, "PlusJakartaSans-800.ttf")
F7 = os.path.join(FD, "PlusJakartaSans-700.woff")
INK = (22, 24, 30)
GREY = (104, 108, 120)
RED = (218, 41, 28)
RED2 = (163, 22, 27)
CREAM = (246, 243, 238)
WHITE = (255, 255, 255)
GOLD = (251, 225, 34)
GREEN = (34, 139, 74)
DARK = (24, 26, 32)


def F(sz, kind="b"):
    try:
        return ImageFont.truetype({"b": F8, "m": F7}[kind], sz)
    except OSError:
        return ImageFont.truetype(F8, sz)


def ctext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


def rtext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f), y), s, font=f, fill=fill)


def cover(im, w, h, fy=.4, fx=.5):
    sc = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    x0 = int((im.width - w) * fx)
    y0 = int((im.height - h) * fy)
    return im.crop((x0, y0, x0 + w, y0 + h))


def rounded(im, r):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(im, (0, 0), m)
    return out


# ------------------------------------------------------------------ foto (og:image; bagian logo kanal dipotong)
PHOTOS = {  # nama: (file og, potong l,t,r,b fraksi)
    "ph_poch": ("tl_poch", (0, 0, 1, 1)),
    "ph_poch2": ("ffg_poch", (0, 0, 1, 1)),
    "ph_poch3": ("aj_poch", (0, 0, 1, 1)),
    "ph_amorim": ("cbs_amorim", (0, 0, 1, 1)),
    "ph_amorim2": ("aj_amorim", (0, 0, 1, 1)),
    "ph_carrick": ("aol_carrick", (.12, 0, 1, 1)),
    "ph_bruno": ("aj_bottom", (0, 0, 1, 1)),
    "ph_bruno2": ("okz_natal", (0, 0, 1, 1)),
    "ph_team": ("lip_kutukan", (0, 0, 1, 1)),
    "ph_squad": ("cnn_nadir", (0, .06, 1, 1)),
    "ph_squad2": ("cnn_alasan", (0, .08, 1, 1)),
    "ph_stadium": ("ff_debt", (0, 0, 1, 1)),
    "ph_glazer": ("iwf_debt", (0, 0, 1, 1)),
    "ph_inside": ("aj_loss", (0, 0, 1, 1)),
    "ph_mount": ("nbc_escape", (0, 0, 1, 1)),
    "ph_sad": ("inews_1930", (0, 0, 1, 1)),
    "ph_flag": ("yahoo_fin", (0, 0, 1, 1)),
}


def photos(out, og):
    for nm, (src, (l, t, r, b)) in PHOTOS.items():
        im = Image.open(os.path.join(og, src + ".jpg")).convert("RGB")
        w, h = im.size
        im = im.crop((int(l * w), int(t * h), int(r * w), int(b * h)))
        if im.width < 1100:
            k = 1100 / im.width
            im = im.resize((1100, round(im.height * k)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.4, 50, 2))
        im.save(os.path.join(out, nm + ".jpg"), quality=93)


# ------------------------------------------------------------------ kartu berita bersumber (judul asli artikel)
NEWS = {  # nama: (foto, kanal, tanggal, judul, fokus-y)
    "nw_cnn": ("ph_squad", "CNN Indonesia", "23 Des 2026", "MU di Titik Nadir, Rayakan Natal di Jurang Degradasi", .3),
    "nw_okz": ("ph_bruno2", "Okezone", "21 Des 2026",
               "Manchester United Jadi Juru Kunci saat Natal, Pertama Kali dalam 90 Tahun!", .25),
    "nw_lip": ("ph_team", "Liputan6", "Des 2026", "'Kutukan' Degradasi yang Menghantui Manchester United", .35),
    "nw_inews": ("ph_sad", "iNews", "Des 2026", "MU Terancam Ukir Rekor Terburuk Sejak 1930, Pochettino Dibayangi Sejarah Kelam", .3),
    "nw_ajb": ("ph_bruno", "Al Jazeera", "21 Dec 2026", "Arsenal leave Man United bottom of the table for Christmas", .3),
    "nw_nbc": ("ph_mount", "NBC Sports", "Dec 2026",
               "Bottom at Christmas, but did Manchester United show they are capable of a great escape?", .3),
    "nw_ajl": ("ph_inside", "Al Jazeera", "23 Sep 2026",
               "Manchester United losses jump nearly a third despite record revenue", .45),
    "nw_yahoo": ("ph_flag", "Yahoo Sports", "2026",
                 "Manchester United release financial results with revenue and debt both on the rise", .45),
    "nw_iwf": ("ph_glazer", "Inside World Football", "28 Sep 2026", "Man Utd pile on more debt", .55),
    "nw_ffd": ("ph_stadium", "The Football Faithful", "Sep 2026", "Manchester United debt remains above £1bn despite record revenue", .4),
    "nw_aja": ("ph_amorim2", "Al Jazeera", "5 Jan 2026", "Amorim sacked by Man United; Fletcher named as interim manager", .3),
    "nw_br": ("ph_carrick", "Bleacher Report", "Nov 2026", "Manchester United fires Michael Carrick as manager", .3),
    "nw_ajp": ("ph_poch3", "Al Jazeera", "22 Nov 2026", "Liverpool 4-0 Manchester United: five key takeaways for Pochettino", .25),
    "nw_tl": ("ph_poch", "TimesLIVE", "23 Nov 2026",
              "Pochettino backs Man United players after Liverpool thrashing, rejects relegation talk", .3),
}


def news_card(out, nm, ph, src, date, title, fy):
    W, H, PH = 1200, 1000, 620
    im = Image.new("RGB", (W, H), CREAM)
    im.paste(cover(Image.open(os.path.join(out, ph + ".jpg")).convert("RGB"), W, PH, fy), (0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((0, PH, W, PH + 12), fill=RED)
    d.text((56, PH + 44), src.upper(), font=F(34), fill=RED)
    tw = d.textlength(src.upper(), font=F(34))
    d.text((56 + tw + 24, PH + 46), "\u2022  " + date, font=F(30, "m"), fill=GREY)
    lines = textwrap.wrap(title, 40)[:3]
    fs = 52 if len(lines) <= 2 else 46
    for j, ln in enumerate(lines):
        d.text((56, PH + 108 + j * (fs + 12)), ln, font=F(fs), fill=INK)
    im.save(os.path.join(out, nm + ".jpg"), quality=93)


# ------------------------------------------------------------------ logo resmi
def crest(out, src):
    lg = Image.open(src).convert("RGBA")
    lg.save(os.path.join(out, "lg_mu.png"))
    W = 900
    card = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle((0, 0, W - 1, W - 1), 120, fill=(255, 255, 255, 255))
    c = lg.copy()
    c.thumbnail((700, 700), Image.LANCZOS)
    card.alpha_composite(c, ((W - c.width) // 2, (W - c.height) // 2))
    card.save(os.path.join(out, "lg_mu_card.png"))


# ------------------------------------------------------------------ klasemen (data BBC Sport, per 25 Des 2026)
SHORT = {"Brighton & Hove Albion": "Brighton", "Tottenham Hotspur": "Tottenham", "Nottingham Forest": "Nottm Forest",
         "Newcastle United": "Newcastle", "Manchester City": "Man City", "Manchester United": "Man United"}


def table_card(out, rows, crest_png, nm="tbl_full", only=None):
    rows = [r for r in rows if only is None or int(r[0].split()[0]) in only]
    W = 1080
    RH = 62
    top = 250
    H = top + RH * len(rows) + 150
    im = Image.new("RGB", (W, H), (250, 250, 252))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 210), fill=DARK)
    d.text((60, 42), "KLASEMEN PREMIER LEAGUE", font=F(56), fill=WHITE)
    d.text((60, 124), "Musim 2026/27  \u2022  per 25 Desember 2026  \u2022  16 laga", font=F(32, "m"), fill=(190, 196, 210))
    cols = [("Main", 640), ("M", 720), ("S", 790), ("K", 860), ("Poin", 980)]
    for (lab, x) in cols:
        ctext(d, x, top - 46, lab, F(28), GREY)
    d.text((60, top - 46), "#", font=F(28), fill=GREY)
    d.text((150, top - 46), "Klub", font=F(28), fill=GREY)
    lg = Image.open(crest_png).convert("RGBA")
    lg.thumbnail((50, 50), Image.LANCZOS)
    for i, r in enumerate(rows):
        pos = int(r[0].split()[0])
        team = r[0].split(" ", 1)[1]
        y = top + i * RH
        mu = team == "Manchester United"
        if mu:
            d.rectangle((0, y, W, y + RH), fill=RED)
        elif i % 2:
            d.rectangle((0, y, W, y + RH), fill=(240, 241, 245))
        if pos == 18 and not mu:
            d.line((0, y, W, y), fill=RED, width=5)
        col = WHITE if mu else INK
        d.text((60, y + 12), str(pos), font=F(32), fill=col)
        x_name = 150
        if mu:
            im.paste(lg, (150, y + 6), lg)
            x_name = 212
        d.text((x_name, y + 12), SHORT.get(team, team), font=F(32), fill=col)
        for (lab, x), v in zip(cols, (r[1], r[2], r[3], r[4], r[8])):
            ctext(d, x, y + 12, v, F(32 if lab == "Poin" else 30), col)
    y = top + len(rows) * RH + 30
    d.rectangle((60, y + 8, 84, y + 32), fill=RED)
    d.text((100, y), "zona degradasi (peringkat 18\u201320)", font=F(28, "m"), fill=GREY)
    d.text((60, y + 50), "Sumber: BBC Sport", font=F(26, "m"), fill=GREY)
    im.save(os.path.join(out, nm + ".png"))


# ------------------------------------------------------------------ kartu keuangan
def fin_card(out, nm, title, sub, items, total=None, note=None):
    """items: [(label, nilai, warna, lebar_bar 0..1 atau None)]"""
    W = 1080
    H = 300 + 150 * len(items) + (170 if total else 0) + (90 if note else 0)
    im = Image.new("RGB", (W, H), (250, 250, 252))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 220), fill=DARK)
    d.text((60, 46), title, font=F(54), fill=WHITE)
    d.text((60, 130), sub, font=F(32, "m"), fill=(190, 196, 210))
    y = 270
    for (lab, val, col, bar) in items:
        d.text((60, y), lab, font=F(34, "m"), fill=GREY)
        rtext(d, W - 60, y - 4, val, F(46), col)
        if bar is not None:
            d.rounded_rectangle((60, y + 66, W - 60, y + 96), 15, fill=(228, 230, 236))
            d.rounded_rectangle((60, y + 66, 60 + int((W - 120) * max(.02, bar)), y + 96), 15, fill=col)
        y += 150
    if total:
        d.rectangle((60, y, W - 60, y + 4), fill=INK)
        d.text((60, y + 34), total[0], font=F(40), fill=INK)
        rtext(d, W - 60, y + 22, total[1], F(60), total[2])
        y += 170
    if note:
        d.text((60, y), note, font=F(26, "m"), fill=GREY)
    im.save(os.path.join(out, nm + ".png"))


def coach_card(out, nm, ph, name, role, period, fy=.25, crest_png=None):
    W, H, PH = 760, 1000, 720
    im = Image.new("RGB", (W, H), CREAM)
    if ph:
        im.paste(cover(Image.open(os.path.join(out, ph + ".jpg")).convert("RGB"), W, PH, fy), (0, 0))
    else:
        d0 = ImageDraw.Draw(im)
        d0.rectangle((0, 0, W, PH), fill=DARK)
        lg = Image.open(crest_png).convert("RGBA")
        lg.thumbnail((380, 380), Image.LANCZOS)
        im.paste(lg, ((W - lg.width) // 2, (PH - lg.height) // 2), lg)
    d = ImageDraw.Draw(im)
    d.rectangle((0, PH, W, PH + 12), fill=RED)
    d.text((44, PH + 40), name, font=F(50), fill=INK)
    d.text((44, PH + 112), role, font=F(32, "m"), fill=RED)
    d.text((44, PH + 166), period, font=F(32, "m"), fill=GREY)
    rounded(im, 36).save(os.path.join(out, nm + ".png"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--og", required=True)
    ap.add_argument("--crest", required=True)
    ap.add_argument("--table", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    photos(a.out, a.og)
    for nm, (ph, src, date, title, fy) in NEWS.items():
        news_card(a.out, nm, ph, src, date, title, fy)
    crest(a.out, a.crest)
    rows = json.load(open(a.table))
    table_card(a.out, rows, a.crest)
    table_card(a.out, rows, a.crest, "tbl_bottom", only=set(range(14, 21)))
    fin_card(a.out, "fin_pl", "LAPORAN KEUANGAN MU", "Tahun buku 2025/26 (s.d. 30 Juni 2026)",
             [("Pendapatan (rekor klub)", "\u00a3677,6 jt", GREEN, 1.0),
              ("Laba operasional", "+\u00a322,6 jt", GREEN, 22.6 / 677.6 * 4),
              ("Biaya keuangan bersih", "\u2212\u00a369,6 jt", RED, 69.6 / 677.6 * 4)],
             ("Rugi bersih", "\u2212\u00a343,0 jt", RED), "Sumber: rilis keuangan resmi Manchester United plc")
    fin_card(a.out, "fin_debt", "TOTAL UTANG MU", "Termasuk cicilan transfer pemain (per Sep 2026)",
             [("Utang lama warisan 2005", "\u00a3578 jt", RED, 578 / 1153),
              ("Kredit bergulir (RCF)", "\u00a3200 jt", RED2, 200 / 1153),
              ("Cicilan transfer pemain", "\u00a3375 jt", (200, 90, 40), 375 / 1153)],
             ("Total (\u00b1Rp27 T)", "\u00a31,15 M", RED), "Sumber: laporan tahunan klub via Inside World Football")
    fin_card(a.out, "fin_int", "BUNGA SEJAK 2005", "Klub dibeli 2005 dengan uang pinjaman (leveraged buyout)",
             [("Estimasi Swiss Ramble", "\u00a3743 jt", RED2, 743 / 1000 * .9),
              ("Estimasi Kieran Maguire", "> \u00a31 M", RED, .92)],
             ("Kira-kira", "\u00b1Rp20 T", RED), "Estimasi analis keuangan sepak bola, beda metode & periode")
    coach_card(a.out, "co_amorim", "ph_amorim", "Ruben Amorim", "Pelatih kepala", "Nov 2024 \u2013 5 Jan 2026", .22)
    coach_card(a.out, "co_fletcher", None, "Darren Fletcher", "Pelatih interim", "Jan 2026", crest_png=a.crest)
    coach_card(a.out, "co_carrick", "ph_carrick", "Michael Carrick", "Interim, lalu pelatih tetap", "Jan \u2013 12 Nov 2026", .2)
    coach_card(a.out, "co_poch", "ph_poch2", "M. Pochettino", "Pelatih kepala", "sejak 13 Nov 2026", .2)
    print("ok")


if __name__ == "__main__":
    main()
