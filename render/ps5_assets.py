"""Tekstur video "Bobotoh nonton Persib dari kota mana?" (PS5, Bedah Bisnis — rekap komentar).
Komentar netizen dipotong dari tangkapan layar kolom komentar Instagram kiriman pemilik akun (HANYA komentar netizen,
balasan admin dibuang; nama pengguna yang tertutup gradasi kepala lembar komentar ditulis ulang). Tangkapan layar
TIDAK disimpan di repo — hanya skrip ini. Peta dunia equirectangular (untuk globe), peta Jawa Barat (zoom Bandung) dan
peta Indonesia dari Natural Earth (domain publik). Folder tekstur PS4 ditautkan (logo resmi Persib, dll).

  python3 render/ps5_assets.py OUTDIR --base PS4_TEX --ss UPLOAD_DIR --ne countries.geojson --prev FRAME.png
"""
import argparse
import json
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

INTER = "/usr/share/fonts/opentype/inter/Inter-%s.otf"

# ------------------------------------------------------------------ potongan komentar netizen
# file SS -> [(nama, y0, y1, perbaikan-nama)] dalam koordinat tampilan 924 px (SS asli 1170 px).
# perbaikan = (user, waktu, y_tengah_nama, y_bawah_tutup) untuk komentar teratas yang pudar tertutup kepala lembar.
SS = {
    "dfbfb211": [("washington", 728, 875, ("bijibungamatahaa", "23 jam", 752, 772)), ("sareung", 1112, 1292, None),
                 ("tangerang_lahir", 1470, 1645, None)],
    "e936a8f9": [("ternate", 690, 830, ("bolabangkasir", "1 hari", 712, 734)), ("darah_sunda", 1005, 1185, None),
                 ("binjai", 1428, 1565, None)],
    "91bd8be5": [("bojongsoang", 730, 870, ("qta_official", "1 hari", 754, 774)), ("taoyuan", 1050, 1190, None),
                 ("narasi", 1368, 1505, None)],
    "6a1035fb": [("kebumen", 732, 875, ("ono_pujii", "2 hari", 760, 780)), ("afghanistan", 1120, 1260, None),
                 ("tangerang", 1440, 1580, None)],
    "8b61174b": [("ciamis", 698, 840, ("ipinaripin_95", "2 hari", 722, 744)), ("papua", 1022, 1160, None),
                 ("wajib_like", 1340, 1480, None)],
    "cfd625e9": [("jakarta", 762, 905, None), ("cirebon", 1150, 1290, None), ("palembang", 1475, 1650, None)],
}


def comments(out, ssdir):
    k = 1170 / 924
    fs = ImageFont.truetype(INTER % "SemiBold", int(25.5 * k))
    fr = ImageFont.truetype(INTER % "Regular", int(25.5 * k))
    for f, items in SS.items():
        im = Image.open(os.path.join(ssdir, f + "-image.png")).convert("RGB")
        for nm, a, b, fix in items:
            c = im.crop((0, int(a * k), im.width, int(b * k)))
            if fix:
                u, t, yc, yb = fix
                d = ImageDraw.Draw(c)
                d.rectangle((int(112 * k), 0, c.width, int((yb - a) * k)), fill="white")
                d.rectangle((int(770 * k), 0, c.width, int((yb + 2 - a) * k)), fill="white")
                x, y = int(124 * k), int((yc - a) * k)
                d.text((x, y), u, font=fs, fill="#262626", anchor="lm")
                d.text((x + d.textlength(u + " ", font=fs), y), t, font=fr, fill="#8e8e8e", anchor="lm")
            # sedikit ruang putih kiri-kanan agar kartu tidak mepet
            pad = Image.new("RGB", (c.width + 40, c.height + 24), "white")
            pad.paste(c, (20, 12))
            pad.save(os.path.join(out, f"cm_{nm}.png"))


# ------------------------------------------------------------------ peta
def _rings(g):
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    return [p[0] for p in polys]


HOT = {"Indonesia": (70, 120, 220), "United States of America": (52, 92, 184), "Taiwan": (52, 92, 184),
       "Lebanon": (52, 92, 184), "Afghanistan": (52, 92, 184)}


