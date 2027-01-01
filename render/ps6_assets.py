"""Tekstur "Persib 2026 dalam angka" (PS6). Foto berita & logo resmi dibaca dari luar repo (tidak disimpan di repo), hanya skrip ini.
   python3 -I render/ps6_assets.py OUTDIR --dl DIR_FOTO --lama DIR_TEX_PS4"""
import argparse, math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts"); F8 = os.path.join(FD, "PlusJakartaSans-800.ttf"); F7 = os.path.join(FD, "PlusJakartaSans-700.woff")
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--dl", required=True); ap.add_argument("--lama", required=True); A = ap.parse_args(); O = A.out
NAVY, BLUE, BLUE2, GOLD, INK, WHITE, GREY, GREEN, RED = (8, 18, 52), (16, 72, 214), (40, 120, 255), (255, 198, 48), (16, 20, 34), (255, 255, 255), (150, 164, 196), (22, 176, 92), (222, 44, 60)
F = lambda s, k="b": ImageFont.truetype(F8 if k == "b" else F7, s)
ph = lambda n: Image.open(f"{A.dl}/{n}.img").convert("RGB")
old = lambda n: Image.open(f"{A.lama}/{n}")
LG = old("lg_persib.png").convert("RGBA"); LGN = LG.crop((0, 330, LG.width, LG.height)).crop(LG.crop((0, 330, LG.width, LG.height)).getbbox())
def fit(d, s, w, sz, k="b"):
    while d.textlength(s, font=F(sz, k)) > w: sz -= 2
    return F(sz, k)
def T(d, x, y, s, sz, c=WHITE, a="lm", w=None, k="b"): d.text((x, y), s, font=fit(d, s, w, sz, k) if w else F(sz, k), fill=c, anchor=a)
def save(im, n): im.save(f"{O}/{n}.png"); print(n, im.size)
def grad(w, h, a, b):
    g = Image.linear_gradient("L").resize((w, h)); return Image.composite(Image.new("RGB", (w, h), b), Image.new("RGB", (w, h), a), g)
def put(im, lg, x, y, h):
    l = lg.resize((round(lg.width * h / lg.height), h), Image.LANCZOS); im.paste(l, (round(x - l.width / 2), round(y - h / 2)), l)
def rr(w, h, r, c, a=255):
    im = Image.new("RGBA", (w, h)); ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=(*c, a)); return im

# ------------------------------------------------ kartu foto berita: foto + keterangan + kredit sumber
def news(n, im, cap, src, fx=.5, fy=.4, W=1200, H=1000, ih=800):
    c = Image.new("RGB", (W, H), (246, 248, 252)); c.paste(ImageOps.fit(im, (W - 48, ih), Image.LANCZOS, centering=(fx, fy)), (24, 24)); d = ImageDraw.Draw(c); d.rectangle((24, ih + 24, W - 24, ih + 34), fill=BLUE)
    T(d, W / 2, ih + 88, cap, 66, INK, "mm", W - 90); T(d, W / 2, ih + 148, src, 32, (110, 122, 150), "mm", W - 90, "m"); save(c, n)
news("n_juara", ph("gelar"), "Juara tiga musim beruntun", "Foto: Metro TV, 24 Mei 2026")
news("n_konvoi", ph("kaleido"), "Konvoi juara di Bandung", "Foto: Metro TV, 29 Des 2026")
news("n_seoul", ph("seoul"), "Persib 3-1 FC Seoul, GBLA", "Foto: Bola.com, 25 Nov 2026")
news("n_korsel", ph("korsel"), "Menang di kandang FC Seoul", "Foto: Bola.com, 16 Sep 2026")
news("n_hodak", ph("bojan").crop((0, 0, 1200, 560)), "Bojan Hodak", "Foto: detikcom, Mei 2026", .42)
news("n_tolic", old("ph_tolic.jpg").convert("RGB"), "Igor Tolic", "Foto: media, 2026", .42)
news("n_tim", ph("viva"), "Skuad Persib di ACL Two", "Foto: VIVA, Des 2026")
news("n_selebrasi", ph("asean"), "Selebrasi lawan FC Seoul", "Foto: Republik Bobotoh, Nov 2026")
news("n_launch", ph("launch"), "Jersey musim 2026/27", "Foto: Bola.com, Agu 2026")
news("n_tribun", old("ph_tribun.jpg").convert("RGB"), "Tribun bobotoh", "Foto: media, 2026")
news("n_hujan", ph("metro4"), "Ditahan imbang di GBLA", "Foto: Metro TV, 24 Des 2026")

