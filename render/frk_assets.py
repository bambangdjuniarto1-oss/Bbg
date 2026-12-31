"""Tekstur video "Freekitiw" (frk). Foto Sule/Ozy/meme diunduh dari artikel media & TIDAK disimpan di repo, hanya skrip ini.
   python3 render/frk_assets.py OUTDIR --og OG_DIR        (OUTDIR berisi potongan c_*.png hasil pemisah latar)"""
import argparse, os, textwrap
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts"); F8 = os.path.join(FD, "PlusJakartaSans-800.ttf"); F7 = os.path.join(FD, "PlusJakartaSans-700.woff")
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--og", required=True); ap.add_argument("--only", default=""); A = ap.parse_args(); O = A.out
MAROON, PINK, YEL, INK, WHITE = (122, 16, 44), (240, 40, 130), (255, 205, 40), (24, 22, 28), (255, 255, 255)
F = lambda s, k="b": ImageFont.truetype(F8 if k == "b" else F7, s)
og = lambda n: Image.open(f"{A.og}/{n}.img").convert("RGB")
cut = lambda n: Image.open(f"{O}/{n}.png").convert("RGBA")
def cover(im, w, h, fx=.5, fy=.4): return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(fx, fy))
def ct(d, x, y, s, f, c, stroke=0, sc=INK, anchor="ma"): d.text((x, y), s, font=f, fill=c, anchor=anchor, stroke_width=stroke, stroke_fill=sc)
def fit(d, s, w, sz, k="b"):
    while d.textlength(s, font=F(sz, k)) > w: sz -= 2
    return F(sz, k)
def rr(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255); o = im.convert("RGBA"); o.putalpha(m); return o
def sticker(c, w=14):
    """garis tepi putih ala stiker WhatsApp"""
    p = w * 2; b = Image.new("RGBA", (c.width + 2 * p, c.height + 2 * p)); b.paste(c, (p, p), c); a = b.getchannel("A").point(lambda v: 255 * (v > 90)); a = a.filter(ImageFilter.GaussianBlur(w)).point(lambda v: min(255, max(0, (v - 12) * 14)))
    o = Image.new("RGBA", b.size, (255, 255, 255, 0)); o.paste(Image.new("RGBA", b.size, WHITE + (255,)), (0, 0), a); o.alpha_composite(b); return o
def rays(w, h, c1, c2, cx=.5, cy=.6, n=22):
    import math
    im = Image.new("RGB", (w, h), c1); d = ImageDraw.Draw(im); R = w + h
    for i in range(n): a, b = i * math.tau / n, (i + .5) * math.tau / n; d.polygon([(w * cx, h * cy), (w * cx + R * math.cos(a), h * cy + R * math.sin(a)), (w * cx + R * math.cos(b), h * cy + R * math.sin(b))], fill=c2)
    return im
def paste(im, c, x, y, h=None, w=None, rot=0):
    s = h / c.height if h else w / c.width; c = c.resize((round(c.width * s), round(c.height * s)), Image.LANCZOS)
    if rot: c = c.rotate(rot, Image.BICUBIC, expand=True)
    im.paste(c, (round(x - c.width / 2), round(y - c.height)), c)
def save(im, n): im.save(f"{O}/{n}.png"); print(n, im.size)
def want(n): return not A.only or n in A.only.split(",")

# ---------------------------------------------------------------- baliho & spanduk (merek UMKM fiktif)
BB = {"bb_seblak": ("SEBLAK TEH NENENG", "BELI 2", "FREEKITIW", "ES TEH MANIS", (190, 16, 38), (214, 34, 52), YEL, "c_scarf", 1), "bb_laundry": ("LAUNDRY WANGI JAYA", "CUCI 5 KG", "FREEKITIW", "SETRIKA", (8, 92, 170), (20, 116, 196), YEL, "c_meme", 0),
      "bb_ongkir": ("TOKO BAJU MAK IDA", "DISKON AKHIR TAHUN", "FREEKITIW", "ONGKIR SE-JABODETABEK", (232, 30, 118), (246, 62, 140), WHITE, "c_scarf", 1), "bb_kopi": ("KOPI KANG UJANG", "NGOPI DI TEMPAT", "FREEKITIW", "WIFI SEPUASNYA", (60, 34, 20), (78, 46, 28), YEL, "c_meme", 0)}