def world_eq(out, ne):
    """peta dunia equirectangular 4096x2048 (lon -180..180, lat 90..-90) untuk tekstur globe."""
    W, H, sc = 4096, 2048, 2
    im = Image.new("RGB", (W * sc, H * sc), (9, 20, 52))
    d = ImageDraw.Draw(im)
    for lon in range(-180, 181, 15):                       # garis lintang/bujur halus
        x = (lon + 180) / 360 * W * sc
        d.line((x, 0, x, H * sc), fill=(16, 32, 74), width=2 * sc)
    for lat in range(-75, 90, 15):
        y = (90 - lat) / 180 * H * sc
        d.line((0, y, W * sc, y), fill=(16, 32, 74), width=2 * sc)
    gj = json.load(open(ne))

    def P(x, y):
        return ((x + 180) / 360 * W * sc, (90 - y) / 180 * H * sc)
    for ft in gj["features"]:
        nm = ft["properties"].get("ADMIN") or ft["properties"].get("NAME")
        col = HOT.get(nm, (30, 50, 100))
        for ring in _rings(ft["geometry"]):
            xs = [p[0] for p in ring]
            if max(xs) - min(xs) > 300:                     # poligon melintasi garis tanggal: lewati
                continue
            d.polygon([P(x, y) for x, y in ring], fill=col, outline=(96, 136, 214), width=sc)
    im = im.resize((W, H), Image.LANCZOS)
    im.save(os.path.join(out, "world_eq.jpg"), quality=92)


def region_map(out, ne, name, box, cities, W=2400, hot="Indonesia"):
    lon0, lon1, lat0, lat1 = box
    H = int(W * (lat1 - lat0) / (lon1 - lon0))
    sc = 2
    im = Image.new("RGB", (W * sc, H * sc), (12, 27, 66))
    d = ImageDraw.Draw(im)

    def P(x, y):
        return ((x - lon0) / (lon1 - lon0) * W * sc, (lat1 - y) / (lat1 - lat0) * H * sc)
    gj = json.load(open(ne))
    for ft in gj["features"]:
        nm = ft["properties"].get("ADMIN") or ft["properties"].get("NAME")
        col = (62, 104, 196) if nm == hot else (30, 48, 92)
        for ring in _rings(ft["geometry"]):
            if not any(lon0 - 5 < x < lon1 + 5 and lat0 - 5 < y < lat1 + 5 for x, y in ring):
                continue
            d.polygon([P(x, y) for x, y in ring], fill=col, outline=(120, 156, 228), width=2 * sc)
    im = im.resize((W, H), Image.LANCZOS)
    json.dump({nm: [(x - lon0) / (lon1 - lon0), (lat1 - y) / (lat1 - lat0)] for nm, x, y in cities},
              open(os.path.join(out, name + ".json"), "w"))
    im.save(os.path.join(out, name + ".jpg"), quality=93)


IDN = [("BANDUNG", 107.61, -6.91), ("CIAMIS", 108.35, -7.33), ("CIREBON", 108.55, -6.73),
       ("JAKARTA", 106.85, -6.21), ("TANGERANG", 106.63, -6.18), ("KEBUMEN", 109.65, -7.67),
       ("BINJAI", 98.49, 3.60), ("PALEMBANG", 104.75, -2.98), ("TERNATE", 127.38, 0.79), ("PAPUA", 140.72, -2.53)]
JABAR = [("BANDUNG", 107.61, -6.91), ("BOJONGSOANG", 107.66, -6.99), ("PANGALENGAN", 107.57, -7.18)]
# globe (lat, lon) — dibaca scenes_ps5
GLOBE = {"BANDUNG": (-6.91, 107.61), "BOJONGSOANG": (-6.99, 107.66), "WASHINGTON DC": (38.90, -77.04),
         "TAOYUAN": (24.99, 121.30), "LEBANON": (33.89, 35.50), "AFGHANISTAN": (34.53, 69.17)}


def phone_prev(out, prev):
    """layar HP: cuplikan video kemarin (frame komposit PS4) + bar penonton generik."""
    im = Image.open(prev).convert("RGB").resize((720, 1280), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1180, 720, 1280), fill=(0, 0, 0))
    f = ImageFont.truetype(INTER % "Bold", 40)
    d.text((40, 1230), "\u25B6  260 rb+ penayangan", font=f, fill=(255, 255, 255), anchor="lm")
    im.save(os.path.join(out, "scr_prev.jpg"), quality=92)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--base", required=True)
    ap.add_argument("--ss", required=True)
    ap.add_argument("--ne", required=True)
    ap.add_argument("--prev", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for f in os.listdir(a.base):
        dst = os.path.join(a.out, f)
        if not os.path.exists(dst):
            os.symlink(os.path.realpath(os.path.join(a.base, f)), dst)
    comments(a.out, a.ss)
    world_eq(a.out, a.ne)
    region_map(a.out, a.ne, "map_idn5", (94.5, 141.5, -11.5, 6.5), IDN)
    region_map(a.out, a.ne, "map_jabar", (105.0, 109.2, -8.2, -5.6), JABAR, W=2400)
    json.dump(GLOBE, open(os.path.join(a.out, "globe.json"), "w"))
    phone_prev(a.out, a.prev)
    print("ok", len(os.listdir(a.out)))


if __name__ == "__main__":
    main()