# ------------------------------------------------ papan peringkat Asia & ASEAN
def slab(n, no, club, pts, hi=False, W=1600, H=300, fg=None):
    im = grad(W, H, (30, 104, 255), (8, 44, 168)) if hi else grad(W, H, (34, 44, 78), (20, 26, 50)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 260, H), fill=GOLD if hi else (52, 64, 104)); T(d, 130, H / 2, str(no), 170, INK if hi else WHITE, "mm", 230); x = 320
    if hi: put(im, LGN, 410, H / 2, 240); x = 540
    T(d, x, H / 2, club, 112, WHITE, "lm", W - x - 400); T(d, W - 50, H / 2 - 24, pts, 96, GOLD if hi else (206, 216, 240), "rm"); T(d, W - 50, H / 2 + 62, "poin", 44, (190, 204, 236), "rm", None, "m"); save(im, n)
slab("r7", 7, "PERSIB", "16.000", True); slab("r8", 8, "AL NASSR", "15.000"); slab("r11", 11, "LION CITY", "14.667"); slab("r17", 17, "JOHOR DT", "14.000"); slab("r26", 26, "BG PATHUM", "10.667")
slab("t1", 1, "DEWA UNITED", "37"); slab("t2", 2, "PERSIJA", "36"); slab("t3", 3, "PERSITA", "32"); slab("t4", 4, "PERSIB", "30", True)
im = Image.new("RGB", (1600, 200), NAVY); d = ImageDraw.Draw(im); T(d, 800, 74, "PERINGKAT KLUB AFC 2026/27", 92, WHITE, "mm", 1500); T(d, 800, 154, "data AFC per 29 Desember 2026", 46, GOLD, "mm", None, "m"); save(im, "r_judul")
im = Image.new("RGB", (1600, 200), NAVY); d = ImageDraw.Draw(im); T(d, 800, 74, "KLASEMEN SUPER LEAGUE", 92, WHITE, "mm", 1500); T(d, 800, 154, "paruh musim, 27 Desember 2026", 46, GOLD, "mm", None, "m"); save(im, "t_judul")
im = Image.new("RGB", (1600, 200), NAVY); d = ImageDraw.Draw(im); T(d, 800, 74, "KLUB ASIA TENGGARA VERSI AFC", 92, WHITE, "mm", 1500); T(d, 800, 154, "musim 2026/27, per 29 Desember 2026", 46, GOLD, "mm", None, "m"); save(im, "a_judul")

# ------------------------------------------------ enam laga grup + papan skor Seoul
M = [("FC SEOUL", "1-0", "tandang, 16 Sep"), ("CONG VIETTEL", "1-0", "kandang, 14 Okt"), ("MELBOURNE V.", "2-0", "kandang, 28 Okt"), ("MELBOURNE V.", "2-1", "tandang, 4 Nov"), ("FC SEOUL", "3-1", "kandang, 25 Nov"), ("CONG VIETTEL", "1-0", "tandang, 2 Des")]
for i, (o, s, k) in enumerate(M):
    im = grad(900, 620, (26, 96, 246), (8, 36, 140)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 900, 120), fill=GREEN); T(d, 450, 60, "MENANG", 84, WHITE, "mm"); T(d, 450, 290, s, 240, WHITE, "mm"); T(d, 450, 470, o, 92, GOLD, "mm", 820); T(d, 450, 560, k, 48, (200, 216, 250), "mm", None, "m"); save(im, f"m{i + 1}")
im = Image.new("RGB", (1800, 760), (6, 10, 26)); d = ImageDraw.Draw(im)
for y in range(0, 760, 8): d.line((0, y, 1800, y), fill=(10, 16, 38))
d.rectangle((0, 0, 1800, 130), fill=BLUE); T(d, 900, 66, "AFC CHAMPIONS LEAGUE TWO, GRUP E", 74, WHITE, "mm", 1700); put(im, LGN, 330, 370, 330); T(d, 330, 610, "PERSIB", 92, WHITE, "mm"); d.ellipse((1315, 215, 1625, 525), fill=(198, 20, 40)); d.ellipse((1335, 235, 1605, 505), fill=(20, 20, 24)); T(d, 1470, 370, "SEOUL", 74, WHITE, "mm"); T(d, 1470, 610, "FC SEOUL", 92, WHITE, "mm"); T(d, 900, 360, "3 - 1", 330, GOLD, "mm", 640); T(d, 900, 590, "GBLA, 25 November 2026", 50, GREY, "mm", None, "m"); T(d, 900, 690, "Peralta   Menalo   Beckham", 56, (120, 230, 160), "mm"); save(im, "skor")

# ------------------------------------------------ 55 laga
im = grad(1600, 620, (22, 84, 224), (8, 30, 120)); d = ImageDraw.Draw(im); T(d, 400, 230, "21", 300, WHITE, "mm"); T(d, 400, 460, "Januari sampai Mei", 62, (206, 220, 255), "mm", None, "m"); T(d, 800, 240, "+", 220, GOLD, "mm"); T(d, 1200, 230, "34", 300, WHITE, "mm"); T(d, 1200, 460, "Juli sampai Desember", 62, (206, 220, 255), "mm", None, "m"); T(d, 800, 560, "sumber: CNN Indonesia, 28 Des 2026", 38, GREY, "mm", None, "m"); save(im, "l55")
# ------------------------------------------------ bintang: tahun gelar
for i, y in enumerate(("1995", "2014", "2024", "2025", "2026")):
    im = rr(420, 170, 40, GOLD if y == "2026" else BLUE); d = ImageDraw.Draw(im); T(d, 210, 84, y, 120, INK if y == "2026" else WHITE, "mm"); save(im, f"th{i + 1}")