def billboard(n, W=1600, H=900):
    br, a, b, c, c1, c2, hl, ph, side = BB[n]; im = rays(W, H, c1, c2, .74, .6); d = ImageDraw.Draw(im); x = 545
    st = sticker(cut(ph), 12); paste(im, st, 1220, H + 30, h=H * (1.0 if ph == "c_scarf" else .98)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((50, 44, 1000, 150), 26, fill=INK); ct(d, 525, 97, br, fit(d, br, 880, 66), WHITE, anchor="mm")
    ct(d, x, 200, a, fit(d, a, 860, 128), WHITE, 6); f = fit(d, b, 930, 220); t = Image.new("RGBA", (1100, 330)); td = ImageDraw.Draw(t); td.text((550, 165), b, font=f, fill=hl, anchor="mm", stroke_width=14, stroke_fill=INK); t = t.rotate(4, Image.BICUBIC); im.paste(t, (0, 330), t)
    d = ImageDraw.Draw(im); ct(d, x, 680, c, fit(d, c, 880, 118), WHITE, 6); return im
SP = {"sp_seblak": ("SEBLAK", "Freekitiw Es Teh", (196, 20, 40)), "sp_bakso": ("BAKSO URAT", "Beli 3 Freekitiw 1", (232, 120, 16)), "sp_kopi": ("KOPI SUSU", "Freekitiw Ongkir", (70, 40, 24)), "sp_jus": ("JUS BUAH", "Freekitiw Topping", (30, 140, 70)), "sp_batagor": ("BATAGOR", "Freekitiw Kuah", (18, 96, 176)), "sp_dimsum": ("DIMSUM", "Freekitiw Saus", (214, 28, 110))}
def spanduk(n, W=1400, H=420):
    a, b, c = SP[n]; im = rays(W, H, c, tuple(min(255, int(x * 1.14) + 8) for x in c), .8, .7); paste(im, sticker(cut("c_meme" if n in ("sp_bakso", "sp_jus", "sp_dimsum") else "c_scarf"), 10), 1165, H + 60, h=H * 1.1); d = ImageDraw.Draw(im)
    ct(d, 480, 40, a, fit(d, a, 860, 170), WHITE, 8); ct(d, 480, 262, b, fit(d, b, 860, 100), YEL, 7); return im

# ---------------------------------------------------------------- layar ponsel
def phone_wa(W=900, H=1950):
    im = Image.new("RGB", (W, H), (236, 229, 221)); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 210), fill=(0, 128, 105)); d.ellipse((40, 80, 140, 180), fill=(200, 220, 210)); ct(d, 90, 92, "W", F(62), (0, 128, 105)); d.text((170, 84), "Grup Warga RT 05", font=F(50), fill=WHITE); d.text((170, 146), "Pak RT, Bu Tejo, Ujang, +58", font=F(30, "m"), fill=(200, 232, 224))
    def bub(x, y, w, h, me, s=None, who=None):
        d.rounded_rectangle((x, y, x + w, y + h), 28, fill=(217, 253, 211) if me else WHITE)
        if who: d.text((x + 28, y + 16), who, font=F(32), fill=(200, 60, 120))
        if s: d.text((x + 28, y + (58 if who else 24)), s, font=F(40, "m"), fill=INK)
    bub(30, 250, 560, 120, 0, "Arisan jadi gratis kan?", "Bu Tejo"); paste(im, sticker(cut("c_scarf"), 12), 610, 880, h=470); ct(d, 610, 800, "FREEKITIW", F(72), YEL, 10); bub(30, 930, 620, 120, 0, "Ongkirnya sekalian dong", "Ujang")
    paste(im, sticker(cut("c_meme"), 12), 270, 1540, h=470, rot=5); d = ImageDraw.Draw(im); ct(d, 270, 1480, "GASKEUN", F(72), WHITE, 10, MAROON); bub(330, 1580, 540, 92, 1, "wkwkwk stikernya ini lagi"); d.rounded_rectangle((30, 1790, 740, 1890), 50, fill=WHITE); d.text((80, 1812), "Ketik pesan", font=F(42, "m"), fill=(140, 140, 140)); d.ellipse((770, 1790, 870, 1890), fill=(0, 168, 132)); d.polygon([(803, 1815), (803, 1865), (848, 1840)], fill=WHITE); return im
