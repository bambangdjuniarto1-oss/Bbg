"""Tekstur video "Gaji bupati vs ongkos jadi bupati" (BPT). Semua dibuat sendiri dengan PIL:
baliho calon GENERIK (sosok ikon datar tanpa wajah, nomor urut, slogan umum — bukan calon/partai nyata), papan proyek
APBD, slip penghasilan bupati (angka sesuai PP 59/2000 + Keppres 68/2001), surat izin & SPK proyek (ilustrasi),
hitungan balik modal usaha (contoh angka), layar HP kolom komentar. Tracker & lencana TEMPLATE disalin dari tekstur
KCF (milik kreator).

  python3 render/bpt_assets.py OUTDIR [KCF_TEX_DIR]
"""
import os
import random
import shutil
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
KCF = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(OUT.rstrip("/")), "..", "kcf", "tex")
os.makedirs(OUT, exist_ok=True)
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
F8 = os.path.join(FD, "PlusJakartaSans-800.ttf")
F7 = os.path.join(FD, "PlusJakartaSans-700.woff")
INK = (24, 22, 20)
CREAM = (250, 244, 230)
GOLD = (214, 166, 58)
RED = (204, 40, 44)
GREEN = (26, 132, 80)
GREY = (110, 114, 124)
NAVY = (24, 38, 78)


def F(sz, kind="b"):
    try:
        return ImageFont.truetype({"b": F8, "m": F7}[kind], sz)
    except OSError:
        return ImageFont.truetype(F8, sz)


def ctext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)


def rtext(d, x, y, s, f, fill):
    d.text((x - d.textlength(s, font=f), y), s, font=f, fill=fill)


def save(im, name):
    p = os.path.join(OUT, name)
    if name.endswith(".jpg"):
        im.convert("RGB").save(p, quality=92)
    else:
        im.save(p)


def figure(d, cx, cy, s, body, skin=(232, 196, 160), cap=(20, 20, 24)):
    """sosok ikon datar TANPA wajah: kepala bulat + peci + bahu jas + kerah putih."""
    d.rounded_rectangle((cx - 1.15 * s, cy + .55 * s, cx + 1.15 * s, cy + 2.2 * s), int(.5 * s), fill=body)
    d.polygon([(cx - .32 * s, cy + .55 * s), (cx + .32 * s, cy + .55 * s), (cx, cy + 1.25 * s)], fill=(250, 250, 250))
    d.ellipse((cx - .55 * s, cy - .55 * s, cx + .55 * s, cy + .62 * s), fill=skin)
    d.rounded_rectangle((cx - .52 * s, cy - .78 * s, cx + .52 * s, cy - .22 * s), int(.08 * s), fill=cap)


def baliho(kind):
    W, H = 1600, 900
    bg, acc, no, slogan = {"a": ((198, 40, 40), (255, 214, 64), "1", ("MAJU BERSAMA", "RAKYAT")),
                           "b": ((30, 84, 170), (255, 255, 255), "2", ("KERJA NYATA", "BUKAN JANJI")),
                           "c": ((28, 128, 76), (255, 226, 90), "3", ("DESA MAJU", "KOTA HEBAT"))}[kind]
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    for k in range(0, W, 80):                                                  # pola garis halus
        d.line((k, 0, k - 400, H), fill=tuple(min(255, c + 14) for c in bg), width=18)
    d.ellipse((90, 170, 650, 730), fill=tuple(min(255, c + 40) for c in bg))
    figure(d, 370, 330, 210, (34, 34, 40))
    d.text((720, 90), "CALON BUPATI", font=F(70), fill=CREAM)
    fs = 118
    while max(d.textlength(t, font=F(fs)) for t in slogan) > W - 760:
        fs -= 4
    d.text((720, 210), slogan[0], font=F(fs), fill=acc)
    d.text((720, 350), slogan[1], font=F(fs), fill=acc)
    d.rounded_rectangle((720, 560, 1110, 800), 40, fill=CREAM)
    ctext(d, 915, 568, "NO.", F(64), bg)
    ctext(d, 915, 620, no, F(170), bg)
    d.rounded_rectangle((1160, 610, 1520, 760), 30, fill=acc)
    ctext(d, 1340, 640, "COBLOS!", F(74), bg)
    ctext(d, W / 2, H - 52, "ilustrasi, bukan calon nyata", F(30, "m"), CREAM)
    save(im, f"bb_bpt_{kind}.png")


