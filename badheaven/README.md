# BAD HEAVEN — brand kit

Skrip, font, dan logo SVG untuk brand kit BAD HEAVEN. Hasil render (PNG/PDF) tidak di-commit; semuanya ke Google Drive "Bad Heaven – Brand Kit".
Foto referensi & desain produk **jangan** di-commit (repo publik) — taruh di `bahan/` (sudah di-.gitignore) atau scratchpad.

## Persiapan
```bash
cd badheaven && npm install && pip install fonttools brotli
```

## Isi
| Path | Isi |
|---|---|
| `logo/` | SVG: wordmark tumpuk, satu baris, monogram BH (tumpuk & sejajar), hitam/putih, opsi foto profil |
| `fonts/` | Anybody (variable, OFL) — font dasar wordmark |
| `tools/wordmark.py` | Bangun outline wordmark dari font variabel (wdth per huruf + spasi optikal) |
| `tools/logo.py` | Generate semua SVG logo → `logo/` |
| `tools/fondasi.js` | Preview fondasi (perbandingan logo, set logo, opsi palet, opsi font) |
| `tools/shot.js`, `tools/raster.js` | Render HTML/SVG → PNG via Playwright |
| `tools/brand.js` | Data bersama: @font-face, grain, helper logo |

## Jalankan
```bash
python3 tools/logo.py
OVERLAY=<overlay.png> node tools/fondasi.js <folder-bahan> out/fondasi
```

## Catatan wordmark
Dibuat ulang dari `01-logo-wordmark.jpg` dengan Anybody Black (wght 900): BAD di wdth ≈145, HEAVEN per huruf (H/E/N dicocokkan ke lebar aslinya, N minimal wdth 66 biar diagonal nggak kurus), jarak antarhuruf 0,03 × tinggi huruf. Kemiripan ≈ 84% IoU piksel dengan aslinya. Ganti dengan file asli (AI/SVG/PDF) kalau tersedia.