def phone_shop(W=900, H=1950):
    im = Image.new("RGB", (W, H), (246, 244, 244)); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 190), fill=PINK); d.rounded_rectangle((40, 80, 860, 160), 18, fill=WHITE); d.text((70, 94), "Cari: baju freekitiw ongkir", font=F(38, "m"), fill=(120, 120, 130)); b = billboard("bb_ongkir").resize((860, 484)); im.paste(b, (20, 215))
    for i, (n, h, t) in enumerate((("sp_seblak", "Rp15.000", "Seblak Teh Neneng"), ("sp_dimsum", "Rp20.000", "Dimsum Mentai"), ("sp_kopi", "Rp12.000", "Kopi Susu Kang Ujang"), ("sp_jus", "Rp10.000", "Jus Mangga Segar"))):
        x, y = 20 + (i % 2) * 440, 730 + (i // 2) * 600; d.rounded_rectangle((x, y, x + 420, y + 570), 22, fill=WHITE); im.paste(cover(spanduk(n), 420, 330, .95, .5), (x, y)); d.text((x + 20, y + 350), t, font=fit(d, t, 380, 36, "m"), fill=INK); d.text((x + 20, y + 405), h, font=F(50), fill=PINK); d.rounded_rectangle((x + 20, y + 485, x + 330, y + 545), 10, fill=(0, 160, 120)); d.text((x + 34, y + 492), "Freekitiw Ongkir", font=F(34), fill=WHITE)
    return im
def threads(W=1100, H=1500):
    im = Image.new("RGB", (W, H), (16, 16, 18)); d = ImageDraw.Draw(im); d.ellipse((50, 60, 170, 180), fill=PINK); ct(d, 110, 76, "F", F(76), WHITE); d.text((200, 64), "warganet", font=F(50), fill=WHITE); d.text((200, 124), "10 Desember 2026  ·  Threads", font=F(36, "m"), fill=(150, 150, 158)); d.text((50, 220), "Beli satu, FREEKITIW satu", font=F(62), fill=WHITE); p = rr(cover(og("p2"), 1000, 760), 34); im.paste(p, (50, 330), p)
    d.line((110, 1120, 110, 1190), fill=(70, 70, 76), width=5); d.line((50, 1200, 1050, 1200), fill=(50, 50, 56), width=3); s = rr(cover(og("p1"), 110, 110, .48, .1), 55); im.paste(s, (50, 1235), s); d.text((190, 1230), "Sule", font=F(48), fill=WHITE); d.text((310, 1238), "membalas", font=F(36, "m"), fill=(150, 150, 158)); d.text((190, 1296), "“boleh nih free freekitiwww”", font=F(50), fill=YEL); d.text((190, 1380), "ilustrasi ulang unggahan, sumber: Journal Arta", font=F(28, "m"), fill=(120, 120, 128)); return im

# ---------------------------------------------------------------- kartu foto / berita / kutipan / hukum
def news(kanal, tgl, judul, ph, fx=.5, fy=.3, W=1200, H=1180):
    im = Image.new("RGB", (W, H), WHITE); im.paste(cover(ph, W, 640, fx, fy), (0, 0)); d = ImageDraw.Draw(im); d.rectangle((0, 640, W, 652), fill=PINK); d.text((60, 690), kanal, font=F(46), fill=MAROON); d.text((W - 60, 694), tgl, font=F(38, "m"), fill=(120, 120, 128), anchor="ra"); y = 768
    sz = 64
    while len(textwrap.wrap(judul, int(1080 / (sz * .54)))) * sz * 1.22 > 370: sz -= 2
    for l in textwrap.wrap(judul, int(1080 / (sz * .54))): d.text((60, y), l, font=F(sz), fill=INK); y += int(sz * 1.22)
    return rr(im, 40)
def photo(ph, cap, W=1200, H=1000, fx=.5, fy=.3):
    im = Image.new("RGB", (W, H), (250, 248, 244)); im.paste(cover(ph, W - 80, H - 190, fx, fy), (40, 40)); d = ImageDraw.Draw(im); ct(d, W / 2, H - 118, cap, fit(d, cap, W - 120, 62), INK); return im
def quote(txt, who, src, ph, fx, fy, c=MAROON, W=1200, H=1100):
    im = rays(W, H, c, tuple(min(255, int(x * 1.18) + 6) for x in c), .5, .2); d = ImageDraw.Draw(im); a = rr(cover(ph, 330, 330, fx, fy), 165); d.ellipse((W / 2 - 180, 50, W / 2 + 180, 410), fill=YEL); im.paste(a, (W // 2 - 165, 65), a); sz = 84; L = textwrap.wrap(txt, 25); y = 460
    while max(d.textlength(l, font=F(sz)) for l in L) > 1080 or len(L) * sz * 1.25 > 430: sz -= 2
    for l in L: ct(d, W / 2, y, l, F(sz), WHITE); y += int(sz * 1.25)
    ct(d, W / 2, 940, who, F(56), YEL); ct(d, W / 2, 1016, src, F(34, "m"), (235, 215, 220)); return rr(im, 48)
def uu(W=1200, H=1560):
    im = Image.new("RGB", (W, H), (250, 246, 236)); d = ImageDraw.Draw(im); d.rectangle((30, 30, W - 30, H - 30), outline=(150, 120, 60), width=6); ct(d, W / 2, 80, "UNDANG-UNDANG REPUBLIK INDONESIA", F(46), INK); ct(d, W / 2, 145, "NOMOR 28 TAHUN 2014", F(46), INK); ct(d, W / 2, 210, "TENTANG HAK CIPTA", F(66), MAROON); d.line((120, 310, W - 120, 310), fill=(150, 120, 60), width=5); ct(d, W / 2, 340, "Pasal 12", F(76), INK); y = 470
    T = "(1) Setiap Orang dilarang melakukan Penggunaan Secara Komersial, Penggandaan, Pengumuman, Pendistribusian, dan/atau Komunikasi atas Potret yang dibuatnya guna kepentingan reklame atau periklanan secara komersial |tanpa persetujuan tertulis| dari orang yang dipotret atau ahli warisnya."
    x = 90; hot = False; f = F(53, "m"); fb = F(53)
    for seg in T.split("|"):
        for w in seg.split():
            g = fb if hot else f; L = d.textlength(w + " ", font=g)
            if x + L > W - 80: x = 90; y += 84
            if hot: d.rectangle((x - 6, y - 4, x + L - 4, y + 70), fill=(255, 224, 70))
            d.text((x, y), w, font=g, fill=INK); x += L
        hot = not hot
    return im
def kontrak(W=1200, H=1560):
    im = Image.new("RGB", (W, H), (252, 252, 250)); d = ImageDraw.Draw(im); ct(d, W / 2, 90, "SURAT PERSETUJUAN", F(84), INK); ct(d, W / 2, 195, "Penggunaan potret untuk iklan komersial", F(48, "m"), (90, 90, 96)); d.line((100, 290, 1100, 290), fill=INK, width=5); y = 350
    for a, b in (("Yang dipotret", "............................"), ("Pihak pengiklan", "............................"), ("Media & durasi", "............................"), ("Nilai kerja sama", "Rp .........................")): d.text((110, y), a, font=F(46), fill=INK); d.text((560, y), b, font=F(46, "m"), fill=(110, 110, 116)); y += 100
    for i in range(6): d.rounded_rectangle((110, y + 30 + i * 52, 1090 - (i % 3) * 120, y + 46 + i * 52), 8, fill=(214, 214, 218))
    d.rounded_rectangle((110, 1190, 520, 1400), 16, outline=(150, 150, 156), width=4); d.text((130, 1420), "Tanda tangan", font=F(40, "m"), fill=(110, 110, 116)); d.rounded_rectangle((680, 1190, 1090, 1400), 16, outline=(150, 150, 156), width=4); d.text((700, 1420), "Pengiklan", font=F(40, "m"), fill=(110, 110, 116)); return im
def logo(W=900):
    im = Image.new("RGBA", (W, W)); d = ImageDraw.Draw(im); d.ellipse((0, 0, W, W), fill=MAROON); d.ellipse((26, 26, W - 26, W - 26), fill=YEL); d.ellipse((46, 46, W - 46, W - 46), fill=(255, 238, 214)); m = Image.new("L", (W, W)); ImageDraw.Draw(m).ellipse((46, 46, W - 46, W - 46), fill=255); t = im.copy(); paste(t, cut("c_meme"), W / 2 + 40, 800, h=740); im = Image.composite(t, im, m); d = ImageDraw.Draw(im); d.rounded_rectangle((20, 640, W - 20, 830), 40, fill=MAROON); ct(d, W / 2, 735, "WARUNG FREEKITIW", fit(d, "WARUNG FREEKITIW", 800, 100), WHITE, anchor="mm"); return im
def sulebg(n, W, H, a, b=None):
    im = rays(W, H, (120, 10, 60), (150, 20, 80)); d = ImageDraw.Draw(im); ct(d, W / 2, H * (.30 if b else .5), a, fit(d, a, W * .88, 260), YEL, 12, anchor="mm")
    if b: ct(d, W / 2, H * .70, b, fit(d, b, W * .8, 170), WHITE, 8, anchor="mm")
    return im
def edit_ui(W=1500, H=1000):
    im = Image.new("RGB", (W, H), (30, 30, 36)); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 90), fill=(46, 46, 54)); d.text((40, 20), "edit_meme_final_FIX.png", font=F(42, "m"), fill=WHITE); [d.ellipse((W - 150 + i * 46, 30, W - 120 + i * 46, 60), fill=c) for i, c in enumerate(((250, 190, 60), (90, 200, 90), (240, 80, 80)))]
    a, b = rr(cover(og("p12"), 660, 560), 20), rr(cover(og("p2"), 660, 560, .2, .4), 20); im.paste(a, (50, 170), a); im.paste(b, (790, 170), b); d.text((50, 112), "FOTO WAJAH", font=F(42), fill=(170, 170, 180)); d.text((790, 112), "HASIL EDIT", font=F(42), fill=YEL); d.polygon([(728, 420), (728, 480), (776, 450)], fill=YEL); d.rounded_rectangle((50, 780, 1450, 930), 30, fill=(56, 56, 66)); d.text((90, 822), "taruh orang ini di kantor, gaya selfie", font=F(50, "m"), fill=WHITE); d.rounded_rectangle((1190, 805, 1425, 905), 24, fill=PINK); ct(d, 1307, 855, "BUAT", F(50), WHITE, anchor="mm"); return im
def label(s, W, H, bg, fg, sz=200): im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im); ct(d, W / 2, H / 2, s, fit(d, s, W * .88, sz), fg, anchor="mm"); return im