def proyek_sign():
    W, H = 1000, 500
    im = Image.new("RGB", (W, H), (250, 250, 246))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 110), fill=NAVY)
    ctext(d, W / 2, 22, "PROYEK PEMBANGUNAN GEDUNG", F(54), (255, 255, 255))
    rows = [("Sumber dana", "APBD KABUPATEN"), ("Tahun anggaran", "2025"), ("Pelaksana", "KONTRAKTOR (ilustrasi)"),
            ("Waktu", "180 hari kalender")]
    for k, (a, b) in enumerate(rows):
        y = 140 + k * 82
        d.text((50, y), a, font=F(40, "m"), fill=GREY)
        d.text((420, y), ": " + b, font=F(44), fill=INK)
    d.rectangle((0, H - 22, W, H), fill=(240, 182, 36))
    save(im, "proyek_bpt.png")


def slip():
    W, H = 1200, 1500
    im = Image.new("RGB", (W, H), (252, 249, 240))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 200), fill=(46, 107, 69))
    ctext(d, W / 2, 36, "RINCIAN PENGHASILAN", F(66), (255, 255, 255))
    ctext(d, W / 2, 118, "BUPATI  ·  PER BULAN", F(50), (255, 226, 150))
    rows = [("Gaji pokok", "Rp2.100.000", "PP 59/2000"), ("Tunjangan jabatan", "Rp3.780.000", "Keppres 68/2001")]
    for k, (a, b, c) in enumerate(rows):
        y = 290 + k * 250
        d.text((80, y), a, font=F(52, "m"), fill=INK)
        d.text((80, y + 84), c, font=F(40, "m"), fill=GREY)
        rtext(d, W - 80, y + 70, b, F(74), INK)
        d.line((80, y + 175, W - 80, y + 175), fill=(214, 206, 188), width=4)
    y = 840
    d.rounded_rectangle((60, y, W - 60, y + 260), 40, fill=(255, 236, 190))
    d.text((110, y + 40), "TOTAL", font=F(66), fill=(120, 80, 18))
    rtext(d, W - 110, y + 110, "Rp5.880.000", F(110), (160, 40, 36))
    ctext(d, W / 2, 1180, "di luar biaya penunjang operasional", F(42, "m"), GREY)
    ctext(d, W / 2, 1250, "(diatur terpisah, PP 109/2000)", F(42, "m"), GREY)
    save(im, "slip_bpt.png")