# ------------------------------------------------ 16 mitra (nama sebagai teks polos)
S = ["Indofood", "Kopi ABC", "Combiphar", "Kelme", "Greenfields", "Le Minerale", "Teh Pucuk Harum", "Panther", "Rinso", "Sunlight", "bank bjb", "Foomunity", "Trima+", "Semen Kujang", "Se'Indonesia", "NexAi"]
for i, s in enumerate(S):
    b = i >= 10; im = rr(760, 300, 56, GOLD if b else (244, 247, 255)); d = ImageDraw.Draw(im); T(d, 380, 176 if b else 150, s, 120, INK if b else BLUE, "mm", 660)
    if b: d.rounded_rectangle((250, 18, 510, 84), 30, fill=RED); T(d, 380, 50, "BARU", 50, WHITE, "mm")
    save(im, f"sp{i + 1:02d}")
# ------------------------------------------------ ponsel IG, LED stadion, spanduk, asap, lapangan
im = old("scr_ig_persib.jpg").convert("RGB"); save(im.resize((900, 1950), Image.LANCZOS), "ph_ig")
im = Image.new("RGB", (4096, 96), (4, 16, 70)); d = ImageDraw.Draw(im); x = 30
while x < 4000:
    for s, c in (("PERSIB BANDUNG", WHITE), ("3X JUARA BERUNTUN", GOLD), ("2026 DALAM ANGKA", (120, 200, 255))): T(d, x, 47, s, 66, c); x += d.textlength(s, font=F(66)) + 90
save(im, "led_keliling")
def banner(n, s, c, fg, W=2200, H=420):
    im = Image.new("RGB", (W, H), c); d = ImageDraw.Draw(im); rnd = random.Random(n); T(d, W / 2, H / 2, s, 260, fg, "mm", W - 160); im = im.filter(ImageFilter.GaussianBlur(1)); d = ImageDraw.Draw(im)
    for _ in range(60): x = rnd.randrange(W); d.line((x, 0, x + rnd.randint(-60, 60), H), fill=tuple(int(v * .93) for v in c), width=rnd.randint(1, 5))
    save(im, n)
banner("bn1", "JUARA 3X BERUNTUN", (10, 60, 200), WHITE); banner("bn2", "BOBOTOH SALAWASNA", (240, 242, 248), (10, 50, 180)); banner("bn3", "PERSIB SALAWASNA", (255, 200, 40), (12, 30, 90))
W, H = 1400, 2040; im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im); px = W / 78; ox, oy = 5 * px, 4.3 * px       # 78 x 113,6 m
for i in range(20): y0 = i * H / 20; d.rectangle((0, y0, W, y0 + H / 20), fill=(34, 104, 30) if i % 2 else (24, 84, 24))
L = lambda *p, w=3: d.line([(ox + x * px, oy + y * px) for x, y in p], fill=(236, 244, 236), width=w)
B = lambda x0, y0, x1, y1: L((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))
B(0, 0, 68, 105); L((0, 52.5), (68, 52.5)); C = lambda x, y, r, a=0, b=360: d.arc((ox + (x - r) * px, oy + (y - r) * px, ox + (x + r) * px, oy + (y + r) * px), a, b, fill=(236, 244, 236), width=3)
C(34, 52.5, 9.15); C(34, 52.5, .3); B(13.84, 0, 54.16, 16.5); B(24.84, 0, 43.16, 5.5); B(13.84, 88.5, 54.16, 105); B(24.84, 99.5, 43.16, 105); C(34, 11, 9.15, 37, 143); C(34, 94, 9.15, 217, 323); save(im, "lapangan")
n = Image.effect_noise((64, 64), 90).resize((512, 512), Image.BICUBIC).filter(ImageFilter.GaussianBlur(10)); n2 = Image.effect_noise((20, 20), 90).resize((512, 512), Image.BICUBIC); r = Image.radial_gradient("L").resize((512, 512)); al = Image.new("L", (512, 512)); P, Q2, R_, Z = n.load(), n2.load(), r.load(), al.load()
for y in range(512):
    for x in range(512): Z[x, y] = int(max(0, min(1, (1 - R_[x, y] / 178))) ** 1.2 * max(0, min(1, (P[x, y] * .5 + Q2[x, y] * .5 - 70) / 90)) * 210)
im = Image.new("RGBA", (512, 512), (120, 170, 255, 0)); im.putalpha(al); save(im, "asap")
save(LG, "logo"); save(LGN, "logo_polos"); 
im = Image.open(f"{A.lama}/map_sea.jpg").convert("RGB"); save(im.resize((1400, round(1400 * im.height / im.width)), Image.LANCZOS), "peta")