J = {n: (lambda n=n: billboard(n)) for n in BB}; J.update({n: (lambda n=n: spanduk(n)) for n in SP}); ozy = lambda: og("p3").crop((0, 0, 598, 675)); slz = lambda: og("p3").crop((604, 0, 1200, 675))
J.update(ph_wa=phone_wa, ph_shop=phone_shop, threads=threads, logo=logo, uu=uu, kontrak=kontrak, edit_ui=edit_ui, st_scarf=lambda: sticker(cut("c_scarf"), 14), st_face=lambda: sticker(cut("c_face"), 14), st_real=lambda: sticker(cut("c_real"), 14), st_meme=lambda: sticker(cut("c_meme"), 14),
  meme=lambda: og("p2"), crowd=lambda: og("p14").crop((98, 0, 1102, 675)), asli=lambda: photo(og("p12"), "Karakter di Ini Talkshow (2019)"), pot_sule=lambda: photo(og("p1"), "Sule", 1000, 1000, .47, .2), pot_ozy=lambda: photo(ozy(), "Ozy Syahputra", 900, 1100), pot_sulezy=lambda: photo(slz(), "Sule meniru gaya Ozy", 900, 1100), tv_ozy=lambda: cover(ozy(), 900, 900),
  nw_duit=lambda: news("Solo Balapan", "Des 2026", "Mukanya Jadi Efek di Aplikasi dan Logo Bisnis, Sule Ngaku Nggak Dapat Duit Sepeser Pun", og("p1"), .47, .1), nw_ozy=lambda: news("Solo Balapan", "29 Des 2026", "Cerita Ozy Syahputra Ucap Terima Kasih ke Sule Usai Orderan Naik Berkat Meme Viral di Medsos", og("p3")),
  q_gratis=lambda: quote("“Silakan pakai foto saya”", "Sule, untuk pelaku UMKM", "dikutip dari detikHot, 23/12/2026", og("p1"), .47, .1), q_besar=lambda: quote("“Kalau perusahaan-perusahaan besar, masa iya enggak mikir”", "Sule", "dikutip dari detikHot, 23/12/2026", og("p1"), .47, .1, (18, 44, 96)), q_ozy=lambda: quote("“Gue orderannya tambah banyak”", "Ozy Syahputra", "FYP Trans7, 28/12/2026", ozy(), .5, .1, (88, 24, 120)),
  bg_talk=lambda: sulebg("t", 2400, 900, "TALKSHOW MALAM", "2019"), bg_gratis=lambda: label("GRATIS UNTUK UMKM", 1600, 360, (24, 150, 74), WHITE), bg_izin=lambda: label("WAJIB IZIN TERTULIS", 1600, 360, (200, 24, 40), WHITE), bg_corp=lambda: label("PT BRAND BESAR Tbk", 1800, 300, (12, 24, 52), (240, 230, 200)))
for n, f in J.items():
    if want(n): save(f(), n)