def surat(name, title, lines, stamp, col):
    W, H = 900, 1200
    im = Image.new("RGB", (W, H), (250, 246, 236))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 26), fill=col)
    ctext(d, W / 2, 80, title, F(72), INK)
    d.line((90, 190, W - 90, 190), fill=INK, width=5)
    for k, ln in enumerate(lines):
        d.text((90, 240 + k * 74), ln, font=F(44, "m"), fill=(60, 58, 56))
    for k in range(5):
        d.rounded_rectangle((90, 640 + k * 56, W - 90 - (k % 2) * 220, 664 + k * 56), 10, fill=(214, 208, 196))
    st = Image.new("RGBA", (600, 190), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((6, 6, 594, 184), 30, outline=RED + (255,), width=14)
    ctext(sd, 300, 36, stamp, F(90), RED + (255,))
    st = st.rotate(12, expand=True, resample=Image.BICUBIC)
    im.paste(st, ((W - st.width) // 2, 880), st)
    save(im, name)


def payback():
    W, H = 1200, 1500
    im = Image.new("RGB", (W, H), (252, 248, 236))
    d = ImageDraw.Draw(im)
    for y in range(250, H, 92):
        d.line((40, y, W - 40, y), fill=(210, 222, 236), width=3)
    d.line((150, 180, 150, H - 30), fill=(232, 120, 120), width=4)
    ctext(d, W / 2, 40, "HITUNG BALIK MODAL", F(72), INK)
    ctext(d, W / 2, 130, "contoh: gerobak gorengan", F(44, "m"), GREY)
    rows = [("Modal gerobak & alat", "Rp6.000.000", RED), ("Omzet / bulan", "Rp9.000.000", GREEN),
            ("Biaya / bulan", "-Rp7.500.000", RED), ("Untung bersih / bulan", "Rp1.500.000", GREEN)]
    for k, (a, b, c) in enumerate(rows):
        y = 262 + k * 138
        d.text((180, y + 20), a, font=F(52, "m"), fill=INK)
        rtext(d, W - 60, y + 16, b, F(58), c)
    y = 262 + len(rows) * 138 + 40
    d.rounded_rectangle((120, y, W - 80, y + 330), 34, fill=(255, 236, 190))
    d.text((160, y + 30), "BALIK MODAL", font=F(56), fill=(130, 84, 20))
    d.text((160, y + 110), "6.000.000 ÷ 1.500.000", font=F(54, "m"), fill=INK)
    rtext(d, W - 120, y + 200, "= 4 BULAN", F(92), GREEN)
    ctext(d, W / 2, H - 80, "contoh angka", F(36, "m"), GREY)
    save(im, "payback_bpt.png")


def comments():
    W, H = 720, 2200
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    ctext(d, W / 2, 34, "Komentar  (12.480)", F(40), INK)
    d.line((0, 110, W, 110), fill=(230, 230, 234), width=2)
    rnd = random.Random(4)
    cs = [("warga.biasa", "berat bang, 30 miliar itu utang budi"), ("dimas", "pantes proyek jalan tiap tahun"),
          ("sari.usaha", "aku hitung balik modal gerobakku 5 bulan"), ("pak.rt", "jujur nggak bakal berani nolak"),
          ("ayu", "400 tahun?? ngakak tapi miris"), ("bang.jek", "pajak kita ke mana aja ya"),
          ("kiki", "next DPR bang, ditunggu"), ("hendra", "makanya pilih yang jelas modalnya"),
          ("nita", "langsung cek buku kas"), ("ojan", "sponsor = nagih balik")]
    cols = [(206, 40, 44), (92, 56, 34), (24, 140, 84), (40, 90, 200), (201, 134, 66), (120, 60, 160)]
    y = 140
    for k, (u, t) in enumerate(cs):
        d.ellipse((34, y, 104, y + 70), fill=cols[k % 6])
        ctext(d, 69, y + 12, u[0].upper(), F(36), (255, 255, 255))
        d.text((124, y), u, font=F(30), fill=INK)
        for j, ln in enumerate(textwrap.wrap(t, 30)[:2]):
            d.text((124, y + 44 + j * 42), ln, font=F(32, "m"), fill=(36, 36, 42))
        d.text((W - 150, y + 4), f"{rnd.randint(80, 4000)} suka", font=F(24, "m"), fill=GREY)
        y += 200
    save(im, "scr_comments_bpt.jpg")


def stubs():
    for nm in ("scr_tracker.jpg", "kcf_badge.png"):
        src = os.path.join(KCF, nm)
        if os.path.exists(src):
            shutil.copy(src, os.path.join(OUT, nm))


if __name__ == "__main__":
    for k in "abc":
        baliho(k)
    proyek_sign()
    slip()
    surat("izin_bpt.png", "SURAT IZIN USAHA", ["Nomor  : 503/   /2025", "Perihal: izin usaha &", "lokasi proyek",
                                                 "Pemohon: PENGUSAHA (ilustrasi)"], "DISETUJUI", (217, 134, 42))
    surat("spk_bpt.png", "SURAT PERINTAH KERJA", ["Paket  : pembangunan gedung", "Sumber : APBD kabupaten",
                                                   "Pemenang: KONTRAKTOR", "(ilustrasi)"], "PEMENANG", (46, 107, 69))
    payback()
    comments()
    stubs()
    print("tekstur BPT ->", OUT)
